# What waits for 5.0.0

Names, types and the order of fields are frozen until the first number changes ([plan.md](plan.md), "Versions"). This page
lists what waits for that, what the data prove, and the order of work. State of 2026-12-31: definitions 4.11.0, bridge and
integration 2027.1.0.

**Decided on 2026-12-27: 5.0.0 has no date; short versions 4.9.x may come first**, each with what contributors have just proved and
compatible with 4.9.0. The notice of 4.9.0, written before that, calls it the last version before 5.0.0; the notes of 4.9.1 correct it.
Versions 4.10.x follow the same rule. 4.9.0 says in its notice what will change,
and the bridge and the integration released with it already accept 5.0.0 (steps 2 and 3 of "Order of work"). Which rows of the table
enter 5.0.0 is not decided yet; a row without its proof waits for the next first number.

**Proposal: one break with all of it, once `BurnerRunning` is settled.** `BurnerRunning` is the only name a user sees that says something wrong,
and its new name is to be looked at again: the bit comes before the flame. `Action`, `Error` and byte 6 of `HcMode` are ready or nearly so, but hidden: alone they
do not justify asking every installation to change the bridge, the integration and ebusd.

## Decisions

| Today | Proposed | Proven | Missing | State |
|---|---|---|---|---|
| `Ukn2` of `PowerDemand` (`05 07`), number, hidden | `Action`, values 3 `CirculationOff`, 4 `CirculationOn`, 5 `HeatingOff`, 6 `HeatingOn`; `renamed_from = "ukn2"` | 3 to 6, or `ff` for none, in every telegram on record: more than 600 000 of one site and of several other installations ([record](../evidence/ww-push-room-unit.md)) | 0, 1 and 2 of the generic list of ebusd-configuration, never seen here; ebusd prints an unlisted value as its number, so this does not block | **ready** |
| Byte 6 of the answer of `HcMode` (`50 14`), `IGN` | `DHWSetTemp`, half degrees, as in `PowerDemand`; nothing to put in `renamed_from` | hot-water setpoint in force: `5a`, `3c`, `64` and `40` on four boiler types, equal to the setpoint of the `05 07` where both are on record; `ff` elsewhere ([record](../evidence/hcmode-layout.md)) | nothing | **ready**; moves every later field by one place, see "Clients" |
| `Ukn2_8` of the WTC-A status (`GasAStatus`), hidden | `Error`, off / on, as on the WTC-GB; `renamed_from = "ukn2_8"` | set with 33 in the phase on one 03.15, clear without; never set in a raw telegram of a WTC-A ([record](../evidence/broadcast-kastatus.md)) | a second number, best a fault that locks the boiler; the raw bytes; 03.06 or 12.00 | **likely**, one more case wanted |
| `BurnerRunning` of the WTC-A status, public | `BurnerHeating`, off / on; `renamed_from = "burnerrunning"` | the name is wrong: off for 27 min of hot-water burn on a 12.00, off with the flame on on a 03.15. The bit is on from the start of a heating run, once seen before the flame; one telegram of phase 19 at a burner start has it off ([record](../evidence/wtc15a-sw1200-third-party-reads.md)). Raw bytes of a 12.00, 2026-12-27: on from the start of a heating run, then off with the flame on as the setpoint goes from 62 to 90 ([record](../evidence/wtc60-sw1200-third-party-log.md), third log). **Raw telegrams of a 03.15, 2026-12-27**: off in all 48 telegrams with the flame on during a hot-water charge, on from the start of each heating run ([record](../evidence/wtc25a-sw0315-hot-water-cycle-2026-12-27.md)). **Raw bytes of a second 12.00, 2026-12-29**: on in heating, off in the pause, off with the flame on for hot water; by its owner's count, on in two starts before the flame ([record](../evidence/wtc15a-sw1200-raw-states-2026-12-29.md)) | the bytes of a start, before the flame: "burner" in the new name may be wrong too, the bit may be the heating demand of the automat | **old name proven wrong on both**; the new one open |
| `StorageTemp` of the boiler status (byte 6 of `50 0a`), public | keep the name | half degrees, a store or hydraulic separator sensor ([record](../evidence/boiler-status-byte6.md)) | which sensor: I39 (B11, hydraulic separator) on a WTC-60, by its panel (2026-12-27); open on a boiler that has I38 (B10) too | **no rename**; a comment or a label settles it, and needs no 5.0.0 |
| Phases 7, 8, 9 of the WTC-A: `GasValve1Check`, `GasValve2Check`, `PostPurge` | 7 `GasValveCheck`, 8 `PostPurge`, 9 not used, as in the WTC-GB list | the manuals disagree; the two phases 8 on record fit the later ones | the panel's I10 during one shutdown, per software | **waits**; value names have no `renamed_from` |

Compatibility that can go at the same time: `wtc-gb-faults` in `code_lists` of the WCM fault fields. It stays only for clients
that do not read `boiler_code_lists`; both of ours do.

Looked at, no change proposed:

- `CircPump` and `DHWPump` in the status the system manager sends (`KaStatus`): the names hold for the manager. A single boiler
  has its own model.
- `ForcedVenting`, phase 9 in the list shared by the WTC-GB and the oil boiler: right for the second, never seen on the first.
- `LegionellaCirculationTime` of the room units: the register times every run of the circulation; the label says so already.
- `OpMode` in the answer of `HcMode`, which carries a fault number while there is one: described in the comment.
- `BI3_5` in `src/wolf/bits_inc.tsp`: goes with the next build of the library, no effect on the CSV files.
- Hidden hypotheses: their names are not frozen.

### Value lists of the oil boiler WTC-OB, proposed

Published as numbers today (`InstallerParameters1` to `3` of `ob` to `ob_5`); a list changes what they decode to, hence 5.0.0. Codes shown by
the vendor tool on a simulated bus and compared with the manual ([record](../evidence/vendor-tool-simulated-settings-2026-12-27.md)).
**All names exist already, with accepted labels**, for the same functions of the WTC-GB (`bc`) and the WTC-A (`ga`): no new text.

| Field | Code | Proposed | Same function elsewhere |
|---|---|---|---|
| `FlueGasDamper` (P11) | 0, 1 | `off`, `on` | `FlueGasDamper` of the WTC-GB |
| `FunctionMFA1`, `FunctionMFA2`, `FunctionVA1` (P13, P14, P15) | 0 | `OperationSignal` | WTC-GB 0; the WTC-A has another function at 0 |
| | 1 | `FaultSignal` | WTC-GB 1; the WTC-A has `LockoutSignal`, another function |
| | 2 | `FeedPump` | WTC-GB 2; before the hydraulic separator here. Not `FeedPumpBeforeDHW` of the WTC-A, which is about the hot-water branch |
| | 3 | `HeatingPump` | WTC-GB 3 |
| | 4 | `DHWPump` | WTC-GB and WTC-A 4 |
| | 5 | `CirculationPump` | WTC-A 5; not in the WTC-GB list. Without a room unit: by the hot-water release, or by the push at the input H2 with P17 = 4 |
| | 6 | `CirculationPumpByRoomUnit` | WTC-GB 6; the WTC-A has the heating pump at 6 |
| | 7 | `HeatingPumpByRoomUnit` | WTC-GB 7; the WTC-A calls its 7 `PumpByRoomUnit1` |
| `FunctionH1` (P16) | 0, 1, 2, 3 | `HeatingRelease`, `HeatingReducedNormal`, `NotUsed`, `StandbyFrostProtection` | WTC-A P15, the same four codes; the WTC-GB stores the last one as 2. A stored 4 has no text: it stays a number |
| `FunctionH2` (P17) | 0, 1, 2 | `DHWRelease`, `DHWReducedNormal`, `SpecialLevel` | WTC-A P17, the same codes |
| | 3 | `BurnerLock` | the manual's text (83314005 p. 48), and the name of that function on the WTC-GB. The tool says emergency stop, `EmergencyStop` on the WTC-A. **To decide** |
| | 4 | `CirculationPump` | the outputs above |
| `PumpControlMode` (P46) | 0 | `NotUsed` | dashes: no variable-speed pump |
| | 1, 2 | `BurnerRating`, `FlowReturnDifference` | P43 of the WTC-GB, stored there as 0 and 1. The tool shows only the numbers, the meaning is the manual's (p. 49). A stored 3 stays a number |

**Stay numbers**: P19, P21, P38, P40 and P71, which the tool shows as numbers. The manual has texts for P19, P21, P38 and P40; they can be
added later in the same way.

## Clients

Neither client takes a 5.0.0 today.

| | Bridge 0.6.9 | Integration 2.16.0 |
|---|---|---|
| Accepts | up to, not including, 5.0.0. It logs a warning and goes on | `<5.0`. It refuses the file and keeps the one it bundles |
| Reads fields | by position, names from the metadata | by position from ebusd, by name from the bridge |
| Renamed field | published under the new name only | entity moved to the new unique id |
| Fault number of a WTC-A | knows `error` and `ukn2_8` | knows `error` and `ukn2_8` |

**ebusd and the metadata must be of the same release for `HcMode`.** Tried on 2026-12-27 with the code of both clients and a
4.8.0 metadata file changed as above, no bus and no ebusd:

- the bridge with 5.0.0 metadata on a 4.x ebusd, or the reverse, gives wrong values without a message: 38.8 °C of flow is
  read as the outside temperature, or `Pump` as off while it is on;
- the integration connected to ebusd sees the difference, in `HcMode`, `PowerDemand` and the WTC-A status, and reports it as
  a mismatch; with matching releases it reports none;
- the add-on holds both, so it is not concerned. An ebusd of its own beside the bridge is.

### Home Assistant: entity ids and history

- **`BurnerRunning`** is the only change to an entity that exists. With `renamed_from` it keeps its entity id, history and
  settings; the entity id keeps its old text. MQTT users lose the key `burnerrunning` of `<circuit>/state`: a template or
  automation that names it must be edited.
- **`Action`, `Error`, `DHWSetTemp`** have no entity today, so no history is at stake. `Action` stays hidden. For `Error` the
  clients already show the fault number, so it can stay hidden too. `DHWSetTemp` of `HcMode` would create an entity on `em1`,
  `em2` and `em3`, without a value on most installations: keep it hidden (`skip`), or create it disabled.
- **Phase names** would change the recorded texts and break an automation that compares them, with no way to follow the
  rename. One more reason to wait for proof.

## Order of work

1. **Readings**, below. `BurnerRunning` is wrong on 03.15 and 12.00, both on record; the new name waits for the bytes of a start.
2. **Bridge**, a release that accepts up to, not including, 6.0.0. It compares the number of fields ebusd has for a message
   (`find -f`) with the metadata and leaves out a message that differs, instead of reading it shifted. Tests with 4.x
   and with a local `5.0.0-rc` metadata file.
3. **Integration**, a release that accepts `<6.0`. `GAS_A_STATUS_FIELDS` gets the new name of `burnerrunning`, otherwise an
   installation that comes from 2.x loses that entity. Translations, bundled metadata and the tests that expect `<5.0` follow.
   A test that the entity id and the history stay.
4. **Definitions 5.0.0**, all changes in one release: TypeSpec and the five translation files, `renamed_from`, the two
   `alternate` entries that name `ukn2`, the comment of `CirculationRequest` that names it, `evidence/fixtures.toml`, bench
   profiles, `docs/companion-contract.md`, `docs/mqtt-contract.md`, and a table of old and new names in the notice.
   A pre-release first, run with both clients.
5. **Add-on**, with ebusd, definitions and bridge of that state.
6. **Installations**: clients first, then the definitions, ebusd and metadata of the same release together.

A 4.x release does not depend on any of this.

## Readings that would settle the open rows

All read only. `50 0a` is a broadcast: listen, nothing to send. Bytes are counted from 0 in its data, as in the records.

| For | What | Compare with |
|---|---|---|
| `BurnerRunning` | on record for both, hot water, heating and pause; still wanted: raw `50 0a` and RAM `0x21` of a WTC-A for one heating start, from before the flame | the panel: hot water or heating, and I10. Expected: bit `40` of byte 3 off for hot water, on for heating |
| Phases 7 to 9 | the same recording, at the shutdown | I10 and the fan speed at that moment |
| `Error` | raw `50 0a` while another warning or fault is shown | the code on the panel; bit `80` of byte 2 |
| `StorageTemp` | byte 6 of `50 0a`, beside I38 and I39, on a boiler that has both | the same without a panel, from the boiler's memory: `08 50 00 03 3a 01 66` (B10, `AutomatBufferTemp`) and `08 50 00 03 07 01 5b` (B11, `AutomatSeparatorByte`), hidden reads, ga12 and ga315 |
| `Action` | any `05 07` whose second byte is not 3, 4, 5, 6 or `ff` | what the unit does at that moment |
