# Register 13 of the room units: the flow temperature of the boiler, as the unit holds it

## What

| Message | Request | Coding | Second path to |
|---|---|---|---|
| `BoilerSupplyTemp` of `fs1`, `fs2`, `fs3` | `50 22`, `28 0d 00` | `SIN`, tenths of a degree, low byte first; `00 80` is no value | the flow temperature in the status the boiler broadcasts: `ga315/Status`, `supplytemp` |

Read only, level `service`. The vendor's tool lists the register for the room unit, at `35` and `f5`, as the flow temperature of the heat source, signed, factor 0.1
([catalogue](vendor-tool-window-catalogue.toml), window of the unit). The same register of the system manager is another value (`DeCoupleTemp`).

## How it was established

**A unit WCM-FS 96.22 at `35`, third-party data** by BoomWizardry, no system manager, a WTC 25-A with software 03.15
([aghulas/weishaupt-ebus#21](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8145995038), readings of 2026-12-27, posted the day after). Each raw answer was followed by the last status of the
boiler ebusd had received (`find -v -c ga315 Status`). Answers without the length byte `02`:

| Day | Request | Answer | Decoded | `Status` `supplytemp` |
|---|---|---|---|---|
| 2026-12-27 | `28 0d 00` | `4a 01` | 33.0 | 33.0 |
| 2026-12-27 | `28 0d 00` | `40 01` | 32.0 | 32.0 |
| 2026-12-27 | `28 0d 00` | `44 02` | 58.0 | 58.0 |
| 2026-12-27 | `28 0d 00` | `ae 01` | 43.0 | 43.0 |

Beside the last one, `AutomatSupplyTemp`, read from the boiler itself, gave 37: the register repeats the broadcast, not the sensor.

**It can lag behind the broadcast.** The owner's first table ([comment](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8131387183), values only, same day) has seven rows. Four are the pairs above; in two others the unit gave 47 and 52
while the status gave 52 and 58, and in the seventh it gave 51 while `AutomatSupplyTemp` gave 46. The moments of the reads are not given.

**Other units without a system manager**, both on a WTC-A 03.15:

- A WCM-FS 96.33 answered `dc 00`, 22.0, at `35` and at `75`; the broadcast had 22.0. One moment, read with `09 02` ([record](wtc25a-sw0315-third-party-reads.md), "Registers of the room unit 96.33").
- On a WTC 15-A the register was within 1 K of the broadcast in the five rows with the burner on. With the burner off it differed in all three rows that have both: 43 against 49, 43 against 46, 55 against 28.
  The register was polled about every 45 s and the value is the last one read before the broadcast; that does not explain the last row ([record](wtc15a-sw0315-third-party-data.md)).

**Units behind a system manager answer no value.** WCM-FS 27.26, the test installation: `00 80` at `35`, with `50 22` in a request for four registers (2026-11-19, [survey](register-survey/README.md)) and again on 2026-12-16
([record](raw-probe-2026-12-16.md)); `00 80` twice at `f5`, with `09 02` ([record](ebusd-test-session-2026-12-18.md)).

## Definitions

- `BoilerSupplyTemp` of `fs1` to `fs3` at the level `service`, an alternate path ([hypotheses.md](../docs/reference/hypotheses.md), "Alternate paths").
- **The twin is in another circuit and depends on the boiler.** An entry names one message, so it names the one the register was compared with, `ga315/Status`. With another boiler that circuit is not loaded; the status of
  that boiler would then be the twin, which nobody has compared.
- **Which units.** `fs1`: raw answers. `fs2`: a value at `75`, one moment, by the other read service. `fs3`: a unit at `f5` answers the register, with no value so far, and the vendor's tool asks it there under the same name; it gets the message like the two others.
  Not in `fs4` to `fs8`: no room unit was read there.

## Not verified

- A value at `f5`, and at `75` with the request of the message.
- Another boiler than a WTC-A 03.15; a unit 27.26 or 27.30 without a manager. Whether the manager or the software makes a unit answer no value.
- A temperature below zero, and `18 fc`, -100.0, which the vendor's tool treats as a special value.
- How long the register lags, and whether a lag explains the three rows of the WTC 15-A with the burner off.

## Date

2026-12-27, posted 2026-12-28; the units behind a manager 2026-11-19 to 2026-12-18.
