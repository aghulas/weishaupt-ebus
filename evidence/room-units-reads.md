# fs1, fs2, fs3 — heating-circuit reads of the room units (50 22)

## What

Lot G, branch `weishaupt-G` of the ebusd-configuration fork (on `weishaupt-C`), first commit.
Fourteen registers read with `PBSB = 50 22`, ID `<crc> <addr> <sub>`, the `<crc>` precomputed
(see [register-crc.md](register-crc.md)), on the three room units: `src/wolf/35.w.fs1.tsp`
(slave address `35`), new `src/wolf/75.w.fs2.tsp` (`75`) and `src/wolf/f5.w.fs3.tsp` (`f5`).
The models are shared in `src/wolf/wtc_inc.tsp`. The value is 16 bits, low byte first.

The last two rows were already in lot C for `fs1`, read and written; they are added for
`fs2` and `fs3` as reads only. No write is defined for `fs2` and `fs3`.

Request payload, then the two data bytes of each answer and the decoded value:

| message | addr sub | request | codec | fs1 (`35`) | fs2 (`75`) | fs3 (`f5`) |
|---|---|---|---|---|---|---|
| HeatDemandTemp | `02 00` | `b8 02 00` | UIN/10, °C | `a7 01` 42.3 | `c2 01` 45.0 | `ca 01` 45.8 |
| SupplyHCSetTemp | `04 00` | `2c 04 00` | SIN/10, °C | `a7 01` 42.3 | `ae 01` 43.0 | `b6 01` 43.8 |
| OutsideTemp | `0c 00` | `74 0c 00` | SIN/10, °C | `96 00` 15.0 | `96 00` 15.0 | `96 00` 15.0 |
| OutsideWeightedTemp | `0c 0a` | `7e 0c 0a` | SIN/10, °C | `86 00` 13.4 | `86 00` 13.4 | `86 00` 13.4 |
| RoomTemp | `11 00` | `ec 11 00` | SIN/10, °C | `1a 01` 28.2 | `1a 01` 28.2 | `1c 01` 28.4 |
| RoomNormalTemp | `05 00` | `70 05 00` | UIN/10, °C | `d2 00` 21.0 | `d2 00` 21.0 | `d2 00` 21.0 |
| RoomSetbackTemp | `08 00` | `58 08 00` | UIN/10, °C | `8c 00` 14.0 | `8c 00` 14.0 | `8c 00` 14.0 |
| RoomFrostProtectionTemp | `14 0a` | `96 14 0a` | UIN/10, °C | `50 00` 8.0 | `50 00` 8.0 | `50 00` 8.0 |
| GradientCurve | `0e 01` | `cd 0e 01` | UIN/10 | `be 00` 19.0 | `c8 00` 20.0 | `d2 00` 21.0 |
| SummerWinterChangeOverTemp | `16 01` | `25 16 01` | UIN/10, °C | `96 00` 15.0 | `96 00` 15.0 | `96 00` 15.0 |
| SupplyMaxTemp | `28 00` | `64 28 00` | UIN/10, °C | `ee 02` 75.0 | `ee 02` 75.0 | `ee 02` 75.0 |
| SupplyMinTemp | `2b 01` | `81 2b 01` | UIN/10, °C | `50 00` 8.0 | `50 00` 8.0 | `50 00` 8.0 |
| SwitchOnRuntime | `10 01` | `b1 10 01` | UIN, min | `03 00` 3 | `03 00` 3 | `03 00` 3 |
| FrostProtectionLimitTemp | `be 02` | `b2 be 02` | SIN/10, °C | `00 00` 0.0 | `00 00` 0.0 | `00 00` 0.0 |

## How it was established

1. **Read.** Each message was read once on each unit through the running ebusd (master `31`),
   reads spaced, on 2026-11-17 between 16:55 and 16:57. All 42 reads were answered.
2. **Bytes.** Request and answer were taken from the passive capture of the same ebusd
   (`grab result all`, snapshot of 16:57): `31 → 35 / 75 / f5`, `50 22`, three request bytes,
   answer `02 <low> <high>`. They are the bytes of the table.
3. **Checksum.** The first request byte was recomputed offline for the 42 telegrams with the
   routine of [register-crc.md](register-crc.md) (CRC-8, polynomial 0x5C, initial value = first
   address byte, over the address bytes): no mismatch. The IDs in the compiled CSV equal the
   request bytes of the table.
4. **Codec and meaning**, register by register:
   - `HeatDemandTemp`: equals the setpoint the unit broadcasts to the cascade in its standard
     `05 07` telegram of the same minute (bytes 3 and 4, sixteenths): `30 → f1` `a5 02` =
     42.31, `70 → f1` `d0 02` = 45.0, `f0 → f1` `dd 02` = 45.81. Same register as
     `HeatDemandTemp` of the system manager ([ka-reads.md](ka-reads.md)).
   - `SupplyHCSetTemp`: the setpoint the room controller sends to its heating module in `50 14`
     ([em-hcmode.md](em-hcmode.md)) was `00 2a` = 42, `00 2b` = 43 and `00 2b` = 43 in the same
     snapshot, whole degrees. The heating modules `51` and `52` answer the same register with
     43.0 ([heating-modules-reads.md](heating-modules-reads.md)); the devices without a mixed
     circuit (`15`, `50`) answer `00 80`, hence the signed type.
   - `OutsideTemp`, `OutsideWeightedTemp`: the system manager answered the same registers with
     `96 00` and `86 00` in the same minutes; both are in lot A as signed tenths.
   - `RoomTemp`: the room temperature in the `50 14` telegram of each unit was `4d 1c` = 28.3,
     `00 1c` = 28.0 and `cd 1c` = 28.8 in the same snapshot, within 0.4 K of the read. The
     devices without a room sensor (`15`, `50`, `51`, `52`) answer `00 80`, hence the signed
     type.
   - `RoomNormalTemp`, `RoomSetbackTemp`, `RoomFrostProtectionTemp`, `GradientCurve`,
     `SummerWinterChangeOverTemp`, `SupplyMaxTemp`, `SupplyMinTemp`: the registers lot C
     reads and writes on the heating module `51`, same codecs
     ([settings-writes.md](settings-writes.md)); the values lie in the ranges given there.
     `SupplyMaxTemp` and `SupplyMinTemp` equal what the second and third unit write to their
     heating module with `09 03` (`70 → 51` and `f0 → 52`: `28 00 ee 02`, `2b 01 50 00`). The
     heating curve is the one value that differs between the three units (19.0, 20.0, 21.0).
   - `SwitchOnRuntime`, `FrostProtectionLimitTemp`: the registers lot C reads and writes on
     the first room unit, same codecs; the second and third unit answer the same values as the
     first one.

Toolchain: `scripts/check.sh` clean on the commit, 238 messages (198 before: 12 for `fs1`, 14
each for `fs2` and `fs3`).

## Equipment

Three Kromschröder WCM-FS room units on eBUS at slave addresses `35`, `75` and `f5` (masters
`30`, `70`, `f0`), all scanning as `MF=Kromschröder`, `ID=W`, SW=2726. Each drives one
heating circuit through a heating module (`50`, `51`, `52`). Two condensing boilers in
cascade behind a system manager (`15`, SW=6618).

## Date

2026-11-17.

## Not verified

- Every value was read once, in one afternoon. No setting was changed to see the register
  follow, and no write was tried (rule 7); the meaning of the setting registers rests on the
  heating module and on the first room unit, where lot C has the writes.
- `FrostProtectionLimitTemp` answers `00 00` on all three units. It is the value proven on
  the first unit by the operator's write test (0.0, -0.5, 0.0), but this device type also
  answers `00 00` on a register it does not have (`0e 00`, hot water sensor): on the second
  and third unit a zero alone would not tell the two apart.
- The room unit and its heating module answer the same setting registers with different
  values (room unit 21.0 / 14.0 / 8.0 / 15.0 and a curve of 19 to 21, module 21.5 / 21.5 /
  10.0 / 20.0 and a curve of 10.0); only the two flow limits agree. Which copy the regulation
  uses was not established. For the heating curve, the room unit's: see
  [heating-curve.md](heating-curve.md) (2026-12-15). The room unit writes the flow limits to the module, which suggests
  the room unit leads.
- The sign of `RoomTemp` and `SupplyHCSetTemp`: no negative reading, the signed type follows
  from the `00 80` answers of the other devices.
- `RoomTemp` near 28 °C on all three units: confirmed by the `50 14` telegrams, not compared
  with a thermometer.

Left out, read on the three units the same day:

| register | answer | why it is not in the lot |
|---|---|---|
| `RoomSetPointTemp` `12 00` (`08 12 00`) | `d2 00` = 21.0 on the three units | equals the normal setpoint during an occupied period; to call it the current setpoint it must be seen at 14.0 during a setback period |
| `BoilerMCBoostTemp` `11 01` (`ed 11 01`) | `14 00` = 2.0 K on the three units | the heating module of the third circuit answers 1.0 K and sends 1.0 K in `50 14`; the value of the room unit is not the one in use there |
| `ErrorStatus` `01 00` (`5c 01 00`) | `00 00` | zero on every device; cannot be told from an unused register |
| `OutsideBlendedTemp` `1a 0a` (`5a 1a 0a`) | `92 00` = 14.6 | lies between the outside temperature and the weighted one; name from the running configuration only |
| `RoomSensorCorrectionTemp` `09 01` (`05 09 01`) | `00 00` | zero; proven since on a WCM-FB ([wcm-fb-sw9634-2026-12-23.md](wcm-fb-sw9634-2026-12-23.md)), not on a WCM-FS |
| `ConfigStatus` `10 00` (`b0 10 00`) | `02 00` | meaning of the value not known |
| `HolidayTempLevel` `3d 01` (`a5 3d 01`), holiday dates `1b 01`–`20 01` | `00 00`; 30 October to 1 November, year 0 | value list without a kept telegram (`docs/discoveries.md`); year 0 not understood |
| operating mode, circuit type, control variation, construction type and other choices | small integers | value lists come from the running configuration only |
| weekly programs (sub-byte `14`, `15`, `16` heating, `17` hot water, `1a` circulation, 21 slots each) | answered with two bytes per slot | a lot of its own (rule 5); slot format not compared with lot A for this record |
| most other candidates of the running configuration | `00 80` or `18 fc` | not available on this device type |

## Addition of 2026-12-18 — the `50 14` figures above were read one byte off

Points 4 (`SupplyHCSetTemp`, `RoomTemp`) compare the registers with the `50 14` telegrams of the
same snapshot under the layout of that time. With the layout of
[hcmode-layout.md](hcmode-layout.md) the setpoints in the telegrams are 42.30, 43.00 and 43.80,
the register values exactly, and the room temperatures 28, 28 and 28 in whole degrees (registers
28.2, 28.2, 28.4). These pairs are the proof of that record.

## Addition of 2026-12-31 — both outside temperatures read -100.0 together

**What.** A room unit that has no outside temperature for a moment answers -100.0 for `OutsideTemp` **and** for
`OutsideWeightedTemp`. The metadata gives both `absent = -100.0` on `fs1` to `fs8`; the definitions 4.10.1 have it on `OutsideTemp` only.

**How it was established.** The recorded history of the test installation (decoded values, as the MQTT bridge read them with
`50 22`), 2026-12-17 to 2026-12-31, looked through for every outside temperature of -40 °C or less. It holds eight, all on the
room units (WCM-FS 27.26), on six occasions. Nothing was sent for this. Times in UTC, °C; each cell is before → during → after:

| Time of the reading | Unit | `OutsideTemp` | `OutsideWeightedTemp` | `OutsideMixedTemp` | `HeatDemandTemp` | Next reading |
|---|---|---|---|---|---|---|
| 12-20 12:55:27 | `fs3` | 8 → -100 → 8 | 9.3 → -100 → 9.3 | 8.3 → 0 → 8.3 | 16.2 → 45 → 16.2 | 70 s later |
| 12-21 11:58:21 | `fs1` | 7 → -100 → 7 | 8 → -100 → 8 | 7.2 → 0 → 7.2 | not recorded | 84 s later |
| 12-21 11:58:22 | `fs2` | 7 → -100 → 7 | 8 → -100 → 8 | 7.2 → 0 → 7.2 | 19 → 0 → 19 | 84 s later |
| 12-21 11:58:24 | `fs3` | 7 → -100 → 7 | 8 → -100 → 8 | 7.2 → 0 → 7.2 | 19.1 → 0 → 19.1 | 83 s later |
| 12-25 18:17:02 | `fs3` | 9 → -100 → 9 | 8.3 → -100 → 8.3 | 8.8 → 0 → 8.8 | 14.9 → 45 → 14.9 | 71 s later |
| 12-27 05:11:22 | `fs2` | 6 → -100 → 6 | 7.6 → -100 → 7.5 | 6.4 → 0 → 6.3 | 21 → 0 → 21.2 | 149 s later |
| 12-27 18:55:03 | `fs2` | 8 → -100 → 8 | 7.6 → -100 → 7.6 | 7.9 → 0 → 7.9 | 17.2 → 0 → 17.2 | 169 s later |
| 12-28 19:15:04 | `fs2` | 9 → -100 → 9 | 9.1 → -100 → 9.1 | 9 → 0 → 9 | 14.4 → 0 → 14.4 | 195 s later |

- The two registers read -100.0 in the same pass every time, never one without the other, and the reading after was an ordinary one.
- `HeatDemandTemp` reads 45 twice and 0 five times; `fs3` gave both. **Neither is marked**: nothing shows that they stand for
  "no value".
- `OutsideMixedTemp` reads 0 all eight times. Its `absent = -100.0` does not catch that, and 0 °C is an ordinary outside
  temperature, so it cannot be marked either. A client that finds the two others absent should not trust it.

**System manager: open.** `ka/OutsideWeightedTemp` gets no key. In the same history it was recorded 1155 times, never below 4.0,
and 12 seconds before the first case it read 9.3; no record holds a -100.0 there. `ka/OutsideTemp` has the key by the
rule for the family ([ka-reads.md](ka-reads.md)), but the weighted register does not follow a missing sensor everywhere: the heating modules
`51` and `52` read -100.0 for `0c 00` and an ordinary 12.0 for `0c 0a` ([survey](register-survey/README.md), 2026-11-19).
To settle: a read of `7e 0c 0a` at `15` while the manager has no outside temperature, or right after it starts.

**Not verified.**

- The raw bytes: the history keeps decoded values only, so there is no fixture. -100.0 in signed tenths would be `18 fc`.
- The cause. A unit that has just started would explain it, but no start was observed. On the last three occasions the bridge had
  recorded nothing for at least 13 minutes and had resumed one to two minutes before; how long the unit had read -100.0 by then is not known.
  From its version 0.6.4 (2026-12-25) the bridge holds such readings back, except from a unit that has not answered an outside temperature since the bridge started.
  So eight is a minimum, and that the last three fall just after the bridge resumed may come from this alone.
- What a unit reads that never gets an outside temperature.
- `fs4` to `fs8`: marked as the same device with the same register, as for `OutsideTemp`; not seen there.
