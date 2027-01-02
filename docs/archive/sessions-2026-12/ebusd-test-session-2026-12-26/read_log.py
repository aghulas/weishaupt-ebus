"""Table of the reads of the ebusd test session of 2026-12-26, from the ebusd log.

Each value of the registers 016f and 0176 is set beside the load, outputs and status telegram of the
same boiler nearest in time, at most MAX_AGE seconds away.
Run: python3 read_log.py <log file> [all]        (all: every line, not the changes only)
"""
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime

MAX_AGE = 20
PHASES = ("off", "standby check", "pre-purge speed", "pre-purge", "ignition speed", "ignition", "in operation",
          "gas valve check", "post-purge", "forced venting")
LINE = re.compile(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d+) \[update \w+\] (?:sent |received |update )*.*?"
                  r"probe(08|18) (\w+)(?: QQ=\w+)?: ((?:[0-9a-f]{2} ?)+)\s*$")


def rows(lines):
    """One row per read of a register: time, boiler, register, value, then the load, gas valve bit and phase of the
    same boiler nearest in time (None: none within MAX_AGE seconds)."""
    near, reads = defaultdict(list), []
    for line in lines:
        m = LINE.search(line)
        if not m:
            continue
        at, zz, name, data = datetime.fromisoformat(m[1]), m[2], m[3], bytes.fromhex(m[4])
        if name == "Operation":
            near[zz, "load"].append((at, data[1]))
        elif name == "Outputs":
            near[zz, "valve"].append((at, data[1] & 1))
        elif name == "Status":
            near[zz, "phase"].append((at, data[1]))
        elif name in ("r016f", "r0176"):
            reads.append((at, zz, name, int.from_bytes(data, "little")))

    def nearest(at, zz, what):
        age, value = min(((abs((at - t).total_seconds()), v) for t, v in near[zz, what]), default=(MAX_AGE + 1, None))
        return value if age <= MAX_AGE else None
    return [r + tuple(nearest(r[0], r[1], w) for w in ("load", "valve", "phase")) for r in reads]


def main(path, everything):
    seen, table, failed = {}, rows(open(path, errors="replace")), Counter()
    for line in open(path, errors="replace"):
        if "ERR" in line or "[bus error]" in line or "signal lost" in line:
            failed[re.sub(r"^\S+ \S+ ", "", line.strip())[:110]] += 1
    for at, zz, name, value, load, valve, phase in table:
        state = (value, load, valve, phase)
        if everything or seen.get((zz, name)) != state:
            print(f"{at:%H:%M:%S} {zz} {name[1:]} = {value:<5} load {load} valve {valve} phase",
                  PHASES[phase] if phase is not None and phase < len(PHASES) else phase)
        seen[zz, name] = state
    for name in ("r016f", "r0176"):
        for zz in ("08", "18"):
            mine = [r for r in table if r[1:3] == (zz, name)]
            both = [r for r in mine if r[4] is not None]
            print(f"\n{name[1:]} at {zz}: {len(mine)} reads, {sum(bool(r[5]) for r in mine)} with the gas valve open;",
                  f"equal to the load {sum(r[3] == r[4] for r in both)} of {len(both)}")
            by = defaultdict(Counter)
            for r in mine:
                by[r[6]][r[3]] += 1
            for phase, values in sorted(by.items(), key=lambda x: (x[0] is None, x[0])):
                print(f"  phase {phase}: " + ", ".join(f"{v} ({n}x)" for v, n in values.most_common(12)))
    print("\nerrors:", dict(failed) or "none")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] == ["all"])
