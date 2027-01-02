# Operating mode of the room units and modules (`12 01`)

## What

`OperatingMode`, read on the three room units (`fs1`–`fs3`, slaves `35`, `75`, `f5`) and
the two heating modules (`em2`, `em3`, slaves `51`, `52`): `PBSB 50 22`, ID `09 12 01`
(precomputed checksum `09`, register `12 01`, number 274 in the vendor service tool), codec
`UIN` with the value list `operatingMode` in `src/wolf/wtc_inc.tsp`. Read only up to 4.8.0; written since on `fs1`, `fs3`, `em2` and `em3`,
with the seven values of the table (list `operatingModeWritten`):

| value | name | meaning (heating circuit) |
|---|---|---|
| 1 | `Standby` | standby |
| 3 | `HeatingOperation` | heating, normal level |
| 4 | `SetbackOperation` | heating, reduced level |
| 5 | `HolidaySummer` | holiday / summer |
| 11 | `HeatingProgram1` | heating program 1 |
| 12 | `HeatingProgram2` | heating program 2 |
| 13 | `HeatingProgram3` | heating program 3 |

The register is the one `docs/discoveries.md` (2026-11-17) and the earlier records call the
program selector. On the system manager (`15`, `ka`) it is defined too: 11 is its automatic mode
([service-tool-pass-2026-11-29.md](service-tool-pass-2026-11-29.md)), 5 was written and read back on 2026-12-27 (below); its write line takes 1, 5 and 11. It is not defined on the manager's direct
circuit (`50`, `em1`): at `50` the answer changes from read to read
([modules-programs.md](modules-programs.md), "Program selector `12 01`").

## How it was established

Three sources, each establishing one part.

1. **Address and codec: bus reads.** The register answers on the five devices with a 16-bit
   value; reads of 2026-11-17 ([modules-programs.md](modules-programs.md), table "Program
   selector `12 01`", and the table of the 18:00 snapshot), transcribed into
   `evidence/fixtures.toml`:

   | device | request | answer | value | date |
   |---|---|---|---|---|
   | `35` (`fs1`) | `09 12 01` | `0b 00` | 11 | 2026-11-17 |
   | `75` (`fs2`) | `09 12 01` | `0b 00` | 11 | 2026-11-17 |
   | `f5` (`fs3`) | `09 12 01` | `0b 00` | 11 | 2026-11-17 |
   | `51` (`em2`) | `09 12 01` | `0c 00` | 12 | 2026-11-17 |
   | `52` (`em3`) | `09 12 01` | `0c 00` | 12 | 2026-11-17 |

   The register survey of 2026-11-19 read 11 again on the three room units
   ([register-survey-findings.md](register-survey-findings.md), "Room unit 2 (`75`)"), and the
   vendor service tool's catalogue names register 274 "operating mode switch" / "type of
   operation" and showed "(0) Prog 1/DHW" on the room unit with 11 on the bus
   ([service-tool-ui-exploration.md](service-tool-ui-exploration.md); text mapping not
   established there).

2. **Value 11 = heating program 1: bus observation.** At the 18:00 switch time of 2026-11-17
   the third room unit went to setback and the first two did not; with the stored programs,
   only program 1 fits all three units reading 11 ([modules-programs.md](modules-programs.md)).

3. **The value list: vendor manual.** Installation manual of the vendor's eBUS / Modbus
   gateway 2.0, 83272304, edition 1/2024-05, p. 46: the operating mode of a room unit or a
   heating module (gateway register 650, read and write, range 1 … 13) takes 1 standby,
   3 heating, 4 reduced, 5 holiday / summer, 11 / 12 / 13 heating programs 1 / 2 / 3. For a
   hot-water module the page gives other meanings to the same numbers (standby, normal,
   reduced, reduced, and hot-water program for 11 to 13); the modules here drive heating
   circuits. The same page says that a module supplies these values when no room unit is
   fitted. Re-read on the portal on 2026-11-27.

**The tie between 2 and 3 rests on the value 11.** The gateway manual gives no eBUS register
for its mode register. That `12 01` is that register is inferred: the meaning of the menu
(type of operation), the 16-bit value in the same range, and value 11 meaning heating program
1 in both. A second installation adds one value: the room unit of the third-party bridge
([second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md), register 274) read 13
while its gateway showed "Programm-3", which fits the list; it is third-party data and is not
the evidence of this definition. **One read on site confirms the tie**: a unit set to standby
or reduced by its operator should read 1 or 4 (item 12 of
[owner-checklist-room-units.md](../docs/sessions/owner-checklist-room-units.md)).

**Vendor code.** The room unit's user level has P111 "Mode Fct Chauf" in menu "Réglage#1"
(83277504, edition 3/2012-10, p. 32); the screen of the second circuit's heating function also
shows 111 (p. 98). Up to 3.6.x the code was not published, the tie of `12 01` to that setting
being inferred. From 3.7.0 `fs1`, `fs3` and `em3` carry P111: the vendor service tool's room-unit
form numbers register 274 (`0x0112`) 111, and the owner decided on 2026-12-18 to publish such
codes without a screen reading ([vendor-codes.md](vendor-codes.md), "Codes of the service tool
form"). `fs2` and `em2` stay open (no second-circuit number in the form).

**Modules.** `51` and `52` read 12 (heating program 2) while their own heating programs are
shown not to be applied with a room unit fitted ([modules-programs.md](modules-programs.md)).
Read as the gateway page puts it: the module holds the mode it would apply on its own; with a
room unit, the unit's mode is the one in effect. The comment of the definition says so.

**Value 20 (3.7.0, owner's decision of 2026-12-18).** Added to the list as `BoilerStandby`,
labels "Boiler standby (WTC)" / « Veille chaudière (WTC) » / "Kessel-Standby (WTC)" /
"Stand-by ketel (WTC)", accepted by the owner the same day. Its basis is weaker than the rest of
the list, and the comment of the definition says so:

- the vendor service tool's **system-manager** form lists value 20 of register 274 as a standby
  of the boiler (WTC) ([vendor-tool-against-new-data.md](vendor-tool-against-new-data.md),
  section 1); its room-unit forms have an item for 274 but no list;
- withdrawn 2027-01-02: the name "standbyWtc" of a third party on a heat-pump room unit, software 8002, was
  counted here as a second source; its author took it from the earlier repository of this project and never read
  20 ([heatpump-room-unit-8002.md](heatpump-room-unit-8002.md)). The form of the vendor tool is the only source;
- it lies outside the range 1 to 13 the gateway manual gives a room unit or a heating module;
- it has never been read on this project's bus.

The entry only names a 20 if a unit sends one; without it ebusd showed the number. The existing
values, their names and the message are unchanged. The message was read only then; the write
lines added after 4.8.0 have a list without 20, so no write can send it. Chosen over leaving the value unnamed to serve the 8002 installation;
that reason fell on 2027-01-02: its author has only seen 11 and 12. The entry stays, on the form of the vendor tool.

**Value 5 on the system manager (2026-12-27).** Written to `15` (`5c 12 01 05 00`), read back (`05 00`), then 11 again ([record](write-tests-3-2026-12-27.md), line 15). While it stood, the room setpoint and the flow setpoint of the
three heating circuits read 5.0; the modes stored in the room units and modules were the same before and after. The vendor tool calls 5 summer on the manager. The message of `ka` has a write line since, at the level `install`, with 1, 5 and 11: not 0 (service) nor 20 (standby of the boiler). 1 has not been written to a manager.

## Equipment

Three WCM-FS 2.0 room units (software 2726), two WCM-EM heating modules (software 7203), a
WCM-KA system manager, two condensing boilers in cascade; all scanning as `MF=Kromschröder`,
`ID=W`.

## Date

Bus reads 2026-11-17 and 2026-11-19; manual pages read 2026-11-27.

## Not verified

- That `12 01` is the register of the gateway's operating mode (one read of a unit in
  standby or reduced, above).
- Values 3 and 13 on this installation, and 5 on a room unit or module (it was written to and read from the system manager only); 12 only on the modules, where it is not in
  effect. 1 and 4 were read on `fs1` and `fs3` in the write tests of 2026-12-27; the panel was not looked at.
- Whether a value outside the list occurs (the third-party bridge names 255, "control centre",
  which no vendor page lists).
- Value 20, named `BoilerStandby` from 3.7.0 (below): never read on this bus.
- The vendor code P111 on a screen (published from the service tool's form, 3.7.0).
- Writing: tested by the operator on 2026-12-27 on `fs1` and `em2` ([record](write-tests-2026-12-27.md)), `fs3` and `em3` ([record](write-tests-2-2026-12-27.md)), written there since. Standby and back
  clears the years of the holiday dates of a room unit. Not tried on `fs2`. On `ka` 5 and 11 were written ([record](write-tests-3-2026-12-27.md)), 1 was not.
