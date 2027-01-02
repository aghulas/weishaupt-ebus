# Day and time of the legionella charge, and two registers of the WTC-GB while it fires, 2026-12-27

The day and the start time of the legionella protection of the system manager were set to a quarter of an hour ahead: the charge started at that
minute, both boilers fired, and the two settings were set back. During the charge, registers `6f 01` and `76 01` of the two boilers were read. Neither is
defined: the first fits the actual fan speed on record, not the load; the high byte of the second goes like the operating phase.

## Equipment

The installation of the [write tests of the same day](write-tests-2-2026-12-27.md): the system manager WCM-KA (software 66.18, `15`, circuit `ka`, and its own
heating circuit at `50`, `em1`), two boilers WTC-GB (automat software 11.04, `08` and `18`), a room unit WCM-FS (27.26, `35`) that was asked too. ebusd of the fork. The software versions are those
on record; they were not read again.

## What was done

A program that can send only the telegrams of its table: reads `50 22` and `50 00` from `31`, writes `50 23` from `ff`. Outside the seconds of a write it
read one value every 2 s and noted the telegrams the devices send by themselves. A value of a boiler came round every 16 s, the status telegram `50 0a` every 30 s, the load telegram `05 04` about every 10 s when the load moved.
The times are those of the program's clock. The manager's clock was **18 s ahead**: its broadcast of 17:14:46.0 carries 17:15:04 (`00 08 04 15 17 27 12 07 26`). The boilers were off at first.

1. 16:56:47 to 16:58:21: a read-only pass. Day Monday, time 08:30.
2. 17:06:45 to 17:08:35: the bus listened to and two rounds at rest. No fault in register 1 of the manager (`00 00` here and through the session).
3. 17:08:36 to 17:08:56: the time, then the day written, each read back 10 s later.
4. 17:21:46: stopped at the operator's request; day and time set back at 17:21:47 and read back 10 s later. The log ends there, at 17:21:57.

Two reads at `18` got no answer, at 17:21:39 and 17:21:43.

## Day and time: written, read back, acted on

| written at | message | write | acknowledge | read request | read back | read at |
|---|---|---|---|---|---|---|
| – | `ka` DHWLegionellaDay | – | – | `5d 01 01` | `01 00` Monday | 17:07:51 |
| – | `ka` LegionellaStartTime | – | – | `d5 f4 fd` | `22 00` 08:30 | 17:07:51 |
| 17:08:36 | `ka` LegionellaStartTime | `28 f4 fd 45 00` 17:15 | `00` | `d5 f4 fd` | `45 00` 17:15 | 17:08:46 |
| 17:08:46 | `ka` DHWLegionellaDay | `7c 01 01 07 00` Sunday | `00` | `5d 01 01` | `07 00` Sunday | 17:08:56 |
| 17:21:47 | `ka` DHWLegionellaDay | `e8 01 01 01 00` Monday | `00` | `5d 01 01` | `01 00` Monday | 17:21:57 |
| 17:21:47 | `ka` LegionellaStartTime | `a4 f4 fd 22 00` 08:30 | `00` | `d5 f4 fd` | `22 00` 08:30 | 17:21:57 |

Four minutes later both were read again on the bus by another program: Monday and 08:30 (decoded values, no bytes on record).

| time | seen | bytes |
|---|---|---|
| 17:14:21.8 | status broadcast of the manager: no hot-water load | `01 00 00 00 ff 18 ff 23 00 08 80 07 0e` |
| 17:14:41.8 | the same: `DHWLoad` on. **By the manager's clock this is 17:15:00** | `01 00 00 80 ff 18 ff 23 00 08 80 07 0e` |
| 17:14:47.4 | heat demand to boiler 1: hot-water setpoint 60.0 °C, at 17:14:35.8 still 8.0 | `55 05 50 05 00 80 00 78 ff`, before `55 03 80 01 00 80 00 10 ff` |
| 17:14:48.7 | heat demand to boiler 2: power requested, 60.0 °C | `ee 05 50 05 00 80 c8 78 ff`, before `00 03 80 01 00 80 00 10 ff` |
| 17:15:26.9 to 17:15:42.9 | boiler 2: ionisation from 0 to 8.5 µA, the flame is lit in between | `Operation`: `00 29 00 32`, then `00 26 55 3c` |
| 17:15:47.3 | boiler 1: power requested | `66 05 50 05 00 80 8a 78 ff` |
| 17:16:12.9 to 17:16:28.9 | boiler 1: ionisation from 0 to 14.1 µA | `Operation`: `00 22 00 32`, then `00 27 8d 32` |

The setpoint in force, register 3 of the manager, went with it:

| message | read request | 17:14:30 | 17:15:18 to 17:21:43, nine reads |
|---|---|---|---|
| `ka` DHWSetValue | `e4 03 00` | `50 00` 8.0 | `58 02` 60.0 |

- **Proven: the manager acts on both settings, changed the same day.** Six minutes after the writes the load began at the minute written, and the boilers fired one and two minutes later. The charge is the
  legionella charge: it asks for 60.0 °C, the `LegionellaSetpoint` on record (60.0, [2026-12-20](service-tool-pass-2026-12-20.md)), and not the 50.0 °C of `DHWSetpoint` there. Neither was read in this session.
- **7 made the charge run on a Sunday.** 2026-12-27 was a Sunday, the manager's clock broadcast carries weekday `07`, and its weekday register gave the same number (below). With 1 for Monday and 2 for Tuesday
  already read back, and Sunday the seventh day in the list of the vendor tool, 7 is Sunday. One charge alone would also fit "daily", the entry after Sunday in that list
  ([record](vendor-tool-hypotheses-2026-12-19.toml)): its number has still not been seen on a device.
- **The time counts in quarter hours of the manager's own clock**: 69 (`45`) is 17:15.

| message | read request | answer | value | read at |
|---|---|---|---|---|
| `em1` SystemWeekday | `61 21 01` | `07 00` | Sunday | 16:57:53, 17:07:51, 17:08:36 |

### What setting them back did not do

**It did not stop the charge within the ten seconds that were logged after it.** The status of the manager at 17:21:51.8 still has `DHWLoad` on (`01 00 48 80 ff 81 ff 23 00 08 80 07 4c`), the demand to boiler 1 at
17:21:55.9 still asks for power and 60.0 °C (`66 03 50 05 00 80 c8 78 87`), and boiler 2 at 17:21:50.4 is in operation (`01 06 7f 62 2b 88 ff ff 00 80 c3 fe ff`). Whether the charge then ran to its normal end was not logged.

## Register `6f 01` (0x016f, 367) of the boilers: probably the actual fan speed

Request `50 22`, `d5 6f 01`, at `08` and `18`. `00 00` in every read at rest, as in the [register survey](register-survey-findings.md). Below, every answer that is not 0. Beside it, for the same boiler: `Operation` (memory read) 12 s before / 4 s after,
the last / next load the boiler sent by itself (`05 04` or `50 0a`), and the last / next phase of its status. "Ratio" is the register over the mean of the two sent loads, given only
where the flame is on in both reads of `Operation` and the two sent loads lie at most 3 apart.

| boiler | time | answer | load, `Operation` | load, sent | ionisation µA | phase | ratio |
|---|---|---|---|---|---|---|---|
| `08` | 17:16:08.8 | `0a 00` 10 | 23 / 34 | 23 / 23 | 0.0 / 0.0 | 0 / 1 |  |
| `08` | 17:16:24.8 | `26 00` 38 | 34 / 39 | 29 / 43 | 0.0 / 14.1 | 1 / 6 |  |
| `08` | 17:16:40.8 | `23 00` 35 | 39 / 41 | 38 / 43 | 14.1 / 13.4 | 6 / 6 |  |
| `08` | 17:16:56.8 | `32 00` 50 | 41 / 58 | 48 / 59 | 13.4 / 19.2 | 6 / 6 |  |
| `08` | 17:17:12.9 | `3a 00` 58 | 58 / 71 | 63 / 67 | 19.2 / 20.5 | 6 / 6 |  |
| `08` | 17:17:28.9 | `45 00` 69 | 71 / 77 | 73 / 77 | 20.5 / 20.5 | 6 / 6 |  |
| `08` | 17:17:44.9 | `48 00` 72 | 77 / 80 | 78 / 79 | 20.5 / 21.1 | 6 / 6 | 0.92 |
| `08` | 17:18:00.9 | `49 00` 73 | 80 / 79 | 80 / 78 | 21.1 / 21.1 | 6 / 6 | 0.92 |
| `08` | 17:18:17.0 | `46 00` 70 | 79 / 73 | 77 / 72 | 21.1 / 21.1 | 6 / 6 |  |
| `08` | 17:18:32.9 | `43 00` 67 | 73 / 67 | 72 / 69 | 21.1 / 21.1 | 6 / 6 | 0.95 |
| `08` | 17:18:48.9 | `3a 00` 58 | 67 / 58 | 67 / 59 | 21.1 / 20.5 | 6 / 8 |  |
| `08` | 17:19:04.9 | `35 00` 53 | 58 / 41 | 59 / 44 | 20.5 / 0.0 | 6 / 8 |  |
| `08` | 17:19:20.9 | `19 00` 25 | 41 / 23 | 0 / 0 | 0.0 / 0.0 | 8 / 0 |  |
| `08` | 17:20:08.9 | `0a 00` 10 | 25 / 41 | 23 / 42 | 0.0 / 0.0 | 1 / 6 |  |
| `08` | 17:20:24.9 | `24 00` 36 | 41 / 38 | 42 / 39 | 0.0 / 12.7 | 1 / 6 |  |
| `08` | 17:20:40.9 | `23 00` 35 | 38 / 38 | 38 / 40 | 12.7 / 14.7 | 6 / 6 | 0.90 |
| `08` | 17:20:56.9 | `25 00` 37 | 38 / 42 | 40 / 43 | 14.7 / 18.6 | 6 / 6 | 0.89 |
| `08` | 17:21:12.9 | `28 00` 40 | 42 / 46 | 43 / 46 | 18.6 / 19.8 | 6 / 6 | 0.90 |
| `08` | 17:21:28.9 | `2c 00` 44 | 46 / 48 | 47 / 48 | 19.8 / 19.8 | 6 / 6 | 0.93 |
| `08` | 17:21:44.9 | `2e 00` 46 | 48 / – | 48 / 50 | 19.8 / – | 6 / – |  |
| `18` | 17:15:06.8 | `16 00` 22 | 0 / 26 | 0 / 0 | 0.0 / 0.0 | 0 / 0 |  |
| `18` | 17:15:22.8 | `0b 00` 11 | 26 / 41 | 23 / 33 | 0.0 / 0.0 | 0 / 5 |  |
| `18` | 17:15:38.8 | `25 00` 37 | 41 / 38 | 42 / 39 | 0.0 / 8.5 | 0 / 5 |  |
| `18` | 17:15:54.8 | `23 00` 35 | 38 / 47 | 38 / 41 | 8.5 / 13.4 | 5 / 6 | 0.89 |
| `18` | 17:16:10.8 | `34 00` 52 | 47 / 65 | 57 / 63 | 13.4 / 18.0 | 6 / 6 |  |
| `18` | 17:16:26.9 | `41 00` 65 | 65 / 70 | 63 / 69 | 18.0 / 18.0 | 6 / 6 |  |
| `18` | 17:16:42.8 | `40 00` 64 | 70 / 70 | 69 / 72 | 18.0 / 18.6 | 6 / 6 | 0.91 |
| `18` | 17:16:58.8 | `41 00` 65 | 70 / 72 | 69 / 72 | 18.6 / 18.0 | 6 / 6 | 0.92 |
| `18` | 17:17:14.9 | `43 00` 67 | 72 / 80 | 73 / 78 | 18.0 / 18.6 | 6 / 6 |  |
| `18` | 17:17:30.9 | `4d 00` 77 | 80 / 86 | 82 / 88 | 18.6 / 18.6 | 6 / 6 |  |
| `18` | 17:17:46.9 | `53 00` 83 | 86 / 91 | 88 / 90 | 18.6 / 18.6 | 6 / 6 | 0.93 |
| `18` | 17:18:03.0 | `54 00` 84 | 91 / 90 | 91 / 90 | 18.6 / 19.2 | 6 / 6 | 0.93 |
| `18` | 17:18:18.9 | `50 00` 80 | 90 / 84 | 85 / 83 | 19.2 / 18.6 | 6 / 8 | 0.95 |
| `18` | 17:18:34.9 | `4d 00` 77 | 84 / 77 | 83 / 78 | 18.6 / 19.2 | 6 / 8 |  |
| `18` | 17:18:50.9 | `44 00` 68 | 77 / 68 | 73 / 68 | 19.2 / 19.2 | 6 / 8 |  |
| `18` | 17:19:06.9 | `2e 00` 46 | 68 / 39 | 68 / 48 | 19.2 / 0.0 | 6 / 8 |  |
| `18` | 17:19:22.9 | `1a 00` 26 | 39 / 27 | 0 / 0 | 0.0 / 0.0 | 8 / 0 |  |
| `18` | 17:19:38.9 | `0d 00` 13 | 27 / 23 | 0 / 0 | 0.0 / 0.0 | 0 / 0 |  |
| `18` | 17:20:10.9 | `19 00` 25 | 23 / 26 | 0 / 0 | 0.0 / 0.0 | 0 / 4 |  |
| `18` | 17:20:26.9 | `06 00` 6 | 26 / 41 | 0 / 23 | 0.0 / 0.0 | 0 / 4 |  |
| `18` | 17:20:42.9 | `27 00` 39 | 41 / 39 | 42 / 39 | 0.0 / 11.4 | 4 / 6 |  |
| `18` | 17:20:58.9 | `23 00` 35 | 39 / 38 | 38 / 38 | 11.4 / 11.4 | 4 / 6 | 0.92 |
| `18` | 17:21:14.9 | `25 00` 37 | 38 / 41 | 38 / 40 | 11.4 / 16.7 | 6 / 6 | 0.95 |
| `18` | 17:21:30.9 | `28 00` 40 | 41 / 44 | 43 / 43 | 16.7 / 18.0 | 6 / 6 | 0.93 |

**What does not fit: the load in %.** Forks of the definitions for Wolf devices call this register the power in %. In the sixteen reads with a ratio it is below the sent load every time, by 1 to 8.
It is not 0 while the boiler sends load 0: 22 at `18` 17:15:06, 25, 26 and 13 after the stop, 25 at `18` 17:20:10. The load of `Operation` is not 0 around those reads either, except before the first (0, then 26). But it was `00 00` at `18` 17:19:54.9,
where `Operation` gave load 23 at 17:19:43.0 and again at 17:19:59.0, and 10 or 11 beside loads of 23 to 41 at a start. So it is no second path to `Load`, neither the one sent nor the one in the memory.

**What fits: the actual speed of the fan in 1/s**, the field `FanSpeedActual` of `FanOperation` (RAM `77`).

- Same numbers at the same load. The ratios lie between 0.89 and 0.95. Pairs of load and `FanSpeedActual` on record ([displays](on-site-displays-2026-11-29.md)): 25 and 23, 38 and 35 (three times), 63 and 58, each 0.92. This register: 35 beside 38 at `18` 17:20:58,
  and at `08` 17:20:40 with `Operation` at 38 before and after.
- The manual gives 5 520 1/min as the highest fan speed of this boiler ([units](bc-live-value-units.md)), 92 1/s. The highest value here is 84, between two loads of 91 and 90: 0.93 times.
- It turns before the start and after the stop, as a fan does. On 2026-12-15 `FanSpeedActual` was 24 in phase 0 before a start, with the set speed at 0 ([record](boiler-status-demand-bits.md)); here 22 and 25. The set speed is therefore the poorer candidate.
- The low values 10, 11, 10 and 6 all come at the beginning of a start, before the pre-purge; phase 1 there is the check of the fan at standstill. In two of the starts, at `18`, the fan had turned faster just before (22, 25).
- Not a percentage of the fan drive: `FanPWM` was 27 beside a speed of 23, 46 or 47 beside 35, 99 beside 58.

**Limits.** `FanOperation` was not read in this session: the match rests on readings of other days. Load and register were never read at the same moment, and differ more while the load moves. **To settle it**: `6f 01` and `FanOperation` read one after the other,
at rest, through a start, at a steady flame and through a stop. If equal, the register is a second path (level `service`).

## Register `76 01` (0x0176, 374) of the boilers: a phase in the high byte, the low byte unknown

Request `50 22`, `61 76 01`. All reads, equal neighbours in one line; the status telegram `50 0a` last before, during and next after them.

| boiler | read | reads | answer | high byte | low byte | phase before | phases during | phase after |
|---|---|---|---|---|---|---|---|---|
| `08` | 16:58:01.4 to 17:16:00.8 | 30 | `0d 00` | 0 | 13 | 0 at 16:57:45.0 | 0 | 1 at 17:16:09.1 |
| `08` | 17:16:16.8 | 1 | `0d 02` | 2 | 13 | 1 at 17:16:09.1 | – | 6 at 17:16:38.8 |
| `08` | 17:16:32.8 | 1 | `0d 06` | 6 | 13 | 1 at 17:16:09.1 | – | 6 at 17:16:38.8 |
| `08` | 17:16:48.8 to 17:18:56.8 | 9 | `12 06` | 6 | 18 | 6 at 17:16:38.8 | 6 | 8 at 17:19:07.9 |
| `08` | 17:19:12.9 to 17:19:44.9 | 3 | `12 00` | 0 | 18 | 8 at 17:19:07.9 | 0 | 1 at 17:20:07.6 |
| `08` | 17:20:00.9 | 1 | `12 01` | 1 | 18 | 0 at 17:19:37.8 | – | 1 at 17:20:07.6 |
| `08` | 17:20:16.9 | 1 | `12 03` | 3 | 18 | 1 at 17:20:07.6 | – | 6 at 17:20:37.5 |
| `08` | 17:20:32.9 | 1 | `12 06` | 6 | 18 | 1 at 17:20:07.6 | – | 6 at 17:20:37.5 |
| `08` | 17:20:48.9 to 17:21:36.9 | 4 | `0d 06` | 6 | 13 | 6 at 17:20:37.5 | 6 | 6 at 17:21:37.1 |
| `18` | 16:58:03.4 | 1 | `00 00` | 0 | 0 | 0 at 16:57:48.8 | – | 0 at 16:58:19.0 |
| `18` | 17:08:02.0 to 17:14:58.8 | 25 | `0e 00` | 0 | 14 | 0 at 17:07:43.9 | 0 | 0 at 17:15:10.4 |
| `18` | 17:15:14.8 | 1 | `0e 01` | 1 | 14 | 0 at 17:15:10.4 | – | 5 at 17:15:40.0 |
| `18` | 17:15:30.8 | 1 | `0e 03` | 3 | 14 | 0 at 17:15:10.4 | – | 5 at 17:15:40.0 |
| `18` | 17:15:46.8 | 1 | `0e 05` | 5 | 14 | 5 at 17:15:40.0 | – | 6 at 17:16:09.7 |
| `18` | 17:16:02.8 to 17:18:58.8 | 12 | `10 06` | 6 | 16 | 5 at 17:15:40.0 | 6 | 8 at 17:19:08.3 |
| `18` | 17:19:14.8 to 17:20:19.0 | 5 | `10 00` | 0 | 16 | 8 at 17:19:08.3 | 0 | 4 at 17:20:38.1 |
| `18` | 17:20:34.9 | 1 | `10 03` | 3 | 16 | 0 at 17:20:07.8 | – | 4 at 17:20:38.1 |
| `18` | 17:20:50.9 | 1 | `10 06` | 6 | 16 | 4 at 17:20:38.1 | – | 6 at 17:21:07.5 |
| `18` | 17:21:06.9 to 17:21:22.9 | 2 | `0e 06` | 6 | 14 | 4 at 17:20:38.1 | 6 | 6 at 17:21:50.4 |

**High byte: fits the operating phase** (`OperatingPhase` of the status, i10: 1 fan check at standstill, 2 pre-purge speed reached, 3 pre-purge, 4 ignition speed reached, 5 ignition, 6 in operation, 8 post-purge).

- 0 at rest; on a start 1, 2 or 3, 5 and 6, in the order of the phases; 6 in all 19 reads that lie between two status telegrams of phase 6; 0 after the stop.
- **4 and 8 were in the status but never in the register.** 4 was sent once and no read fell on it. 8 was sent at 17:19:07.9 by `08` and at 17:19:08.3 by `18`; the reads 5.0 and 6.5 s later gave 0. The post-purge may have been over: MFA1, which stays
  on to its end, read off at 17:19:16.9 and 17:19:19.1. That the register shows 8 at all is not shown.
- So the high byte is likely the phase, a second path to a value that is sent every 30 s anyway. No read stands beside a status of the same second.

**Low byte: unknown.**

- 13 at `08` and 14 at `18` at rest, 18 and 16 in the first run, 13 and 14 again in the second. In all four starts it changed once, 4 to 36 s after the flame was lit (the reads allow no
  closer figure). It then stayed through the rest of the run, and after the first run through the stop up to the next flame.
- It is 0 once, at `18` 16:58:03, and 14 at 17:08:02; nothing was logged from 16:58:21 to 17:06:45. The survey of 2026-11-19 had 14 at `08` and 0 at `18`.
- It is not the operating code of RAM `70` (`20` or `00` at rest, `0e` at the ignition, `0f` with the flame, [record](boiler-firing-values.md)), nor the load, the ionisation or the pump speed beside it.
- As one number of 16 bits the answer means nothing: 1549 is `0d 06`.

Two records of the oil boiler WTC-OB call register 374 "operating state", one adding "n/a here", and register 373 (`75 01`) the operating phase ([first](wtc-ob-18b-public-repository.md), [second](wtc-ob-18b-owner-reads.md)). Here `75 01` answered `00 00` at rest in the survey and was not read in
this session. **Next**: `75 01`, `76 01` and the status through several starts; the low byte against the length of the start or a count.

## Registers 3 and 2575 of the manager

- Register 3 follows the hot-water setpoint of the demand from 8.0 to 60.0 (above). At the room unit `35`, behind the manager, it answered `00 80`, no value, during the charge as before.
- Register 2575 (`9a 0f 0a`) of the manager, seen until now with 3 only, answered `03 00` nine times and `05 00` nine times. The second byte of its heat demand takes the same two values, in turn every 10 s, at rest and during the charge alike. In 12 of the 18 reads
  the register equals that byte of the last demand to boiler 1, sent 3.1 to 7.7 s before; in the other six, 8.9 to 11.5 s after the last demand, it already equals the next one, sent 0.2 to 1.4 s later. So the register and the byte are very
  likely one value, which changes shortly before it is sent. `35` answered `00 80`.

## Not verified

- That the charge ran to its end after the settings were set back. The next one ran on Monday 2026-12-28: 60.0 °C in force at 08:39 ([record](client-writes-2026-12-28.md)).
- That the water got warm: the hot-water sensor of the manager (`cc 0e 00`) stayed at 17.6 to 17.7 °C to the last read, at 17:21:27. During the charge of the next day it rose (same record).
- "Daily", and the days Wednesday to Saturday, on the manager. Other times: only 17:15 here, and 08:30 as set before ([2026-12-21](../docs/archive/sessions-2026-12/ebusd-test-session-2026-12-26/README.md)), were seen to start a charge. What the manager does if the time written has already passed that day.
- The same two settings of the room units: written and read back only.
- Other automats and other software versions for the two registers.

No definition was made or changed from this record.
