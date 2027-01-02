# Start time of the legionella protection of a room unit (P607, register 65012)

## What

`fs1` to `fs4` `LegionellaStartTime`, register 65012 (`f4 fd`), read only: quarter hours since midnight, low byte first. It was
the hypothesis h434 ([hypotheses.md](../docs/reference/hypotheses.md)), confirmed on the owner's word on 2026-12-24 by the rule "coding from the
vendor's tool": the coding from the tool on the simulator, the register from real units.

## Real units answer the register

Register survey of 2026-11-19 ([results](register-survey/register-survey-pass2-results.csv)), WCM-FS 2.0:

| Unit | Request (`50 22`) | Answer | Value |
|---|---|---|---|
| `75` (`fs2`) | `d5 f4 fd` | `58 00` | 88 = 22:00 |
| `f5` (`fs3`) | `d5 f4 fd` | `58 00` | 88 = 22:00 |
| `35` (`fs1`) | `d9 df fd e0 fd e1 fd f4 fd`, four registers in one request, this one last | `58 00` | 88 = 22:00 |

22:00 is the factory value the room unit's manual gives for P607 (83277504, p. 92).

## Coding, from the vendor's tool on the simulator

WCM-Diagnose 5.5.19 against `scripts/toolsim.py`, 2026-12-24, unit `f5` with the configuration of a hot-water module. All bytes were
simulated; no real device was connected. The tool's list has 96 entries, 00:00 to 23:45.

| Step | Telegram of the tool | Read back | Screen |
|---|---|---|---|
| read of the value set beforehand | `ff f5 09 02 03 f4 fd 02` | `58 00` | 22:00 |
| 08:30 chosen | `ff f5 09 03 04 f4 fd 22 00` | `22 00` | 08:30 |
| 23:45 chosen | `ff f5 09 03 04 f4 fd 5f 00` | `5f 00` | 23:45 |
| 00:00 chosen | `ff f5 09 03 04 f4 fd 00 00` | `00 00` | 00:00 |

Each Write sent one telegram, with the bytes predicted before the session. Register 65012 of the system manager has the same coding (34 =
08:30 on its display, [register-survey-findings.md](register-survey-findings.md)).

## Limits

- No room unit's display was compared, and the three real units hold the same value.
- `fs4` to `fs8`: no reading of this register on record; a hypothesis there since 2026-12-25 ([record](confirmed-hypotheses-bus-answers-2026-12-25.md)).
- The three units are WCM-FS 2.0. A remote control WCM-FB can sit at the same address
  ([wcm-fb-sw9634-2026-12-23.md](wcm-fb-sw9634-2026-12-23.md)): this register was not read on one.
- `fs1` answered the register inside a grouped request, not the message's own.
- The tool shows the setting where the unit has a hot-water module; a unit without one still answers its stored value.
- Written on `fs1` and `fs3` since the tests of 2026-12-27 ([first](write-tests-2026-12-27.md), [second session](write-tests-2-2026-12-27.md)). `fs2` has the value of `fs1` ([record](client-writes-2026-12-28.md)).
