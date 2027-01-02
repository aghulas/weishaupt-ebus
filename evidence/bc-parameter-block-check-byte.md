# bc1, bc2 — check byte of the heating-specialist parameter block

## What

The 55 bytes that `InstallerParameters1` to `InstallerParameters5` read from the EEPROM of a
boiler automat (`0x1b` to `0x51`,
[bc-installer-parameters.md](bc-installer-parameters.md)) end with a check byte: **the byte at
`0x51` is computed from the 54 bytes `0x1b` to `0x50`**. It is data byte 7 of the answer to the
fifth read (`ab 62 4b 02 44 02 37`), inside the ignored field `ign2` of `InstallerParameters5`.
No message or field is defined for it, and this record changes none.

The rule, with all values kept on 8 bits:

```python
def check_byte(block):        # block = the 54 bytes at EEPROM 0x1b … 0x50, in address order
    v = 0
    for b in block:
        v = v * 2             # shift left by one bit, once per byte
        if v > 0xFF:
            v = (v - 0x100) ^ 0x21
        v = v ^ b
    return 0xFF - v           # the byte stored at 0x51
```

One shift per byte, not eight: this is not the usual CRC-8, and not the Weishaupt checksum of
the telegrams (polynomial `0x5c`, `docs/reference/ebus-protocol.md`, section 3).

## Equipment

Two WTC 250 condensing boilers with WCM-CPU automats (firmware 11.0e, scan `SW=1104;HW=0501`)
in cascade under a system manager; ebusd on the same bus.

## How it was established

Offline, on 2026-12-01, from reads already recorded. Nothing was read from the bus for this
record and nothing was written.

**Where the idea came from.** The configuration files the installation used before this project
include a catalogue that states this rule and the range `0x1b`–`0x50` for the byte at `0x51`
(`docs/archive/old-csv-hypotheses.md`, hypothesis 1). That catalogue is a hypothesis, not evidence: the
rule is accepted here only because it reproduces the bytes below.

**The blocks.** Thirteen reads of the whole block exist, each made of the five memory reads
`df b2 1b`, `e3 b2 27`, `f7 b2 33`, `fb b2 3f`, `ab 62 4b 02 44 02 37`:

- two of 2026-11-22, one per boiler, sent by the vendor service tool (source `ff`) and grabbed
  by ebusd: [bc-installer-parameters.md](bc-installer-parameters.md), "Telegrams, 2026-11-22";
- eleven of 2026-11-29 on boiler 2, sent by ebusd (`read -f`, source `31`) before and after the
  operator changed three parameters by one step on the boiler display and restored them, then
  after the reset key and after a power cut of the boiler:
  [on-site-displays-2026-11-29.md](on-site-displays-2026-11-29.md), sections 13 and 14. That
  record prints the five answers of the baseline and, for every later read, the bytes that
  differ from it; the raw answers are kept outside the repository.

Reference block, boiler 2, baseline of 2026-11-29 19:04:24 (bytes `0x1b` to `0x51`, the first
answer byte `00` of each read removed, and of the fifth answer only its first seven data bytes;
the last two, `0d 19`, are EEPROM `0x44` and `0x37` read a second time):

```
0x1b  50 08 44 00 0c 0a 02 3c 00 28 5c 25
0x27  19 e0 78 78 01 21 17 17 64 32 32 64
0x33  62 25 14 28 19 01 3c 1e 50 0a 17 17
0x3f  64 64 03 09 08 0d 21 a1 41 22 a7 19
0x4b  c2 02 15 45 0c 4b c8
```

| # | Boiler | Date, time | State | Bytes other than the reference block | `0x51` read | computed |
|---|---|---|---|---|---|---|
| 1 | 1 (`08`) | 2026-11-22, 21:02–21:03 | as found | `0x4c`: `01` (boiler address A), `0x4e`: `55` | `b8` | `b8` |
| 2 | 2 (`18`) | 2026-11-22, 21:02–21:03 | as found | none | `c8` | `c8` |
| 3 | 2 | 2026-11-29 19:04:24 | baseline | (the reference) | `c8` | `c8` |
| 4 | 2 | 19:08:01 | P 41: 1 → 2 | `0x38`: `02` | `51` | `51` |
| 5 | 2 | 19:08:29 | P 41 back to 1 | none | `c8` | `c8` |
| 6 | 2 | 19:09:25 | P 49: 4 → 6 | `0x33`: `63` | `c7` | `c7` |
| 7 | 2 | 19:09:42 | P 49 back to 4 | none | `c8` | `c8` |
| 8 | 2 | 19:10:11 | P 32 changed on the display, not validated | none | `c8` | `c8` |
| 9 | 2 | 19:10:26 | the same | none | `c8` | `c8` |
| 10 | 2 | 19:11:10 | P 32: 4 → 5 | `0x1d`: `45` | `3f` | `3f` |
| 11 | 2 | 19:11:42 | P 32 back to 4 | none | `c8` | `c8` |
| 12 | 2 | 19:13:31 | after the reset key | none | `c8` | `c8` |
| 13 | 2 | 19:17:56 | after the power cut of the boiler | none | `c8` | `c8` |

Read and computed agree in all thirteen. **No block was excluded**: these are all the complete
reads of the block the workbench holds.

**What the thirteen are worth.** They hold five different contents (rows 1, 2 = 3, 4, 6, 10);
the other eight repeat the baseline and only show that the byte comes back with the parameter
and survives a reset and a power cut. The test is the five contents, each with its own check
byte (`b8`, `c8`, `51`, `c7`, `3f`), and the four single-byte changes among them sit at four
places of the block (`0x1d`, `0x33`, `0x38`, `0x4c` with `0x4e`).

**What a mismatch would have looked like**, tried on the same five contents:

- another start address: of the 54 possible starts from `0x1b` to `0x50`, only `0x1b` gives the
  five bytes read;
- another constant in place of `0x21`: of the 256 possible, only `0x21` does;
- a plain sum, its two's complement, an XOR of the bytes or its inverse: none gives even two of
  the five (the sum gives `0f`, `00`, `01`, `01`, `01`);
- a changed bit: flipping any one of the 432 bits of the reference block changes the computed
  byte, so a read with one wrong bit would show.

## Date

Computed 2026-12-01 from reads of 2026-11-22 and 2026-11-29.

## Not verified

- **Other software.** Both automats are 11.04 on hardware 05.01. On a WTC 15-A with software 12.00
  the same rule gives the byte at `0x3c` from `0x17` to `0x3b`, one block, third-party data
  ([record](wtc15a-sw1200-raw-states-2026-12-29.md)). Nothing is known for other versions; the EEPROM
  layout itself differs on another boiler family
  ([automat-firmware-tables.md](automat-firmware-tables.md)).
- **What the automat does with it.** Whether it checks the byte, when, and what it does with a
  block whose byte is wrong (the old catalogue names fault F51; not seen here). No block with a
  wrong byte was ever read. What the vendor tool does with one, on a simulated WTC-A:
  [record of 2026-12-28](vendor-tool-boiler-writes-simulated-2026-12-28.md).
- **Any write.** A register write of P32 was acknowledged and changed neither the setting nor this byte
  ([record of 2026-12-28](bc-p32-register-write-2026-12-28.md), which also shows a copy of the block in RAM).
  The byte was only seen to follow changes made on the boiler display. Nothing
  here says that writing a parameter and this byte over the bus would be taken, and the project
  does not write to the boilers (rule 7).
- **The other protected blocks** the old catalogue names (`0x02`–`0x17` with `0x18`, the copies
  at `0x53`–`0x89` and `0x8c`–`0xa2`, `0x1ee`–`0x1f5` with `0x1f6`, `0x300`–`0x303` with
  `0x304`): never read whole here.
- **The parameters whose byte is not established** (P20, P34 and the others listed in
  [bc-installer-parameters.md](bc-installer-parameters.md)): the check byte says that a byte of
  the block changed, not which parameter it is.
- Only one-step changes of three parameters were seen, on one boiler; boiler 1 has one content.
- The eleven raw reads of 2026-11-29 are not in the repository; rows 4 to 13 are rebuilt from
  the reference block and the differences the record of that day prints.

## Proposals

Proposals 1 and 2 were accepted by the owner on 2026-12-01 and are done locally: the comment on
`weishaupt` (`866fc29`, not released), the recomputation in `scripts/fixtures.py` with unit tests.

1. **Comment.** Say in the comment of `InstallerParameters5` that its seventh data byte is the
   check byte of the block `0x1b`–`0x50`. A comment only: the CSV text of two messages and the
   metadata description change, no name, type or ID.
2. **A check in the fixtures.** `evidence/fixtures.toml` holds the five answers of each boiler
   (2026-11-22). `scripts/fixtures.py` could recompute the byte from them and fail when it
   differs: a transcription error in any of the 54 bytes would be caught.
3. **Not proposed:** a field for the byte. It would split the ignored field of a published
   message, and a consumer has no use for the raw byte; a "block valid" value would need a
   computation over five messages, which ebusd definitions cannot express. A consumer that reads
   the five raw answers (the bridge) can apply the rule above.
