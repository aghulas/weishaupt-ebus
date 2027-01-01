# Two oil boilers WTC-OB with a room unit and no system manager: values, missing sensors, writes, clock

## What

Report of the owner of two oil boilers, `aghulas/weishaupt-ebus#23`, 2026-12-29, 16:58 UTC, and `aghulas/weishaupt2mqtt#25` for the clock. **Third-party data, read on two other installations** through the
bridge weishaupt2mqtt 0.8.0 with the definitions 4.10.0 and ebusd 26.1.p20261120. The values are decoded; no raw bytes were given, so there is no fixture and no profile of the bench. Nothing was sent from here.

## Equipment

| | WTC-OB 20-A | WTC-OB 25-A H-O |
|---|---|---|
| `08` | `W `, software 05.10, hardware 5103 | circuit `ob` loads; scan lines not given |
| `35` | WCM-FS 96.34 | WCM-FS 27.30 |
| `f6` | `WWST?`, 05.10, 5103 | not given |
| Masters | `03`, `30`, `f1` | not given |
| Files loaded | `08.w.ob.HW5103`, `35.w.fs1` | circuits `ob` and `fs1` |

They are separate installations, each with one room unit and no system manager. On the 20-A, ebusd finds `08` only when told to scan it (`SCAN_ADDRESSES=08`).

## Values beside the display of the room unit

| Value | 20-A | 25-A H-O |
|---|---|---|
| Flow temperature | 42.0 °C, same | 46 °C, same |
| Outside temperature | 8.0 °C, same | 6 °C, same |
| Hot water | 51.0 °C, same | no sensor |
| Water pressure | not compared | 1.8 bar, same |
| Room setpoint | 24.0 °C, same | 20 °C, same |
| Room temperature | 21.8 °C, same | no sensor |
| Operating mode | `HeatingProgram1`, same | `HeatingProgram1`, same |

## What a missing sensor reads (25-A H-O)

| Message | Value | In the metadata from 4.10.1 |
|---|---|---|
| `fs1/RoomTemp`, register 17 | -100.0 | `absent = -100.0`, on `fs1` to `fs8` |
| `fs1/OutsideTemp`, register 12 | a value here; -100.0 elsewhere, see below | `absent = -100.0`, on `fs1` to `fs8` |
| `ob/DHWTemp`, register 14 | -40.0 | `absent = -40.0`, on `ob` to `ob_5` |
| `dhwtemp` of `ob/FaultHistoryEntry1Values` and the other entries | -60 | `absent_below = -39`, on `ob` to `ob_5` |
| `dhwtemp` of `ob/Status` | none | nothing to add: the replacement value |

- The vendor's software agrees. Its room unit form shows -100 as "--" for registers 12 (outside temperature) and 17 (room temperature) ([register candidates](register-candidates.csv)), and its oil form
  shows -60, -50 and -40 as "--" in the fault history ([record](wtc-ob-history-statistics.md)).
- `OutsideTemp` of a room unit was not part of this report: both units have an outside temperature. On the test installation a WCM-FS 27.26 that had lost it for a moment answered -100.0 (decoded, 2026-12-25;
  its setpoints were worked out without it meanwhile, 45.0 °C for 12.9 °C). The heating modules answer the same on register 12 without a sensor ([record](heating-modules-reads.md)).
  `OutsideWeightedTemp` reads -100.0 with it: eight readings, [record](room-units-reads.md), addition of 2026-12-31.
- The threshold -39 takes the three codes of the fault history together. No hot water is that cold.
- The other temperatures of the oil boiler keep no such key: nobody has seen what they read without their sensor.

## Version register of the WCM-FS 27.30

`VersionMajor` 327, `VersionMinor` 30. It is the first 27.30 on record: 327 like a unit 27.26, and unlike the modules 23.05 (323) and 72.03 (372) ([record](room-unit-or-module.md)).

## Writes at `35`, by the owner

Menu settings only, each read back and set back:

- `RoomNormalTemp` by half a degree, on both units (24.0, 23.5, 24.0; 20, 19.5, 20).
- `OperatingMode` to setback and back to program 1, on both.
- On the 25-A H-O a setpoint of 24 °C at about 6 °C outside brought the flow to 57 °C, without a fault.

So the writes of `fs1` are taken by a 96.34 and by a 27.30 without a system manager. The telegrams were not given.

## Clock

Both units broadcast the time without a second (`ff`) and take over the time sent from `31`. Corrected in the bridge 0.8.1 and in the integration 2.22.1; the definitions decode the broadcast as before.

**The seconds are taken over.** Counted by the owner on 2026-12-31 from the logs of both installations ([comment](https://github.com/aghulas/weishaupt2mqtt/pull/25#issuecomment-8255718771)), about 700 broadcasts each over almost 12 hours, with the bridge setting the clock every 30 minutes:

| Room unit | Most broadcasts arrive at second |
|---|---|
| WCM-FS 96.34 | 00 or 01 |
| WCM-FS 27.30 | 02 or 03 |

Before the clock was set, the 96.34 broadcast at second 21. On both, the broadcast of every tenth minute comes 4 to 5 seconds later than the others; the latest was seen at second 09. Only the broadcasts were looked at, not the displays; the logs are not on record here.

## Fault history

20-A: one entry, W15. 25-A H-O: 16 entries, from the newest F23 (3), F36, W36, F21 (11). Not compared with the panel. The codes are on the list of the oil boiler ([record](wtc-ob-fault-codes.md)).

## Not verified

- The raw bytes of every value above, and the scan answers of the 25-A H-O.
- `VersionMajor` of the 96.34.
- P12: still undefined.

## Date

2026-12-29 (report), recorded on 2026-12-30; the seconds of the clock 2026-12-31, recorded on 2027-01-01.
