# WTC-A, software 12.00: every tab of the boiler window on a simulated automat

## What

The boiler window of the vendor's tool against one simulated WTC-A automat, software 12.00, at `08`: what each tab asks and what it shows for bytes chosen
beforehand. It checks the code reading of [boiler-code-reading-2026-12-25.md](boiler-code-reading-2026-12-25.md) and the hypotheses of batches 4, 10, 11 and 12
for `ga12`. All of them stay open: no real automat answered. (h468 was confirmed on [2026-12-26](wtc-a-user-settings-simulated-2026-12-26.md).)

## Conditions

WCM-Diagnose, build `b`, against `scripts/toolsim.py`, 2026-12-25. The tool's tree showed the PC and one boiler, and the simulator's log a scan that
found `08` and `f6` only. Every byte below was made up, except the manufacturer settings, which are those of a WTC 25-A dump. Read only, but for the one write of step 32, below.

## Requests

| Tab | Requests of the tool, after `ff 08 50 00` | Hypotheses |
|---|---|---|
| End user | `03 c1 62 3d`, EEPROM `0x3d` to `0x43` | h468 |
| Statistic | EEPROM `0x9c` to `0xf2`, 12 bytes a time, and `0x34` | h458 to h467 |
| Manufacturer | EEPROM `0x01` to `0x14`, and `0x00` | h512, h514 |
| Error history | EEPROM `0x13c`, then `0x100` to `0x13b` | h498, h500 to h505 |
| Process values | six requests of RAM bytes, the last with XRAM `33 58` | h044 to h055, h452 to h457, h524, h527, h528 |

## Shown

- **User settings**, `3e 2c 93 33 15 11`: flow 62 and 44 °C, changeover 19 °C, summer operation, hot water 51 °C, room 21 and 17 °C. As claimed.
- **Fault counters**: 31 counters seeded 301 to 331 in memory order showed 331 for code 11 down to 301 for code 66, each at the code claimed.
- **Totals**: burner hours of the day 7, ignitions of the day 44 for the byte 11 (steps of 4), mains switch-ons 554, operating hours 87175, burner hours 20196,
  burner starts 187273, hours since the last service 1337. As claimed.
- **Manufacturer settings**: the 27 S codes showed the values the code reading gave for these bytes, units included. The tab asked for no key.
- **Fault history**: with the pointer at 4, the columns 1 to 6 showed the entries 4, 3, 2, 1, 6, 5. All fields as claimed, the outside temperature signed. The hot-water
  temperature showed no value, its field being greyed.
- **Live values** (second read, one distinct value a byte): below.

| Place | Byte | Shown |
|---|---|---|
| RAM `0x20`, `0x21`, `0x22` | `02`, `06`, `04` | standby; hot water; flow setpoint and hot-water setpoint released |
| RAM `0x27`, `0x2b`, `0x2c`, `0x28` | `09`, `43`, `20`, `08` | H1 on, H2 off, flame on; both gas valves and pump on, MFA and VA off; ignition on; valve on hot water |
| RAM `0x5b`, `0x5f`, `0x60`, `0x66`, `0x68`, `0x6a` | `03`, `f5`, `47`, `30`, `3f`, `35` | B11 3, outside -11, flue gas 71, B10 48, flow 63, hot water 53 °C |
| RAM `0x61`, `0xed`, `0x65` | `5a`, `58`, `0d` | ionisation 90, its setpoint 88, fault 13 |
| RAM `0x6e`, `0x6f`, `0x70`, `0x71` | `3e`, `33`, `64`, `63` | setpoints 62 and 51 °C; 3000 and 2970 rpm |
| RAM `0x77`, `0xdc` | `99`, `2f` | fan signal 61 %, pump signal 47 % |
| XRAM `0x5a` | `07 08` | burner lock 30 min: 1800 s, high byte first |

## Not in the definitions of `ga12`

Shown by the tool; since the same day hypotheses of batch 13, read only (h533 to h536):

| Place | Bytes | Shown | Coding |
|---|---|---|---|
| RAM `0x7d` | `1b` | flow sensor B12, 27 °C | whole degrees |
| RAM `0x79` | `21 22` | gas valve signal, 141.4 % | high byte first, divided by 60 |
| XRAM `0x59` | `06` | load, 6 % | percent |
| RAM `0xb2`, `0xb3` | `1c`, `1d` | lowest and highest pump signal, 28 and 29 % | percent |

## Corrected from this read

- **XRAM request.** The tool asks this automat for XRAM without a page item (`33 58`). The messages of h523 and h524 sent one (`06 f0`); they now take the tool's form.
- **Fan signal.** 153 showed 61 %, not the 60 % that "255 is 100 %" gives (h457). With the two values of
  [2026-12-24](vendor-tool-wtc-a-live-values-2026-12-24.md) (28 shown 11 %, 128 shown 51 %), 0.4 % a step fits all three. The value stays raw in the definition; its note
  and the claims of h451 and h457 now say 0.4 % a step.

## One write (step 32, simulator only)

End user tab, normal room temperature 21 to 22 °C: EEPROM `0x41` = `16` and the check byte `0x43` = `b7`, then the same two in RAM, `0xd3` and `0xd5`. Three telegrams `50 01` to `03`, nothing else changed.
The hot-water setpoint was greyed. As boiler D of a mixed installation the whole tab was greyed ([large installations](large-installations-simulated-2026-12-25.md), step 44).
