# Vendor tool on the simulated bus: the remote control WCM-FB 26.34, 2026-12-24

## What

What the vendor's service tool asks a remote control WCM-FB, software 26.34, and what it shows for known register values. The
tool read `scripts/toolsim.py`, not a remote control: this establishes requests, places and codings in the **vendor's
software**. It does not show that a real unit answers. Subject: the hypotheses h300 to h419.

## How

- Simulated installation: a WTC-A 03.06 and the units of the profile `wtc25a-0216-two-fb-modules`; the unit at `35` read, tabs
  process values, user, expert and the five programmes. Registers without a value answered `00 80`.
- Test values: the console lines of [the session plan](../docs/archive/sessions-2026-12/vendor-tool-wtc-a-fb-session.md), W3.2 and W3.3. The tool wrote nothing.

## Result

**Service.** The tool reads this unit with `09 02` only, never `50 22`. It asked for all 120 registers of h300 to h419:

- the 15 single registers with a byte count of 2 (`ff 35 09 02 03 02 00 02`), answered low byte first;
- the 105 programme slots by day, with a byte count of 6 on the first slot's register (`ff 35 09 02 03 10 14 06`): 35 requests.

**Single registers.** Nine showed the value set, with the factor of the hypothesis:

| Register | Value set | Shown |
|---|---|---|
| 2 heat demand | 415 | 41.5 °C |
| 2586 mixed outside temperature | -35 | -3.5 °C |
| 2580 frost protection | 95 | 9.5 °C |
| 299 minimum flow temperature | 185 | 18.5 °C |
| 40 maximum flow temperature | 625 | 62.5 °C |
| 283, 284 start of holiday | 9, 3 | 9 March |
| 286, 287 end of holiday | 27, 6 | 27 June |

Six were read but are on none of these tabs: 5 normal temperature, 8 setback temperature, 270 slope, 278 summer/winter
changeover, 19 hot-water setpoint, 257 legionella day. Register 265 (room sensor correction) holding -17, which is -1.7 K, was
shown as -1.5: the tool shows the nearest entry of its list.

**Programme slots.** All 105 were shown in the predicted programme, day and slot. **Start and end were the other way round**: for
the answer `31 00 31 01 31 02` (registers 5136 to 5138 = `0x0031`, `0x0131`, `0x0231`) the tool showed

| Slot | On | Off |
|---|---|---|
| Monday 1 | 12:15 | 00:00 |
| Monday 2 | 12:15 | 00:15 |
| Monday 3 | 12:15 | 00:30 |

So in the six-byte answer the tool takes the **first** byte of each pair as the start. The FS 2.0 room units answer the end
first (`48 1a` = 06:30 to 18:00, [room-units-programs.md](room-units-programs.md)), and h315 to h419 assume the same.

## Not verified

- **The order of the bytes in a real answer.** The simulator sent each register low byte first; that was our assumption for the
  six-byte form. Either a real unit sends the high byte first in that form, and the hypotheses hold for single reads, or this
  unit stores the start in the low byte, and they are wrong. One `09 02` answer with 2 and one with 6 on the same day of a unit
  whose programme is known decides it.
- That a unit of software 26.xx answers any of these requests. The hypotheses stay open.

## Equipment

The simulated bus; the tool's window of a remote control with software 26.34.

## Later the same day

The program does this on purpose ([record](vendor-tool-write-acknowledge-2026-12-24.md)). h315 to h419 now have the start in the first
byte. Checked in ebusd: `18 58` gives 06:00 to 22:00; `ff ff` gives "argument value out of valid range". No remote control has answered.

## Date

2026-12-24.
