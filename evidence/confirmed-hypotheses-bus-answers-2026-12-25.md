# Confirmed hypotheses whose proof is the vendor tool's screen: was the register answered on a bus, at the same address?

## What

The vendor's tool shows and writes values even where a device answered nothing: fields filled with values of its own, and a field that showed
"Radiator 75 °C" while the register held no value ([large installations](large-installations-simulated-2026-12-25.md), steps 40 and 41). So every confirmed
hypothesis that rests on its screen was checked again against the rule of [hypotheses.md](../docs/reference/hypotheses.md): the device itself must have answered
the register, at the address of the message. This record gives the result, 2026-12-25. Nothing was read from a bus for it.

## Result

**Holds** at these addresses. "Answered" is the raw answer of a real device, from the register survey of 2026-11-19 (passes 1 and 2) unless another record is named.

| Hypothesis | Message | Register | Circuits | Answered |
|---|---|---|---|---|
| h001 | `OperatingMode` | 274 | `ka` | `15`: `0b 00` |
| h003 | `InputH1Function` | 2651 | `fs1`, `fs2`, `fs3` | `35`, `75`, `f5`: `00 00` |
| h004 | `WTCDelay` | 1556 | `fs1`, `fs2`, `fs3` | `35`, `75`, `f5`: `00 00` |
| h005 | `ScreedDryingFunction` | 282 | `fs1`, `fs2`, `fs3` | `35`, `75`, `f5`: `00 00` |
| h014 | `SolarSetpointReduction` | 129 | `em2`, `em3` | `51`, `52`: `00 00` |
| h015 | `RoomInfluenceP` | 271 | `em2`, `em3` | `51`, `52`: `05 00` |
| h016 | `Adaptation` | 277 | `em2`, `em3` | `51`, `52`: `00 00` |
| h017 | `OutsideSensorCorrection` | 3103 | `em2`, `em3` | `51`, `52`: `00 00` |
| h018 | `PumpSpeedVariant` | 3105 | `em2`, `em3` | `51`, `52`: `00 00` ([2026-12-19](ebusd-test-session-2026-12-19.md)) |
| h030 | `ManufacturerSettings1`, `2` | EEPROM `0x02` to `0x17` | `bc1`, `bc2` | `08`, `18`: 22 bytes ([2026-12-18](ebusd-test-session-2026-12-18.md)) |
| h423 | `DHWSwitchDiff` | 320 | `fs1`, `fs2`, `fs3`, `em2`, `em3` | `35`, `75`, `f5`, `51`, `52`: `e2 ff` |
| h424 | `FrostProtectionTemp` | 2560 | `em2`, `em3` | `51`, `52`: `32 00` |
| h425 | `PumpSpeedMax` | 303 | `em2`, `em3` | `51`, `52`: `64 00` |
| h426 | `PumpSpeedMin` | 304 | `em2`, `em3` | `51`, `52`: `32 00` |
| h427 | `MaxDHWChargingTime` | 384 | `em2`, `em3` | `51`, `52`: `00 00` |
| h430 | `InputH1Function` | 2661 | `em2`, `em3` | `51`, `52`: `00 00` |
| h431 | `ScreedDryingDay` | 2578 | `em2`, `em3` | `51`, `52`: `00 00` |
| h434 | `LegionellaStartTime` | 65012 | `fs1`, `fs2`, `fs3` | `35`, `75`, `f5`: `58 00` |
| h495 | `LegionellaSolar` | 5105 | `fs1`, `fs2`, `fs3` | `35`, `75`, `f5`: `00 00` |
| h496 | `CircWithLegionella` | 5107 | `fs1`, `fs2`, `fs3` | `35`, `75`, `f5`: `00 00` |
| h497 | `LegionellaSolar` | 5105 | `ka` | `15`: `00 00` |

Many answers were part of a request for several registers, and most are 0 or a factory value: they show that the device holds the register, not that the scale was
seen on a second value. The scale rests on the tool.

**Refuted, but published with the coding the tool gave**: h002 (`RoomThermostatFunction`, 2588) was answered at `51` and `52` (`0a 00`), h024 (`SwitchOnAdvance`, 2418) at
`35` and `75` (`14 00`) and compared with the display. Both stand.

**No longer holds: taken back to a hypothesis** at the addresses where no device has answered. The requests do not change.

| Message | Was | Circuits taken back | Now |
|---|---|---|---|
| `DHWSwitchDiff` | h423 | `fs4` to `fs8` | h541 |
| `LegionellaStartTime` | h434 | `fs4` to `fs8` | h542 |
| `LegionellaSolar` | h495 | `fs4` to `fs8` | h543 |
| `CircWithLegionella` | h496 | `fs4` to `fs8` | h544 |
| `ManufacturerSettings1` | h030 | `bc3`, `bc4`, `bc5` | h545 |
| `ManufacturerSettings2` | h030 | `bc3`, `bc4`, `bc5` | h546 |

**Not concerned**, their proof is not the tool's screen: h011, h013, h023 and h025 (recorded states and displays), h420 (display), h436 to h438 (an owner's reads),
h442 (energy counters).

## What 4.6.0 has published

Of the messages taken back, 4.6.0 holds as public reads: `fs4/DHWSwitchDiff`, `fs4/LegionellaStartTime`, and `ManufacturerSettings1` and `2` of `bc3` and `bc4`. The
rest (`fs5` to `fs8`, `bc5`, h495 to h497) was never published. No write is concerned.

Of the messages that hold, 4.6.0 has all but h495 to h497.

## Not verified

- The other reads of `fs4` to `fs8` and of `bc3` to `bc5` have not been answered there either. They rest on the same device read at another address
  ([larger-cascades.md](larger-cascades.md)), not on the tool's screen, and were not part of this check.
- Settings confirmed from the tool without ever having been a hypothesis (the stored settings of the WTC-A in 4.6.0) were not part of it. Their records say which requests
  no boiler has answered.

## Date

2026-12-25.
