# bc1, bc2 — sixteen settings of a WTC-GB written in its memory, on a simulated bus, 2027-01-02

## What

`SupplyMaxTemp` (P31), `SupplyMinTemp` (P30), `SpecialLevelTemp` (P18), `OutsideTempCorrection` (P20), `ServiceInterval` (P70), `PumpLoadMin` (P44), `PumpLoadMax` (P45), `PumpControlInterval` (P49), `FlowReturnDiffTemp` (P48), `PumpContinuous` (P40), `PumpRunOnHeating` (P41), `DHWSwitchDiff` (P51), `DHWBoostTemp` (P50), `PumpLoadDHW` (P46), `PumpRunOnDHW` (P42) and `PumpControlMode` (P43) get the telegram a real boiler took for P32 ([record](bc-p32-memory-write-2027-01-01.md)): one byte of the block and the check byte of the block, `50 01`, area 2.

This record is about a simulated bus. The sixteen were written on a real boiler later the same day: [record](bc-settings-memory-write-2027-01-02.md).

## What each part rests on

| Part | Source |
|---|---|
| Telegram, area, check byte in the same telegram, answer `50 02` | P32 on a real WTC-GB 11.04 |
| Byte and coding of each setting | [bc-installer-parameters.md](bc-installer-parameters.md), [bc-packed-parameters.md](bc-packed-parameters.md), [bc-packed-parameters-simulator-2026-12-24.md](bc-packed-parameters-simulator-2026-12-24.md) (P20 negative, P43) |
| Check byte after a change of another setting | P41 = 2 gives `51` and P49 = 6 gives `c7`: computed here, and read on 2026-11-29 after the same changes at the panel of the boiler ([record](bc-parameter-block-check-byte.md)) |
| Limits | manual 83251704, pp. 46 to 49, and the checks of the vendor tool before a write ([record](vendor-tool-simulator-2026-12-22.md)) |

## The telegrams

To `13`, source `ff`, on the block of the boiler at `18`. The simulated automat checks the CRC, stores the bytes and answers `50 02`.

| Setting | Byte | From, to | There | Back |
|---|---|---|---|---|
| P18 | `22` | 60, 59 | `13 50 01 07 b7 02 22 3b 02 51 f3` | `13 50 01 07 b4 02 22 3c 02 51 c8` |
| P20 | `23` | 0, -1 | `13 50 01 07 39 02 23 ff 02 51 91` | `13 50 01 07 50 02 23 00 02 51 c8` |
| P30 | `1c` | 8, 9 | `13 50 01 07 37 02 1c 09 02 51 07` | `13 50 01 07 f0 02 1c 08 02 51 c8` |
| P31 | `1b` | 80, 79 | `13 50 01 07 1d 02 1b 4f 02 51 71` | `13 50 01 07 5c 02 1b 50 02 51 c8` |
| P40 | `38` | off, on | `13 50 01 07 28 02 38 81 02 51 f4` | `13 50 01 07 38 02 38 01 02 51 c8` |
| P41 | `38` | 1, 2 | `13 50 01 07 b9 02 38 02 02 51 51` | `13 50 01 07 38 02 38 01 02 51 c8` |
| P42 | `41` | 3, 4 | `13 50 01 07 24 02 41 04 02 51 b4` | `13 50 01 07 60 02 41 03 02 51 c8` |
| P43 | `4b` | PlateHeatExchanger, BurnerRating | `13 50 01 07 db 02 4b 02 02 51 b3` | `13 50 01 07 34 02 4b c2 02 51 c8` |
| P44 | `31` | 50, 49 | `13 50 01 07 80 02 31 31 02 51 8c` | `13 50 01 07 dc 02 31 32 02 51 c8` |
| P45 | `32` | 100, 99 | `13 50 01 07 5e 02 32 63 02 51 92` | `13 50 01 07 3c 02 32 64 02 51 c8` |
| P46 | `40` | 100, 99 | `13 50 01 07 24 02 40 63 02 51 30` | `13 50 01 07 e4 02 40 64 02 51 c8` |
| P48 | `35` | 20, 19 | `13 50 01 07 f7 02 35 13 02 51 8b` | `13 50 01 07 8c 02 35 14 02 51 c8` |
| P49 | `33` | 4, 6 | `13 50 01 07 53 02 33 63 02 51 c7` | `13 50 01 07 54 02 33 62 02 51 c8` |
| P50 | `3c` | 10, 11 | `13 50 01 07 2d 02 3c 0b 02 51 b1` | `13 50 01 07 5c 02 3c 0a 02 51 c8` |
| P51 | `3b` | -5, -4 | `13 50 01 07 8e 02 3b 40 02 51 26` | `13 50 01 07 e0 02 3b 50 02 51 c8` |
| P70 | `24` | 4000, 4100 | `13 50 01 07 ba 02 24 29 02 51 e2` | `13 50 01 07 98 02 24 28 02 51 c8` |

Each was written and put back by the code of the bridge through ebusd of the fork: confirmed both ways, one byte and the check byte moved and nothing else, the block at the end as at the start.

## Seven more, the same day

`BurnerBlockingTime` (P34), `FunctionMFA2` (P14), `FunctionVA1` (P15), `PumpControlDiff` (P47), and on a boiler without a flue gas damper `FunctionH1` (P16), `FunctionH2` (P17) and `FunctionMFA1` (P13). No real boiler took any of the seven.

| Setting | Byte, bits | Coding, limits |
|---|---|---|
| P34 | `1e` | minutes, 0 to 15; 0 is the `---` of the panel, seen on both boilers with the byte at 0 ([record](heating-run-readings-2026-12-25.md)). The address is that of the symbol table of the vendor tool ([record](service-tool-pass-2026-11-29.md)); a value other than 0 was never read |
| P14, P13 | `48`, 4 to 7 and 0 to 3 | the list of the manual, pp. 46 and 58, as the tool shows it |
| P15 | `49`, 0 to 3 | the same without the continuous voltage |
| P16, P17 | `47`, 0 to 3 and 4 to 7 | the lists the tool shows; "condensate neutraliser" of the manual (P17) has no known code |
| P47 | `4b`, 0 to 2 | 1 to 7 K. The manual goes up to 12 K and the tool reads three bits: a value above 7 set at the panel may read wrong |

With a flue gas damper (P11) the boiler imposes P13, P16 and P17 whatever is stored: ebusd does not offer them, and the bridge refuses them when the bit of the damper is set in the block it reads.

Written and put back from the panel of Home Assistant on two simulated boilers: all seven on the one without a damper, P34, P14, P15 and P47 on the one with it, where the other three were not offered. Each telegram held the byte of the setting and a check byte that fits; both blocks were the same at the end as before. The damper set afterwards in the first boiler: P16 refused, nothing sent.

| Setting, to `03` | From, to | There | Back |
|---|---|---|---|
| P34 | 0, 5 | `03 50 01 07 1c 02 1e 05 02 51 fc` | `03 50 01 07 10 02 1e 00 02 51 d8` |
| P14 | FeedPump, OperationSignal | `03 50 01 07 fc 02 48 02 02 51 7c` | `03 50 01 07 04 02 48 22 02 51 d8` |
| P15 | HeatingPumpByRoomUnit, OperationSignal | `03 50 01 07 83 02 49 a0 02 51 3b` | `03 50 01 07 58 02 49 a7 02 51 d8` |
| P47 | 2, 3 | `03 50 01 07 0c 02 4b c3 02 51 f8` | `03 50 01 07 24 02 4b c2 02 51 d8` |
| P16 | HeatingReducedNormal, HeatingRelease | `03 50 01 07 1e 02 47 40 02 51 9a` | `03 50 01 07 54 02 47 41 02 51 d8` |
| P17 | DHWRelease, SpecialLevel | `03 50 01 07 70 02 47 51 02 51 7c` | `03 50 01 07 54 02 47 41 02 51 d8` |
| P13 | FeedPump, OperationSignal | `03 50 01 07 56 02 48 20 02 51 9a` | `03 50 01 07 04 02 48 22 02 51 d8` |

## Four more: frost protection and burner rating

`FrostProtectionTemp` (P23), `LoadMin` (P36), `LoadMaxHeating` (P37) and `LoadMaxDHW` (P38). No real boiler took any of the four.

| Setting | Byte, bits | Coding, limits |
|---|---|---|
| P23 | `42`, 0 to 4 | -10 to 10 °C, signed, plus 4; `1a` is -10 and `1f` -5 in the vendor tool ([record](bc-packed-parameters-simulator-2026-12-24.md)) |
| P36 | `2d` | %, from the lowest rating of the model (manual, p. 47: 26 on a WTC 210, 23 on a 250, 22 on a 300) to P37, and not above P38 |
| P37 | `2f` | %, from P36 to 100, and not below A14 |
| P38 | `3f` | %, from P36 to 100 |

The bounds between settings are those the vendor tool checks before a write ([record](vendor-tool-simulator-2026-12-22.md)). The model of the boiler is in no message. A14 (`2e`, the rating during the heating delay) has the same lowest value for each model (manual, p. 60), and nothing here writes it: P36 is taken from A14 on, or from 26 % on when A14 is higher. On the boilers here P36 and A14 are both 23 and the model is a WTC 250.

Written and put back from the panel of Home Assistant on two simulated boilers, one without and one with a flue gas damper: all four on both, one byte and the check byte moved, both blocks the same at the end. Refused without a telegram, A14 and P36 at 23: 22 for P36, P37 and P38, 21 for P36, 101 for P37, 20 for P23.

| Setting, to `03` | From, to | There | Back |
|---|---|---|---|
| P23 | 5, -5 | `03 50 01 07 79 02 42 1f 02 51 d9` | `03 50 01 07 c8 02 42 09 02 51 d8` |
| P36 | 23, 30 | `03 50 01 07 5a 02 2d 1e 02 51 c6` | `03 50 01 07 0c 02 2d 17 02 51 d8` |
| P37 | 100, 80 | `03 50 01 07 ec 02 2f 50 02 51 08` | `03 50 01 07 c0 02 2f 64 02 51 d8` |
| P38 | 100, 90 | `03 50 01 07 28 02 3f 5a 02 51 6c` | `03 50 01 07 30 02 3f 64 02 51 d8` |

## Two that the panel does not show: A14 and A33

`LoadHeatingDelay` (A14) and `PumpLoadPrePurge` (A33). No real boiler took either. Neither is in the menus of the boiler: the vendor service tool sets them, so a value cannot be put back at the panel.

| Setting | Byte | Coding, limits |
|---|---|---|
| A14 | `2e` | %, the rating during the heating delay (manual, p. 60), from the lowest rating of the model (26, 23 or 22) to P37. `17` on both boilers, 23 %, the factory value of a WTC 250 |
| A33 | `30` | %, the output of the pump during pre-purge, 20 to 100 in the form of the vendor tool, between P44 and P45 by its checks. `32` on both boilers, 50 %. The manual does not list it |

The addresses are those of the symbol table of the vendor tool, the limits those of its form and its checks ([catalogue](vendor-tool-window-catalogue.toml), [record](vendor-tool-simulator-2026-12-22.md)). With A14 written too, P36 and A14 no longer stand for the lowest rating of the model on their own: neither goes below 26 %, or below the lower of the two as the boiler holds them now.

## From Home Assistant

On 2027-01-02 the seventeen settings (P32 among them) were also changed and put back from the panel of the integration in a Home Assistant 2026.12.4, through the bridge and ebusd of the fork, on the same kind of simulated bus (the waits of the bridge shortened). Every value was read back, nothing but the byte and the check byte moved, and the block was the same at the end. Refused without a telegram: a value outside the range left by the other settings, off its step or not in the list, a burner on, a value changed at the panel since the confirmation. After a write made doubtful on purpose the bridge blocked every other one until the repair was confirmed.

## P40 and P41 share a byte

ebusd loads one message for one request. `PumpContinuous` (bit 7) asks for the check byte besides, which gives it a request of its own, and has no write line: it goes by that of `PumpRunOnHeating` (bits 0 to 6). `PumpRunOnHeating` of `InstallerParameters3` read the whole byte: with P40 on it would have shown 128 min too much. It reads seven bits now; P40 was off in every read on record.

## Not verified

- Here, any of the sixteen on a real boiler. That one takes them is in [the later record](bc-settings-memory-write-2027-01-02.md); whether it works with the new values is still open.
- The stored value of "off" (`---`) of P42 and P70: not offered.
- P47 above 7 K.
- A14 and A33 on a real boiler. P23 and P36 to P38 were written on one later ([record](bc-eight-settings-memory-write-2027-01-02.md)).
- P13, P16 and P17 on a real boiler without a flue gas damper: the two boilers here have one. The four others of the seven were written on a real one later (same record).
