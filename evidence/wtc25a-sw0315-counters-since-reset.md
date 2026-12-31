# WTC 25-A (automat 03.15): the counters since a reset, I41 and I40

Third-party data by BoomWizardry, recorded with the reporter's consent: the panel and the counters of 2026-12-25
([aghulas/weishaupt-ebus#21](https://github.com/aghulas/weishaupt-ebus/issues/21)), and a four-hour log of 2026-12-27. Nothing was read by this project. **No panel value was noted beside a read of these two bytes.**
What stands here is worked out from two days, and agrees with the vendor's tool.

## What

| Message (`ga315`) | Memory | Coding | Hypothesis | Result |
|---|---|---|---|---|
| `Counters`, `BurnerHours` | EEPROM `0xe0` | `U1L`, h | h477 | I41, established from two days and the tool |
| `Counters`, `BurnerStarts` | EEPROM `0xe1` | `U1L` x 4 | h477 | I40, the same; up to 3 below the panel |
| mains switch-ons | EEPROM `0xe2`, `0xe3` | | h477 | not compared, left out of the message |

The hidden message was `AutomatEventCounters` until 2026-12-31, with the fields `BurnerHoursToday` and `IgnitionsToday`. Those names came from the vendor's symbols and were wrong: 166 hours are not one day.
Message and fields have the names of the same two values on the 03.06 (`ga306/Counters`).

## Equipment

The boiler of [wtc25a-sw0315-live-values.md](wtc25a-sw0315-live-values.md): WTC 25-A, software `0315`, hardware `0301`; room unit WCM-FS `9622` at `35`; no system manager.

## Two days that agree

- **2026-12-25**, in the minutes from 22:49 to 22:59 CET: the panel showed I41 161 and I40 156. `TotalCounters` read 36547 h and 561441 starts until 22:54:57, 561442 from 22:55:28 ([record](wtc25a-sw0315-live-values.md)). The minute at which I40 was
  read is not on record.
- **2026-12-27**: `TotalCounters` and `d4 32 e0` were read 12 times each, the first about 30 s before the other ([record](wtc25a-sw0315-hot-water-cycle-2026-12-27.md)).

"Expected" is the panel value of the 25th plus what `TotalCounters` had gained since, counted from 561442 starts.

| CET | `TotalCounters` h, starts | Expected I41, I40 | Request | Answer | Decoded |
|---|---|---|---|---|---|
| 13:41:39 | 36552, 561623 | 166, 337 | `d4 32 e0` | `00 a6 54 2a 01` | 166, 336 |
| 14:02:23 | 36552, 561626 | 166, 340 | `d4 32 e0` | `00 a6 55 2a 01` | 166, 340 |
| 14:23:12 | 36552, 561628 | 166, 342 | `d4 32 e0` | `00 a6 55 2a 01` | 166, 340 |
| 14:43:57 | 36552, 561630 | 166, 344 | `d4 32 e0` | `00 a6 56 2a 01` | 166, 344 |
| 15:04:42 | 36552, 561632 | 166, 346 | `d4 32 e0` | `00 a6 56 2a 01` | 166, 344 |
| 15:25:24 | 36552, 561633 | 166, 347 | `d4 32 e0` | `00 a6 56 2a 01` | 166, 344 |
| 15:46:10 | 36552, 561634 | 166, 348 | `d4 32 e0` | `00 a6 57 2a 01` | 166, 348 |
| 16:06:54 | 36553, 561635 | 167, 349 | `d4 32 e0` | `00 a7 57 2a 01` | 167, 348 |
| 16:27:37 | 36553, 561637 | 167, 351 | `d4 32 e0` | `00 a7 57 2a 01` | 167, 348 |
| 16:48:19 | 36553, 561640 | 167, 354 | `d4 32 e0` | `00 a7 58 2a 01` | 167, 352 |
| 17:09:01 | 36553, 561642 | 167, 356 | `d4 32 e0` | `00 a7 59 2a 01` | 167, 356 |
| 17:29:44 | 36553, 561645 | 167, 359 | `d4 32 e0` | `00 a7 59 2a 01` | 167, 356 |

- **Hours**: equal in all 12, with the step from 166 to 167 in the same round.
- **Starts**: the expected number, cut to a multiple of 4, in all 12, if I40 was read after the burner start of 22:55. If it was read before, count from 561441: 9 of 12, and the other 3 (15:25, 16:27 and 17:29) are one step off.

**The other way round, without the panel.** The log of the 27th alone gives what the panel had to show on the 25th:

- `TotalCounters` less the first byte is 36386 h in all 12 rounds. So I41 was 36547 - 36386 = 161. The panel showed 161.
- Of the steps 1 to 32 for the second byte, only 4 fits the 12 rounds, and with one difference only, 561286. So I40 was 156 from 22:55:28 on, and 155 before. The panel showed 156.
- If a start may fall between the two reads of a round, 4 is still the only step, and 155 and 156 both fit from 22:55:28 on.

## The vendor's tool

On a simulated automat with the bytes `63 3b 2c 00` of another boiler, the tool showed `0xe0` as I41, 99, and `0xe1` as I40, 236, 59 x 4 ([record](wtc32-sw31-third-party-reads.md)). It shows `0xe2` as the count of mains switch-ons, 44.
The tool names the numbers and has the step of 4 by itself. That a real boiler answers at this address is shown by the log above.

## Not verified

- **The panel beside a read.** Not seen. It was asked of the owner on 2026-12-31. One look at I40 and I41 within a minute of a read would replace the reckoning above.
- **I40 on the panel is up to 3 above `BurnerStarts`**, as the byte moves in steps of 4. This follows from the coding; it was not seen side by side.
- **The rollover.** On the 03.06, I41 went from 255 to 0 ([record](wtc15a-sw0306-third-party-reads.md)). The same is expected here for both bytes, for the starts after 1020, and was not seen. `U1L` keeps 255 as a value. What the panel shows for I40 past
  999 is not known.
- **Since when they count.** Both are far below the totals, so they were reset once; how is not on record. "Since reset" is the wording of the 03.06.
- **Mains switch-ons**, `0xe2` and `0xe3`: 298 in all 12 reads, no panel value.
- **Other automats.** The 12.00 (h466) and the 02.16 (h608) have the same symbols and the same names; no value of a panel stands beside theirs. They stay hidden.
- One boiler. The addresses of boilers B to E were not read.

## Date

Panel 2026-12-25, log 2026-12-27, tool and reckoning 2026-12-31.
