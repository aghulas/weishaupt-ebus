# Mixer states, short-cycle lock and other states read during a heating run, 2026-12-25

## What

Reads made on site on 2026-12-25 while boiler 2 was run three times in chimney-sweep operation. They
settle registers 86 and 87 of the heating modules (mixer opening, mixer closing: h019, h020) and
register 323 of the boiler automat (short-cycle lock P34: h421), and add observations on registers
645 and 65019 of the modules (h439, h021), on the heating release of the automat (h027) and on two
counters. The last ones settle nothing.

Installation: two WTC-GB boilers (automat software 1104), one system manager, heating modules at
`51` (`em2`) and `52` (`em3`), both with software 7203.

## How it was established

- The operator started and stopped the chimney-sweep operation and watched the valves and pumps.
- The hypotheses were read through ebusd with the messages' own requests (`50 22`). Its log and the
  published values keep **decoded values only: no raw answer of this day is on record**. No
  fixture is made for the value `on`; the bytes below are those of earlier reads.
- `HcMode` is another telegram, received without asking for registers 86 and 87, so it is a second path
  to the same state; its fields `valveopening` and `valveclosing` are established
  ([em-hcmode.md](em-hcmode.md)).

## Mixer opening and closing (registers 86 and 87)

| State | `HcMode` opening / closing | `em2` 86 / 87 | `em3` 86 / 87 | Seen on site |
|---|---|---|---|---|
| at rest | `em2` off / off 13:19:39, `em3` off / off 13:19:40 | off / off, 13:19:14 and :15 | off / off, published 13:20:22 | — |
| `em3` opens, `em2` not yet | `em3` on / off 13:21:02, `em2` off / off 13:21:21 | off / off, 13:21:05 | on / off, 13:21:06 | — |
| both open | `em3` on / off 13:21:41, `em2` on / off 13:21:57 | on / off, 13:21:42 and :43 | on / off, 13:21:43 | both valves opening |
| both close | `em3` off / on 13:23:39, `em2` off / on 13:23:40 | off / on, 13:23:44 | off / on, 13:23:45 | both valves closing |

The two registers agree with `HcMode` in the four states, on both modules. In the second one `em2`
is the witness: it was still at rest while `em3` opened.

**Limits.** Two modules of one software (7203); no read after the return to rest.

Bytes on record, all at rest (`00 00` = off): `51` and `52` in the register survey of 2026-11-19 (grouped reads
`51 50 22 09 f0 55 00 56 00 57 00 58 00` and `52 50 22 09 28 53 00 56 00 57 00 5e 00`), and again with `09 02` on
[2026-12-18](ebusd-test-session-2026-12-18.md) and [2026-12-19](ebusd-test-session-2026-12-19.md).

## Short-cycle lock P34 (register 323)

| Boiler | Panel | `ShortCycleLock` |
|---|---|---|
| 1 | P34 `----`, 2026-12-23 ([boiler-room-readings-2026-12-23.md](boiler-room-readings-2026-12-23.md)) | 0 |
| 2 | P34 `---`, 2026-12-25 13:25 | 0 |

The boiler manual (document 83251704, p. 47) gives 1 to 15 min, `---` for off, factory setting 5. Both boilers
are therefore set away from the factory value, to off, and both answer 0. Raw answers, register survey of 2026-11-19:

| Boiler | Circuit | Request | Answer | Value |
|---|---|---|---|---|
| 1 | `bc1` | `08 50 22 03 9d 43 01` | `00 00` | 0 |
| 2 | `bc2` | `18 50 22 03 9d 43 01` | `00 00` | 0 |

**Limits.** Only the value "off" was seen. The unit, minutes, is that of the vendor's register list
([wcm-com.md](wcm-com.md)); by the owner's rule of 2026-12-23 the vendor's software is enough for the coding of a
setting once the real device answered that register at that address, which both did.

P38 (`MaxDHWLoad`, h422) is not in the menu of boiler 2 either, as on boiler 1 on 2026-12-23: it cannot be compared on these panels.

## Observations that settle nothing

- **`MixerPumpPWM` (645, h439):** 0 on both modules at 13:28:05 while `MixerPump` was on (same second), `HcMode`
  gave the pump on (13:27:58 and 13:27:59) and the operator saw both pumps turn. `PumpControl` (857) had answered 0, stepped, on both
  modules (register survey of 2026-11-19). The register is therefore not the speed of the pump on such a module. It may be
  the PWM signal of a speed-controlled pump; no such pump was seen, and the hypothesis stays open in that wording.
  A second installation agrees (WTC-OB 18-B H-O, 2026-12-18, third-party data,
  [log](third-party-logs/wtc-ob-18b-bus-log-2026-12-18.log)): the room unit `70` itself writes this register at module `51`, `70 51 09 03 04 85 02 00 00`,
  424 times, always 0. For 422 of them the `HcMode` answers before and after both give the pump on (all 437 in the log do). Its
  `PumpControl` is not on record. A write between two devices seen passing: not one to send.
- **`VoltageOutputState` (65019, h021):** automatic off on both modules at 13:28:05 and :06 with the circuit pumps on. It is not the output of
  this pump. Which output it is stays open.
- **`AutomatHeatingRelease` (h027):** off at rest, on at 13:28:06 during the chimney-sweep operation of boiler 2. It fits the claim; one read, nothing on the
  panel to compare, stays open.
- **`EventCounters`:** `poweroncount` of boiler 2 went from 229 (12:52:07) to 230 (13:14:33) for one known power cut
  between them. `resetcount` stayed at 1288 on boiler 2 and 1491 on boiler 1 after one and two presses of the reset button
  without a fault. Whether it counts only the resets that clear a fault is not known.

## Date

Reads and displays of 2026-12-25, 12:40 to 13:32; written the same day.
