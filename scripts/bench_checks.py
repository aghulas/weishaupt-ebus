"""Value comparison, log inspection, and run verification helpers for bench."""
import os
import re
import sys
import time

import busim


def _bn():
    mod = sys.modules.get("bench")
    if mod is not None and hasattr(mod, "_bn().settle"):
        return mod
    return sys.modules["__main__"]


def parse_values(text):
    """{field: value text} of a `read -v` answer ("name=value unit [comment];…"), or None."""
    if text is None or text.startswith("ERR"):
        return None
    parts = text.split(" ", 2)
    text = parts[2] if len(parts) == 3 else text  # "<circuit> <name> field=value;…"
    out = {}
    for item in text.split(";"):
        if "=" not in item:
            continue
        name, value = item.split("=", 1)
        value = re.sub(r"\s*\[.*\]$", "", value.strip())
        out[name.strip()] = value
    return out


def compare(expect, values, fields):
    import fixtures
    bad = []
    for name, want in expect.items():
        if name not in values:
            bad.append(f"no field {name}")
            continue
        text = values[name]  # read -v gives no unit
        got = fixtures.typed(text, fields.get(name, {"type": "STR"})) if fields else text
        if not fixtures.agrees(want, got):
            bad.append(f"{name} = {values[name]}, the record says {want}")
    return bad


def log_errors(log, allowed):
    """ebusd's error lines (level error, or an ERR result), timestamp removed, each once, less
    those a pattern of `allowed` matches and the cut files (reported on their own)."""
    out = []
    for line in log.splitlines():
        if not re.search(r"\[\w+ error\]|ERR", line) or "error reading scan config file" in line:
            continue
        if line.rstrip().endswith(", retry"):
            continue  # a send ebusd repeats (bus noise, latency through Docker): counted in retries
        msg = re.sub(r"^\d{4}-\d\d-\d\d \S+ ", "", line.strip())
        if any(re.search(a, msg) for a in allowed) or msg in out:
            continue
        out.append(msg)
    return out


def check_finds(ebusd, finds):
    """The problems of a list of finds: the number of messages listed, or the exact answer."""
    bad = []
    for f in finds:
        answer = ebusd.ask(f["query"]) or ""
        if "answer" in f:  # the exact answer instead: a write ebusd must refuse
            if answer.strip() != f["answer"]:
                bad.append(f"{f['query']}: answered {answer.strip()!r}, expected {f['answer']!r}")
            continue
        lines = [line for line in answer.splitlines() if line.strip() and not line.startswith("ERR")]
        if len(lines) != f["lines"]:
            bad.append(f"{f['query']}: {len(lines)} messages listed, expected {f['lines']}")
    return bad


def check_steps(ebusd, profile, steps, pause=2):
    """The steps of a run, in order: a device answers a request differently from now on, ebusd reads the
    message, then the finds of the step. The answers of the profile are put back at the end."""
    bad, before = [], []
    try:
        for step in steps:
            dev = profile.devices[int(step["slave"], 16)]
            key = tuple(busim.hexbytes(step["request"]))
            before.append((dev, key, dev.answers.get(key)))
            # ebusd keeps the time of a change and of a condition's last check in whole seconds: a change
            # in the second of a check would not be seen
            time.sleep(pause)
            dev.answers[key] = busim.hexbytes(step["answer"])
            answer = ebusd.ask(f"read -f {step['read']}") or ""
            if not answer or answer.startswith("ERR"):
                bad.append(f"step {step['what']}: read {step['read']}: {answer or 'no answer'}")
            time.sleep(pause)
            bad += [f"step {step['what']}: {b}" for b in check_finds(ebusd, step["finds"])]
    finally:
        for dev, key, answer in reversed(before):
            if answer is None:
                dev.answers.pop(key, None)
            else:
                dev.answers[key] = answer
    return bad


_bn().HIDDEN_ANSWER = "ERR: element not found"


def hidden(m):
    """The read line of message m is at the level no client is granted (docs/hypotheses.md)."""
    return m.get("levels", {}).get("r") == "NOT_YET_CONFIRMED"


def check_run(ebusd, profile, run, tree, msgs):
    """Returns (result dict, problems)."""
    want = {a.lower(): f for a, f in run.get("files", {}).items()}
    addrs = _bn().settle(ebusd, want, early=_bn().early_stop(profile, run) if _bn().EARLY_SETTLE else None)
    log = ebusd.logs()
    bad = []
    loaded = {a: _bn().loaded_file(log) for a, log in addrs.items()}
    for a, f in sorted(want.items()):
        got = loaded.get(a, "")
        if got != f:
            bad.append(f"address {a}: {'file ' + got if got else 'no file'} loaded, expected {f or 'none'}")
    # addresses whose identification ebusd must have read (scanned = {address = manufacturer}):
    # a file "" passes as well when the device was never scanned, this does not
    for a, mf in sorted((k.lower(), v) for k, v in run.get("scanned", {}).items()):
        got_mf = _bn().scanned_manufacturer(addrs.get(a))
        if got_mf is None:
            bad.append(f"address {a}: not scanned, expected an identification of {mf or 'any manufacturer'}")
        elif mf and got_mf.lower() != mf.lower():
            bad.append(f"address {a}: scanned as {got_mf}, expected {mf}")
    for path, where, err in _bn().CUT.findall(log):
        bad.append(f"{path} cut short at {where}: {err}")
    # reads
    reads, read_bad = 0, []
    present = {os.path.basename(f).split(".")[2] for f in loaded.values() if f}
    for circuit, message, r in profile.expected_reads:
        if circuit not in present:
            continue
        reads += 1
        answer = ebusd.ask(f"read -f -v -c {circuit} {message}")
        values = parse_values(answer)
        m = msgs.get(f"{circuit}/{message}", {})
        if hidden(m) and _bn().read_levels(run) != "*":  # a circuit that borrows the readings of another, where this one is not confirmed
            if values is not None or _bn().HIDDEN_ANSWER not in answer:
                read_bad.append(f"{circuit}/{message}: a hypothesis, ebusd must hide it, it answered: {answer}")
            continue
        fields = {f["name"]: f for f in m.get("fields", [])}
        if values is None:
            read_bad.append(f"{circuit}/{message} ({r['evidence']}): {answer}")
            continue
        diff = compare(r.get("expect", {}), values, fields)
        if diff:
            read_bad.append(f"{circuit}/{message} ({r['evidence']}): {'; '.join(diff)}")
    bad += read_bad
    # finds: an ebusd find and the number of messages it must list (a condition resolved or not)
    bad += check_finds(ebusd, run.get("finds", []))
    bad += check_steps(ebusd, profile, run.get("steps", []))
    # status broadcast from f1
    status = run.get("status", {}).get("message")
    holders = []
    if status is not None:
        holders = _bn().status_holders(ebusd)
        if holders != ([status] if status else []):
            bad.append(f"the status broadcast from f1 is held by {', '.join(holders) or 'nothing'}, expected {status}")
    # every error line of ebusd fails the run, unless the run allows it (allowed_errors: regular
    # expressions, each with the reason in the profile); cut files are reported above
    log_text = ebusd.logs()
    errors = log_errors(log_text, run.get("allowed_errors", []))
    bad += [f"ebusd: {e}" for e in errors]
    result = {
        "files": {a: f for a, f in sorted(loaded.items()) if f},
        "scanned": sorted(addrs),
        "reads": reads,
        "reads_failed": len(read_bad),
        "_bn().status_holders": holders,
        "errors": errors[:50],
        "retries": len([line for line in log_text.splitlines() if line.rstrip().endswith(", retry")]),
    }
    return result, bad


# ---------------------------------------------------------------------------------------------


