# WW-Push on a room unit WCM-FS without a system manager: what the bus shows

Third-party data, [aghulas/ha-weishaupt#1](https://github.com/aghulas/ha-weishaupt/issues/1), three comments by BoomWizardry of 2026-12-26
([captures](https://github.com/aghulas/ha-weishaupt/issues/1#issuecomment-8082370328),
[registers](https://github.com/aghulas/ha-weishaupt/issues/1#issuecomment-8082659356),
[two registers and a third push](https://github.com/aghulas/ha-weishaupt/issues/1#issuecomment-8094361760)), recorded with the reporter's consent. Nothing was read by this project.
The two logs of the first comment have not been opened: what is said of the first two pushes rests on the text of the comments. The two logs of the third push were read, and the section
"Registers 3 and 2575" rests on their bytes.

## What

WW-Push is the key of the room unit that heats the hot water once outside its programme. The manuals, as read in
[vendor-documentation.md](../docs/reference/vendor-documentation.md), section 10: offered while the hot water runs in reduced mode, it starts one load up to the normal setpoint and runs the
circulation pump (user manual 83277704, p. 10); the run time of the pump is P609, 30 s to 20 min, factory 3 min (83277504, p. 94).

| Message | Request or telegram | What this record shows |
|---|---|---|
| `fs1/PowerDemand`, second byte (`Ukn2`) | `30` → `f1`, `05 07`, passive | `04` during the circulation run of a push, `03` before and after |
| `fs1/PowerDemand`, eighth byte (`DHWSetTemp`) | the same | the unit's hot-water setpoint in force, raised for the whole push |
| `fs1/LegionellaCirculationTime` | `50 22`, `29 b1 09` | P609 in seconds, by a second value; it times the circulation run of a push too |
| `fs1/DHWSetValue`, register 3 | `50 22`, `e4 03 00` | the setpoint in force, the same as the eighth byte |
| `fs1/CirculationRequest`, register 2575 | `50 22`, `9a 0f 0a` | the same as the second byte |
| `fs1/DHWSetpointEnable` (hypothesis) | `50 22`, `be 19 0a` | answers 2: refutes h432, which took it for off / on |

## How it was established

Two passive captures of the whole bus while the owner pressed the key on the unit, hot water in its reduced period: normal setpoint 50 °C, reduced 40 °C.
Between the two only P609 was changed on the unit. The telegram comes about every 20 s.

| Phase | Telegram, nine data bytes | Second byte | Requested flow | Hot-water setpoint |
|---|---|---|---|---|
| before the key | `bb 03 1b 03 00 80 ff 50 ff` | 3 | 49.69 | 40.0 |
| after the key | `bb 04 1b 03 00 80 ff 64 ff` | 4 | 49.69 | 50.0 |
| circulation run over | `bb 03 1b 03 00 80 ff 64 ff` | 3 | 49.69 | 50.0 |
| push over | `bb 03 1b 03 00 80 ff 50 ff` | 3 | 49.69 | 40.0 |

| | First capture | Second capture |
|---|---|---|
| P609 on the unit | 3:00 min | 5:00 min |
| `LegionellaCirculationTime` | 180 | 300 |
| key pressed, about | 02:15:00 | 02:43:09 |
| first `04` | 02:15:23 | 02:43:24 |
| first `03` again | 02:18:23, after 180 s | 02:48:23, after 299 s |
| setpoint back at 40.0 | 02:30:03, after 880 s | 02:58:04, after 880 s |

P609 was then set back to 3:00 min, and the register read 180 again. The register values are given decoded, not as bytes.

Around the key press and at the end of the run, no other telegram of the unit was seen that would carry the push, neither `50 23` nor `09 03`.

Registers of the unit compared before and during a push, by the same owner: `DHWSetpointEnable` answers `02 00`, 2, in both states. `DHWCircuit`, `Presence`,
`ReducedOperation`, `DHWLoadingPriority` and the two stored hot-water setpoints do not change either.

## Registers 3 and 2575, through a third push

The same owner read six registers every 30 s, 90 rounds from 13:46 CET on 2026-12-26, beside a passive capture of the bus. The hot-water programme went from the normal period (50 °C) to the reduced
one (40 °C) shortly after 14:00; the key was pressed at about 14:04:30. Each row: the first telegram `30` → `f1`, `05 07`, seen with these values, and the first read of the registers after it, register 2575 3 s after register 3.
The first row is the start of the capture: there the read came 8 s before the telegram.
Answers as ebusd prints them: the length `02`, then the low and the high byte.

| Telegram | Second byte | Eighth byte | Register 3 read at | Register 3 | Register 2575 | Phase |
|---|---|---|---|---|---|---|
| 13:46:25 | `03` | `64`, 50.0 | 13:46:17 | `02 f4 01`, 50.0 | `02 03 00`, 3 | normal period |
| 14:01:04 | `03` | `50`, 40.0 | 14:01:17 | `02 90 01`, 40.0 | `02 03 00`, 3 | reduced period |
| 14:04:44 | `04` | `64`, 50.0 | 14:04:47 | `02 f4 01`, 50.0 | `02 04 00`, 4 | push, circulation run |
| 14:07:43 | `03` | `64`, 50.0 | 14:07:47 | `02 f4 01`, 50.0 | `02 03 00`, 3 | push, circulation over |
| 14:19:04 | `03` | `50`, 40.0 | 14:19:17 | `02 90 01`, 40.0 | `02 03 00`, 3 | push over |

The four answers with their requests, without the length byte:

| Message | Request | Answer | Value |
|---|---|---|---|
| `DHWSetValue` | `e4 03 00` | `f4 01` | 50.0 °C |
| `DHWSetValue` | `e4 03 00` | `90 01` | 40.0 °C |
| `CirculationRequest` | `9a 0f 0a` | `03 00` | 3, no request |
| `CirculationRequest` | `9a 0f 0a` | `04 00` | 4, circulation requested |

- **Register 3 is the hot-water setpoint in force, register 2575 the second byte of the telegram**: both had followed every change at the next read, 3 to 14 s after the telegram. The second byte is a register of its own, one that can be asked for.
- The system manager has register 3 with the same meaning ([ka-reads.md](ka-reads.md)). It answered 3 to 2575 the one time it was asked: no message for it.
  On 2026-12-27 both changed there: 2575 between 3 and 5, register 3 from 8.0 to 60.0 at the start of a legionella charge ([record](hot-water-start-2026-12-27.md)); no push was tried.
- **Not every unit holds them.** This one, 96.22, handles the hot water itself and gave values. Our unit 27.26 at `35`, behind a system manager, answered `0x8000`, no value, to both
  ([register survey](register-survey/README.md)). The two differ in role and in software: which of them decides is not known.
- P609 was 180 s: `04` stood for 179 s, the raised setpoint for 860 s.
- The four others: 2574 (`c6 0e 0a`) answered `bb 00` throughout, the first byte of the telegram, which never changed either; 2577 (`e6 11 0a`), 100 (`68 64 00`) and 83 (`2c 53 00`) had no value.
  None is defined.

## A push with a cold tank, 2026-12-27

A fourth push of the same owner, in the raw log of [wtc25a-sw0315-hot-water-cycle-2026-12-27.md](wtc25a-sw0315-hot-water-cycle-2026-12-27.md). The unit was in its reduced period; the tank stood at 48 °C and was
then drawn down, so that the boiler had to heat. Each telegram `30` → `f1`, `05 07`, that differs from the one before:

| CET | Data bytes | Second byte | Hot-water setpoint |
|---|---|---|---|
| 15:27:04 | `bb 04 20 03 00 80 ff 64 ff` | `04` | 50.0 |
| 15:30:03 | `bb 03 20 03 00 80 ff 64 ff` | `03` | 50.0 |
| 16:00:04 | `bb 04 20 03 00 80 ff 50 ff` | `04` | 40.0 |
| 16:03:03 | `bb 03 20 03 00 80 ff 50 ff` | `03` | 40.0 |

- **The push outlasts its 15 minutes when the boiler has to heat**: the setpoint stayed at 50 for 33 min, until about half a minute after the boiler's status left hot water. The burner had heated the tank from 36 to 50 °C.
- `04` came a second time at the end, for 3 min, with the setpoint already reduced: the same circulation run as after a legionella charge of the WCM-FB 96.34 (table below). It was not seen after the three pushes without heating.

## Established

- **The second byte is `04` for the time of P609** at the start of a push: two values of P609, two durations. With one telegram every 20 s, 299 s and 300 s are the same.
  The manual says the same of P609 and the push (83277504, p. 94).
- **The setpoint in the telegram is the one in force**, not a stored one: it follows the push while the stored setpoints stay. Its 880 s do not depend on P609.
- **Register 2481 at `35` is P609**, in seconds: until now one value, 180, equal to the factory setting ([survey-reads.md](survey-reads.md)), now also 300.

## Inferred

- **`04` is a request for circulation, not a sign of the push.** It is the same code as during the circulation programme and after a legionella charge (table below), so a client cannot tell a push
  by this byte alone. The setpoint above the reduced value does not tell it alone either: the normal period of the programme gives the same.
- **The push lasts 15 minutes when nothing has to be heated.** From the key to the setpoint's return: about 903 s and 895 s. The key times are approximate and the telegram adds up to 20 s.
- **P609 also times the circulation started by the input H1 of the heating module.** This rests on the reporter's citation of the unit's installation manual (6.5.42) alone: we have
  not checked this case on the page, and it is not on the bus here.

## Open

- **What starts the push from the bus.** No register or telegram is known for it, and nothing here was written. The remaining time is not known either.
- **Registers 3 and 2575 at another unit** that handles the hot water, and at `75` or `f5`: one unit at `35` was read.
- **Register 2574**: the first byte of the telegram would be the guess; it has to be seen to change.
- **With a cold tank**: one push (above) ended with the hot-water state of the boiler, after 33 min. Whether the unit follows the boiler or the tank is not known.
- **What 2585 means.** 2 on this unit, 0 on three units 27.26 behind a system manager, no value on a heating module 72.03. The only source of its name is a caption without
  a type or values ([wcm-com.md](wcm-com.md)). It is not a flag of the push. The new hypothesis h553 expects 0 behind a manager and another number on a unit that handles the hot
  water; a unit 27.26 without a manager would tell the software apart from the role: there is one on a WTC-OB 20-A (below), not asked for it yet.
- **Other units.** One unit, software 96.22, three pushes; one telegram of a push on software 27.26 (section below). That a circulation pump runs: none is fitted on the first; the owner
  of the second uses the push for it.

## The second byte on record elsewhere

| Sender | Values | Meaning established | Record |
|---|---|---|---|
| system manager, to the boilers | `05` / `06` | heating of its direct circuit off / on | [outputs-and-faults-history.md](outputs-and-faults-history.md) |
| system manager, to the boilers | `03` / `04` | circulation of the legionella protection off / on, 599 or 600 s, its own setting 583 being 600 s | the same |
| WCM-FB 96.34, no manager | `03` / `04` | circulation request off / on: daily programme, and 180 s after each legionella charge | [wtc15a-sw0306-third-party-reads.md](wtc15a-sw0306-third-party-reads.md), 3c |
| WCM-FS 96.22, no manager | `03` / `04` | the same request, for P609 at the start of a push | this one |
| WCM-FS 27.26 on a WTC-OB 20-A, no manager | `04` | after the push key, repeated: the request again, on another software | below |
| unit at `70`, no manager | `03`, then `04` | seen to change once, cause not known | [wtc60-sw1200-third-party-log.md](wtc60-sw1200-third-party-log.md) |
| unit at `70`, WCM-FS 96.33 on a WTC 25-A, no manager | `03` | one telegram, hot-water setpoint 50.0 beside it | [wtc25a-sw0315-third-party-reads.md](wtc25a-sw0315-third-party-reads.md), section 13 |
| units at `30` and `70` on a WTC-OB 18-B, no manager | `03` | 896 telegrams in one log, never `04` | [log](third-party-logs/wtc-ob-18b-bus-log-2026-12-18.log); the installation: [report-issue-9.md](report-issue-9.md) |
| unit at `30` on a WTC 45-A without a hot-water tank, no manager | `ff` | nothing sent, the eighth byte `ff` too, 574 telegrams | [wtc45a-third-party-data.md](wtc45a-third-party-data.md) |
| room unit at `f0` and heating module at `17` on a WTC 60, no manager; the unit at `70` sends the hot-water setpoint | `ff` | nothing sent, the eighth byte `ff` too | [wtc60-sw1200-third-party-log.md](wtc60-sw1200-third-party-log.md) |
| room units behind a system manager | `ff` | nothing sent, the eighth byte `ff` too | [heat-demand.md](heat-demand.md) |

On these buses without a manager, only a unit that handles the hot water fills the two bytes.

**A push on a unit 27.26** (added 2026-12-27; third-party, [`aghulas/ha-weishaupt#1`](https://github.com/aghulas/ha-weishaupt/issues/1)). A WTC-OB 20-A with one WCM-FS 27.26 at `35`, no manager, and a
circulation pump on the boiler's output VA. After the key the unit sends this from time to time:

| Posted | Telegram | Data bytes | Decoded |
|---|---|---|---|
| 2026-11-08 | `30` → `f1`, `05 07` | `bb 04 c0 03 00 80 ff 64 ff` | heat demand, 60.0, second byte `04`, hot-water setpoint 50.0 |

- The push works there, its owner writes, and serves the circulation pump; a start command from ebusd is undone by the unit's next telegram. Both fit the second byte as the circulation request.
- One telegram of the push only: none from before or after it is in the post, so the change from `03` is not seen on this software, nor the length of the push.
- Register 3501 gave no value there (`00 80`) with `09 02` and `50 22`.

On a system manager, a push started at its own panel shows in the same way: no telegram of its own, and the setpoint in its `05 07` goes from the reduced to the normal value
([on-site-displays-2026-11-29.md](on-site-displays-2026-11-29.md), section 11).

## Definitions

- `DHWSetValue` and `CirculationRequest` of the room units (`fs1` to `fs8`), read only: alternate paths at the level `service`, twins the fields `dhwsettemp` and `ukn2` of `PowerDemand`, which ebusd receives
  and cannot ask for. Read at `35` only; the requests carry a check byte over the register number alone, as every read of these units.
- `PowerDemand`: comments of the second and the eighth byte. Field names and types stay in 4.7.1; a name for `Ukn2` is proposed for 5.0.0 in [the plan](../docs/plan.md).
- `LegionellaCirculationTime` of the room units: comment. Name and label stay.
- `DHWSetpointEnable`: h432 (0 off, 1 on) refuted; under the new hypothesis h553 a number without a value list, still hidden at the level `NOT_YET_CONFIRMED`.

## Equipment

WTC 25-A, automat 03.15, hardware 0301; room unit WCM-FS 2.0 at `35`, software `9622`; no system manager, no circulation loop. ebusd 26.1.weishaupt.3, definitions 4.7.0.
Other reads of the same installation: [wtc25a-sw0315-live-values.md](wtc25a-sw0315-live-values.md), [no-value-registers.md](no-value-registers.md).

## Date

2026-12-26; the push with a cold tank 2026-12-27.
