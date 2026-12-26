# WTC-A: warning and fault codes of the gas automats from version 3.0 (code list `wtc-a-faults`)

## What

The automats of the WTC-A boilers use the same numbers as the WTC-GB, 11 to 89, but several mean something else. This record is the
source (rule 3) of the code list `wtc-a-faults` of the metadata (`metadata/weishaupt.toml` of the configuration fork, scheme `wtc-a`).
The list is used on:

| Circuits | Messages | Field |
|---|---|---|
| `ga315`, `ga12`, each also `_2` to `_5` | `AutomatFaultCode` | `faultcode` |
| the same | `FaultHistoryEntry1`, `FaultHistoryEntry2`, `FaultHistoryEntry3`, `FaultHistoryEntry4`, `FaultHistoryEntry5`, `FaultHistoryEntry6` | `number` |
| `em1`, `fs1` to `fs3` (`ErrorCode`), `ka`, `fs1` to `fs3` (`ErrorStatus`), when a WTC-A is installed | see [vendor-codes.md](vendor-codes.md), "The list by type of boiler" | `value` |

The messages of the first two rows are hypotheses (h447, h453, h500 to h511) and stay so: **no fault number has been read on the bus
from a WTC-A**. The list gives the meaning of a number, not a proof that the byte holds it. The circuit `ga306` has no message with a
fault number. The CSV does not change.

## Sources

French editions, read through the vendor's partner portal (read only), 2026-12-25 and 26. The page of the PDF is the printed page.

| Mark | Document | Boilers | Pages |
|---|---|---|---|
| A | 83053005, 1/2005 | WTC 15-A to 32-A | 55–58 |
| K | 83247504, 1/2013-09 | WTC 15-A and 25-A compact | 94–98 |
| S | 83296204, 1/2015-03 | WTC 15-A-S and 25-A-S | 84–88 |
| C | 83241804, 1/2005 | WTC 15-A and 25-A, version K | 68–71 |
| L | 83240704, 1/2020-08 | WTC 45-A and 60-A | 84–88 |
| – | 83172004, 1/2006 p. 4, 1/2012 p. 4, 1/2014-10 p. 7 | WTC 15-A to 32-A, other automat version | the codes that moved |
| – | 83172104, 1/2012 p. 2 | WTC 45-A and 60-A, automat from 12.0 | the codes that moved |

Looked at as rendered pages, not only as text: the three editions of 83172004 (the tables that moved), 83172104 p. 2, A p. 56, K p. 96, S p. 86,
C p. 69, L p. 86.

## The codes

The numbers under a mark are pages. "Label": `gas` or `oil`, taken word for word from `wtc-gb-faults` or `wtc-ob-faults`; `new`, our own words.

| Number | Codes | A | K | S | C | L | Meaning (our words) | Label |
|---|---|---|---|---|---|---|---|---|
| 11 | F11 | 55 | 96 | 86 | 68 | 86 | boiler sensor (A, C), flow sensor (K, S), safety limiter sensor (L) | new |
| 12 | W12 | 55 | 94 | 84 | 68 | 84 | as 11, at 95 °C | new |
| 13 | F13 | 55 | 96 | 86 | 68 | 86 | 120 °C (A, C); the limit of parameter 33 (K, S, L) | oil |
| 14 | W14 | 55 | 94 | 84 | 68 | 84 | gradient of the flow temperature | new |
| 15 | W15, F15 | 55 | 94, 96 | 84, 86 | 68 | 84, 86 | boiler (A, C), flow (K, S) or safety sensor (L) against flue gas; F after 10 warnings (A), 30 (the others) | new |
| 16 | W16 | 55 | 94 | 84 | 68 | 84 | 115 °C (A, C); 5 K under parameter 33 (K, S, L) | gas |
| 18 | W18 | – | – | – | – | 84 | safety limiter sensor against flow sensor | gas |
| 21 | F21 | 55 | 96 | 86 | 68 | 86 | no flame formed at the start | gas |
| 22 | W22 | 55 | 94 | 84 | 68 | 84 | flame lost while running | gas |
| 23 | F23 | 55 | 96 | 86 | 68 | 86 | flame signal where there is no flame | gas |
| 24 | F24 | 55 | 96 | 86 | 69 | 86 | A, C: the floor-heating thermostat at input H2; K, S, L: H2 closed, set to lock the burner | gas |
| 30 | F30 | 56 | 96 | 86 | 69 | 86 | boiler or flow sensor; **L: safety limiter sensor** | new |
| 31 | F31 | 56 | 96 | 86 | 69 | 86 | flue gas sensor | gas |
| 33 | W33 | 56 | 94 | 84 | 69 | 84 | outside sensor (B1) | gas |
| 34 | W34 | 56 | 94 | 84 | 69 | 84 | hot-water sensor (B3) | oil |
| 35 | F35 | 56 | 96 | – | 69 | 86 | hot-water draw-off sensor B12 (K, C); **L: flow sensor**; A prints another code, see the notes | new |
| 36 | W36 | – | – | – | – | 84 | water pressure of the installation; or the thermostat of the heat exchanger | gas |
| 37 | W37 | – | – | – | – | – | hot-water flow meter, version C; addendum 83172004 only | new |
| 38 | F38 | 56 | 96 | 86 | 69 | 86 | B10: buffer (A, L), hot water (K, S, C) | new |
| 39 | F39 | 56 | 96 | 86 | 69 | 87 | B11: buffer (A, C), hydraulic separator (K, S), both (L) | oil |
| 41 | F41 | 56 | 96 | 86 | 69 | 87 | leak check (A, C), relay check of the gas valves (K, S, L) | new |
| 42 | W42 | 56 | 94 | 84 | 69 | 85 | no PWM signal for the pump | oil |
| 43 | F43 | 56 | 96 | 86 | 69 | 87 | fan speed not reached | gas |
| 44 | F44 | 56 | 97 | 86 | 69 | 87 | fan does not come to rest | gas |
| 51 | F51 | 56 | 97 | 87 | 69 | 87 | configuration data of the boiler | gas |
| 52 | F52 | 56 | 97 | 87 | 69 | 87 | burner data | gas |
| 53 | F53 | 56 | 97 | 87 | 69 | 87 | supply voltage; or fuse F2 (all; L: WTC 45 only) | gas |
| 54 | F54 | 56 | 97 | 87 | 69 | 87 | electronics | gas |
| 55 | F55 | 56 | 97 | 87 | 69 | 87 | mains frequency under 45 or over 55 Hz (A, C) | new |
| 56 | F56 | 56 | 97 | 87 | 69 | 87 | measurement of the ionisation current | new |
| 61 | F61 | 57 | 97 | 87 | 70 | 87 | ionisation signal far from its setpoint | new |
| 62 | F62 | 57 | 98 | 88 | 70 | 88 | control signal of the gas valve; L also the fan | new |
| 64 | F64 | 57 | 98 | 88 | 70 | 88 | calibration value outside the limits | new |
| 65 | F65 | 57 | 98 | 88 | 70 | 88 | calibration value far from the one before | new |
| 66 | F66 | 57 | 98 | 88 | 70 | 88 | calibration not done | new |
| 67 | F67 | 57 | 98 | 88 | 70 | 88 | calibration value not stored correctly | new |
| 80 | W80 | – | 94 | 84 | 71 | 85 | the system manager | gas |
| 81 | W81 | 58 | 94 | 84 | 71 | 85 | room unit 1 | oil |
| 82 | W82 | 58 | 94 | 84 | 71 | 85 | module or room unit 2 | oil |
| 83 | W83 | 58 | 95 | 85 | 71 | 85 | module or room unit 3 | oil |
| 84 | W84 | 58 | 95 | 85 | 71 | 85 | module or room unit 4 | oil |
| 85 | W85 | 58 | 95 | 85 | 71 | 85 | module or room unit 5 | oil |
| 86 | W86 | 58 | 95 | 85 | 71 | 85 | module or room unit 6 | oil |
| 87 | W87 | 58 | 95 | 85 | 71 | 85 | module or room unit 7 | oil |
| 88 | W88 | 58 | 95 | 85 | 71 | 85 | module or room unit 8; or no remote setpoint signal (K, S, L; C in a note) | new |

45 numbers, 46 codes (20 W, 26 F); 15 is both. None is in `wcm-faults` (130–202).

Notes:

- **Models.** The software 12.00 (`ga12`) also runs in the WTC 45-A and 60-A, where 30 is the safety limiter sensor and 35 the flow
  sensor, as on the WTC-GB. The labels of 30 and 35 name both cases; those of 11, 12, 15, 38, 39, 41 and 88 are worded to hold for every model.
- **W35 and W37.** A prints 35 as the warning of the flow meter, although its other sensor codes (30, 31, 33, 34) are the new ones. All three
  editions of the addendum give the flow meter 37 from the new generation on, so the list follows the addendum.
- **The list of an owner.** The owner of a boiler with automat 03.15 posted the codes of his manual, in German, on a public forum (2026-12-25,
  [post 25](https://community.simon42.com/t/81667/25)): 35 numbers,
  each with the meaning given here, W37 (flow sensor of the hot water) among them; 35 and 36 are not in it, and 15 stands as W15 only.
- **Letters.** 83172104 prints 30 as a warning and 88 as a fault; L, the later document, prints F30 and W88, which the list follows.
- **Two causes behind one number.** W36 is also the thermostat of the heat exchanger, F53 also the fuse F2.

## The numbering before version 3.0

Versions 1.0 to 2.1 number the sensors otherwise (83172004, "old" table, the same in 83053005 1/2001 p. 39 and 2/2002 p. 48): F31 boiler sensor,
F32 flue gas sensor, W33 hot-water sensor, W34 outside sensor, W35 flow meter. The WTC 45-A and 60-A in 83172104: 31 flow, 32 flue gas, 33 hot
water, 34 outside, 35 safety limiter sensor. There is no list for such an automat: on one, `wtc-a-faults` would be wrong
for 31, 33, 34 and 35. From 4.8.0 one file matches one, `08.w.ga216.SW0216` ([record](wtc15a-sw0216-forum-reads.md)): its device has the type `gas_boiler_a_early`, no key of
`boiler_code_lists`, so a client shows the bare number.

The range 3.0 to 12.0 is printed for the WTC 15-A to 32-A only (1/2014-10 p. 7). That it covers 03.06, 03.15 and 04.10 follows from the range; no
manual names these versions.

## Left out

- 32: old generation only.
- 63: 83053005 1/2001 p. 40 only, no later manual.
- 68: 83053005 1/2001 p. 40 and 2/2002 p. 49 only.
- 89: in no WTC-A manual read. The missing remote setpoint is 88 here.

## Against the list of the WTC-GB

- **Another meaning**: 15 (there flow against return), 30 and 35 (on the 15-A to 32-A), 37 (return sensor), 38 (flue gas pressure switch), 55 (reset too often),
  39 (separator only, and a warning).
- **Another letter, same meaning**: 24 (W on the WTC-GB), 36 (F on the WTC-GB); 18 (W only) and 21 (F only), where the WTC-GB has both letters.
- **Not in it**: 13, 42, 56, 61, 62, 64, 65, 66, 67.
- **Only in it**: 32, 45 to 49, 57, 89.

Every number of the fault counters of the WTC-A (`FaultCounters1` to `7`, 31 numbers) is in this list; 37, 54 to 56, 67 and 80 to 88 have no counter.
The counters carry no list.

## Open

- A fault number read from a WTC-A in one of these fields, beside its panel. The status broadcast of a 03.15 has carried 33 in its phase with the outside
  sensor unplugged ([broadcast-kastatus.md](broadcast-kastatus.md), "A fault number in the phase of a WTC-A").
- Whether the system manager, a module or a room unit passes the number of a WTC-A or a WTC-OB on unchanged. It is inferred from the WTC-GB, whose F36
  was in `ErrorStatus` of `ka`, `fs1`, `fs2` and `fs3` ([outputs-and-faults-history.md](outputs-and-faults-history.md)), and from the manuals.
- Whether bit 7 of `number` in the fault history carries the letter, as on the oil automat. Until it is seen, 15 is shown as W15 / F15.
- The labels, with the names of the list and of the scheme, were accepted by the owner on 2026-12-26 ([terms.md](terms.md)): the wording, not the meaning on a real boiler. The Dutch, Polish and Italian ones rest on no manual.
