# What the vendor tool still reads in the automats, and we did not

## What

Batch 11 of the hypotheses (h458 to h497), 2026-12-24. Desk study: the fields of the
[window catalogue](vendor-tool-window-catalogue.toml), of the
[statistics inventory](automat-statistics-inventory.md) and of the [oil automat's counters](wtc-ob-history-statistics.md),
less what the definitions read already. Nothing was sent to a bus. All are read only, at the level `NOT_YET_CONFIRMED`.

| Device | Messages | Place | Records |
|---|---|---|---|
| WTC-A 12.00 (`ga12`), 03.15 (`ga315`) | `FaultCounters1` to `7` | EEPROM `0xa2` to `0xdf`, 31 counters by descending number | h458 to h464, h469 to h475 |
| the same | `AutomatServiceHours`, `Counters` (`AutomatEventCounters` until 2026-12-31), `TotalCounters` | `0x9c`; `0xe0` to `0xe3`; `0xeb` to `0xf2` | h465 to h467, h476 to h478 |
| the same | `UserSettings` | `0x3d` to `0x42`, check byte at `0x43` | h468, h479 |
| WTC-OB (`ob`) | `FaultCounterGroup1` to `12` | `0x352`, `0x358` to `0x3b7`, `0x3c6` to `0x3c9` | h480 to h491 |
| the same | `StartStatistics` | `0x336` to `0x33d` | h492 |
| WTC-GB (`bc1` to `bc4`) | `UserSettings`, `ErrorEventCounters` | `0x300` to `0x304`; `0x192` to `0x195` | h493, h494 |
| room units (`fs1` to `fs4`) | `LegionellaSolar`, `CircWithLegionella` | registers 5105, 5107 | h495, h496 |
| system manager (`ka`) | `LegionellaSolar` | register 5105 | h497 |

## Real bytes that fit

- **WTC 45-A, 12.00** ([dumps](wtc45a-third-party-data.md)): `0xeb` = `9a a7 00` = 42 906 h, `0xee` = `c9 29` = 10 697 h, `0xf0` = `67 a5 00` =
  42 343 starts. Between two dumps the hours and the starts each went up by one. That record left both bytes open.
- **WTC 25-A, 03.15** ([dump](second-installation-ebus2mqtt.md)): `0x9c` = 1 781 h. The counters of `0xa2` to `0xdf` are 0 but for nine: code 65: 4, 42: 1,
  34: 1, 33: 9, 22: 78, 21: 11, 14: 1, 12: 1 and 11: 2.
- **User settings**: the check byte fits on both boilers and on our WTC-GB (`3d 40 32 00` and `73`).
- On a WTC 15-A with 03.06 the place of the operating hours is proven ([record](wtc15a-sw0306-operating-hours.md)).

None of these bytes has a panel value beside it, hence the level.

## Left out

- **03.06 (`ga306`)**: only requests of twelve bytes have been seen answered there, and one read of another area restarted the boiler. Not
  widened without its owner.
- **Manufacturer settings of the WTC-A**: 27 fields, no label or scale seen on a screen. Their place is found: EEPROM = RAM - `0x2e`,
  `0x01` to `0x13`, with the check byte at `0x14`. The rule of the WTC-GB block gives the recorded `06` on the 25-A, and `0x13` holds the
  minimum load of P36 on both boilers (`51`, `44`).
- **WTC-OB**: the counters that are not on the tool's form (4 to 20 mA input, BCC, bus communication), names only.
- The older boards (360, 361, 363, WTO): no such automat is on record.
- Reads of a block of ten bytes at most, as on the WTC-GB: an answer of twelve zero bytes was often lost there.
