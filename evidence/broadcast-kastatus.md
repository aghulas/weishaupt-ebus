# broadcast — WTC boiler status (KaStatus, 50 0A)

## What

The boiler (WTC) broadcasts its status with `PBSB = 50 0A`, 13 data bytes. Modelled as a
passive broadcast read `KaStatus` in `src/wolf/broadcast.tsp` (fields in `src/wolf/wtc_inc.tsp`),
`ZZ = fe` (broadcast). Incoming only — ebusd decodes it, never sends it.

Field layout (13 bytes): `Status1:UCH`, `OperatingPhase:UCH` (enum), two bit bytes
(flame, gas valves, pump, error; manual start, burner, service, fan, circ pump, DHW pump),
`Load:UCH %`, `SupplyTemp:D1C °C`, `FlueGasTemp:UCH °C`, `DHWTemp:D1C °C`,
`OutsideTemp:D2B °C`, `OutsideWeightedTemp:D2B °C`, `SupplySetTemp:UCH °C`.

## How it was established

Live bus, passive capture (ebusd `grab result all`). Broadcast frame seen (master → `fe`,
PBSB `50 0A`), data trimmed to the point:

```
01 00 48 80 ff 76 ff 59 00 0b 4d 0b 42
```

Decoded with the layout above:

| field | bytes | value |
|---|---|---|
| OperatingPhase | `00` | BurnerOff (idle) |
| DHWTemp (D1C) | `59` | 44.5 °C |
| OutsideTemp (D2B) | `00 0b` | 11.0 °C |
| OutsideWeightedTemp (D2B) | `4d 0b` | 11.3 °C |

The outside readings (11.0 and 11.3 °C) match the register reads `OutsideTemp` (11.0) and
`OutsideWeightedTemp` (11.3) captured the same session in `ka-reads.md`, which confirms the
byte offsets and the D2B scaling. `OperatingPhase = BurnerOff` is consistent with the boiler
being idle at the time.

Toolchain: `tsp compile` clean, `tsp format --check` clean, `ebusd --checkconfig` clean
(0 errors). Emitted as a type `u` (passive update) message, `ZZ=fe`, ID `500a`.

## Source address, and a second capture (2026-11-18)

The capture of 2026-11-16 did not keep the source address of the broadcast. Passive capture of
2026-11-18, 10:25 (ebusd `grab result all`, nothing sent): the status broadcast comes from
`f1`, not from a boiler (`03` and `13` send theirs to `10`, see
[bc1-boiler-status.md](bc1-boiler-status.md)). On this installation `f1` is a master address
of the system manager: its slave side `f6` identifies with the manager's software. A second
installation, one boiler without a system manager, is reported to broadcast the same telegram
from `f1` ([second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md), third-party
data): who holds `f1` is an observation per installation, not a rule.

```
f1 fe 500a : 01 00 40 00 ff 50 ff 33 00 0b cd 0c 24
```

| field | bytes | value |
|---|---|---|
| OperatingPhase | `00` | BurnerOff |
| Load | `ff` | not available |
| SupplyTemp (D1C) | `50` | 40.0 °C |
| DHWTemp (D1C) | `33` | 25.5 °C |
| OutsideTemp (D2B) | `00 0b` | 11.0 °C |
| OutsideWeightedTemp (D2B) | `cd 0c` | 12.8 °C |
| SupplySetTemp | `24` | 36 °C |

## Phase list: sources (2026-11-27)

Vendor manuals read on the partner portal ([vendor-documentation.md](../docs/reference/vendor-documentation.md),
sections 2 and 5); meanings in our words.

| value | name | WTC-GB (83251704, 1/2025-01, p. 44) | gateway (83272304, 1/2024-05, p. 45) | WTC 15-A … 32-A (83053005, 07/2005, p. 41) | WTC-OB (83314005, 1/2024-06, p. 45) |
|---|---|---|---|---|---|
| 0 | `BurnerOff` | burner off | burner off | burner off | – |
| 1 | `StandbyCheckFan` | fan standstill check | fan standstill check | fan standstill check | fan standstill |
| 2 | `PrepurgeSpeedAchieved` | reach pre-purge speed | reach pre-purge speed | pre-purge speed reached | oil preheating |
| 3 | `Prepurge` | pre-purge | pre-purge | pre-purge countdown | pre-purge / pre-ignition |
| 4 | `IgnitionSpeedAchieved` | reach ignition speed | reach ignition speed | ignition speed reached | safety time |
| 5 | `Ignition` | ignition | ignition | safety time | post-ignition |
| 6 | `BurnerInOperation` | burner in operation | burner in operation | burner in operation | flame stabilisation |
| 7 | `GasValveCheck` | gas valve check | gas valve check | gas valve V1 check | controller released |
| 8 | `PostPurge` | reach post-purge speed, post-purge | reach post-purge speed, post-purge | gas valve V2 check | post-purge |
| 9 | `ForcedVenting` | – | – | post-purge speed reached, post-purge | forced ventilation |

- **Phases 0 to 8** follow the WTC-GB, the boilers of this installation, and the gateway's list
  for its register 110 (the operating phase of each WTC it reads), which is the same list. The
  English edition of the WTC-GB manual cited before (83251702, p. 39) agrees.
- **Phase 9** is in two manuals with two meanings: forced ventilation on the oil boiler WTC-OB,
  the post-purge on the WTC 15-A … 32-A (whose 7 and 8 are the two gas-valve checks). A WTC-GB
  stops at 8. So the name `ForcedVenting` is right for a WTC-OB only; on a WTC-GB the value is
  not expected, and on a WTC-A it would mean post-purge. The list is not split per boiler
  series: the definitions are established on WTC-GB automats, and the other series' phases 2 to
  8 differ as well.
- **Fault codes in the same byte.** The gateway page gives, after the phases, that fault codes
  start at the value 11 and mean what the boiler's manual says (the W / F codes, 11 to 89,
  [vendor-documentation.md](../docs/reference/vendor-documentation.md), section 4). Our reading: while
  the boiler shows a fault or warning (bit 15, "alarm", of the gateway's status register,
  which corresponds to `Error` in the second bit byte here), this byte carries its number in
  place of the phase. The phase page does not state that condition in so many words; the
  page on missing heat-demand telegrams does for one case: warning W80 sets the alarm bit and
  puts 80 in the phase register (83272304, p. 52). No fault was seen on the bus. The value 19 seen with the alarm bit clear on a WTC 25-A of another
  installation ([second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md)) is in
  no document read.

- **The comment of the field says it (3.0.2, wording accepted by the owner 2026-12-16).** The value list keeps the
  names of the WTC-GB; the CSV comment of `OperatingPhase` of `KaStatus` (and of `ka/Boiler1Status`,
  `ka/Boiler2Status`, the same model) now says that on a
  WTC-A boiler (WTC 15-A to 32-A, vendor manual) 7 and 8 are the checks of gas valves V1 and V2 and 9 the
  post-purge, after the manual of the WTC 15-A to 32-A in the table above. The 45-A is not in
  that manual's range: one telegram of phase 8 on a WTC 45-A, after the flame and both valves
  went off and 30 s before phase 0, and its owner's name "gas valve check V2", are third-party
  data ([wtc45a-third-party-data.md](wtc45a-third-party-data.md)). Phases 12 to 14, which the
  same source reports without a name, are not added: no source names them, and the same byte
  carries fault numbers from 11 (above).

## Two lists for the WTC-A (2026-12-26, settled 2027-01-01)

Three manuals of the series give the phases of info value I10, and they differ from phase 7 on; meanings in our words.

| Phase | 83053005, 07/2005, p. 41 (WTC 15-A to 32-A) | 83247504, 1/2013-09, p. 52 (WTC 15-A and 25-A compact) | 83240704, 1/2020-08, p. 44 (WTC 45-A and 60-A) |
|---|---|---|---|
| 0 to 6 | the same in all three | | |
| 7 | check of gas valve V1 | check of the gas valve relays | the same as 2013 |
| 8 | check of gas valve V2 | reach post-purge speed, post-purge | the same as 2013 |
| 9 | reach post-purge speed, post-purge | – | – |

- The names of `GasAStatus` (`GasValve1Check`, `GasValve2Check`, `PostPurge`) follow the first list. The other two agree with the WTC-GB.
- **The two phases 8 on record fit the later list.** WTC 45-A, software 12.00: after the flame and both valves went off and 30 s before phase 0
  ([wtc45a-third-party-data.md](wtc45a-third-party-data.md)); its owner calls it a check of valve V2, as the first list does. WTC 25-A, software 03.15, in the
  log of [wtc25a-sw0315-pump-and-load.md](wtc25a-sw0315-pump-and-load.md) (2026-12-26, 15:36:07, decoded): flame and both valves off, load 82, at the end of a
  short burner run; the fan request read 0 a few seconds later while the fan still turned, and the next status, 35 s on, was phase 0. The panel's I10
  stands beside neither.
- The other log of that WTC 25-A ([wtc25a-sw0315-live-values.md](wtc25a-sw0315-live-values.md)) has only the phases 0 and 6. No phase 7 or 9 is on record.
- A WTC-G shows the same split: 0 to 9 in the manual of 2005, 0 to 8 in that of 2016, and its owner sees 8 right after the burner and never 9
  ([wcm-com.md](wcm-com.md), "Operating phase 373 of a WTC-G"; a statement, another series).
- Whether the automat changed or only the manual is not known.

**2027-01-01: the sequence, counted in two raw logs of several hours.** One status every 30 s (03.15) or one per pass (12.00), so a short phase is often missed.

| | WTC 25-A, 03.15 ([log](wtc25a-sw0315-hot-water-cycle-2026-12-27.md), 465 telegrams) | WTC 15-A, 12.00 ([log](wtc15a-sw1200-raw-states-2026-12-29.md), 209 passes) |
|---|---|---|
| Phase 8 | 8 times: 6 before, 0 after, every time | 14 times: 6 before, 0 after, every time |
| Bytes 2 and 3 in phase 8 | `47 02`: flame and both gas valves off, pump on | the same |
| Load in phase 8 | 48 to 82 | 36 to 84 |
| Phase 7 | 3 times: 0 before, 6 after; `77 42`: both gas valves on, flame off, load 79 | none |
| Phase 9 | none | none |
| Phases 12 and 13, no manual names them | 12 twice, 13 once: 0 before, 6 after; `7f 42`: flame and both gas valves on, load 82, bit `80` clear | none |
| End of a burner run with no phase 8 seen | 15, phase 0 follows | 7, phase 0 follows |

- **Phase 8 is the post-purge on both**: 22 times out of 22 it follows the flame directly and comes before the rest, both valves closed. In the list of 2005 it would be the check of valve V2, with
  a phase 9 after it; no phase 9 in 674 statuses.
- **Phase 7** comes at a start on the 03.15, both valves open and the flame not yet reported. The list of 2005 has one valve there; the later list "the check of the gas valve relays". Three telegrams, one owner.
- None of these stands beside the panel's I10, and 03.06 is not in the logs (its file has no such list).
- **In the definitions since 5.0.0**: 7 `GasValveCheck`, 8 `PostPurge`, no 9, as on the WTC-GB and in the two later manuals. Decided by the owner of the project.
- **`Error`**, bit `80` of byte 2, named with the same release: the one case below (33), and never set in the 674 statuses above, without a fault. A second fault is still wanted.

## A fault number in the phase of a WTC-A (2026-12-26)

- **WTC-GB**: while its `Error` bit is set, the phase is the number of the fault or warning (36, 57 and 80 seen,
  [outputs-and-faults-history.md](outputs-and-faults-history.md)).
- **WTC-A 03.15, seen for 33**: the owner of a WTC 15-A unplugged the outside sensor at the boiler and posted the status broadcast decoded, with and
  without the fault (public forum, 2026-12-26, [post 27](https://community.simon42.com/t/81667/27), definitions 3.3.0). 33 is W33, outside sensor, in the list of
  these automats ([wtc-a-fault-codes.md](wtc-a-fault-codes.md)):

  | Field | Sensor unplugged | No fault |
  |---|---|---|
  | `Status1` | 1 | 1 |
  | `OperatingPhase` | **33** | `BurnerOff` |
  | `Ukn2_8` (bit `80` of the byte after the phase, `Error` on the WTC-GB) | **1** | 0 |
  | `Ukn2_1`, `Ukn2_2`, `Ukn2_3`, `Pump` | set | set |
  | `Flame`, `GasValve1`, `GasValve2` | on | off |
  | `Ukn3_2`, `Ukn3_4`, `Ukn3_8` | 1 | 1 |
  | `Ukn3_5` | 1 | 0 |
  | `Ukn3_1`, `Ukn3_3`, `Ukn3_6`, `BurnerRunning` | 0 | 0 |
  | `Load` | 78 | 0 |
  | `SupplyTemp`, `StorageTemp`, `DHWTemp` | 71.0, 38.0, 43.0 | 72.0, 37.0, 45.0 |
  | `OutsideTemp`, `OutsideWeightedTemp` | not available, 5.074 | 7.0, 5.051 |
  | `SupplySetTemp` | 51 | 46 |

  All bits of the two bytes are given, so they are known: `21 ff 9a` after `Status1` with the fault, `00 47 8a` without. The owner posted no raw telegram, so
  there is no fixture. The same boiler in operation without a fault sent
  `01 06 7f 4a` ([post 21](https://community.simon42.com/t/81667/21), raw): in the byte after the phase, `80` is what the fault adds. `Ukn3_5` is not tied to
  it: other broadcasts of a 03.15 have it set and clear without a fault ([wtc15a-sw0315-third-party-data.md](wtc15a-sw0315-third-party-data.md)).
- **33 is a warning: the burner was firing.** While the number is there, the phase does not say what the burner does; `Flame` and the valves do.
- **A phase above 9 is not a fault by itself**: a 04.10 broadcast 13, 14 and 16 with the bit clear, two of them with the flame on
  ([third-party-forum-and-repositories.md](third-party-forum-and-repositories.md)), and a 03.15 sent 19 at a burner start. 13, 14 and 16 are fault numbers too.
  Take the phase as a fault number only while the bit is set.

One number, on one boiler of software 03.15, unplugged on purpose. Not seen: another number, a fault that locks the boiler, the end of the fault, another
software, and what the panel showed. The name `Error` for the bit is a candidate for 5.0.0: names are frozen until then.

## Equipment

Kromschröder WCM/WTC condensing boiler on eBUS, scanning as `MF=Kromschröder`.

## Date

2026-11-16 and 2026-11-18 (bus); manual pages 2026-11-27, those of the later WTC-A manuals 2026-12-26.

## Not verified

- Only the phases 0 to 9 are enumerated. The fault and warning codes from 11 (`0x0b`) are not
  in the list. That the byte carries the number while the error bit is set was seen for 36 and 80
  in the recorded history of 2026 and for 57 live on 2026-12-25 ([outputs-and-faults-history.md](outputs-and-faults-history.md)).
- Phase 9 (`ForcedVenting`) was never seen on the bus. Its name has a source since 2026-11-27,
  for the oil boiler WTC-OB only (83314005, p. 45); the WTC-GB lists 0 to 8 and the WTC-A gives
  9 another meaning (same section). Noted without a source on 2026-11-18.
- The two bit bytes: only the named flags are interpreted; the `Ukn` bits are left unnamed.
- The non-broadcast variant of this telegram (boiler master → another master) was also seen on
  the bus but is not shipped here; only the unambiguous broadcast form is.
