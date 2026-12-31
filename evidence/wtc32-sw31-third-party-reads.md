# WTC 32, software 3.1: the memory layout of the 03.15 file on a second size of boiler

Third-party data from a public thread on the Symcon forum, [topic 30590](https://community.symcon.de/t/30590), posts 43, 51, 52, 54, 55, 64, 73, 78 and 85 (2016-12-25 to 2017-01-17). The author ran
the vendor's service tool on the automat of a WTC 32 and wrote the telegrams into a workbook. Nothing was read by this project. The thread states no licence, so no file or table of it is copied here:
only bytes, and our own reading of them. The same workbook holds an oil boiler: [wtc-ob45-sw0200-third-party-reads.md](wtc-ob45-sw0200-third-party-reads.md).

## What

`08.w.ga315.SW0315` so far rested on WTC 15-A and 25-A. This automat gives sensible data at the places the file expects, for settings, live values, totals, fault counters and fault history. Three of its
answers are to the very requests of the file: `UserSettings`, twice, `InstallerParameters15` and `InstallerParameters16`. **No definition changes and no hypothesis is confirmed**: no value of the
panel is on record beside an answer. The tool's window has since been filled with these bytes: see "In the tool's window".

Two things are new:

- `UserSettings` was answered with the summer/winter bit at 0 and at 1, for the first time on a real automat;
- the byte the definitions call "burner hours of the day" (h477) reads 99 here. It is I41, see below.

## Equipment

WTC 32, gas; software 3.1 as the author read it (info value I44); the tool opened its table `0003362`. The answer to an identification is not in the thread.

**Is it 03.15?** Not known. A WTC 25-A with software `0315` also shows I44 3.1 ([record](wtc25a-sw0315-live-values.md)), so the panel leaves out the last digit: 3.1 stands for `0310` to `031f`. ebusd
loads our file for `0315` only.

**The automat was on a table, not on a heating system.** The author built the supply voltages for the board (post 51) and wrote that they had a version 3.1 lying there (post 54). The data agree: outside and hot-water
sensor read -40 °C, the flow 25 °C, the flue gas 24 °C, and a fault 30 (boiler or flow sensor) is pending.

## How it was read

Vendor's service tool, version 5.5.12; the author's own controller logged the bus. Request to `08`, service `50 00`. The sheet was first posted 2016-12-29; the bytes are the same in the four versions of it that
were compared. Checked here:

- the Weishaupt check byte of all 28 requests, right in each;
- the length of all 29 answers against the bytes asked for;
- the check bytes the automat keeps over its settings, by the rule of [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md): manufacturer settings `0x01` to `0x13` (`95`), heating-specialist settings
  `0x17` to `0x3b` (`0f`), user settings `0x3d` to `0x42` (`03` and `87`). All four are right.

So the settings below are as the automat stored them, without a copying error.

## Answers to requests of the file

| Message | Request | Answer | Reads as |
|---|---|---|---|
| `UserSettings` | `c1 62 3d` | `00 2a 21 14 32 16 0f 03` | changeover 20 °C, hot water 50 °C, room 22 and 15 °C |
| `UserSettings` | `c1 62 3d` | `00 2a 21 94 32 16 0f 87` | the same, summer bit on |
| `InstallerParameters15` | `e4 b2 20` | `00 1e 50 60 14 ff 00 00 1e 37 04 44 0f` | P52 30 min, P44 4 K, P53 -15 K |
| `InstallerParameters16` | `e8 b2 2c` | `00 1c 19 00 c6 1a 28 60 28 09 78 9e 08` | P22 12.5, P18 40 °C, P70 off, P33 120 °C, A8 as raw `9e`, 62 % |

**The summer/winter bit.** Between the two answers only byte `0x3f` changed, `14` to `94`, and the check byte with it, `03` to `87`. The author did not know the rule of that byte (they noted it as a check byte of
unknown kind), so the second answer is the automat's own and not one made up for the tool. They name the bit 0 winter, 1 summer, as the tool did on the simulator
([record](wtc-a-user-settings-simulated-2026-12-26.md)), and the first two bytes, 42 and 33, flow setpoints for normal and setback operation.

## Other settings, read in blocks of another cut

`6f 03 27 82 17` gave `00 01 46 04 e5 6e 82 4f 4f ff 03`: the first data byte is XRAM `0x27`, the rest EEPROM `0x17` to `0x1f`. `f8 42 38` gave `00 2d e8 e1 11 0f`, `0x38` to `0x3c`. By the places of the definitions:

| Parameter | Byte | Reads as |
|---|---|---|
| P31, P32 | `46`, `04` | 70 °C, 4 K |
| P34, P11, P71 | `e5` | 5 min, natural gas, bus supply on |
| P41 | `03` | 3 min |
| P42, P43 | `1e`, `50` | 30 %, 80 % |
| P30, A7 | `08`, `2d` | 8 °C, 45 K |

The live values fit them: the range of the pump signal (RAM `0x89`, `0x8a`) is `1e 50`, P42 and P43, and both setpoints in force (`0x6e`, `0x6f`) are 8 °C, P30.

The manufacturer settings came in `c5 b2 01`, `00 31 57 b0 9e f8 d0 93 5f 0f 84 00 97`, and `a8 72 0d 02 00`, `00 04 03 81 ab 57 5e 4f 95 27` (`0x0d` to `0x14`, then `0x00`). The bytes at `0x03`, `0x05`, `0x07` to `0x09`, `0x0b`, `0x0c`, `0x0f` and `0x12` equal those of the WTC 25-A ([record](wtc25a-sw0315-hot-water-cycle-2026-12-27.md)).

## Live values

| Request | Answer |
|---|---|
| `a8 01 27 11 2b 01 28 11 20` | `00 14 4c 00 d0 77 50` |
| `c8 01 22 01 61 01 65 11 70 01 74` | `00 00 03 1e 00 00 00` |
| `d4 11 62 01 77 01 c4` | `00 00 00 00 03` |
| `a2 01 22 01 5b 11 5f 01 64 01 66` | `00 00 ff d8 18 7f 7f` |
| `ad 01 68 01 6a 11 6e 11 89` | `00 19 d8 08 08 1e 50` |
| `7e 01 b3 33 06` | `00 ff 00 00 00 00` |

- **Fault code** (h447, RAM `0x65`): `1e`, 30. In the list of the WTC-A that is the boiler or flow sensor ([record](wtc-a-fault-codes.md)). The counter of code 30 stands at 3.
- **As on the WTC 25-A with the burner off**: ionisation 3, its setpoint 3, gas signal 0, fan 0, `0x5b` `ff`, `0x64` and `0x66` `7f`. The last three are the sensors B11, B12 and B10; the same bytes on two boilers without them
  suggest "no sensor".
- `d8`, -40 °C, for the outside and the hot-water sensor: also what a WTC-OB gives for a missing hot-water sensor.

## Totals, fault counters, fault history

| Request | Answer | From EEPROM |
|---|---|---|
| `58 b2 9c` | `00 04 00 03 00 00 00 00 00 00 00 00 00` | `0x9c` |
| `6c b2 a8` | `00 00 00 00 00 00 00 00 00 00 00 00 00` | `0xa8` |
| `70 b2 b4` | `00 01 00 00 00 00 00 00 00 00 00 00 00` | `0xb4` |
| `04 b2 c0` | `00 00 00 00 00 00 00 00 00 03 00 06 00` | `0xc0` |
| `08 b2 cc` | `00 00 00 02 00 01 00 00 00 00 00 00 00` | `0xcc` |
| `1c b2 d8` | `00 02 00 00 00 48 00 03 00 63 3b 2c 00` | `0xd8` |
| `20 b2 e4` | `00 04 00 7b 02 00 40 00 e4 b2 00 63 31` | `0xe4` |
| `ec 22 f0 02 34` | `00 19 f5 01 09` | `0xf0`, then `0x34` |
| `6c 06 01 02 3c 62 00` | `00 06 0c 00 00 00 5e 55 03` | `0x13c`, then `0x100` |
| `73 06 01 92 07` | `00 d8 d8 00 0c 00 00 00 5f 5a 03` | `0x107` |
| `65 06 01 92 11` | `00 d8 d8 00 0c 00 00 00 5e 56 03` | `0x111` |
| `6f 06 01 92 1b` | `00 d8 d8 00 0c 00 00 00 5e 50 03` | `0x11b` |
| `51 06 01 92 25` | `00 d8 d8 00 0c 00 00 00 5e 56 03` | `0x125` |
| `5b 06 01 92 2f` | `00 d8 d8 00 0c 00 00 00 5e 34 03` | `0x12f` |
| `31 06 01 22 39` | `00 d8 d8 00` | `0x139` |

- **Totals** at the places of `TotalCounters` (`0xeb` to `0xf2`): 45796 h with the mains on, 12643 burner hours, 128281 burner starts. Plausible for a used boiler: the burner ran 28 % of the time, 10 starts an hour.
  The last of these bytes come from a request of its own.
- **Fault counters** at the places of h469 to h475: code 43 once, 30 three times, 24 six, 22 two, 21 one, 14 two, 12 seventy-two, 11 three, the others 0. The author's labels name the same code at every counter.
  They found them on their own, by feeding changed bytes to the tool.
- **Fault history** at the places of h499 and h506 to h511: pointer 6, and six entries, all code 12, no load, flow 94, 95, 94, 94, 94, 94 °C, flue gas 52 to 90 °C, ionisation 3. Code 12 is the warning for a flow of 95 °C, and by far the highest
  counter. Number, temperature and counter thus agree with each other, on fields that were placed from the tool's code alone.
- **Service hours** (h476): 4.

## "Burner hours of the day" is I41

`AutomatEventCounters` (h477) reads `63 3b 2c 00` here: 99, 59 and 44. The names came from the vendor's symbols, for the hours and the ignitions of a day. A day does not have 99 hours, nor the 166 and 167 the
WTC 25-A gave on 2026-12-27.

The panel of that same WTC 25-A showed I41 161 on 2026-12-25 at about 22:50 ([record](wtc25a-sw0315-live-values.md)). 166 in the afternoon of the 27th follows on from it. On the 03.06, I41 is one byte that
counts hours since a reset and starts again after 255 ([record](wtc15a-sw0306-third-party-reads.md)). The author here labels the two bytes I41 and I40 as well.

So `0xe0` is I41, and `0xe1`, in steps of 4, I40. The tool shows them so, see below. On the WTC 25-A twelve reads of 2026-12-27 agree with its panel of two days before, worked out over `TotalCounters` ([record](wtc25a-sw0315-counters-since-reset.md)).
Nobody has noted the two panel values beside a read yet. Since 2026-12-31 the message is called `Counters`, with the fields `BurnerHours` and `BurnerStarts`, and is public on the 03.15.

## In the tool's window

The bytes above were given to a simulated automat (`scripts/toolsim.py`, 2026-12-31, WCM-Diagnose, build `b`). Only the identification, `03 10` / `03 01`, is made up. The tool named it "WTC 32", software "3.1a".

- **Settings**: P11, P18, P22, P30 to P34, P41 to P44, P52, P53, P70, P71, A7 and A8 as read above, with no message about a check byte in the heating-specialist and user tabs.
- **User tab**: 42 and 33 °C flow, 22 and 15 °C room, 20 °C changeover, 50 °C hot water, winter. With the second answer only the operating mode changed, to summer.
- **Totals and history**: 45796 h, 12643 h, 128281 starts; the six entries of code 12 with their temperatures.
- **`0xe0` is shown as I41, 99, and `0xe1` as I40, 236**, which is 59 × 4. `0xe2` is the count of mains switch-ons, 44; `0x9c` is I45, 4.

So the tool itself names the two bytes I41 and I40, and the step of 4 is its own. The value of a panel beside a read is still missing.

## To decide

- **The summer/winter flag of `UserSettings` on the 03.15**, left out until now because the tool was not seen sending winter operation there. The bit was now read in both states on an automat with this layout.
  Its software is not known to be 03.15, and no panel value stands beside it.
- The two flow setpoints, 42 and 33 °C here, stay out: the tool was not seen sending them for the 03.15, and this read does not change that.

## Not verified

- The exact software and the hardware number; hence whether ebusd would load the file for this automat.
- Any value against a panel. The automat had no sensors, no gas and no flame: the live values say nothing about a running boiler.
- XRAM `0x27` (`01`), EEPROM `0x00` (`27`), `0x9e` (`03`), `0xe4` to `0xea` (`04 00 7b 02 00 40 00`) and RAM `0x74`: read, no meaning on record.
