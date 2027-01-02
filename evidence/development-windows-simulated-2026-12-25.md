# Development windows of the vendor's tool on a simulated WTC-GB: reads and writes

## What

What the Development windows of the vendor's tool send to a boiler automat WTC-GB, software 11.04, and what they show. It checks the code reading of
[controller-code-reading-2026-12-25.md](controller-code-reading-2026-12-25.md). **No definition comes from this record**: every write below is a
service or factory function and is never to be copied into the definitions.

## Conditions

WCM-Diagnose, build `b`, against `scripts/toolsim.py`, 2026-12-25; one boiler automat at `08`, nothing else. No real device was connected: the tool's
tree showed the PC and one boiler, and the counters showed the made-up values seeded beforehand. One Write per step, the state saved before each.
The bytes prove what the tool sends and shows, never what an automat accepts.

## Reads

| Window | Request | Shown |
|---|---|---|
| EEPROM, statistics | EEPROM `0x192` to `0x1ed`, 10 bytes a time | 44 counters, each with the seeded value |
| EEPROM, FS and NFS settings | EEPROM `0x02` to `0x18`, `0x1b` to `0x51` | one field per byte, unscaled |
| EEPROM, BCC-ID | EEPROM `0xa3` to `0xa5` | three separate bytes |
| EEPROM, ion calibration | RAM `0x5f`, EEPROM `0xa9` to `0xac` | a live value and two pairs, each a value and its complement |
| EEPROM, remaining memory | RAM and XRAM `0x00` to `0xff`, 12 bytes a time | list of addresses |
| Test data | EEPROM `0x1ee` to `0x1f6` | five fields, below |
| Variables | nothing on opening | window opens |
| System time, data logger | nothing | empty |
| CM controller | nothing | does not open: a check error, then an access violation of the tool |

**Statistics.** 35 counters of two bytes from `0x192`: wrong addresses, unknown fault codes, then 33 fault counters. Then `0x1d8` and `0x1d9` one byte
each, `0x1da`, `0x1dd`, `0x1e0`, `0x1e3` and `0x1e6` three bytes each, `0x1e9` two, `0x1eb` three. All low byte first, no factor. Each of the 35 held
a different value (266 to 300 low byte first, 2561 and up the other way) and showed 266 to 300 in memory order. This is the layout the definitions
already use. For h494 it confirms place, width and byte order; the counters of a real boiler were 0, so the hypothesis stays open.

## Writes

| Step | Action | Sent to the automat |
|---|---|---|
| 18 | boiler window, End user: two setpoints and winter, Write | **nothing**: two reads only, although the Write button went grey |
| 19 | EEPROM, NFS settings: service interval 40 to 41 | the whole block `0x1b` to `0x51`, 11 telegrams of up to 5 bytes, check byte last; only `0x24` and `0x51` changed |
| 20 | Test data with the check field empty | nothing: the tool refuses an empty field |
| 21 | Test data, five fields | the whole block `0x1ee` to `0x1f6`, 3 telegrams, then a read |
| 22 | Test data, clear statistic | zeros over `0x192` to `0x1ed`, 31 telegrams; nothing else changed |
| 23 | Test data, Reset without the statistic and without the key number | **nothing**: a list index error of the tool, whose later reads did not reach the bus either |

- No write asked for a confirmation. Each telegram was `50 01` to the master address `03`; the simulator answered `50 02` `01 00`.
- The check bytes of steps 19 and 21 (`92`, `ba`) follow the rule of [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md).
- Step 18: the third row of the End user tab, the hot-water setpoint, stays grey, and the access violation on opening comes back on a freshly started
  tool. It belongs to this window, as [vendor-tool-write-tests.md](../docs/archive/sessions-2026-12/vendor-tool-write-tests.md) (W6) had read in the code. h493 cannot be shown on this tab.
- After step 23 the tool sent nothing more. On a new connection it sent its waiting requests at once and never asked for the transparent mode, without
  which the simulator ignores bus telegrams: the bus scan found nothing. What a real adapter would have done is not known.

## Test-data block, EEPROM `0x1ee` to `0x1f6`

| Bytes | Content |
|---|---|
| `0x1ee`, `0x1ef` | build state, a letter and two numbers of two digits: `0x1ee` = letter (A is 1) x 8 + first number / 8; `0x1ef` = remainder x 32 + second number, counted from 95 |
| `0x1f0` | index in a list of makes |
| `0x1f1`, `0x1f2` | variant, two numbers of two digits |
| `0x1f3` to `0x1f5` | unit number, low byte first; the tool adds 84000000 to some values (1234567 did, 328707 did not) |
| `0x1f6` | check byte |

`11 22` was predicted as B0997 from the code and shown so; C2604 was written as `1b 49`, as predicted. That the two numbers are a week and a year is
an assumption. The block identifies one unit: it is not proposed as a definition.
