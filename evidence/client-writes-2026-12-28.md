# Four writes from Home Assistant, one start time for room units 1 and 2, a legionella charge in a holiday period, 2026-12-28

Decoded values noted by the operator's session, with their times. No telegram was kept: this record gives no bytes and no fixture.

## Equipment

The installation of the [write tests of the day before](write-tests-2026-12-27.md): the system manager WCM-KA (66.18, `15`, `ka`), the room unit WCM-FS for heating circuits 1 and 2 (27.26, `35` and `75`, `fs1` and `fs2`), the
heating module of circuit 2 (72.03, `51`, `em2`), two boilers WTC-GB. The software versions are those on record. The definitions 4.9.0, the bridge 0.7.0 (it writes from `ff`) and the Home Assistant integration 2.17.0.

## Four writes through the bridge and the integration

Between 08:23 and 08:33 the operator changed two settings in Home Assistant and set them back, confirming each write there. Each was read back by the bridge.

| setting | level | before | written | set back |
|---|---|---|---|---|
| `em2` SolarSetpointReduction | none | 0.0 K | 0.5 K, read back | 0.0 K, read back |
| `fs1` LegionellaStartTime | `install` | 22:00 | 21:45, read back | 22:00, read back |

The devices take these two values: known from the day before, with the telegrams (lines 22 and 17 there). New is the whole way from a client: a setting without a level and one at `install`, whose value is a time of day (type `TTQ`).
The solar yield of circuit 2 was off, so the first had no effect to see.

## `fs1` and `fs2` keep one `LegionellaStartTime`

| time | read at `fs2` | what had been done at `fs1` |
|---|---|---|
| 08:14:38 | 22:00 | nothing yet |
| 08:31:42 | 21:45 | 21:45 written |
| 08:33:29 | 22:00 | 22:00 written back |
| 08:37:42 | 22:00 | nothing more |

**`75` followed `35` both times**, with no write to `75`: the operator's clients wrote nothing there. `fs2` has no write line for this setting, so the bridge could not. It is the pattern of the settings in
[room-units-shared-store.md](room-units-shared-store.md), section 8.

Use in the definitions (after 4.9.1): `fs2/LegionellaStartTime` carries `shared_with = "fs1/LegionellaStartTime"`. It is read as before and never had a write line.

## The legionella charge runs in a holiday period

2026-12-28 was a Monday; the manager's protection was set to Monday 08:30 ([record](hot-water-start-2026-12-27.md)). The room units held a holiday period from 2026-12-23 to 2027-01-02 ([bytes](write-tests-2-2026-12-27.md), "Standby
clears the years" and lines 54 to 65), found unchanged that morning.

| time | read | value |
|---|---|---|
| 08:39 | `ka` DHWSetValue, setpoint in force | 60.0 °C |
| 08:39 | hot-water temperature of the manager | 43.3 °C |
| 08:42 | the same | 44.1 °C |
| 11:48 | the same | 59.7 °C |
| 12:50 | the same | 58.8 °C |

At rest the day before the setpoint in force was 8.0, and 60.0 during the charge. So **the manager made its weekly charge although the room units were on holiday**, and the water got to 59.7 °C.
The charge of 2026-12-27 fell in the same period.

## Not verified

- The telegrams of the four writes and of the reads at `fs2`; a write to `fs2`, which the definitions do not offer; `fs3` while the value stood changed.
- The minute at which the charge of 2026-12-28 started, its end and its highest temperature (59.7 °C is the highest of four reads). A holiday period of the manager itself, if it has one.
- That a room unit acts on its own `LegionellaStartTime`.

## Date

2026-12-28.
