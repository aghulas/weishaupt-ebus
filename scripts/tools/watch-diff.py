#!/usr/bin/env python3
"""Cheap first pass of the outside watch: report only what changed.

Reads every watched thread with `gh` and public JSON (no account, read only),
compares a small fingerprint of each with the previous run, and prints the
changes as JSON lines. The state lives in out/veille/state.json (not versioned).

    python3 scripts/tools/watch-diff.py            # print changes, update the state
    python3 scripts/tools/watch-diff.py --dry-run  # print changes, keep the state

A thread is read back to the last message of the previous run: `new` lists every message since,
so a message followed by our own answer, or by many others, is still reported. `edited` lists the
older messages changed since then (the last 100 of a GitHub thread, the last 20 of a forum topic).

Exit code 0 with no output means nothing new: the watch then needs no model run.
Sources are listed in out/veille/sources.json (not versioned: it names people).
"""
import json
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STATE = ROOT / "out/veille/state.json"
SOURCES = ROOT / "out/veille/sources.json"
UA = {"User-Agent": "weishaupt-ebus-watch/1.0"}


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[:200])
    return json.loads(r.stdout or "null")


def http_text(url, tries=3):
    # Discourse answers 429 to bursts: wait and retry
    for i in range(tries):
        try:
            return _curl(url)
        except RuntimeError:
            if i == tries - 1:
                raise
            time.sleep(10 * (i + 1))


def _curl(url):
    # curl uses the system certificates, which python.org builds do not see
    r = subprocess.run(["curl", "-sfL", "--max-time", "30", "-A", UA["User-Agent"], url],
                       capture_output=True, timeout=60)
    if r.returncode:
        raise RuntimeError(f"curl exit {r.returncode} for {url}")
    return r.stdout.decode("utf-8", "replace")


def http_json(url):
    return json.loads(http_text(url))


def last_id(old):
    """Number of the newest message in a fingerprint (its own field, or the end of its links)."""
    if not old:
        return 0
    links = [old.get("url") or "", *old.get("comments", [])] if isinstance(old.get("comments"), list) else [old.get("url") or ""]
    found = [int(m) for link in links for m in re.findall(r"comment-(\d+)$", link)]
    return max([old.get("last_id") or 0, *found])


def edited(notes, known, at):
    """Messages already seen at the previous run (its time: `at`) and changed since."""
    return [signed(c) for c in notes if at and c["id"] <= known and c["updated_at"] > at]


def signed(c):
    return f'{(c["user"] or {}).get("login")} {c["html_url"]}'


def issue(ref, old=None, at=None):
    """owner/repo#n -> fingerprint of an issue or pull request, and its comments since the previous run."""
    repo, n = ref.split("#")
    it = gh("api", f"repos/{repo}/issues/{n}")
    known, notes = last_id(old), []
    # oldest first, no other order offered: read the pages from the last one back
    for page in range((it["comments"] + 99) // 100, 0, -1):
        got = gh("api", f"repos/{repo}/issues/{n}/comments?per_page=100&page={page}")
        notes = got + notes
        if got and got[0]["id"] <= known or old is None:
            break
    last = notes[-1] if notes else it
    moved = []  # closed or merged without a comment: name who did it (a reopening has no name here)
    if old and old.get("state") not in (None, it["state"]):
        moved = [f'{(it.get("closed_by") or {}).get("login")} {it["html_url"]} {it["state"]}']
    return ({"state": it["state"], "comments": it["comments"], "last_by": (last["user"] or {}).get("login"),
             "url": last["html_url"]}, [signed(c) for c in notes if c["id"] > known] + moved,
            edited(notes, known, at))


def repo_activity(repo, old=None, at=None):
    """New issues/PRs, the comments on any of them, and the last push of a repository.

    The comments cover the threads that have no source of their own (a closed issue reopened
    by a comment, an issue opened after the sources were listed). The fingerprint keeps the last
    five; the comments since the previous run are all returned."""
    r = gh("api", f"repos/{repo}")
    items = gh("api", f"repos/{repo}/issues?state=all&sort=created&direction=desc&per_page=1")
    top = items[0] if items else None
    known, notes, page = last_id(old), [], 1
    while True:
        got = gh("api", f"repos/{repo}/issues/comments?sort=created&direction=desc&per_page=100&page={page}")
        notes += got
        if len(got) < 100 or got[-1]["id"] <= known or old is None:
            break
        page += 1
    return ({"pushed_at": r["pushed_at"], "newest": top["number"] if top else None,
             "newest_by": top["user"]["login"] if top else None,
             "comments": [signed(c) for c in notes[:5]]},
            [signed(c) for c in reversed(notes) if c["id"] > known], edited(notes, known, at))


def discussion(ref, old=None, at=None):
    """Comments and replies of a discussion (the last 100 comments, the last 50 replies of each)."""
    repo, n = ref.split("#")
    owner, name = repo.split("/")
    q = ('query($o:String!,$n:String!,$i:Int!){repository(owner:$o,name:$n){discussion(number:$i)'
         '{comments(last:100){totalCount nodes{databaseId lastEditedAt author{login} url '
         'replies(last:50){totalCount nodes{databaseId lastEditedAt author{login} url}}}}}}}')
    d = gh("api", "graphql", "-f", f"query={q}", "-F", f"o={owner}", "-F", f"n={name}", "-F", f"i={n}")
    c = d["data"]["repository"]["discussion"]["comments"]
    notes = sorted((m for node in c["nodes"] for m in [node, *node["replies"]["nodes"]]),
                   key=lambda m: m["databaseId"])
    known, last = last_id(old), notes[-1] if notes else {}

    def by(m):
        return f'{(m.get("author") or {}).get("login")} {m["url"]}'
    return ({"comments": c["totalCount"], "replies": sum(x["replies"]["totalCount"] for x in c["nodes"]),
             "last_by": (last.get("author") or {}).get("login"), "url": last.get("url"),
             "last_id": last.get("databaseId")}, [by(m) for m in notes if m["databaseId"] > known],
            [by(m) for m in notes if at and m["databaseId"] <= known and (m["lastEditedAt"] or "") > at])


def commits_by(repo, author, branch):
    cs = gh("api", f"repos/{repo}/commits?author={author}&sha={branch}&per_page=1")
    return {"last": cs[0]["sha"][:7] if cs else None}


def behind(fork, up_branch, branch):
    up = gh("api", f"repos/{fork}")["parent"]["owner"]["login"]
    c = gh("api", f"repos/{fork}/compare/{up}:{up_branch}...{fork.split('/')[0]}:{branch}")
    return {"behind": c["behind_by"]}


def discourse(base, topic, old=None, at=None):
    """A topic page holds its first 20 posts only: the later ones are asked by number."""
    t = http_json(f"{base}/t/{topic}.json")
    stream, old = t["post_stream"]["stream"], old or {}
    # a state written before last_id existed knows only how many posts there were
    since = ([i for i in stream if i > old["last_id"]] if old.get("last_id") else stream[old.get("posts", len(stream)):])
    posts = {p["id"]: p for p in t["post_stream"]["posts"]}
    missing = [i for i in dict.fromkeys([*since, *stream[-20:]]) if i not in posts]
    for k in range(0, len(missing), 20):
        ids = "&".join(f"post_ids[]={i}" for i in missing[k:k + 20])
        got = http_json(f"{base}/t/{topic}/posts.json?{ids}")
        posts.update((p["id"], p) for p in got["post_stream"]["posts"])

    def by(i):
        return f'{posts[i]["username"]} {base}/t/{topic}/{posts[i]["post_number"]}'
    # version 1 is the post as first written; updated_at alone also moves for other reasons
    return ({"posts": t["posts_count"], "last_by": posts[stream[-1]]["username"] if stream else None,
             "url": f"{base}/t/{topic}/{t['posts_count']}", "last_id": stream[-1] if stream else None},
            [by(i) for i in since if i in posts],
            [by(i) for i in stream if at and i in posts and i not in since
             and posts[i].get("version", 1) > 1 and posts[i]["updated_at"] > at])


def discourse_search(base, term, days=2):
    since = (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%d")
    r = http_json(f"{base}/search.json?q={urllib.request.quote(term)}%20after%3A{since}")
    return {"topics": sorted(t["id"] for t in r.get("topics", []))}


def page_size(url):
    """A page with no API (forum page, blog): a change in length is enough to look."""
    return {"length_bucket": len(http_text(url)) // 200}


def feed(url, words, old=None):
    """An RSS feed of a forum with no search for visitors: the items that name one of the words.

    The fingerprint moves only with such an item; an item is known by the number at the end of
    its link (`msg123`), which grows with time."""
    wanted = re.compile("|".join(re.escape(w) for w in words), re.I)
    found = []
    for item in re.findall(r"<item>(.*?)</item>", http_text(url), re.S):
        link, title = (re.search(rf"<{tag}>(.*?)</{tag}>", item, re.S) for tag in ("link", "title"))
        number = re.search(r"msg(\d+)", link.group(1)) if link else None
        if number and wanted.search(item):
            found.append((int(number.group(1)), link.group(1).strip(), title.group(1).strip() if title else ""))
    found.sort()
    known = (old or {}).get("last_id") or 0
    last = found[-1] if found and found[-1][0] > known else (known, (old or {}).get("url"), None)
    # no author in the feed: the first word of a message is its author everywhere else
    return ({"last_id": max(known, last[0]), "url": last[1]},
            [f"? {link} {title}" for n, link, title in found if n > known], [])


# threads: (ref, previous fingerprint, its time) -> (fingerprint, messages since, older ones edited since)
THREADS = {"issue": issue, "repo": repo_activity, "discussion": discussion,
           "discourse": lambda s, old, at: discourse(*s.split(), old, at)}
KINDS = {"commits": lambda s: commits_by(*s.split()), "behind": lambda s: behind(*s.split()),
         "search": lambda s: discourse_search(*s.split(" ", 1)),
         "page": page_size}


def main():
    dry = "--dry-run" in sys.argv
    sources = json.loads(SOURCES.read_text())
    old = json.loads(STATE.read_text()) if STATE.exists() else {}
    new, out = {}, []
    for src in sources:
        key = f"{src['kind']}:{src['ref']}"
        notes, changed, began = [], [], datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        try:
            if src["kind"] == "feed":
                fp, notes, changed = feed(src["ref"], src["match"], old.get(key))
            elif src["kind"] in THREADS:
                fp, notes, changed = THREADS[src["kind"]](src["ref"], old.get(key), old.get(key + ":at"))
            else:
                fp = KINDS[src["kind"]](src["ref"])
        except Exception as e:  # report once, keep the old fingerprint
            fp = old.get(key)
            if not old.get(key + ":error"):
                out.append({"source": key, "error": str(e)[:200], "route": src.get("route")})
            new[key + ":error"] = True
            if old.get(key + ":at"):
                new[key + ":at"] = old[key + ":at"]
        else:
            if src["kind"] in THREADS:
                new[key + ":at"] = began
            ignore = src.get("ignore_by", ["aghulas"])
            changed = [m for m in changed if m.split(" ", 1)[0] not in ignore]
            if old.get(key) is not None and (old[key] != fp or changed):
                # our own answer on top does not hide the messages under it
                if changed or fp.get("last_by") not in ignore or any(m.split(" ", 1)[0] not in ignore for m in notes):
                    out.append({"source": key, "before": old[key], "now": fp, "new": notes, "edited": changed,
                                "route": src.get("route"), "note": src.get("note")})
            elif old.get(key) is None:
                out.append({"source": key, "first_seen": fp, "route": src.get("route")})
        new[key] = fp
    for line in out:
        print(json.dumps(line, ensure_ascii=False))
    if not dry:
        STATE.write_text(json.dumps(new, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
