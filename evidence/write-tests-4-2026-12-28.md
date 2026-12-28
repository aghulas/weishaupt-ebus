# Write tests at the address of room unit 2, fourth session, 2026-12-28

Four settings that `fs2` had only been read for, and the hot-water switching differential of the three room-unit addresses. Seven changes over the bus, each read back changed and set back. The addresses `35` and `75`, one room unit for heating circuits 1 and 2,
keep **one value** of all five settings.

**In the definitions (after 4.9.2)**: `DHWSwitchDiff` of `fs1` and `fs3` has a write line at the level `install`, -10 to -1 K in steps of 0.5 K. The five settings of `fs2` stay read only and are written on `fs1` (`shared_with`).

## Equipment

The installation of the [third session](write-tests-3-2026-12-27.md): the system manager WCM-KA (software 66.18, `15`, circuit `ka`), the room unit WCM-FS of heating circuits 1 and 2 (27.26, `35` and `75`, `fs1` and `fs2`), the room unit of circuit 3 (27.26, `f5`, `fs3`),
the heating modules WCM-EM of circuits 2 and 3 (72.03, `51` and `52`), two WTC-GB boilers on the same bus. The software versions are those on record; they were not read again. The room units held a holiday period. ebusd of the fork, loaded with the messages of the test program only.

## What was done

As in the sessions before, a program that can send only the telegrams of its table: reads `50 22` from `31`, writes `50 23` from source address `ff` whose checksum covers register and value ([register-write-crc.md](register-write-crc.md)).

1. 12:51 to 12:55: a read-only run. The 91 settings to be watched held the expected values.
2. 12:56 to 13:00: a first run for the writes stopped before its first line, when the connection to the bus adapter was lost. It had sent no write. Why the connection was lost is not known.
3. 13:26 to 13:36: the seven lines. Before the first, the program listened to the bus for 180 s: 258 telegrams, none from `ff` or `31`, no fault in the state telegrams of `03`, `13` and `f1`.
   Per line: read the setting at the address written and, for `35` and `75`, at the other one; write another value; 10 s later read again; write the first value; 10 s later read again; read the neighbours, the settings that might follow. At 13:36:46 the 91 settings held the values they had before.
4. 13:38 to 13:48: a last run without writes. About 12 minutes after the last write the settings of the table and 78 others were as before.

## Results

Times are those at which a line was finished. The log holds 14 writes, two per line, each with the bytes below and the acknowledge `00`.

| no. | time | message | read request | before | test write | read back | restoring write | read back | result |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13:31:15 | `fs2` SwitchOnAdvance | `45 72 09` | `14 00` 20 | `ec 72 09 19 00` 25 | `19 00` | `c4 72 09 14 00` | `14 00` | taken |
| 2 | 13:32:07 | `fs2` DHWSetbackTemp | `12 8a 02` | `90 01` 40.0 | `69 8a 02 95 01` 40.5 | `95 01` | `19 8a 02 90 01` | `90 01` | taken |
| 3 | 13:33:00 | `fs2` DHWMaxTemp | `ad 81 01` | `58 02` 60.0 | `b6 81 01 53 02` 59.5 | `53 02` | `0a 81 01 58 02` | `58 02` | taken |
| 4 | 13:33:52 | `fs2` ReducedOperation | `35 32 01` | `01 00` Setback | `70 32 01 00 00` Antifreeze | `00 00` | `2c 32 01 01 00` | `01 00` | taken |
| 5 | 13:34:30 | `fs3` DHWSwitchDiff | `79 40 01` | `e2 ff` -3.0 | `eb 40 01 dd ff` -3.5 | `dd ff` | `f7 40 01 e2 ff` | `e2 ff` | taken |
| 6 | 13:35:23 | `fs1` DHWSwitchDiff | `79 40 01` | `e2 ff` -3.0 | `eb 40 01 dd ff` -3.5 | `dd ff` | `f7 40 01 e2 ff` | `e2 ff` | taken |
| 7 | 13:36:15 | `fs2` DHWSwitchDiff | `79 40 01` | `e2 ff` -3.0 | `eb 40 01 dd ff` -3.5 | `dd ff` | `f7 40 01 e2 ff` | `e2 ff` | taken |

No neighbour had moved (36 per line, 16 in line 5), the holiday dates with their years among them.

## One value or two: the other address

The same register read at the other address of the room unit for circuits 1 and 2, with no write to that address in between.

| no. | written at | read at | read request | before | while changed | after | result |
|---|---|---|---|---|---|---|---|
| 1 | `fs2` SwitchOnAdvance | `fs1` | `45 72 09` | `14 00` | `19 00` | `14 00` | followed |
| 2 | `fs2` DHWSetbackTemp | `fs1` | `12 8a 02` | `90 01` | `95 01` | `90 01` | followed |
| 3 | `fs2` DHWMaxTemp | `fs1` | `ad 81 01` | `58 02` | `53 02` | `58 02` | followed |
| 4 | `fs2` ReducedOperation | `fs1` | `35 32 01` | `01 00` | `00 00` | `01 00` | followed |
| 6 | `fs1` DHWSwitchDiff | `fs2` | `79 40 01` | `e2 ff` | `dd ff` | `e2 ff` | followed |
| 7 | `fs2` DHWSwitchDiff | `fs1` | `79 40 01` | `e2 ff` | `dd ff` | `e2 ff` | followed |

`DHWSwitchDiff` was tried both ways. The other four were written at `75` here; the writes at `35` are in the [first session](write-tests-2026-12-27.md). Added to [the record of the shared store](room-units-shared-store.md), section 11.

## The range of `DHWSwitchDiff`

-10.0 to -1.0 K, as on the heating modules: from the vendor form and the manual (83277504 p. 86), see [module-hot-water-settings.md](module-hot-water-settings.md). Only -3.5 and -3.0 were written here; the ends of the range were not tried.

## Not verified

- An effect on a hot-water charge. On this installation the system manager prepares the hot water with its own `DHWSwitchDiff`; its output for the hot-water pump read off at the start of each line.
- Whether `f5` keeps its own `DHWSwitchDiff`: `35` and `75` were not read while the value of `f5` stood changed, nor `f5` while theirs did.
- An effect of `ReducedOperation`: the room setpoint read 8.0 °C and the flow setpoint 10.6 °C throughout line 4, and the contact at the input H1 of module `51` was closed.
- Whether a room unit at `75` that serves circuit 2 alone keeps these settings for itself.

## Date

2026-12-28.
