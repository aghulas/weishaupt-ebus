# WTC-OB, software 04.10: the oil boiler's window on a simulated automat

## What

The oil window of the vendor's tool, opened for the first time against the simulator. The tool ships a device file for the software 04.xx and none for 05.20
([vendor-tool-simulator-2026-12-18.md](vendor-tool-simulator-2026-12-18.md)), so the simulated automat gave the identification of a 04.10. It checks the places taken from the
table `WH04370` and the code reading. No real automat answered: the hypotheses stay open.

## Conditions

WCM-Diagnose, build `b`, against `scripts/toolsim.py`, 2026-12-25; title "OB 32", software "4.1a". Registers: the readings of the 05.20 on record. Memory: values made up.
Read only, no write. The window that opened by itself after the scan could not read; closed and opened again from the tree, it did.

## Shown

- **Fault counters**: 53 counters from `0x352` to `0x3b7` and at `0x3c6`, `0x3c8`, seeded 515 to 565, 573 and 574 in memory order, each shown beside the code of the
  code reading, warnings and faults apart. The counters `0x3b8` to `0x3c5` and from `0x3ca` on are asked and not shown.
- **Totals**: failed ignitions 505 (`0x33e`), flame losses 506 (`0x340`), since the last service 507 (`0x342`), oil 16581116 l (`0x344`, three bytes), burner hours 130561 (`0x347`,
  three), ignitions 511 (`0x34a`, three), operating hours 131330 (`0x34d`, three), mains switch-ons 514 (`0x350`).
- **User settings**, EEPROM `0xc3`, `01 00 3f 2b 16 10 12 36 00 00 00`: flow 63 and 43 °C, room 22 and 16 °C, changeover 18 °C, hot water 54 °C, winter operation.
- **Fan speeds** P77 and P78: 7020 and 5100 rpm for the registers 176 and 120, as the definitions say.

| XRAM | Byte | Shown |
|---|---|---|
| `0xe1fe`, `0xe246` | `01`, `08` | H1 on; MFA2 on |
| `0xe31d`, `0xe31e` | `21`, `10` | solenoid valve 1 and flame on; ignition on |
| `0xe312`, `0xe314` | 3000, `14` | I23 3000 rpm; I10 phase 20 |
| `0xe245` | `45` | I22 fan signal 69 % |
| `0xe316` to `0xe319` | `16 17 18 19` | flow 22, flue gas 23, return 24, combustion air 25 °C |
| `0xe31a` | `1a` | **I29, water jacket, 26 °C** |
| `0xe31b`, `0xe31c`, `0xe31f` | `1b`, `1c`, `4d` | 2.7 bar; 2.8 mbar; ignition current 77 |
| `0xe3be`, `0xe3c6`, `0xe3ca`, `0xe3ce` | -75, 526, 488, 399 | outside -8, hot water 53, buffer B10 49, separator B11 40 °C (tenths, shown rounded) |
| `0xe3d2` | 187 | **I35, outlet sensor B12, 19 °C** |
| `0xe3c2` | `7b` | I15 12.3 mA |
| `0xe462`, `0xe41a`, `0xe416` | 602, 613, 514 | setpoints of flow 60.2, heating 61.3, hot water 51.4 °C |
| `0xe46a`, `0xe470` | 45, 9 | cycle lock 180 s (4 s a step); dynamic lock 180 s (20 s a step) |
| `0xe454`, `0xfdad`, `0xfdba`, `0xfdbb` | 1, 21, 44, 66 | valve on hot water; warning 21; load 22.0 kW (0.5 kW a step); I21 66 |

## New from this read

- `0xe31a` is info value I29, the water jacket temperature. On the real 05.20 it read `d8`, -40 as a signed byte: likely no such sensor there.
- `0xe3d2` is I35, the outlet sensor B12, not the combustion air.

## Not seen

- **Heating-specialist and system tabs**: the tool said the firmware differs, asked for nothing in their EEPROM blocks and left most fields empty. Just before it had asked for two bytes at
  `0xf1` of memory area 5, which the simulator answers `00 00`; that is probably what it compares (with `30 34`, "04", the
  heating-specialist tab filled its fields and wrote, [2026-12-28](vendor-tool-boiler-writes-simulated-2026-12-28.md)). The parameters A1 to A40 in EEPROM `0x97` to `0xac` are therefore not checked.
- **Parameters A17 to A43**: asked by register, as in the definitions, but the simulated automat held no value for them.
- **Fault history**: made of partial readings, so its coding is not checked here.
