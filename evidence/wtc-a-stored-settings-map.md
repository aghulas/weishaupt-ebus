# WTC-A automats 03.xx and 12.00: where every stored setting is

## What

The place, in EEPROM, of the heating-specialist parameters of the gas WTC-A automats that the definitions do not
read yet. Desk study of 2026-12-24 from the vendor tool's field list
([vendor-tool-window-catalogue.toml](vendor-tool-window-catalogue.toml)) and answers already on record. Nothing was
sent to a bus, the tool was not started, no definition changed. The definitions made of it later the same day are listed in
the [coding record](vendor-tool-wtc-a-settings-coding-2026-12-24.md).

## Result

The tool names each setting by its place in the automat's RAM. The stored copy lies at a constant distance:

| Automat software | EEPROM address | Settings already defined that agree |
|---|---|---|
| 03.xx (03.06, 03.15) | RAM - `0x69` | 15 of 15: P20, P30, P31, P32, P34, P36, P37, P38, P41, P42, P43, P50, P51, P52, P53 |
| 12.00 | RAM - `0x92` | 6 of 6 whose byte moved with the panel: P31, P32, P34, P37, P41, P42 (P11, P36, P38 and P43 are defined from the same table, so they do not count) |

The tool writes the copies at these distances: `0x19` and `0x3c` on 03.15 and 12.00, and on 02.16 at + `0x69`, on the simulator
([record](vendor-tool-boiler-writes-simulated-2026-12-28.md)).

Both land on the same EEPROM layout, `0x17` to `0x3b`, for the parameters the two tables share.

**Independent agreement on 12.00**, on the WTC 45-A of
[wtc45a-third-party-data.md](wtc45a-third-party-data.md), whose dumps hold the whole block:

- the check byte of the block, `0x17` to `0x3b`, is the recorded `0x3c` = `c8`;
- A8, load at ignition, decodes to 73 % (`0x36` = `ba`), the panel value its owner gives;
- each of the other shared parameters decodes inside a range the tool gives it (A9 has several, by boiler size; 3.0 K/s
  is in the widest only).

## Parameters not read yet, with the recorded byte of the WTC 45-A

Column "recorded" is that boiler's byte and what the table makes of it. The two other columns are the test values of
[the simulator session](../docs/archive/sessions-2026-12/vendor-tool-wtc-a-fb-session.md); run for 12.00 the same day, **every value as predicted**
([record](vendor-tool-wtc-a-settings-coding-2026-12-24.md)). "Defined" marks a neighbour in the same byte.

| Parameter | EEPROM | Recorded | Test B | Test C |
|---|---|---|---|---|
| P11 gas type (list place) | `0x19` | `e5`: 1 | `97`: 0 | `f9`: 2 |
| P71 eBUS supply | `0x19` | `e5`: 1 | `97`: 0 | `f9`: 1 |
| P34 (defined) | `0x19` | `e5`: 5 | `97`: 7 | `f9`: 9 |
| P40 continuous pump run | `0x1f` | `03`: 0 | `c5`: 1 | `4a`: 0 |
| P21 building weighting | `0x1f` | `03`: 0 | `c5`: 1 | `4a`: 1 |
| P41 (defined) | `0x1f` | `03`: 3 | `c5`: 5 | `4a`: 10 |
| P45 pump output, hot water, % | `0x22` | `60`: 60 | `52`: 50 | `a7`: 100 |
| P51 switching difference, hot water, K | `0x22` | `60`: -3 | `52`: -5 | `a7`: -10 |
| P50 flow excess, hot water, K | `0x23` | `14`: 20 | `0b`: 11 | `1e`: 30 |
| P39 O2 correction | `0x25` | `fd`: -0.3 | `04`: 0.4 | `0a`: 1.0 |
| P52 maximum load time, min | `0x27` | `1e`: 30 | `0a`: 10 | `3c`: 60 |
| P44 separator control, K | `0x2a` | `44`: 4 | `47`: 7 | `41`: 1 |
| P53 hot-water setback, K | `0x2b` | `0f`: -15 | `05`: -5 | `14`: -20 |
| P22 heating curve slope | `0x2d` | `19`: 12.5 | `09`: 4.5 | `50`: 40 |
| P20 outside sensor correction, K | `0x2e` | `00`: 0 | `ff`: -1 | `03`: 3 |
| P35 start gas quantity, % | `0x30` | `20`: 16 | `0b`: 5.5 | `3e`: 31 |
| P17 input H2 | `0x31` | `29`: 1 | `eb`: 3 | `50`: 0 |
| P23 system frost protection, °C | `0x31` | `29`: 5 | `eb`: -3 | `50`: 10 |
| P15 input H1 | `0x32` | `81`: 1 | `1a`: 2 | `53`: 3 |
| A13 maximum spread, K | `0x32` | `81`: 28 | `1a`: 15 | `53`: 22 |
| P18 special level, °C | `0x33` | `3c`: 60 | `23`: 35 | `50`: 80 |
| P70 service interval, h | `0x34` | `1e`: 3000 | `0a`: 1000 | `32`: 5000 |
| P33 flue gas cut-out, °C | `0x35` | `78`: 120 | `50`: 80 | `64`: 100 |
| A8 load at ignition, % | `0x36` | `ba`: 73 | `99`: 60 | `e0`: 88 |
| P30 minimum flow temperature, °C | `0x37` | `08`: 8 | `14`: 20 | `28`: 40 |
| A7 maximum spread flow/flue gas, K | `0x38` | `2d`: 45 | `14`: 20 | `1e`: 30 |
| A9 flow gradient, K/s | `0x39` | `d0`: 3.0 | `f8`: 0.5 | `f0`: 1.0 |
| P72 O2 correction, lower range | `0x3a` | `e5`: -0.2 | `31`: 0.3 | `b5`: -0.5 |
| A12 | `0x3a` | `e5`: 1 | `31`: 0 | `b5`: 1 |
| P13 output MFA | `0x3b` | `44`: 4 | `65`: 5 | `07`: 7 |
| P14 output VA | `0x3b` | `44`: 4 | `65`: 6 | `07`: 0 |

- Bits: P71 `40`, P11 `30`, P34 `0f`; P40 `80`, P21 `40`, P41 `3f`; P45 `f8`, P51 `07`; P23 `f8` signed, P17 `07`;
  A13 `f8`, P15 `07`; P72 `f0` signed, A12 `04`; P14 `f0`, P13 `0f`; P44 `0f`.
- Scales: P22 and P35 half units; P39 and P72 tenths, signed; P45 five percent a step; P51 -3 minus the raw value;
  P70 hundreds of hours; A8 (raw + 1) / 256; A13 raw + 12; A9 signed raw / -16.
- P60 to P62 (combi boiler, "version C") share `0x2a` and `0x2c` with P44: what the bytes mean depends on the variant.
- P1x lists: the tool's texts are known in part only (P15 1 heating circuit setback / normal; P17 0 hot-water release,
  1 hot-water setback / normal, 3 emergency stop; P13 and P14 4 hot-water charging pump, 5 circulation pump).

On 03.06 the recorded bytes `0x17` to `0x2e` give, for the parameters not read yet: P11 1, P71 1, P40 0, P21 1, P45 60 %,
P39 0.4, P44 4 K, P22 4.5. On 03.15 `0x1b` to `0x26` give P40 1, P21 0, P45 60 %, P39 0.4. All are inside the ranges.

Correction, same day: for 03.15 the whole EEPROM `0x00` to `0xdf` of a WTC 25-A is on record
([second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md), section 7), not `0x1b` to `0x26` only. What is missing for
that software is the coding in the tool, not a real byte.

## Remote control WCM-FB

- The tool's form covers all 120 registers of h300 to h419; 105 of them are programme slots.
- That it reads them with `09 02` is inferred from the FS 2.0 form, never seen. The simulator can show it.
- An owner's unit at `35`, software 96.34, which they call a WCM-FB, answered `09 02` and `50 22` alike
  ([wcm-fb-sw9634-2026-12-23.md](wcm-fb-sw9634-2026-12-23.md)). The hypotheses are for software 26.xx, hardware `00 00`;
  the tool takes 96.xx for a room unit FS 1.x ([vendor-tool-bus-scan.md](vendor-tool-bus-scan.md)). So this shows
  the service on a neighbour, not on a 26.xx unit.

## What is missing before a definition

| Step | WTC-A 12.00 | WTC-A 03.06 | WTC-A 03.15 | WCM-FB 26.xx |
|---|---|---|---|---|
| Place | shown here | shown here to `0x2e` | shown here | the register numbers |
| A real answer | the dump (rows of eight bytes) | `0x17` to `0x2e` | the dump (`0x00` to `0xdf`) | none |
| Coding in the tool | done | done | done | simulator session |
| Still to ask an owner | one read of `0x17` to `0x3b` in the shape of our requests | the bytes `0x2f` to `0x3b` | nothing before the session | any register, read once |

Not reachable this way: the state messages (`Automat...`), which need a boiler heating, making hot water and at rest;
the WRSol, which the tool does not open; the WTC-OB, for which it has no device file.

## Not verified

- No parameter of the table above except A8 was compared with a panel.
- Software 03.06 and 03.15 sharing one table is confirmed only by the parameters compared on each
  ([wtc15a-sw0306-third-party-reads.md](wtc15a-sw0306-third-party-reads.md)).
- The check byte's place is on record for 12.00 (`c8`) and 03.15 (`dd`), not for 03.06.

## Equipment

The boilers of the records cited: WTC 45-A (12.00, hardware 04.01), WTC 15-A (03.06, hardware 03.01), WTC 25-A (03.15,
hardware 03.01). All third-party.

## Date

2026-12-24.
