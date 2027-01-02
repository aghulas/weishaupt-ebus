# Read-only ebusd session, not dated: the hypotheses a site with a system manager can settle

Prepared on 2026-12-27, not run. For an installation with a system manager WCM-KA, two boilers WTC-GB (software 1104), three room
units WCM-FS and two mixing modules WCM-EM. It replaces the "second reading" (hot-water push) of the session of
[2026-12-26](../../archive/sessions-2026-12/ebusd-test-session-2026-12-26/README.md); its first reading, the burner run, was done on 2026-12-27
([record](../../../evidence/hot-water-start-2026-12-27.md)); left of it: `6f 01` beside `FanOperation`, and `76 01` beside `75 01` and the status, not in the files below.

Of the 343 hypotheses open on 2026-12-27, eight can be settled there, three of them only if a contact, a fault or a counter happens to help (h010, h028, h494). No reading asks for a write: the operator acts on a panel, ebusd
only reads.

| File | Content |
|---|---|
| `probe/l-states.csv` | 19 reads, one round in about 38 s at one read every 2 s, and four telegrams the devices send by themselves |
| `probe/m-fault-log.csv` | 20 reads, about 40 s |
| `probe/SHA256SUMS` | the sums to compare after the copy |

`mkprobe.py` writes both files and checks its identifiers against those on record. Stock ebusd 26.1 loads them without an error and finds
no write message. They were not tried on the simulated bus.

## Before stopping the bridge: nothing to stop

Two questions need decoded whole numbers only, which the bridge already reads:

- **`ErrorType` and `ErrorDevice`.** Their newest entry had code 0 so far. If `ErrorCode` of `em1`, `fs1` or `fs3` is no longer 0, note it with
  `ErrorType`, `ErrorDevice` and the time of the entry, and read the same entry on the panel: number, origin (`KA#`, `WTC-G#1`, `WTC-G#2`), time.
- **`CurrentStartOptimisation`.** Go on only when `fs1` or `fs3` shows 255: the raw read then tells `ff 00` from `ff ff`.

## The telegrams

| Id | To | `50 22` / `50 00` request | On record | Beside it | Settled when |
|---|---|---|---|---|---|
| h012 `ka/OutputMFA2State` | `15` | `15 50 22 03 36 8e 0a` | `00 00` | output test, screen 527, MFA 2: the relay clicks; or byte 2 of the manager's heat demand at `04` | `01 00` with the output on, `00 00` before and after |
| h021 `em2`, `em3/VoltageOutputState` | `51`, `52` | `51 50 22 03 45 fb fd` | `02 00` | output test of the room unit, screen 403, one output at a time | the value leaves 2 with one output and comes back; else it stays open |
| h026 `AutomatDHWDemand` | `08`, `18` | `08 50 00 05 35 01 21 01 25`, second byte of the answer, bit `02` | `00 60 80` | a hot-water charge | the bit comes with the charge and goes with it. If it stays off, see below |
| h027 `AutomatHeatingRelease` | `08`, `18` | the same request, third byte, bit `02` | off at rest, on once in chimney-sweep operation | byte 1 of the manager's heat demand (`66` or `ee` with a request, `55` or `00` without) and the panel | on and off with the request, twice on each boiler |
| h028 `AutomatFaultCode` | `08`, `18` | `08 50 00 03 39 01 65` | `00 00` | the status `50 0a`: phase byte while bit `80` of the next byte is set | the byte equals the number of a fault or warning that happens to be pending. Never provoke one |
| h435 `fs1/Presence` | `35` | `35 50 22 03 6c 6d 00` | `00 00` | the presence key of the unit: the display at "absent", then at "present", then back to the heating program | `01 00` while the display says absent, `00 00` otherwise |
| h494 `ErrorEventCounters` | `08`, `18` | `08 50 00 05 2a 06 01 32 92` | 0 and 0, in a longer read | — | only the scale, once a counter is not 0 |
| h010 `ka/InputH1State` | `15` | `15 50 22 03 6e 28 0a` | `00 00` | the contact on input H1 | `01 00` while the contact is closed. Only if a switch is wired there: no wire is touched for this |

`18` instead of `08` for boiler 2: same request, same check byte.

Read in the same round, no hypothesis:

| What | Request | To compare |
|---|---|---|
| start optimisation in effect, register 315 | `35`, `75`, `f5` `50 22 03 31 3b 01` | parameter 503, the "actual" figure, on the room unit of each circuit. `18 00` was shown as 00:24 |
| hot-water setpoint in force of the automat, RAM `0x6f` | `08`, `18` `50 00 03 33 01 6f` | last byte of the manager's heat demand, half degrees. Established in longer reads; this request of one byte has never been sent |
| registers 3 and 2575 of the manager and of a room unit | `15`, `35` `50 22 03 e4 03 00` and `9a 0f 0a` | bytes 8 and 2 of the manager's heat demand during a push |
| register 2574 | `15` `50 22 03 c6 0e 0a` | nothing known; does it change during a push |

Heard, no request: the heat demand `05 07` (`10` to `03`, `10` to `13`) and the status `50 0a` (`03` and `13` to `10`).

## Session with the operator, about 35 minutes without the bridge

Preparation, options of the stock add-on, stop rule and end as on 2026-12-23
([README](../../archive/sessions-2026-12/ebusd-test-session-2026-12-23/README.md), "Steps" and "Stop rule"): on the owner's word, files compared with `SHA256SUMS`,
one file at a time, `--configpath=/config/<folder> --pollinterval=1 --mqtthost=localhost --device=<the bridge's>`, never `--enablehex`, `--scanconfig`
or a port. Not during another test, and with the hot water at its reduced setpoint.

The operator notes the time of every gesture. "One round" is 40 s with a file.

1. `l-states.csv`, two rounds at rest, every read answered. The operator notes 503 of each room unit.
2. Manager, screen 527: MFA 2 on, one round, off, one round. Leave the screen.
3. Room unit `35`, screen 403: each output on for one round, then all off, one round. Leave the screen. The same on `f5`.
4. Room unit `35`: the mode on the display is noted. Presence key until it says "absent", one round; "present", one round; then the mode noted at the start is set again.
5. Manager: start a hot-water push. Reads until the setpoint is back to the reduced value, at most 20 minutes.
6. `m-fault-log.csv`: two rounds. Then the operator opens the fault list of the room unit `35` and stays one round on its second entry, then one
   on its third; the same at the manager. Does `Selector` follow the panel? If it does, each entry gives its code, type and device
   beside the origin shown. If not, only the newest entry can be read: choosing another is a write, not for this session.
7. Stock add-on stopped and uninstalled, bridge started, all ten circuits back.

If the burner run of 2026-12-26 is repeated at the same visit: before step 5, its own file in place of this one; h027 then needs a second look at its bit, not in that file.

## Without anyone on site

A Monday, 08:25 to 09:35, legionella protection of the manager, with `l-states.csv` alone: two rounds at rest, the charge from 08:30 (h026, h027, registers 3, 2574
and 2575), then the circulation of ten minutes that has started between 09:04 and 09:20 (h012, byte 2 at `04`). Seventy minutes without
the bridge for h012, h026 and h027; step 2 above gives h012 in two minutes.

## Reading the result

- **h026 stays off through a charge** while the manager's setpoint is raised: it refutes nothing. The manager heats the tank there, and the automat may keep this
  bit for a tank of its own. It then needs a WTC-GB with a tank sensor.
- **h027** against the status bits `PowerRequested` and `PowerRequestTaken`: equal in every pair, it is a second path to one of them (level `service`),
  not a new value. A value that differs for a few seconds around a start is the age of the telegram, not a contradiction.
- **Register 315 at `ff 00`** is 255 in a whole register: another form of "none" if 503 shows `--`. At `ff ff`, ebusd's value of 255 came from elsewhere, and the bridge is to
  be looked at, not the register.
- A single agreement at rest settles nothing: every value above is 0 or unchanged at rest.

## Left out

- The cycle lock of the boiler, h523: P34 is off on both boilers, and setting it is a write.
- P38, h422: not in the menu of these boilers. The places 3 to 5 of the boiler sequences, h547 to h550, h625 and h626: with two boilers the panel does not
  show them.
- `1f 0c`, and the register pairs `f3 fd` / `ef fd` and `a4 fd` / `ed fd` of the manager: each needs a setting with another value.
- Register `99 01` of a room unit 27.26: known. The open question is about units 27.30, WCM-FB and a module 32.34.
