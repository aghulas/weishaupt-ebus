# Triage of the open hypotheses, 2026-12-25

The 224 entries of `hypotheses/records.toml` open on 2026-12-25 (h001 to h497), one class each; batch 12, added the same day, follows below. It extends the review of
2026-12-24 ([hypotheses-revue-2026-12-24.md](hypotheses-revue-2026-12-24.md)) to h445–h497. Rule used:
the vendor's tool or its code settles the **coding of a setting** when a real device has already answered that
register or byte at that address; a **state**, a **measured value** or a **counter** needs a real read.

| Class | Meaning | Hypotheses | Number |
|---|---|---|---|
| T | the tool on the simulator, or its code, can settle it: a setting whose place a real device answered | h421, h422, h493, h495, h496, h497 | 6 |
| O | a read on the test installation, in a state to wait for or provoke | h010, h012, h019, h020, h021, h026, h027, h028, h494 | 9 |
| E | a read on a known contributor's installation | h031–h053, h055, h432, h433, h435, h443–h479 | 64 |
| B | an oil boiler WTC-OB, read after a known event | h480–h492 | 13 |
| F | a remote control WCM-FB 26.xx: one short read each | h300–h419 | 120 |
| X | equipment nobody identified has | h006–h009, h022, h029, h054, h428, h429, h439, h440, h441 | 12 |
| C | contradicted | none | 0 |

## Batch 12, added the same day (h498 to h532)

| Class | Hypotheses | Number |
|---|---|---|
| E | h498–h515, h524, h525, h527–h530: the WTC-A | 24 |
| B | h516–h522: the WTC-OB, read beside the panel | 7 |
| O | h523: the burner cycle lock of a WTC-GB, after a burner stop | 1 |
| X | h526 (a WTC-GB that heats a tank itself), h531, h532 (a room unit beside a solar controller) | 3 |

## Batch 13, added the same day (h533 to h540)

h533 to h538, the WTC-A: class E (6), with row 4 below. h539 and h540, the WTC-OB: class B (2), with row 8, beside I29 and I35.

## What to ask, and from whom

ebusd started with `--accesslevel=NOT_YET_CONFIRMED`; the reads are `ebusctl read -f -v -c <circuit> <message>`. All are reads. The order is
the gain for one exchange: what a panel shows at the same moment comes first.

| # | Owner of | Reads | Beside it, from the panel | Settles |
|---|---|---|---|---|
| 1 | WTC-A 12.00 or 03.15 | `FaultHistoryPointer`, `FaultHistoryEntry1` to `6` | the fault memory: number, I16, I30, I31, I33, I34 of each entry | h498 to h511 |
| 2 | the same | `UserSettings` | the user settings: flow, hot-water and room setpoints, summer/winter changeover | h468, h479 |
| 3 | the same | `TotalCounters`, `AutomatServiceHours` | I42, I43, hours since the last service | h465, h467, h476, h478 |
| 4 | the same, burner on, then off | `AutomatIonisation`, `AutomatFanSpeed`, `AutomatSetpoints`, `AutomatDHWTemp`, `AutomatOutputs`, `AutomatIgnition`, `AutomatIonisationSetpoint` | I10, I32, I34, the fan speed, the pump running or not | h031 to h055 and h445 to h457 in large part, h527, h529 |
| 5 | the same, just after a burner stop | `AutomatCycleLock` twice, a minute apart | P34 | h524, h525 |
| 6 | WTC-OB | `UserSettings` | the user settings, and winter or summer operation | h516 |
| 7 | the same | `InstallerParametersA` | the parameters A4 to A40 the installer level shows | h517 |
| 8 | the same, burner on, then off | `AutomatOutputs`, `AutomatInputs`, `AutomatPumpOutputs`, `AutomatFanSpeed`, `AutomatSupplySetpoint` | I21, I24, I27, I28, fan speed | h518 to h522 |
| 9 | the same, now and after a known fault | `FaultCounterGroup1` to `12`; `StartStatistics` before and after a mains switch-on | the fault number | h480 to h492 |
| 10 | WCM-FB 26.xx | the `Fb…` messages of `fs1` or `fs2`, one pass | the same settings on the remote control | h300 to h419 |
| 11 | room unit beside a solar controller | `SolarYieldDHW`, `SolarYieldDHWCondition` | parameter 611 | h531, h532 |

The manufacturer settings of the WTC-A (h512 to h515) have no panel value: one read whose check byte fits settles the place, not the scales.
Settled later the same day: h019, h020 and h421 ([record](../../evidence/heating-run-readings-2026-12-25.md)).
On the test installation: h010, h012, h021 and h026 to h028 wait for a state, h494 for a counter that is not 0.
Corrected on 2026-12-27: h526 was already answered on this installation, 50 and 8 °C beside the manager's telegram, and is confirmed
([record](../../evidence/heat-demand.md)). h523 cannot be settled there: P34 is off on both boilers, so it needs a WTC-GB with P34 set (class X).

