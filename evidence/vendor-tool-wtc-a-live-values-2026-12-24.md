# Vendor tool on the simulated bus: live values of a WTC-A 03.15 and 12.00, 2026-12-24

## What

Which byte and bit each live value of the vendor's boiler window comes from, for the hypotheses h031 to h055. The tool read
`scripts/toolsim.py`, not a boiler: this establishes place and coding in the **vendor's software**, not that a boiler sets a bit at the
moment its name suggests.

## How

- A simulated 03.15 at `08` and a 12.00 at `18`, scanned together (a pair never seen). The process values refresh by themselves.
- Steps and expected values: W7 of [the session plan](../docs/vendor-tool-wtc-a-fb-session.md), written before the run. 17 bits, each with its
  own on/off pattern over five steps, so an indicator names its bit. Two values for each temperature, one negative outside.
- The tool read all these bytes in all 14 steps and wrote nothing.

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

**Not settled.** No indicator followed `20` `02` (standby), `21` `04` (summer) or `21` `08` alone. The rest feeds two texts, and more than one
combination of bits fits:

- Release, hot water: on 03.15 it followed `22` `40`. On 12.00 it was on whenever `22` `04` was off, also with every bit clear.
- Type of heating operation: frost protection (03.15) or sweep (12.00) in the steps where `22` `80` (03.15) or `22` `40` (12.00) was set, else summer.
- Type of hot-water operation: 03.15 loading with `22` `40`, else standby; 12.00 loading except with `21` `02`.

So of the 25 hypotheses, 19 have every bit or value confirmed in the tool; h033 and h046 one bit of three; h031, h032, h044 and h045 none.

## Seen without a prediction

One step put values in other bytes; the reading below was made afterwards, from **one value each**:

| RAM | Set | Shown | Reading |
|---|---|---|---|
| `65` | 25 | error 25 | error number |
| `6e`, `6f` | `34`, `12` | flow setpoint 52, hot-water setpoint 18 | whole degrees |
| `6a` | 26 | hot water (I34) 26 | whole degrees |
| `61` | 21 | ionisation, actual 21 | raw |
| `70`, `71` | `78`, `05` | fan speed, set 3600, actual 150 | times 30 |
| `62`, `63` | 22, 23 | gas signal 1131.0, 03.15 only | high byte first, divided by 5 |
| `77` or `74` | 28, 27 | fan PWM 11 % | per 255; the two are not told apart |

## Not verified

- No real automat gave these bytes beside its own display. The bits need a boiler heating, making hot water and at rest.
- The table above needs a second value before it backs a hypothesis.

## Date

2026-12-24.
