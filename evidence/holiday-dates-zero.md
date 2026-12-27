# Holiday dates: 0 is "no date"

Question: `HolidayStartDay` and `HolidayEndDay` had the range 1 to 31, `HolidayStartMonth` and `HolidayEndMonth` 1 to 12. What does a client see when a register holds 0?

## What holds 0

**Since 2026-12-27** ([record](write-tests-2-2026-12-27.md)): a real room unit takes 0 for the day and for the year, not for the month, which it acknowledges and keeps. An empty period of a unit is year 0 with the old day and
month: that is also what is left after its operating mode was set to Standby and back. The write lines stay from 1: a period is cleared by writing 0 to its two years.

The vendor tool, against a simulated room unit, writes 0 to the six registers 283 to 288 when the user clears the dates ("--"), and also, unasked, when the type of
operation changes ([record](vendor-tool-writes-room-unit.md), steps 7 and 11). When this was written, no answer 0 of a real unit to a day or a month was on record: the units read here kept old dates.

## What ebusd did

Checked on 2026-12-26 with a telegram injected into ebusd, no bus: request `50 22 03 0d 1b 01`, answer `00 00`, message `HolidayStartDay`. ebusd v26.1 and the fork's
v26.1-weishaupt.3 gave the same results.

| Type, range | Answer `00 00` | Answer `17 00` |
|---|---|---|
| `UIN`, 1 to 31 (up to 4.7.1) | error: argument value out of valid range | 23 |
| `SIN`, 1 to 31 (after 4.7.1, never released) | error: argument value out of valid range | 23 |
| `SIN`, 0 to 31 | 0 | 23 |

The change of type has no part in it. The grouped read `HolidayStart` shows 0;0;0 in every case, but the fork's ebusd then refuses to fill `HolidayStartDay` from it,
with the same error.

## Definition

The read line takes 0 to 31 and 0 to 12, 0 meaning no date. The write line keeps 1 to 31 and 1 to 12: clearing the dates through these definitions had not been tested on a unit then (see above).
The room units of circuits 4 to 8 and the hidden `FbHoliday…` reads of `fs1` and `fs2` have no write line: their reads have no range at all, as for the summer/winter changeover
([record](changeover-off.md)). The metadata gives 0 as the `off` of the four messages everywhere.
