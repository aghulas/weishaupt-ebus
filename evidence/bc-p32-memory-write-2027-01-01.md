# bc2 — P32 written in the memory of a WTC-GB and put back, 2027-01-01

## What

1. **A WTC-GB 11.04 takes a memory write `50 01` in its EEPROM.** P32 went from 4 to 5 K and back to 4 K, its check byte with it in the same telegram.
2. **It answers each of them with `50 02`, data `00`**, a master telegram of its own to the writer. Seen until now from the simulator only.
3. **The EEPROM is the master, the RAM its copy.** A value written in the RAM alone was gone within 18 s; a value written in the EEPROM alone stood in the RAM within 18 s.
4. **Register 34 (`FlowDifferential`) did not follow**: not during the 23 s the new value stood in the first test, nor during the 5 min 22 s it was read in the second.
5. **The guarded sequence of the bridge wrote it on the same boiler** two hours later, there and back, each time confirmed (`ok`).

One definition follows: `bc1`, `bc2` `SupplySwitchDiff`, P32 by itself, written at the level `boiler` by the guarded sequence of the bridge only. `bc1` rests on the same automat software; the boiler written was `18`. `FlowDifferential` stays read only.

## Equipment

The installation of [bc-p32-register-write-2026-12-28.md](bc-p32-register-write-2026-12-28.md): two WTC-GB 250, automat software 1104. Only `18` (master address `13`) was written. Burners off, no fault, the operator of the installation having ordered the test. ebusd of the fork, no other client of it running.

## The telegrams

From `ff` to `13`, service `50 01`. First data byte: CRC-8, polynomial `0x5C`, over the groups; then groups of area (`01` RAM, `02` EEPROM), address, value. A program that could send these four only.

| Time | Telegram | Meaning | Answer of the boiler |
|---|---|---|---|
| 20:27:07 | `ff 13 50 01 07 7c 01 ad 44 01 e1 c8` | RAM, the values already there | `13 ff 50 02 01 00` |
| 20:31:03 | `ff 13 50 01 07 83 01 ad 45 01 e1 3f` | RAM, 5 K | `13 ff 50 02 01 00` |
| 20:35:09 | `ff 13 50 01 07 8f 02 1d 45 02 51 3f` | EEPROM, 5 K | `13 ff 50 02 01 00` |
| 20:35:33 | `ff 13 50 01 07 70 02 1d 44 02 51 c8` | EEPROM, back to 4 K | `13 ff 50 02 01 00` |
| 20:35:34 | `ff 13 50 01 07 7c 01 ad 44 01 e1 c8` | RAM, back to 4 K | `13 ff 50 02 01 00` |

The check byte `3f` was computed by the rule of [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md); it is the one read on 2026-11-29 after the same change on the boiler display.

## The readings

Value and check byte, `0x1d` `0x51` in the EEPROM and `0xad` `0xe1` in the RAM. The time is the end of a reading of about 4 s.

| Time | EEPROM | RAM | Register 34 |
|---|---|---|---|
| 20:30:57, before the RAM write | `44` `c8` | `44` `c8` | `28 00` |
| 20:31:07 | `44` `c8` | `45` `3f` | `28 00` |
| 20:31:21, nothing sent since | `44` `c8` | `44` `c8` | `28 00` |
| 20:33:30 | `44` `c8` | `44` `c8` | `28 00` |
| 20:35:03, before the EEPROM write | `44` `c8` | `44` `c8` | `28 00` |
| 20:35:13 | `45` `3f` | `44` `c8` | `28 00` |
| 20:35:27, nothing sent since | `45` `3f` | `45` `3f` | `28 00` |
| 20:35:32 | `45` `3f` | `45` `3f` | `28 00` |
| 20:35:41, after the way back | `44` `c8` | `44` `c8` | `28 00` |
| 20:37:46 | `44` `c8` | `44` `c8` | `28 00` |

Each reading took the 55 bytes of both blocks: no other byte changed. One EEPROM reading, at 20:27:25, failed and succeeded 4 s later. The blocks of boiler `08` were the same before and after. No fault was reported; the counter of fault 51 stood at 0 and the fault history had not moved afterwards.

## The second test, by the code of the bridge

The same evening, same boiler, burners off, ordered by the operator. The code of the bridge that writes boiler settings, unchanged, in a temporary program without MQTT; ebusd of the fork loaded with the definition `SupplySwitchDiff` of `18` as its only write line. Each write includes the reading of the block twice before, once just after and once two minutes later, and the watch of the boiler status in between.

| Time | What | Result |
|---|---|---|
| 22:16:06 | both blocks read, error status of the manager | `18` as in the first test, `08` adds up, no error |
| 22:16:07 | `SupplySwitchDiff` read by itself (`a5 02 1d`) | first byte 0, 4 K; register 34: 4.0 |
| 22:16:35 | `ff 13 50 01 07 8f 02 1d 45 02 51 3f` | sent once |
| 22:18:56 | verdict of the bridge, 4 to 5 K | `ok`: 5 K stored, check byte right, no other byte changed, no fault |
| 22:18:56 to 22:21:57, seven readings | `SupplySwitchDiff` by itself, RAM copy, register 34 | 5 K, `45`, 4.0 each time |
| 22:22:27 | `ff 13 50 01 07 70 02 1d 44 02 51 c8` | sent once |
| 22:24:47 | verdict of the bridge, 5 to 4 K | `ok` |
| 22:24:50 | both blocks, error status | the 55 bytes of `18` and of `08` as before, no error |

The answer `50 02` was not looked at in this test: the log level did not show it.

## What follows

- The way in of the vendor tool for its other boilers works on a WTC-GB too, where its own settings page refused to write in the simulator.
- Value and check byte can go in one telegram: no moment with a block that does not add up. The RAM needs no write.
- The answer `00` comes for a RAM write that does not last as well: reading the EEPROM back stays the proof.

## Not verified

- Whether the boiler works with the new value: P32 was not observed in operation, and register 34 did not show it. When register 34 follows is open: not within five minutes with the burner off.
- Any other setting, value, boiler version or a write with a burner on.
- What the automat does with a wrong check byte, and the refusal `01`.
- Two settings in one change: the groups of three no longer fit in one telegram with the check byte (seven bytes after the checksum).
- The number of writes the EEPROM stands: a setting is not a control value.

## Date

2027-01-01.
