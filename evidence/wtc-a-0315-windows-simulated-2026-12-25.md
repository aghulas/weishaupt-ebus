# WTC-A, software 03.15: every tab of the boiler window on a simulated automat

## What

The boiler window of the vendor's tool against one simulated WTC-A automat, software 03.15, at `08`, as done the same day for
[12.00](wtc-a-1200-windows-simulated-2026-12-25.md). It checks the code reading and the hypotheses for `ga315`. They stay open: no real automat answered.

## Conditions

WCM-Diagnose, build `b`, against `scripts/toolsim.py`, 2026-12-25. The scan gave a boiler the tool names WTC 15, software "3.1f" (its way of writing 03.15). Settings are
those of a dump of a real automat with this software; almost every other live byte held its own address, so that the screen names its source. Read only, no write.

## Live values

| Place | Byte | Shown |
|---|---|---|
| RAM `0x5b`, `0x5f`, `0x60`, `0x64` | `5b`, `5f`, `60`, `64` | B11 91, outside 95, flue gas 96, B12 100 °C |
| RAM `0x66`, `0x68`, `0x6a` | `66`, `68`, `6a` | B10 102, flow 104, hot water 106 °C |
| RAM `0x61`, `0xc4` | `61`, `c4` | ionisation 97, its setpoint 196 |
| RAM `0x62`, `0x63` | `62 63` | gas valve signal 5037.4 %: high byte first, divided by 5 |
| RAM `0x6e`, `0x6f`, `0x70`, `0x71` | `6e`, `6f`, `70`, `71` | setpoints 110 and 111 °C; 3360 and 3390 rpm |
| RAM `0x77` | `77` | fan signal 48 %: 0.4 % a step (47.6), not per 255 (46.7) |
| RAM `0xb3` | `b3` | pump signal 179 % |
| RAM `0x89`, `0x8a` | `89`, `8a` | lowest and highest pump signal, -119 and 138 %; not in the definitions |
| XRAM `33 06`, four bytes | `05 06 07 08` | load 6 % (second byte; not in the definitions), burner lock 30 min (last two) |

The tool reads the lowest pump signal as signed and the highest as unsigned. Both are percentages, so nothing follows for a real boiler.

## Other tabs

- **User settings**: as on 12.00, but the hot-water setpoint could be edited here.
- **Statistic**: 31 counters seeded 401 to 431 from `0xa2` on, all shown; day and total counters as claimed. The value at `0xbc` was reported beside
  code 37. The tool's symbol tables for 03.xx and 12.00 both have code 38 there and no code 37, so the definition (h471) keeps 38; the screen was not read again.
- **Fault history**: columns 1 to 6 showed the entries 4, 3, 2, 1, 6, 5 for the pointer 4, as on 12.00. The hot-water temperature is shown here (byte +8), 12.00 greyed it.
- **Manufacturer settings**: same bytes, same values as on 12.00.
- **Ionisation curves**: EEPROM `0x48` to `0x7a` and `0x45`, all zero here, so the tool reported a check byte error. The places are those of the code reading; the coding is not tested.
