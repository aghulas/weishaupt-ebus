# Reads through the bridge, 2026-12-01: operating mode, status broadcast, fault logs

## What

What the deployed bridge shows, without a write and without a raw read, on four points left
open in `docs/plan.md`:

1. `OperatingMode` (`12 01`) of `fs1`, `fs2`, `fs3`, `em2`, `em3`;
2. the status broadcast `KaStatus` (`f1 fe 50 0a`): the questioned bit names and the phase byte
   ([broadcast-kastatus.md](broadcast-kastatus.md),
   [second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md), section 3);
3. the fault logs: whether `ErrorDevice` / `ErrorType` can be tied to the entries 191 and 181
   the room units showed on 2026-11-29
   ([on-site-displays-2026-11-29.md](on-site-displays-2026-11-29.md), section 3);
4. what still needs a raw read, and the smallest read-only way to one.

No definition is added or changed by this record. Nothing was sent to the bus by this work: the
values are the ones the bridge's ebusd polls or hears.

## Equipment

Two WTC-GB 250 (automat software 1104), WCM-KA 3.0 (266.18), two WCM-EM (372.03), two WCM-FS
room units (327.26), one for circuits 1 and 2 (`35`, `75`), one for circuit 3 (`f5`). Bridge
`weishaupt2mqtt` 0.1.5 (add-on 0.1.6) with definitions 2.0.1, ebusd 26.1.p20261120, source `31`,
writes disabled (`writes.enabled` false in `bridge/info`).

## How the values were read

- **MQTT, retained state** of the bridge: `weishaupt/<circuit>/state`, `weishaupt/<circuit>/faults`,
  `weishaupt/bridge/info`, read once at 10:10. The field `_updated` of a state is one time per
  circuit, not per message, so it does not date a single value.
- **Add-on log** of the bridge, which carries the log of its ebusd at level notice: one line per
  polled read (`sent read <circuit> <message> QQ=31: <value>`) and per telegram heard
  (`received update-read …`), with the time of the bridge host. This is what dates each value
  below. One read of the log returns its last 5 000 lines, about 31 minutes; it was read at
  10:10, 10:31 and 10:37 with filters that drop the steady lines, so that any other pattern
  would show. Window covered: **09:39:45 to 10:35:13**, where the log ends (the add-on was then
  stopped by the operator's side for an unrelated read; not part of this record).
- **Long-term statistics of the home-automation recorder** (hourly minimum, maximum and mean of
  the two burner loads, hourly change of the two start counters, 2026-11-30 10:00 to 2026-12-01
  10:00), only to say when burners start and stop.

## 1. `OperatingMode` (`12 01`)

Topic: field `OperatingMode` of `weishaupt/fs1/state`, `fs2`, `fs3`, `em2`, `em3`. Polled reads
in the log:

| Time | Circuit | Value | Number |
|---|---|---|---|
| 10:00:06 | `em2` | `HeatingProgram2` | 12 |
| 10:00:10 | `em3` | `HeatingProgram2` | 12 |
| 10:00:12 | `fs1` | `HeatingProgram1` | 11 |
| 10:00:21 | `fs2` | `HeatingProgram1` | 11 |
| 10:00:30 | `fs3` | `HeatingProgram1` | 11 |

State of the circuits at the same time: `PowerDemand` status 187 (demand) on the three units,
room setpoint 21.0, flow setpoints 59 to 62 °C: heating at the normal level of the program.

- **Agrees with [operating-mode.md](operating-mode.md)**: 11 on the three units, which run
  heating program 1; 12 on the two modules, as on 2026-11-17. First read of this register
  through the definitions and the bridge (until 2.0.1 was bundled it was not reachable).
- **Adds no value**: 1, 3, 4, 5 and 13 are still unseen here, so the tie of `12 01` to the
  gateway's mode register still rests on 11 alone. It needs a unit set to another mode by its
  operator.
- **`em3` is refreshed.** Its `OperatingMode` was answered at 10:00:10; `SupplyHCSetTemp` and
  `SupplyHCTemp` of `em3` are polled about every 70 s (10:05:16, 10:06:25, 10:07:36, …) and its
  `HcMode` is heard every 20 s. The silence noted from 2026-11-25 is not there today.
- `OperatingMode` was read once in the window (not again at 10:30): its poll period is longer
  than 30 minutes and was not measured.

## 2. `KaStatus`

### Data

Burner context of the window (log): boiler 1 firing without a stop, load 44 to 63 %
(`Boiler1Status`, every 30 s, phase `BurnerInOperation`); boiler 2 off, the manager asking it
0 % (`bc2 PowerDemand` status 0, modulation 0.0). Boiler 2 had stopped before 09:39 (hourly
statistics: load 28 to 34 % from 08:00 to 09:00, minimum 0 in the hour after).

Three telegrams with the same layout, decoded by ebusd; the two bit bytes rebuilt from the
decoded flags:

| Telegram | Phase | Bit byte 2 | Bit byte 3 | Load | Temperatures |
|---|---|---|---|---|---|
| `KaStatus`, broadcast from `f1`, every 10 s | `BurnerOff` | `48` (`flame`, `pump`) | `00`, and `80` (`dhwpump`) from 10:15:26 to 10:28:56 | not available | 66.0 to 73.0, tank 44.0 to 51.5, set 70 |
| `Boiler1Status`, `03` → `10`, every 30 s | `BurnerInOperation` | `7f` (the three unnamed bits, `flame`, `gasvalve1`, `gasvalve2`, `pump`) | `62` (`burnerstatus`, `fan`, `circpump`) | 44 to 63 | flow 72 to 78 |
| `Boiler2Status`, `13` → `10` | `BurnerOff` | `07` (the three unnamed bits) | `00` | 0 | flow 65, set 8 |

Not one line of the three telegrams differs from these patterns between 09:39:45 and 10:35:13,
the last bit of `KaStatus` apart.

The temperatures of the broadcast are the manager's own, read at the same minute:

| Time | Broadcast field | Value | Manager register | Value | Boiler 1 |
|---|---|---|---|---|---|
| 10:09:46 – 10:09:56 | `supplytemp` | 70.0 | `ka/DeCoupleTemp` (10:09:54) | 70.2 | `bc1/SupplyTemp` 73.0 (10:09:49) |
| same | `dhwtemp` | 46.5 | `ka/DHWTemp` (10:09:54) | 46.9 | — |
| same | `supplysettemp` | 70 | `ka/HeatDemandTemp` (10:09:53) | 70.4 | `bc1 PowerDemand` flow setpoint 81.19 |
| 10:16:56 | `supplytemp` | 67.0 | `ka/DeCoupleTemp` (10:16:55) | 67.0 | — |

The hot-water load of the window:

| Time | Seen |
|---|---|
| 10:15:16 | `KaStatus`: last bit off |
| 10:15:26 | `KaStatus`: last bit (`dhwpump`) **on**, tank 45.0; `ka/DHWTemp` 45.0 at 10:15:45 |
| 10:16:10 → 10:17:29 | modulation field of the manager's `05 07` to boiler 1: 50.0 → 64.0; boiler load 51 → 63 % |
| 10:15:56 → 10:17:16 | `KaStatus` `supplytemp` 69.5 → 66.0 (the de-coupling temperature drops as the load draws) |
| 10:28:56 | `KaStatus`: last bit on, tank 50.0 |
| 10:29:06 | `KaStatus`: last bit **off**, tank 50.0; `ka/DHWTemp` 51.1 at 10:30:07 |

`ka/DHWSetpoint` 50.0 and `ka/DHWSwitchDiff` −5.0: the load starts at setpoint − 5 and ends at
the setpoint. Through the whole load the hot-water setpoint field of the manager's `05 07`
stayed 50.0, the set temperature of the broadcast stayed 70, and the same bit of
`Boiler1Status` stayed off.

### What the data supports or contradicts

- **The broadcast from `f1` is not a boiler's status here: contradicted as such, supported as
  the manager's.** With boiler 1 in phase 6 at 44 to 63 % for the whole window, the broadcast
  reads phase `BurnerOff`, load not available, and its three temperatures are the de-coupling
  sensor, the tank and the system demand of the manager. The comment of the model ("Boiler
  status the WTC broadcasts") holds for the telegrams `03` → `10` and `13` → `10`, not for the
  broadcast on an installation with a system manager.
- **The phase byte of the broadcast does nothing on this installation**: 0 with a boiler
  firing (this window), 0 over burner starts and stops (2026-11-29, section 7 of the display
  record). The boiler's phase is in `Boiler1Status` / `Boiler2Status`. Whether the byte takes
  a fault number when the manager has a fault is not answered: `ka/ErrorStatus` read 0
  throughout.
- **`dhwpump` (last bit): supported as the manager's hot-water load**, now in normal operation
  with both ends dated and tied to the switching difference, not only at the one-time load of
  2026-11-29. Pump or load request is still not separated. On a boiler's own telegram the bit
  stayed off during the load: there it is another signal, unseen.
- **`flame` (bit `08`)**: on in the broadcast for the whole window with boiler 1 firing, which
  fits "a burner of the cascade is firing" (it followed the burner of boiler 1 on 2026-11-29).
  Not separated from "boiler 1" as such: boiler 2 did not fire alone in the window.
- **`pump` (bit `40` of byte 2)**: on in the broadcast (as on 2026-11-18 with `flame` off), on
  for the firing boiler, off for boiler 2 without a demand. Consistent with the name; no
  transition seen.
- **`burnerstatus` (bit `02` of byte 3): the doubt of the second installation is not reproduced
  here.** On the WTC-GB the bit is off with the burner off and no demand (`00`, boiler 2) and
  on with the burner on (`62`, boiler 1); there it was on in all three samples, burner off
  included. The state that would decide is a burner off while its boiler still has a demand
  (a pause between two cycles): not in the window.
- **`circpump` (bit `40` of byte 3)** against the other installation's reading "burner demand,
  heating": **not separated**. On for the boiler with a demand and a running pump, off for the
  boiler with neither. Never set in the manager's broadcast.
- **`fan` (bit `20` of byte 3)**: on with the burner on, off with it off; nothing more.
- **`gasvalve1`, `gasvalve2`**: on only on the firing boiler; never set in the broadcast.
- **The three unnamed bits of byte 2** are `1 1 1` on both boilers' telegrams, firing or off,
  and `0 0 0` in the manager's broadcast (the other installation's boiler: `1 1 1`). They do
  not follow the burner.
- **`fluegastemp`** is not available in all three telegrams, as before.

`burnerstatus`, `fan` and `circpump` take the same value in every line of the window: only a
burner start or stop separates them (pre-purge with the fan before the flame, post-purge, the
pump run-on, a pause with the demand kept). On 2026-11-30 the starts came mostly
between 18:00 and 02:00 (11, 14, 0, 9, 5, 6, 6, 5 starts of boiler 1 per hour from 18:00, none
from 05:00 to 10:00): one log read of 31 minutes in an evening holds several.

### Second window, 11:11 to 12:30, and where the bit names are settled

After the add-on was updated and restarted (11:11, definitions 2.1.0), the log was read four
more times with the same filters (11:17, 11:41, 12:06, 12:30; each read overlaps the one
before). Not one line of `KaStatus`, `Boiler1Status` or `Boiler2Status` differs from the three
patterns of the table above: boiler 1 firing (51 to 54 % at the reads), boiler 2 off, no burner
start or stop on either boiler. The collection was stopped there on the owner's word.

So this record separates nothing between `burnerstatus`, `fan` and `circpump`. The question is
settled elsewhere, from ten days of telegrams with their starts and stops:
[boiler-status-demand-bits.md](boiler-status-demand-bits.md) shows that bits `02` and `20` of
the third status byte of the boilers' own telegrams follow the manager's demand, not the burner
and the fan, and that bit `40` stays on through the pump run-on. Today's steady patterns fit
it: both bits on for the boiler the manager asks (`bc1 PowerDemand` status 102), both off for
the one it does not (`bc2 PowerDemand` status 0).

## 3. Fault logs

Read by the bridge on 2026-12-01 (log, 10:00:03 to 10:00:35), entry 0 of each device (the
selector `ErrorId` reads 0 everywhere):

| Circuit | Code | `ErrorType` | `ErrorDevice` | Time of the entry |
|---|---|---|---|---|
| `em1` (the manager's log) | 0 | 10 | 1 | 7 November, year 26, 03:30 |
| `fs1` | 0 | 3 | 0 | 1 September, year 0, 03:51 |
| `fs2` | 0 | 3 | 0 | 1 September, year 0, 03:51 |
| `fs3` | 0 | 3 | 0 | 1 September, year 0, 03:51 |

Boiler histories (`weishaupt/bc1/faults`, `bc2/faults`; pointers read at 09:59:46 and
09:59:51): pointer 561 with W12, W12, W12, W12, F11, W12 on `bc1`, pointer 521 with six F36 on
`bc2`, byte for byte the entries of 2026-11-16 ([bc-fault-history.md](bc-fault-history.md)).
The `counters` list of the two `faults` topics carries `count: null` for every number, while
`FaultCounters1`–`7` in the `state` topics hold the counts (a point for the bridge, not for
the definitions).

- **The entries 191 and 181 cannot be tied today.** The bridge publishes entry 0 only, and
  entry 0 of the room units is a code 0 (end of a fault). It is entry 1 of the list the vendor
  tool showed for `f5` on 2026-11-20 (01.09.2000, 03:51, code 0;
  [service-tool-ui-exploration.md](service-tool-ui-exploration.md), "Second visit"); 191 and
  181 are at the selector positions 1 and above (181 at position 4 of `f5` in that list, shown
  as position 05 on the display). Reaching them means writing the selector `ErrorId`, which
  this work does not do (rule 7).
- **Nothing new was logged**: the room units and the manager return the entries of
  2026-11-18 / 2026-11-20; the power cut of 2026-11-29 left no entry at position 0.
- **What entry 0 does give**: `ErrorDevice` 0 on the room units, whose display shows the
  origin "KA#" on every entry (2026-11-29): 0 = the manager, as the vendor tool shows it in
  the window of `35`. One value, one text.
- **Candidate reading from the registers already recorded**, put side by side here for the
  first time: the two fields follow the origin of the entry and the device that keeps the
  log, not the code.

  | Log of | Entry | Code | `ErrorType` | `ErrorDevice` | Origin shown | Source |
  |---|---|---|---|---|---|---|
  | `35` | 10 | 191 | 3 | 0 | KA | vendor tool, 2026-11-20 |
  | `f5` | 10 | 191 | 3 | 0 | WTC in the tool's window, KA# on the display | vendor tool, 2026-11-20 |
  | `35`, `75`, `f5` | 1 | 0 | 3 | 0 | KA# on the display | bridge, today |
  | `15` | 10 | 181 | 9 | 0 | KA | vendor tool, 2026-11-20 |
  | `50` (= `15`) | 1 | 0 | 10 | 1 | WTC 1 or WTC 2 | bridge, today |

  `ErrorType` is 3 in a room unit's log for code 0 and for code 191 alike; 9 for an entry of
  the manager about itself; 10 for an entry of the manager about a boiler. `ErrorDevice` is 0
  for the manager and 1 for a boiler entry. Five rows, three values: a candidate, not a value
  list.

## 4. What still needs a raw read

Not reachable through the bridge, because each needs a telegram that no definition carries:

- **`50 03` on the automats `08` and `18`** (display slots; the eight slots and their
  telegrams are listed in [second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md),
  the list at its end), to learn whether a WTC-GB answers the service at all and, if so, to read the
  parameters that have no byte established (P20, P23, P34, P40, P43 among them,
  `docs/discoveries.md`).
- **On the room unit `35`**: the four registers unknown here (81 `94 51 00`, 373 `85 75 01`,
  466 `81 d2 01`, 1497 `39 d9 05`), register 306 `35 32 01`, register 1 `5c 01 00` and the
  clock registers 290 to 294.
- **Fault-log entries 1 to 9** are not a raw-read matter: they need the selector write.

Why the bridge cannot: its ebusd is started bound to the loopback of the add-on, without
`--enablehex`, and the bridge exposes decoded messages only (`docs/reference/mqtt-contract.md`,
principle 2). The stock ebusd add-on that served such reads until 2026-11-25 is no longer
installed.

**Smallest read-only way (proposal).** Nothing installed, nothing changed on the bridge host:

1. the operator stops the bridge add-on (its entities go unavailable; the adapter takes one
   client);
2. a stock ebusd runs on the workbench against the adapter, source `31`, with `--enablehex`
   and an empty configuration path (so it polls nothing and scans nothing by itself);
3. the listed telegrams are sent one at a time with `hex` (`50 03` with one slot byte; `50 22`
   reads with their check byte). Every one is a read service; no `50 04`, `50 23`, `09 03`;
4. ebusd is stopped and the add-on started again. About ten minutes.

Two larger ways, for a need that returns: a probe file of read-only messages in a test build
of the definitions (the bridge polls and logs them like any read; costs an add-on rebuild), or
a raw-read command in the bridge limited to a list of read services (a change in the bridge).

## Date

2026-12-01, 09:39 to 10:35 and 11:11 to 12:30 (bridge host time).

## Not verified

- `OperatingMode` with a value other than 11 (units) and 12 (modules); its poll period.
- Everything about `KaStatus` that needs a transition: `burnerstatus` against `fan` and
  `circpump`, `pump`, the bit `flame` of the broadcast with boiler 2 firing alone or with no
  burner on, the phase byte under a fault. The two windows (56 and 79 minutes) hold one steady state and
  one hot-water load, no burner start or stop. For bits `02`, `20` and `40` of the boilers'
  telegrams see [boiler-status-demand-bits.md](boiler-status-demand-bits.md); the bits of the
  manager's broadcast (`flame`, `pump`) are not covered there.
- The candidate reading of `ErrorType` / `ErrorDevice`: no entry with a code was read through
  the definitions; which of WTC 1 / WTC 2 device 1 is; any other value.
- The raw reads of section 4 are not in this record: they were sent the same morning, on the
  owner's word, by the way proposed above, and are in
  [raw-probe-2026-12-01.md](raw-probe-2026-12-01.md).
