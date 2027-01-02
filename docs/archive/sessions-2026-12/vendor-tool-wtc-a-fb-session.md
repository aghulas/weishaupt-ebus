# Vendor service tool on the simulator: WTC-A settings and the remote control WCM-FB

**Prepared 2026-12-24, not run.** For the session that drives the tool on the PC without eBUS adapter, against
`scripts/toolsim.py`. The safety rules of [vendor-tool-simulator.md](../../reference/vendor-tool-simulator.md) and the connection proof
of [vendor-tool-write-tests.md](vendor-tool-write-tests.md) apply. **Read only: no Write press in this session.**

Purpose: the coding (scale, sign, unit, list) of the settings mapped in
[wtc-a-stored-settings-map.md](../../../evidence/wtc-a-stored-settings-map.md), and the service the tool uses for a WCM-FB.
It never proves that a real device answers.

## W1: WTC-A 12.00

Profile `wtc45a-1200-fs`, `--unknown zero --unknown-mem zero`. On 2026-12-18 this window stopped with "Error during data
transfer" while the simulator left 12 RAM bytes unanswered (`--unknown-mem silent`); they are answered here. That this
was the cause is a guess, and W1.1 tests it.

1. **W1.1** Type seed A (the recorded bytes), scan, open the boiler, open the heating engineer tab. Note whether the tab
   fills, and in the log which EEPROM or RAM bytes it asked. If the same error shows, note the last request and stop W1.
   If the tab reads RAM, not EEPROM, stop too: the values must then be set at EEPROM address + `0x92`, area 1.
2. **W1.2** Note what each parameter of the table shows. **W1.3** seed B, read again. **W1.4** seed C, read again.
3. **W1.5** For P13, P14, P15 and P17 only: note the full text of every list entry, open the list without choosing.
4. **W1.6** Seed A again: the screen must be that of W1.2.

The simulator computes the check byte `0x3c` of this automat.

Seed A:

```
set 08 mem 2 0x17 4e 03 e5 82 83 44 44 ff 03 32 5a 60
set 08 mem 2 0x23 14 ff fd 00 1e 37 04 44 0f 1c 19 00
set 08 mem 2 0x2f ba 20 29 81 3c 1e 78 ba 08 2d d0 e5
set 08 mem 2 0x3b 44
```

Seed B:

```
set 08 mem 2 0x17 4e 03 97 82 83 44 44 ff c5 32 5a 52
set 08 mem 2 0x23 0b ff 04 00 0a 37 04 47 05 1c 09 ff
set 08 mem 2 0x2f ba 0b eb 1a 23 0a 50 99 14 14 f8 31
set 08 mem 2 0x3b 65
```

Seed C:

```
set 08 mem 2 0x17 4e 03 f9 82 83 44 44 ff 4a 32 5a a7
set 08 mem 2 0x23 1e ff 0a 00 3c 37 04 41 14 1c 50 03
set 08 mem 2 0x2f ba 3e 50 53 50 32 64 e0 28 1e f0 b5
set 08 mem 2 0x3b 07
```

Expected values: the columns "Recorded", "Test B" and "Test C" of the map. A value that differs is a result.

## W2: WTC-A 03.06

Profile `wtc15a-0306`, same options; the settings on record were read at `f6`, so note at which address the tool asks.
Seeds A and B at that address. Its check byte is not on record: note a "CRC-Error!" and which byte the tool asked for it.
If W1 did not pass, skip W2.

## W3: remote control WCM-FB

Profile `wtc25a-0216-two-fb-modules`, `--unknown nan`.

1. **W3.1** Scan, open the unit at `35`, open every tab once. From the log: the service (`09 02` or `50 22`) and the address
   of each register. This alone settles what h300 to h419 say about the tool.
2. **W3.2** Type the seeds, read each tab, note the values.

```
set 35 reg 2 415
set 35 reg 2586 0xffdd
set 35 reg 5 215
set 35 reg 8 175
set 35 reg 2580 95
set 35 reg 278 205
set 35 reg 270 125
set 35 reg 19 525
set 35 reg 283 9
set 35 reg 284 3
set 35 reg 286 27
set 35 reg 287 6
set 35 reg 299 185
set 35 reg 40 625
set 35 reg 257 3
set 35 reg 265 0xffef
```

Expected: 41.5, -3.5, 21.5, 17.5, 9.5, 20.5 °C; slope 12.5; hot water 52.5 °C; holiday 9 March to 27 June; flow 18.5 to
62.5 °C; legionella Wednesday; register 265 (-1.7 K, as on record) between two list entries: note what the tool shows.

3. **W3.3** Programmes: every slot register gets its own pair, start = n mod 48 and end = 49 + n div 48 quarter hours, n its
   rank among the 105 registers of h315 to h419 in ascending order; high byte start, low byte end. Read the five programme tabs and
   compare day, slot and programme of each.

## After the session

- A record under `evidence/` with the bytes and the values shown, both quoted.
- WTC-A 12.00: the parameters whose coding held can be proposed as definitions; the place rests on the dump.
- WCM-FB: the hypotheses stay hypotheses until one 26.xx unit answers.
- One grouped request to the owners concerned, its text shown to the owner of this project first.

## W4: writes, on the simulated bus only

Same simulated installation as W3 (WTC-A 03.06 with set A, WCM-FB 26.34). One change per Write, each between its own markers; every
message box copied word for word. Nothing here says that a real device accepts the telegram.

Start values: slot 1 of every day `18 58` (the tool shows 06:00 to 22:00 if it takes the first byte as the start), slots 2 and 3 `80 80`.

| Step | Unit, change | Question |
|---|---|---|
| 41 | FB, read the five programmes | how `80 80` is shown |
| 42 | FB, heating 1, Monday slot 1: on 06:00 to 07:15, Write, Read | service, one slot or a whole day, which byte is the start |
| 43 | FB, heating 1, Monday slot 1: off 22:00 to 21:45, Write, Read | the same for the end |
| 44 | FB, hot water, Tuesday slot 2: 12:00 to 13:00, Write, Read | an empty slot filled |
| 45 | FB, room sensor correction -1.5 to +1.0, Write | register 265, negative values, other registers sent along |
| 46 | FB, start of holiday 9 March to 10 March, Write | single register or the whole program |
| 51 | WTC-A, P34 5 to 7, Write, Read | shares `0x19` with P11 and P71: are they kept; check byte; RAM copy |
| 52 | WTC-A, P13 4 to 5, Write, Read | shares `0x3b` with P14 |
| 53 | WTC-A, P39 -0.3 to 0.4, Write, Read | a byte of its own |
| 54 | WTC-A, P34 7 to 5, P13 5 to 4, P39 0.4 to -0.3, one Write | several bytes in one Write; back to set A |

If the start is written second, as on the FS 2.0 units, the six-byte read is the odd one and h315 to h419 stand; if it is written
first, they are probably wrong. A real answer still decides.

## W5: WTC-A 03.15, read only

Profile `wtc25a-0315-wrsol`, the unit at `08`. Steps 61 to 64: set R, set B, set C, set R again; the engineer tab read each time and every
field compared. Set R is not composed: it is the block of a real WTC 25-A 03.15 (dump `0x00` to `0xdf`,
[second-installation-ebus2mqtt.md](../../../evidence/second-installation-ebus2mqtt.md), section 7), check byte `dd` as recorded. B and C are the sets
of W1.

Expected for set R, written before the run (P11 and the functions as list places):

| P31 | P11 | P71 | P34 | P40 | P21 | P41 | P45 | P51 | P50 | P39 | P52 | P44 | P53 | P22 | P20 | P35 | P17 | P23 | P15 | A13 | P18 | P70 | P33 | A8 | P30 | A7 | A9 | P72 | A12 | P13 | P14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 44 | 1 | 1 | 5 | 1 | 0 | 3 | 60 | -3 | 20 | 0.4 | 30 | 4 | -15 | 12.5 | -1 | 16.0 | 1 | 5 | 1 | 24 | 60 | 3000 | 120 | 82.0 | 41 | 45 | 1.0 | 0.2 | 0 | 1 | 1 |

## W6: the rest of the WTC-A writes, on the simulated bus only

Same installation as W4, simulator started with an option `--mm-try` (removed since: the answer was found in the code): each repeat of a `50 01` gets another form of answer (empty answer, one byte
`00`, late acknowledgement, SYN only), and the form after which the tool goes on is kept. That tells what the tool accepts, not what an
automat sends. Then steps 51 to 54 of W4, one Write each. If none of the four works, stop after step 51.

## W7: live values of the WTC-A, 03.15 and 12.00, read only

For h031 to h055. Simulated: a 03.15 at `08` (steps 71 to 77) and a 12.00 at `18` (81 to 87), a pair never seen; the second one is only
there to save a second start. Nothing is written; the window polls these RAM bytes by itself.

Every bit has its own on/off pattern over the steps x2 to x6; in x1 and x7 all are off. So an indicator of the tool names its bit.

| Meaning (hypothesis) | 03.15 | 12.00 | x2 | x3 | x4 | x5 | x6 |
|---|---|---|---|---|---|---|---|
| standby | `20` `02` | `20` `02` | on | - | - | - | - |
| hot-water demand | `21` `02` | `21` `02` | - | on | - | - | - |
| winter/summer | `21` `04` | `21` `04` | on | on | - | - | - |
| TKKB flag | `21` `08` | `21` `08` | - | - | on | - | - |
| heating release | `22` `08` | `22` `04` | on | - | on | - | - |
| heating thermostat/frost flag | `22` `40` | `22` `20` | - | on | on | - | - |
| hot-water thermostat/frost flag | `22` `80` | `22` `40` | on | on | on | - | - |
| input H1 | `27` `01` | `27` `01` | - | - | - | on | - |
| input H2 | `27` `02` | `27` `02` | on | - | - | on | - |
| flame | `27` `08` | `27` `08` | - | on | - | on | - |
| PUWWANF flag | `28` `08` | `28` `08` | on | on | - | on | - |
| gas valve 1 | `2b` `01` | `2b` `01` | - | - | on | on | - |
| gas valve 2 | `2b` `02` | `2b` `02` | on | - | on | on | - |
| output MFA | `2b` `04` | `2b` `04` | - | on | on | on | - |
| output VA | `2b` `08` | `2b` `08` | on | on | on | on | - |
| pump | `2b` `40` | `2b` `40` | - | - | - | - | on |
| ignition | `2c` `20` | `2c` `20` | on | - | - | - | on |

Expected temperatures, if the bytes are whole degrees, signed (`64`: 03.15 only):

| RAM | Meaning | x1 and x7 | x2 to x6 |
|---|---|---|---|
| `5f` | outside, B1 | -7 | 12 |
| `60` | flue gas | 55 | 83 |
| `64` | flow, B12 | 61 | 37 |
| `66` | buffer, B10 | 46 | 29 |
| `68` | flow, eSTB | 64 | 71 |
| `5b` | separator, raw | 5 | -3 |

Step x7 also puts values in other bytes the window polls, with no prediction: `61` 21, `62` 22, `63` 23, `65` 25, `6a` 26, `6e`/`6f` `34 12`,
`70`/`71` `78 05`, `74` 27, `77` 28.

### W7, continued: one bit at a time

Same run, no new start. 12.00 at `18` in steps 91 to 98, 03.15 at `08` in 101 to 108: x1 `20` `02`, x2 `21` `02`, x3 `21` `04`, x4 `21` `08`, x5
heating release, x6 the next bit of `22`, x7 the last one, each alone; x8 no bit, second values of the other bytes. Expected at x8, from the reading
made after x7 of the first part: error 17, flow setpoint 61, hot-water setpoint 48, hot water 43, ionisation 77, fan 3000 and 2700, gas
signal 180.0 (03.15), PWM 50 % if `77` or 78 % if `74`.

## W8: writes of the WTC-A with the answer the program waits for, on the simulated bus only

Same installation and start values as W4 (WTC-A 03.06, set A). After each `50 01` the simulator now sends `03 ff 50 02 01 00 53` as the
automat ([record](../../../evidence/vendor-tool-write-acknowledge-2026-12-24.md)). Question: does the `b` build go on, and does it then send what the
code of 5.5.19 says: the changed EEPROM bytes in ascending order, the check byte `0x3c`, then the RAM copies (address + `0x69`)
with the copy of the check byte, no read-back. Expected:

| Step | Change, then Write | EEPROM | then `3c` | then RAM |
|---|---|---|---|---|
| 61 | P34 5 to 7 | `19` e5 to e7 | `6b` | `82` = e7, `a5` = 6b |
| 62 | P13 4 to 5 | `3b` 44 to 45 | `6a` | `a4` = 45, `a5` = 6a |
| 63 | P39 -0.3 to 0.4 | `25` fd to 04 | `ff` | `8e` = 04, `a5` = ff |
| 64 | all three back, one Write | `19` e7 to e5, `25` 04 to fd, `3b` 45 to 44 | `c8` | `82` = e5, `8e` = fd, `a4` = 44, `a5` = c8 |

First step in full: `ff 03 50 01 04 77 02 19 e7`, `ff 03 50 01 04 b7 02 3c 6b`, `ff 03 50 01 07 f3 01 82 e7 01 a5 6b`. Each telegram once;
`17` to `3c` and its copy back to set A after step 64. If step 61 still ends in a transfer error, stop. Nothing here says that a real
boiler accepts these telegrams.
