# Vendor tool on the simulated bus: live values of a WTC-A 03.15 and 12.00, 2026-12-24

## What

Which byte and bit each live value of the vendor's boiler window comes from, for the hypotheses h031 to h055. The tool read
`scripts/toolsim.py`, not a boiler: this establishes place and coding in the **vendor's software**, not that a boiler sets a bit at the
moment its name suggests.

## How

- A simulated 03.15 at `08` and a 12.00 at `18`, scanned together (a pair never seen). The process values refresh by themselves.
- Steps and expected values: W7 of [the session plan](../docs/archive/sessions-2026-12/vendor-tool-wtc-a-fb-session.md), written before the run. 17 bits, each with its
  own on/off pattern over five steps, so an indicator names its bit. Two values for each temperature, one negative outside. Then
  16 steps with the seven state bits one at a time.
- The tool read all these bytes in all 14 steps of the first part and wrote nothing.

## Result

**Indicators.** Same pattern as predicted, on both software versions:

| Indicator | Bit | Hypotheses |
|---|---|---|
| input H1, input H2, flame | `27` `01`, `02`, `08` | h034, h047 |
| gas valve 1, gas valve 2, MFA, VA, pump | `2b` `01`, `02`, `04`, `08`, `40` | h036, h049 |
| ignition | `2c` `20` | h037, h050 |
| changeover valve: on = hot water, off = heating | `28` `08` | h035, h048: the meaning was not known |
| release, flow | `22` `08` (03.15), `22` `04` (12.00) | h033, h046 |

**Temperatures.** Whole degrees, signed, both values as set:

| RAM | Shown as | Shown | Hypotheses |
|---|---|---|---|
| `5f` | outside (I33) | -7, 12 | h039, h052 |
| `60` | flue gas (I31) | 55, 83 | h040, h053 |
| `64` | flow, NTC B12 (I35), 03.15 only | 61, 37 | h041 |
| `66` | buffer (I38) | 46, 29 | h042, h054 |
| `68` | flow (I30) | 64, 71 | h043, h055 |
| `5b` | hydraulic separator (I39) | 5, -3 | h038, h051 |

**States, one bit at a time** (second part of the run, every other bit clear):

| Bit | 03.15 shows | 12.00 shows | Hypotheses |
|---|---|---|---|
| none | heating: summer; hot water: standby | heating: summer; hot water: loading | |
| `20` `02` | heating: standby | the same | h031, h044 |
| `21` `02` | hot water: loading, release on | hot water: "DHW" | h032, h045 |
| `21` `04` | heating: winter | the same | h032, h045 |
| `21` `08` | heating: chimney sweep | the same | h032, h045: the meaning was not known |
| `22` `08` (03.15), `22` `04` (12.00) | release, flow | the same | h033, h046 |
| `22` `40`, `80` (03.15), `22` `20`, `40` (12.00) | heating: frost protection, for each of the two | heating: "sweep", for each of the two | h033, h046 |

So all 25 hypotheses have the place and coding they claim in the tool. Left open there:

- The two last bits give the same text, so the tool does not tell the heating one from the hot-water one.
- Release, hot water, on 12.00: on in every step without `20` `02` and without `21` `08`, off in the others. On 03.15: on with `21` `02`, and in one
  step without it, where both frost bits were set among others; one of these alone does not turn it on.

## Other values

One step put values in other bytes; the reading was made afterwards, written down, then tried with a second value in the second part:

| RAM | First: set, shown | Second: set, shown | Reading |
|---|---|---|---|
| `65` | 25: error 25 | 17: error 17 | error number |
| `6e` | 52: 52 | 61: 61 | flow setpoint, whole degrees |
| `6f` | 18: 18 | 48: 48 | hot-water setpoint, whole degrees |
| `6a` | 26: 26 | 43: 43 | hot water (I34), whole degrees |
| `61` | 21: 21 | 77: 77 | ionisation, actual (I32), raw |
| `70` | 120: 3600 | 100: 3000 | fan speed, set, times 30 |
| `71` | 5: 150 | 90: 2700 | fan speed, actual, times 30 |
| `62`, `63` | `16 17`: 1131.0 | `03 84`: 180.0 | gas signal, 03.15 only, high byte first, divided by 5 |
| `77` | 28: 11 % | 128: 51 % | fan PWM, per 255; 50 % was expected, so the tool seems to round up. Not `74`, which would have given 78 % |

All as expected but the rounding of the PWM. On 12.00 the gas signal stayed 0.0: the window does not read `62` and `63` there.

## Not verified

- No real automat gave these bytes beside its own display at this date. Since then a 03.15 did, for seven RAM reads
  ([record](wtc25a-sw0315-live-values.md)); none of 12.00 has. The bits need a boiler heating, making hot water and at rest.
- The other values are hypotheses h445 to h457: seven messages on 03.15, six on 12.00 (no gas signal). `28` `08` and `21` `08` are named after
  what the tool shows. On a real 12.00 the first came on with the hot-water start
  ([third-party reads](wtc15a-sw1200-third-party-reads.md)): it fits; its bytes came on 2026-12-31 ([record](wtc15a-sw1200-raw-states-2026-12-29.md)).

## Date

2026-12-24.
