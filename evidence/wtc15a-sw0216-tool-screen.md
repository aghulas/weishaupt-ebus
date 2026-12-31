# WTC-A, software 02.16: two boilers answer, one beside the window of the vendor's service tool

Third-party data from a public thread on the Symcon forum, [topic 30590](https://community.symcon.de/t/30590), posts 1, 3 and 9 (January and February 2013). Two owners logged
the bus while the vendor's service tool read their boiler. Nothing was read by this project. The thread states no licence, so no file, picture or table of it is copied here: only bytes, and our own reading of them.

## What

14 hypotheses on measured values of this automat (h586 to h589, h591 to h600) are confirmed by a real boiler beside the vendor's tool. Four of the 14 repeat a value of the status
broadcast (`KaStatus`) and enter as alternate paths at the level `service`: `AutomatOutsideTemp`, `AutomatSupplyTemp`, `AutomatDHWTemp`, `AutomatLoad`. `UserSettings` has its first complete answers.
The flags and the fault code (h580 to h585, h590) agree too and stay hidden, see below.

**The display is that of the vendor's service tool, not the boiler's own panel.** The project owner accepted it as proof on 2026-12-31, the tool being connected to a real boiler.

## Equipment

- **Boiler 1**: WTC 15, named so by the tool's window, which carries the number 2.1g. Its answer to an identification is not in the thread. The software follows from the window number and from the requests,
  which are those of the tool's table for 02.16 and of no other table (fan signal at RAM `0x7c`, XRAM `0x08` to `0x0b`, counters from `0xa3` and `0xeb`).
- **Boiler 2**: a gas boiler with a room unit at `30` / `35`, a second room unit at `70` / `75` and a module at `51`. It answered `0a 50 57 57 53 54 b1 02 16 01 01` at `f6`: software `0216`,
  hardware `0101`. Same requests at `08`. The boiler model is not given.

## How it was read

The tool (master `ff`) sent grouped requests to `08` with the service `50 00`. Boiler 1: telegrams of 2013-01-09, 08:19:41 to 08:19:46, and a picture of the tool's window. Boiler 2: a log of
2013-02-19 (day from the clock broadcast on the bus), 23:20:35 to 23:23:07 by the computer's clock, without a picture. The check byte of the bus was recomputed for every telegram used here, and is right.

### Boiler 1, burner in operation

| Request (`50 00`) | Answer | Bytes |
|---|---|---|
| `09 21 20 11 27 11 2b 01 61` | `00 71 e5 04 ff 54 67 40 4a` | RAM `20` to `22`, `27`, `28`, `2b`, `2c`, `61` |
| `bc 11 62 01 65 11 70 01 74` | `00 00 43 00 1d 1d 07` | RAM `62`, `63`, `65`, `70`, `71`, `74` |
| `b2 01 7c 01 c4 03 02` | `00 2e 4a a0` | RAM `7c`, `c4`, XRAM `02` |
| `88 01 22 01 5b 11 5f 01 66 01 68` | `00 04 ff 05 22 7f 28` | RAM `22`, `5b`, `5f`, `60`, `66`, `68` |
| `1f 01 6a 11 6e 11 89 01 b3` | `00 2f 28 32 3c 64 40` | RAM `6a`, `6e`, `6f`, `89`, `8a`, `b3` |
| `60 33 08` | `00 00 27 01 2c` | XRAM `08` to `0b` |

### Boiler 2, burner off

| Request (`50 00`) | Answer | When |
|---|---|---|
| `09 21 20 11 27 11 2b 01 61` | `00 35 e4 0c f7 50 44 01 03` | 23:20:56 |
| `bc 11 62 01 65 11 70 01 74` | `00 00 00 00 00 00 03` | 23:20:56 |
| `b2 01 7c 01 c4 03 02` | `00 00 41 a0` | 23:20:56 |
| `88 01 22 01 5b 11 5f 01 66 01 68` | `00 0c ff 01 1e 7f 20` | 23:20:57 |
| `1f 01 6a 11 6e 11 89 01 b3` | `00 31 25 1f 14 64 14` | 23:20:57 |
| `60 33 08` | `00 00 00 00 7f` | 23:20:57 |

The round was repeated until 23:21:05. Only RAM `0x20` changed (`35`, `15`, `31`, `51`) and the cycle lock: `7f`, `7e`, `7c`, `7a`, `78` at 23:20:57, 59, 23:21:01, 02 and 05, one a second.

### Status broadcasts

| Date | Boiler | `50 0a` from `f1` | In words |
|---|---|---|---|
| 2013-01-09 | 1 | `01 06 7f 42 27 50 ff 5e 00 05 ff 05 28` | phase 6, flame, both gas valves and pump on, load 39, flow 40.0, hot water 47.0, outside 5, flow setpoint 40 |
| 2013-02-19 | 2, 23:20:36 | `01 00 47 12 00 44 ff 62 00 01 a4 01 25` | phase 0, burner off, pump on, load 0, flow 34.0, hot water 49.0, outside 1, flow setpoint 37 |
| 2013-02-19 | 2, 23:21:06 | `01 00 47 12 00 3e ff 62 00 01 a4 01 25` | the same, flow 31.0 |

These are the first raw broadcasts of this software on record. `KaStatus` decodes them, and they agree with the memory bytes read beside them.

## Measured values beside the tool (confirmed)

The requests below are those of the definitions, one item each. **They were not sent.** Their answers are composed from the grouped answers above: the first byte `00`, then the bytes of the item.

Boiler 1, 2013-01-09:

| Message | Request | Answer, composed | Decoded | The tool's window |
|---|---|---|---|---|
| `AutomatOutsideTemp` | `03 01 5f` | `00 05` | outsidetemp 5 | I33 5 °C |
| `AutomatFlueGasTemp` | `3c 01 60` | `00 22` | fluegastemp 34 | I31 34 °C |
| `AutomatIonisation` | `3d 01 61` | `00 4a` | ionisation 74 | actual 74 |
| `AutomatGasSignal` | `8e 11 62` | `00 00 43` | gassignal 13.4 | 13.4 % |
| `AutomatSupplyTemp` | `34 01 68` | `00 28` | supplytemp 40 | I30 40 °C |
| `AutomatDHWTemp` | `36 01 6a` | `00 2f` | dhwtemp 47 | I34 47 °C |
| `AutomatSetpoints` | `82 11 6e` | `00 28 32` | supplysetpoint 40, dhwsetpoint 50 | 40 °C and 50 °C |
| `AutomatFanSpeed` | `9c 11 70` | `00 1d 1d` | fanspeedset 1740, fanspeedactual 1740 | 1740 and 1740 1/min |
| `AutomatFanPWM` | `20 01 7c` | `00 2e` | fanpwm 46 | 18 % |
| `AutomatPumpSignalRange` | `65 11 89` | `00 3c 64` | lowest 60, highest 100 | 60 % and 100 % |
| `AutomatPumpSignal` | `ef 01 b3` | `00 40` | value 64 | 64 % |
| `AutomatIonisationSetpoint` | `98 01 c4` | `00 4a` | value 74 | 74 |
| `AutomatLoad` | `ed 03 09` | `00 27` | load 39 | I11 39 % |
| `AutomatCycleLock` | `5e 13 0a` | `00 01 2c` | value 5 | 5 min |

Boiler 2, 2013-02-19:

| Message | Request | Answer, composed | Decoded | Its status broadcast |
|---|---|---|---|---|
| `AutomatOutsideTemp` | `03 01 5f` | `00 01` | outsidetemp 1 | 1.0 |
| `AutomatFlueGasTemp` | `3c 01 60` | `00 1e` | fluegastemp 30 | - |
| `AutomatIonisation` | `3d 01 61` | `00 03` | ionisation 3 | burner off |
| `AutomatGasSignal` | `8e 11 62` | `00 00 00` | gassignal 0 | burner off |
| `AutomatSupplyTemp` | `34 01 68` | `00 20` | supplytemp 32 | 34.0 before, 31.0 after |
| `AutomatDHWTemp` | `36 01 6a` | `00 31` | dhwtemp 49 | 49.0 |
| `AutomatSetpoints` | `82 11 6e` | `00 25 1f` | supplysetpoint 37, dhwsetpoint 31 | flow setpoint 37 |
| `AutomatFanSpeed` | `9c 11 70` | `00 00 00` | fanspeedset 0, fanspeedactual 0 | burner off |
| `AutomatFanPWM` | `20 01 7c` | `00 00` | fanpwm 0 | - |
| `AutomatPumpSignalRange` | `65 11 89` | `00 14 64` | lowest 20, highest 100 | - |
| `AutomatPumpSignal` | `ef 01 b3` | `00 14` | value 20 | - |
| `AutomatIonisationSetpoint` | `98 01 c4` | `00 41` | value 65 | - |
| `AutomatLoad` | `ed 03 09` | `00 00` | load 0 | 0 |
| `AutomatCycleLock` | `5e 13 0a` | `00 00 7f` | value 2.12 | - |

## Flags and fault code beside the tool (not confirmed, hidden)

Composed in the same way. Boiler 1, 2013-01-09:

| Message | Request | Answer, composed | Decoded | The tool's window |
|---|---|---|---|---|
| `AutomatDemandBits` | `7d 01 21` | `00 e5` | dhwdemand off, wintersummer on | winter; hot water in standby |
| `AutomatReleaseBits` | `7e 01 22` | `00 04` | heatingrelease on | heating release ticked |
| `AutomatInputs` | `7b 01 27` | `00 ff` | inputh1 on, inputh2 on, flame on | H1, H2, flame ticked |
| `AutomatChangeoverValve` | `74 01 28` | `00 54` | changeovervalvedhw off | on heating |
| `AutomatOutputs` | `77 01 2b` | `00 67` | gasvalve1 on, gasvalve2 on, outputmfa on, outputva off, pump on | gas valves 1 and 2, MFA, pump on; VA off |
| `AutomatIgnition` | `70 01 2c` | `00 40` | ignition off | off |
| `AutomatFaultCode` | `39 01 65` | `00 00` | faultcode 0 | empty |

Boiler 2, 2013-02-19:

| Message | Request | Answer, composed | Decoded | Its status broadcast |
|---|---|---|---|---|
| `AutomatDemandBits` | `7d 01 21` | `00 e4` | dhwdemand off, wintersummer on | - |
| `AutomatReleaseBits` | `7e 01 22` | `00 0c` | heatingrelease on | - |
| `AutomatInputs` | `7b 01 27` | `00 f7` | inputh1 on, inputh2 on, flame off | flame off |
| `AutomatChangeoverValve` | `74 01 28` | `00 50` | changeovervalvedhw off | - |
| `AutomatOutputs` | `77 01 2b` | `00 44` | gasvalve1 off, gasvalve2 off, outputmfa on, outputva off, pump on | both gas valves off, pump on |
| `AutomatIgnition` | `70 01 2c` | `00 01` | ignition off | - |
| `AutomatFaultCode` | `39 01 65` | `00 00` | faultcode 0 | - |

Everything agrees, but most of it was seen in one state on both boilers: winter operation, heating release, H1, H2, MFA and pump on; hot-water demand, changeover valve, VA and ignition off;
fault code 0. Nothing shows that these move. The byte of the inputs of boiler 1 is `ff`, which does not even tell one bit from another. The chimney sweep and the four other flags of
RAM `0x22` have no field in the window.

**Case to decide.** The flame (`AutomatInputs`) and the two gas valves (`AutomatOutputs`) were seen in both states, on with boiler 1 and off with boiler 2, each time as in the status broadcast.
They share their messages with flags seen in one state only, so neither message is promoted. `KaStatus` already gives these three values.

## User settings

The request is the very one of `UserSettings`, and these answers are telegrams as captured.

| Date | Boiler | Request | Answer | Flow, setback, changeover, hot water, room, room setback |
|---|---|---|---|---|
| 2013-01-09 | 1 | `c1 62 3d` | `00 1e 1e 12 32 16 12 fb` | 30, 30, 18, 50, 22, 18; winter |
| 2013-02-19 | 2 | `c1 62 3d` | `00 37 1e 14 32 16 0f 53` | 55, 30, 20, 50, 22, 15; winter |

`fb` and `53` are the check bytes the known rule gives for the six bytes before them. The owner of boiler 1 lists the same six values beside the telegram. The day of boiler 1 is that of the post.

## Established

- **Measured values**: temperatures, setpoints, ionisation, gas signal, fan speed and signal, pump signal and its range, load and cycle lock of boiler 1 are those of the tool, scale included. The fan
  step is 60 1/min. The gas signal is in percent.
- **Load, outside, flow and hot-water temperature, flow setpoint**: also without the tool, as in the status broadcast of both boilers. The flow of boiler 2 fell from 34 to 31 °C between two broadcasts and read 32 between them.
- **Cycle lock**: 300 s while the burner runs, then the time left, as on the 03.15.
- Requests of 9, 10 and 12 bytes are answered.

## Limits

- One moment of one boiler beside the tool. The second boiler has no picture: it adds a second reading of each measured value; only the highest pump signal, 100, is the same on both.
- Boiler 1 gave no identification answer: its software follows from the window number and the requests.
- The tool draws its window from the table the hypotheses come from. The picture shows that a real boiler answers these places and that the values are read as the tool reads them; it is not a
  measurement of its own.
- Set and actual fan speed were equal: which is which rests on the tool's table. The fan signal is shown rounded, 18 % for raw 46.

## Left out

- `AutomatStandby` (h579): the window has no field for it.
- RAM `0x5b`, `0x66`, `0x74` and XRAM `0x02`, `0x08`: no message.

## Answers for hypotheses that stay open

No screen stands beside these. The owner of boiler 1 names the hours, the starts and the mains switch-ons as the hypotheses do.

| Memory | Boiler 1 | Boiler 2 | Hypothesis | Reads as |
|---|---|---|---|---|
| EEPROM `a3`, `a4` | `bf 06` | `e9 04` | h607 | 1727 h and 1257 h since the last service |
| EEPROM `e3` | `2c` | `7d` | h608 | 44 h and 125 h since a reset (I41) |
| EEPROM `e4` | `61` | `74` | h608 | 388 and 464 starts since a reset, in steps of 4 (I40) |
| EEPROM `e5`, `e6` | `bb 00` | `9c 00` | h608 | 187 and 156 mains switch-ons |
| EEPROM `ee` to `f5` | `15 f7 00 2c 57 eb 07 01` | `53 fb 00 05 18 dc 8c 01` | h609 | 63253 h, burner 22316 h, 67563 starts; 64339 h, 6149 h, 101596 starts |

The four bytes of h608 are the fifth to eighth of a longer read, request `1b b2 df`, twelve bytes from `0xdf`; its check bytes on the bus are right:

| Boiler | Answer |
|---|---|
| 1 | `00 00 00 00 00 2c 61 bb 00 07 00 ce 02` |
| 2 | `00 07 00 02 00 7d 74 9c 00 04 00 c5 02` |

The vendor's symbols call `e3` and `e4` the hours and the ignitions of the day. Neither 44 nor 125 hours fit in a day, so the message no longer says so. That they are I41 and I40 follows from the 03.xx, where the tool shows
the same two symbols under these numbers ([record](wtc32-sw31-third-party-reads.md)). It was not tried with this software, and no panel value stands beside the bytes: h608 stays hidden.

Boiler 2 also gave the blocks of settings (`0x17` to `0x3c`), fault counters and fault history (`0x63` to `0x9f`), not analysed here.

## Not verified

- The 14 messages with their own request of one item.
- Temperatures below zero, a missing sensor.
