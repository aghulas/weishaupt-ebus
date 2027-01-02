#!/usr/bin/env python3
"""Check and synchronize shared modules between ha-weishaupt and weishaupt2mqtt.

  scripts/sync_shared.py [--check | --sync-from ha|w2m] [--ha PATH] [--w2m PATH]

Exact-parity files (kept byte-for-byte identical): check_core.py, report_core.py.
--sync-from copies them from the named side to the other: the side is named, never guessed
from file dates, which a checkout resets.
With --check (default), exits 1 if any exact-parity file differs.
"""
import argparse
import os
import shutil
import sys

EXACT_PARITY = ("check_core.py", "report_core.py")
SHARED_NAMES = (
    "boiler_writes.py", "clock.py", "ebusd.py", "faults.py",
    "guard.py", "model.py", "programs.py", "writes.py",
)

DEFAULT_HA = os.path.expanduser("~/dev/ha-weishaupt/custom_components/weishaupt")
DEFAULT_W2M = os.path.expanduser("~/dev/weishaupt2mqtt/src/weishaupt2mqtt")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verify exact-parity files (default)")
    mode.add_argument("--sync-from", choices=("ha", "w2m"), help="copy the exact-parity files from this side")
    ap.add_argument("--ha", default=DEFAULT_HA, help="path to ha-weishaupt component dir")
    ap.add_argument("--w2m", default=DEFAULT_W2M, help="path to weishaupt2mqtt package dir")
    args = ap.parse_args(argv)

    bad = 0
    for name in EXACT_PARITY:
        pa = os.path.join(args.ha, name)
        pb = os.path.join(args.w2m, name)
        if not os.path.isfile(pa) or not os.path.isfile(pb):
            print(f"MISSING {name}: ha={os.path.isfile(pa)} w2m={os.path.isfile(pb)}")
            bad += 1
            continue
        with open(pa, "rb") as fa, open(pb, "rb") as fb:
            same = fa.read() == fb.read()
        if same:
            print(f"OK      {name} (identical)")
        elif args.sync_from:
            src, dst = (pa, pb) if args.sync_from == "ha" else (pb, pa)
            shutil.copyfile(src, dst)
            print(f"SYNCED  {name}: {src} -> {dst}")
        else:
            print(f"DIFF    {name} (out of sync)")
            bad += 1

    for name in SHARED_NAMES:
        pa = os.path.join(args.ha, name)
        pb = os.path.join(args.w2m, name)
        if os.path.isfile(pa) and os.path.isfile(pb):
            with open(pa, encoding="utf-8") as fa, open(pb, encoding="utf-8") as fb:
                la, lb = len(fa.readlines()), len(fb.readlines())
            print(f"SHARED  {name}: ha={la}L, w2m={lb}L")

    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
