# WW-Push on a room unit WCM-FS without a system manager: what the bus shows

Third-party data, [aghulas/ha-weishaupt#1](https://github.com/aghulas/ha-weishaupt/issues/1), two comments by BoomWizardry of 2026-12-26
([captures](https://github.com/aghulas/ha-weishaupt/issues/1#issuecomment-8082370328),
[registers](https://github.com/aghulas/ha-weishaupt/issues/1#issuecomment-8082659356)), recorded with the reporter's consent. Nothing was read by this project.
The two complete logs attached there have not been opened: everything below rests on the text of the comments.

## What

WW-Push is the key of the room unit that heats the hot water once outside its programme. The manuals, as read in
[vendor-documentation.md](../docs/vendor-documentation.md), section 10: offered while the hot water runs in reduced mode, it starts one load up to the normal setpoint and runs the
circulation pump (user manual 83277704, p. 10); the run time of the pump is P609, 30 s to 20 min, factory 3 min (83277504, p. 94).

| Message | Request or telegram | What this record shows |
|---|---|---|
| `fs1/PowerDemand`, second byte (`Ukn2`) | `30` → `f1`, `05 07`, passive | `04` during the circulation run of a push, `03` before and after |
| `fs1/PowerDemand`, eighth byte (`DHWSetTemp`) | the same | the unit's hot-water setpoint in force, raised for the whole push |
| `fs1/LegionellaCirculationTime` | `50 22`, `29 b1 09` | P609 in seconds, by a second value; it times the circulation run of a push too |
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

## Established

- **The second byte is `04` for the time of P609** at the start of a push: two values of P609, two durations. With one telegram every 20 s, 299 s and 300 s are the same.
  The manual says the same of P609 and the push (83277504, p. 94).
- **The setpoint in the telegram is the one in force**, not a stored one: it follows the push while the stored setpoints stay. Its 880 s do not depend on P609.
- **Register 2481 at `35` is P609**, in seconds: until now one value, 180, equal to the factory setting ([survey-reads.md](survey-reads.md)), now also 300.

## Inferred

- **`04` is a request for circulation, not a sign of the push.** It is the same code as during the circulation programme and after a legionella charge (table below), so a client cannot tell a push
  by this byte alone. The setpoint above the reduced value does not tell it alone either: the normal period of the programme gives the same.
- **The push lasts 15 minutes.** From the key to the setpoint's return: about 903 s and 895 s. The key times are approximate and the telegram adds up to 20 s.
- **P609 also times the circulation started by the input H1 of the heating module.** This rests on the reporter's citation of the unit's installation manual (6.5.42) alone: we have
  not checked this case on the page, and it is not on the bus here.

## Open

- **What starts the push from the bus.** No register or telegram is known for it, and nothing here was written. The remaining time is not known either.
- **Two registers to read at such a unit**, before, during and after a push, from the comparison of our own reads. 3 (`e4 03 00`) is the hot-water setpoint in force on the system manager. 2575 (`9a 0f 0a`) held `03 00`
  on the manager, a value that it sends as second byte. Our unit at `35`, behind that manager, answered "no value" to both ([register survey](register-survey/README.md)); one that handles the hot
  water itself may not.
- **With a cold tank.** It was at 52 °C in both captures, above the setpoint, and the burner had nothing to do. Whether the push then ends at the setpoint or after a time is not known.
- **What 2585 means.** 2 on this unit, 0 on three units 27.26 behind a system manager, no value on a heating module 72.03. The only source of its name is a caption without
  a type or values ([wcm-com.md](wcm-com.md)). It is not a flag of the push. The new hypothesis h553 expects 0 behind a manager and another number on a unit that handles the hot
  water; a unit 27.26 without a manager would tell the software apart from the role.
- **Other units.** One unit, software 96.22, twice. That a circulation pump runs: none is fitted there.

## The second byte on record elsewhere

| Sender | Values | Meaning established | Record |
|---|---|---|---|
| system manager, to the boilers | `05` / `06` | heating of its direct circuit off / on | [outputs-and-faults-history.md](outputs-and-faults-history.md) |
| system manager, to the boilers | `03` / `04` | circulation of the legionella protection off / on, 599 or 600 s, its own setting 583 being 600 s | the same |
| WCM-FB 96.34, no manager | `03` / `04` | circulation request off / on: daily programme, and 180 s after each legionella charge | [wtc15a-sw0306-third-party-reads.md](wtc15a-sw0306-third-party-reads.md), 3c |
| WCM-FS 96.22, no manager | `03` / `04` | the same request, for P609 at the start of a push | this one |
| unit at `70`, no manager | `03`, then `04` | seen to change once, cause not known | [wtc60-sw1200-third-party-log.md](wtc60-sw1200-third-party-log.md) |
| units at `30` and `70` on a WTC-OB 18-B, no manager | `03` | 896 telegrams in one log, never `04` | [log](third-party-logs/wtc-ob-18b-bus-log-2026-12-18.log); the installation: [report-issue-9.md](report-issue-9.md) |
| unit at `30` on a WTC 45-A without a hot-water tank, no manager | `ff` | nothing sent, the eighth byte `ff` too, 574 telegrams | [wtc45a-third-party-data.md](wtc45a-third-party-data.md) |
| room unit at `f0` and heating module at `17` on a WTC 60, no manager; the unit at `70` sends the hot-water setpoint | `ff` | nothing sent, the eighth byte `ff` too | [wtc60-sw1200-third-party-log.md](wtc60-sw1200-third-party-log.md) |
| room units behind a system manager | `ff` | nothing sent, the eighth byte `ff` too | [heat-demand.md](heat-demand.md) |

On these buses without a manager, only a unit that handles the hot water fills the two bytes.

On a system manager, a push started at its own panel shows in the same way: no telegram of its own, and the setpoint in its `05 07` goes from the reduced to the normal value
([on-site-displays-2026-11-29.md](on-site-displays-2026-11-29.md), section 11).

## Definitions

- `PowerDemand`: comments of the second and the eighth byte. Field names and types stay in 4.7.1; a name for `Ukn2` is proposed for 5.0.0 in [the plan](../docs/plan.md).
- `LegionellaCirculationTime` of the room units: comment. Name and label stay.
- `DHWSetpointEnable`: h432 (0 off, 1 on) refuted; under the new hypothesis h553 a number without a value list, still hidden at the level `NOT_YET_CONFIRMED`.

## Equipment

WTC 25-A, automat 03.15, hardware 0301; room unit WCM-FS 2.0 at `35`, software `9622`; no system manager, no circulation loop. ebusd 26.1.weishaupt.3, definitions 4.7.0.
Other reads of the same installation: [wtc25a-sw0315-live-values.md](wtc25a-sw0315-live-values.md), [no-value-registers.md](no-value-registers.md).

## Date

2026-12-26.
