# bc2 — eight more settings written in the memory of a WTC-GB and put back, 2027-01-02

## What

`BurnerBlockingTime` (P34), `PumpControlDiff` (P47), `FrostProtectionTemp` (P23), `LoadMin` (P36), `LoadMaxHeating` (P37), `LoadMaxDHW` (P38), `FunctionVA1` (P15), `FunctionMFA2` (P14), by the code of the bridge, the telegrams as in [the simulation](bc-settings-memory-write-simulated-2027-01-02.md). Each was written once, read, and put back; the second trial of the day, after [sixteen others](bc-settings-memory-write-2027-01-02.md).

## Equipment

As there: two WTC-GB 250, automat software 1104, under a system manager, both with a flue gas damper (P11). Ordered by the operator of the installation, the burner off at each write, no other client on ebusd. The program let only the two telegrams of the setting in hand go out.

## The telegrams

Source `ff`, destination `13`, local time.

| Time | Setting | From, to | Telegram |
|---|---|---|---|
| 10:06:22 | P34 | 0 to 1 min | `50 01 07 e3 02 1e 01 02 51 23` |
| 10:10:14 | P34 | 1 min to 0 min | `50 01 07 00 02 1e 00 02 51 c8` |
| 10:14:38 | P47 | 2 to 3 K | `50 01 07 1c 02 4b c3 02 51 e8` |
| 10:18:01 | P47 | 3 K to 2 K | `50 01 07 34 02 4b c2 02 51 c8` |
| 10:21:53 | P23 | 5 to 4 °C | `50 01 07 b9 02 42 08 02 51 a1` |
| 10:24:47 | P23 | 4 °C to 5 °C | `50 01 07 d8 02 42 09 02 51 c8` |
| 10:27:40 | P36 | 23 to 24 % | `50 01 07 d3 02 2d 18 02 51 7f` |
| 10:31:05 | P36 | 24 % to 23 % | `50 01 07 1c 02 2d 17 02 51 c8` |
| 10:33:59 | P37 | 100 to 99 % | `50 01 07 7a 02 2f 63 02 51 5a` |
| 10:36:53 | P37 | 99 % to 100 % | `50 01 07 d0 02 2f 64 02 51 c8` |
| 10:39:45 | P38 | 100 to 99 % | `50 01 07 c9 02 3f 63 02 51 19` |
| 10:46:36 | P38 | 99 % to 100 % | `50 01 07 20 02 3f 64 02 51 c8` |
| 10:50:58 | P15 | HeatingPumpByRoomUnit to OperationSignal | `50 01 07 93 02 49 a0 02 51 2b` |
| 10:54:51 | P15 | OperationSignal to HeatingPumpByRoomUnit | `50 01 07 48 02 49 a7 02 51 c8` |
| 10:57:44 | P14 | FeedPump to OperationSignal | `50 01 07 ec 02 48 02 02 51 6c` |
| 11:00:38 | P14 | OperationSignal to FeedPump | `50 01 07 14 02 48 22 02 51 c8` |

## The checks

- Some 140 s after each write the whole block was read: the byte written, its check byte and nothing else had moved.
- The setting read by itself gave the new value, and the RAM copy of its byte had followed: `01`, `c3`, `08`, `18`, `63`, `63`, `a0`, `02`.
- After each way back the block was the one of before, byte for byte, the check byte of the other boiler right, and the manager without a fault.
- While a burner ran the bridge refused (`boiler_busy`), sent nothing, and wrote later.

## Not verified

- That the boiler works with the new values: each stood for about three to seven minutes, with the burner off. No pump was watched on the outputs MFA2 and VA1, no load limit was reached, no frost protection ran.
- P13, P16 and P17, which a boiler with a flue gas damper does not offer, and A14 and A33: written on a simulated bus only.
