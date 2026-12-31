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

## The system tab, 2026-12-31

Read again with `30 34` at `0xf1` of memory area 5, and a value of its own in each of the fifteen registers; same build of the tool, read only. The heating-specialist tab filled, and so did the tab after it, "Anlage" (the
tool's system tab, at installer level), which holds the A parameters. No access question, no message about a check byte.

| Parameter | Register | Answered | Shown |
|---|---|---|---|
| A17 | 4163 | 973 | 97 % |
| A23 | 4164 | 1 | 1 |
| **A24**, **A25** | 4165, 4166 | 12, 23 | **1.2 and 2.3 %/s** |
| A26 | 620 | 871 | 87 % |
| A27 | 4167 | 2 | 2 |
| A28 | 520 | 87 | 9 s |
| A32 | 4168 | 942 | 94 % |
| A35, A36 | 4169, 4170 | 634, 571 | 63 and 57 % |
| A37 | 4171 | 43 | 43 µA, greyed |
| A38, A39 | 4172, 4173 | 5, 17 | 0.5 and 1.7 mbar |
| A41 | 4174 | 689 | 69 % |
| A43 | 4175 | 19 | 19 s |

So the fifteen registers carry the numbers of the definitions, in tenths except A23, A27, A37 and A43. This settles the step of A24 and A25, which read 0 on both real boilers: in the tool's code a raw 0 is a
special value shown as a text, not a rate below the range. The text was not looked at.

The other parameters come from EEPROM `0x97` to `0xac`. Places that follow from the bytes: `0x99` to `0x9b` the three boxes A0.1 pressure and return sensor, A0.2 chamber sensor, A0.3 water jacket sensor
(1 on, 0 off); `0xa3` A18 7 K; `0xa5` A4 -25 %, signed; `0xa6` A21 stage 2; `0xa7` A22 90 s; `0xa8` A40 5.5 s, tenths; `0xa9` A6 6 K; `0xaa` A7 41 %. Not placed: A15 (33 K) and A16 (2.0 K/s), whose bytes stand twice in
the block, and A5, shown as -120 % where the neighbour of A4, `0xa4`, holds `ec`, -20. No definition reads these bytes, and no real 04.10 is on record. The register of P104, 4157, had no value and was shown as "--".

## Not seen

- **Heating-specialist and system tabs**, on 2026-12-25: the tool said the firmware differs, asked for nothing in their EEPROM blocks and left most fields empty. Just before it had asked for two bytes at
  `0xf1` of memory area 5, which the simulator answers `00 00`; that is probably what it compares (with `30 34`, "04", the
  heating-specialist tab filled its fields and wrote, [2026-12-28](vendor-tool-boiler-writes-simulated-2026-12-28.md)). Both were seen on 2026-12-31, above.
- **Fault history**: made of partial readings, so its coding is not checked here.
