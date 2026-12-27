# WTC 25-A (automat 03.15): live values and counters beside the panel

Third-party data, `aghulas/weishaupt-ebus#21`, comments of 2026-12-25, 22:20 and 22:28 UTC, and the log its owner (BoomWizardry) attached;
recorded with the reporter's consent. Nothing was read by this project.

## What

| Message (`ga315`) | Memory | Coding | Hypothesis | Result |
|---|---|---|---|---|
| `AutomatSupplyTemp` | RAM `0x68` | `SCH`, °C | h043 | confirmed, two panel values |
| `AutomatFlueGasTemp` | RAM `0x60` | `SCH`, °C | h040 | confirmed, two panel values |
| `AutomatIonisation` | RAM `0x61` | `UCH`, raw | h445 | confirmed, two panel values |
| `AutomatOutsideTemp` | RAM `0x5f` | `SCH`, °C | h039 | confirmed, one panel value |
| `AutomatDHWTemp` | RAM `0x6a` | `SCH`, °C | h448 | confirmed, one panel value |
| `TotalCounters` | EEPROM `0xeb` to `0xf2` | `U3N`, `UIN`, `U3N` | h478 | confirmed: starts and burner hours by the panel; operating hours by one step only |
| `AutomatFanSpeed` | RAM `0x70`, `0x71` | `UCH` x 30, 1/min | h450 | actual speed confirmed, two panel values; set speed not on the panel, left out |
| `AutomatOutputs` | RAM `0x2b` | bits | h036 | open: pump, and both gas valves together |

## Equipment

The third WTC 25-A of [wtc25a-sw0315-third-party-reads.md](wtc25a-sw0315-third-party-reads.md), section 12: `08` = `W`, software `0315`, hardware
`0301`; room unit WCM-FS at `35`, software `9622`; no system manager. ebusd 26.1.weishaupt.3, as given when he opened the issue
(2026-12-24); the definitions were 4.6.0 for these reads, 4.7.0 for the settings he reported afterwards. The raw answers depend on neither.

## How it was read

The reporter sent the requests of the definitions with `ebusctl hex`, one after the other within about ten seconds, every 30 s from 22:47 to
22:59 CET on 2026-12-25: 25 rounds. Before and after each round the log has the status broadcast as ebusd had cached it. The panel's info values were
read by hand in two of the rounds, burner off (22:49) and burner in operation (22:56). The length byte ebusd prints in front of an answer is left out here.

## Bytes beside the panel

| Message | Request | Answer | Burner | Decoded | Panel |
|---|---|---|---|---|---|
| `AutomatSupplyTemp` | `34 01 68` | `00 42` | off | 66 °C | I30 66 |
| `AutomatSupplyTemp` | `34 01 68` | `00 2c` | in operation | 44 °C | I30 44 |
| `AutomatFlueGasTemp` | `3c 01 60` | `00 3a` | off | 58 °C | I31 58 |
| `AutomatFlueGasTemp` | `3c 01 60` | `00 26` | in operation | 38 °C | I31 38 |
| `AutomatIonisation` | `3d 01 61` | `00 03` | off | 3 | I32 3 |
| `AutomatIonisation` | `3d 01 61` | `00 3d` | in operation | 61 | I32 61 |
| `AutomatOutsideTemp` | `03 01 5f` | `00 09` | both | 9 °C | I33 9 |
| `AutomatDHWTemp` | `36 01 6a` | `00 40` | both | 64 °C | I34 64 |
| `AutomatFanSpeed` | `9c 11 70` | `00 00 00` | off | 0, 0 | I23 0 |
| `AutomatFanSpeed` | `9c 11 70` | `00 31 30` | in operation | set 1470, actual 1440 | I23 144 (x 10) |
| `AutomatOutputs` | `77 01 2b` | `00 00` | off | all off | – |
| `AutomatOutputs` | `77 01 2b` | `00 63` | in operation | gas valves 1 and 2, pump, bit `20` | I22 70 |
| `TotalCounters` | `a7 72 eb` | `00 fa 77 02 c3 8e 21 91 08` | off | 161786 h, 36547 h, 561441 | I43 365, I42 548 |

The other info values: I10 0 and 6, I11 0 and 32, I22 0 and 70, I40 156, I41 161, I44 3.1.

- **I42 is the number of starts divided by 1024, I43 the burner hours divided by 100**, both cut off: 561441 / 1024 = 548.28, 36547 / 100 =
  365.47. The same as on 03.06 ([wtc15a-sw0306-total-counters.md](wtc15a-sw0306-total-counters.md)).
- I30 is the safety flow sensor in the manual of the WTC 15-A to 32-A (83053005, 07/2005, p. 40), the name the vendor tool gives to `0x68`.

## The 25 rounds

Time of the first read; phase and flow of the broadcast ebusd had cached before and after the round; then the answers without their first
byte `00`. RAM `0x5f` was `09` and `0x6a` was `40` in every round, the broadcast 9.0 and 64.0 °C.

| CET | Status before | Status after | `68` | `60` | `61` | `2b` | `70 71` |
|---|---|---|---|---|---|---|---|
| 22:47:19 | 0, 67.0 | 0, 67.0 | `43` | `3b` | `03` | `00` | `00 00` |
| 22:47:49 | 0, 67.0 | 0, 67.0 | `43` | `3b` | `03` | `00` | `00 00` |
| 22:48:19 | 0, 67.0 | 0, 67.0 | `43` | `3b` | `03` | `00` | `00 00` |
| 22:48:49 | 0, 67.0 | 0, 66.0 | `42` | `3a` | `03` | `00` | `00 00` |
| 22:49:19 | 0, 66.0 | 0, 66.0 | `42` | `3a` | `03` | `00` | `00 00` |
| 22:49:49 | 0, 66.0 | 0, 66.0 | `42` | `3a` | `03` | `00` | `00 00` |
| 22:50:19 | 0, 66.0 | 0, 66.0 | `42` | `3a` | `03` | `00` | `00 00` |
| 22:50:49 | 0, 66.0 | 0, 66.0 | `42` | `3a` | `03` | `00` | `00 00` |
| 22:51:19 | 0, 66.0 | 0, 66.0 | `42` | `3a` | `03` | `00` | `00 00` |
| 22:51:49 | 0, 66.0 | 0, 65.0 | `42` | `39` | `03` | `00` | `00 00` |
| 22:52:20 | 0, 65.0 | 0, 65.0 | `41` | `39` | `03` | `40` | `00 00` |
| 22:52:49 | 0, 65.0 | 0, 65.0 | `41` | `39` | `03` | `40` | `00 00` |
| 22:53:19 | 0, 65.0 | 0, 64.0 | `41` | `37` | `03` | `40` | `00 00` |
| 22:53:49 | 0, 64.0 | 0, 59.0 | `3c` | `35` | `03` | `40` | `00 00` |
| 22:54:19 | 0, 59.0 | 0, 59.0 | `34` | `32` | `03` | `40` | `00 00` |
| 22:54:49 | 0, 59.0 | 0, 43.0 | `2c` | `2e` | `03` | `40` | `00 00` |
| 22:55:19 | 0, 43.0 | 0, 43.0 | `25` | `2a` | `3c` | `63` | `63 73` |
| 22:55:49 | 0, 43.0 | 6, 38.0 | `25` | `28` | `3d` | `63` | `30 30` |
| 22:56:19 | 6, 38.0 | 6, 45.0 | `2c` | `26` | `3d` | `63` | `31 30` |
| 22:56:49 | 6, 45.0 | 6, 45.0 | `32` | `26` | `3e` | `63` | `30 30` |
| 22:57:19 | 6, 45.0 | 6, 45.0 | `39` | `26` | `03` | `40` | `00 06` |
| 22:57:49 | 6, 45.0 | 6, 45.0 | `3a` | `26` | `03` | `40` | `00 00` |
| 22:58:19 | 6, 45.0 | 0, 51.0 | `34` | `26` | `03` | `40` | `00 00` |
| 22:58:49 | 0, 51.0 | 0, 47.0 | `2f` | `26` | `03` | `40` | `00 00` |
| 22:59:19 | 0, 47.0 | 0, 44.0 | `2c` | `26` | `03` | `40` | `00 00` |

- **Flow against the broadcast.** In ten rounds ebusd took a new broadcast with another content; its flow is then within 1 °C of the RAM byte read up to ten seconds before,
  from 66 down to 38 °C and up again. Between them ebusd's value could be old: from 22:56:29 to 22:58:18 it kept 45.0 while the RAM byte went from 44 to 58 and
  back to 52, and still said phase 6 when the burner was already off. The broadcast comes every 30 s, at the moment these rounds began, so ebusd seems to have missed some.
  That both flows come from one sensor is not proven: a later manual of the series has a flow temperature I35 beside the safety temperature I30 (83240704, 08/2020,
  pp. 44 and 45, WTC 45-A and 60-A).
- **Outputs.** Bit `40` came on alone in the round of 22:52:20 with the burner off, and stayed on after it: the pump. Bits `01` and `02`, the gas valves, only came
  and went together, with the ionisation signal. So which is valve 1 is not shown. Bit `20` came and went with them; the vendor tool has no
  name for it. `04` and `08` (outputs MFA and VA) were never on that evening; the next day `04` was on once, and `20` came on
  before the valves ([wtc25a-sw0315-pump-and-load.md](wtc25a-sw0315-pump-and-load.md), "Not verified").
- **Fan.** The second byte is the actual speed: `30` x 30 = 1440, I23 144, while the flow and the ionisation were read as well. The first is plausible as
  the set speed: at ignition `63 73` (2970 and 3450 1/min), in operation `30` or `31` beside `30`, and at shutdown `00 06`, already 0 while the fan still turned. The panel does not
  show a set speed. Public in 4.8.0: the actual speed alone; the message skips the first byte.

## The counters, and one bad answer

| CET | Request | Answer | Operating hours | Burner hours | Starts |
|---|---|---|---|---|---|
| 22:47:27 to 22:54:57, 16 times | `a7 72 eb` | `00 fa 77 02 c3 8e 21 91 08` | 161786 | 36547 | 561441 |
| 22:55:28 | `a7 72 eb` | `00 fa 77 02 c3 8e 22 91 08` | 161786 | 36547 | 561442 |
| 22:55:56 | `a7 72 eb` | `00 fb 77 02 c3 8e 22 91 08` | 161787 | 36547 | 561442 |
| 22:56:28 | `a7 72 eb` | `05 fb 77 02 06 7f 42 20 5a` | 161787 | *32518* | *5906498* |
| 22:56:56 to 22:59:28, 6 times | `a7 72 eb` | `00 fb 77 02 c3 8e 22 91 08` | 161787 | 36547 | 561442 |

- The starts stepped by one in the round in which the burner lit. The operating hours stepped by one some 30 s later. They have no panel value; they stand
  in front of the other two as on 03.06 ([wtc15a-sw0306-operating-hours.md](wtc15a-sw0306-operating-hours.md)).
- **The answer of 22:56:28 is wrong and looks right.** Its first byte is `05`, the first three data bytes are good, the last five are not: they equal the status
  broadcast of the same moment, `06 7f 42 20 5a`: phase 6, two bit bytes, load 32 %, flow 45.0 °C, the values ebusd had cached one second later. ebusd accepted the
  telegram, whose bus CRC was therefore right: the automat sent it so.
- On the WTC-GB a first byte other than 0 was the number of bytes asked for, with all data at 0
  ([bc-fault-counters.md](bc-fault-counters.md)). Here it is 5 of 8, and five bytes are wrong. "The number of bytes not delivered" would fit both. That is our reading of
  three answers, not a documented meaning.
- **Hence the range 0 to 0 of `firstbyte` in `TotalCounters`:** ebusd refuses the whole answer (`argument value out of valid range`), and its
  own MQTT publishes nothing for it. A counter that jumps from 561442 to 5906498 and back would spoil a statistic for good. The other memory reads have `guard` in the metadata alone, which leaves the
  check to the client; `TotalCounters` has both.
- **What the range does not do** (tried on 2026-12-26 with telegrams injected into the fork's ebusd, no bus). The refused answer stays in the cache as the newest one:
  after a good answer and then the bad one above, `read` and `read -m 3600` gave the error each time. Only `read -f` asks the boiler again. And a first byte `ff` is not
  refused: it is "no value" of the type, tested before the range, so ebusd passes on `-` and the counters behind it. No automat has been seen to send it.

## Register `99 01` of the room unit

The same owner read it at `35` (WCM-FS, software `9622`): request `45 99 01`, answer `c4 00`, 196. See [room-unit-or-module.md](room-unit-or-module.md).

## Not verified

- One boiler, one evening. No automat 03.15 was read at `18`, `38`, `78` or `f8`: there the reads are those proven at `08`.
- Temperatures below 0 °C, and the value without a sensor: the vendor tool's coding is signed, no such byte was seen, so no `absent` value is given.
- A flue gas temperature above 127 °C would read negative. The automat switches off at P33, 120 °C at most on the boilers on record.
- Gas valve 1 against valve 2, the outputs MFA and VA, bit `20`, the set fan speed, the operating hours against a second source.
- The panel values were read by the reporter; a video of the panel was offered and not looked at.
- The phases: only 0 and 6 appear in this log. What 7, 8 and 9 mean on 03.15 stays open
  ([broadcast-kastatus.md](broadcast-kastatus.md), "Two lists for the WTC-A").

## Date

2026-12-25.
