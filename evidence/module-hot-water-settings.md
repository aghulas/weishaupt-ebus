# Hot-water settings of a heating module: switching differential, charging time, input H1

## What

| Message | Register | Coding | Circuits | Hypothesis |
|---|---|---|---|---|
| `DHWSwitchDiff` (P602) | 320 (`40 01`) | signed tenths of a kelvin, below the setpoint | `em2`, `em3`, `fs1` to `fs4` | h423 |
| `MaxDHWChargingTime` (P604) | 384 (`80 01`) | whole minutes, 0 = off | `em2`, `em3` | h427 |
| `InputH1Function` (P402) | 2661 (`65 0a`) | 0 standby with frost protection, 1 heat source lock, 2 circulation request | `em2`, `em3` | h430 |

Read only that day. Confirmed on the owner's word on 2026-12-24 by the rule "coding from the vendor's tool"
([hypotheses.md](../docs/reference/hypotheses.md)): the coding from the tool on the simulator, the registers from real devices.

## Real devices answer the registers

Register survey of 2026-11-19 ([pass 1](register-survey/register-survey-pass1-results.csv), [pass 2](register-survey/register-survey-pass2-results.csv)),
service `50 22`, several registers in one request:

| Device | 320 | 384 | 2661 |
|---|---|---|---|
| `51` (`em2`) | `e2 ff` = -3.0 K | `00 00` = off | `00 00` = 0 |
| `52` (`em3`) | `e2 ff` = -3.0 K | `00 00` = off | `00 00` = 0 |
| `35` (`fs1`), `75` (`fs2`), `f5` (`fs3`) | `e2 ff` = -3.0 K | - | - |

## Coding, from the vendor's tool on the simulator

Full session record: [vendor-tool-dhw-settings-coding-2026-12-24.md](vendor-tool-dhw-settings-coding-2026-12-24.md).

WCM-Diagnose 5.5.19 against `scripts/toolsim.py`, 2026-12-24, in the window of a hot-water module opened from the tool's own simulation
menu. All bytes were simulated; no real device was connected. The tool read and wrote the registers at the simulated module (`05`),
with `09 02` and `09 03`.

| Step | 320 | 384 | 2661 |
|---|---|---|---|
| bytes set beforehand, screen | `e2 ff`: -3.0 K | `78 00`: 120 min | `01 00`: heat source lock |
| Write 1 | -4.5 K: `d3 ff` | 60 min: `3c 00` | circulation request: `02 00` |
| Write 2 | -10.0 K: `9c ff` | 180 min: `b4 00` | standby with frost protection: `00 00` |
| Write 3 | -1.0 K: `f6 ff` | off: `00 00` | heat source lock: `01 00` |

Each Write sent three telegrams `ff 05 09 03 04 <register> <value>`, with the bytes predicted before the session. The tool then read the same
bytes back and the screen showed the chosen values. 60 min as `3c 00` settles the open question of h427: minutes, not tens of minutes.

## Limits

- No display was compared; every real device on record holds the same values.
- The tool showed 320 at the module only. For the room units the coding rests on the same register, the same real bytes (-3.0 K) and
  the system manager's register 320, which has this coding.
- `fs4` to `fs8`: no reading on record; a hypothesis there since 2026-12-25 ([record](confirmed-hypotheses-bus-answers-2026-12-25.md)).
- The real answers of 2026-12-24 came from grouped requests, not from the messages' own. Since then 320 has been read on its own at `35`, `75` and `f5` ([record](write-tests-4-2026-12-28.md)).
- The range of the tool's lists (-10.0 to -1.0 K; off, 10 to 180 min) is not enforced on reading. Since 2026-12-27 `em2` and `em3` write 320 and 384 with these
  ranges ([record](write-tests-2-2026-12-27.md)); since 2026-12-28 `fs1` and `fs3` write 320 with the same range ([record](write-tests-4-2026-12-28.md)). 2661 is written from 5.0.0 on.
- 2661 took 1 (heat source lock) and 0 again on both modules on 2026-12-27 ([record](write-tests-3-2026-12-27.md), lines 1 and 2). Both run a heating circuit; an effect was not seen.
