# WTC-A, end-user settings and the 02.16: what the vendor tool asks, shows and writes

## What

The coding of `UserSettings` on the gas automats WTC-A 02.16 (`ga216`), 03.15 (`ga315`) and 12.00 (`ga12`), and every read tab of the boiler window on a 02.16.
Date: 2026-12-26.

## Conditions

WCM-Diagnose, build `b`, against `scripts/toolsim.py`: one simulated boiler at `08`, its second participant at `f6`, nothing else on the bus. No adapter in the loop, no real
device. Every byte was made up. All writes went to the simulated boiler.

## End-user settings, EEPROM `0x3d` to `0x43`

On the three softwares the tab asks `ff 08 50 00 03 c1 62 3d`. The bytes `39 2c 93 33 15 11` and the check byte `51` were shown as flow 57 and 44 °C, changeover 19 °C,
summer operation, hot water 51 °C, room 21 and 17 °C. With `14` in place of `94` for the third byte the tab showed winter operation, the changeover still 20 °C.

A write sends only the changed bytes and the check byte, first to EEPROM, then to the copy in RAM (`0xa6` on the 02.16 and the 03.15, `0xcf` on the 12.00), as `50 01` from the tool to `03`.
The table gives the byte sent to EEPROM.

| Field | Address | Chosen | 02.16 | 03.15 | 12.00 |
|---|---|---|---|---|---|
| Flow setpoint, normal | `0x3d` | 40 °C | `28` | not sent | `28` |
| Flow setpoint, setback | `0x3e` | 34 °C | `22` | not sent | `22` |
| Summer/winter changeover, summer operation | `0x3f` | 20 °C | `94` | `94` | `94` |
| Winter operation, same changeover | `0x3f` | winter | `14` | not sent | not sent |
| Hot-water setpoint | `0x40` | 52 °C | `34` | `34` | not sent |
| Room setpoint, normal | `0x41` | 22 °C | `16` | `16` | `16` |
| Room setpoint, setback | `0x42` | 18 °C | `12` | `12` | `12` |

After each write the tool read the block again and showed the chosen value. Its check bytes are those the rule of [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md) gives.

**Greyed fields.** The tool lets only some fields be changed. On a freshly opened window: changeover, room setpoints and, but for the 12.00, hot water. After a read of the heating-specialist
tab: the flow setpoints, the operation and, on the 02.16, hot water, while changeover and room setpoints are greyed. That was seen on the 02.16 and the 12.00. The outside temperature plays no part: at -40 °C nothing changed.
On the 12.00 the hot-water setpoint was greyed each time.

**Refused write.** With 57 and 44 °C in the two flow setpoints of the 02.16 the tool refused every write of the tab, naming the limits 8 to 40, and sent nothing. With 39 and 33 it wrote.

### What follows

A setting is public when the tool showed and sent it and the automat answered its address ([hypotheses.md](../docs/reference/hypotheses.md)).

- **02.16**: all fields public. One boiler answered this very request ([record](wtc15a-sw0216-forum-reads.md)).
- **03.15**, at `08`: all but the flow setpoints and the summer/winter flag. Two WTC 25-A gave these bytes in longer reads, `f7 b2 33` and `fb b2 3f`: `29 29 14 32 16 0f e3`
  ([record](second-installation-ebus2mqtt.md)) and `3c 1e 14 32 16 0f 12` ([record](wtc25a-sw0315-third-party-reads.md)). No answer to `c1 62 3d` itself was on record then;
  since 2026-12-31 there are two, of a WTC 32 with software 3.1 ([record](wtc32-sw31-third-party-reads.md)).
- **12.00**, at `08`: all but the hot-water setpoint and the summer/winter flag. The bytes are those of a WTC 45-A dump, `3c 1e 14 32 13 0f 18`, equal to the sample answer its source gives for `c1 62 3d`
  ([record](wtc45a-third-party-data.md)); that answer is not a captured telegram.
- The flag: the tool showed both states, but a chosen winter operation was sent on the 02.16 only, and no real boiler had been read with the bit at 1. The WTC 32 of
  that record has since been read with the bit at 0 and at 1.
- The bytes left out have no message of their own: a byte of a block an established message already reads stays out.
- **Boilers B to E** (`18`, `38`, `78`, `f8`): this run says nothing about an address, and no automat of these two softwares was read there. The whole block, all fields, is a
  hidden hypothesis: h620 (12.00) and h621 (03.15).

## The 02.16, tab by tab

The window called itself 2.1g. Its requests ask for the addresses of table 0002360, as expected ([record](wtc15a-sw0216-forum-reads.md)).

| Tab | Requests, after `ff 08 50 00` |
|---|---|
| Process values | `09 09 21 20 11 27 11 2b 01 61`, `09 bc 11 62 01 65 11 70 01 74`, `07 b2 01 7c 01 c4 03 02`, `0b 88 01 22 01 5b 11 5f 01 66 01 68`, `09 1f 01 6a 11 6e 11 89 01 b3`, `03 60 33 08` |
| Heating specialist | EEPROM `0x17` to `0x3c` and `0x44` |
| Statistic | EEPROM `0xa3` to `0xf5` and `0x34` |
| Error history | EEPROM `0x9f`, `0x63` to `0x9e` |

The first of these is the request to which the boiler of the forum thread gave its live values.

- **Live values**: fan 1440 and 1500 rpm for the bytes 24 and 25 (times 60); fan signal 61 % for 153; ionisation 90 and its setpoint 88; gas signal 932.0 for `12 34` (a fifth); pump
  signal 47 %, range 60 to 70 %; load 77 %; cycle lock 5 min for `01 2c`; fault 13; setpoints 62 and 51 °C; flow 63, flue gas 71, outside -11, hot water 53 °C.
- **Heating-specialist settings**: every value as coded in `InstallerParameters17` to `19`, P60 50, P61 -19 and P62 1 included. The ratings follow the vendor tool's formula for the
  other WTC-A: 92 shown 36.3 %, 153 shown 60.2 %, 178 shown 69.9 %. The definition names 153 and 178 as 60 and 70, whole percents, as the panels of the later automats show them.
- **Statistic**: each fault counter held its own code plus 100 and came out at that code; hours since the service 1337, mains switch-ons 298, ignitions of the day 36 for the byte 9,
  operating hours 123456, burner hours 12345, burner starts 6016277.
- **Fault history**: with 2 at `0x9f` the columns 1 to 6 showed the entries at `0x6d`, `0x63`, `0x95`, `0x8b`, `0x81`, `0x77`. So entry 1 stands at `0x63` and entry 6 at `0x95`, and
  older entries go downwards and wrap, as on the 12.00. The first draft had numbered them the other way round.

These tabs were read only. They confirm place and coding in the tool; no 02.16 has answered these requests, so the messages stay hypotheses.

## Heating circuits, at `f6`

The window of the second participant shows the demand and the state of eight heating circuits. The tool asks:

| Request | Answer given |
|---|---|
| `ff f6 50 00 05 0c 73 bb 13 ac` | XRAM `0xbb` to `0xc2`, `0xac`, `0xad` |
| `ff f6 50 00 07 e3 53 ae 03 c3 01 6f` | XRAM `0xae` to `0xb3`, `0xc3`, RAM `0x6f` |

- `0xbb` to `0xc2`, 42 to 49: heat demand 42 to 49 °C, circuits 1 to 8.
- `0xc3`, 50: setpoint of the system 50 °C. `0x6f`, 52: hot-water setpoint 52 °C.
- `0xac` to `0xb3`, a byte for each circuit:

| Byte | Heating released | Hot water released | Time since the last command |
|---|---|---|---|
| `5e` | no | yes | 0.0 min |
| `9e` | yes | no | 0.0 min |
| `de` | yes | yes | 0.0 min |
| `1e`, `3e` | no | no | 0.0 min |
| `1b`, `1c`, `1d` | no | no | 1.5, 1.0, 0.5 min |
| `21`, `22` | no | no | 14.5, 14.0 min |
| `40`, `80`, `c0`, `20` | as the two top bits | as the two top bits | none; the circuit is greyed |

So the low five bits count down from 30, half a minute a step; `0x40` is the hot water, `0x80` heating. Bit `0x20` changed nothing. With a system manager or a WCM-SOL on the bus, `f6` is that device.

These are h622 to h624, hidden.

## Not verified

- That a real automat takes any of these writes. The definitions have none. The heating-specialist tab was written on the simulator on
  2026-12-28 ([record](vendor-tool-boiler-writes-simulated-2026-12-28.md)).
- The meaning of the state byte on a boiler with room units.
- The flow setpoints of the 03.15, the hot-water setpoint of the 12.00, winter operation on both: shown, never sent.
- The three requests of h622 to h624: the tool asks for the same bytes in the two longer requests above.
