# WTC-OB 45, software 2.0: 22 registers of the oil file answered by an older boiler

Third-party data from a public thread on the Symcon forum, [topic 30590](https://community.symcon.de/t/30590), posts 43, 46, 52, 54, 55, 57, 73, 78 and 85 (2016-12-25 to 2017-01-17). An owner logged
the vendor's service tool on their oil boiler and wrote the telegrams into a workbook. Nothing was read by this project. The thread states no licence, so no file or table of it is copied here: only
bytes, and our own reading of them.

## What

The `50 22` registers of `08.w.ob.HW5103` so far rested on boilers with software 05.xx. A WTC-OB 45 with software 2.0 answers 22 of them at the same numbers: the eight heating-specialist
parameters P33, P36, P37, P39, P62, P63, P77, P78, and 14 of the 15 raw parameters `ParameterA17` to `ParameterA43` (all but A28). The numbers and values of the definitions stay as they were.

The manuals of the WTC-OB name these A parameters, with range, unit and factory setting. Two boilers of different series read as their own manual says: see "Meaning of the A parameters".

## Equipment

WTC-OB 45, two-stage oil boiler; software 2.0 as the author read it (info value I44). The answer to an identification, the hardware number and the exact software are not in the thread. **Whether ebusd
would load `08.w.ob.HW5103` for this boiler is therefore not known.**

## How it was read

Vendor's service tool, version 5.5.12, connected to the boiler; the author's own controller logged the bus. Request to `08`, service `50 22`. The workbook gives request and answer byte by byte. The answers
below are the same in every version of it that was compared, first posted 2016-12-25. The first byte of each request is the Weishaupt check byte of the two after it; it was recomputed for all 22 and is right.
No bus check byte is given for the answers, and the workbook does not note what the tool displayed.

The author's names for the eight P parameters are those of the definitions. They found them on their own: they fed changed bytes to the tool and watched which field moved (post 43).

### Heating-specialist parameters

The manual is that of the WTC-OB 45-A (83293805, 1/2014-06, pp. 43 to 45).

| Parameter | Message | Request | Answer | Reads as | Range and factory setting in the manual |
|---|---|---|---|---|---|
| P33 | `FlueGasSafetyTemp` | `f4 03 10` | `4c 04` | 110.0 °C | 80 to 120, 120 |
| P36 | `BurnerLoadStage1` | `78 33 10` | `2c 01` | 30.0 kW | 10 to 70, 33.5 |
| P37 | `BurnerLoadStage2` | `b0 34 10` | `b3 01` | 43.5 kW | 10 to 70, 44.5 |
| P39 | `WaterPressureMin` | `68 33 00` | `08 00` | 0.8 bar | 0.5 to 3.0, 1.0 |
| P62 | `PostPurgeTime` | `2c 48 0c` | `0a 00` | 10 s | 0 to 250, 30 |
| P63 | `IgnitionThreshold` | `04 2d 10` | `46 00` | 70 | 0 to 100, 70 |
| P77 | `FanSpeedStage2` | `08 36 10` | `8c 00` | 140: 6300 1/min | 3500 to 8600, set in the factory |
| P78 | `FanSpeedStage1` | `54 37 10` | `67 00` | 103: 4760 1/min | 2700 to 7800, set in the factory |

All eight lie in their range. P63 is the factory setting; the others were set otherwise, as P36, P37, P77 and P78 are at every commissioning.

### Parameters A17 to A43

| Message | Request | Answer | Raw value |
|---|---|---|---|
| `ParameterA17` | `8c 43 10` | `e8 03` | 1000 |
| `ParameterA23` | `44 44 10` | `01 00` | 1 |
| `ParameterA24` | `18 45 10` | `00 00` | 0 |
| `ParameterA25` | `fc 46 10` | `00 00` | 0 |
| `ParameterA26` | `32 6c 02` | `e8 03` | 1000 |
| `ParameterA27` | `a0 47 10` | `01 00` | 1 |
| `ParameterA32` | `30 48 10` | `e8 03` | 1000 |
| `ParameterA35` | `6c 49 10` | `8a 02` | 650 |
| `ParameterA36` | `88 4a 10` | `58 02` | 600 |
| `ParameterA37` | `d4 4b 10` | `28 00` | 40 |
| `ParameterA38` | `1c 4c 10` | `05 00` | 5 |
| `ParameterA39` | `40 4d 10` | `0f 00` | 15 |
| `ParameterA41` | `a4 4e 10` | `bc 02` | 700 |
| `ParameterA43` | `f8 4f 10` | `19 00` | 25 |

## Meaning of the A parameters

The manuals list them for the vendor's tool, not for the boiler's display. Compared here: this boiler with the manual of the 45-A (83293805, 1/2014-06, p. 60), and the 05.20 of
[wtc-ob-third-party-reads.md](wtc-ob-third-party-reads.md) with the manual of the WTC-OB 20 to 35-B (83314005, 1/2024-06, p. 68). Descriptions in our words.

| Parameter | What it is | This boiler | Factory, 45-A | The 05.20, raw | Factory, B series |
|---|---|---|---|---|---|
| A17 | combustion air temperature correction | 1000: 100 % | 100 | 1000 | 100 |
| A23 | stage for flame stabilisation | 1: 1 | 1 | 2 | 2 |
| A24 | modulation upwards, %/s | 0: 0 | none given | 0 | not listed |
| A25 | modulation downwards, %/s | 0: 0 | none given | 0 | not listed |
| A26 | fan speed in pre-purge | 1000: 100 % | 100 | 1000 | 100 |
| A27 | stage for ignition | 1: 1 | 1 | 2 | 2 |
| A32 | fan speed correction at ignition | 1000: 100 % | 100 | 1000 | 100 |
| A35 | fan speed at which the valve of stage 2 opens | 650: 65 % | 65 | 650 | 65 |
| A36 | fan speed at which the valve of stage 2 closes | 600: 60 % | 60 | 600 | 60 |
| A37 | flame sensor threshold, µA | 40: 40 | 40 | 40 | not listed |
| A38 | allowed rise of the chamber pressure, stage 1 | 5: 0.5 mbar | 0.5 | 4 | 0.4 |
| A39 | allowed rise of the chamber pressure, stage 2 | 15: 1.5 mbar | **1.3** | 8 | 0.8 |
| A41 | fan speed in post-purge | 700: 70 % | 70 | 700 | 70 |
| A43 | longest run of the flue damper | 25: 25 s | 25 | 25 | 25 |

- **This boiler**: 11 of the 12 parameters with a factory setting equal it. A39 reads 1.5 against 1.3 mbar; why is not known.
- **The 05.20**: all 11 with a factory setting equal it, and so does A28, raw 100 for 10 s, which this boiler's workbook does not have.
- **The two series differ in A23, A27, A38 and A39**, and each boiler has the values of its own series, A39 of this boiler excepted. This ties the numbers to their registers better than equal values would.
- **Scale**: a tenth for A17, A26, A28, A32, A35, A36, A38, A39, A41; one for A23, A27, A37, A43. These are also the factors of the vendor tool's form
  ([catalogue](vendor-tool-window-catalogue.toml)). A24 and A25 read 0 on both boilers: their scale, a tenth by the form, was seen in the tool's window on the simulator on 2026-12-31 (12 shown as 1.2 %/s, [record](wtc-ob-0410-windows-simulated-2026-12-25.md)). 0 lies below the range of the manual (0.1 to 6.0 %/s); for the form it is a special value.

**In the definitions since**: a description for all 15, from the manuals. The values stay as the automat sends them. A unit stands on the two fields whose value is in it: `ParameterA37` (µA) and
`ParameterA43` (s). For the values in tenths the description and the label give the step ("in 0.1 %"), because "%" on a raw 650 would mislead. A24 and A25 say "in 0.1 %/s" since the read of the tool's window.

**From 5.0.0**: a name for each instead of `ParameterAxx`, and the value in its unit (650 reads 65.0 %), as in the manuals and the vendor's form. For A37 the manual gives µA, which is large for an
ionisation current; the unit is the manual's. Most are safety parameters: they stay read only.

## Memory reads of the same boiler

Not transcribed as fixtures: the tool asked for other blocks than the definitions do.

- **Fault history**: at the **same** addresses. The pointer (`06 02`, `0xbc`) read 8, and entries of 16 bytes start at `06 01`, `0xbc`, `0xcc`, `0xdc`, as `FaultHistoryEntry1` to `3` expect.
- **Totals**: 15 bytes higher. Flame losses at `06 03`, `0x4f` instead of `0x40`; burner starts at `0x59` instead of `0x4a`. The author's labels and the vendor's tables say the same. `OperatingStatistics1` and `2` and the
  fault counters would show wrong values on this software.
- **Settings**: nine bytes lower. P22 at `0x4b` instead of `0x54`. `InstallerParameters1` to `4` would show wrong values too.

## Not verified

- One boiler. No identification answer, no display value beside an answer.
- Which software between 2.0 and 05.10 moved the totals and the settings.
- A28 on this software: not in the workbook.
