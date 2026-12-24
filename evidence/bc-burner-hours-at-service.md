# WTC-GB: burner hours at the last service

## What

`BurnerHoursAtService` of `bc1` to `bc4`: EEPROM `0x305`, two bytes, **high byte first**, in hours. Read only.

## How it was established

Reads of two WTC-GB automats (software 11.04) by the vendor tool, request `50 00` `a5 06 03 12 05`
([service-tool-log.md](service-tool-log.md), [service-tool-pass-2026-11-29.md](service-tool-pass-2026-11-29.md)):

| | Automat A | Automat B |
|---|---|---|
| `0x305`, 2026-11-16 | `4d 27` = 19 751 h | `4c ca` = 19 658 h |
| burner hours, the same day | 20 186 h | 20 050 h |
| difference | 435 h | 392 h |
| `BurnerServiceHours` (i46), an independent register, steps of 10 h | 430 h | 390 h |

- The difference is the hours since the last service on both boilers. The figure of B was predicted before it was read.
- The value stands still while the burner runs: `4d 27` again on 2026-11-29, with the burner at 20 253 h.
- The vendor tool shows the bitwise complement of this word as "I46" (-19752 for A).

## Limits

The word was not seen changing at a service. `bc3` and `bc4` take the read from the same software; none was read.
