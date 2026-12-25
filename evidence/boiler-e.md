# Boiler E of a cascade without a system manager (`f3` / `f8`)

## What

Files for the fifth boiler address: `f8.w.bc5.SW1104` (WTC-GB), `f8.w.ga12_5.SW1200` and `f8.w.ga315_5.SW0315` (WTC-A), `f8.w.ob_5.HW5103`
(WTC-OB). Read only. Each lists the shared part of its automat ([mixed-cascades.md](mixed-cascades.md)); `bc3`, `bc4` and `bc5` now share theirs (`bc_inc`), the CSV
of `bc3` and `bc4` unchanged.

## How it was established

Nothing was read from or sent to a bus. **No boiler has answered at `f8`.**

- *Address.* P12 = E is master `f3`: gateway manual 83272304, pp. 7 and 40. The slave `f8` is the plus-5 rule
  ([larger-cascades.md](larger-cascades.md), section 1), and the address the vendor's tool uses for automat E
  ([vendor-software-analysis.md](vendor-software-analysis.md)).
- *When it exists.* The WCM-KA drives four boilers, A to D (83258404 p. 8). E stands in a cascade driven by the gateway or an external
  controller (83272304 pp. 7, 8, 39).
- *Reads.* The same grounds as for boilers C and D: the requests do not carry the bus address, and the automat is selected by its scan.

## Who sends the status and the demands there

| Telegram | Under a WCM-KA | Without one |
|---|---|---|
| Heat demand `05 07`, `10` → boiler | the manager, on record for `03` and `13` | the gateway takes master `10` and drives the boilers (83272304 pp. 8, 39); **no telegram of it is on record**, its layout is not known |
| Status `50 0a`, `f1` → all | the manager | a single boiler sends it; **which of several does is not on record** |
| Status and load `50 0a`, `05 04`, boiler → `10` | each boiler, on record for `03` and `13` | not on record |

So the files at `f8` hold no passive message, and `15.w.ka` gets none from `f3`. `broadcast/KaStatus` still takes a status from any sender.

**Level.** Public, on the same grounds and with the same reserve as boilers B to D.

## Not verified

Any answer at `f8`; the vendor's tool stopped at the fourth boiler or not in a scan of five
([controller-code-reading-2026-12-25.md](controller-code-reading-2026-12-25.md)); everything in the last column above.

## Date

2026-12-25.
