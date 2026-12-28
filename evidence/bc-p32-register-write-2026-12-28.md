# bc1, bc2 — register write of P32 acknowledged and not taken, and the working copy of the settings, 2026-12-28

## What

1. **A register write `50 23` of register 34 (`FlowDifferential`, P32) to a WTC-GB 11.04 is acknowledged and changes nothing.** One write, one boiler, one value.
2. **The 55 bytes of the settings, EEPROM `0x1b` to `0x51`, stand a second time in RAM, `0xab` to `0xe1`** (`0x90` higher), check byte included. Seen identical on two boilers at rest.

No definition follows: `FlowDifferential` stays read only, and the copy has no message.

## Equipment

Two WTC-GB 250 (automat software 1104, `08` and `18`, circuits `bc1` and `bc2`) in cascade under a WCM-KA 3.0. Burners off, no hot-water charge, no fault. ebusd of the fork.

## The working copy

14:30 to 14:33, reads only (`50 00`, from `31`): 20 requests, five for each memory of each boiler.

| Boiler | Memory | Requests | Check byte read | computed |
|---|---|---|---|---|
| `18` | EEPROM | `df b2 1b`, `e3 b2 27`, `f7 b2 33`, `fb b2 3f`, `ab 62 4b 02 44 02 37` | `c8` | `c8` |
| `18` | RAM | `8b b1 ab`, `97 b1 b7`, `e3 b1 c3`, `ef b1 cf`, `c3 61 db` | `c8` | `c8` |
| `08` | EEPROM | the same five | `b8` | `b8` |
| `08` | RAM | the same five | `b8` | `b8` |

All 55 bytes of the RAM are those of the EEPROM, on both boilers. Those of `18` are the reference block of [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md), those of `08` its row 1; the rule is there.
Three reads of `18` failed at first (a wrong symbol, two NAK) and succeeded in the third round.

## The write

By the operator of the installation, with a program that can send two writes only, from source address `ff`; the first byte of the data is the checksum over register and value ([register-write-crc.md](register-write-crc.md)).

| Time | Telegram | Meaning | Reply |
|---|---|---|---|
| 16:00:32 | `ff 18 50 23 05 78 22 00 32 00` | register 34 to 5.0 K | acknowledged, no data |
| 16:02:58 | `ff 18 50 23 05 28 22 00 28 00` | register 34 back to 4.0 K, sent in any case | acknowledged, no data |

P32 is the low half of byte `0x1d`: `44` at 4 K; changed to 5 on the boiler display on 2026-11-29 it read `45`, with the check byte `3f`.

| Time | Register 34 (`84 22 00`) | EEPROM `0x1d` | RAM `0xad` | EEPROM `0x51` | RAM `0xe1` |
|---|---|---|---|---|---|
| 16:00:32, before | `28 00` | `44` | `44` | `c8` | `c8` |
| 16:00:36 | `28 00` | `44` | `44` | `c8` | `c8` |
| 16:00:47 | `28 00` | `44` | `44` | `c8` | `c8` |
| 16:01:38 | `28 00` | `44` | `44` | `c8` | `c8` |
| 16:02:32 | `28 00` | `44` | `44` | `c8` | `c8` |
| 16:02:58, before the second write | `28 00` | `44` | `44` | `c8` | `c8` |
| 16:03:12, after the second write | `28 00` | `44` | `44` | `c8` | `c8` |
| 16:05:25, two minutes later | `28 00` | `44` | `44` | `c8` | `c8` |

At 16:00:32, 16:00:47, 16:02:58, 16:03:12 and 16:05:25 both blocks of both boilers were read whole: no byte had changed. The fault counters read along (57, 55, 53, 52, 51) had not moved, and the manager reported no fault.

## What follows

- **An acknowledge of a WTC-GB is no sign that a write was taken.** Only reading the value back tells.
- The room units and modules of the same installation take the same kind of telegram, with the same checksum rule ([fourth session](write-tests-4-2026-12-28.md)): the form of the telegram is not the likely reason.

## Not verified

- **Other settings, values and versions.** One register, one value, one automat. That the other settings behave alike is likely, not shown.
- Why it is not taken: no register write in this software, a release needed first, or another source address. None was tried.
- The write with a burner on.
- Any write to the memory of the automat (`50 01`, `50 04`): not tried. Whether the automat works from the RAM copy, when it renews it, and what it does with a wrong check byte stay unknown.
- Whether the copy follows a change made on the boiler display: it was read at rest only.

## Date

2026-12-28.
