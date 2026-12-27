# Write tests of 38 settings, 2026-12-27

37 settings of the system manager, a room unit and a heating module were changed over the bus, read back
changed, and set back. One, `Adaptation` of the heating module, was acknowledged and not taken: it stays
read only.

## Equipment

One installation: the system manager WCM-KA (software 66.18, `15`, circuit `ka`), the room unit WCM-FS of
heating circuits 1 and 2 (27.26, `35`, `fs1`), the heating module WCM-EM of heating circuit 2 (72.03,
`51`, `em2`); two WTC-GB boilers, a second module and a second room unit on the same bus. ebusd of the fork, build
v26.1-weishaupt.3. The software versions are those of the
[identification on record](choice-date-program-writes.md) and of the
[bus scan](service-tool-ui-exploration.md); they were not read again.

## What was done

The operator ran a program that can send only the telegrams listed below: reads `50 22`, and writes `50 23` from source
address `ff` whose checksum covers register and value ([register-write-crc.md](register-write-crc.md)).

1. 05:35 to 05:38: one read-only pass over the 38 settings. Each held the value of the column "before".
2. 05:41 to 05:57: lines 1 to 33. 05:59 to 06:04: lines 34 to 38, whose settings act on the heating at once.
   Per line: read; write a neighbouring value; read it back at least 10 s later; write the first value again; read it back.
3. 06:05 to 06:06: a last pass over the 38 settings. All held the value of the column "before".

A setting counts as taken when the changed value is read back and then the first one. The acknowledge `00`
alone does not count: these devices also acknowledge a write they do not take ([write-methods.md](write-methods.md)).

**The installation meanwhile.** The burners of both boilers were off at 04:58, about 45 minutes before the first write;
their state during the tests was not recorded. Before each part the program listened to the bus (252, 273, 275 and
89 telegrams): none came from `ff` or `31`, so no other client was sending, and the state telegrams of `03`, `13` and
`f1` carried no fault. No fault appeared during the tests.

## Results

Times are those at which a line was finished. All 76 writes were acknowledged with `00`.

| no. | time | message | read request | before | test write | read back | restoring write | read back | result |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 05:45:03 | `ka` DHWSetbackTemp | `12 8a 02` | `50 00` 8.0 | `e0 8a 02 55 00` 8.5 | `55 00` | `90 8a 02 50 00` | `50 00` | taken |
| 2 | 05:45:26 | `ka` LegionellaStartTime | `d5 f4 fd` | `22 00` 08:30 | `f8 f4 fd 23 00` 08:45 | `23 00` | `a4 f4 fd 22 00` | `22 00` | taken |
| 3 | 05:45:49 | `ka` DHWExcessTemp | `14 2d 00` | `64 00` 10.0 | `74 2d 00 69 00` 10.5 | `69 00` | `5c 2d 00 64 00` | `64 00` | taken |
| 4 | 05:46:12 | `ka` DHWMaxTemp | `ad 81 01` | `58 02` 60.0 | `b6 81 01 53 02` 59.5 | `53 02` | `0a 81 01 58 02` | `58 02` | taken |
| 5 | 05:46:35 | `ka` DHWMaxLoad | `af f2 13` | `64 00` 100 | `1c f2 13 63 00` 99 | `63 00` | `d4 f2 13 64 00` | `64 00` | taken |
| 6 | 05:46:58 | `ka` LegionellaSolar | `4b f1 13` | `00 00` off | `f8 f1 13 01 00` on | `01 00` | `a4 f1 13 00 00` | `00 00` | taken |
| 7 | 05:47:21 | `ka` CalorifierExcessTemp | `ad e3 fd` | `0a 00` 1.0 | `08 e3 fd 0f 00` 1.5 | `0f 00` | `78 e3 fd 0a 00` | `0a 00` | taken |
| 8 | 05:47:44 | `ka` DeCoupleExcessTemp | `11 e8 fd` | `3c 00` 6.0 | `e4 e8 fd 41 00` 6.5 | `41 00` | `38 e8 fd 3c 00` | `3c 00` | taken |
| 9 | 05:48:06 | `ka` ModulationDiffTemp | `4d e9 fd` | `64 00` 10.0 | `88 e9 fd 69 00` 10.5 | `69 00` | `a0 e9 fd 64 00` | `64 00` | taken |
| 10 | 05:48:29 | `ka` SummerTimeStartDay | `09 de fd` | `1d 00` 29 | `e8 de fd 1c 00` 28 | `1c 00` | `b4 de fd 1d 00` | `1d 00` | taken |
| 11 | 05:48:52 | `ka` SummerTimeStartMonth | `55 df fd` | `03 00` March | `08 df fd 04 00` April | `04 00` | `c0 df fd 03 00` | `03 00` | taken |
| 12 | 05:49:15 | `ka` SummerTimeEndDay | `49 e0 fd` | `19 00` 25 | `d0 e0 fd 1a 00` 26 | `1a 00` | `34 e0 fd 19 00` | `19 00` | taken |
| 13 | 05:49:38 | `ka` SummerTimeEndMonth | `15 e1 fd` | `0a 00` October | `8c e1 fd 09 00` September | `09 00` | `68 e1 fd 0a 00` | `0a 00` | taken |
| 14 | 05:50:01 | `fs1` RoomSensorCorrection | `05 09 01` | `00 00` 0.0 | `84 09 01 05 00` 0.5 | `05 00` | `f4 09 01 00 00` | `00 00` | taken |
| 15 | 05:50:24 | `fs1` DHWSetbackTemp | `12 8a 02` | `90 01` 40.0 | `69 8a 02 95 01` 40.5 | `95 01` | `19 8a 02 90 01` | `90 01` | taken |
| 16 | 05:50:47 | `fs1` DHWMaxTemp | `ad 81 01` | `58 02` 60.0 | `b6 81 01 53 02` 59.5 | `53 02` | `0a 81 01 58 02` | `58 02` | taken |
| 17 | 05:51:10 | `fs1` LegionellaStartTime | `d5 f4 fd` | `58 00` 22:00 | `20 f4 fd 57 00` 21:45 | `57 00` | `b0 f4 fd 58 00` | `58 00` | taken |
| 18 | 05:51:33 | `fs1` LegionellaSolar | `4b f1 13` | `00 00` off | `f8 f1 13 01 00` on | `01 00` | `a4 f1 13 00 00` | `00 00` | taken |
| 19 | 05:51:56 | `fs1` SwitchOnAdvance | `45 72 09` | `14 00` 20 | `ec 72 09 19 00` 25 | `19 00` | `c4 72 09 14 00` | `14 00` | taken |
| 20 | 05:52:19 | `fs1` WTCDelay | `9a 14 06` | `00 00` 0 | `2c 14 06 0a 00` 10 | `0a 00` | `cc 14 06 00 00` | `00 00` | taken |
| 21 | 05:52:42 | `fs1` BuildingConstruction | `65 28 01` | `01 00` Light | `a0 28 01 00 00` Heavy | `00 00` | `fc 28 01 01 00` | `01 00` | taken |
| 22 | 05:53:05 | `em2` SolarSetpointReduction | `ac 81 00` | `00 00` 0.0 | `54 81 00 05 00` 0.5 | `05 00` | `24 81 00 00 00` | `00 00` | taken |
| 23 | 05:53:28 | `em2` RoomInfluenceP | `91 0f 01` | `05 00` 5 | `50 0f 01 06 00` 6 | `06 00` | `b4 0f 01 05 00` | `05 00` | taken |
| 24 | 05:54:21 | `em2` Adaptation | `c1 15 01` | `00 00` off | `48 15 01 01 00` on | `00 00` | `14 15 01 00 00` | `00 00` | **not taken** |
| 25 | 05:54:44 | `em2` NormalSupplyTemp | `39 29 01` | `ee 02` 75.0 | `1a 29 01 e9 02` 74.5 | `e9 02` | `d2 29 01 ee 02` | `ee 02` | taken |
| 26 | 05:55:07 | `em2` SetbackSupplyTemp | `dd 2a 01` | `c2 01` 45.0 | `e5 2a 01 bd 01` 44.5 | `bd 01` | `81 2a 01 c2 01` | `c2 01` | taken |
| 27 | 05:55:30 | `em2` PumpSpeedMax | `ad 2f 01` | `64 00` 100 | `38 2f 01 63 00` 99 | `63 00` | `f0 2f 01 64 00` | `64 00` | taken |
| 28 | 05:55:53 | `em2` PumpSpeedMin | `8d 30 01` | `32 00` 50 | `08 30 01 33 00` 51 | `33 00` | `54 30 01 32 00` | `32 00` | taken |
| 29 | 05:56:16 | `em2` SolarYieldHC | `06 ae 06` | `00 00` Off | `30 ae 06 01 00` HeatingProgram3 | `01 00` | `6c ae 06 00 00` | `00 00` | taken |
| 30 | 05:56:39 | `em2` FrostProtectionTemp | `0a 00 0a` | `32 00` 5.0 | `a0 00 0a 2d 00` 4.5 | `2d 00` | `80 00 0a 32 00` | `32 00` | taken |
| 31 | 05:57:02 | `em2` RoomThermostatFunction | `ce 1c 0a` | `0a 00` 1.0 | `c4 1c 0a 0f 00` 1.5 | `0f 00` | `b4 1c 0a 0a 00` | `0a 00` | taken |
| 32 | 05:57:25 | `em2` OutsideSensorCorrection | `2c 1f 0c` | `00 00` 0.0 | `50 1f 0c 05 00` 0.5 | `05 00` | `20 1f 0c 00 00` | `00 00` | taken |
| 33 | 05:57:48 | `em2` PumpSpeedVariant | `6c 21 0c` | `00 00` ByOperatingLevel | `d0 21 0c 01 00` ByCurve | `01 00` | `8c 21 0c 00 00` | `00 00` | taken |
| 34 | 06:03:05 | `fs1` OperatingMode | `09 12 01` | `04 00` SetbackOperation | `70 12 01 01 00` Standby | `01 00` | `00 12 01 04 00` | `04 00` | taken |
| 35 | 06:03:28 | `fs1` ReducedOperation | `35 32 01` | `01 00` Setback | `70 32 01 00 00` Antifreeze | `00 00` | `2c 32 01 01 00` | `01 00` | taken |
| 36 | 06:03:51 | `em2` OperatingMode | `09 12 01` | `0c 00` HeatingProgram2 | `00 12 01 04 00` SetbackOperation | `04 00` | `58 12 01 0c 00` | `0c 00` | taken |
| 37 | 06:04:14 | `em2` ReducedOperation | `35 32 01` | `01 00` Setback | `70 32 01 00 00` Antifreeze | `00 00` | `2c 32 01 01 00` | `01 00` | taken |
| 38 | 06:04:37 | `ka` DHWLoadingPriority | `d8 23 00` | `00 00` Priority | `fc 23 00 02 00` Parallel | `02 00` | `44 23 00 00 00` | `00 00` | taken |

**Line 24, `Adaptation` (`15 01`).** Read `00 00`; `48 15 01 01 00` acknowledged with `00`; read `00 00`; the restoring
write acknowledged; read `00 00`, twice. The register was never seen at 1. Why is not known: the module may take the
setting only with a room sensor, only from another source, or not over the bus at all. No write line.

## Ranges

Printed: the manual of the system manager WCM-KA (83258404) for `ka`; the installation manual of the room unit and
module (83277504), or where "user" is said its user manual (83277704), for `fs1` and `em2`. Form: the limits of the
field in the vendor service tool ([catalogue of its windows](vendor-tool-window-catalogue.toml)). **The definitions follow
the form**, by the owner's decision of 2026-12-27; where the form gives no limit on record, the printed one is used
(`fs1` `RoomSensorCorrection`, the upper end of `SwitchOnAdvance`).

| message | parameter, page | printed | form | written by the definitions |
|---|---|---|---|---|
| `ka` DHWSetbackTemp | 573, p. 95 | 8.0 to 50.0 °C | 8.0 to 80.0 °C, at most the hot-water setpoint | 8.0 to 80.0, at most `DHWSetpoint` |
| `ka` LegionellaStartTime | 581, p. 102 | 00:00 to 23:45, quarter hours | the same | any time ebusd can encode |
| `ka` DHWExcessTemp | 576, p. 98 | 10.0 to 30.0 K | the same | 10.0 to 30.0 |
| `ka` DHWMaxTemp | 574, p. 96 | 40.0 to 80.0 °C | 8.0 to 65.0 °C, at least the hot-water setpoint | 8.0 to 65.0, at least `DHWSetpoint` |
| `ka` DHWMaxLoad | 578, p. 100 | 10 to 100 % | the same | 10 to 100 |
| `ka` LegionellaSolar | 579, p. 101 | a list | a list | the whole list |
| `ka` CalorifierExcessTemp | 561, p. 92 | 0.0 to 10.0 K | the same | 0.0 to 10.0 |
| `ka` DeCoupleExcessTemp | 551, p. 91 | 1.0 to 10.0 K | the same | 1.0 to 10.0 |
| `ka` ModulationDiffTemp | 538, p. 88 | 5.0 to 20.0 K | the same | 5.0 to 20.0 |
| `ka` SummerTimeStartDay | 593, p. 105 | a date, no range | an empty entry, 1 to 31 | 1 to 31 |
| `ka` SummerTimeStartMonth | 593, p. 105 | a date, no range | a list of the months | the twelve months |
| `ka` SummerTimeEndDay | 594, p. 105 | a date, no range | an empty entry, 1 to 31 | 1 to 31 |
| `ka` SummerTimeEndMonth | 594, p. 105 | a date, no range | a list of the months | the twelve months |
| `fs1` RoomSensorCorrection | P101, user p. 29 | -5.0 to 5.0 K | no such field on record for this unit | -5.0 to 5.0 |
| `fs1` DHWSetbackTemp | P133, user p. 37 | 8.0 to 50.0 °C | 8.0 to 85.0 °C, at most the hot-water setpoint | 8.0 to 85.0, at most `DHWSetpoint` |
| `fs1` DHWMaxTemp | P601, p. 86 | 40.0 to 80.0 °C | 8.0 to 80.0 °C, at least the reduced hot-water setpoint | 8.0 to 80.0, at least `DHWSetbackTemp` |
| `fs1` LegionellaStartTime | P607, p. 92 | 00:00 to 23:45, quarter hours | the same | any time ebusd can encode |
| `fs1` LegionellaSolar | P605, p. 89 | a list | a list | the whole list |
| `fs1` SwitchOnAdvance | P161, user p. 43 | 0 = off, 5 to 270 min | off, then steps of 5 min; upper end not on record | 0 to 270 by 5 |
| `fs1` WTCDelay | P430, p. 66 | 0 to 240 s | the same, steps of 10 s | 0 to 240 by 10 |
| `fs1` BuildingConstruction | P504, p. 81 | a list | a list | the whole list |
| `em2` SolarSetpointReduction | P114, user p. 33 | 0.0 = off, 0.1 to 10.0 K | 0.0 to 10.0 K | 0.0 to 10.0 |
| `em2` RoomInfluenceP | P508, p. 85 | 1 to 20 | the same | 1 to 20 |
| `em2` Adaptation | P507, p. 83 | a list | a list | no write |
| `em2` NormalSupplyTemp | P115, user p. 31 | shown 45.0 to 75.0 °C | 8.0 to 85.0 °C, from the setback flow setpoint to the maximum flow temperature | 8.0 to 85.0, at least `SetbackSupplyTemp`, at most `SupplyMaxTemp` |
| `em2` SetbackSupplyTemp | P116, user p. 32 | shown 8.0 to 75.0 °C | 8.0 to 85.0 °C (circuit 2; 80.0 for circuit 1), from the minimum flow temperature to the normal flow setpoint | 8.0 to 85.0, at least `SupplyMinTemp`, at most `NormalSupplyTemp` |
| `em2` PumpSpeedMax | P428, p. 64 | 50 to 100 % | the minimum speed to 100 % | 20 to 100, at least `PumpSpeedMin` |
| `em2` PumpSpeedMin | P427, p. 63 | 20 to 100 % | 20 % to the maximum speed | 20 to 100, at most `PumpSpeedMax` |
| `em2` SolarYieldHC | P431, p. 67 | a list | a list | the whole list |
| `em2` FrostProtectionTemp | P426, p. 62 | -10.0 to 10.0 °C | the same | -10.0 to 10.0 |
| `em2` RoomThermostatFunction | P505, p. 82 | off, day off, 1.0 to 3.0 K | off, day off, 1, 2, 3 K | -1, 0, 1 to 3 by 1 |
| `em2` OutsideSensorCorrection | P405, p. 56 | -4.0 to 4.0 K | the same | -4.0 to 4.0 |
| `em2` PumpSpeedVariant | P429, p. 65 | a list | a list | the whole list |
| `fs1` OperatingMode | P111, user p. 16 | a list | a list | the seven choices of the panel |
| `fs1` ReducedOperation | P501, p. 78 | a list | a list | the whole list |
| `em2` OperatingMode | P111, user p. 16 | a list | a list | the seven choices of the panel |
| `em2` ReducedOperation | P501, p. 78 | a list | a list | the whole list |
| `ka` DHWLoadingPriority | none | no parameter in the manager's manual | none on record for the manager | Priority, Parallel |

- **Wider than printed**: the reduced hot-water setpoint (80 °C on `ka`, 85 °C on `fs1`, instead of 50), the maximum hot-water
  temperature of `fs1` (from 8 instead of 40 °C), the maximum pump speed (from 20 instead of 50 %), the two flow setpoints
  (8 to 85 °C, within the flow limits).
- **Narrower than printed**: the maximum hot-water setpoint of `ka` (65 instead of 80 °C). The manual warns of scalding above 60 °C.
- A limit that is another setting is in the metadata (`above`, `below`), not in ebusd. `NormalSupplyTemp` and `SetbackSupplyTemp` are in the user
  manual, but are written at the ebusd level `install`, that of the flow limits which bound them. The fixed numbers are the fixed limits of the form's
  own field, and ebusd refuses a write outside them (tried on the build v26.1-weishaupt.3 without a bus: `argument value out of valid range`). Reads have no range: a device may hold any value, and it is shown.
- No manual prints a step for the other temperatures; 0.5 is that of the settings already written.
- `SolarSetpointReduction` and `RoomSensorCorrection` have no step in the definitions: no source on record gives one. 0.5 was written.
- The definitions write only the entries offered at the panel, a decision of the same day: not BoilerStandby (20) in `OperatingMode`. Of
  `DHWLoadingPriority` they write the two values of the test; Sliding is not among them.
- **`DHWLoadingPriority` at the panel**: the manual of the room unit and module (83277504 p. 59) says that the direct heating circuit always has the
  setting "priority" and that the parameter is hidden for it; `15` is the manager, whose own circuit is the direct one. So the panel offers no choice
  there, and the two entries rest on the test alone: the register took Parallel and gave it back. An effect on the heating was not observed.

## Not verified

A [second session](write-tests-2-2026-12-27.md) on the same day tried other settings and the room unit and module of circuit 3. It also showed what line 34 did unnoticed: Standby and back clears the years of the holiday dates.

- The ends of the ranges: one neighbouring value was written, not the limits. What a device does with a value outside them was not tried.
- `OperatingMode`: `fs1` was seen to take Standby and SetbackOperation, `em2` SetbackOperation and HeatingProgram2. The other
  choices of the panel are written on the strength of the value list.
- The months other than March, April, September and October; SupplyMax of `SolarYieldHC`; off and day off of `RoomThermostatFunction`,
  which took 1.5 and 1.0 (1.5 is not an entry of the form; it can be read, and the step is 1).
- The same settings on the other room units and modules, on the direct circuit of the manager, and on other software versions.
- The effect on the heating: only the stored value was compared. For `ka` LegionellaStartTime it was seen the same afternoon: the charge starts at the time written ([record](hot-water-start-2026-12-27.md)). How long the devices keep a value through a power cut was not tried.
- Writes from ebusd's own address `31`: all were sent from `ff`.
