# Vendor tool on the simulated bus: the settings of a WTC-A 12.00, 03.06 and 03.15, 2026-12-24

## What

What the vendor's service tool shows for the block of stored settings of a WTC-A automat, software 12.00, with three
sets of bytes. The tool read `scripts/toolsim.py`, not a boiler: this establishes the **place and coding of a setting in the
vendor's software**, not a state or an answer of a real automat. The expected values were written down before the run
([wtc-a-stored-settings-map.md](wtc-a-stored-settings-map.md)).

## How

- Profile of the WTC 45-A of [wtc45a-third-party-data.md](wtc45a-third-party-data.md) (scan `SW=1200;HW=0401`). Set A is the
  block recorded on that boiler; B and C change every byte below; A was read again at the end and gave the same screen.
- Bytes `0x17` to `0x3b`; the check byte `0x3c` was `c8`, `e8` and `1b`, and the tool showed no check error:

```
A: 4e 03 e5 82 83 44 44 ff 03 32 5a 60 14 ff fd 00 1e 37 04 44 0f 1c 19 00 ba 20 29 81 3c 1e 78 ba 08 2d d0 e5 44
B: 4e 03 97 82 83 44 44 ff c5 32 5a 52 0b ff 04 00 0a 37 04 47 05 1c 09 ff ba 0b eb 1a 23 0a 50 99 14 14 f8 31 65
C: 4e 03 f9 82 83 44 44 ff 4a 32 5a a7 1e ff 0a 00 3c 37 04 41 14 1c 50 03 ba 3e 50 53 50 32 64 e0 28 1e f0 b5 07
```

- The tool read the stored copy (EEPROM) in four requests: five bytes from `0x17` (ID `09 e3 06 f1 03 0d 06 00 42 17`, together with
  one other byte), then `03 d8 b2 1c`, `03 ec b2 28` and `03 7c 82 34`. It wrote nothing.
- The window had stopped with "Error during data transfer" on 2026-12-18: the simulator then left RAM bytes unanswered.

## Result

All 31 settings showed the expected value for all three sets.

| Setting | EEPROM | Shown for A | Shown for B | Shown for C |
|---|---|---|---|---|
| P11 type of gas | `0x19` bits 4-5 | natural gas (E) | liquid gas (F) | natural gas with flue gas damper (EA) |
| P71 eBUS supply | `0x19` bit 6 | 1 | 0 | 1 |
| P34 burner lock, min | `0x19` bits 0-3 | 5 | 7 | 9 |
| P40 continuous pump run | `0x1f` bit 7 | 0 | 1 | 0 |
| P21 building weighting | `0x1f` bit 6 | 0 | 1 | 1 |
| P41 pump run-on, min | `0x1f` bits 0-5 | 3 | 5 | 10 |
| P45 pump rating, hot water, % | `0x22` bits 3-7 | 60 | 50 | 100 |
| P51 switching difference, hot water, K | `0x22` bits 0-2 | -3 | -5 | -10 |
| P50 flow excess, hot water, K | `0x23` | 20 | 11 | 30 |
| P39 O2 correction | `0x25` | -0.3 | 0.4 | 1.0 |
| P52 maximum load time, min | `0x27` | 30 | 10 | 60 |
| P44 separator control | `0x2a` bits 0-3 | 4 | 7 | 1 |
| P53 hot-water setback, K | `0x2b` | -15 | -5 | -20 |
| P22 heating curve slope | `0x2d` | 12.5 | 4.5 | 40.0 |
| P20 outside sensor correction, K | `0x2e` | 0 | -1 | 3 |
| P35 start gas quantity, % | `0x30` | 16.0 | 5.5 | 31.0 |
| P17 input H2 | `0x31` bits 0-2 | 1 | 3 | 0 |
| P23 system frost protection, °C | `0x31` bits 3-7 | 5 | -3 | 10 |
| P15 input H1 | `0x32` bits 0-2 | 1 | 2 | 3 |
| A13 maximum spread, K | `0x32` bits 3-7 | 28 | 15 | 22 |
| P18 special level, °C | `0x33` | 60 | 35 | 80 |
| P70 service interval, h | `0x34` | 3000 | 1000 | 5000 |
| P33 flue gas cut-out, °C | `0x35` | 120 | 80 | 100 |
| A8 load at ignition, % | `0x36` | 73.0 | 60.2 | 87.9 |
| P30 minimum flow temperature, °C | `0x37` | 8 | 20 | 40 |
| A7 maximum spread flow/flue gas, K | `0x38` | 45 | 20 | 30 |
| A9 flow gradient, K/s | `0x39` | 3.0 | 0.5 | 1.0 |
| P72 O2 correction, lower limit | `0x3a` bits 4-7 | -0.2 | 0.3 | -0.5 |
| A12 | `0x3a` bit 2 | 1 | 0 | 1 |
| P13 output MFA | `0x3b` bits 0-3 | 4 | 5 | 7 |
| P14 output VA | `0x3b` bits 4-7 | 4 | 6 | 0 |

Bytes left as recorded in all three sets, shown as: P31 78, P32 3, P36 27.0, P37 100.0, P38 100.0, P42 50, P43 90, A1 130, A2 3, A3 32,
A10 5580, A11 27.0. P12 showed 1 for `0x26` = `00`.

**Lists** (all entries, in our words):

| Setting | Entries |
|---|---|
| P13, P14 | 0 valve for liquid gas, 1 lockout signal, 2 feed pump before the hot-water branch, 3 feed pump after it, 4 hot-water charging pump, 5 hot-water circulation pump, 6 heating circuit pump by the programme of the remote control, 7 pump controlled by remote control 1 |
| P15 | 0 heating circuit release, 1 heating circuit setback / normal, 2 not used, 3 standby with frost protection |
| P17 | 0 hot-water release, 1 hot-water setback / normal, 2 heating with special level, 3 emergency stop |

P16 is not on this tab. P18, P20 to P23, P38, P42 to P45, P50 to P53 and P71 were greyed: the tool decides that from other settings,
the value shown followed the bytes all the same.

## Software 03.06

The same three sets, in the same bytes, on a simulated unit that identifies itself as a WTC 15 with software 03.06 (the profile
`wtc15a-0306`, its block of settings replaced by the test sets): all 31 settings showed the same values as in the table above, and
the bytes left as recorded the same values too.

- The tool read the block at the same place in four other requests: `05 6f 03 27 82 17` (nine bytes from `0x17`, with one other byte),
  `03 e4 b2 20`, `03 e8 b2 2c`, `03 f8 42 38`. No check error with the same check bytes.
- Greyed there: P18, P20 to P23, P42 to P45, P71, A12 and A13.
- The set A is the block of the WTC 45-A, not of a 03.06 boiler: this shows the coding, not a real 03.06 block.

## Definitions taken from this record

Read only, after 4.5.0. A setting a message of the same file already reads is not read a second time.

| Software | Already read | Added | Message, request | Level |
|---|---|---|---|---|
| 12.00 (`ga12`) | P11, P34, P41 | P21, P39, P40, P45, P50, P51, P52 | `InstallerParameters8`, `d8 b2 1c` | public |
| | | P15, P17, P18, P20, P22, P23, P35, P44, P53, A13 | `InstallerParameters9`, `ec b2 28` | public |
| | | P13, P14, P30, P33, P70, P72, A7, A8, A9, A12 | `InstallerParameters10`, `7c 82 34` | public |
| | | P71 | `InstallerParameters11`, `a1 02 19` | public |
| 03.06 (`ga306`, at `f6`) | P20, P34, P41, P50, P51, P52, P53 | P11, P21, P40, P71 | `InstallerParameters12`, `dd b2 19` | public |
| | | P22, P39, P44, P45 | `InstallerParameters13`, `e6 b2 22` | public |
| | | the other sixteen, `0x30` to `0x3b` | `InstallerParameters14`, `f4 b2 30` | hypothesis h444 |
| 03.15 (`ga315`) | P20, P30, P41 | P11, P32, P34, P71 | `InstallerParameters0` (had P31), `23 32 17` | public |
| | | P38, P39, P45, P50, P51 | `InstallerParameters` (had P42, P43), `df b2 1b` | public |
| | | P21, P40 | `InstallerParameters4` (had P41), `a7 02 1f` | public |
| | | P15, P17, P23, P35, A13 | `InstallerParameters2` (had P20), `e3 b2 27` | public |
| | | P13, P14, P72, A7, A9, A12 | `InstallerParameters3` (had P30), `f7 b2 33` | public |
| | | P44, P52, P53 | `InstallerParameters15`, `e4 b2 20` | public |
| | | P18, P22, P33, P70, A8 | `InstallerParameters16`, `e8 b2 2c` | public |

- **Why public**: the coding is the tool's, and real bytes of that software are on record at each address (the dumps of the
  WTC 45-A for 12.00; `0x17` to `0x2e` of a WTC 15-A for 03.06). `0x30` to `0x3b` of a 03.06 automat are on no record.
- **The requests**: `d8 b2 1c`, `ec b2 28` and `7c 82 34` are the tool's own to 12.00. The four others are not on
  record from anyone; those to 03.06 keep the area and length that automat answered. **None of the seven (12.00 and 03.06) had been seen answered by a
  real automat on 2026-12-24**, so there was no fixture for them: a fixture is a recorded telegram. On 2026-12-25 a WTC 15-A 03.06 answered
  `InstallerParameters12` and `13` ([record](wtc15a-sw0306-third-party-reads.md), section 3e). `f4 b2 30` and the four of 12.00 are still
  unanswered.
- **03.15**, added after the run of the section below: public, since the whole block of a WTC 25-A is on record. P32 and P38,
  outside the 31, are added too (30 in all): the tool showed them for the recorded bytes, their coding is that established on 03.06.
  The new fields stand after those a message had, so that these keep their position; what lies in front is in two messages of
  their own, the tool's requests to this software. `df b2 1b`, `e3 b2 27` and `f7 b2 33` were answered by that boiler; `23 32 17`,
  `a7 02 1f`, `e4 b2 20` and `e8 b2 2c` were not seen answered. Fixture: `df b2 1b` only, the status byte of the two other
  answers not being on record.
- **Check of the definitions, not a reading**: ebusd was given the sets A, B and C cut to these requests, and for 03.06 the bytes of
  its two recorded answers, for 03.15 the recorded block. Every field gave the value of the tables; A8 shows the whole percent of the panel
  (60 and 88) where the tool shows 60.2 and 87.9, as the ratings P36 to P38 do.
- A12 is a bit the tool names by two abbreviations only: read as 0 or 1, meaning not established. P44: the "off" of the manual was not
  shown by any set. `0x2a` has another use on a combi boiler.

## Software 03.15

On the profile `wtc25a-0315-wrsol`, with the whole EEPROM `0x00` to `0xdf` of the WTC 25-A of
[second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md) (section 7): the first set is that boiler's own block, check byte `dd` as
recorded; sets B and C are those above. The values for the real block were written down before the run
([W5](../docs/archive/sessions-2026-12/vendor-tool-wtc-a-fb-session.md)). **All were shown as predicted**, and B and C as in the table above:

| Setting | Shown | Setting | Shown | Setting | Shown | Setting | Shown |
|---|---|---|---|---|---|---|---|
| P11 | natural gas (E) | P23 | 5 | P44 | 4 | P72 | 0.2 |
| P13 | 1 | P30 | 41 | P45 | 60 | A7 | 45 |
| P14 | 1 | P31 | 44 | P50 | 20 | A8 | 82.0 |
| P15 | 1 | P33 | 120 | P51 | -3 | A9 | 1.0 |
| P17 | 1 | P34 | 5 | P52 | 30 | A12 | 0 |
| P18 | 60 | P35 | 16.0 | P53 | -15 | A13 | 24 |
| P20 | -1 | P39 | 0.4 | P70 | 3000 | | |
| P21 | 0 | P40 | 1 | P71 | 1 | | |
| P22 | 12.5 | P41 | 3 | | | | |

- Also shown for that block: P32 3, P36 32.0, P37 60.2, P38 100.0, P42 60, P43 70, A1 110, A2 2, A3 32, A10 4500, A11 32.0.
- P20, P30, P31, P36, P37 and P41 agree with what the boiler's owner had read on its display.
- The tool read the block in the four requests it uses for 03.06. No check error; it wrote nothing.

## Not verified

- No boiler was read or written. Of the recorded set, the owner of the boiler gives P31, P32, P34, P37, P41, P42 and A8 as panel values.
- P60 to P62 (combi variant) were not shown on this unit; `0x2c` was not changed.
- The scale of A10 and P36 to P38 was seen for the recorded bytes only.

## Equipment

The simulated bus; the tool's windows of a WTC 45 with software 12.00 and of a WTC 15 with software 03.06 and 03.15.

## Date

2026-12-24.
