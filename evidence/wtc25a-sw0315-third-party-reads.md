# WTC 25-A with automat software 03.15: scan and first reads from another installation

## What

Read-only results that the owner of a gas WTC 25-A posted on `aghulas/weishaupt-ebus#8`
(2026-12-16 10:55 UTC), in answer to the checks proposed on `john30/ebusd-configuration#616`
the same morning. **Every row below is third-party data, read on another installation** with the
reporter's own ebusd and definitions (not a release of this project), from ebusd's address `31`.
Nothing was sent from here. By rule 3 of `AGENTS.md` these reads confirm or question definitions
that exist; they add none on their own.

The installation, as the reporter describes it: WTC 25-A gas boiler (automat software 3.15),
WCM-EM 2.0 mixer module (software 23.05), WCM-FS room unit (software 196.33), WRSol 2.0 solar
module (software 2.51), WES 900-C tank. No system manager.

Reply sent on the issue the same day (2026-12-16): the cause of the failed reads (section 3), the
commands to repeat, and questions on the `50 0a` byte of section 5.

## 1. Scan

`ebusctl scan result`, as posted:

| Slave | Manufacturer | Ident | SW | HW | Device |
|---|---|---|---|---|---|
| `08` | Kromschroeder | `W ` | `0315` | `0301` | the boiler automat |
| `0c` | – | `??` | – | – | unknown; a master `07` is also seen |
| `15` | TEM | `19146` | `2522` | `1112` | the WRSol 2.0 |
| `35` | Kromschroeder | `W ` | `9633` | – | the WCM-FS (196.33), first circuit address |
| `51` | Kromschroeder | `W ` | `2305` | – | the WCM-EM 2.0 (23.05) |
| `75` | Kromschroeder | `W ` | `9633` | – | the WCM-FS, second circuit address |
| `f6` | Kromschroeder | `WWST?` | `0315` | `0301` | the boiler automat's second participant |

Masters seen by ebusd: `00`, `03`, `07`, `10`, `30`, `31` (ebusd), `70`, `f1`.

- **`f1` / `f6` is the boiler automat**, not the room unit the reporter first named there: `f6`
  answers with the automat's own software and hardware. Same on the other WTC 25-A with software
  `0315/0301` on record, where `f6` answers `WWST1`
  ([second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md)).
- **The WCM-FS answers at `35` and `75`**, with masters `30` and `70`: the addresses of
  `35.w.fs1` and `75.w.fs2`. Its software `9633` is the 196.33 the reporter reads on the unit.
- **Two WRSol 2.0 with the same versions answer with different idents**: `19146` here, `17929`
  on another installation with the same software `2522` and hardware `1112`, which a vendor-tool
  `ControllerMap.ini` maps to a WRSol 2.0, version 2.51
  ([third-party-forum-and-repositories.md](third-party-forum-and-repositories.md)). Whether the
  ident is per unit or per variant is not known; either way a file keyed on one ident would miss
  the other, so it would be selected by software (section 6).
- **`0c` with master `07`**: the same pair is on four installations of the forum record, there
  with manufacturer `ff`; what device it is nobody knows.

## 2. Register reads `50 22`: room unit `35` and module `51`

All requests were sent with `ebusctl hex -n` (section 3), so each carried one data byte more
than our files send; the answers have four data bytes where ours have two. In every answer the
last two bytes, low byte first, give the value the reporter reads on the display.

| Slave | Request ID | Our message | Answer as posted | Last two bytes | Display |
|---|---|---|---|---|---|
| `35` | `ec 11 00` | `fs1` `RoomTemp` | `00 80 ca 00` | 20.2 °C | 20.2 |
| `35` | `08 12 00` | `fs1` `RoomSetpointTemp` | `00 80 c8 00` | 20.0 °C | 20.0 |
| `35` | `09 12 01` | `fs1` `OperatingMode` | `00 80 0b 00` | 11, `HeatingProgram1` | not found by the reporter |
| `35` | `70 05 00` | `fs1` `RoomNormalTemp` | `00 80 c8 00` | 20.0 °C | not found by the reporter |
| `35` | `cd 0e 01` | `fs1` `GradientCurve` | `00 80 96 00` | 15.0 | 15.0 |
| `51` | `90 0f 00` | `em2` `SupplyHCTemp` | `00 80 7d 01` | 38.1 °C | 38.1 ("supply #2") |
| `51` | `2c 04 00` | `em2` `SupplyHCSetTemp` | `00 80 86 01` | 39.0 °C | not found by the reporter |
| `51` | `09 12 01` | `em2` `OperatingMode` | `00 80 0b 00` | 11, `HeatingProgram1` | not found by the reporter |

The same register by the other service, `09 02` (register `0x0011`, two bytes), answered
`00 80`, that is `0x8000`, no value. With the extra byte the address and length of that request
were shifted (section 3), so this says nothing yet about whether the room unit answers `09 02`.

Program selector 11 on both the room unit and the module, the same value the three room units
of the test site read under heating program 1 ([operating-mode.md](operating-mode.md)).

## 3. Why the boiler did not answer: `ebusctl hex -n`

`ebusctl hex -n ZZPBSB[DD]*` makes ebusd compute the length byte itself (`MainLoop::parseHexMaster`
in `src/ebusd/mainloop.cpp` of ebusd: with `-n` the length is the number of bytes after `ZZ PB
SB`, and every byte from there on is sent as data). The strings proposed on #616 already held
the length byte, so it went out as an extra first data byte:

| Proposed | Sent in fact | Result |
|---|---|---|
| `35 50 22 03 ec 11 00` | `31 35 50 22 04 03 ec 11 00` | answered, four bytes (section 2) |
| `08 50 00 03 e3 b2 27`, `f7 b2 33`, `fb b2 3f` | `31 08 50 00 04 03 e3 b2 27` … | read timeout, three times |
| `08 50 03 01 1e`, `14`, `9f` (P30, P20, i31) | `31 08 50 03 02 01 1e` … | `06 30 ff 49 0b 00 00`, the same for all three |

- **Memory reads**: the `03` sits where the automat expects the check byte. A memory read with a
  wrong check byte gets no answer from an automat with software `0315` on the other installation
  either ([second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md), "A wrong check
  byte on a memory read").
- **Display slots**: three different slots gave one answer, so the automat did not read the slot
  from the byte that carried it; most likely it took the `01` as the slot. The answer is not
  decoded here. The same request, `31 08 50 03 02 01 1e`, is the one definitions 3.1.0 to 3.2.2
  send for `SupplyMinTemp`: their ID carried the `01` too (section 8).
- **Room unit and module** answered despite the extra byte, with the right values in the last two
  bytes. How they parse a four-byte request is not known; the `00 80` in front is taken as part
  of the same artefact until a read without `-n` shows two bytes.

None of these reads is evidence about the `0315` memory layout or display slots. The reporter
was asked to repeat them without `-n`. The commands proposed on #616 carried the length byte and did not
say to leave out `-n`: the mistake was in the instructions, not in the reads.

## 4. What release 3.0.2 would load for this scan

Checked against the file names in `weishaupt-ebusd-config-3.0.2.tar.gz` and the selection in
`src/ebusd/scan.cpp` (lines 452–487): a file loads when address, software and hardware match;
an ident in the name must match the scan's; among candidates the longest ident match wins, then
the longer name.

| Slave | File loaded | Note |
|---|---|---|
| `35`, `75` | `kromschroeder/35.w.fs1.csv`, `75.w.fs2.csv` | no software condition |
| `51` | `kromschroeder/51.w.em2.csv` | no software condition |
| `08` | `kromschroeder/08..hc.csv` | the upstream Wolf boiler file: `08.w.bc1.SW1104` and `08.w.ob.HW5103` do not match `0315`/`0301` |
| `15` | none | the archive has no `tem/` folder |
| `f6` | none | the `50 0a` broadcast decodes with `KaStatus` of the common broadcast file |

Not tested with ebusd (no injected scan answer as in [bc-automat-software.md](bc-automat-software.md)).
With the 3.1 lot, `08` loads `08.w.ga315.SW0315`, `15` loads `tem/15..sol.SW2522`, and the
broadcast decodes as `ga315/Status`; that selection was run in ebusd (section 7).

## 5. Status broadcast `50 0a`, burner off

One broadcast as logged by the reporter's ebusd (no CRC in the log line), with the panel values
read at the same time:

```text
f1 fe 50 0a 0d 01 00 07 00 00 4e 60 68 00 0b f6 0b 08
```

Decoded here by hand with the layout of `KaStatus` of the broadcast file (release 3.0.2, model
`Status` of `wtc_inc.tsp`):

| Byte | Raw | Field | Value | Panel |
|---|---|---|---|---|
| 0 | `01` | status byte | 1 | |
| 1 | `00` | `OperatingPhase` | 0 | burner off |
| 2 | `07` | `Ukn2_1`–`Ukn2_3` set, flame and valves off | | |
| 3 | `00` | no bit set | | |
| 4 | `00` | `Load` | 0 % | |
| 5 | `4e` | `SupplyTemp` (half degrees) | 39.0 °C | "boiler 39" |
| 6 | `60` | `FlueGasTemp` (whole degrees) | **96 °C** | – |
| 7 | `68` | `DHWTemp` (half degrees) | 52.0 °C | "warm water 52.0" |
| 8–9 | `00 0b` | `OutsideTemp` | 11.0 °C | 11.0 (max 12.0, min 10.0) |
| 10–11 | `f6 0b` | `OutsideWeightedTemp` | 11.96 °C | |
| 12 | `08` | `SupplySetTemp` | 8 °C | |

The panel also showed "Calorifer 48.0" and "supply #2 34.7". Byte 6 read in half degrees is
48.0, the "Calorifer" value; read as whole degrees it is 96 °C with the burner off and the boiler
at 39 °C, which is not plausible for flue gas. This is one data point: it questions the scale and
the name of byte 6 on a WTC 25-A without a manager, and settles neither. On the WTC-GB here the
byte is always `ff`; the other two values seen on WTC-A boilers are in
[third-party-typespec-conversion.md](third-party-typespec-conversion.md) (`66`, burner firing)
and the forum record. Asked: which screen shows "Calorifer", and two or three broadcasts while
the burner fires, with the flue-gas value the boiler shows at the same moment.

*Update, same day:* together with the values of three other installations, this telegram led to
reading byte 6 as a storage tank temperature in half degrees from definitions 3.1
(`StorageTemp`, in `KaStatus` and in `GasAStatus` of section 7), where 3.0.2 showed 96 °C;
[boiler-status-byte6.md](boiler-status-byte6.md) holds the argument. Which display "Calorifer"
belongs to stays open.

## 6. Consequences, proposed

1. **`35.w.fs1`, `75.w.fs2`, `51.w.em2`**: the values of section 2 agree with the displays, but
   the requests carried an extra byte (section 3), so they are not taken as evidence for these
   files; no change. A read without `-n` would be.
2. **A file for automat `0315`** (`08.w.<circuit>.SW0315`): done in 3.1 on the other `0315`
   boiler's memory block and display slots (section 7); from this installation only the status
   broadcast. The repeated reads would make it rest on two boilers.
3. **WRSol**: a file under `tem/`, selected by software (`15..sol.SW2522` ties with upstream's
   `tem/15` on the ident match and wins on the longer name); in 3.1 with the identification only,
   and the release ships `tem/` ([sol-identification.md](sol-identification.md)). Registers wait
   for reads against the WRSol display.
4. **Byte 6 of `50 0a`**: `StorageTemp` in half degrees from 3.1, on this and three other
   installations' values ([boiler-status-byte6.md](boiler-status-byte6.md)); see section 5.
5. **The comment of `PowerRequestTaken`** (byte 3 bit `02`), which said it is on in every telegram
   of a single WTC 25-A or 45-A: corrected in 3.1 after the telegram of section 5 (section 7).

## 7. Definitions 3.1: the file `08.w.ga315.SW0315` (prepared 2026-12-16, not released)

A read-only file for an automat that answers the scan `W`, software `0315`: four boilers on
record (this one, the WTC 25-A of [second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md),
and a WTC 15 and a WTC 25-A of the forum record,
[third-party-forum-and-repositories.md](third-party-forum-and-repositories.md)), all hardware
`0301`. Nothing in it rests on the reads of sections 2 and 3; the telegram of section 5 is one of
its fixtures.

| Message | Request | Backed by | Not taken |
|---|---|---|---|
| `Status` (passive, `50 0a` from `f1`) | – | the layout of `KaStatus` on three single gas boilers: the telegram of section 5, the three of the other 25-A, the 357 of the WTC 45-A ([wtc45a-third-party-data.md](wtc45a-third-party-data.md)); phase names from the manual of the WTC 15-A to 32-A (83053005, p. 41) | byte 3 bits `02` and `10`, byte 6 (section 5), phases above 9 |
| `InstallerParameters` | `50 00`, `df b2 1b` | request and answer of the other 25-A (its section 7): P42 at `0x20` and P43 at `0x21` equal its display (60 and 70 %), and `0x21` followed a change of P43 | the ten other bytes: placed by the vendor tool's table and inside the manual's ranges ([automat-firmware-tables.md](automat-firmware-tables.md)), compared with nothing |
| `SupplyMinTemp` (P30) | `50 03`, `1e` (3.1.0 to 3.2.2: `01 1e`, section 8) | the telegram of the other 25-A: 41, equal to its display; from 3.2.3 also this boiler: 8, equal to its display (section 8) | – |
| `OutsideTempCorrection` (P20) | `50 03`, `14` (3.1.0 to 3.2.2: `01 14`, section 8) | the telegram of the other 25-A: −1 K, equal to its display; from 3.2.3 also this boiler: 0 K, equal to its display (section 8) | – |
| `InstallerParameters2` (P20), `InstallerParameters3` (P30), after 3.4.0 | `50 00`, `e3 b2 27` and `f7 b2 33` | the other 25-A's answers to these requests (its section 7, given 2026-12-18): `0x2e` = −1 K and `0x37` = 41 °C, equal to its display and to its slot reads | the other 22 bytes of the two blocks: placed by the vendor table, compared with nothing |
| `InstallerParameters0` (P31), `InstallerParameters4` (P41), 3.6.0 | `50 00`, `23 32 17`; `a7 02 1f` | the other 25-A's EEPROM dump and display values (its section 7, given 2026-12-18): `0x17` = 44 °C and `0x1f` & `3f` = 3 min, equal to its display | P36 and P37 (equal to the display, scale not expressible in ebusd); the requests `23 32 17` and `a7 02 1f` were never seen answered |

`Status` uses one model, `GasAStatus`, with the file `08.w.ga12.SW1200` of the WTC 45-A. Byte 6
is `StorageTemp` in half degrees there too, as in `KaStatus` (section 5): this telegram decodes
48.0. Two
differences from the other two gas boilers, from the telegram of section 5:

- **Byte 3 is `00`.** On the other 25-A and on the 45-A bit `02` is set in every telegram, burner
  off included. So it is not "always on" on these boilers, as the comment of `PowerRequestTaken`
  in the shared `Status` of 3.0.2 says; `GasAStatus` leaves it unnamed, and in 3.1 the comment
  of `Status` and the description of `PowerRequestTaken` say that what it follows on a single
  boiler without manager is not established.
- **The pump bit is off** with the burner off; on the 45-A it is on throughout. Both agree with a
  pump run-on parameter (P40) set differently.

**Scan selection, run in ebusd** (this answers the open point of section 4 for the 3.1 lot, not
for 3.0.2). The compiled lot (branch `defs31-automats` of the configuration fork) was loaded into
a stock ebusd 26.1 (image `john30/ebusd:v26.1`, no bus) with `--scanconfig`, and the scan answer
of `08` injected (`--inject ff08070400/<answer>`):

| Answer injected | Printed | Loaded at `08` |
|---|---|---|
| `0a 50 57 0f 00 0f b1 03 15 03 01` (the raw answer of the forum's WTC 15) | `W ;0315;0301` | `08.w.ga315.SW0315.csv` |
| `0a 50 57 20 20 20 20 03 15 03 01` (`W` padded with spaces) | `W    ;0315;0301` | `08.w.ga315.SW0315.csv` |
| `0a 50 57 2d 00 2d 31 12 00 04 01` (the WTC 45-A) | `W-;1200;0401` | `08.w.ga12.SW1200.csv` |
| `0a 50 57 20 20 20 20 12 00 03 02` (built from the versions `W ;1200;0302` of the forum record, not a recorded telegram) | `W    ;1200;0302` | `08.w.ga12.SW1200.csv` |
| `0a 50 57 20 20 20 20 11 04 05 01` | `W    ;1104;0501` | `08.w.bc1.SW1104.csv` (unchanged) |
| `0a 50 57 20 20 20 20 03 06 03 01` | `W    ;0306;0301` | `08..hc.csv` (unchanged: no file for 0306) |

With the files of a single-boiler installation only (`--scanconfig=off`), the same image decoded
the telegram of section 5 as `ga315 Status` (`BurnerOff`, flow 39.0, hot water 52.0, outside
11.000), the other 25-A's memory answer as `0;60;70` and its two slot answers as 41 and −1.

What would make the file rest on two boilers instead of one: `df b2 1b` and the two slots read
again on this boiler without `-n`. The two slots were (section 8); `df b2 1b` was answered, with no
display value for P42 and P43 yet.

## 8. Display slots read again, and what definitions 3.2.2 send (2026-12-17)

The reporter repeated the slot reads without `-n` and read the file's two messages through ebusd
with release 3.1.0 (`aghulas/weishaupt-ebus#8`, comment of 2026-12-17 07:55 UTC; the slot reads
of the day before gave the same bytes). The panel values are from the reporter's list of all
`P` values of the same morning (comment of 07:39 UTC). Third-party data, bytes as posted:

| Sent | Request on the bus | Answer | Decoded | Panel |
|---|---|---|---|---|
| `ebusctl hex 085003011e` | `31 08 50 03 01 1e` | `06 36 08 17 1f 08 08` | P30 = 8 | P30: 8 |
| `ebusctl hex 0850030114` | `31 08 50 03 01 14` | `06 37 00 11 15 fc fc` | P20 = 0 | P20: 0 |
| `read -f -c ga315 SupplyMinTemp` | `31 08 50 03 02 01 1e` | `06 30 ff 49 0b 00 00` | `-` | |
| `read -f -c ga315 OutsideTempCorrection` | `31 08 50 03 02 01 14` | `06 30 ff 49 0b 00 00` | −1 | |

The last two rows are from the reporter's ebusd log (`sent MS cmd: 3108500302011e / 0630ff490b0000`,
`31085003020114 / 0630ff490b0000`), with `find -h` showing the ID `011e` and `0114`.

- **The request is one data byte, the slot.** Sent that way both slots answer with the layout of
  the other 25-A (type byte, value, slot numbers, lower bound) and the value on the panel: P30 8,
  P20 0. The `01` in the other 25-A's telegrams (`31 08 50 03 01 1e`) is the length byte `NN`;
  definitions 3.1.0 to 3.2.2 took it as data and send two bytes, which the automat answers with
  `06 30 ff 49 0b 00 00` whatever the slot: the `-n` answer of section 3. The value ebusd shows
  for P20 there, −1, is the `ff` of that answer and equals the other boiler's P20 by chance.
- **Why the checks passed.** The fixtures of the other 25-A had copied the same `01` into their
  request (`master = "01 1e"`), so request and ID agreed with each other and the answer decoded.
  From 3.2.3 the IDs are `1e` and `14`, the fixtures send `1e` and `14`, and the fixtures check
  compares the whole request a message sends (`QQ ZZ PB SB NN` and data) with a request its
  record writes out on the same line: 3.2.2 fails it for these two readings, 3.2.3 passes.
- With these two rows the two messages rest on two boilers with software `0315`. Between the two
  boilers only the value byte differs (`29` / `08` for P30, `ff` / `00` for P20); type byte, slot
  numbers and lower bound are the same.

## 9. The two messages read through definitions 3.2.3 (2026-12-17)

The reporter read the two messages through ebusd with release 3.2.3 (`aghulas/weishaupt-ebus#8`,
comment of 2026-12-17 12:22 UTC). Third-party data, as posted:

| Sent | Answer | Decoded | Panel |
|---|---|---|---|
| `read -f -c ga315 SupplyMinTemp` | `36 08 17 1f 08 08` | 8 | P30: 8 |
| `read -f -c ga315 OutsideTempCorrection` | `37 00 11 15 fc fc` | 0 | P20: 0 |

The answers are the bytes of section 8 (one data byte, the slot): from 3.2.3 the definitions send
the request the automat expects, and ebusd decodes the values of the panel. The fixtures of
section 8 already hold these bytes; this section adds that ebusd, with the published release,
sent that request on a real bus.

## 10. A second WTC 25-A with automat 03.15 (2026-12-17)

Another owner posted a scan on
[`aghulas/weishaupt-ebus#12`](https://github.com/aghulas/weishaupt-ebus/issues/12) (19:51 UTC).
It was read with esp-ebus v7 firmware in its internal mode, not ebusd, and is third-party data.

| Address | Answer | Device |
|---|---|---|
| `08` | `W`, software `0315`, hardware `0301` | automat, the same version as above |
| `f6` | `WWST?`, `0315` / `0301` | the same boiler's second participant |
| `35` | `W`, `9633` / `ffff` | room unit WCM-FS (196.33) |

So a second unit identifies like the first. With definitions 3.2.3 or later, `08.w.ga315.SW0315`
would load for it. No register of this unit has been read next to its display yet; the reads
asked for are P30, P20, P42 and P43.

## 11. The parameter block next to the panel (added 2026-12-24)

The first boiler of this record answered `ebusctl hex 08500003dfb21b` (request `31 08 50 00 03 df b2 1b`, body of
`aghulas/weishaupt-ebus#8`) with `0d 00 82 5e 51 ff 03 1e 46 60 14 ff 00 00`. Its owner's list of all `P` values (comment of
2026-12-17 07:39 UTC), read on the panel, against the same bytes:

| Parameter | EEPROM | Byte | Decoded | Panel |
|---|---|---|---|---|
| P36 | `0x1c` | `5e` | 37.1 % | 37 |
| P37 | `0x1e` | `ff` | 100 % | 100 |
| P21, P40, P41 | `0x1f` | `03` | 0, 0, 3 min | 0, 0, 3 |
| P51 | `0x22` bits 0-2 | `60` | -3 K | -3 |
| P50 | `0x23` | `14` | 20 K | 20 |
| P38 | `0x24` | `ff` | 100 % | 100 |
| P39 | `0x25` | `00` | 0.0 | 0.0 |

All equal. The same bytes give P42 30 %, P43 70 % and P45 60 %, which the list does not have. The answer is one day older than the list.

**Three more answers of the same boiler** (added 2026-12-25), body of `aghulas/weishaupt-ebus#8`, 2026-12-16, request
`31 08 50 00`, the length byte of the answer left out, beside the same list:

| Request | Answer |
|---|---|
| `e3 b2 27` | `00 1e 37 04 44 0f 1c 1c 00 96 20 29 61` |
| `f7 b2 33` | `00 3c 1e 78 d1 08 2d f0 21 64 33 3c 1e` |
| `fb b2 3f` | `00 14 32 16 0f 12 ad 4a 4a b5 d4 44 69` |

| Parameter | EEPROM | Byte | Decoded | Panel |
|---|---|---|---|---|
| P52 | `0x27` | `1e` | 30 min | 30 |
| P53 | `0x2b` | `0f` | -15 K | -15 |
| P22 | `0x2d` | `1c` | 14.0 | 14.0 |
| P20 | `0x2e` | `00` | 0 K | 0 |
| P35 | `0x30` | `20` | 16.0 % | 16.0 |
| P17 | `0x31` bits 0-2 | `29` | 1 | 1 |
| P23 | `0x31` bits 3-7 | `29` | 5 °C | 5 |
| P15 | `0x32` bits 0-2 | `61` | 1 | 1 |
| **P70** | `0x34` | `1e` | **3000 h** | **300** |
| P33 | `0x35` | `78` | 120 °C | 120 |
| P30 | `0x37` | `08` | 8 °C | 8 |
| P72 | `0x3a` bits 4-7 | `21` | 0.2 % | 0.2 |
| P13 | `0x3b` bits 0-3 | `64` | 4 | 4 |
| P14 | `0x3b` bits 4-7 | `64` | 6 | 6 |

All equal. **P70 is the first number on a 03.15 panel beside `ServiceInterval`**: the panel counts in tens of hours. The other boiler of
section 12 has only the setting without an interval. `fb b2 3f` has no message of its own in the definitions.

**The user settings in the same answers** (added 2026-12-27). The last two bytes of `f7 b2 33` and the first five of `fb b2 3f` are EEPROM `0x3d` to `0x43`:
`3c 1e 14 32 16 0f`, then `12`. In the coding of `UserSettings` ([record](wtc-a-user-settings-simulated-2026-12-26.md)): flow 60 and 30 °C, changeover 20 °C, hot water 50 °C,
room 22 and 15 °C. The rule of the check byte ([record](bc-parameter-block-check-byte.md)) gives `12` for the six bytes, and `e3` for the `29 29 14 32 16 0f` of the WTC 25-A of
[second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md). So the block is one unit on two real boilers. The owner's list has no user setting, so no panel value stands beside it.

## 12. A third WTC 25-A next to its panel (added 2026-12-24)

Third-party data, `aghulas/weishaupt-ebus#21` (2026-12-24), recorded with the reporter's consent. WTC 25-A, `08` = `W`, software
`0315`, hardware `0301`; room unit WCM-FS 2.0 at `35`, software `9622`. ebusd 26.1.weishaupt.3 with the definitions 4.4.0: the
answers are those ebusd had cached (`find -h`), request `31 08 50 00`, the length byte of the answer left out here.

| Message | Request | Answer |
|---|---|---|
| `InstallerParameters0` | `23 32 17` | `00 46 04 e5 6e` |
| `InstallerParameters` | `df b2 1b` | `00 4e 51 51 e5 03 28 46 62 14 e5 ff 00` |
| `InstallerParameters4` | `a7 02 1f` | `00 03` |
| `InstallerParameters5` | `98 22 1c` | `00 51 51 e5` |
| `InstallerParameters2` | `e3 b2 27` | `00 32 37 04 44 0f 1c 19 00 96 20 29 60` |
| `InstallerParameters3` | `f7 b2 33` | `00 3c 09 78 d1 08 2d f0 f1 14 29 3c 1e` |
| `OutsideTempCorrection` (`50 03`) | `14` | `37 00 11 15 fc fc` |
| `SupplyMinTemp` (`50 03`) | `1e` | `36 08 17 1f 08 08` |

`23 32 17`, `a7 02 1f` and `98 22 1c` had not been seen answered by a real 03.15 before.

**Against the settings the reporter had recorded**, all equal: P20 0, P30 8, P31 70, P32 4, P34 5, P36 32, P37 90, P38 90, P41 3, P42 40,
P43 70, P50 20, P51 -5, P52 50, P53 -15. First comparison of P32, P34, P52 and P53 on this software.

**Against the panel.** The values were decoded from the bytes above and sent to the reporter first, who then read the installer menu
and changed nothing:

| Parameter | EEPROM | Byte | Decoded | Panel |
|---|---|---|---|---|
| P11 | `0x19` bits 4-5 | `e5` | 2, natural gas E | E |
| P13 | `0x3b` bits 0-3 | `14` | 4 | 4 |
| P14 | `0x3b` bits 4-7 | `14` | 1 | 1 |
| P15 | `0x32` bits 0-2 | `60` | 0 | 0 |
| P17 | `0x31` bits 0-2 | `29` | 1 | 1 |
| P22 | `0x2d` | `19` | 12.5 | 12.5 |
| P23 | `0x31` bits 3-7 | `29` | 5 °C | 5 |
| P33 | `0x35` | `78` | 120 °C | 120 |
| P35 | `0x30` | `20` | 16 % | 16.0 |
| P39 | `0x25` | `ff` | -0.1 % | -0.1 |
| P40 | `0x1f` bit 7 | `03` | 0 | 0 |
| P45 | `0x22` bits 3-7 | `62` | 60 % | 60 |
| P72 | `0x3a` bits 4-7 | `f1` | -0.1 % | -0.1 |
| P44 | `0x2a` bits 0-3 | `44` | 4 K | not in the menu |
| P70 | `0x34` | `09` | 900 h | `---` |

- 13 of the 13 that can be compared are equal. P22 was first reported as "1AP", then corrected by the reporter to 12.5; the curve of 14.0
  is the room unit's own.
- **P70: raw 9 is the setting without an interval.** The vendor tool's list for this series is `---`, then 1000 to 5000 h
  (`register-candidates.csv`), and 9 is one step below 10 (1000 h). `ServiceInterval` of the WTC-A files (`ga12`, `ga306`, `ga315`)
  therefore names raw 9 `off`. One boiler and one value: on 12.00 and 03.06 it is carried over from the tool's common list, not read.
- P44 not being in the menu fits the manual 83053005, which offers it with a hydraulic separator only.
- Not compared: P18 60 °C, P21 0, P71 on.

**The last two requests**, sent by the reporter the same day with `ebusctl hex` on this project's request, and posted as printed
(length byte left out here):

| Message | Request | Answer |
|---|---|---|
| `InstallerParameters15` | `e4 b2 20` | `00 28 46 62 14 e5 ff 00 32 37 04 44 0f` |
| `InstallerParameters16` | `e8 b2 2c` | `00 1c 19 00 96 20 29 60 3c 09 78 d1 08` |

Both equal, byte for byte, what the answers of the first table hold at the same places. Every request for stored
settings of `08.w.ga315.SW0315` has now been seen answered by a real 03.15. Of its live values (RAM), seven were
answered on 2026-12-25 beside the panel, with the total counters (EEPROM `0xeb` to `0xf2`): [wtc25a-sw0315-live-values.md](wtc25a-sw0315-live-values.md).

**The published definitions on the same boiler** (4.6.0 with the Home Assistant integration 2.12.0, reported the same day,
`aghulas/weishaupt-ebus#21`): the 30 settings added in 4.6.0 were enabled and every `InstallerParameters` message returned decoded
values, `InstallerParameters15` and `16` included. P70 reads `off` where the panel shows `---`. P44 reads 4 K, the value decoded
above; the panel has no P44 on this boiler, so it stays not compared. The reporter gave no other value and no log.

## 13. The bus log of the first boiler, 2026-12-17 (added 2026-12-27)

Third-party data: the owner of the installation of sections 1 to 9 posted the telegrams their ebusd had collected
([`aghulas/weishaupt-ebus#8`](https://github.com/aghulas/weishaupt-ebus/issues/8#issuecomment-7811032801), 2026-12-17 15:30 UTC). The clock broadcast in it says
17 December, 16:27. Each line is the last telegram of its kind; the times of the others are not in the post. The burner was off. Nothing was sent from here.

**Telegrams of the devices**, data bytes after the length byte:

| Day | Telegram | Master part | Answer | Decoded |
|---|---|---|---|---|
| 2026-12-17 | `f1` → `fe`, `50 0a` | `01 00 07 00 00 2c 56 68 00 0a ff 0a 08` | – | phase 0, load 0, flow 22.0, buffer sensor (byte 6) 43.0, hot water 52.0, outside 10.0, setpoint 8 |
| 2026-12-17 | `70` → `51`, `50 14` | `03 00 28 66 12 00 64` | `00 01 1a 27 00 9c 04 96 10` | flow setpoint 40.4, room 18, byte 6 = 50.0 in half degrees; flow 39.1, no outside sensor, excess 2.0 K, maximum 75.0, minimum 8.0 |
| 2026-12-17 | `70` → `f1`, `05 07` | `55 03 a6 02 00 80 ff 64 ff` | – | no demand, 42.4, hot-water setpoint 50.0, second byte `03` |

- **Byte 6 of the `50 14` is twice the hot-water setpoint again.** `64` is 50.0, and the same unit sends `64` in its `05 07`. A unit 96.33 and a module 23.05
  this time ([hcmode-layout.md](hcmode-layout.md)).
- The unit at `70` handles the hot water: it alone fills the second and the eighth byte ([ww-push-room-unit.md](ww-push-room-unit.md)).

**Registers of the room unit 96.33**, read by the owner's own files from `31` with `09 02` (request `lo hi 02`). The answers are third-party bytes; the names and
values are this project's messages. ebusd decoded the same bytes as answers to our `50 22` requests, a check of the coding only: the unit was not
asked with `50 22` here, so these rows are no fixtures.

| Register | `35` | `75` | Message | Value |
|---|---|---|---|---|
| 5 | `c8 00` | `c8 00` | `RoomNormalTemp` | 20.0 / 20.0 |
| 8 | `aa 00` | `aa 00` | `RoomSetbackTemp` | 17.0 / 17.0 |
| 12 | `64 00` | `64 00` | `OutsideTemp` | 10.0 / 10.0, as in the broadcast |
| 17 | `bc 00` | `bd 00` | `RoomTemp` | 18.8 / 18.9; the `50 14` says 18 |
| 40 | `ee 02` | `ee 02` | `SupplyMaxTemp` | 75.0 / 75.0, as the module answers |
| 278 | `c8 00` | `be 00` | `SummerWinterChangeOverTemp` | 20.0 / 19.0 |
| 299 | `50 00` | `50 00` | `SupplyMinTemp` | 8.0 / 8.0, as the module answers |
| 2586 | `69 00` | `69 00` | `OutsideMixedTemp` | 10.5 / 10.5 |
| 265 | `00 00` | `00 00` | `RoomSensorCorrection` (circuit 1 only) | 0.0 / 0.0 |
| 13 | `dc 00` | `dc 00` | none | 22.0 / 22.0; the broadcast has 22.0 for the flow of the boiler |
| 15 | `aa 01` | `87 01` | none | 42.6 / 39.1; the module of the second circuit answers 39.1 for its flow |
| 14 | `18 fc` | – | none | -100.0, the value for no sensor |
| 43 | – | `50 00` | none | 80 raw |
| 301 | `00 00` | `00 00` | none | 0 |
| 308, 309 | `00 80` | – | none | no value |
| 2579 | – | `00 80` | none | no value |

- **Registers 13 and 15 have a value here**, where the units 27.26 behind a system manager answer `00 80`
  ([raw-probe-2026-12-16.md](raw-probe-2026-12-16.md), [ebusd-test-session-2026-12-18.md](ebusd-test-session-2026-12-18.md)). 13 equals the flow in the broadcast and 15, at `75`, the
  flow the module sends. One moment each, and the value on the display is not in the post. No message was made of them then: the boiler and the module give both values already. 13 is a second path since ([record](room-unit-boiler-flow-register.md)).
  On a WTC 15-A register 13 followed the boiler's flow too, within 1 K while it fired ([wtc15a-sw0315-third-party-data.md](wtc15a-sw0315-third-party-data.md), section 1).

**Weekly programmes, three slots in one answer.** The owner's files ask the first slot of a day for six bytes (`<slot and day> <programme> 06`), and the unit
sends all three. Each pair is the end, then the start, in quarter hours; `80 80` is an empty slot:

| Address | Programme | Days | Six bytes | Slots |
|---|---|---|---|---|
| `35` | heating 1 (`14`) | Monday, Tuesday, Thursday | `22 1a 5a 42 80 80` | 06:30–08:30, 16:30–22:30 |
| `35` | heating 1 | Wednesday | `5a 1a 80 80 80 80` | 06:30–22:30 |
| `35` | heating 1 | Friday | `5c 1a 80 80 80 80` | 06:30–23:00 |
| `35` | heating 1 | Saturday | `5c 1c 80 80 80 80` | 07:00–23:00 |
| `35` | heating 1 | Sunday | `5a 1c 80 80 80 80` | 07:00–22:30 |
| `35` | heating 2 (`15`) | every day | `5a 1c 80 80 80 80` | 07:00–22:30 |
| `35` | heating 3 (`16`) | Monday to Friday | `20 18 58 30 80 80` | 06:00–08:00, 12:00–22:00 |
| `35` | heating 3 | Saturday, Sunday | `5c 1c 80 80 80 80` | 07:00–23:00 |
| `35`, `75` | hot water (`17`) | Monday to Friday | `54 14 80 80 80 80` | 05:00–21:00 |
| `35`, `75` | hot water | Saturday, Sunday | `58 18 80 80 80 80` | 06:00–22:00 |
| `35` | circulation (`1a`) | Monday to Friday | `1c 18 34 2c 4c 44` | 06:00–07:00, 11:00–13:00, 17:00–19:00 |
| `35` | circulation | Saturday, Sunday | `20 1c 34 2c 4c 44` | 07:00–08:00, 11:00–13:00, 17:00–19:00 |

- Read as start, then end, every slot would end before it starts. The order is the one of our definitions
  ([room-units-programs.md](room-units-programs.md)), now seen on 96.33.
- The definitions ask for each slot alone, two bytes. Asking for six would save two requests out of three. This is one unit and one service; the
  same with `50 22` is not on record.

**Left out.** Reads of one address of area 3 at `08` and `f6` answer `00 00`, and `00 0c` for one address. No panel value stands beside them.

## Not verified

- The registers and programmes of section 13 beside the display of the room unit: the post has the bytes only.
- A fault number in the phase of the status broadcast (section 5): said by the owner of another 03.15, no bytes
  ([broadcast-kastatus.md](broadcast-kastatus.md), "A fault number in the phase of a WTC-A").
- Nothing was read here. Addresses, versions and display values are as posted; the panel values
  were read by the reporter, not photographed.
- The extra data byte of the `-n` requests (section 3) is derived from ebusd's source, not from a
  bus trace of the reporter's requests. For the reads through the definitions (section 8) the
  reporter's ebusd log shows the request it sent.
- The file selection of section 4 (release 3.0.2) was not run in ebusd; that of the 3.1 lot was
  (section 7).
- Where "Calorifer" is shown (boiler, room unit or solar module) and what it measures is not known.
