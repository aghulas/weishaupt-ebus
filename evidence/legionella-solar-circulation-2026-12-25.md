# Solar use and circulation during the legionella protection (registers 5105 and 5107)

## What

`LegionellaSolar`, register 5105 (`f1 13`), and `CircWithLegionella`, register 5107 (`f3 13`), of the room units; `LegionellaSolar` of the
system manager. Whole word, low byte first: 0 off, 1 on. They were the hypotheses h495, h496 and h497, read only. Rule applied: the coding
of a setting may come from the vendor's tool when a real device has answered the register at that address.

## Real devices answer the registers

Register survey of 2026-11-19 ([results](register-survey/)), grouped `50 22` reads, and a session of 2026-12-18:

| Device | 5105 | 5107 | Request |
|---|---|---|---|
| `35`, WCM-FS 2.0 | `00 00` | `00 00` | `4b f0 13 f1 13 f2 13 f3 13` |
| `75`, WCM-FS 2.0 | `00 00` | `00 00` | `37 1f 0c 21 0c f1 13 f3 13` |
| `f5`, WCM-FS 2.0 | `00 00` | `00 00` | `37 1f 0c 21 0c f1 13 f3 13` |
| `15`, manager 66.18 | `00 00`, also alone by `09 02` ([record](ebusd-test-session-2026-12-18.md)) | public already | `ee fe 13 f0 13 f1 13` |

## Coding, from the vendor's tool on the simulator

WCM-Diagnose, build `b`, against `scripts/toolsim.py`, 2026-12-25, room units identified with the configuration of a hot-water module. All bytes were
simulated and no real device was connected: the screen showed the three marker temperatures seeded beforehand (72.2, 63.3 and 54.4 °C). One
Write per step, each followed by a Read; every Write sent one telegram, with the bytes predicted before the session.

### Unit `f5`

| Step | Telegram of the tool | Read back | Screen |
|---|---|---|---|
| read | `ff f5 09 02 03 f1 13 02`, `… f3 13 02` | `00 00`, `00 00` | 605 clear, 608 clear |
| 605 ticked | `ff f5 09 03 04 f1 13 01 00` | `01 00` | 605 checked, 608 clear |
| 605 cleared | `ff f5 09 03 04 f1 13 00 00` | `00 00` | both clear |
| 608 ticked | `ff f5 09 03 04 f3 13 01 00` | `01 00` | 608 checked, 605 clear |
| 608 cleared | `ff f5 09 03 04 f3 13 00 00` | `00 00` | both clear |
| read of odd values | | 5105 = 2, 5107 = `0x8000` | 605 clear, 608 greyed |

605 is the solar use, 608 the circulation. The code reads the same: 1 is checked, any other number is clear, `0x8000` greys the box
([record](controller-code-reading-2026-12-25.md)).

### Unit `75` and manager `15`

| Device, step | Telegrams of the tool, one Write | Read back | Screen |
|---|---|---|---|
| `75`, both ticked | `ff 75 09 03 04 f1 13 01 00`, `ff 75 09 03 04 f3 13 01 00` | `01 00`, `01 00` | 605 checked, 608 checked |
| `75`, both cleared | the same with `00 00` | `00 00`, `00 00` | both clear |
| `15`, read of 5105 = 1, 5107 = 0 | | `01 00`, `00 00` | solar use checked, circulation clear |
| `15`, swapped | `ff 15 09 03 04 f1 13 00 00`, `ff 15 09 03 04 f3 13 01 00` | `00 00`, `01 00` | solar use clear, circulation checked |
| `15`, circulation cleared | `ff 15 09 03 04 f3 13 00 00` | `00 00`, `00 00` | both clear |

On the manager the boxes are on the tab for the hot-water engineer; the circulation carries the code 582 there, the solar use none. Each device was
put back to the state it had before. The unit at `35` never shows this tab in the tool: 0 answered by the real unit is all there is for it.

## Solar yield for the hot water (registers 1712 and 1713), same tab

| 1712 | 1713 | Field 611 | Box "when the demand is covered" | Box "at overtemperature" |
|---|---|---|---|---|
| 0 | `0x0000` | off | clear | clear |
| 1 | `0x0200` | hot water normal | checked | clear |
| 2 | `0x0400` | hot water maximal | clear | checked |

The real units of the test installation, without a solar system, answer `0x8000`, no value, to both: they stay hypotheses, for a unit beside a solar controller.

