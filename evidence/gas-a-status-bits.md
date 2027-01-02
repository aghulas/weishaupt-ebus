# Status of the gas boilers WTC-A, byte 3: bits `10` and `80`

## What

Two bits of byte 3 (counted from 0) of the status broadcast `f1 fe 50 0a`, model `GasAStatus` (`ga12/Status`, `ga315/Status`), without
a name up to 4.x:

| Bit | Up to 4.x | From 5.0.0 | Meaning |
|---|---|---|---|
| `10` | `Ukn3_5` | `FrostProtection` | frost protection of the installation active |
| `80` | `Ukn3_8` | `DHWOperation` | hot-water operation, run-on of the pump included |

## How it was established

**The manual.** The installation manual of the vendor's eBUS / Modbus gateway 2.0 (83272304, p. 45) lists the bits of the burner status it passes on, register 109. Its
high byte has flame, valve 1, valve 2, pump and alarm in the places they have in byte 2 of the broadcast. In its low byte, bit 4 is
the frost protection, and bits 6 and 7 are the mode: 01 heating, 10 hot water, 11 hot water with the pump in parallel. The manual does not say
that the register is bytes 2 and 3 of `50 0a`; the raw logs below do, for bits 4, 6 and 7.

**The raw logs,** third-party data of owners of a WTC-A without a system manager. Counted again here on 2027-01-02 over every raw broadcast kept; byte 9 is the outside temperature
in whole degrees.

| Boiler, software | Broadcasts at 4 °C or below | Bit `10` set | At 5 °C or above | Bit `10` set |
|---|---|---|---|---|
| WTC 15-A, 12.00 (log of 2026-12-28, the same broadcast counted once per pass that shows it) | 88 | 88 | 331 | 0 |
| WTC 15-A, 03.15 | 6 | 6 | 5 | 0 |
| WTC 25-A, 03.15 (logs of 2026-12-26 and 27) | 0 | – | 553 | 0 |

P23, the frost protection limit, is 5 °C on the first ([record](wtc15a-sw1200-raw-states-2026-12-29.md)) and on the last
([record](wtc25a-sw0315-third-party-reads.md)); it is not on record for the second. On another WTC 15-A, 03.15, with P23 = 1, the bit is clear at
3 °C ([record](wtc15a-sw0315-forum-2026-12-22.md)). So the limit moves with P23.

Bit `80` is set with bit `08` of RAM `0x28`, the switch of the automat to hot water: 52 reads with both, 397 with neither, none against it but two at a change, on a 03.15
([record](wtc25a-sw0315-hot-water-cycle-2026-12-27.md)), and likewise on a 12.00 ([record](wtc15a-sw1200-raw-states-2026-12-29.md)). It stays on about three minutes after the burner,
while the pump runs on. That boiler has a charging pump and maybe no changeover valve, so the field is named after the mode, not after a valve.

`renamed_from` carries both former names in the metadata; the values were 0 and 1 and are `off` and `on`.

## Equipment

See the records linked above. No system manager on any of them.

## Date

Logs of November and December 2026; counted on 2027-01-02.

## Not verified

- P23 was not changed to see the bit follow it: the two values of P23 are on two boilers.
- Where the bit goes off again: whole degrees in the broadcast, no slow rise through the limit looked at.
- What the boiler does while bit `10` is set. The bit says that the limit is passed, not that a pump or the burner runs for it.
- Both of bits `40` and `80` set (hot water with the pump in parallel, by the manual): never looked at beside a panel.
- The other bits of byte 3. The manual has chimney sweep (`01`), summer / automatic (`02`), standby (`04`), service (`08`) and cascade (`20`); no
  state of a boiler was compared with them, and they stay `Ukn`.
