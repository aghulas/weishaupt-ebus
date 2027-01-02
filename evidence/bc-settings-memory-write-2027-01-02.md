# bc2 — P70, P18, P20 and P48 written in the memory of a WTC-GB and put back, 2027-01-02

## What

`ServiceInterval` (P70), `SpecialLevelTemp` (P18), `OutsideTempCorrection` (P20) and `FlowReturnDiffTemp` (P48) of a WTC-GB 11.04 take the telegram P32 took the day before ([record](bc-p32-memory-write-2027-01-01.md)). Each was changed by one step and put back, one at a time: eight writes, eight times `ok` from the guarded sequence of the bridge. The metadata gives them `change-observed` and drops `not-tried`. `bc1` rests on the same automat software; the boiler written was `18`.

The other twelve settings of [the simulation](bc-settings-memory-write-simulated-2027-01-02.md) have still not been written on a real boiler.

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

## The checks

- About 140 s after each write the whole block was read: the byte written, its check byte and nothing else had moved.
- The setting read by itself gave the new value: 4100, 59, -1, 19.
- The RAM copy of the byte had followed when it was read, some 140 s after the write: `29`, `3b`, `ff`, `13`.
- After each way back the block was the one of before, byte for byte, the check byte of the other boiler right, and the manager without a fault.

`ff` for -1 K is so confirmed as the coding of a negative P20, known until now from the simulator.

## Not verified

- That the boiler works with the new values. P70 shows its effect after hours only; the boiler written has no outside sensor of its own (P20), its special level is not called (P18), and its pump mode does not use P48.
- Its next start after a power cut.
