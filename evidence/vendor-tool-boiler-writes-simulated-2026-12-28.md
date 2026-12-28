# Vendor tool on the simulated bus: boiler settings written, refused and left half done, 2026-12-28

## What

How the vendor's service tool writes heating-specialist settings of four boiler automats, and what it does when a telegram is refused or not
answered: WTC-A 03.15, 02.16 and 12.00, WTC-OB 04.10. For each fault: what stays in EEPROM and in RAM, what the next Read shows, and whether the
tool repairs it.

**Limit of every statement here.** The simulator is ours, and so are its answers, its memory and its faults. The session shows what the tool sends
and how it reacts. It never shows what a real automat does. This record opens no write line and no definition.

## How it was established

- 2026-12-28, 09:38 to 10:44. The tool (version 381.05, build `b`) on a PC without an eBUS adapter, against a copy of `scripts/toolsim.py`. The copy adds
  two things: the faults, and an answer to a register write (`50 23`) sent to a boiler's master address. One boiler at `08` at a time.
- 33 steps, 140 to 193, with a marker at the start and end of each. **Bytes and times** are from the simulator's log, **screens** from the operator's
  notes. Log, commands and state files stay outside the repository.
- 66 write telegrams, all from `ff` to `03`, the automat's master address. The first data byte of each is the right checksum of the rest (recomputed).
- Connection proof: a made-up outside temperature for each boiler, -36, -37, -38 and -39 °C, was on the screen before its part.
- The simulator answers a write with a telegram of its own, `03 ff 50 02 01 00`: accepted. For a refusal it stores nothing and sends `03 ff 50 02 01 01`. For
  silence it stores nothing and only acknowledges. **That a real automat answers in this form is not known**; the form was read in the tool's
  program ([record](vendor-tool-write-acknowledge-2026-12-24.md)).
- The settings block of the 03.15 is one on record with P21 set to 1, that of the 12.00 one on record. That of the 02.16 is made up; P36 had
  been put inside the range of the tool beforehand.

A setting of the gas boilers stands in the EEPROM block `0x17` to `0x3b`, with the check byte at `0x3c`, and in a copy in RAM. The rule of the
check byte is the one of [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md). Several settings share a byte: `0x19` holds P34, P11 and P71, `0x1f`
holds P40, P21 and P41, `0x22` holds P45 and P51 ([map](wtc-a-stored-settings-map.md)).

## Every write

"Data sent" is what follows the service, the length byte included. "Answer" is the length and data of `50 02`. One line per telegram, in the order of the log; 154 was done after 157.

### WTC-A 03.15, normal writes

142: P41 3 to 5. 143: P40 0 to 1 and P41 5 to 4. 144: P34 5 to 7 and P51 -5 to -3. 145: all four back. One Write each.

| Step | Time | Service | Data sent | Stored by the simulator | Answer |
|---|---|---|---|---|---|
| 142 | 09:57:37.479 | `50 01` | `04 41 02 1f 45` | EEPROM `0x1f` `43` to `45` | `01 00` |
| 142 | 09:57:37.590 | `50 01` | `04 25 02 3c f9` | EEPROM `0x3c` `e8` to `f9` | `01 00` |
| 142 | 09:57:37.698 | `50 01` | `07 c9 01 88 45 01 a5 f9` | RAM `0x88` `43` to `45`, RAM `0xa5` `e8` to `f9` | `01 00` |
| 143 | 09:58:46.408 | `50 01` | `04 c0 02 1f c4` | EEPROM `0x1f` `45` to `c4` | `01 00` |
| 143 | 09:58:46.500 | `50 01` | `04 11 02 3c cd` | EEPROM `0x3c` `f9` to `cd` | `01 00` |
| 143 | 09:58:46.607 | `50 01` | `07 d9 01 88 c4 01 a5 cd` | RAM `0x88` `45` to `c4`, RAM `0xa5` `f9` to `cd` | `01 00` |
| 144 | 09:59:37.532 | `50 01` | `04 77 02 19 e7` | EEPROM `0x19` `e5` to `e7` | `01 00` |
| 144 | 09:59:37.623 | `50 01` | `04 c0 02 22 60` | EEPROM `0x22` `62` to `60` | `01 00` |
| 144 | 09:59:37.714 | `50 01` | `04 4f 02 3c 93` | EEPROM `0x3c` `cd` to `93` | `01 00` |
| 144 | 09:59:37.821 | `50 01` | `07 08 01 82 e7 01 8b 60` | RAM `0x82` `e5` to `e7`, RAM `0x8b` `62` to `60` | `01 00` |
| 144 | 09:59:37.913 | `50 01` | `04 93 01 a5 93` | RAM `0xa5` `cd` to `93` | `01 00` |
| 145 | 10:00:28.807 | `50 01` | `04 75 02 19 e5` | EEPROM `0x19` `e7` to `e5` | `01 00` |
| 145 | 10:00:28.898 | `50 01` | `04 47 02 1f 43` | EEPROM `0x1f` `c4` to `43` | `01 00` |
| 145 | 10:00:28.989 | `50 01` | `04 c2 02 22 62` | EEPROM `0x22` `60` to `62` | `01 00` |
| 145 | 10:00:29.081 | `50 01` | `04 34 02 3c e8` | EEPROM `0x3c` `93` to `e8` | `01 00` |
| 145 | 10:00:29.186 | `50 01` | `07 df 01 82 e5 01 88 43` | RAM `0x82` `e7` to `e5`, RAM `0x88` `c4` to `43` | `01 00` |
| 145 | 10:00:29.292 | `50 01` | `07 54 01 8b 62 01 a5 e8` | RAM `0x8b` `60` to `62`, RAM `0xa5` `93` to `e8` | `01 00` |

- Changed EEPROM bytes in ascending order, the check byte last, then the RAM copies at EEPROM address + `0x69`, the check byte's copy last. A telegram
  starts 0.09 to 0.11 s after the one before.
- Settings of the same byte go out as one byte, and the neighbours are kept: P21 with P40 and P41, P11 and P71 with P34, P45 with P51.
- Before the first telegram the tool reads one byte, RAM `0x41`. It does not read the block again before writing, nor after it: the reads after the
  writes are the operator's.
- After 145 both blocks were byte for byte as at the start.

### WTC-A 03.15, faults

150, 152, 155, 158 and 160: P34 5 to 7, from the same start each time. 157 and 154 are the repairs.

| Step | Time | Service | Data sent | Stored by the simulator | Answer |
|---|---|---|---|---|---|
| 150 | 10:02:11.854 | `50 01` | `04 77 02 19 e7` | not stored | `01 01` |
| 150 | 10:02:11.943 | `50 01` | `04 77 02 19 e7` | not stored | `01 01` |
| 150 | 10:02:12.974 | `50 01` | `04 77 02 19 e7` | not stored | `01 01` |
| 150 | 10:02:13.066 | `50 01` | `04 77 02 19 e7` | not stored | `01 01` |
| 152 | 10:05:28.411 | `50 01` | `04 77 02 19 e7` | EEPROM `0x19` `e5` to `e7` | `01 00` |
| 152 | 10:05:28.520 | `50 01` | `04 97 02 3c 4b` | not stored | `01 01` |
| 152 | 10:05:28.629 | `50 01` | `04 97 02 3c 4b` | not stored | `01 01` |
| 152 | 10:05:29.651 | `50 01` | `04 97 02 3c 4b` | not stored | `01 01` |
| 152 | 10:05:29.755 | `50 01` | `04 97 02 3c 4b` | not stored | `01 01` |
| 155 | 10:08:15.739 | `50 01` | `04 77 02 19 e7` | EEPROM `0x19` `e5` to `e7` | `01 00` |
| 155 | 10:08:15.848 | `50 01` | `04 97 02 3c 4b` | not stored | none |
| 155 | 10:08:17.919 | `50 01` | `04 97 02 3c 4b` | not stored | none |
| 155 | 10:08:19.992 | `50 01` | `04 97 02 3c 4b` | not stored | none |
| 155 | 10:08:22.079 | `50 01` | `04 97 02 3c 4b` | not stored | none |
| 157 | 10:13:02.713 | `50 01` | `04 97 02 3c 4b` | EEPROM `0x3c` `e8` to `4b` | `01 00` |
| 157 | 10:13:02.805 | `50 01` | `04 4b 01 a5 4b` | RAM `0xa5` `e8` to `4b` | `01 00` |
| 154 | 10:15:47.274 | `50 01` | `04 76 02 19 e6` | EEPROM `0x19` `e7` to `e6` | `01 00` |
| 154 | 10:15:47.363 | `50 01` | `04 56 02 3c 8a` | EEPROM `0x3c` `e8` to `8a` | `01 00` |
| 154 | 10:15:47.465 | `50 01` | `07 1a 01 82 e6 01 a5 8a` | RAM `0x82` `e5` to `e6`, RAM `0xa5` `e8` to `8a` | `01 00` |
| 158 | 10:18:06.297 | `50 01` | `04 77 02 19 e7` | EEPROM `0x19` `e5` to `e7` | `01 00` |
| 158 | 10:18:06.387 | `50 01` | `04 97 02 3c 4b` | EEPROM `0x3c` `e8` to `4b` | `01 00` |
| 158 | 10:18:06.494 | `50 01` | `07 d3 01 82 e7 01 a5 4b` | not stored | `01 01` |
| 158 | 10:18:06.601 | `50 01` | `07 d3 01 82 e7 01 a5 4b` | not stored | `01 01` |
| 158 | 10:18:07.594 | `50 01` | `07 d3 01 82 e7 01 a5 4b` | not stored | `01 01` |
| 158 | 10:18:07.700 | `50 01` | `07 d3 01 82 e7 01 a5 4b` | not stored | `01 01` |
| 160 | 10:20:13.145 | `50 01` | `04 77 02 19 e7` | not stored | `01 01` |
| 160 | 10:20:13.231 | `50 01` | `04 77 02 19 e7` | EEPROM `0x19` `e5` to `e7` | `01 00` |
| 160 | 10:20:14.243 | `50 01` | `04 77 02 19 e7` | EEPROM `0x19` `e7` to `e7` | `01 00` |
| 160 | 10:20:14.336 | `50 01` | `04 97 02 3c 4b` | EEPROM `0x3c` `e8` to `4b` | `01 00` |
| 160 | 10:20:14.443 | `50 01` | `07 d3 01 82 e7 01 a5 4b` | RAM `0x82` `e5` to `e7`, RAM `0xa5` `e8` to `4b` | `01 00` |

### WTC-OB 04.10

172: P41 5 to 6. 174: P39 1.0 to 1.1. 176: P40 0 to 1, P41 5 to 6 and P36 25.5 to 26.0 in one Write.

| Step | Time | Service | Data sent | Stored by the simulator | Answer |
|---|---|---|---|---|---|
| 172 | 10:24:43.512 | `50 01` | `06 ca 05 e2 06 c6 06` | code 6, `0xe2c6` `06` | `01 00` |
| 174 | 10:26:48.833 | `50 23` | `05 78 33 00 0b 00` | register 51, 10 to 11 | `01 00` |
| 176 | 10:28:55.488 | `50 01` | `06 8d 05 e2 06 af 01` | code 6, `0xe2af` `01` | `01 00` |
| 176 | 10:28:55.591 | `50 01` | `06 ca 05 e2 06 c6 06` | code 6, `0xe2c6` `06` | `01 00` |
| 176 | 10:28:55.682 | `50 23` | `05 95 33 10 04 01` | register 4147, 255 to 260 | `01 00` |

### WTC-A 02.16

182: P34 5 to 7 (second run). 183: back to 5.

| Step | Time | Service | Data sent | Stored by the simulator | Answer |
|---|---|---|---|---|---|
| 182 | 10:36:29.831 | `50 01` | `04 17 02 19 87` | EEPROM `0x19` `85` to `87` | `01 00` |
| 182 | 10:36:29.920 | `50 01` | `04 81 02 3c 5d` | EEPROM `0x3c` `fe` to `5d` | `01 00` |
| 182 | 10:36:30.024 | `50 01` | `07 21 01 82 87 01 a5 5d` | RAM `0x82` `85` to `87`, RAM `0xa5` `fe` to `5d` | `01 00` |
| 182 | 10:36:30.114 | `50 01` | `04 71 02 44 01` | EEPROM `0x44` `01` | `01 00` |
| 182 | 10:36:30.204 | `50 01` | `04 a1 03 29 01` | XRAM `0x29` `01` | `01 00` |
| 183 | 10:38:40.000 | `50 01` | `04 15 02 19 85` | EEPROM `0x19` `87` to `85` | `01 00` |
| 183 | 10:38:40.090 | `50 01` | `04 22 02 3c fe` | EEPROM `0x3c` `5d` to `fe` | `01 00` |
| 183 | 10:38:40.192 | `50 01` | `07 92 01 82 85 01 a5 fe` | RAM `0x82` `87` to `85`, RAM `0xa5` `5d` to `fe` | `01 00` |

### WTC-A 12.00

192: P34 5 to 7. 193: back to 5.

| Step | Time | Service | Data sent | Stored by the simulator | Answer |
|---|---|---|---|---|---|
| 192 | 10:41:54.294 | `50 01` | `04 77 02 19 e7` | EEPROM `0x19` `e5` to `e7` | `01 00` |
| 192 | 10:41:54.383 | `50 01` | `04 b7 02 3c 6b` | EEPROM `0x3c` `c8` to `6b` | `01 00` |
| 192 | 10:41:54.487 | `50 01` | `07 97 01 ab e7 01 ce 6b` | RAM `0xab` `e5` to `e7`, RAM `0xce` `c8` to `6b` | `01 00` |
| 193 | 10:43:22.225 | `50 01` | `04 75 02 19 e5` | EEPROM `0x19` `e7` to `e5` | `01 00` |
| 193 | 10:43:22.314 | `50 01` | `04 14 02 3c c8` | EEPROM `0x3c` `6b` to `c8` | `01 00` |
| 193 | 10:43:22.418 | `50 01` | `07 24 01 ab e5 01 ce c8` | RAM `0xab` `e7` to `e5`, RAM `0xce` `6b` to `c8` | `01 00` |

## The faults, and what stays

The start is P34 = 5: `0x19` = `e5`, check byte `e8`. With P34 = 7 the byte is `e7` and the right check byte `4b`. The two right columns are the simulator's memory
after the Write, rebuilt from the log.

| Step | Fault | The tool | EEPROM `0x19`, `0x3c` | RAM `0x82`, `0xa5` |
|---|---|---|---|---|
| 150 | the value is refused | sends it four times, then stops with "Error during data transfer" (delay not measured) | `e5`, `e8`: unchanged | `e5`, `e8` |
| 152 | the check byte is refused | sends it four times, then the same message, 2.7 s after the Write | `e7`, `e8`: **does not check** | `e5`, `e8`: old value |
| 155 | the check byte is not answered | sends it four times, then the same message, after 9.0 s | `e7`, `e8`: **does not check** | `e5`, `e8`: old value |
| 158 | the RAM copies are refused | sends them four times, then the same message, after 2.8 s | `e7`, `4b`: checks, new value | `e5`, `e8`: checks, **old value** |
| 160 | the value is refused once | goes on to the end, no message | `e7`, `4b` | `e7`, `4b` |

- **The tool never goes on after a telegram that failed four times, and never takes back what was already stored.** It does not read the block to see
  how it stands. The message is the same in the four cases, and the screen keeps showing 7 (noted in 150, 152 and 158).
- **Rhythm after a refusal**: again after 0.09 to 0.11 s, again 0.99 to 1.03 s later, again after 0.09 to 0.11 s. Without an answer: 2.07 to 2.09 s apart.
- **Step 160**: the first repeat was accepted, and the tool still sent the same telegram a third time, 1.01 s later, before it went on. So it seems not to
  take the answer to a repeat it sends at once (inferred; it fits the pairs in the other steps). A device may get the same byte twice.

| Step | Read after | Shown |
|---|---|---|
| 151 | 150 | P34 5, no message |
| 153, 156 | 152, 155 | "CRC-Error!", P34 7; once the box is closed every field is filled and Read and Write can be used (checked in 156) |
| 159 | 158 | P34 7, **no message**: the Read asks for the EEPROM block and one XRAM byte (`0x27`), not for the copy in RAM, so the old value there does not show |

While a message box is open the whole window looks greyed. A first note that the fields were greyed after the faults came from that.

## The repairs

Both start from the state of 152 and 155: EEPROM `e7` with `e8`, RAM `e5` with `e8`. For 157 the silent check byte of 155 had left it; for 154 it was put
back by hand.

| Step | Action | Sent | EEPROM afterwards | RAM afterwards |
|---|---|---|---|---|
| 157 | Write with nothing changed | the check byte `4b`, then **its copy only** | `e7`, `4b`: checks | `e5`, `4b`: **old value, and a block that does not check** (`e8` would be right) |
| 154 | P34 7 to 6, Write | the value `e6`, the check byte `8a`, both copies | `e6`, `8a`: checks | `e6`, `8a`: checks |

- In 157 the tool asked nothing. The question it has for a Write without a change ([read in the code](vendor-tool-write-acknowledge-2026-12-24.md)) did not come:
  the check byte itself counts as a changed byte (inferred).
- After both, the Read gave no message. After 157 the screen looks repaired while the simulated RAM holds the old value under a new check byte.
- Going from 7 back to 5 was not tried. By the rule, `e8` is the right check byte for 5, so the value alone would make the EEPROM block check again.

## WTC-OB: two services in one tab

| Setting | Goes to | Service | Next Read |
|---|---|---|---|
| P40 | `0xe2af`, code 6: the working copy of EEPROM `0x46` | `50 01` | 0, the **old** value |
| P41 | `0xe2c6`, code 6: the working copy of EEPROM `0x5d` | `50 01` | 5, the **old** value |
| P36 | register 4147, tenths of a kW | `50 23` | 26.0, the new value |
| P39 | register 51, tenths of a bar | `50 23` | 1.1, the new value |

- The working copies stand where the rule of the oil series puts them, EEPROM address - `0x43` + `0xe2ac` ([table](oil-series-vendor-table.md)).
- **Nothing goes to the EEPROM and no check byte is sent**, as with the end-user setting of 2026-12-25
  ([record](large-installations-simulated-2026-12-25.md), step 43). In 176 the two memory settings go first, then the register.
- The Read takes P40 and P41 from the EEPROM, `0x43` to `0x6c`, and P36 and P39 from the registers (`50 22`). The simulator does not carry the working copy over to the
  EEPROM, so the old value came back, without a message. Whether, when and how a real automat does so is open.
- The tab filled its fields. Before each Read and Write the tool asks for two bytes at `0xf1` of memory area 5 and got `30 34`, "04". On 2026-12-25 the
  simulator answered `00 00` and the tab stayed empty.
- No fault was tried on this boiler.

## WTC-A 02.16 and 12.00

| Software | RAM copy | Seen on |
|---|---|---|
| 02.16 | EEPROM address + `0x69` | `0x19` at `0x82`, `0x3c` at `0xa5` |
| 03.15 | EEPROM address + `0x69` | `0x19`, `0x1f`, `0x22`, `0x3c` |
| 12.00 | EEPROM address + `0x92` | `0x19` at `0xab`, `0x3c` at `0xce` |

Values, order and check bytes are those computed beforehand. The Read showed 7, then 5, on the 02.16. On the 12.00 the Read after 192
showed 7; of the 43 fields only P34 had changed, with no warning and no check error. After 193 it showed 5 again: none of
the 43 fields differed from step 191, with no warning and no check error. With each Read of this tab the tool also asks for XRAM `0xf10d`, which the simulator did not know and gave as `00`.
The 12.00 also gets the read of RAM `0x41` before a Write; the 02.16 does not.

### The range check covers the whole tab

The first run of 182 changed P34 only and sent **nothing**: the tool refused with a warning that names a range, 70.0 to 100.0, and not the field. The field was
A8, the burner load at ignition, 40.2 % in the simulated block. It had not been touched. With the byte `0x36` set to `b3` (70.3 %, **our value, no
reading of a boiler**) the same Write went through. So one stored value outside the tool's range blocked
the Write of another setting.

### Two more bytes

In the second run of 182 two telegrams followed the RAM copies, which nobody had asked for: EEPROM `0x44` = `01` and XRAM `0x29` = `01`.

- The tool reads EEPROM `0x44` with each Read of this tab. The simulator had no value for it and gave `00`. It never read XRAM `0x29` in this session.
- In 183 `0x44` was read as `01`, and neither byte was sent again. That the `00` was the reason fits, but is not shown.
- 43 of the 45 fields of the tab were the same after 182 as in 181; the two others are P34 and A8, which we had changed. So neither byte belongs to a
  field on the screen. The [catalogue](vendor-tool-window-catalogue.toml) names neither.
- Not sent on the 12.00 nor on the 03.15. **Meaning unknown.**

## What a write path of our own would have to do

**A proposal, not a decision.** The definitions write no boiler memory, and this record changes nothing in that. Points 1 to 7 are for the gas boilers.

1. Read the whole block `0x17` to `0x3c` just before, and compute its check byte. If it is wrong, write nothing and say so.
2. Change the bits of one setting only and keep the rest of its byte. Check the range of that setting alone, and report another value out of range instead of refusing for it.
3. Send value, check byte, copy of the value, copy of the check byte, in this order, each only after the one before was accepted.
4. Tell "refused" from "no answer", and repeat a few times at most. A repeat must carry the same bytes, as a device may take it twice.
5. After a failure, do not stop there as the tool does: read the block. If the new value stands with the old check byte, either send the missing check byte, or put
   the old value back, which makes the old check byte right again with one telegram. Say which one was done.
6. Do not call a repair done because the EEPROM checks. Compare the copy in RAM too, and write **both** the value and the check byte there (step 157 did not).
7. Read EEPROM and RAM back at the end; success is both, not the absence of an error.
8. Never write the whole block, never the two extra bytes of the 02.16 while their meaning is unknown.
9. WTC-OB: nothing before it is known whether a value in the working copy reaches the EEPROM. A client that reads the EEPROM would show the old value after an accepted write.
10. A first trial on a real boiler belongs to its operator, with the block noted beforehand and the panel at hand.

ebusd alone does not do this: a definition cannot compute the check byte of a block from other messages, nor make one telegram wait for the `50 02` of another. It would be work for a client or
for an extension.

## Not shown

- What a real automat sends after a `50 01`, whether it ever refuses, and in what form.
- Whether it takes these writes at all, needs the copy in RAM, or refreshes one from the other.
- What it does with a block that does not check, at once or at the next start, and whether it renews the check byte by itself.
- Whether a WTC-OB stores what is written to its working copy, or to its registers, for good.
- What EEPROM `0x44` and XRAM `0x29` of a 02.16 are, and what a real one holds there.
- Faults on the first RAM telegram of a longer list, on the 02.16, the 12.00 and the WTC-OB; a telegram stored but not answered.
- The WTC-GB: the tool refuses to write its tab ([record](vendor-tool-simulator-2026-12-22.md)).

**No fixtures.** `fixtures.toml` holds readings that a definition decodes, taken from devices. No definition has these writes, and every answer here is the simulator's.

## Date

2026-12-28.
