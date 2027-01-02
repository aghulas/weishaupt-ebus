"""The questions of the field checks ([[question]] of the sidecar, docs/archive/design-field-checks.md, tool 2): a message of
the definitions to compare with a display, and what to ask its owner, in every language of the labels."""
import datetime
import re

KEYS = {"id", "kind", "circuits", "message", "fields", "software", "level", "priority", "ask", "hypothesis", "until",
        "divide", "step"}
KINDS = ("compare",)  # tools 3 and 4 (change, write) are not built: a question of theirs is refused until they are
LEVELS = ("display", "user", "installer")  # of the panel, in ascending order; never the specialist's or the manufacturer's
PRIORITIES = (1, 2, 3)
FIELDS_MAX = 4  # asked together: more is a questionnaire
ASK_MAX = 300  # characters


def _strings(v):
    return isinstance(v, list) and all(isinstance(x, str) and x for x in v) and len(set(v)) == len(v)


def questions(side, msgs, resolved, *, records, langs, has_langs):
    """(the questions as a release publishes them, by priority then id; the problems)."""
    bad, out = [], []
    ids = side.get("question_ids", {})
    retired = ids.get("retired", []) if isinstance(ids, dict) else None
    if retired is None or set(ids) - {"retired"} or not _strings(retired):
        bad.append("question_ids: { retired = [ids of the questions taken out] }")
        retired = []
    seen = set()
    for n, q in enumerate(side.get("question", []), 1):
        qid = q.get("id")
        where = f"question {n} ({qid})"
        problems = _head(q, langs, has_langs)
        if qid in seen:
            problems.append("its id is taken")
        if qid in retired:
            problems.append("its id is retired: an installation that answered it would never ask this one")
        seen.add(qid)
        if not problems:
            problems = _target(q, msgs, resolved, records)
        bad += [f"{where}: {p}" for p in problems]
        if not problems:
            out.append(_published(q, langs))
    # an installation remembers the ids it answered: a number that vanishes without a word would be used again
    numbers = {int(x[1:]) for x in seen | set(retired) if isinstance(x, str) and re.fullmatch(r"q[0-9]{3}", x)}
    gone = sorted(set(range(1, max(numbers, default=0) + 1)) - numbers)
    if gone:
        bad.append(f"question_ids.retired: add {', '.join(f'q{x:03d}' for x in gone)}, neither asked nor retired")
    return sorted(out, key=lambda q: (q["priority"], q["id"])), bad


def _head(q, langs, has_langs):
    """The problems of a question by itself."""
    bad = []
    if set(q) - KEYS:
        bad.append(f"unknown keys {', '.join(sorted(set(q) - KEYS))}")
    if not isinstance(q.get("id"), str) or not re.fullmatch(r"q[0-9]{3}", q["id"]):
        bad.append("id must be q and three digits")
    if q.get("kind") not in KINDS:
        bad.append(f"kind must be {' or '.join(KINDS)}: no other tool is built")
    if q.get("level") not in LEVELS:
        bad.append(f"level must be one of {', '.join(LEVELS)}")
    if isinstance(q.get("priority"), bool) or q.get("priority") not in PRIORITIES:
        bad.append(f"priority must be one of {', '.join(map(str, PRIORITIES))}")
    if not _strings(q.get("circuits")) or not q["circuits"]:
        bad.append("circuits, a list of circuits, each once")
    if not isinstance(q.get("message"), str) or not q["message"]:
        bad.append("message, the name of a message")
    if not _strings(q.get("fields", [])) or len(q.get("fields", [])) > FIELDS_MAX:
        bad.append(f"fields, a list of at most {FIELDS_MAX} field names, each once")
    sw = q.get("software", [])
    if not _strings(sw) or not all(re.fullmatch(r"[0-9]{4}", x) for x in sw):
        bad.append("software, a list of versions as ebusd's scan gives them (0315)")
    ask = q.get("ask")
    if not has_langs(ask):
        bad.append(f"ask needs {' and '.join(langs)}")
    else:
        if set(ask) - set(langs):
            bad.append(f"ask: {', '.join(sorted(set(ask) - set(langs)))} is not a language of the labels")
        bad += [f"ask.{lang}: one line of at most {ASK_MAX} characters" for lang in langs
                if len(ask[lang]) > ASK_MAX or "\n" in ask[lang]]
    if "until" in q:
        try:
            datetime.date.fromisoformat(q["until"])
        except (TypeError, ValueError):
            bad.append("until, a day as YYYY-MM-DD, in quotes")
    return bad


def _target(q, msgs, resolved, records):
    """The problems of what a question asks about: a message every circuit reads on request, its fields, its record."""
    bad = []
    wanted = q.get("hypothesis")
    for c in q["circuits"]:
        key = f"{c}/{q['message']}"
        m, e = msgs.get(key), (resolved.get(key) or {}).get("e")
        if m is None:
            bad.append(f"no message {q['message']} in circuit {c}")
            continue
        if e is None:
            continue  # reported on its own: no metadata
        if m["passive"] or not m["read"]:
            bad.append(f"{key} cannot be read on request")
        if "alternate" in e:
            bad.append(f"{key} is an alternate path, which no client reads: ask about its twin")
        real = [f["name"] for f in m["fields"] if not f["type"].startswith("IGN")]
        fields = q.get("fields", [])
        bad += [f"{key} has no field '{f}'" for f in fields if f not in real]
        if not fields and len(real) > 1:
            bad.append(f"{key} has several fields: name those to ask")
        for what in ("divide", "step"):
            table = q.get(what, {})
            if not isinstance(table, dict) or any(isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0
                                                  for v in table.values()):
                bad.append(f"{what}, a table of field = number above 0")
            else:
                bad += [f"{what}: '{f}' is not a field asked" for f in table if f not in (fields or real)]
        have = e.get("hypothesis") if e.get("status") == "hypothesis" else None
        if have != wanted:
            bad.append(f"{key} is {f'the hypothesis {have}' if have else 'no hypothesis'}, the question says "
                       f"{wanted or 'none'}")
        elif have:
            level = (records.get(have, {}).get("compare") or {}).get("level")
            if level not in LEVELS or LEVELS.index(level) > LEVELS.index(q["level"]):
                bad.append(f"level {q['level']}, but {have} is compared at level {level}")
    return list(dict.fromkeys(bad))


def _published(q, langs):
    out = {"id": q["id"], "kind": q["kind"], "level": q["level"], "priority": q["priority"],
           "messages": [f"{c}/{q['message']}" for c in q["circuits"]], "ask": {lang: q["ask"][lang] for lang in langs}}
    for k in ("fields", "software", "hypothesis", "until", "divide", "step"):
        if q.get(k):
            out[k] = q[k]
    return out
