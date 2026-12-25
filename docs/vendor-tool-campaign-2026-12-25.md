# Vendor tool on the simulator and its code: campaign from 2026-12-25

Two study tools: the vendor's service tool (build `b`) against `scripts/toolsim.py`, and the static
reading of its code (installer build). Rules: [vendor-tool-write-tests.md](vendor-tool-write-tests.md),
with the owner's decision of 2026-12-25 (Development menu and all writes allowed, simulator only).
Raw files: `out/toolsim/<series>/` of the main copy, not versioned.

The simulator proves what the tool sends and shows. A **setting** may be confirmed from it when a real
device has already answered that register at that address; a **state** or a **measured value** never.

## Order, by expected gain

| # | Work | Means | Expected | Status |
|---|---|---|---|---|
| 1 | Sort the open hypotheses: tool or code, real device, contradicted | desk | one class each | done, [triage](hypotheses-triage-2026-12-25.md) |
| 2 | Code: 5105 / 5107, P70 `---` of the WTC-GB and WTC-OB, S-code scales of the WTC-GB and WTC-A, fault counter keys, user settings, `ff ff` of the WCM-FB | code | codings to check on the simulator | done |
| 3 | Code: the Development windows, what each reads and writes | code | list of requests, new places | done |
| 4 | Series A, installation profile: 5105 / 5107, module and manager values | tool | settings confirmed | running |
| 5 | Series B, Development windows on a WTC-GB | tool | every window opened or a reason | boiler window read; step 15 (Development windows, read only) waits for the tool |
| 6 | Series C, WTC-A 12.00 and 03.15, WTC-OB: user settings, statistics, manufacturer tab | tool | coding of batch 11 | open |
| 7 | Series D, larger installations: cascades, address E, modules, remote controls, WCM-FB with modules | tool and bench | windows, addresses asked, profiles | tool open; bench: four large profiles pass |
| 8 | Records, hypotheses, definitions, bench, checks | desk | local branches ready | open |

## Series

Filled as they run.

- **Series A** (installation profile): connection proven, the tabs of a two-circuit room unit listed, no write.
- **Series A2** (same installation, the units at `35`, `75` and `f5` identified as hot-water modules): the tab "Engineer WW" opens; 5105 and 5107 written and read at `f5`, one telegram each, as
  predicted; 1712 and 1713 shown as three value pairs ([record](../evidence/legionella-solar-circulation-2026-12-25.md)). The unit at `35` does not get this
  tab even as a hot-water module. Then the same two boxes at `75` and at the manager `15`, written and put back as predicted: h495 to h497 proven. The
  tool shows no entry for a central room unit.
- **Series B** (one WTC-GB): the boiler window read, no write. P34 = 0 min and P38 = 100 % come from its memory, not from registers 323 and 345 (h421, h422 stay
  open). The end-user tab exists but its fields stay empty although the tool reads EEPROM 0x300 to 0x304 (h493 stays open). An access violation of the
  tool at the opening: a restart, which needs the owner's key, comes before the Development windows.
  The simulator stopped when the tool closed a connection at once (corrected); restarted on a fresh state, with a distinct value in each statistic
  counter, so that the EEPROM window shows its field order and byte order by itself.
- **Larger installations, bench**: files for WTC-A and WTC-OB as boilers B to E, boiler E and room units #5 to #8; every profile passes on both ebusd builds
  (72 runs).
- **Gaps found from the manuals** (D1, D2 and D5 of [installation-configurations.md](../evidence/installation-configurations.md)): one rule for a heating module
  at the address of room units 4 to 8; none is safe for room units 2 and 3, a stated limit ([record](../evidence/room-unit-or-module.md)); `ga306` under a manager is one too.
- **Code**: boiler windows ([record](../evidence/boiler-code-reading-2026-12-25.md), batch 12) and controllers with the Development windows
  ([record](../evidence/controller-code-reading-2026-12-25.md)).
