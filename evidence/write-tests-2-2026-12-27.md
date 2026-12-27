# Write tests of 65 settings, second session, 2026-12-27

The settings left out of the [first session](write-tests-2026-12-27.md): 61 were changed over the bus, read back changed, and set back. Four
were not taken: the months of the holiday dates, written with 0. Setting a room unit to Standby and back cleared the years of its
holiday period.

## Equipment

The installation of the first session, this time with more devices: the system manager WCM-KA (software 66.18, `15`, circuit `ka`, and its own heating circuit at `50`, `em1`), the room unit
WCM-FS of heating circuits 1 and 2 (27.26, `35` and `75`, `fs1` and `fs2`), the room unit of circuit 3 (27.26, `f5`, `fs3`), the heating modules WCM-EM of circuits
2 and 3 (72.03, `51` and `52`, `em2` and `em3`); two WTC-GB boilers on the same bus. ebusd of the fork, build v26.1-weishaupt.3, definitions 4.8.0. The software
versions are those on record; they were not read again.

## What was done

As in the first session, a program that can send only the telegrams of its table: reads `50 22` from `31`, writes `50 23` from source address `ff` whose checksum covers
register and value ([register-write-crc.md](register-write-crc.md)).

1. 11:27 to 11:30: a read-only pass over the 65 settings. 63 held the value of the column "before"; the two holiday years of `fs1` read 0 (below).
2. 11:39 to 11:41: these two years written back to 26 and 27 (`04 1d 01 1a 00`, `ec 20 01 1b 00`), each read back.
3. 11:44 to 12:09: lines 1 to 53. 12:14 to 12:24: lines 54 to 65.
   Per line: read, also at the other address that may share the value; write another value; read both at least 10 s later; write the first value again; read it back. For the
   lines of `fs1`, `fs2`, `fs3` and `em3` the holiday dates of the circuit's room unit were read before and after the line.
4. 12:42 to 12:44: a last pass over the 65 settings. All held the value of the column "before".

A setting counts as taken when the changed value is read back and then the first one: these devices also acknowledge a write they do not take
([write-methods.md](write-methods.md)). Before each part the program listened to the bus (256, 253, 253 and 85 telegrams): none came from `ff` or `31`, and the state
telegrams of `03`, `13` and `f1` carried no fault.

## Results

Times are those at which a line was finished. The test write of line 27 ended in a read timeout, with no acknowledge seen, and the new value was read back all the same. No other write is known
to have lacked its acknowledge `00`, but not each one is on record:

- The log extract kept beside this record holds 690 of the 1134 lines of the log. It has no telegram of the test part for lines 1 to 4, 31 to 39 and 54, and for lines 16, 40 and 55 only some of them.
- For these 17 lines the bytes are those of the program's table, and the verdict of the log stands for the exchange. The program compares each telegram sent with its table and stops at a difference; it says "taken" only
  when it has read back the changed value and then the first one, and closes a line only when the restoring write was acknowledged.
- The acknowledge of their **test** write is therefore not shown, except for line 55, whose verdict names it. That the value was taken does not depend on it.

| no. | time | message | read request | before | test write | read back | restoring write | read back | result |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 11:48:00 | `ka` DHWProgramSun3 | `5b 72 17` | `80 80` empty | `d4 72 17 09 08` 02:00-02:15 | `09 08` | `a8 72 17 80 80` | `80 80` | taken |
| 2 | 11:48:24 | `ka` CircProgramSun3 | `56 72 1a` | `80 80` empty | `b0 72 1a 09 08` 02:00-02:15 | `09 08` | `cc 72 1a 80 80` | `80 80` | taken |
| 3 | 11:48:49 | `fs1` CircWithLegionella | `f3 f3 13` | `00 00` off | `e8 f3 13 01 00` on | `01 00` | `b4 f3 13 00 00` | `00 00` | taken |
| 4 | 11:49:14 | `fs1` DHWLegionellaDay | `5d 01 01` | `05 00` Friday | `98 01 01 04 00` Thursday | `04 00` | `c4 01 01 05 00` | `05 00` | taken |
| 5 | 11:49:40 | `fs1` LegionellaCirculationTime | `29 b1 09` | `b4 00` 180 | `b8 b1 09 c3 00` 195 | `c3 00` | `84 b1 09 b4 00` | `b4 00` | taken |
| 6 | 11:50:06 | `fs1` LegionellaSetpoint | `3d 87 05` | `58 02` 60.0 | `ce 87 05 53 02` 59.5 | `53 02` | `72 87 05 58 02` | `58 02` | taken |
| 7 | 11:50:31 | `fs1` SummerTimeStartDay | `09 de fd` | `19 00` 25 | `7c de fd 1a 00` 26 | `1a 00` | `98 de fd 19 00` | `19 00` | taken |
| 8 | 11:50:56 | `fs1` SummerTimeStartMonth | `55 df fd` | `03 00` March | `08 df fd 04 00` April | `04 00` | `c0 df fd 03 00` | `03 00` | taken |
| 9 | 11:51:22 | `fs1` SummerTimeEndDay | `49 e0 fd` | `19 00` 25 | `d0 e0 fd 1a 00` 26 | `1a 00` | `34 e0 fd 19 00` | `19 00` | taken |
| 10 | 11:51:47 | `fs1` SummerTimeEndMonth | `15 e1 fd` | `0a 00` October | `8c e1 fd 09 00` September | `09 00` | `68 e1 fd 0a 00` | `0a 00` | taken |
| 11 | 11:52:12 | `fs2` LegionellaSolar | `4b f1 13` | `00 00` off | `f8 f1 13 01 00` on | `01 00` | `a4 f1 13 00 00` | `00 00` | taken |
| 12 | 11:52:37 | `fs2` CircWithLegionella | `f3 f3 13` | `00 00` off | `e8 f3 13 01 00` on | `01 00` | `b4 f3 13 00 00` | `00 00` | taken |
| 13 | 11:53:02 | `fs3` LegionellaSolar | `4b f1 13` | `00 00` off | `f8 f1 13 01 00` on | `01 00` | `a4 f1 13 00 00` | `00 00` | taken |
| 14 | 11:53:26 | `fs3` LegionellaStartTime | `d5 f4 fd` | `58 00` 22:00 | `20 f4 fd 57 00` 21:45 | `57 00` | `b0 f4 fd 58 00` | `58 00` | taken |
| 15 | 11:53:50 | `fs3` DHWSetbackTemp | `12 8a 02` | `90 01` 40.0 | `69 8a 02 95 01` 40.5 | `95 01` | `19 8a 02 90 01` | `90 01` | taken |
| 16 | 11:54:15 | `fs3` DHWMaxTemp | `ad 81 01` | `58 02` 60.0 | `b6 81 01 53 02` 59.5 | `53 02` | `0a 81 01 58 02` | `58 02` | taken |
| 17 | 11:54:39 | `fs3` CircWithLegionella | `f3 f3 13` | `00 00` off | `e8 f3 13 01 00` on | `01 00` | `b4 f3 13 00 00` | `00 00` | taken |
| 18 | 11:55:03 | `fs3` DHWLegionellaDay | `5d 01 01` | `05 00` Friday | `98 01 01 04 00` Thursday | `04 00` | `c4 01 01 05 00` | `05 00` | taken |
| 19 | 11:55:28 | `fs3` LegionellaCirculationTime | `29 b1 09` | `b4 00` 180 | `b8 b1 09 c3 00` 195 | `c3 00` | `84 b1 09 b4 00` | `b4 00` | taken |
| 20 | 11:55:52 | `fs3` LegionellaSetpoint | `3d 87 05` | `58 02` 60.0 | `ce 87 05 53 02` 59.5 | `53 02` | `72 87 05 58 02` | `58 02` | taken |
| 21 | 11:56:17 | `fs3` SummerTimeStartDay | `09 de fd` | `19 00` 25 | `7c de fd 1a 00` 26 | `1a 00` | `98 de fd 19 00` | `19 00` | taken |
| 22 | 11:56:41 | `fs3` SummerTimeStartMonth | `55 df fd` | `03 00` March | `08 df fd 04 00` April | `04 00` | `c0 df fd 03 00` | `03 00` | taken |
| 23 | 11:57:06 | `fs3` SummerTimeEndDay | `49 e0 fd` | `19 00` 25 | `d0 e0 fd 1a 00` 26 | `1a 00` | `34 e0 fd 19 00` | `19 00` | taken |
| 24 | 11:57:30 | `fs3` SummerTimeEndMonth | `15 e1 fd` | `0a 00` October | `8c e1 fd 09 00` September | `09 00` | `68 e1 fd 0a 00` | `0a 00` | taken |
| 25 | 11:57:54 | `fs3` WTCDelay | `9a 14 06` | `00 00` 0 | `2c 14 06 0a 00` 10 | `0a 00` | `cc 14 06 00 00` | `00 00` | taken |
| 26 | 11:58:19 | `fs3` BuildingConstruction | `65 28 01` | `01 00` Light | `a0 28 01 00 00` Heavy | `00 00` | `fc 28 01 01 00` | `01 00` | taken |
| 27 | 11:58:42 | `em2` DHWSwitchDiff | `79 40 01` | `e2 ff` -3.0 | `eb 40 01 dd ff` -3.5 | `dd ff` | `f7 40 01 e2 ff` | `e2 ff` | taken |
| 28 | 11:59:06 | `em2` MaxDHWChargingTime | `f1 80 01` | `00 00` 0 | `70 80 01 0a 00` 10 | `0a 00` | `90 80 01 00 00` | `00 00` | taken |
| 29 | 11:59:29 | `em2` CirculationReturnSetTemp | `cc a9 04` | `2c 01` 30.0 | `a1 a9 04 31 01` 30.5 | `31 01` | `39 a9 04 2c 01` | `2c 01` | taken |
| 30 | 11:59:54 | `em3` DHWSwitchDiff | `79 40 01` | `e2 ff` -3.0 | `eb 40 01 dd ff` -3.5 | `dd ff` | `f7 40 01 e2 ff` | `e2 ff` | taken |
| 31 | 12:00:18 | `em3` MaxDHWChargingTime | `f1 80 01` | `00 00` 0 | `70 80 01 0a 00` 10 | `0a 00` | `90 80 01 00 00` | `00 00` | taken |
| 32 | 12:00:43 | `em3` CirculationReturnSetTemp | `cc a9 04` | `2c 01` 30.0 | `a1 a9 04 31 01` 30.5 | `31 01` | `39 a9 04 2c 01` | `2c 01` | taken |
| 33 | 12:01:07 | `em3` SolarSetpointReduction | `ac 81 00` | `00 00` 0.0 | `54 81 00 05 00` 0.5 | `05 00` | `24 81 00 00 00` | `00 00` | taken |
| 34 | 12:01:32 | `em3` RoomInfluenceP | `91 0f 01` | `05 00` 5 | `50 0f 01 06 00` 6 | `06 00` | `b4 0f 01 05 00` | `05 00` | taken |
| 35 | 12:01:56 | `em3` NormalSupplyTemp | `39 29 01` | `ee 02` 75.0 | `1a 29 01 e9 02` 74.5 | `e9 02` | `d2 29 01 ee 02` | `ee 02` | taken |
| 36 | 12:02:21 | `em3` SetbackSupplyTemp | `dd 2a 01` | `c2 01` 45.0 | `e5 2a 01 bd 01` 44.5 | `bd 01` | `81 2a 01 c2 01` | `c2 01` | taken |
| 37 | 12:02:45 | `em3` PumpSpeedMax | `ad 2f 01` | `64 00` 100 | `38 2f 01 63 00` 99 | `63 00` | `f0 2f 01 64 00` | `64 00` | taken |
| 38 | 12:03:09 | `em3` PumpSpeedMin | `8d 30 01` | `32 00` 50 | `08 30 01 33 00` 51 | `33 00` | `54 30 01 32 00` | `32 00` | taken |
| 39 | 12:03:34 | `em3` SolarYieldHC | `06 ae 06` | `00 00` Off | `30 ae 06 01 00` HeatingProgram3 | `01 00` | `6c ae 06 00 00` | `00 00` | taken |
| 40 | 12:03:59 | `em3` FrostProtectionTemp | `0a 00 0a` | `32 00` 5.0 | `a0 00 0a 2d 00` 4.5 | `2d 00` | `80 00 0a 32 00` | `32 00` | taken |
| 41 | 12:04:23 | `em3` RoomThermostatFunction | `ce 1c 0a` | `0a 00` 1.0 | `c8 1c 0a 14 00` 2.0 | `14 00` | `b4 1c 0a 0a 00` | `0a 00` | taken |
| 42 | 12:04:47 | `em3` OutsideSensorCorrection | `2c 1f 0c` | `00 00` 0.0 | `50 1f 0c 05 00` 0.5 | `05 00` | `20 1f 0c 00 00` | `00 00` | taken |
| 43 | 12:05:12 | `em3` PumpSpeedVariant | `6c 21 0c` | `00 00` ByOperatingLevel | `d0 21 0c 01 00` ByCurve | `01 00` | `8c 21 0c 00 00` | `00 00` | taken |
| 44 | 12:05:37 | `fs2` WTCDelay | `9a 14 06` | `00 00` 0 | `2c 14 06 0a 00` 10 | `0a 00` | `cc 14 06 00 00` | `00 00` | taken |
| 45 | 12:06:03 | `fs1` DHWLoadingPriority | `d8 23 00` | `02 00` Parallel | `18 23 00 01 00` Sliding | `01 00` | `fc 23 00 02 00` | `02 00` | taken |
| 46 | 12:06:28 | `fs2` DHWLoadingPriority | `d8 23 00` | `02 00` Parallel | `18 23 00 01 00` Sliding | `01 00` | `fc 23 00 02 00` | `02 00` | taken |
| 47 | 12:06:52 | `fs3` DHWLoadingPriority | `d8 23 00` | `02 00` Parallel | `18 23 00 01 00` Sliding | `01 00` | `fc 23 00 02 00` | `02 00` | taken |
| 48 | 12:07:15 | `em2` MixerParameter | `61 8f 01` | `50 00` 8.0 | `c0 8f 01 5a 00` 9.0 | `5a 00` | `20 8f 01 50 00` | `50 00` | taken |
| 49 | 12:07:40 | `em3` MixerParameter | `61 8f 01` | `50 00` 8.0 | `c0 8f 01 5a 00` 9.0 | `5a 00` | `20 8f 01 50 00` | `50 00` | taken |
| 50 | 12:08:04 | `em3` ReducedOperation | `35 32 01` | `01 00` Setback | `70 32 01 00 00` Antifreeze | `00 00` | `2c 32 01 01 00` | `01 00` | taken |
| 51 | 12:08:29 | `em3` OperatingMode | `09 12 01` | `0c 00` HeatingProgram2 | `00 12 01 04 00` SetbackOperation | `04 00` | `58 12 01 0c 00` | `0c 00` | taken |
| 52 | 12:08:53 | `fs3` ReducedOperation | `35 32 01` | `01 00` Setback | `70 32 01 00 00` Antifreeze | `00 00` | `2c 32 01 01 00` | `01 00` | taken |
| 53 | 12:09:30 | `fs3` OperatingMode | `09 12 01` | `04 00` SetbackOperation | `70 12 01 01 00` Standby | `01 00` | `00 12 01 04 00` | `04 00` | taken |
| 54 | 12:17:37 | `fs1` HolidayEndDay | `7d 1e 01` | `02 00` 2 | `4c 1e 01 00 00` 0 | `00 00` | `f4 1e 01 02 00` | `02 00` | taken |
| 55 | 12:18:32 | `fs1` HolidayEndMonth | `21 1f 01` | `01 00` 1 | `44 1f 01 00 00` 0 | `01 00` | `18 1f 01 01 00` | `01 00` | **not taken** |
| 56 | 12:18:58 | `fs1` HolidayEndYear | `3d 20 01` | `1b 00` 27 | `e0 20 01 00 00` 0 | `00 00` | `ec 20 01 1b 00` | `1b 00` | taken |
| 57 | 12:19:24 | `fs1` HolidayStartDay | `0d 1b 01` | `17 00` 23 | `64 1b 01 00 00` 0 | `00 00` | `1c 1b 01 17 00` | `17 00` | taken |
| 58 | 12:20:19 | `fs1` HolidayStartMonth | `c5 1c 01` | `0c 00` 12 | `5c 1c 01 00 00` 0 | `0c 00` | `28 1c 01 0c 00` | `0c 00` | **not taken** |
| 59 | 12:20:45 | `fs1` HolidayStartYear | `99 1d 01` | `1a 00` 26 | `54 1d 01 00 00` 0 | `00 00` | `04 1d 01 1a 00` | `1a 00` | taken |
| 60 | 12:21:09 | `fs3` HolidayEndDay | `7d 1e 01` | `02 00` 2 | `4c 1e 01 00 00` 0 | `00 00` | `f4 1e 01 02 00` | `02 00` | taken |
| 61 | 12:22:03 | `fs3` HolidayEndMonth | `21 1f 01` | `01 00` 1 | `44 1f 01 00 00` 0 | `01 00` | `18 1f 01 01 00` | `01 00` | **not taken** |
| 62 | 12:22:28 | `fs3` HolidayEndYear | `3d 20 01` | `1b 00` 27 | `e0 20 01 00 00` 0 | `00 00` | `ec 20 01 1b 00` | `1b 00` | taken |
| 63 | 12:22:52 | `fs3` HolidayStartDay | `0d 1b 01` | `17 00` 23 | `64 1b 01 00 00` 0 | `00 00` | `1c 1b 01 17 00` | `17 00` | taken |
| 64 | 12:23:46 | `fs3` HolidayStartMonth | `c5 1c 01` | `0c 00` 12 | `5c 1c 01 00 00` 0 | `0c 00` | `28 1c 01 0c 00` | `0c 00` | **not taken** |
| 65 | 12:24:11 | `fs3` HolidayStartYear | `99 1d 01` | `1a 00` 26 | `54 1d 01 00 00` 0 | `00 00` | `04 1d 01 1a 00` | `1a 00` | taken |

The program slots are shown as start-end; their bytes are the end first. Lines 55, 58, 61 and 64 were also read 10 s after the restoring write and again 30 s later: never 0.

## One value or two: the other address

The same register read at the other address before the test write and while the changed value stood, with no write to that address in between.

| no. | written at | read at | read request | before | while changed | result |
|---|---|---|---|---|---|---|
| 1 | `ka` DHWProgramSun3 | `em1` | `5b 72 17` | `80 80` | `09 08` | followed |
| 2 | `ka` CircProgramSun3 | `em1` | `56 72 1a` | `80 80` | `09 08` | followed |
| 3 | `fs1` CircWithLegionella | `fs2` | `f3 f3 13` | `00 00` | `01 00` | followed |
| 4 | `fs1` DHWLegionellaDay | `fs2` | `5d 01 01` | `05 00` | `04 00` | followed |
| 5 | `fs1` LegionellaCirculationTime | `fs2` | `29 b1 09` | `b4 00` | `c3 00` | followed |
| 6 | `fs1` LegionellaSetpoint | `fs2` | `3d 87 05` | `58 02` | `53 02` | followed |
| 7 | `fs1` SummerTimeStartDay | `fs2` | `09 de fd` | `19 00` | `1a 00` | followed |
| 8 | `fs1` SummerTimeStartMonth | `fs2` | `55 df fd` | `03 00` | `04 00` | followed |
| 9 | `fs1` SummerTimeEndDay | `fs2` | `49 e0 fd` | `19 00` | `1a 00` | followed |
| 10 | `fs1` SummerTimeEndMonth | `fs2` | `15 e1 fd` | `0a 00` | `09 00` | followed |
| 11 | `fs2` LegionellaSolar | `fs1` | `4b f1 13` | `00 00` | `01 00` | followed |
| 12 | `fs2` CircWithLegionella | `fs1` | `f3 f3 13` | `00 00` | `01 00` | followed |
| 44 | `fs2` WTCDelay | `fs1` | `9a 14 06` | `00 00` | `0a 00` | followed |
| 45 | `fs1` DHWLoadingPriority | `fs2` | `d8 23 00` | `02 00` | `02 00` | **its own value** |
| 46 | `fs2` DHWLoadingPriority | `fs1` | `d8 23 00` | `02 00` | `02 00` | **its own value** |
| 54 | `fs1` HolidayEndDay | `fs2` | `7d 1e 01` | `02 00` | `00 00` | followed |
| 55 | `fs1` HolidayEndMonth | `fs2` | `21 1f 01` | `01 00` | `01 00` | nothing to conclude, the write was not taken |
| 56 | `fs1` HolidayEndYear | `fs2` | `3d 20 01` | `1b 00` | `00 00` | followed |
| 57 | `fs1` HolidayStartDay | `fs2` | `0d 1b 01` | `17 00` | `00 00` | followed |
| 58 | `fs1` HolidayStartMonth | `fs2` | `c5 1c 01` | `0c 00` | `0c 00` | nothing to conclude, the write was not taken |
| 59 | `fs1` HolidayStartYear | `fs2` | `99 1d 01` | `1a 00` | `00 00` | followed |

- **`35` and `75` keep one value** of `CircWithLegionella`, `DHWLegionellaDay`, `LegionellaCirculationTime`, `LegionellaSetpoint`, the four dates of summer time (written at `35`), `LegionellaSolar`
  and `WTCDelay` (written at `75`). `CircWithLegionella` was tried both ways. Added to [the record of the shared store](room-units-shared-store.md), section 8.
- **`DHWLoadingPriority` is separate** on `35` and `75`, tried both ways: each heating circuit has its own.
- The program slots of `15` and `50` are one store, as known: the messages of `ka` are the second path to those of `em1`, which have the write lines.
- Not tried on `75`: `DHWSetbackTemp`, `DHWMaxTemp`, `LegionellaStartTime`.

## Standby clears the years of the holiday period

Line 53, `fs3`. The dates were read by their grouped requests, `d9 1b 01 1c 01 1d 01` (start) and `0d 1e 01 1f 01 20 01` (end).

| step | telegram to `f5` | answer | meaning |
|---|---|---|---|
| before | `d9 1b 01 1c 01 1d 01` | `17 00 0c 00 1a 00` | start 23.12.26 |
| before | `0d 1e 01 1f 01 20 01` | `02 00 01 00 1b 00` | end 02.01.27 |
| mode to Standby | `70 12 01 01 00` | `00` | read back `01 00` |
| mode back to SetbackOperation | `00 12 01 04 00` | `00` | read back `04 00` |
| 12:09:17 | `d9 1b 01 1c 01 1d 01` | `17 00 0c 00 00 00` | start 23.12, **year 0** |
| 12:09:17 | `0d 1e 01 1f 01 20 01` | `02 00 01 00 00 00` | end 02.01, **year 0** |
| 12:09:30 | the six dates written again | `00` each | read as before |

- Day and month stay, the two years are 0: no period is set any more ([holiday-dates.md](holiday-dates.md)).
- **What this proves and what not.** The dates were read right before the mode was changed and again after it was back; they were not read while the unit stood in Standby: the reading of 12:09:17 comes after the
  mode was written back and that value read, in the order of the telegrams and in that of the program, which waits 10 s after each of the two writes. So the round trip clears the years. That the write
  of Standby does it, and not the write that leaves it, is the likely reading, not shown.
- The same had happened to the unit of circuits 1 and 2: its years, 26 and 27 on 2026-12-25, read 0 at 06:12 on 2026-12-27, after its mode had been set to Standby and back at 06:03 (first session, line 34).
- Other mode changes did not move the dates: line 52 (`ReducedOperation` of the same unit) and line 51 (`em3`, HeatingProgram2 to SetbackOperation and back).
- For a client: read the two years before writing Standby to a room unit. Write them again once the unit has left Standby, and read them back: years written while it stands in Standby may be lost on leaving it.

## How an empty holiday period is coded

- **The year is what counts: 0 in the two years.** It is what the unit itself leaves after the change of mode, and it takes 0 in both years by a write (lines 56, 59, 62, 65).
- The day takes 0 as well (lines 54, 57, 60, 63).
- **The month does not** (lines 55, 58, 61, 64): 0 is acknowledged and the old month stays. A month is 1 to 12.
- So the six zeros that the vendor service tool writes for "no date" ([holiday-dates-zero.md](holiday-dates-zero.md)) would leave a real unit of this software with day 0, year 0 and the old month. An answer 0 of a real unit
  for a day is now on record; for a month there is none.
- The display of the unit was not looked at in either state.

## Ranges

As in the first session, the definitions follow the limits of the field in the vendor service tool ([catalogue of its windows](vendor-tool-window-catalogue.toml)), and lists hold only what the panel offers. Printed: the installation
manual of the room unit and module (83277504), or where "user" is said its user manual (83277704). The settings of `em3` and `fs3` that the first session tried on `em2` and `fs1`
have the ranges given there, with one exception in the table.

| message | parameter, page | printed | form | written by the definitions |
|---|---|---|---|---|
| `fs1`, `fs3` DHWLegionellaDay | P605, p. 89 | off, a day of the week, daily | the same | off and the seven days |
| `fs1`, `fs3` LegionellaCirculationTime | P609, p. 94 | 0:30 to 20:00 min | a list in steps of 15 s whose first number stands for 30 s, though the window shows each entry 30 s later | 30 to 1200 s by 15 ([coding](vendor-tool-dhw-settings-coding-2026-12-24.md)) |
| `fs1`, `fs3` LegionellaSetpoint | P606, p. 91 | 40.0 to 80.0 °C | 8.0 to 80.0 °C, at least the reduced hot-water setpoint | 8.0 to 80.0, at least `DHWSetbackTemp` |
| `fs1`, `fs3` CircWithLegionella | P608, p. 93 | off, on | the same | off, on |
| `fs1`, `fs3` SummerTimeStartDay, SummerTimeEndDay | P153, P154, user p. 40 | a date, no range | an empty entry, 1 to 31 | 1 to 31 |
| `fs1`, `fs3` SummerTimeStartMonth, SummerTimeEndMonth | P153, P154, user p. 40 | a date, no range | an empty entry, the months | the twelve months |
| `fs1`, `fs2`, `fs3` DHWLoadingPriority | P423, P463, p. 59 | priority, parallel, sliding | the same three | the three |
| `em2`, `em3` DHWSwitchDiff | P602, p. 86 | -10.0 to -1.0 K | the same | -10.0 to -1.0 |
| `em2`, `em3` MaxDHWChargingTime | P604, p. 88 | off, 10 to 180 min | the same, steps of 10 min | 0 to 180 by 10 |
| `em2`, `em3` MixerParameter | P425, P465, p. 61 | 1.0 to 24.0 K | the same, whole kelvins | 1 to 24 by 1 |
| `em2`, `em3` CirculationReturnSetTemp | P610, p. 95 | 8.0 to 60.0 °C | the same | 8.0 to 60.0 |
| `em3` SetbackSupplyTemp | P116, user p. 32 | shown 8.0 to 75.0 °C | 8.0 to 80.0 °C for a circuit with its own room unit (85.0 on circuit 2), from the minimum flow temperature to the normal flow setpoint | 8.0 to 80.0, at least `SupplyMinTemp`, at most `NormalSupplyTemp` |

- **"Daily" is not written** in `DHWLegionellaDay`: its number was not seen on a device.
- **`LegionellaCirculationTime`**: the system manager's setting of the same name keeps its printed range, 180 to 1200 s by the minute. The units took 195.
- **`DHWLoadingPriority`**: the panel hides it for a direct heating circuit, which always has priority (p. 59). The unit at `35` holds a value and takes another all the same; whether it acts on it was not observed.
- **Summer time**: on the panel these four are on the user level, shown only on the unit that sends the date and time to the others (user p. 40), so not on the unit of circuit 3 alone. They are written at the ebusd level `install`, as on
  the system manager.
- The settings of the menu for the specialist have the level `install`; `OperatingMode`, `DHWSetbackTemp` and `SolarSetpointReduction` have none, as in the first session.

## Not turned into a write line

| no. | setting | reason |
|---|---|---|
| 1, 2 | `ka` DHWProgramSun3, CircProgramSun3 | one store with `em1`, whose messages have the write lines; those of `ka` are read-only second paths at the level `service` |
| 11, 12, 44 | `fs2` LegionellaSolar, CircWithLegionella, WTCDelay | one value with `fs1`, written there; the metadata says so (`shared_with`) |
| 54, 57, 60, 63 | `fs1`, `fs3` HolidayEndDay, HolidayStartDay | already written, 1 to 31; 0 is taken, but a period is cleared by its years |
| 55, 58, 61, 64 | `fs1`, `fs3` HolidayEndMonth, HolidayStartMonth | already written, 1 to 12; 0 is not taken |
| 56, 59, 62, 65 | `fs1`, `fs3` HolidayEndYear, HolidayStartYear | already written, 0 to 99, 0 included |

## Not verified

- The ends of the ranges, and the entries of the lists that were not written: one other value per setting was tried.
- The effect on the heating or the hot water: only the stored value was compared.
- `Adaptation` of `em3`: left out, as `em2` had not taken it. `DHWSwitchDiff` of the room units: not tried.
- The same settings on units and modules of circuits 4 to 8, and on other software versions.
- Writes from ebusd's own address `31`: all were sent from `ff`.
