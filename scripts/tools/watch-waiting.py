#!/usr/bin/env python3
"""The open issues and pull requests of the fork's repositories where somebody else wrote last: what waits for an answer.

    python3 scripts/tools/watch-waiting.py

`watch-diff.py` says what is new, once; this says what is still unanswered, at every pass. One JSON line for each:
link, author and date of the last message, days since. Nothing is printed when nothing waits. An item that needs no
answer is set aside in `out/veille/no-answer.json`, `{link: date of the last message}`: a later message brings it back.
Reads GitHub only (`gh`). Exit code 1 when a repository could not be read: the list is then incomplete.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

OWNER = "aghulas"
REPOSITORIES = ("weishaupt-ebus", "ebusd-configuration", "ebusd", "ebus-typespec", "ha-weishaupt", "weishaupt2mqtt",
                "ha-addons")
ASIDE = Path(__file__).resolve().parents[2] / "out" / "veille" / "no-answer.json"


def get(path: str) -> list[dict]:
    """A list of the GitHub API, all pages; three attempts, as the network here drops at times."""
    for attempt in range(3):
        done = subprocess.run(["gh", "api", "--paginate", "--slurp", path], capture_output=True, text=True)
        if done.returncode == 0:
            return [item for page in json.loads(done.stdout) for item in page]
        time.sleep(2 * (attempt + 1))
    raise OSError(done.stderr.strip().splitlines()[0] if done.stderr.strip() else "no answer")


def last_message(item: dict, comments: list[dict], reviews: list[dict]) -> tuple[str, str]:
    """Author and date of the last thing written: the text of the item itself, a comment or a review."""
    said = [(item["created_at"], item["user"]["login"])]
    said += [(c["created_at"], c["user"]["login"]) for c in comments]
    said += [(r["submitted_at"], r["user"]["login"]) for r in reviews if r.get("submitted_at")]
    when, who = max(said)
    return who, when


def waiting(item: dict, who: str, when: str, aside: dict[str, str]) -> bool:
    return who != OWNER and aside.get(item["html_url"]) != when


def main() -> int:
    aside = json.loads(ASIDE.read_text()) if ASIDE.exists() else {}
    failed = False
    for name in REPOSITORIES:
        base = f"repos/{OWNER}/{name}"
        try:
            for item in get(f"{base}/issues?state=open&per_page=100"):
                number = item["number"]
                comments = get(f"{base}/issues/{number}/comments?per_page=100") if item["comments"] else []
                reviews = get(f"{base}/pulls/{number}/reviews?per_page=100") if "pull_request" in item else []
                who, when = last_message(item, comments, reviews)
                if waiting(item, who, when, aside):
                    days = (datetime.now(UTC) - datetime.fromisoformat(when)).days
                    print(json.dumps({"waiting": item["html_url"], "title": item["title"], "by": who, "at": when,
                                      "days": days}, ensure_ascii=False))
        except OSError as err:
            failed = True
            print(json.dumps({"error": f"{OWNER}/{name}", "detail": str(err)}))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
