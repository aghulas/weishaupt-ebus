# WTC 25-A (automat 03.15): one hot-water charge and 22 heating runs, four hours of raw telegrams

Third-party data by BoomWizardry, recorded with the reporter's consent: two logs attached to
[aghulas/ha-weishaupt#1](https://github.com/aghulas/ha-weishaupt/issues/1#issuecomment-8129470321) (2026-12-27, 20:14 UTC), and the reporter's own reading of them on
[aghulas/weishaupt-ebus#21](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8129540934). Nothing was read by this project. Everything below was counted again from the raw telegrams.
The logs are not in this repository.

## What

| Message (`ga315`) | Memory | Request | Hypothesis | Result |
|---|---|---|---|---|
| `AutomatCycleLock` | XRAM `0xff08`, `0xff09` | `5c 13 08` | h525 | confirmed: P34 during a heating run, then the time left, second by second |
| `AutomatChangeoverValve`, bit `08` | RAM `0x28` | `74 01 28` | h035 | confirmed, as the command |
| `AutomatDemandBits`, bit `02` | RAM `0x21` | `7d 01 21` | h032 | confirmed for hot-water demand; bits `04` and `08` are not, and leave the message |
| `AutomatOutputs` | RAM `0x2b` | `77 01 2b` | h036 | stays a hypothesis: valve 1 against valve 2, and output VA |
| `AutomatReleaseBits` | RAM `0x22` | `7e 01 22` | h033 | stays a hypothesis: what was seen |
| `Status`, byte 3 bit `40` (`BurnerRunning`) | broadcast `50 0a` | | | off while the burner heats hot water, on 03.15 too |

## Equipment

The boiler of [wtc25a-sw0315-pump-and-load.md](wtc25a-sw0315-pump-and-load.md): WTC 25-A, software `0315`, hardware `0301`; room unit WCM-FS `9622` at `35`; no system manager, no buffer. Settings in
force, read 12 times without a change: P34 5 min (`23 32 17`, answer `00 46 04 e5 6e`), P13 4 (hot-water charging pump at the output MFA), P45 60 %, P50 20 K, P51 -5 K.

## How it was read

2026-12-27, 13:40:39 to 17:40:35 CET. Broadcasts and polled reads in one raw log: 465 telegrams `f1` → `fe`, `50 0a`, one every 30 s, and about 452 rounds of five reads from `31` to `08`, one every 32 s.
The times of the log lie on a raster of about 2 s. "Status" below is the last broadcast before and the first after a read; where the two differ, the read is counted as "at a change".
The owner pressed the hot-water push at the room unit shortly before 15:27:04 and was not at the boiler: no value of its panel stands beside these bytes.
The length byte ebusd prints in front of an answer is left out.

## The cycle lock

| CET | Request | Answer | Seconds | State |
|---|---|---|---|---|
| 13:44:00 | `5c 13 08` | `00 00 00` | 0 | burner starting |
| 13:45:02 | `5c 13 08` | `00 01 2c` | 300 | heating run, burner on |
| 13:45:34 | `5c 13 08` | `00 01 0f` | 271 | burner off, flame last seen at 13:45:04 |
| 13:46:06 | `5c 13 08` | `00 00 ef` | 239 | |
| 13:46:38 | `5c 13 08` | `00 00 cf` | 207 | |
| 13:49:51 | `5c 13 08` | `00 00 10` | 16 | |
| 13:50:22 | `5c 13 08` | `00 01 2c` | 300 | next heating run |

- **300 s is P34**, 5 min on this boiler, and it stands during the whole heating run (77 reads).
- **It counts down, one a second, from the moment the flame goes out**: 22 heating runs. Of 186 pairs of successive reads inside a count, 122 fall by exactly the time between them and all by it within 2 s. The start
  worked out from the first value of each count lies between the last status with a flame and the first without, 22 times out of 22.
- **No heating run is seen to start before 0**: the last read before a new run was 16 s at most, about 31 s earlier.
- **Hot water does not set it.** 0 in the 44 reads with the flame on during the charge, and 0 after it, until the next heating run (16:01:47).

This settles the direction, open until now, and the coding: seconds, high byte first.

## The changeover valve and the hot-water demand

Bit `08` of RAM `0x28` was set in 54 of 452 reads, 15:31:19 to 15:59:30. The status had its hot-water bit (`80` of byte 3) from 15:31:48 to 15:59:22: 52 reads with both, 397 with neither, 2 at a change
and none against it; one more read has no status beside it.

Bit `02` of RAM `0x21` was set in 48 of 452 reads, 15:31:21 to 15:56:22. **Five reads say no demand while the status says hot water**, all with the flame off, and a sixth stands at the change:

| CET | Request | Answer | Demand bit | Valve bit, read some seconds before | Tank in the status | Flame |
|---|---|---|---|---|---|---|
| 15:30:49 | `7d 01 21` | `00 f4` | off | off | 45.0 | off |
| 15:31:21 | `7d 01 21` | `00 b6` | **on** | on | | starting |
| 15:31:54 | `7d 01 21` | `00 f6` | **on** | on | 43.0 | on |
| 15:56:22 | `7d 01 21` | `00 f6` | **on** | on | 50.0 | off |
| 15:56:54 | `7d 01 21` | `00 f4` | off | on | 51.0 | off |
| 15:57:26 | `7d 01 21` | `00 f4` | off | on | 51.0 | off |
| 15:57:58 | `7d 01 21` | `00 f4` | off | on | 51.0 | off |
| 15:58:28 | `7d 01 21` | `00 f4` | off | on | 52.0 | off |
| 15:59:00 | `7d 01 21` | `00 f4` | off | on | 52.0 | off |
| 15:59:32 | `7d 01 21` | `00 f4` | off | on | 52.0 | off, status changing |
| 16:00:04 | `7d 01 21` | `00 f4` | off | off | 52.0 | off |

- **The two bits do not mean the same, and the tank explains the difference.** The hot-water setpoint in force was 50 (`64` in the unit's `05 07`), the switching difference P51 5 K. The demand came on between a tank of 45.0 and of 43.0, and went off
  between 50.0 and 51.0. The hot-water state then lasted three more minutes with the burner off, while the output MFA and the pump signal of hot water (P45, 60) stayed on: the run-on of the charging pump, with the tank going from 51 to 52.
- So `21` `02` is the demand, `28` `08` the switch to hot water, run-on included, and the status bit is the latter.
- **`28` `08` is a command.** P13 = 4 means a charging pump at the output MFA, so this boiler may have no changeover valve at all, and the bit is set all the same. No byte says where a valve stands.

| CET | Request | Answer | Valve bit | State |
|---|---|---|---|---|
| 13:44:22 | `74 01 28` | `00 14` | off | heating run, burner on |
| 15:30:47 | `74 01 28` | `00 10` | off | burner off |
| 15:31:50 | `74 01 28` | `00 5c` | on | hot water, burner on |
| 15:56:50 | `74 01 28` | `00 58` | on | hot water, burner off, pump run-on |

Bits `04`, `10` and `40` of RAM `0x28` have no name in the vendor tool. `04` goes with the burner.

**Bits `04` and `08` of RAM `0x21`** (h032: winter operation, chimney sweep) are not established. `04` was off at the start of the log until 13:42:49 and again at 16:41:32 and 16:42:03, each time together with bit `08` of RAM `0x22` and with bit `02` of byte 3 of
the status; a change between winter and summer for a minute is not likely, so its name is in doubt. `08` was never on. The message has kept the bit that is proven, as `AutomatFanSpeed` did.

## The outputs (h036), recorded only

| Answer to `77 01 2b` | Reads | State |
|---|---|---|
| `00 00` | 4 | all off |
| `00 40` | 296 | pump |
| `00 60` | 14 | pump, bit `20`: before the gas valves open and after they close |
| `00 63` | 84 | pump, bit `20`, both gas valves: heating run |
| `00 e7` | 45 | the same with MFA and bit `80`: hot water |
| `00 e4` | 1 | the same, valves closed |
| `00 c4` | 7 | pump, MFA, bit `80`: hot water, run-on |

- Pump, gas valves and MFA agree with the status in every read that does not stand at a change. MFA was on in 53 reads, only with hot water, as P13 = 4 has it. This supports the names, and explains the `c4` of the day before.
- **Still open**: the two gas valves were never seen apart, in 129 reads with a valve on; VA was never on. The name of each cannot be told from the other's, so the message stays a hypothesis. A level covers a whole message in ebusd and a request can be defined once only,
  so the proven bits cannot be published beside the others. To leave out VA, which stands between MFA and the pump, would move the pump when it comes back.
- Bits `20` and `80` have no name in the vendor tool.

## The release bits (h033), recorded only

| Answer to `7e 01 22` | Reads | When |
|---|---|---|
| `00 08` | 399 | |
| `00 09` | 46 | 15:31:25 to 15:55:21: hot water with the burner on, never in a heating run |
| `00 00` | 7 | the start of the log, and 16:41:36 and 16:42:07 |

Bit `08` (claimed: heating release) is therefore not always on, and changes with `21` `04` and the status bit `02` (`Ukn3_2`). Bit `01` has no name in the tool. `40` and `80` were never on. Nothing on the panel says what was released, so nothing is confirmed.

## `BurnerRunning` is off while the burner heats hot water

Data bytes of the broadcast, counted from 0. Flame is bit `08` of byte 2, `BurnerRunning` bit `40` of byte 3, hot water bit `80` of byte 3.

| Flame | `BurnerRunning` | Hot water | Telegrams |
|---|---|---|---|
| on | on | off | 86 |
| on | **off** | **on** | **48** |
| on | off | off | 1 |
| off | on | off | 3 |
| off | off | on | 8 |
| off | off | off | 319 |

| CET | Telegram `f1` → `fe`, `50 0a` | State |
|---|---|---|
| 14:12:08 | `01 00 47 02 00 54 ff 64 00 08 05 08 32` | before the heating run |
| 14:12:38 | `01 07 77 42 4f 52 ff 64 00 08 05 08 32` | start, no flame yet: `BurnerRunning` on |
| 14:13:08 | `01 06 7f 42 22 5c ff 64 00 08 05 08 32` | heating run |
| 14:13:38 | `01 06 7f 02 20 76 ff 64 00 08 05 08 32` | flame still on: `BurnerRunning` off |
| 14:14:08 | `01 00 47 02 00 7a ff 64 00 08 05 08 32` | flame out |
| 15:31:48 | `01 06 7f 82 59 5e ff 56 00 08 05 08 32` | hot water, flame on: `BurnerRunning` off |
| 15:32:48 | `01 06 7f 82 3b 8e ff 50 00 08 05 08 32` | the same, load 59 |

- In all 48 telegrams with the flame on during the charge the bit is off; in heating runs it is on from the start, up to 30 s before the flame. The one telegram with the flame on and neither bit set is the end of a heating run (14:13:38).
- This is the raw recording that the rename to `BurnerHeating` waited for on 03.15 ([major-5.0.0.md](../docs/archive/major-5.0.0.md)). The panel (I10) was not read beside it. Nothing is renamed in 4.9.1.

## Definitions

- `AutomatCycleLock`, `AutomatChangeoverValve`: public, read only, `ga315` to `ga315_5`. Name, request and coding as in the hypothesis.
- `AutomatDemandBits`: public with the field `DHWDemand` alone; `WinterSummer` and `ChimneySweep` of the hidden message are gone. They came after it, so they can come back at the end if they are proven.
- The messages of the same names on `ga12` (12.00), `ga216` (02.16) and `bc1` to `bc5` (WTC-GB) read other addresses or another software and stay hypotheses.

## The other hidden reads, recorded only

The same log answers every other hypothesis of this automat that had no answer on record, 28 of them. The table gives one answer of each, with its time, and what the reads of the log
show. The requests are answered and decode; no value of the panel or of the vendor tool stands beside them, so all stay hypotheses.

| Message | Hypothesis | Request | Answer | CET | Reads | Seen |
|---|---|---|---|---|---|---|
| `AutomatStandby` | h031 | `7c 01 20` | `00 71` | 13:42:33 | 112 | bit 02 off in all; bits 04, 20 and 40, without a name in the tool, change from read to read |
| `AutomatInputs` | h034 | `7b 01 27` | `00 ff` | 14:12:54 | 113 | bit 08 (flame) on in 33 reads, each with a flame in the status before or after it, and in no read between two broadcasts without one; bit 02 (H2) on in all; bit 01 (H1) off in two reads, 13:40:57 and 16:41:49 |
| `AutomatIgnition` | h037 | `70 01 2c` | `00 01` | 13:41:01 | 113 | bit 20 off in all, as a read every two minutes would hardly meet an ignition; `00 01` with the burner off, `00 40` in operation |
| `AutomatSeparatorByte` | h038 | `07 01 5b` | `00 ff` | 13:45:22 | 12 | constant |
| `AutomatSupplyTempB12` | h041 | `38 01 64` | `00 7f` | 13:45:54 | 12 | constant, 127 |
| `AutomatBufferTemp` | h042 | `3a 01 66` | `00 7f` | 13:46:26 | 12 | constant, 127; this boiler has no buffer |
| `AutomatGasSignal` | h446 | `8e 11 62` | `00 00 37` | 14:24:44 | 113 | 0 with the burner off; above 0 in the 33 reads near or in operation, 55 (11.0) the most frequent |
| `AutomatFaultCode` | h447 | `39 01 65` | `00 00` | 13:46:58 | 12 | 0, no fault shown in the status either |
| `AutomatSetpoints` | h449 | `82 11 6e` | `00 32 28` | 14:06:36 | 113 | second byte 50 or 40: the hot-water setpoint of the last `05 07` in all 113; first byte: the setpoint of the status in 101, and 70 in the 12 of the hot-water charge, where the status says 50 (P50 is 20 K) |
| `FaultCounters1` | h469 | `5a 92 a2` | `00 00 00 01 00 00 00 00 00 00 00` | 13:54:24 | 11 | code 65: 1, the others 0 |
| `FaultCounters2` | h470 | `54 92 ac` | `00 00 00 00 00 00 00 00 00 01 00` | 13:54:56 | 11 | code 43: 1, the others 0 |
| `FaultCounters3` | h471 | `4e 92 b6` | `00 00 00 00 00 00 00 00 00 00 00` | 13:55:28 | 11 | all 0 |
| `FaultCounters4` | h472 | `38 92 c0` | `00 00 00 01 00 00 00 00 00 00 00` | 13:56:01 | 11 | code 34: 1, the others 0 |
| `FaultCounters5` | h473 | `32 92 ca` | `00 00 00 00 00 15 00 10 00 00 00` | 13:56:33 | 11 | codes 22: 21 and 21: 16, the others 0 |
| `FaultCounters6` | h474 | `2c 92 d4` | `00 00 00 00 00 b4 06 00 00 07 00` | 13:57:05 | 11 | codes 14: 1716 and 12: 7, the others 0 |
| `FaultCounters7` | h475 | `d6 12 de` | `00 06 00` | 13:57:35 | 11 | code 11: 6 |
| `AutomatServiceHours` | h476 | `94 12 9c` | `00 00 00` | 13:42:43 | 12 | 0 |
| `AutomatEventCounters` | h477 | `d4 32 e0` | `00 a6 54 2a 01` | 13:41:39 | 12 | first byte 166, from 16:06:54 167: more hours than a day has; second byte `54` to `59` over 22 burner starts, which fits steps of 4; last two bytes 298 |
| `FaultHistoryPointer` | h499 | `08 06 01 02 3c` | `00 06` | 13:58:10 | 11 | 6, so entry 6 would be the newest |
| `FaultHistoryEntry1` | h506 | `74 06 01 92 00` | `00 0e 86 58 1c 2e 33 4c 12 35 1e` | 13:58:40 | 11 | code 14 |
| `FaultHistoryEntry2` | h507 | `7e 06 01 92 0a` | `00 0e 86 58 1d 2f 33 4d 0f 36 1e` | 13:59:12 | 11 | code 14 |
| `FaultHistoryEntry3` | h508 | `60 06 01 92 14` | `00 0e 86 55 23 2e 2f 4b 0b 2c 1c` | 13:59:44 | 11 | code 14 |
| `FaultHistoryEntry4` | h509 | `6a 06 01 92 1e` | `00 0e 86 55 23 2e 2f 4c 0f 2c 1d` | 14:00:16 | 11 | code 14 |
| `FaultHistoryEntry5` | h510 | `5c 06 01 92 28` | `00 0e 86 55 25 2e 2f 4b 09 2c 1c` | 14:00:48 | 11 | code 14 |
| `FaultHistoryEntry6` | h511 | `46 06 01 92 32` | `00 51 00 00 00 29 29 03 04 33 00` | 14:01:20 | 11 | code 81, no communication with the room unit |
| `ManufacturerSettings1` | h513 | `f9 92 01` | `00 71 53 b0 d3 f8 a0 93 5f 0f 90` | 13:53:20 | 11 | constant |
| `ManufacturerSettings2` | h515 | `f3 92 0b` | `00 00 97 06 05 81 97 37 5e 51 71` | 13:53:52 | 11 | constant |
| `AutomatIonisationSetpoint` | h529 | `98 01 c4` | `00 3c` | 13:56:57 | 113 | 3 to 6 with the burner off or starting; in the 33 reads above 20 within 3 points of the ionisation signal read beside it in 30 |

- `AutomatInputs`: the two reads with H1 off fall in the two short times in which bit `08` of RAM `0x22` and bit `04` of `0x21` were off as well. P15 is 0 on this boiler, heating release at input H1
  ([slots of 2026-12-26](wtc25a-sw0315-pump-and-load.md)), so the names of the three bits fit each other. Two reads, nothing switched on purpose: not enough to confirm.
- `FaultHistoryEntry1` to `5` hold code 14 and the pointer names entry 6, code 81. Code 14 also has by far the highest fault counter. This fits the claims, without the panel's fault memory beside it.
- `AutomatEventCounters`: a first byte of 166 does not fit burner hours of one day. It fits I41, 161 at the panel two days before
  ([wtc32-sw31-third-party-reads.md](wtc32-sw31-third-party-reads.md)). Since established: [wtc25a-sw0315-counters-since-reset.md](wtc25a-sw0315-counters-since-reset.md).

## Not verified

- One boiler, one hot-water charge, one value of P34. No automat 03.15 was read at `18`, `38`, `78` or `f8`.
- Nothing was read at the panel. A boiler with a changeover valve was not seen.
- Whether hot water leaves a running count of the lock alone: at the start of the charge the lock had been 0 for some time.
- What bit `01` of RAM `0x22` means, and the unnamed bits of RAM `0x21`, `0x28` and `0x2b`.

## Date

2026-12-27.
