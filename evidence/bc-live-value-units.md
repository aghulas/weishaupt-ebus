# bc1, bc2 — units of the ionisation signal and of the fan speeds

## What

Units added to three fields of the boiler automat, on `bc1` and `bc2` (six fields):

| Message | Field | Unit | Codec (unchanged) |
|---|---|---|---|
| `Operation` | `ionisation` | `µA` | UCH, divisor 10 |
| `FanOperation` | `fanspeedset` | `1/s` | UCH |
| `FanOperation` | `fanspeedactual` | `1/s` | UCH |

Only the unit column of the CSV changes: no register, type, divisor, range or value changes, and
a reading decodes to the same number as before. The ionisation unit is on the field of
`Operation` only: the field `Ionisation` of `FaultHistorySlot1` to `6` stores the same signal
(below) but is left without a unit here.

## How it was established

Nothing new was read from the bus for this record: it puts together readings already recorded,
and two pages of the boiler manual (installation manual WTC-GB 210 … 300-A, 83251704, edition
1/2025-01).

### Ionisation signal: µA

- **Display against the bus.** Boiler 1 firing at 63 % load: info value i 32 showed 205 while
  `Operation.ionisation` read 20.5 ([on-site displays](on-site-displays-2026-11-29.md),
  section 1, second video). With the burner off, both read 0 on boiler 2 (third video).
- **Manual.** The info list gives i 32 in µA, with the expected signal at minimum load
  (9 to 16 µA), at maximum load (10 to 20 µA) and the limit value (4 µA) (p. 44; p. 83 also
  gives i 32 in µA).
- **Order of magnitude of every reading.** 12.1 to 12.7 at 25 % load
  ([firing values](boiler-firing-values.md)), 8.3 to 9.5 during a start
  ([live values](bc-live-values.md)), 20.5 at 63 % load, 14 to 20 in the fault-history slots
  ([fault history](bc-fault-history.md)): all inside the ranges of the manual. The vendor service
  tool reads the byte with gain 0.1 (`Z_IONDMUEA`, [service tool log](service-tool-log.md)),
  which is the divisor of the field.

So the field, once divided by 10, is the ionisation current in microamperes; the display shows
it in tenths of µA, without the decimal point.

### Actual fan speed: revolutions per second

- **Display against the bus.** Info value i 23 is six times `fanspeedactual` in four exact pairs
  on boiler 1 (138 with 23, 210 with 35 twice, 348 with 58), and the set speed or the PWM does
  not fit where they differ ([on-site displays](on-site-displays-2026-11-29.md), section 1;
  [vendor codes](vendor-codes.md), "Codes of the display pass").
- **Manual.** i 23 is the fan speed in 1/min × 10 (p. 44). Six times the bus value in units of
  10 1/min is sixty times the bus value in 1/min: the bus value is in 1/s (23 → 1 380 1/min,
  58 → 3 480 1/min).
- **Range.** The technical data give the fan speed of the WTC-GB 250 as 1 260 to 5 520 1/min
  (p. 19), 21 to 92 1/s; every actual speed read while firing (23 to 58) is inside.

### Set fan speed: revolutions per second, from its actual speed

There is no display or manual figure for the set speed. Its unit rests on the actual speed:

- **Closed loop.** With the burner steady, the set and the actual speed read the same number at
  three different speeds: 23 / 23 (boiler 2 on 2026-11-22, two reads; boiler 1 on 2026-11-29,
  17:18:44), 37 / 37 (boiler 2 on 2026-11-24), 58 / 58 (boiler 1 on 2026-11-29, 18:59:16)
  ([firing values](boiler-firing-values.md), [on-site displays](on-site-displays-2026-11-29.md)).
  Elsewhere they differ by a few units (32 / 35, 34 / 35, 33 / 35), and during ignition the set
  speed leads (40 against 34). A set point that equals its measured value at three different
  speeds is on the same scale as that value.
- **Vendor tool.** The data-logger channel table of the service tool gives the set speed
  (`MODI_NGSOLL`) and the actual speed (`NGIST`) the same type, unsigned byte, and the same gain,
  1 ([service tool log](service-tool-log.md)).

### Spelling of the unit

`1/s`, as the comments of the field and the records already write it, and as the manual writes
its speeds (`1/min`). The Weishaupt files use only symbols (`°C`, `K`, `%`, `h`, `min`, `s`),
which `docs/reference/i18n.md` leaves untranslated; `rps` (English) and `U/sec` (German, the unit of the
older `speed` template of `src/wolf/_templates.tsp`) are words of one language and were not
taken. `µA` is written with the micro sign (U+00B5), as in the records.

## Equipment

Two WTC-GB 250 boiler automats on eBUS (slaves `08` and `18`), software 1104, in cascade under a
WCM-KA 3.0 system manager, as in the records cited.

## Date

2026-12-02 (this record); readings of 2026-11-16 to 2026-11-29.

## Not verified

- The set fan speed against any displayed or documented figure: its unit is inferred from the
  actual speed (closed-loop equality at three speeds) and from the vendor tool's channel table.
- The ionisation unit rests on one exact display pair (205 against 20.5) and the ranges of the
  manual; a second pair, or a pair on boiler 2 with the flame on, was not taken.
- Fan speeds above 58 (high load) against the display.
- Other automat software: the same three addresses on 10.xx shift two of them
  ([firmware tables](automat-firmware-tables.md)); nothing here is checked there.
- The unit of `FaultHistorySlot1`–`6` `Ionisation` is left open on purpose: the slots hold the
  same signal on the same scale, but no slot value was compared with a display.
