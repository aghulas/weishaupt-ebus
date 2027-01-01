# Write tests of 15 installer settings, third session, 2026-12-27

Settings that the [first](write-tests-2026-12-27.md) and [second session](write-tests-2-2026-12-27.md) had not tried: the functions of inputs and outputs, the sequence change of the cascade, the type of a heating circuit, the mode of
the manager. 15 were changed over the bus, read back changed, and set back. Changing the type of a heating circuit and changing it back also moved the slope of its heating curve, and on one circuit the maximum flow temperature.

**In the definitions (after 4.8.0)**, by the owner's decision of the same day, 12 of the 15 have a write line, all at the level `install`: the seven of `ka`, `HeatingCircuitType` of `fs1`, `fs2` and `fs3`, `InputH1Function` of `fs1` and `fs3`.
The lists are those of the vendor tool (section "Lists"); the mode of the manager is written with 1, 5 and 11 only. `InputH1Function` of `fs2` is read there and written on `fs1` (`shared_with`).
`InputH1Function` of `em2` and `em3` has one too from 5.0.0, at the same level; whether it does anything on a module that runs a heating circuit is still not known.

## Equipment

The installation of the second session: the system manager WCM-KA (software 66.18, `15`, circuit `ka`), the room unit WCM-FS of heating circuits 1 and 2 (27.26, `35` and `75`, `fs1` and `fs2`), the room unit of
circuit 3 (27.26, `f5`, `fs3`), the heating modules WCM-EM of circuits 2 and 3 (72.03, `51` and `52`, `em2` and `em3`); two WTC-GB boilers on the same bus. ebusd of the fork, build v26.1-weishaupt.3, loaded with the messages of
the test program only. The software versions are those on record; they were not read again. According to the operator, nothing is wired to the inputs H1 and N1 of the manager and no pump to its output MFA 2.

The contact at the input H1 of both modules read closed each time it was read (`H1Status` `01 00`, lines 1, 2 and 9 to 14). The mode selected on the three room units
was setback operation (`OperatingMode` `09 12 01`: `04 00`), yet their room setpoint read 8.0 °C, the frost-protection value: the closed contact held the three circuits in standby. Circuit 1 has no module of its own; the H1 of module
`51` acts on circuits 1 and 2 ([on-site-displays-2026-11-29.md](on-site-displays-2026-11-29.md), section 5).

## What was done

As in the other two sessions, a program that can send only the telegrams of its table: reads `50 22` from `31`, writes `50 23` from source address `ff` whose checksum covers
register and value ([register-write-crc.md](register-write-crc.md)).

1. 19:00 to 19:04: a read-only run. The 111 settings to be watched, the 15 among them, held the expected values.
2. Four runs with writes, started at 19:06 (lines 3, 4, 5, 1, 2, 6 to 12, in this order), 19:20 (line 13), 19:26 (line 14) and 19:33 (line 15). The program stops by itself when a setting it did not write has moved, hence the separate
   runs after lines 12, 13 and 14.
   Per line: read the setting, its neighbours (the settings that might follow it), a few states and, in lines 10, 11, 13 and 14, the same register at the other address; write another value; 10 s later read the setting, the same register at the other address of the room unit
   for circuits 1 and 2, and the states; write the first value again; 10 s later read the setting, the same register at the other address, and the neighbours; if a neighbour has moved, put it back, 10 s later read
   the neighbours and then the setting once more (lines 12 to 14); read the states a last time.
3. 19:40 to 19:50: a last run without writes. About 12 minutes after the last write the 15 settings and the 96 others held the values they had before the session.

A setting counts as taken when the changed value is read back and then the first one: these devices also acknowledge a write they do not take
([write-methods.md](write-methods.md)). Before each run with writes the program listened to the bus (254, 263, 254 and 256 telegrams): none came from `ff` or `31`, and the state
telegrams of `03`, `13` and `f1` carried no fault.

## Results

Times are those at which a line was finished; the lines stand in the order in which they were run. The whole log (347 lines) was compared with the program's table: it holds 34 writes, the two of each line and the four that put a
neighbour back. All have the bytes of the table and the acknowledge `00`.

| no. | time | message | read request | before | test write | read back | restoring write | read back | result |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 19:10:47 | `ka` OutputMFA2Function | `1d a4 fd` | `02 00` CirculationPump | `18 a4 fd 00 00` Fault | `00 00` | `a0 a4 fd 02 00` | `02 00` | taken |
| 4 | 19:11:18 | `ka` SequenceChange | `61 ed fd` | `02 00` ByTime | `e8 ed fd 00 00` Sequence1 | `00 00` | `50 ed fd 02 00` | `02 00` | taken |
| 5 | 19:11:45 | `ka` InputH1Function | `d9 ef fd` | `03 00` SystemStandby | `40 ef fd 02 00` BoilerStandby | `02 00` | `1c ef fd 03 00` | `03 00` | taken |
| 1 | 19:12:24 | `em2` InputH1Function | `3e 65 0a` | `00 00` StandbyFrostProtection | `24 65 0a 01 00` HeatSourceLock | `01 00` | `78 65 0a 00 00` | `00 00` | taken |
| 2 | 19:12:55 | `em3` InputH1Function | `3e 65 0a` | `00 00` StandbyFrostProtection | `24 65 0a 01 00` HeatSourceLock | `01 00` | `78 65 0a 00 00` | `00 00` | taken |
| 6 | 19:13:24 | `ka` OutputMFA1Function | `1d f3 fd` | `03 00` FeedPump | `18 f3 fd 00 00` Fault | `00 00` | `fc f3 fd 03 00` | `03 00` | taken |
| 7 | 19:13:52 | `ka` OutputVAFunction | `a5 f1 fd` | `01 00` DHWPump | `08 f1 fd 00 00` Fault | `00 00` | `54 f1 fd 01 00` | `01 00` | taken |
| 8 | 19:14:19 | `ka` InputN1Signal | `cd c2 fd` | `00 00` Voltage2To10 | `90 c2 fd 01 00` Current4To20 | `01 00` | `cc c2 fd 00 00` | `00 00` | taken |
| 9 | 19:14:53 | `fs3` InputH1Function | `7e 5b 0a` | `00 00` StandbyFrostProtection | `88 5b 0a 01 00` SetbackLevel | `01 00` | `d4 5b 0a 00 00` | `00 00` | taken |
| 10 | 19:15:34 | `fs2` InputH1Function | `7e 5b 0a` | `00 00` StandbyFrostProtection | `88 5b 0a 01 00` SetbackLevel | `01 00` | `d4 5b 0a 00 00` | `00 00` | taken |
| 11 | 19:16:15 | `fs1` InputH1Function | `7e 5b 0a` | `00 00` StandbyFrostProtection | `88 5b 0a 01 00` SetbackLevel | `01 00` | `d4 5b 0a 00 00` | `00 00` | taken |
| 12 | 19:17:22 | `fs3` HeatingCircuitType | `19 73 09` | `03 00` Radiator70 | `20 73 09 05 00` Universal | `05 00` | `b4 73 09 03 00` | `03 00` | taken |
| 13 | 19:25:18 | `fs2` HeatingCircuitType | `19 73 09` | `03 00` Radiator70 | `20 73 09 05 00` Universal | `05 00` | `b4 73 09 03 00` | `03 00` | taken |
| 14 | 19:31:05 | `fs1` HeatingCircuitType | `19 73 09` | `02 00` Radiator60 | `20 73 09 05 00` Universal | `05 00` | `e8 73 09 02 00` | `02 00` | taken |
| 15 | 19:37:31 | `ka` OperatingMode | `09 12 01` | `0b 00` HeatingProgram1 | `5c 12 01 05 00` HolidaySummer | `05 00` | `90 12 01 0b 00` | `0b 00` | taken |

- **Lines 3, 6 and 7**: the outputs MFA 1, MFA 2 and VA of the manager read off before, during and after, so an effect of these three settings on a pump was not seen. The state message of MFA 2 is itself still a hypothesis.
- **Lines 1 and 2**: H1 of the module read closed and its mixer pump off throughout. Whether the setting does anything on a module that runs a heating circuit is not known.
- **Lines 4 and 5**: the three outputs read off throughout here too. The four positions of the boiler sequences did not move with line 4.
- **Line 8**: the voltage and the current at N1 read `00 00` throughout; nothing is wired there, so this shows no effect. Both messages are still hypotheses.
- In lines 1 to 11 and 15 no neighbour had moved. The holiday dates of the room units, among the neighbours of lines 1, 2 and 9 to 15, kept day, month and year.

## One value or two: the other address

The same register read at the other address of the room unit for circuits 1 and 2, with no write to that address in between. "After" is the read that follows the restoring write, before any neighbour was put back.

| no. | written at | read at | read request | before | while changed | after | result |
|---|---|---|---|---|---|---|---|
| 10 | `fs2` InputH1Function | `fs1` | `7e 5b 0a` | `00 00` | `01 00` | `00 00` | followed |
| 11 | `fs1` InputH1Function | `fs2` | `7e 5b 0a` | `00 00` | `01 00` | `00 00` | followed |
| 13 | `fs2` HeatingCircuitType | `fs1` | `19 73 09` | `02 00` | `02 00` | `02 00` | **its own value** |
| 14 | `fs1` HeatingCircuitType | `fs2` | `19 73 09` | `03 00` | `03 00` | `03 00` | **its own value** |

- **`35` and `75` keep one value of `InputH1Function`** (register 2651), tried both ways.
- **`HeatingCircuitType` is separate**, tried both ways: each heating circuit has its own. Until now this was known from reads only.
- Added to [the record of the shared store](room-units-shared-store.md), section 9.

## What a change of the circuit type rewrites

Lines 12 to 14: the type was set to Universal (`05 00`) and back. The neighbours read after the way back showed:

| no. | time | message | read request | before | after the way back | put back with | type before and after |
|---|---|---|---|---|---|---|---|
| 12 | 19:17:01 | `fs3` GradientCurve | `cd 0e 01` | `d2 00` 21.0 | `7d 00` 12.5 | `4c 0e 01 d2 00` | Radiator70 |
| 13 | 19:24:49 | `fs2` GradientCurve | `cd 0e 01` | `c8 00` 20.0 | `7d 00` 12.5 | `1c 0e 01 c8 00` | Radiator70 |
| 14 | 19:30:37 | `fs1` SupplyMaxTemp | `64 28 00` | `ee 02` 75.0 | `8a 02` 65.0 | `66 28 00 ee 02` | Radiator60 |
| 14 | 19:30:37 | `fs1` GradientCurve | `cd 0e 01` | `be 00` 19.0 | `64 00` 10.0 | `7c 0e 01 be 00` | Radiator60 |

- **The slope of the heating curve is not kept.** It came back as 12.5 on the two circuits with Radiator70 and as 10.0 on the one with Radiator60. These are the factory slopes of the two types
  (83277704 p. 33, see [heating-curve.md](heating-curve.md)).
- **Which of the two writes did it is not shown**: while Universal stood, the neighbours were not read. The factory slope of Universal is 10.0. So the 12.5 of `fs2` and `fs3` most likely comes from the write back to Radiator70;
  whether the write of Universal had moved the slope before is not known. On `fs1` 10.0 is the factory slope of both types and tells nothing.
- **`SupplyMaxTemp`** went from 75.0 to 65.0 °C on `fs1`. On `fs2` and `fs3` it read 75.0 afterwards; whether it was written again with the same value is not known. The factory value on record for this parameter is
  75 °C (83277504 pp. 57 to 58). A likely reading, not proven: 65.0 belongs to Radiator60. On a third-party installation a room unit writes type 2 (Radiator60) and a maximum of 65.0 to its module
  ([wtc60-sw1200-third-party-log.md](wtc60-sw1200-third-party-log.md), "Other traffic"), and here `fs1` is the only circuit of that type. The write of Universal could have set it as well.
- **What did not move** on the unit written: control variation, minimum flow temperature, switch-on lead time, the normal, setback and frost-protection room setpoints, summer / winter changeover, frost limit, boost,
  the function of H1, operating mode, reduced operation, holiday level and dates; on `fs1` and `fs2` also `SwitchOnAdvance` (`72 09`), which was not compared on `fs3`. On circuits 1 and 2 the slope and the maximum flow temperature of the other address did not move either. The slope and the flow limits of the module
  (`em3` in line 12, `em2` in line 13), or of the manager's own circuit (`em1`, line 14), stayed as well, also at the last check.
- The flow setpoint of the circuit (`2c 04 00`) read `98 00` (15.2) before, `97 00` (15.1) while Universal stood and `98 00` once the slope had been put back, on all three circuits. The step is too small to conclude from.
- **For a client**: read `GradientCurve` and `SupplyMaxTemp` before a change of the type. When the type goes back, write them again. When the new type stays, the old values may not fit it (slope range per type: 83277704 p. 33; a floor type has a maximum of 50 °C): set values for the new type.

The vendor tool, on a simulated bus, sent the type and the maximum flow temperature for a floor type and no slope ([record](vendor-tool-simulated-settings-2026-12-27.md)).

## Lines 9 to 11: the function of the input H1 acts within seconds

With the contact closed, the function of the input H1 of the room unit was changed from standby to the setback level. The contact is that of the module of the circuit; for circuit 1 (line 11), which has none, it is that of
module `51`, shared with circuit 2. So the rows of `em2` under line 11 are the module of circuit 2.

| no. | message | read request | before | while changed | after |
|---|---|---|---|---|---|
| 9 | `fs3` RoomSetpointTemp | `08 12 00` | `50 00` 8.0 | `8c 00` 14.0 | `50 00` 8.0 |
| 9 | `fs3` SupplyHCSetTemp | `2c 04 00` | `98 00` 15.2 | `69 01` 36.1 | `98 00` 15.2 |
| 9 | `em3` H1Status | `32 29 0a` | `01 00` on | `01 00` on | `01 00` on |
| 9 | `em3` MixerPump | `70 52 00` | `00 00` off | `00 00` off | `00 00` off |
| 9 | `ka` HeatDemandTemp | `b8 02 00` | `8c 00` 14.0 | `b9 01` 44.1 | `b9 01` 44.1 |
| 10 | `fs2` RoomSetpointTemp | `08 12 00` | `50 00` 8.0 | `8c 00` 14.0 | `50 00` 8.0 |
| 10 | `fs2` SupplyHCSetTemp | `2c 04 00` | `98 00` 15.2 | `62 01` 35.4 | `98 00` 15.2 |
| 10 | `em2` H1Status | `32 29 0a` | `01 00` on | `01 00` on | `01 00` on |
| 10 | `em2` MixerPump | `70 52 00` | `00 00` off | `00 00` off | `00 00` off |
| 10 | `ka` HeatDemandTemp | `b8 02 00` | `8c 00` 14.0 | `97 01` 40.7 | `97 01` 40.7 |
| 11 | `fs1` RoomSetpointTemp | `08 12 00` | `50 00` 8.0 | `8c 00` 14.0 | `50 00` 8.0 |
| 11 | `fs1` SupplyHCSetTemp | `2c 04 00` | `98 00` 15.2 | `5b 01` 34.7 | `98 00` 15.2 |
| 11 | `em2` H1Status | `32 29 0a` | `01 00` on | `01 00` on | `01 00` on |
| 11 | `em2` MixerPump | `70 52 00` | `00 00` off | `00 00` off | `00 00` off |
| 11 | `ka` HeatDemandTemp | `b8 02 00` | `8c 00` 14.0 | `97 01` 40.7 | `97 01` 40.7 |

- At the reading, about 10 s after the write, the room setpoint of the circuit had gone from 8.0 to 14.0 °C and its flow setpoint had risen. 8.0 and 14.0 are the frost-protection and setback room setpoints stored in the three units.
- **Value 0 holds the circuit at frost protection, value 1 does not.** That is what the list of the vendor tool says of 0. For 1 the reading agrees with its "setback level" but does not prove it: setback operation was also the mode
  selected on the three units, so a contact without any effect would have given 14.0 too. A test with another mode selected would tell.
- At the last reading of the line both had returned. The heat demand at the manager was still raised then; at the first reading of the next line it was 14.0 again (lines 10, 11 and 12).
- The mixer pump of circuit 3 (`em3`, line 9) and of circuit 2 (`em2`, lines 10 and 11) read off all the time. Whether it would have started later is not known. No pump of circuit 1 was read.
- In lines 10 and 11 the two setpoints were read at the address written only, not at the other one.

## Line 15: the manager in summer mode

| no. | message | read request | before | while changed | after |
|---|---|---|---|---|---|
| 15 | `fs1` RoomSetpointTemp | `08 12 00` | `50 00` 8.0 | `32 00` 5.0 | `50 00` 8.0 |
| 15 | `fs1` SupplyHCSetTemp | `2c 04 00` | `98 00` 15.2 | `32 00` 5.0 | `98 00` 15.2 |
| 15 | `fs2` RoomSetpointTemp | `08 12 00` | `50 00` 8.0 | `32 00` 5.0 | `50 00` 8.0 |
| 15 | `fs2` SupplyHCSetTemp | `2c 04 00` | `98 00` 15.2 | `32 00` 5.0 | `98 00` 15.2 |
| 15 | `fs3` RoomSetpointTemp | `08 12 00` | `50 00` 8.0 | `32 00` 5.0 | `50 00` 8.0 |
| 15 | `fs3` SupplyHCSetTemp | `2c 04 00` | `98 00` 15.2 | `32 00` 5.0 | `98 00` 15.2 |
| 15 | `ka` HeatDemandTemp | `b8 02 00` | `8c 00` 14.0 | `8c 00` 14.0 | `8c 00` 14.0 |

- **The mode of the manager acts on all three heating circuits**: about 10 s after the write their room setpoint and flow setpoint read 5.0, and at the last reading of the line they had returned.
- 34 neighbours were the same before the change and after the way back: the modes of the three circuits and two modules, reduced operation, the holiday level and dates, and settings of the manager. They were not read while the summer mode stood.
- 5 is `HolidaySummer` in the list the definitions share with the heating circuits; the vendor tool calls it summer on the manager ([vendor-tool-settings-coding-2026-12-23.md](vendor-tool-settings-coding-2026-12-23.md)). No reading of the display is on record.

## Lists

What the vendor service tool offers ([catalogue of its windows](vendor-tool-window-catalogue.toml)), and what was held or taken on this installation in this session. The numbers count from 0 in the order of the list, except for the mode.
The parameter numbers 521 to 526 are those the tool showed on this installation ([service-tool-pass-2026-11-29.md](service-tool-pass-2026-11-29.md)); the catalogue has 522, 523 and 525 where this table has 523 (VA), 524 (H1) and 526 (N1).

| message | parameter | list of the tool | seen here |
|---|---|---|---|
| `ka` OutputMFA1Function, OutputVAFunction | 521, 523 | fault, hot-water pump, circulation pump, feed pump | 0 and 3; 0 and 1 |
| `ka` OutputMFA2Function | 522 | the same, and neutralisation pump | 0, 2 |
| `ka` InputH1Function | 524 | six choices, 0 to 5 ([record](vendor-tool-simulated-settings-2026-12-27.md); 83258404 p. 75) | 2, 3 |
| `ka` InputN1Signal | 526 | 2 to 10 V, 4 to 20 mA | 0, 1 |
| `ka` SequenceChange | 531 | sequence 1, sequence 2, by time, by load | 0, 2 |
| `ka` OperatingMode | none on record | 0 service, 1 standby, 5 summer, 11 automatic, 20 standby of the boiler ([record](vendor-tool-settings-coding-2026-12-23.md)) | 5, 11 |
| `fs1`, `fs2`, `fs3` InputH1Function | P401 | standby with frost protection, setback level, normal level | 0, 1 |
| `em2`, `em3` InputH1Function | P402 | standby with frost protection, heat source lock, circulation request ([record](module-hot-water-settings.md)) | 0, 1 |
| `fs1`, `fs2`, `fs3` HeatingCircuitType | P313, P314 | two floor types, radiator 60, radiator 70, convector, universal (83277504 p. 48) | 2, 3, 5 |

## Settings left out

| setting | reason |
|---|---|
| `ka` BoilerSequence1First, BoilerSequence1Second, BoilerSequence2First, BoilerSequence2Second | written one position at a time, a sequence holds the same boiler twice until the second write ([record](vendor-tool-simulated-settings-2026-12-27.md)); what a real manager does meanwhile is not known |
| `fs1`, `fs2`, `fs3` ScreedDryingFunction | every value but off starts a heating programme, and the manual (83277504 pp. 69 to 77) does not say that off clears it: a clean way back is not certain |
| `fs1`, `fs3` RoomSensorConfig | shows the sensor the unit has found; the vendor tool displays it and does not write it |

## Not verified

- The entries of the lists that were not written: one other value per setting was tried. For the mode of the manager that leaves 1 (standby), which the definitions can write. For the circuit type neither a floor type nor the convector, so not whether a unit lowers the maximum flow temperature to 50 °C by itself.
- Which of the two writes of lines 12 to 14 rewrites the slope, and the maximum flow temperature of `fs1`. A read of both while the other type stands would tell.
- That value 1 of the room units' `InputH1Function` imposes the setback level: the selected mode gave the same setpoint (lines 9 to 11). Value 2 imposes the normal level, seen on 2027-01-01 ([record](write-tests-5-2027-01-01.md)).
- The effect of lines 1 to 8 on a pump, a boiler or the cascade.
- The weekly programs: they were not among the settings compared.
- The type stored in the modules (their own register 2419).
- The same settings on other software versions, and writes from ebusd's own address `31`: all were sent from `ff`.
