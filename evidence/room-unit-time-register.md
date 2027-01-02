# Register 9 of the room units: the time, hour and minute in one register

## What

| Message | Request | Coding | Second path to |
|---|---|---|---|
| `SystemTime` of `fs1`, `fs2`, `fs3` | `50 22`, `04 09 00` | two `UCH`: the hour, then the minute | `SystemHour` (register 293) and `SystemMinute` (register 294) |

Read only, level `service`. The check byte `04` is the CRC of the register number `09 00` alone, as for every read of these units.

## How it was established

**A unit WCM-FS 96.22 at `35`, third-party data** by BoomWizardry
([aghulas/weishaupt-ebus#21](https://github.com/aghulas/weishaupt-ebus/issues/21#issuecomment-8131387183), 2026-12-27, 21:53 UTC), who found the meaning. Answers without the length byte:

| Day | Request | Answer | Decoded | Compared with |
|---|---|---|---|---|
| 2026-12-27 | `04 09 00` | `16 17` | 22:23 | |
| 2026-12-27 | `04 09 00` | `16 18` | 22:24 | `SystemHour` and `SystemMinute`: the same, says the comment |
| 2026-12-27 | `04 09 00` | `16 1a` | 22:26 | |
| 2026-12-27 | `04 09 00` | `16 2a` | 22:42 | |

The comment gives neither the moment of each read nor the bytes of the two clock messages. The values rise, within the half hour before it was posted (22:53 CET).

**Three units WCM-FS 27.26 of the test installation**, behind a system manager, and two heating modules, in the [register survey](register-survey/README.md) of 2026-11-19. Its reads ask for up to four
registers at once, so these bytes are no answer to the request above:

| Device | Register 9 read at (CET) | Register 9 | Decoded | Registers 293 and 294 read at | Hour, minute |
|---|---|---|---|---|---|
| `75`, room unit | 21:04:22 | `15 04` | 21:04 | 21:04:43 | `15 00`, `04 00`: 21, 4 |
| `f5`, room unit | 21:05:27 | `15 05` | 21:05 | 21:05:47 | `15 00`, `05 00`: 21, 5 |
| `35`, room unit | 20:09:54 | `14 09` | 20:09 | 20:12:47 and 20:12:49 | `14 00`, `0c 00`: 20, 12 |
| `52`, heating module | 21:03:17 | `15 03` | 21:03 | 21:03:43 and 21:03:46 | `15 00`, `03 00`: 21, 3 |
| `51`, heating module | 19:41:00 | `13 28` | 19:40 | 19:44:02 | `13 00`, `2b 00`: 19, 43 |
| `15`, system manager; `08`, boiler | | `00 80` | no value | | |

At `75`, `f5` and `52` the two paths agree within the same minute; at `35` and `51` they were read three minutes apart and differ by three minutes. Read alone, the register answered at `75` and `f5` the day
after, and had gone up by one between two reads ([grouped-reads.md](grouped-reads.md), third run; those bytes were not kept there).

## Definitions

- `SystemTime` of `fs1` to `fs3` at the level `service`: a proven second path that names two public messages, one for each field (`alternate` with `also`, [hypotheses.md](../docs/reference/hypotheses.md), "Alternate paths").
- The ranges 0 to 23 and 0 to 59 refuse `00 80`, no value, which would read 0:128. Tried without a bus on 2026-12-28: ebusd 26.1.weishaupt.3 with the compiled file refuses the
  answer `00 80` to this request with "argument value out of valid range" and decodes `16 18` as 22 and 24. No room unit has given `00 80` here, so there is no fixture of it.
- Not in `fs4` to `fs8`: no room unit was read there.
- The heating modules hold the same register, but their files have no public clock message to name: recorded only.

## Not verified

- The request of register 9 alone, with its bytes, on a unit 27.26.
- Other software (the remote control WCM-FB, 96.31, 96.33, 27.30); a unit whose clock is not set.
- A write: the register is only read.

## Date

2026-12-27; the survey 2026-11-19 and 2026-11-20.
