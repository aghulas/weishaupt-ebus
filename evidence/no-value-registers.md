# `0x8000` is "no value" in the registers of the manager, the modules and the room units

## What

A system manager, heating module or room unit answers `00 80` (`0x8000`) for a register it does not have, or whose value it does
not hold. ebusd shows that as "no value" (`-`) for the signed type `SIN` only; for the unsigned `UIN` its "no value" is `0xffff`, and `0x8000`
is a number, 32768 or 3276.8, or an error where the definition gives a range. Up to 4.7.0 most of these registers were `UIN`. From 4.7.1 every one of
them without a range is `SIN`; those with a range follow after 4.7.1.

## How it was established

### Three settings of a room unit WCM-FS 96.22 (third-party data)

WTC 25-A (automat 03.15, hardware 0301) with a room unit WCM-FS at `35`, software `9622`. Its owner
read the definitions 4.7.0 and reported the numbers ebusd gave
([aghulas/weishaupt-ebus#21](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8077937984), 2026-12-25), and suggested
himself that `0x8000` stands for an unavailable value.

| Message | Request | Reported with 4.7.0 | Answer | From 4.7.1 |
|---|---|---|---|---|
| `fs1/LegionellaSolar` | `4b f1 13` | 32768 | `00 80` | no value |
| `fs1/CircWithLegionella` | `f3 f3 13` | 32768 | `00 80` | no value |
| `fs1/LegionellaSetpoint` | `3d 87 05` | 3276.8 | `00 80` | no value |

The answers are worked out from the reported numbers, not posted as bytes: 4.7.0 read all three as `UIN` (the last in tenths), where
only `00 80` gives them. None of the three is in the hot-water menus of the unit. The others he reported beside them are ordinary values
and agree with its display: `DHWLegionellaDay` Friday, `LegionellaStartTime` 22:00, `LegionellaCirculationTime` 180 s (03:00 min).

**Why this unit holds no value is open.** Its installation has no solar panels and no circulation loop, but that alone does not explain it: the room units of
the test installation (both 27.26, no solar system either) answered `00 00`, off, to `f1 13` and `f3 13` at `35`, `75` and `f5`
([register survey](register-survey/README.md), 2026-11-19). It may be the software of the unit, 96.22 against 27.26.

### A setting with a range, on the same unit

The same owner read `fs1/SupplyMinTemp` (range 8 to 82 °C) with 4.7.1 and posted the telegram
([comment](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8092770129), 2026-12-26):

```
3135502203812b01 / 020080
ERR: argument value out of valid range in decode
```

The request `81 2b 01` is answered `00 80` again, this time as raw bytes. As `UIN` with a range, ebusd refuses the answer: no wrong number, but an error that does not say that the unit holds no
value. His boiler's own `ga315/SupplyMinTemp` reads 8 °C. With `SIN` ebusd takes `0x8000` as "no value" before it checks the range, and shows `-`.

### The same answer elsewhere, as bytes

| Device | Register | Request | Answer | Source |
|---|---|---|---|---|
| heating module 72.03 at `1c` | 2418, switch-on advance (defined for `fs1` and `fs2`) | `45 72 09` | `00 80` | bus log of a WTC 60, 2026-12-24 ([record](wtc60-sw1200-third-party-log.md)) |
| the same | 2585, `DHWSetpointEnable` (hypothesis) | `be 19 0a` | `00 80` | the same |
| room unit 96.33 at `75` | 5 and 8, normal and setback room temperature | by `09 02` | `00 80` | [record](upstream-issues-third-party-data.md) |
| room units at `35`, `75`, `f5` | 1712, 1713, solar yield (hypotheses) | grouped reads | `00 80` | [register survey](register-survey/README.md), 2026-11-19 |
| room unit at `f5` | 2418, switch-on advance | grouped read | `00 80` | the same |

- **It is the general answer for a missing register**: thousands of rows of the survey hold it, for registers no definition reads.
- **The vendor tool takes it the same way**: it leaves such a field empty or greys it
  ([room unit](vendor-tool-writes-room-unit.md), [the two boxes above](legionella-solar-circulation-2026-12-25.md)).
- **No value found needs the upper half of the range**: among the survey's answers to the registers changed here, none is above `0x8000`.

## Definitions

- **`SIN`**: every two-byte value read from the manager, a module or a room unit by `50 22` or `09 02` without a range, and the
  write line of the same message (`DHWLegionellaDay` and `CircWithLegionella` of `ka`, `HolidayTempLevel`, `ControlVariation`,
  `RoomSetbackTemp`, `GradientCurve`). Compiled, 583 lines change in 17 files, each in the type alone.
- **`SIN` for the settings with a range too, after 4.7.1**: 32 messages of `ka`, the modules, the room units and their hypotheses, read and write lines.
  Ranges, steps, units and factors do not change, and a value outside its range is refused as before.
  Read with ebusd v26.1-weishaupt.3 without a bus, 4.7.1 against the change, for `fs1/SupplyMinTemp`: `00 80` a range error, then `-`; `50 00` 8.0 and `34 03` 82.0 with both;
  4.0, 82.5 and 3276.7 refused by both. `ff ff`, the "no value" of `UIN`, is refused now. Writes of 7.5, 82.5, 90 and -5 are refused by both before anything is sent.
- **`UIN` stays**:
  - `CurrentStartOptimisation`, register 315: it answers `ff ff` for "none" ([record](start-optimisation-and-p32.md)), which `SIN` would show as -1;
  - `ka/ConfigStatus`, a status word whose upper bit may mean something;
  - the memory (`50 00`) and the registers of the boilers. `HeatDemandTemp` of the oil boiler (`b8 02`) was read with the model of the room units and has one of its
    own from 4.7.1, so that it stays as it was: its two answers on record are ordinary values.
- **Writes**: every allowed value has the same bytes in both types (21.5 is `d7 00`, "on" is `01 00`).

## Date

2026-12-25 (report), 2026-12-26 (record).

## Not verified

- `0x8000` has been seen on a temperature, an on/off value, a value list and minutes. For percent, seconds, the versions, the fault
  history and the summer-time days the change rests on the general rule, not on an answer.
- No device has answered `0x8000` to `CurrentStartOptimisation` or `ConfigStatus`. Such an answer would still show 32768.
- `RoomSetbackTemp` and `GradientCurve` have no range in the CSV, as before. Written with `ebusctl` directly, they now take a negative number, where
  they took one above 3276.7 until 4.7.0; the metadata gives the allowed range, which the clients apply.
