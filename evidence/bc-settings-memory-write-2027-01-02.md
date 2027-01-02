# bc2 — sixteen settings written in the memory of a WTC-GB and put back, 2027-01-02

## What

`ServiceInterval` (P70), `SpecialLevelTemp` (P18), `OutsideTempCorrection` (P20), `FlowReturnDiffTemp` (P48), `PumpControlInterval` (P49), `PumpRunOnHeating` (P41), `PumpRunOnDHW` (P42), `PumpLoadMin` (P44), `PumpLoadMax` (P45), `PumpLoadDHW` (P46), `DHWBoostTemp` (P50), `DHWSwitchDiff` (P51), `SupplyMinTemp` (P30), `SupplyMaxTemp` (P31), `PumpContinuous` (P40) and `PumpControlMode` (P43) of a WTC-GB 11.04 take the telegram P32 took the day before ([record](bc-p32-memory-write-2027-01-01.md)). Each was changed by one step and put back, one at a time: 32 writes, 32 times `ok` from the guarded sequence of the bridge. The metadata gives them `change-observed` and drops `not-tried`. `bc1` rests on the same automat software; the boiler written was `18`.

These are all the settings of [the simulation](bc-settings-memory-write-simulated-2027-01-02.md), and the telegrams are the same, byte for byte.

## Equipment

Two WTC-GB 250, automat software 1104, under a system manager: the installation of the P32 record. Burner off at each write, no fault, the operator of the installation having ordered the test. ebusd of the fork, no other client of it running. The program let only the two telegrams of the setting in hand go out.

## The telegrams

Source `ff`, destination `13`.

| Time | Setting | From, to | Telegram |
|---|---|---|---|
| 01:51:04 | P70 | 4000, 4100 h | `50 01 07 ba 02 24 29 02 51 e2` |
| 01:53:58 | P70 | 4100, 4000 h | `50 01 07 98 02 24 28 02 51 c8` |
| 01:56:50 | P18 | 60, 59 °C | `50 01 07 b7 02 22 3b 02 51 f3` |
| 01:59:43 | P18 | 59, 60 °C | `50 01 07 b4 02 22 3c 02 51 c8` |
| 02:02:36 | P20 | 0, -1 K | `50 01 07 39 02 23 ff 02 51 91` |
| 02:05:28 | P20 | -1, 0 K | `50 01 07 50 02 23 00 02 51 c8` |
| 02:08:23 | P48 | 20, 19 K | `50 01 07 f7 02 35 13 02 51 8b` |
| 02:11:15 | P48 | 19, 20 K | `50 01 07 8c 02 35 14 02 51 c8` |
| 02:18:37 | P49 | 4, 6 s | `50 01 07 53 02 33 63 02 51 c7` |
| 02:21:31 | P49 | 6, 4 s | `50 01 07 54 02 33 62 02 51 c8` |
| 02:24:24 | P41 | 1, 2 min | `50 01 07 b9 02 38 02 02 51 51` |
| 02:27:18 | P41 | 2, 1 min | `50 01 07 38 02 38 01 02 51 c8` |
| 02:30:13 | P42 | 3, 4 min | `50 01 07 24 02 41 04 02 51 b4` |
| 02:33:36 | P42 | 4, 3 min | `50 01 07 60 02 41 03 02 51 c8` |
| 02:36:29 | P44 | 50, 49 % | `50 01 07 80 02 31 31 02 51 8c` |
| 02:39:23 | P44 | 49, 50 % | `50 01 07 dc 02 31 32 02 51 c8` |
| 02:42:17 | P45 | 100, 99 % | `50 01 07 5e 02 32 63 02 51 92` |
| 02:45:40 | P45 | 99, 100 % | `50 01 07 3c 02 32 64 02 51 c8` |
| 02:48:32 | P46 | 100, 99 % | `50 01 07 24 02 40 63 02 51 30` |
| 02:52:26 | P46 | 99, 100 % | `50 01 07 e4 02 40 64 02 51 c8` |
| 02:55:19 | P50 | 10, 11 K | `50 01 07 2d 02 3c 0b 02 51 b1` |
| 02:58:11 | P50 | 11, 10 K | `50 01 07 5c 02 3c 0a 02 51 c8` |
| 03:01:04 | P51 | -5, -4 K | `50 01 07 8e 02 3b 40 02 51 26` |
| 03:03:58 | P51 | -4, -5 K | `50 01 07 e0 02 3b 50 02 51 c8` |
| 04:31:38 | P30 | 8, 9 °C | `50 01 07 37 02 1c 09 02 51 07` |
| 04:34:30 | P30 | 9, 8 °C | `50 01 07 f0 02 1c 08 02 51 c8` |
| 04:37:24 | P31 | 80, 79 °C | `50 01 07 1d 02 1b 4f 02 51 71` |
| 04:40:46 | P31 | 79, 80 °C | `50 01 07 5c 02 1b 50 02 51 c8` |
| 04:43:38 | P40 | off, on | `50 01 07 28 02 38 81 02 51 f4` |
| 04:46:32 | P40 | on, off | `50 01 07 38 02 38 01 02 51 c8` |
| 04:49:27 | P43 | PlateHeatExchanger, BurnerRating | `50 01 07 db 02 4b 02 02 51 b3` |
| 04:52:20 | P43 | BurnerRating, PlateHeatExchanger | `50 01 07 34 02 4b c2 02 51 c8` |

## The checks

- About 140 s after each write the whole block was read: the byte written, its check byte and nothing else had moved.
- The setting read by itself gave the new value: 4100, 59, -1, 19, 6, 2, 4, 49, 99, 99, 11, -4, 9, 79, on, BurnerRating.
- The RAM copy of the byte had followed when it was read, some 140 s after the write: `29`, `3b`, `ff`, `13`, `63`, `02`, `04`, `31`, `63`, `63`, `0b`, `40`, `09`, `4f`, `81`, `02`.
- After each way back the block was the one of before, byte for byte, the check byte of the other boiler right, and the manager without a fault.

Three times a read before the way back failed on the bus (P42, P45, P46): the bridge refused (`read_failed`), sent nothing, and wrote at a later try. Before P30 the burner was on: the bridge refused (`boiler_busy`) and wrote once it was off, six minutes later.

The check bytes `c7` (P49 = 6) and `51` (P41 = 2) are those read on 2026-11-29 after the same changes at the panel ([record](bc-parameter-block-check-byte.md)). `ff` for -1 K is so confirmed as the coding of a negative P20, known until now from the simulator.

## Not verified

- That the boiler works with the new values. P70 shows its effect after hours only; the boiler written has no outside sensor of its own (P20), its special level is not called (P18), and its pump mode does not use P48. The pump and hot water settings (P40 to P46, P49 to P51) were written with the burner off: the pumps and a hot water charge were not watched with them, nor was the pump during the three minutes of P40 on and of the other mode of P43. P30 and P31 were not seen to limit a flow temperature.
- Its next start after a power cut.
