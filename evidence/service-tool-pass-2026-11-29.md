# Vendor service tool, pass of 2026-11-29: registers read per tab, paired with the screen

## What

A second display-only pass of the vendor service tool over every device of the installation
(the first complete one is `evidence/service-tool-ui-exploration.md`, 2026-11-19). For each
tab: the registers the tool read, their raw answer, the value the screen showed, and how far
the two can be paired. No message is defined by this record. It is the source for:

- candidates, read only, listed in "Result" at the end;
- the unit of `SwitchOnRuntime` (`10 01`): quarter hours, not minutes;
- what stays ambiguous after two passes, and what would separate it.

Status words used in the tables:

- **defined**: already a message on `weishaupt`; the screen agrees with its codec unless said.
- **unique**: paired by a value that occurs once among the registers read for the tab.
- **ambiguous**: the value is shared with the registers named.
- **no value**: the register answers `00 80`; the field is empty, "--" or greyed.
- **no register**: the field shows a value and no read carries it.

"Catalogue" is `evidence/register-candidates.csv` (item lists of the tool's own forms, static
analysis, `evidence/vendor-software-analysis.md`): an independent source for which register a
field uses and for the order of a choice list. Where a pairing rests on it, the row says so.

## How it was established

The operator opened the tabs one by one and photographed each screen (25 photographs, kept
outside the repository with the snapshots). The bridge's ebusd listened; after each tab its
`grab result all` was saved (23 cumulative snapshots). The registers of a tab are the requests
with source `ff` that are new, or repeated, against the previous snapshot. The tool sent reads
only: `07 04`, `09 02`, `50 00`, `50 22`. Nothing was sent from ebusd for this record.

Request form: `ff <slave> 09 02 03 <lo> <hi> 02`, answer `02 <lo> <hi>` (16 bit, low byte
first). "Raw" below is the two answer bytes.

The tool pre-reads the next tab and polls the first one in a loop, so a register can appear
one snapshot early; the tables follow the screen.

### 1. Room unit `f5` (circuit 3), window of the single-circuit unit

**Process values** (18:28)

| Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|
| Type of operation | `f5` | `12 01` | `0b 00` | "(0) Prog 1/DHW" | defined, `OperatingMode` (11) |
| Error | `f5` | `01 00` | `00 00` | 0 | unique (the only 0); not defined on a room unit |
| Room set point | `f5` | `12 00` | `8c 00` | 14.0 °C | defined, `RoomSetpointTemp` |
| Room temperature | `f5` | `11 00` | `f6 00` | 24.6 °C | defined, `RoomTemp` |
| Supply set point (H.circ.) | `f5` | `04 00` | `67 01` | 35.9 °C | defined, `SupplyHCSetTemp` |
| Current heat demand | `f5` | `02 00` | `7b 01` | 37.9 °C | defined, `HeatDemandTemp` |
| Mixed external temperature | `f5` | `1a 0a` | `50 00` | 8.0 °C | defined, `OutsideMixedTemp` |
| Supply temperature heat exchanger | `f5` | `0d 00` | `00 80` | empty | no value (the only one) |

Demand and flow setpoint differ here (37.9 / 35.9), so `02 00` and `04 00` are told apart; on
the other unit they read the same (34.5 / 34.5).

**User** (18:29)

| No. | Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|---|
| 111 | Type of operation | `f5` | `12 01` | `0b 00` | "(0) Prog 1" | defined |
| 141 | Start of holiday | `f5` | `1b 01`, `1c 01`, `1d 01` | `1e 00`, `0a 00`, `00 00` | "--", "--", "--" | defined, `HolidayStart*` |
| 141 | End of holiday | `f5` | `1e 01`, `1f 01`, `20 01` | `01 00`, `0b 00`, `00 00` | "--", "--", "--" | defined, `HolidayEnd*` |
| 142 | Holiday temperature level | `f5` | `3d 01` | `00 00` | frost protection | defined, `HolidayTempLevel` |

Day and month are stored (30 October, 1 November) and the tool shows three dashes: the third
register is 0. On the other unit the third register is 26 and the tool shows the date (section
2). Settings 112 to 119 are not on this screen and were not read on `f5`.

**Engineer HC** (18:30), 34 registers on `f5`, 3 on the heating module `52`

| No. | Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|---|
| 316 | Heating circuit type | `f5` | `73 09` | `03 00` | radiator 75 °C | defined, `HeatingCircuitType` |
| 318 | Control variation | `f5` | `41 01` | `01 00` | weather compensated | defined, `ControlVariation` |
| 331 | H1 function | `f5` | one of `5b 0a`, `14 06`, `1a 01` | `00 00` | standby with frost protection | ambiguous: three registers read 0 for three fields (331, 350, 351) |
| 325 | External sensor correction | `52` | `1f 0c` | `00 00` | 0.0 K | paired across tabs, see below |
| 341 | Min supply temperature | `f5` | `2b 01` | `50 00` | 8.0 °C | defined, `SupplyMinTemp` |
| 342 | Max supply temperature | `f5` | `28 00` | `ee 02` | 75.0 °C | defined, `SupplyMaxTemp` |
| 343 | WW operation | `f5` | `23 00` | `02 00` | parallel | defined, `DHWLoadingPriority` |
| 344 | Boiler excess over the mixed circuit | `f5` | `11 01` | `14 00` | 2.0 K | defined, `BoilerMCBoostTemp` |
| 345 | Mixer parameter | `52` | `8f 01` | `50 00` | 8.0 | defined, `MixerParameter` |
| 346 | Frost protection | `f5` | `00 0a` (catalogue) | `00 80` | empty | no value |
| 347, 348 | Min, max pump speed | `f5` | `30 01`, `2f 01` (catalogue) | `00 80` | empty | no value |
| 349 | Speed variation | `f5` | `21 0c` (catalogue) | `00 80` | empty | no value |
| 350 | Delay WTC | `f5` | one of `5b 0a`, `14 06`, `1a 01` | `00 00` | 0 s | ambiguous, as 331 |
| 351 | Screed function | `f5` | one of `5b 0a`, `14 06`, `1a 01` | `00 00` | off | ambiguous, as 331 |
| 352 | Screed day | `f5` | `12 0a` (catalogue) | `00 80` | 0 | no value; the 0 is the tool's filler |
| 442 | Screed temperature | | | | 10.0 °C | no register |
| 443–451 | Screed programme, nine fields | `f5` | `bb 01`, `bc 01`, `9c 08`–`a2 08` | `00 80` each | 25.0 / 3 / 45.0 / 4 / 4 / 3 / 55.0 / 13 / 3, greyed | no value; the numbers are the tool's fillers |
| 381 | Reducing operation | `f5` | one of `28 01`, `32 01` | `01 00` | reduce | ambiguous: both read 1 |
| 382 | Frost protection limit | `f5` | `be 02` | `00 00` | 0 | defined, `FrostProtectionLimitTemp` |
| 383 | Start optimisation, maximum | `f5` | `10 01` | `03 00` | 45 min | defined, `SwitchOnRuntime`; **3 is shown as 45 min** |
| 384 | Start optimisation, actual | `f5` | `3b 01` | `18 00` | "--", greyed | see below |
| 385 | Type of construction | `f5` | one of `28 01`, `32 01` | `01 00` | empty | ambiguous, as 381 |
| 388, 390, 508, room influence I | Room thermostat, adaption, room influence P and I | `f5` | among `1c 0a`, `15 01`, `0f 01`, `71 09`, `af 06`, `2a 01` | `00 80` each | empty ("--" for the last) | no value: six registers for four fields |
| | (no field) | `52` | `ae 06` | `00 00` | | read, not shown on this tab |

- **`10 01`**: 3 on `f5` and on `35`, 45 min on both screens, 45 min on 2026-11-19 as well. The
  unit of the register is a quarter of an hour. The room-unit display gives the range of the
  same setting (503) as "--" or 00:15 to 04:00 (`evidence/on-site-displays-2026-11-29.md`,
  section 3), that is 0 to 16; the write tests of 2026-11-15 kept 10 and refused 20
  (`evidence/settings-writes.md`), which fits a bound of 16. `SwitchOnRuntime` is defined with
  the unit minute and the range 0 to 10.
- **`3b 01`**: 24 on `f5` and on `35`. On 2026-11-19 it read `ff ff` and was listed among the
  empty fields. The room-unit displays showed "Réel 00:24 h" under 503 on both units the same
  evening (on-site record, "Not verified"). 24 occurs once on the tab; the catalogue names the
  register "current start optimisation" (503, `ff ff` shown as "--"). So: the start
  optimisation in effect, in minutes. The tool's own field stayed "--".
- **`73 09`** reads 3 here and on `75`, 2 on `35`, and the screen follows (75 °C, 75 °C,
  60 °C); `10 01` reads 3 on all. Value 3 is "radiator 75 °C" in the tool and "Radiateur70" on
  the room-unit display.

### 2. Room unit `35` / `75` (circuits 1 and 2), window of the two-circuit unit

**Process values** (18:32)

| Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|
| Type of operation | `35` | `12 01` | `0b 00` | "(0) Prog 1/DHW" | defined |
| Error | `35` | `01 00` | `00 00` | 0 | ambiguous here: `85 02` also reads 0 |
| Room set point | `35` | `12 00` | `8c 00` | 14.0 °C | defined |
| Room temperature | `35` | `11 00` | `f5 00` | 24.5 °C | defined |
| Supply set point (H.circ.) | `35` | `04 00` | `59 01` | 34.5 °C | defined; shares 345 with `02 00` |
| Current heat demand | `35` | `02 00` | `59 01` | 34.5 °C | defined; shares 345 with `04 00` |
| Mixed external temperature | `35` | `1a 0a` | `50 00` | 8.0 °C | defined |
| External temperature | `35` | `0c 00` | `5a 00` | 9.0 °C | defined, `OutsideTemp` |
| Supply temperature heat exchanger | `35` | `0d 00` | `00 80` | empty | no value |
| PWM mixer pump | `35` | `85 02` | `00 00` | 0 % | the only register of the module box that answers |
| H1 input, mixer pump, mixer open, mixer closed (boxes) | `35` | `29 0a`, `52 00`, `56 00`, `57 00` | `00 80` each | greyed, not ticked | no value: four registers, four boxes |

The module box (H1 input, pump, mixer) is read **at the room unit `35`**, not at a heating
module: four of its five registers answer "no value" there. The window of the single-circuit
unit showed no such box in this pass. On 2026-11-19 the same box sat in the other window and
was read at module `52`, with values. This pass therefore adds nothing on `52 00`, `56 00`,
`57 00`, `85 02`, `29 0a` of the modules.

**Engineer HC2** (18:34), 26 registers on `75`, 1 on module `51`

| No. | Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|---|
| 317 | Heating circuit type | `75` | `73 09` | `03 00` | radiator 75 °C | defined |
| 319 | Control variation | `75` | `41 01` | `01 00` | weather compensated | defined |
| 331 | H1 function | `75` | one of `5b 0a`, `14 06`, `1a 01` | `00 00` | "0 Standby with frost protec…" | ambiguous, as on `f5` |
| 325 | External sensor correction | `75` | `1f 0c` | `00 80` | empty | no value |
| 361, 362 | Min, max supply temperature | `75` | `2b 01`, `28 00` | `50 00`, `ee 02` | 8.0, 75.0 °C | defined |
| 363 | WW operation | `75` | `23 00` | `02 00` | parallel | defined |
| 364 | Boiler excess over the mixed circuit | `75` | `11 01` | `14 00` | 2.0 K | defined |
| 365 | Mixer parameter | `51` | `8f 01` | `50 00` | 8.0 | defined |
| 366, 367, 368, 357 | Frost protection, pump speeds, speed variation | `75` | `00 0a`, `30 01`, `2f 01`, `21 0c` | `00 80` each | empty | no value |
| 370 | Delay WTC | `75` | one of `5b 0a`, `14 06`, `1a 01` | `00 00` | 0 s | ambiguous |
| 371 | Screed function | `75` | one of `5b 0a`, `14 06`, `1a 01` | `00 00` | off | ambiguous |
| 372, 482–491 | Screed day, temperature, programme | `75` | `12 0a`, `bb 01`, `bc 01`, `9c 08`–`a2 08` | `00 80` each | 0 / 10.0 / 25.0 … 3, as on `f5` | no value; fillers |
| 389 | Room thermostat | `75` | among `1c 0a`, `2a 01` | `00 80` | empty | no value |

- **`1f 0c` and field 325.** The tab of circuit 2 reads `1f 0c` at the room unit (`75`): no
  value, field empty. The tab of circuit 3 reads it at the module (`52`): 0, field "0.0 K".
  The other register read at `52` for that tab and answering 0, `ae 06`, is also read for the
  Engineer HC tab of `35` (no value there), which has no field 325. So 325 follows `1f 0c`;
  the catalogue names it the same. Scale and sign are not shown by a zero.
- The three zeros `5b 0a`, `14 06`, `1a 01` read the same on `75` and `f5` and the three
  fields show the same on both: the second and third circuit do not separate them.
- `2b 01` (80) is the minimum flow temperature and `8f 01` (80, at the module) the mixer
  parameter: the tab of `35` shows 341 with `2b 01` and has neither field 345 nor a read of a
  module.

**Configuration** (18:35)

| Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|
| P315 Type | | | | "HC-Mixer" | no register |
| Pump | `35` | one of `59 03`, `fb fd` | `00 80` | empty | no value: two registers, two empty fields |
| External sensor | `35` | `0c 00` | `5a 00` | "available" | the only register read again when the tab opened; see below |
| Voltage | `35` | one of `59 03`, `fb fd` | `00 80` | empty | no value |
| Version EM | `35` | `99 01`, `9a 01` | `47 01`, `1a 00` | 327.26 | defined, `VersionMajor`, `VersionMinor`: the room unit's own version, not the module's (372.03) |
| Version RS | `35` | `99 01`, `9a 01` | as above | 327.26 | defined |
| P335 Config FS | `35` | `10 00` | `02 00` | internal room sensor | unique (the only 2) |

- **`59 03` / `fb fd`: not answered by this pass.** Here the tool asked the room unit, both
  read "no value", both fields are empty. The pairing rests on 2026-11-19, when the same
  fields were read at module `52`: `fb fd` = 2, `59 03` = 0, shown as voltage "automatic, off"
  and pump "multi-stage". With the catalogue's lists (voltage: manual off, manual on, auto
  off, auto on; pump: stepped, PWM) 2 can only be the voltage and 0 the pump, so `fb fd` is
  "Voltage" and `59 03` is "Pump". The 2026-11-19 record had guessed `fb fd` as the circuit
  type; that guess does not hold against the lists.
- **External sensor** follows `0c 00`: 9.0 at `35` and "available" here; -100.0 at `52` and
  "not available" on 2026-11-19.
- The same tab on `f5` (18:32) shows only the version and P335: `10 00` = `02 00`, internal
  room sensor.

**Engineer HC** (18:36) and **User** (18:36), both on `35`

| No. | Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|---|
| 316 | Heating circuit type | `35` | `73 09` | `02 00` | radiator 60 °C | defined |
| 318 | Control variation | `35` | `41 01` | `01 00` | weather compensated | defined |
| 341, 342 | Min, max supply temperature | `35` | `2b 01`, `28 00` | `50 00`, `ee 02` | 8.0, 75.0 °C | defined |
| 343 | WW operation | `35` | `23 00` | `02 00` | parallel | defined |
| 381, 385 | Reducing operation, type of construction | `35` | `28 01`, `32 01` | `01 00` each | reduce, empty | ambiguous, as on `f5` |
| 382 | Frost protection limit | `35` | `be 02` | `00 00` | 0 | defined |
| 383 | Start optimisation, maximum | `35` | `10 01` | `03 00` | 45 min | defined; quarter hours |
| 384 | Start optimisation, actual | `35` | `3b 01` | `18 00` | "--", greyed | 24, as on `f5` |
| 388, 390, 508, room influence I | | `35` | among `1c 0a`, `15 01`, `0f 01`, `71 09`, `af 06`, `ae 06`, `2a 01` | `00 80` each | empty | no value |
| 112 | Normal room temperature | `35` | `05 00` | `d2 00` | 21.0 °C | defined, `RoomNormalTemp` |
| 113 | Reduced room temperature | `35` | `08 00` | `8c 00` | 14.0 °C | defined, `RoomSetbackTemp` |
| 114, 115, 116 | Reduction on solar yield, normal and reduced flow setpoint | `35` | among `81 00`, `29 01`, `2a 01` | `00 80` each | empty | no value |
| 117 | Gradient | `35` | `0e 01` | `be 00` | 19.0 | defined, `GradientCurve` |
| 118 | Room frost protection | `35` | `14 0a` | `50 00` | 8.0 °C | defined, `RoomFrostProtectionTemp` |
| 119 | Summer/winter change-over | `35` | `16 01` | `96 00` | 15.0 °C | defined, `SummerWinterChangeOverTemp` |
| 141 | Start of holiday | `35` | `1b 01`, `1c 01`, `1d 01` | `1b 00`, `0b 00`, `1a 00` | 27, Nov, 26 | defined |
| 141 | End of holiday | `35` | `1e 01`, `1f 01`, `20 01` | `1b 00`, `0b 00`, `1a 00` | 27, Nov, 26 | defined |
| 142 | Holiday temperature level | `35` | `3d 01` | `00 00` | frost protection | defined |

The third holiday register (26) is shown as the year "26", and the date is displayed only
when it is not 0: this agrees with section 8 of the on-site record (the period was set to
27.11.26 on the display at 18:14).

`28 01` and `32 01`: the room-unit displays of the same evening show 501 "Réduit" and 504
"léger" on both units; in the catalogue's lists both texts are item 1 (reduced operation:
frost protection, setback; construction: heavy, light). Two registers reading 1 for two
settings at item 1: still not separated.

**Process values again, the unit in standby by its H1 input** (18:50)

| Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|
| Type of operation | `35` | `12 01` | `0b 00` | (covered) | 11 in standby as in setback |
| Room set point | `35` | `12 00` | `50 00` | (covered) | 14.0 → 8.0 |
| Supply set point, current heat demand | `35` | `04 00`, `02 00` | `96 00` each | 15.0 °C | defined; share 150 |
| Supply set point (H. circ. 2) | `75` | `04 00` | `96 00` | 15.0 °C | defined; shares 150 |
| Supply temperature (H. circ. 2) | `75` | `0f 00` | `00 80` | (covered) | no value: asked at the room unit, the flow sensor is on module `51` |
| Warm water set point | `35` | `03 00` | `00 80` | empty | no value |

The window was half covered by another one: of this tab only four value boxes are visible
(15.0, empty, 15.0, 8.0), and which box belongs to which caption is read from their order,
not from an unobstructed screen. The rows for circuit 2 and the hot-water setpoint were not
on the screen at 18:32.

### 3. Boilers `08` and `18`

**Heating specialist**, boiler A 18:37, boiler B 18:43. Five `50 00` reads each:

| Message | Request | Answer, boiler A | Answer, boiler B |
|---|---|---|---|
| `InstallerParameters1` | `df b2 1b` | `00 50 08 44 00 0c 0a 02 3c 00 28 5c 25` | the same |
| `InstallerParameters2` | `e3 b2 27` | `00 19 e0 78 78 01 21 17 17 64 32 32 64` | the same |
| `InstallerParameters3` | `f7 b2 33` | `00 62 25 14 28 19 01 3c 1e 50 0a 17 17` | the same |
| `InstallerParameters4` | `fb b2 3f` | `00 64 64 03 09 08 0d 21 a1 41 22 a7 19` | the same |
| `InstallerParameters5` | `ab 62 4b 02 44 02 37` | `00 c2 01 15 55 0c 4b b8 0d 19` | `00 c2 02 15 45 0c 4b c8 0d 19` |

Every byte equals the read of 2026-11-22 (`evidence/bc-installer-parameters.md`). Blocks 1 to
4 are identical on both boilers; block 5 differs in `0x4c` (1 / 2, the address), `0x4e`
(`55` / `45`, bit `0x10`, the external sensor: "yes" on A, "no" on B, where P20 and P23 are
greyed) and `0x51` (`b8` / `c8`, the checksum of the block).

The screens show the values of 2026-11-22 on both boilers. Position of the parameters asked
for, by value alone, then with the symbol the developer window printed for the byte
(`evidence/service-tool-ui-exploration.md`, "NFS-Paras"):

| Parameter | Shown | Bytes holding that value | With the symbol | Status |
|---|---|---|---|---|
| P20 external sensor correction | 0 K | `0x1e`, `0x23` | `0x23` `TAUSS_KORREKTUR` | ambiguous by value (two zeros, shared with P34); the symbol decides |
| P34 burner stop/start block | 0 min | `0x1e`, `0x23` | `0x1e` `TBRMINOFF` | ambiguous by value; the symbol decides |
| P41 pump run-on, heating | 1 min | `0x2b`, `0x38` | `0x38` `PNL_HZ` | defined (`PumpRunOnHeating`); by value it shares 1 with `0x2b` and with P71 |
| P70 service interval | 4000 h | `0x24`, `0x36` (40, × 100) | `0x24` `WARTUNGSINTERVALL` | defined (`ServiceInterval`); by value it shares 40 with `0x36` |
| P71 eBUS feed | 1 | `0x2b`, `0x38` | neither (`NG_DGESCHW`, `PNL_HZ`) | no byte found; probably a bit of an option byte |
| P23 system frost protection | 5 °C | none as a byte; a nibble 5 in several, for instance `0x34` (`25`), `0x4d` (`15`), `0x4e` (`55` / `45`) | none | no byte found; nibble candidates only |
| P32 switching difference | 4 °C | none as a byte; a nibble 4 in several, for instance both of `0x1d` (`44`), `0x47` (`41`), `0x35` (`14`) | `0x1d` `HZ_HYS` | no byte found; a nibble of `0x1d` by the symbol, which one is open |
| P43 pump control function | 4 | as P32 | none | no byte found |
| P49 pump control interval | 4 s | as P32 | `0x34` `PU_TAKT` reads `25` (37) | no byte found; the symbol's byte does not hold 4 |
| P47 temperature difference control | 2 K | `0x21` (2); a nibble 2 in several, for instance `0x33` (`62`), `0x48` (`22`), `0x4b` (`c2`) | `0x33` `PUHZ_DT_REG` | ambiguous: one whole byte (`HZ_KTND` by its symbol, a controller constant) and nibbles |
| P40 continuous run of the pump | 0 | any zero bit | none | no byte found |

Later the same evening the operator changed P 41, P 49 and P 32 by one step on the display of
boiler B and set them back; the bytes are in `on-site-displays-2026-11-29.md`, section 13
(`0x38`, low nibble of `0x33`, low nibble of `0x1d`). For this pass alone: nothing
goes beyond the 2026-11-22 record: both boilers are set alike, so no parameter
shows its byte by a difference. The whole bytes that are already fields stay; the packed ones
need a boiler with another setting.

**Process values WTC** (18:39, 18:41): the tab stayed empty and no request was sent. **End
user** (18:41): empty, with an error box of the tool.

**Statistic** (18:41, boiler A). The counter fields stayed empty. Shown: I44 "1.0", I45
"11.0e", I46 "-19752", P70 "4000". Reads:

| Request (`50 00`) | Answer | Content |
|---|---|---|
| `9c 06 01 72 e6 06 00 02 24` | `00 97 55 01 1d 4f 5e dd 02 28` | `Counters`: 87 447 h, burner 20 253 h, 187 742 starts; then `0x24` = 40 |
| `a5 06 03 12 05` | `00 4d 27` | two bytes at `0x0305`: `4d 27` = 19 751, high byte first |
| `a6 06 01 92 d2`, `a8 06 01 92 dc`, `bc 06 01 92 c8` | (fault and event counters) | as defined |
| `50 22` `a9 01 00 9a 01` | `00 00 11 04` | two registers in one read: `01 00` = 0, `9a 01` = `11 04`; not paired with I44 / I45 |

- **I46 = -19752**: the same number as on 2026-11-16, while the burner hours went from 20 186
  to 20 253. It is not a count of hours: it is the bitwise complement of the word at `0x0305`
  (19 751, unchanged), as `evidence/service-tool-log.md` found. The hours since the last
  service are 20 253 - 19 751 = 502; `BurnerServiceHours` (not read in this pass) should give
  500.

### 4. System manager `15`

**Process values** (18:44)

| Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|
| H1, MFA 2, VA (boxes) | `15` | among `28 0a`, `8e 0a`, `f0 fd` | `00 00` each | not ticked | ambiguous: three zeros, three boxes |
| MFA 1 (box) | `15` | `f2 fd` | `01 00` | ticked | unique among the four state registers |
| Control voltage, control current | `15` | among `a9 01`, `aa 01` | `00 00` each | 0.0 V, 0.0 mA | ambiguous |
| Set temperature system | `15` | `02 00` | `b7 01` | 43.9 °C | defined, `HeatDemandTemp` |
| De-couple temperature B22 | `15` | `0d 00` | `ec 01` | 49.1 °C | defined, `DeCoupleTemp` (polled: 49.2 in the snapshot) |
| De-couple temperature B24 | `15` | `40 0a` | `f5 01` | 50.0 °C | defined, `PlateExchangerPrimaryTemp` (50.1 in the snapshot) |
| DHW set value, DHW temperature | `15` | `03 00`, `0e 00` | `50 00`, `25 01` | empty on the photograph | defined; not compared |
| Error code | `15` | `01 00` | `00 00` | empty | defined, `ErrorStatus` |
| Operation mode | `15` | `12 01` | `0b 00` | "Automatic" | 11; not defined on the manager |
| Min. limit of the operating range | `15` | `eb fd` | `1e 00` | 30 % | defined, `ModulationMin` |
| Current rating, boiler A / B | `08`, `18` | `50 00` `1a 03 b2 01 21 01 25 01 65 01 6a` | `00 1d 40 80 00 d8` / `00 00 40 80 00 d8` | 72.5 kW / 0.0 kW | first byte: load, 29 % of 250 kW = 72.5 |

The current rating is the load byte of each boiler (the XRAM byte of `Operation`) times the
nominal rating; A and B differ, which pairs it.

**Engineer HC** (18:45)

| No. | Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|---|
| 521 | Output MFA 1 | `15` | one of `f3 fd`, `ef fd` | `03 00` | feeder pump | ambiguous: both read 3 |
| 522 | Output MFA 2 | `15` | one of `a4 fd`, `ed fd` | `02 00` | circulation pump | ambiguous: both read 2 |
| 523 | Output VA | `15` | `f1 fd` | `01 00` | DHW pump | unique item, see below |
| 524 | Input H1 | `15` | one of `f3 fd`, `ef fd` | `03 00` | standby of the system | ambiguous |
| 525 | Special level | `15` | `ee fd` | `00 80` | empty, greyed | no value (the only one) |
| 526 | Input N1 | `15` | `c2 fd` | `00 00` | 2–10 V | unique item, see below |
| 531 | Sequence change mode | `15` | one of `a4 fd`, `ed fd` | `02 00` | by time | ambiguous |
| 532 | Change-over time | `15` | `ec fd` | `32 00` | 50 h | defined, `ChangeOverTime` |
| 533 | Boiler sequence 1 | `15` | `ca fd`, `cb fd` | `00 00`, `01 00` | a, b | defined, `BoilerSequence1First`, `…Second` |
| 535, 536 | Modulation min, max | `15` | `eb fd`, `ea fd` | `1e 00`, `50 00` | 30 %, 80 % | defined |
| | Type of operation | `15` | `12 01` | `0b 00` | automatic | 11 |
| 534, 537–540, 551–553, 561, 562, 593, 594 | Sequence 2, blocking time, continuous temperature, controller, de-couple, calorifier, summer time | | | | b, a / 1 min / 10.0 / 100 / 100 / 6.0 / 8.0 / 78.0 / 1.0 / 2.0 / 29 Mar / 25 Oct | **no read in the snapshots**, see below |

- **The six function registers** `a4 fd`, `c2 fd`, `ed fd`, `ef fd`, `f1 fd`, `f3 fd` read
  2, 0, 2, 3, 1, 3, as on 2026-11-19. A choice field shows a text, so a pairing needs the
  position of the text in its list (catalogue). Shown: feeder pump = item 3 of the output
  list, circulation pump = item 2, DHW pump = item 1, standby of the system = item 3 of the H1
  list, 2–10 V = item 0 of the N1 list, by time = item 2 of the mode list. Item 1 and item 0
  are each shown once and read once: **`f1 fd` is the function of output VA, `c2 fd` the type
  of input N1.** Items 3 and 2 are each shown twice and read twice: `f3 fd` / `ef fd` (MFA 1
  or H1) and `a4 fd` / `ed fd` (MFA 2 or sequence change mode) stay ambiguous. A hint, not a
  proof: `f0 fd` and `f2 fd` are the states of VA and MFA 1, so `f1 fd` and `f3 fd` would be
  their functions in the same order; and the catalogue gives `f3 fd` MFA 1, `ef fd` H1,
  `a4 fd` MFA 2, `ed fd` the mode. All six are consistent with it.
- **Fifteen registers missing.** The table of 2026-11-19 lists 28 registers for this tab.
  Thirteen are in the snapshots of this pass (ten new, three shared with the first tab); `25 00`, `9e 02`,
  `9f 02`, `e2 fd`, `e3 fd`, `e6 fd`–`e9 fd`, `de fd`–`e1 fd`, `d4 fd`, `d5 fd` are not, in
  any snapshot, although their fields show the values of 2026-11-19. Either the tool filled
  them without reading (it was relaunched five minutes earlier), or the capture missed them.
  Not explained.

**Engineer DHW** (18:45)

| No. | Label | Slave | Register | Raw | Shown | Status |
|---|---|---|---|---|---|---|
| | DHW variation | `15` | `35 01` | `00 80` | empty | no value (the only one) |
| 572 | DHW normal setpoint | `15` | `13 00` | `f4 01` | 50.0 °C | defined, `DHWSetpoint` |
| 573 | DHW reduced setpoint | `15` | `8a 02` | `50 00` | 8.0 °C | defined, `DHWSetbackTemp` |
| 574 | DHW maximum | `15` | `81 01` | `58 02` | 60.0 °C | ambiguous by value: shares 600 with `87 05` and `b1 09`, both defined |
| 575 | DHW switching difference | `15` | `40 01` | `ce ff` | -5.0 K | defined, `DHWSwitchDiff` |
| 576 | DHW excess | `15` | `2d 00` | `64 00` | 10.0 K | defined, `DHWExcessTemp`; shares 100 with `f2 13` |
| 577 | DHW load time | `15` | `80 01` | `00 00` | off | defined, `DHWLoadTime` |
| 578 | Max load during DHW | `15` | `f2 13` | `64 00` | 100 % | ambiguous by value: shares 100 with `2d 00`, defined |
| 579 | Legionella function | `15` | `01 01` | `01 00` | Monday | defined, `DHWLegionellaDay` |
| | Solar recovery with legionella (box) | `15` | `f1 13` | `00 00` | not ticked | ambiguous by value: shares 0 with `f3 13`, `80 01`, both defined |
| 580 | Legionella setpoint | `15` | `87 05` | `58 02` | 60.0 °C | defined, `LegionellaSetpoint` |
| 581 | Legionella time | `15` | `f4 fd` | `22 00` | 08:30 | defined, `LegionellaStartTime` (34 quarter hours) |
| 582 | Circulation with legionella (box) | `15` | `f3 13` | `00 00` | not ticked | defined, `CircWithLegionella` |
| 583 | Circulation time | `15` | `b1 09` | `58 02` | 10:00 min | defined, `LegionellaCirculationTime` (600 s) |

`81 01`, `f2 13`, `f1 13` are each the one register left once the defined ones are taken out:
the same elimination as on 2026-11-19, with the same values.

**DHW programme** (18:46) and **Circulation programme** (18:47)

| Days shown | Slave | Register | Raw | Shown |
|---|---|---|---|---|
| Monday, Tuesday, Thursday, Friday, time 1 | `15` | `10 17`, `20 17`, `40 17`, `50 17` | `40 24` | 09:00 on, 16:00 off |
| Wednesday, Saturday, Sunday, time 1 | `15` | `30 17`, `60 17`, `70 17` | `80 80` | empty |
| all days, times 2 and 3 | `15` | `11 17`–`72 17` | `80 80` | empty |
| circulation, all days, times 1 to 3 | `15` | `10 1a`–`72 1a` | `80 80` | empty |

Register `<day><slot> 17`: day 1 (Monday) to 7, slot 0 to 2; first byte the end, second the
start, in quarter hours (`40` = 16:00, `24` = 09:00). The empty Wednesday between four filled
days fixes the day digit. The manager is not defined with these programmes.

**Configuration** (18:47): group 512 "#A 250 /HA", "#B 250 /H"; group 513 empty, "DHW KA",
"--", empty; group 514 "#1" and "#3". Read: `10 00` = `4c 00` (76, `ConfigStatus`), `76 00`
and `78 00` = `18 fc` (-100.0 each, no buffer sensor; ambiguous between the two).

**"System heat control"** (entry of the manager at `f6`, 18:50): heating demand 15 / 17 / 37
for circuits 1 to 3, release of heating ticked on circuit 3 only, release of hot water on the
three, system setpoint 44, hot-water setpoint 8. One request: `ff f6 09 02 03 03 00 02` /
`02 50 00` (80, shown as 8). Everything else on the window comes without a request, as on
2026-11-19.

## Result

Newly attributable, candidates, read only (each still to be read from ebusd before a
definition):

| Device | Register | Meaning | Codec | Rests on |
|---|---|---|---|---|
| room unit | `3b 01` | start optimisation in effect | UIN, min; `ff ff` = none | 24 on two units, the room-unit display "00:24 h", the catalogue |
| heating module | `1f 0c` | outside sensor correction | tenths of K by the catalogue; only 0 seen | field empty where the register has no value, 0.0 where it reads 0; the catalogue |
| heating module | `fb fd` | "Voltage" (2 = automatic, off) | UIN, list of four | values of 2026-11-19 against the catalogue's lists |
| heating module | `59 03` | "Pump" (0 = stepped) | UIN, list of two | the same |
| system manager | `f1 fd` | function of output VA (1 = DHW pump) | UIN, list | the only item 1 shown and read |
| system manager | `c2 fd` | type of input N1 (0 = 2–10 V) | UIN, list | the only item 0 shown and read |
| system manager | `f2 fd` | state of output MFA 1 | UIN, 0 / 1 | the only box ticked, the only 1 |
| system manager | `10 17`–`72 17`, `10 1a`–`72 1a` | hot-water and circulation programme held by the manager | as the room-unit programmes | four days shown and read alike, on two dates |

A correction to an existing definition, for the definitions session to decide:
`SwitchOnRuntime` (`10 01`) counts quarter hours (3 = 45 min on two units and two dates;
display range 00:15 to 04:00), not minutes, and its bound is then 16, not 10.

Still ambiguous, and what would separate each:

| Registers | Fields | Why | What separates |
|---|---|---|---|
| room unit `28 01`, `32 01` | reducing operation (501 / 381), type of construction (504 / 385) | both 1 on both units; both display texts are item 1 | one of the two settings changed on a room-unit display by the operator, then one read |
| room unit `5b 0a`, `14 06`, `1a 01` | H1 function, delay of the boiler, screed function | all 0 on `75` and `f5` | a non-zero delay or another H1 function set on a display; the catalogue names them in this order |
| manager `f3 fd`, `ef fd` | function of MFA 1, of input H1 | both 3 | another installation, or one of them changed by the operator |
| manager `a4 fd`, `ed fd` | function of MFA 2, sequence change mode | both 2 | the same |
| manager `28 0a`, `8e 0a`, `f0 fd` | states of H1, MFA 2, VA | all 0 | a read while one of them is on (the circulation or hot-water pump running) |
| manager `a9 01`, `aa 01` | control voltage, control current | both 0 | a signal on input N1 |
| manager `76 00`, `78 00` | buffer top, bottom | both -100.0 | a fitted sensor |
| manager `81 01`, `f2 13`, `f1 13` | DHW maximum, max load during DHW, solar with legionella | each shares its value with a defined register; paired by elimination only | a setting changed, or a read on another installation |
| modules `56 00`, `57 00`, `29 0a`, `85 02` | mixer open, mixer closed, H1, pump PWM | not read at a module in this pass | the module box shown for a module with the mixer moving |
| boiler P23, P32, P40, P43, P47, P49, P71 | | no whole byte holds the value; nibbles and bits | a boiler set differently |

## Equipment

Two WTC-GB 250 (automat software 11.0e, scan 1104 / 0501), WCM-KA 3.0 (266.18), two WCM-EM
(372.03), two WCM-FS (327.26): one for circuits 1 and 2 (`35`, `75`), one for circuit 3
(`f5`). Vendor service tool, build 5.5.19b, on a service PC with the vendor's bus interface
(source `ff`). Bridge with ebusd 26.1 and definitions 1.3.1, listening.

## Date

2026-11-29, 18:27 to 18:50.

## Not verified

- **Reading the photographs.** A value was read from a photograph of a screen; small greyed
  fields (the screed programme, the "--" of 384) are at the limit of legibility. The right
  half of the manager's process tab (hot-water fields) could not be read.
- **Snapshot against screen.** A snapshot holds the last answer per request. Polled values
  moved between the photograph and the snapshot (B22: 49.1 on screen, 49.2 in the snapshot).
- **The fifteen registers missing on the manager's Engineer HC tab**: not explained. The log
  of ebusd for 18:44 to 18:46 would tell whether the requests were on the bus.
- **`3b 01`**: one value (24) on one evening; that it follows the display's "Réel" figure when
  that changes is not seen. Why the tool shows "--" for it is not known.
- **`1f 0c`**: the pairing rests on an empty field against a zero; no non-zero correction was
  seen, so neither scale nor sign.
- **`fb fd` / `59 03`**: the values are those of 2026-11-19; not read at a module in this
  pass. "P315 Type" and what fills it: no register found.
- **`SwitchOnRuntime`**: the factor rests on the tool's display and on the range of the
  room-unit display; no value other than 3 was read against a screen.
- **Captions.** The tool numbers the settings of the room unit 316 to 390 where the unit's own
  display uses 313 to 316, 401 to 470 and 501 to 504 (on-site record, section 3). The two
  numberings are not mapped here beyond the rows above.
- **Histories, Heating 1 to 3, Manufacturer, Error history**: not opened in this pass.
- Nothing in this record was read from ebusd's own address.
