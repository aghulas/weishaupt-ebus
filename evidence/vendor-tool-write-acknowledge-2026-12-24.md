# Vendor tool, read statically: what a boiler write waits for, and the WCM-FB programmes, 2026-12-24

## What

Two questions the simulator sessions left open:

1. after `ff 03 50 01 04 77 02 19 e7` the service tool sends the telegram four times and reports a transfer error, whatever
   `scripts/toolsim.py` answered ([record](vendor-tool-simulated-writes-2026-12-24.md)): what does it wait for, and what would
   follow?
2. the tool takes the start of a WCM-FB programme slot from the first byte, the end from the second, the reverse of the FS 2.0
   units ([record](vendor-tool-wcm-fb-simulated-2026-12-24.md)): is that on purpose?

## How

- Static reading of the tool's program, build **5.5.19**, the files of [vendor-software-analysis.md](vendor-software-analysis.md)
  (same SHA-256). Nothing was run. Addresses are virtual addresses in the program.
- The `b` build, which the simulator sessions and the real-bus passes used, was not available: **not read**.
- Marks: **[read]** in the code; **[inferred]** from it; **[computed]** by us with the checks of `scripts/toolsim.py`; **[seen]**
  in an earlier session with the `b` build.
- The receive logic was rewritten as a small model and fed with the answers already tried: it fails and passes as listed below.
  The model tests our reading, not the program.

## Result 1: the answer to a memory write

**The tool waits for a telegram of its own, service `50 02`, sent back by the automat as a master. A slave answer or an ACK is
not looked at.**

- **[read]** The receive routine (`0x6469f4`) first looks for its own telegram, with the CRC, as an echo (1000 ms). Once it is
  complete, for the services `50 01`, `50 23` and `50 04`, it gives 2000 ms (`0x64717a`) and drops everything that is not a
  telegram beginning after a SYN with `50 02` in bytes 3 and 4 (`0x646ecc`–`0x646ee8`).
- **[read]** That telegram is accepted (`0x644f5a`–`0x6450ea`) if its destination is the tool's own address, its eBUS CRC is
  right, it has at least 7 bytes with the CRC, and its **first data byte is `00`**. The sender is not checked. Another first data byte:
  the write is repeated at once (`0x6450ec`).
- **[read]** Without it, three repeats, then the error (`0x641d46`, `0x6471c0`–`0x64728b`): the four telegrams **[seen]**.
- **[inferred]** The shortest accepted answer to a write to `03` is `03 ff 50 02 01 00`, CRC `53`. In the model, the forms
  tried so far all time out (ACK; ACK and `00`; ACK and `01 00`; SYN only), and this one is accepted.
- **[inferred]** The adapter acknowledges it for the tool, which sends no ACK here.

Not known: what a real automat puts in `50 02`. The tool tests the first data byte only; the length and any further byte are open.

### What the simulator should send

After each `50 01` of the tool, within 2 s:

| Order | Bytes | |
|---|---|---|
| 1 | `00` | ACK of the automat |
| 2 | `aa` | SYN; without one before the telegram the tool does not see it |
| 3 | `03 ff 50 02 01 00 53` | source = the automat's master address, destination = the tool's, one data byte `00` |
| 4 | `00`, `aa` | ACK for the tool, SYN |

For an automat at master `13` the CRC is `76`. To try a refusal, send `03 ff 50 02 01 01 52`: the tool should repeat at once,
four telegrams in all. **Tried on 2026-12-28**: four in all, but only the second
and the fourth follow at once; the third comes a second later, even when the second was accepted ([record](vendor-tool-boiler-writes-simulated-2026-12-28.md)).

## Result 1b: what one Write sends (window of the WTC-A 03.xx, Heating engineer)

**[read]**, handler `0x5f0c90`:

1. One read of RAM `0x41` (`50 00`), used for checks.
2. The new check byte of the block `0x17`–`0x3b` is computed before anything is sent (`0x5f1477`).
3. EEPROM (area 2): each changed byte in ascending order, the **check byte `0x3c` last** (`0x5f149c`–`0x5f14f3`). Neighbouring
   addresses may share a telegram; otherwise one telegram each (`0x6481d0`).
4. RAM (area 1): the copies of the same bytes, **the check byte's copy included**, at EEPROM address + `0x69`
   (`0x5f14f5`–`0x5f1555`). Several may share a telegram.
5. Each telegram goes out only after the one before was accepted. **No read-back** after the last (`0x5ee370`–`0x5ee3b7`).

If no byte changed, the tool asks, then writes the whole block in both areas (`0x5f1557`–`0x5f1621`). On the simulator on 2026-12-28, with a
wrong check byte in memory and no change, the tool sent the right one and its RAM copy, without a question ([record](vendor-tool-boiler-writes-simulated-2026-12-28.md));
so a wrong check byte seems to count as a change (inferred).

**[computed]** For the change tried on the simulator (`0x19` from `e5` to `e7`; the check byte of the block goes from `c8`, as
the simulator held it, to `6b`):

| Order | Telegram | Writes |
|---|---|---|
| 1 | `ff 03 50 01 04 77 02 19 e7` | EEPROM `0x19` |
| 2 | `ff 03 50 01 04 b7 02 3c 6b` | EEPROM `0x3c`, check byte |
| 3 | `ff 03 50 01 07 f3 01 82 e7 01 a5 6b` | RAM `0x82` and `0xa5` |

Only the first has been seen. The other two are a prediction for the next session.

## Result 2: the WCM-FB programmes

**The difference is on purpose.** **[read]**:

| | WCM-FB | FS 2.0 (and FS 1) |
|---|---|---|
| Window class, create routine | its own, `0x61e674` | its own, `0x57cc48` |
| Start of a slot | **low byte** | high byte |
| End of a slot | high byte | low byte |
| Empty slot, written | `ff` (`0x62a583`) | `80` (`0x62a536`) |
| Bytes asked in a read | 6 (`0x627bb3`) | 2 (`0x58d0f3`) |
| Slots checked | 105 of 105 | 105 of 105 each |

- The conversion routine is shared (`0x629d68`), but the byte and the empty code are given item by item, so three separate
  settings differ.
- The six bytes are taken as three registers, **each low byte first** (`0x61c9ca`–`0x61ca41`), as in every other register read. The
  six-byte form has no byte order of its own.
- **Control: the system manager.** Its window (`0x605a98`) also sets the start in the low byte, but then exchanges the two for every
  slot **if the version text contains `266`** (`0x60e995`–`0x60e9ff`, `0x60f4cf`–`0x60f539`). The manager on record is 266.18: `40 24`
  shown as 09:00 to 16:00 **[seen]** ([record](service-tool-pass-2026-11-29.md)), as this gives. So the program knows two layouts
  and chooses by device version. No other exchange of this form was found in the program, and none in the WCM-FB window.
- The `b` build behaves the same for the WCM-FB, in reading and in writing **[seen]**.

**[inferred]** Read alone (`09 02`, byte count 2), a WCM-FB register would be answered `<start> <end>`: 06:00 to 22:00 =
`18 58`, not `58 18`; empty = `ff ff`.

**What it means for h315 to h419.** As written (start in the high byte) they are very probably wrong. Not proven: no
remote control has answered. One `09 02` of register 5136 on a unit whose programme is known decides.

The rows "remote control FB" of [register-candidates.csv](register-candidates.csv) and the source note of h315 say "high byte = start":
that contradicts the code read here. The row of the system manager is right for 266.xx only.

## Not verified

- No `50 02` telegram of a real automat is on record. On the simulated bus the `b` build takes the answer above and sends what result 1b
  says ([third run](vendor-tool-simulated-writes-2026-12-24.md)). A refusal (first data byte `01`) was
  tried on 2026-12-28 ([record](vendor-tool-boiler-writes-simulated-2026-12-28.md)).
- Result 1b was read for the 03.xx window only; other WTC-A software has other windows. On the simulator the 02.16 and the 12.00 write in the same
  order; the 02.16 added two bytes of unknown meaning once ([record](vendor-tool-boiler-writes-simulated-2026-12-28.md)).
- Whether a manager with other software than 266.xx really stores the start in the low byte.

## Date

2026-12-24.
