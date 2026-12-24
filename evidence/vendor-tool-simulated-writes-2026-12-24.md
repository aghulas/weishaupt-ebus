# Vendor tool on the simulated bus: writes to a WCM-FB and a WTC-A, 2026-12-24

## What

The telegrams the vendor's service tool sends when one value is changed, seen by `scripts/toolsim.py`. No real device was on the
bus: this shows what the **vendor's software** sends, not that a device accepts it. Steps: W4 of
[the session plan](../docs/vendor-tool-wtc-a-fb-session.md).

## Remote control WCM-FB 26.34 (`35`)

Start values: slot 1 of each day `18 58`, slots 2 and 3 `80 80`. The tool showed 06:00 to 22:00 and two empty slots.

| Step | Change | Telegram | Read back |
|---|---|---|---|
| 42 | heating 1, Monday slot 1, on 06:00 to 07:15 | `ff 35 09 03 08 10 14 1d 58 ff ff ff ff`, then the six other days (`20 14` to `70 14`) with `18 58 ff ff ff ff` | 07:15 |
| 43 | the same slot, off 22:00 to 21:45 | `ff 35 09 03 08 10 14 1d 57 ff ff ff ff` only | 21:45 |
| 44 | hot water, Tuesday slot 2, 12:00 to 13:00 | none: the tool does not let slot 2 start before the end of slot 1 | |
| 45 | room sensor correction -1.5 to 1.0 | `ff 35 09 03 04 09 01 0a 00`, then `10 01 0f 00` and `2e 01 00 00` | 1.0 |
| 46 | start of holiday 9 to 10 March | `ff 35 09 03 04 1b 01 0a 00` | 10 March |

- **A day is written whole**: first register, then three pairs, the **start in the first byte** (`1d` = 07:15, `57` = 21:45). The
  six-byte read is taken the same way ([record](vendor-tool-wcm-fb-simulated-2026-12-24.md)). For the FS 2.0 units the same tool
  writes one slot, end first ([record](vendor-tool-writes-room-unit.md)). So h315 to h419 (start in the high byte) are
  **probably wrong for this unit**; an answer of a real unit decides.
- **An empty slot is written `ff ff`**, not `80 80`. The first Write sent all seven days, the second only the changed one: probably
  because the first had replaced our `80 80`.
- Step 45 also wrote 272 (8 to 15) and 302 (4 to 0), two fields of the tab that were not changed. Our start values are
  probably not entries of their lists.

## WTC-A 03.06 (`08`)

Step 51, P34 5 to 7: `ff 03 50 01 04 77 02 19 e7`, master to master, sent **four times about 2.1 s apart** though acknowledged each time.
Then "Error during data transfer", and a check-byte error at the next Read.

- `0x19` went from `e5` to `e7`: P11 and P71 in the same byte were kept.
- The Write ended there: neither the check byte `0x3c` nor the RAM copy was sent. The block then held the new value with the
  old check byte (`c8`), which is what the next Read reported. The link itself still worked: that Read was answered in full.
- The same four sends were seen on 2026-12-22 with another automat ([record](vendor-tool-simulator-2026-12-22.md)). The tool waits for
  something the simulator does not send; **what** is not known. Steps 52 to 54 were not run for that reason.
- For any future write: the value and the check byte are separate telegrams, so a Write cut short leaves a block that does not check.

**Second run, same day (W6).** Step 51 again, with another answer at each of the four sends:

| Send | After the telegram | The tool |
|---|---|---|
| 1 | ACK, empty answer (`00`, CRC), ACK, SYN | sends again after 2.0 s |
| 2 | ACK, answer of one byte `00`, ACK, SYN | sends again after 2.0 s |
| 3 | ACK 0.1 s late, SYN | sends again after 2.2 s |
| 4 | SYN only | gives up, "Error during data transfer" |

With the plain ACK of the first run, five forms are ruled out. The writes to the remote control (`09 03`, to a slave address) are
accepted with the empty answer, so the difference lies in the telegram to a master address. Not tried: a telegram sent back by the
automat, or a report by the adapter itself. A recording of one such Write on a real bus, or the tool's code, would show it; more
guesses on the simulator would not. Steps 52 to 54 were not run.

## Not verified

- That a real unit accepts these telegrams, and the order in which a WCM-FB stores a slot.
- What an automat sends after `50 01`; when the check byte and the RAM copy follow.

## Date

2026-12-24.
