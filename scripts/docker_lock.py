"""One lock per machine for the work that runs many ebusd containers (docs/reference/bench.md, "One at a time").

The simulated bus of the bench keeps the time of a real one: another bench or a check beside it
slows ebusd's answers and can fail a run for no fault of the release. So:
- the bench (scripts/bench.py) holds the lock alone, while it has runs to do;
- the plain load, the scan check and the fixtures of scripts/check.sh share it: checks may
  overlap, never with a bench.

The lock is flock(2) on `out/docker.lock` of the main checkout, so that every git worktree meets
the same one. The system frees it when its holder ends, killed or not: nothing to clean up.
DOCKER_LOCK=0 goes without it; DOCKER_LOCK_FILE names another file.
"""
import contextlib
import fcntl
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POLL, REMIND = 1.0, 300.0


def lock_path():
    if os.environ.get("DOCKER_LOCK_FILE"):
        return os.environ["DOCKER_LOCK_FILE"]
    p = subprocess.run(["git", "-C", ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir"],
                       capture_output=True, text=True)
    main = os.path.dirname(p.stdout.strip()) if p.returncode == 0 and p.stdout.strip() else ROOT
    return os.path.join(main, "out", "docker.lock")


def _holder(f):
    """Who holds the lock alone, as it wrote it; the checks share it and write nothing."""
    try:
        f.seek(0)
        d = json.loads(f.read())
        return f"{d['what']} (process {d['pid']}, {d['where']}, since {d['since']})"
    except (ValueError, KeyError, TypeError):
        return "one or more checks"


@contextlib.contextmanager
def held(what, shared=False, say=None):
    """Holds the lock during the block, after waiting for it; says on stderr who it waits for (the
    stdout of a check is kept in its result cache). Yields the seconds waited."""
    if os.environ.get("DOCKER_LOCK", "1") == "0":
        yield 0.0
        return
    say = say or (lambda line: print(line, file=sys.stderr, flush=True))
    path = lock_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a+", encoding="utf-8") as f:
        started, told = time.monotonic(), None
        while True:
            try:
                fcntl.flock(f, (fcntl.LOCK_SH if shared else fcntl.LOCK_EX) | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                now = time.monotonic()
                if told is None or now - told >= REMIND:
                    say(f"[lock] {what}: waiting for {_holder(f)}, {now - started:.0f} s so far (DOCKER_LOCK=0 to go on without)")
                    told = now
                time.sleep(POLL)
        waited = time.monotonic() - started if told is not None else 0.0
        if waited:
            say(f"[lock] {what}: waited {waited:.0f} s")
        if not shared:
            f.truncate(0)
            f.write(json.dumps({"what": what, "pid": os.getpid(), "where": os.path.basename(ROOT),
                                "since": time.strftime("%H:%M:%S")}))
            f.flush()
        try:
            yield waited
        finally:
            if not shared:
                f.truncate(0)
            fcntl.flock(f, fcntl.LOCK_UN)
