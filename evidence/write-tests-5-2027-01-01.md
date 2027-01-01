# Write tests on the boiler boost offset of the heating modules and the boiler sequences, fifth session, 2027-01-01

One setting the definitions only read, `BoilerMCBoostTemp` (register `ed 11`), written at `50`, `51` and `52`: changed by 0.5 K, read back, set back, read back. All three took it. On the same day the function of the input H1 of room unit 3 was set to its second value, with a visible effect. In the evening, with the burners off, the two places of each boiler sequence of the manager were swapped and set back: taken too.

**In the definitions (from 5.0.0):** `BoilerMCBoostTemp` of `em1`, `em2` and `em3` has a write line at the level `install`, 0 to 20 K in steps of 0.5 K: the range of the same setting of the room units (83277504 p. 60). `em4` to `em8` stay read only.
`BoilerSequence1First`, `BoilerSequence1Second`, `BoilerSequence2First` and `BoilerSequence2Second` of `ka` have one too, at the same level, with the two values written here, A and B: for a cascade of two boilers.

## Equipment

The installation of the [third session](write-tests-3-2026-12-27.md): a system manager WCM-KA (`15`), two room units WCM-FS (`35` and `75`; `f5`), two heating modules WCM-EM (`51`, `52`), two WTC-GB boilers. `50` is the direct circuit of the manager, not a third module. The software versions were not read again. Circuit 3 was heating, the burners were on.

## The boost offset

As in the sessions before, a program that can send only the telegrams of its table, with reads from `31` and writes from `ff`. Before the first line it listened for 180 s: 277 telegrams, none from `ff` or `31`, no fault in the state telegrams.

| time | message | read request | before | test write | acknowledge | read back | restoring write | acknowledge | read back | neighbours |
|---|---|---|---|---|---|---|---|---|---|---|
| 18:03:51 | `em1` BoilerMCBoostTemp | `ed 11 01` | `14 00` 2.0 | `80 11 01 19 00` 2.5 | `00` | `19 00` | `a8 11 01 14 00` | `00` | `14 00` | 5 unchanged |
| 18:05:26 | `em2` BoilerMCBoostTemp | `ed 11 01` | `14 00` 2.0 | `80 11 01 19 00` 2.5 | `00` | `19 00` | `a8 11 01 14 00` | `00` | `14 00` | 7 unchanged |
| 18:07:00 | `em3` BoilerMCBoostTemp | `ed 11 01` | `0a 00` 1.0 | `a4 11 01 0f 00` 1.5 | `00` | `0f 00` | `d4 11 01 0a 00` | `00` | `0a 00` | 5 unchanged |

Times are those at which a line was finished. The 65 settings watched held their values at 18:02:19, before the first line, and at 18:07:21, after the last. At 18:19, 12 minutes after the last write, the three and 58 others were as before.

**No effect was seen.** `HeatDemandTemp` of the manager read `a6 02` (67.8) before, during and after each of the three. The room units hold the same setting in registers of their own, and they were not touched: which copy the regulation uses is not established.

## The boiler sequences of the manager

Parameters 533 and 534: which boiler is first and which second in sequence 1 and in sequence 2. Each sequence was swapped as the vendor tool does it, the first place and then the second, two telegrams to `15` from `ff`, read back, and set back the same way.
The burners were off, as were the outputs MFA1 and VA, and the change of sequence stood on ByTime (531 = 2). Before the first write the bus was heard for 180 s: 262 telegrams, none from `ff` or `31`, no fault in the state telegrams.

| time | sequence | read requests | before | test writes | acknowledge | read back | restoring writes | acknowledge | read back | neighbours |
|---|---|---|---|---|---|---|---|---|---|---|
| 19:27:02 | 2: `BoilerSequence2First`, `BoilerSequence2Second` | `e9 d4 fd`, `b5 d5 fd` | `01 00` B, `00 00` A | `7c d4 fd 00 00`, `28 d5 fd 01 00` | `00`, `00` | `00 00` A, `01 00` B | `20 d4 fd 01 00`, `74 d5 fd 00 00` | `00`, `00` | `01 00`, `00 00` | 6 unchanged |
| 19:27:48 | 1: `BoilerSequence1First`, `BoilerSequence1Second` | `95 ca fd`, `c9 cb fd` | `00 00` A, `01 00` B | `d0 ca fd 01 00`, `84 cb fd 00 00` | `00`, `00` | `01 00` B, `00 00` A | `8c ca fd 00 00`, `d8 cb fd 01 00` | `00`, `00` | `00 00`, `01 00` | 6 unchanged |

The other sequence kept its places each time. The 65 settings watched held their values at 19:26:17, before the first line, and at 19:28:10, after the last. Between the two telegrams of a swap both places hold the same boiler; the manager took that, and no fault followed.
No burner started, and the state the manager and the boilers exchange (`50 14`) kept its form: the effect on the order in which the boilers start was not seen.

## The input H1 of a room unit: value 2 imposes the normal level

`InputH1Function` (P401) of `fs3` was written from 0 (standby with frost protection) to 2 (normal level) at 17:46, `ff f5 50 23 05 6c 5b 0a 02 00`, acknowledged and read back. The contact of the input was closed, the unit was in setback operation and a holiday was running.

| value | before | after |
|---|---|---|
| room setpoint | 8 | 21 |
| flow setpoint of the circuit | 18.1 | 59.8 |
| heat demand | 20.1 | 61.8 |

The circuit pump started. So value 2 imposes the normal level while the contact is closed, ahead of the operating mode and of the holiday. The operator had the setting put back to 0 the same evening: read as 0 at 18:55, with a room setpoint of 8 and a heat demand of 22.2 again.

## Not verified

- An effect of the boost offset of the modules: each test value stood for about a minute, and only the copy of the module was changed.
- The ends of its range; only 1.0 to 2.5 were written. The range is that of the room units, not of a form for the modules.
- Value 1 of `InputH1Function`.
- An effect of the boiler sequences: the burners were off. A swap while a burner runs was not tried, nor a value other than A and B, nor an empty place (240).
