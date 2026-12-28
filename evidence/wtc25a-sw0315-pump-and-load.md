# WTC 25-A (automat 03.15): pump signal, its range and the burner load, with P42 changed at the panel

Third-party data, `aghulas/weishaupt-ebus#21`, [comment of 2026-12-26, 15:01 UTC](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8096008380), and the
log its owner (BoomWizardry) attached; recorded with the reporter's consent. Nothing was read by this project. The owner changed one setting by hand at the panel; nothing was written on the bus.

## What

| Message (`ga315`) | Memory | Request | Coding | Hypothesis | Result |
|---|---|---|---|---|---|
| `AutomatPumpSignalRange` | RAM `0x89`, `0x8a` | `65 11 89` | `SCH`, `UCH`, % | h538 | confirmed: the lowest value followed P42 set at the panel; the highest equals P43 as read from the settings |
| `AutomatPumpSignal` | RAM `0xb3` | `ef 01 b3` | `UCH`, % | h530 | confirmed: at its low value it followed P42 set at the panel |
| `AutomatLoad` | XRAM `0xff07` | `e3 03 07` | `UCH`, % | h537 | confirmed by one panel comparison, I11 32 during a burner run |

## Equipment

The boiler of [wtc25a-sw0315-live-values.md](wtc25a-sw0315-live-values.md): WTC 25-A, software `0315`, hardware `0301`; room unit WCM-FS `9622` at `35`; no system manager. Definitions 4.7.1.

## How it was read

31 rounds of the same requests, about every 35 s, from 15:29:35 to 15:47:23 CET on 2026-12-26 (the last round is cut short). At about 15:37:03 the owner set P42 from 40 to 45 % at the
panel. The burner ran twice. The panel's I11 and I23 were read by hand during a burner run; which of the two, and when, is not recorded. The length byte ebusd prints in front of an answer is left out.

## Bytes beside the panel and the settings

| Message | Request | Answer | When | Decoded | Compared with |
|---|---|---|---|---|---|
| `AutomatPumpSignalRange` | `65 11 89` | `00 28 46` | P42 at 40 | 40, 70 | P42 40, P43 70 |
| `AutomatPumpSignalRange` | `65 11 89` | `00 2d 46` | P42 set to 45 at the panel | 45, 70 | P42 45, P43 70 |
| `AutomatPumpSignal` | `ef 01 b3` | `00 28` | burner off, P42 at 40 | 40 | P42 40 |
| `AutomatPumpSignal` | `ef 01 b3` | `00 2d` | burner off, P42 at 45 | 45 | P42 45 |
| `AutomatPumpSignal` | `ef 01 b3` | `00 46` | burner in operation | 70 | P43 70 |
| `AutomatLoad` | `e3 03 07` | `00 00` | burner off | 0 | Status 0 |
| `AutomatLoad` | `e3 03 07` | `00 20` | burner in operation | 32 | I11 32 |

## P42 changed at the panel

| | Before (15:29:35 to 15:36:45) | After (15:37:22 to 15:46:47) |
|---|---|---|
| P42 at the panel | 40 % | 45 % |
| `InstallerParameters`, P42 / P43 | 40 / 70 | 45 / 70 |
| `AutomatPumpSignalRange` | `00 28 46`: 40, 70 | `00 2d 46`: 45, 70 |
| `AutomatPumpSignal`, burner off, pump on | `00 28`: 40 | `00 2d`: 45 |
| slot `2a` (P42), `50 03` | `35 28 29 2b 14 14` | `35 2d 29 2b 14 14` |
| slot `2b` (P43), `50 03` | `35 46 2a 2d 28 28` | `35 46 2a 2d 2d 2d` |
| slot `2d` (P45), `50 03` | `35 0c 2b 32 04 04` | the same |

In the round of 15:36:45 the slots still gave 40 and `InstallerParameters`, read last, already 45. P43 was not read at the panel that day. The settings of this boiler that its owner had recorded give 70
([wtc25a-sw0315-third-party-reads.md](wtc25a-sw0315-third-party-reads.md), section 12), and I22 showed 70 with the burner in operation the evening before.

## Every state of the pump signal and of the load

| CET | Pump signal | Load | `2b` | `70 71` | Phase, load in the Status ebusd had cached |
|---|---|---|---|---|---|
| 15:29:35 | `3c`, 60 | `00` | `c4` | `00 00` | 0, 0 |
| 15:30:13 | `00`, 0 | `00` | `40` | `00 00` | 0, 0 |
| 15:30:47 to 15:33:45, 6 times | `28`, 40 | `00` | `40` | `00 00` | 0, 0 |
| 15:34:22 | `28`, 40 | `41`, 65 | `60` | `00 00` | 2, 72 |
| 15:34:57 | `46`, 70 | `20`, 32 | `63` | `33 48` | 6, 36 |
| 15:35:36 | `46`, 70 | `20`, 32 | `63` | `30 30` | 8, 82 |
| 15:36:10 | `28`, 40 | `00` | `40` | `00 11` | 0, 0 |
| 15:36:45 | `28`, 40 | `00` | `40` | `00 00` | 0, 0 |
| 15:37:22 to 15:40:20, 6 times | `2d`, 45 | `00` | `40` | `00 00` | 0, 0 |
| 15:40:54 | `2d`, 45 | `4e`, 78 | `63` | `7b 76` | 0, 0 |
| 15:41:31 | `46`, 70 | `20`, 32 | `63` | `30 30` | 6, 32 |
| 15:42:06 | `2d`, 45 | `00` | `40` | `00 25` | 0, 0 |
| 15:42:42 to 15:46:47, 8 times | `2d`, 45 | `00` | `40` | `00 00` | 0, 0 |

Every answer began with `00`. The load was read about 13 s after the pump signal, the cached Status some 20 s after the load, and the telegram in the cache can be up to 30 s older than that.

## Established

- **The range is P42 and P43 as in force**, first the lowest, then the highest.
- **The pump signal is the lowest value with the burner off**, except in the first two rounds (60 and 0, see "Inferred"), and the highest in each of the three rounds with the burner in operation. At the two starts (15:34:22, 15:40:54) it was still the lowest. It is what the automat asks of the pump, in percent, not a measured speed.
- **The load**: 32 in both burner runs, and I11 32 on the panel during one of them; 0 with the burner off.
- **Load and `Status` field `load`: the same quantity, in agreement at rest and in steady operation, never read at the same moment.** This log does not prove them identical:

  | `AutomatLoad` | Status in ebusd's cache |
  |---|---|
  | 65 at 15:34:35 | 72, phase 2, at 15:34:54 |
  | 32 at 15:35:13 and 15:35:48 | 36, phase 6, at 15:35:33; 82, phase 8, at 15:36:07 |
  | 78 at 15:41:07 | 0, phase 0, at 15:41:28 |
  | 32 at 15:41:44 | 32, phase 6, at 15:42:02 |
  | 0, burner off | 0 |

  They differ around the starts and the stop, where the load moves within seconds and the telegram is older than its reading: no contradiction. The agreement rests on the panel (I11 32 during a burner run, 32 read here), on the
  broadcast of the evening before (32 in phase 6, I11 32; [wtc25a-sw0315-live-values.md](wtc25a-sw0315-live-values.md)) and on the last run above.
- **Fan, for `AutomatFanSpeed`** ([wtc25a-sw0315-live-values.md](wtc25a-sw0315-live-values.md)): I23 144 beside 1440 1/min once more. Twice the first byte was 0 while the second still read 510 and
  1110 1/min, just after the burner had stopped: the second is the turning fan, the first the request.

## Inferred

- **60 % at 15:29:35** is P45, the pump rating for hot water (slot `2d`: 12 x 5 %). The changeover valve and the reason for this one round are not on record.
- **0 at 15:30:13**: the pump may have been off for a moment. The Status in the cache at 15:30:08 had it off; bit `40` of `AutomatOutputs`, the pump, was read set at 15:30:22, 9 s after the signal.
  No disagreement between the signal and the bit was seen.

## The slots of `50 03`: the lower bound of P43 follows P42

The last two bytes of slot `2b` (P43) went from `28 28` to `2d 2d` when P42 went from 40 to 45, while P43 stayed at 70. So the automat gives with P43 its lower bound, and that bound is the P42 in force.
In slot `2a` (P42) they are 20, in slot `2d` (P45) 4 x 5 = 20 %: neither moved. Why the byte comes twice is not known.
The owner also found at the panel that P42 moves in steps of 1 % and P45 in steps of 5 %, which fits the coding of P45 in five bits. No definition follows from this: the settings are read from the EEPROM blocks.

## The slots of `50 03` beside the menu of the panel (added 2026-12-27)

Comments of 2026-12-27, [08:44](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8116159607) and [09:38 UTC](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8117120503), same boiler
and same owner. The length byte is left out. The six bytes are read as: type, value, previous slot, next slot, lower bound twice.

| Slot | Answer | Value | Previous / next | On the panel |
|---|---|---|---|---|
| `0c` (P12) | `30 00 0b 0d 00 00` | 0 | P11 / P13 | shows 1 |
| `12` (P18) | `37 3c 11 15 fc fc` | `3c` | P17 / P21 | skipped |
| `14` (P20) | `37 00 11 15 fc fc` | 0 | P17 / P21 | P17 before it |
| `2c` (P44) | `35 04 2b 32 04 04` | 4 | P43 / P50 | skipped |
| `2d` (P45) | `35 0c 2b 32 04 04` | 12 | P43 / P50 | P43 before it |
| `47` (P71) | `25 01 46 49 fb fb` | 1 | P70 / slot 73 | skipped |
| `48` (P72) | `25 ff 46 49 fb fb` | `ff` | P70 / slot 73 | P70 before it, ESC after it |
| `49` (73) | `30 ff 49 0b 00 00` | `ff` | slot 73 / P11 | no parameter 73 |

The owner walked the menu both ways: P15 ↔ P17 ↔ P20, P43 ↔ P45, P70 ↔ P72 ↔ ESC ↔ P10 ↔ P11. It opens at P10.

- **The two middle bytes are the previous and the next slot of the menu.** They agree with the panel wherever its neighbour is on record: before P20 and P45, on both sides of P72.
- **A slot the panel skips answers with its own value and the other five bytes of the next visible slot.** Three pairs of three: P18 and P20, P44 and P45, P71 and P72. So the bound in the answer of a skipped slot is not its own.
- **Slot 73 behaves as the position of ESC.** Its neighbours, 73 and 11, are those of P10 in the menu, as if the rule above went round to the start. Slot `0a` was then expected to answer `30 xx 49 0b 00 00`, and it does:
  `30 31 49 0b 00 00` (next section). The same bytes as slot 73 came for a request of slot 1 ([wtc25a-sw0315-third-party-reads.md](wtc25a-sw0315-third-party-reads.md), section 8), whose next visible slot is P10 too. That the
  automat means ESC by 73 is read from this, not stated anywhere.
- **P12 is a list, and `00` is its entry 1**, as in the vendor's tool for software 12.00
  ([vendor-tool-wtc-a-settings-coding-2026-12-24.md](vendor-tool-wtc-a-settings-coding-2026-12-24.md)).

### All 36 slots the owner read

Comment of 2026-12-27, [10:32 UTC](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8118151832), read before P42 was changed. The panel column was checked by the owner against a video of the whole menu, P10 to ESC. The
length byte `06` is left out.

| Slot | Answer | Panel |
|---|---|---|
| P10 | `30 31 49 0b 00 00` | 1AP |
| P11 | `30 01 0a 0c 00 00` | E |
| P12 | `30 00 0b 0d 00 00` | 1 |
| P13 | `30 04 0c 0e 00 00` | 4 |
| P14 | `30 01 0d 0f 00 00` | 1 |
| P15 | `30 00 0e 11 00 00` | 0 |
| P17 | `30 01 0f 14 00 00` | 1 |
| P18 | `37 3c 11 15 fc fc` | skipped |
| P20 | `37 00 11 15 fc fc` | 0 |
| P21 | `30 00 14 16 00 00` | 0 |
| P22 | `f0 19 15 17 04 04` | 12.5 |
| P23 | `36 05 16 1e f6 f6` | 5 |
| P30 | `36 08 17 1f 08 08` | 8 |
| P31 | `36 46 1e 20 0c 0c` | 70 |
| P32 | `36 04 1f 21 01 01` | 4 |
| P33 | `36 78 20 22 50 50` | 120 |
| P34 | `b2 05 21 23 00 00` | 5 |
| P35 | `75 20 22 24 0a 0a` | 16.0 |
| P36 | `35 20 23 25 20 20` | 32 |
| P37 | `35 5a 24 26 20 20` | 90 |
| P38 | `35 5a 25 27 20 20` | 90 |
| P39 | `25 ff 26 28 fb fb` | -0.1 |
| P40 | `30 00 27 29 00 00` | 0 |
| P41 | `32 03 28 2a 01 01` | 3 |
| P42 | `35 28 29 2b 14 14` | 40 |
| P43 | `35 46 2a 2d 28 28` | 70 |
| P44 | `35 04 2b 32 04 04` | skipped |
| P45 | `35 0c 2b 32 04 04` | 60 |
| P50 | `37 14 2d 33 0a 0a` | 20 |
| P51 | `37 05 32 34 03 03` | -5 |
| P52 | `32 32 33 35 09 09` | 50 |
| P53 | `37 0f 34 46 05 05` | -15 |
| P70 | `53 09 35 48 09 09` | `---` |
| P71 | `25 01 46 49 fb fb` | skipped |
| P72 | `25 ff 46 49 fb fb` | -0.1 |
| 73 | `30 ff 49 0b 00 00` | ESC after P72 |

- **The previous and next bytes give the whole menu.** Followed from P10 they pass through the 32 parameters the panel shows, in its order, then 73, and back to P10. No exception in the 33 visible positions.
- The last two bytes are equal in all 36.
- **The type byte alone does not give the scale or the sign.** Its low nibble goes with the unit (2 minutes, 5 percent, 6 degrees, 7 a difference or correction in K), as the owner noted. But `35` is 90 → 90 for P37 and 12 → 60 for P45,
  and `37` is 20 → 20 for P50 and 5 → -5 for P51. So a display built from this byte alone would be wrong. The high nibble is not explained: `75` and `f0` go with half steps (P35, P22), `25` with signed tenths (P39, P72).

No definition follows: the settings are read from the EEPROM blocks.

## Definitions

- `AutomatPumpSignalRange` and `AutomatPumpSignal`: public, read only, `ga315` to `ga315_5`.
- `AutomatLoad`: at `08` the public `Status` gives the load already, so the read is an alternate path at the level `service` (twin `Status`, field `load`). Public on `ga315_2` to `ga315_5`, where the
  broadcast is the manager's.
- The same names on `ga12` and `ga216` read other addresses or another software and stay hypotheses.

## Not verified

- One boiler, 18 minutes. No automat 03.15 was read at `18`, `38`, `78` or `f8`.
- The load and the Status read at the same moment.
- The load beside the panel: one value, its time not recorded. The values of the start, 65 and 78, have none.
- The pump signal beside I22: not compared at the same moment.
- P43 changed at the panel; a boiler whose pump has no speed control.
- `AutomatOutputs` (h036), column `2b`: `c4` once, at 15:29:45: output MFA (`04`) and the pump on, valves off, and bit `80`, which the vendor tool does not name. The pump signal
  had been 60, the hot-water rating, 10 s before. The function of output MFA (P13) is 4, hot-water charging pump, on the two boilers of this software whose settings are on record
  ([wtc25a-sw0315-third-party-reads.md](wtc25a-sw0315-third-party-reads.md)), so the end of a hot-water charge would explain all of it; a charge recorded the day after shows the same bytes
  ([record](wtc25a-sw0315-hot-water-cycle-2026-12-27.md)). Nobody watched the output: it stays a hypothesis.
  `60` at 15:34:32, before the valves opened: bit `20` came on ahead of them, so it is not a valve.
- `AutomatFanPWM` (h451) was read too, `00`, `2d`, `31` and `7b`; nothing stands beside it, and it stays a hypothesis.

- The slots of `50 03` of another software or series beside a panel.

## Date

2026-12-26; the slots beside the menu 2026-12-27.
