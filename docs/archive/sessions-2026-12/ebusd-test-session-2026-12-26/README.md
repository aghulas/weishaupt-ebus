# Read-only ebusd window with a burner running: registers 016f and 0176

Prepared on 2026-12-26. **The first reading was done on 2026-12-27**, during a legionella charge ([record](../../../../evidence/hot-water-start-2026-12-27.md)): `016f` is not the load, probably the fan speed; the high byte of `0176` goes like
the phase. Not run: the push below. Both registers of the boilers (`08`, `18`) have a name in third-party Wolf
definitions and one answer on record, burner off
([register-survey-findings.md](../../../../evidence/register-survey-findings.md)): `016f` (`50 22`, `d5 6f 01`) `00 00` on
both, claimed to be the burner output in %; `0176` (`61 76 01`) `0e 00` at `08` and `00 00` at `18`, claimed to be a
state of the heat generator.

`probe/k-burner-running.csv`: 8 reads and 4 telegrams the boilers send by themselves. The two registers, and beside
them two established reads, `Operation` (load, ionisation, pump) and `Outputs` (gas valves), at `08` and `18`; the
status `50 0a` and the load `05 04` from `03` and `13` cost no request. Nothing in the file can write.

One read every 2 s: each register of each boiler is read every 16 s. On the simulated bus stock ebusd 26.1 sent these
8 requests and no other, all answered, and `read_log.py` gave the table.

## Making a burner run

- **Chimney-sweep function on the boiler's own panel**, by the operator, as on 2026-12-25
  ([heating-run-readings-2026-12-25.md](../../../../evidence/heating-run-readings-2026-12-25.md)): turn the knob, choose the
  chimney-sweep symbol, Enter. It ends after 15 minutes, or with the knob, `ESC`, Enter (83251704, p. 61). The boiler
  goes to full output, so the start also gives the loads in between. No setting is changed.
- Or without anyone on site, the legionella protection of the manager: Monday 08:30. On 2026-12-21 both boilers ran
  from 08:30 to 09:20, with several starts. Then: the two rounds at rest from 08:25, no gesture, the reads until 08:50
  or until each boiler has been seen starting, running and stopping.

## Steps

As on 2026-12-23 ([README](../ebusd-test-session-2026-12-23/README.md), "Steps" and "Stop rule"), on the operator's
word: file compared with `probe/SHA256SUMS`, bridge stopped, stock eBUSd add-on with this file only and
`--configpath=/config/<folder> --pollinterval=1 --mqtthost=localhost --device=<the bridge's>`.

1. Two full rounds at rest (about 35 s), every read answered: only then the operator starts a boiler.
2. Boiler 1 in chimney-sweep operation until 70 °C on its panel or 5 minutes, then `ESC`.
3. Two minutes of reads after the burner is off (post-purge, pump overrun).
4. The same with boiler 2.
5. The log kept, stock add-on stopped and uninstalled, bridge started, all 10 circuits back.

About 20 minutes without the bridge. A fault on a panel: `ESC`, stop, start the bridge.

## Reading the result

`python3 read_log.py <log file>`

- `016f` equal to the load through a start, full output and the stop, on both boilers: a second path to `Load`,
  level `service`. In another ratio, or following the load asked for: the table shows it. Always 0: refuted here.
- `0176` changing with the phase: a state, its values listed beside the phases seen. Unchanged at 14 and 0: no state
  of the burner; it stays without a definition.

## Second reading of the same visit: a hot-water push at the manager

`push/p-hot-water-push.csv`: registers 3 (`e4 03 00`, hot-water setpoint in force) and 2575 (`9a 0f 0a`, circulation
request) of the manager `15` and of the room unit `35`, one read every 2 s, and the heat demand the manager sends to
boiler 1 by itself. Both registers followed the demand telegram of a room unit without a manager through a push
([ww-push-room-unit.md](../../../../evidence/ww-push-room-unit.md)). Here the manager handles the hot water: the room unit
answered "no value" to both once, and register 2575 of the manager had never been seen to change (on 2026-12-27 it took 3 and 5). On the simulated bus
stock ebusd 26.1 sent these 4 requests and no other, all answered.

In the same window without the bridge, with this file in place of the first one:

1. While the hot water is at its reduced setpoint: two full rounds (about 20 s), every read answered.
2. The operator starts a push at the panel of the manager and notes the time; no setting is changed.
3. Reads until the setpoint is back to the reduced value, or 20 minutes. The burner may start: the first file would
   then have been read already.

Expected: register 3 of `15` equal to the eighth byte of the demand (half degrees) before, during and after; register
2575 equal to its second byte, whether it changes or not; `00 80` from `35` throughout. A value from `35` during the
push would be new.
