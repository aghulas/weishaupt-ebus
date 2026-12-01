# SwitchOnRuntime (`10 01`): the register counts quarter hours

## What

`SwitchOnRuntime`, the lead time of the optimised switch-on, on the three room units (`fs1`,
`fs2`, `fs3`; slaves `35`, `75`, `f5`): register `10 01`, `PBSB 50 22` read (ID `b1 10 01`) and
`50 23` write (CRC-checked), 16-bit value. Until 1.6.0 the field was `UIN` with the unit minute
and the range 0 to 10. From 2.0.0 the field is `UIN` with factor 15 (CSV divisor `-15`), unit
minute, range 0 to 240 in steps of 15: ebusd reads and writes minutes, the register keeps its
raw value (raw 3 reads 45). The read and the write telegram bytes do not change.

## How it was established

1. **The tool and the display agree on 45 min for raw 3.** The vendor service tool shows the
   setting as "Start optimisation, maximum" (383) and 45 min for the raw answer `03 00` on `f5`
   and on `35`, on 2026-11-29 and again as 45 min on 2026-11-19
   ([service-tool-pass-2026-11-29.md](service-tool-pass-2026-11-29.md), table of the single-circuit
   room unit and of the two-circuit unit, "`10 01`").
2. **The range on the display.** The room-unit display gives the same setting (503, "Optim.
   Démarr.", Max) the range "--" or 00:15 to 04:00
   ([on-site-displays-2026-11-29.md](on-site-displays-2026-11-29.md), section 3): 15 min to 4 h,
   that is raw 1 to 16 in quarter hours. The raw 0 of the published range is not on the display
   range; it is kept as published.
3. **The write tests do not contradict it.** On 2026-11-15, from `ff` on `fs1`
   ([settings-writes.md](settings-writes.md)): 120, 60, 30 and 20 (`90 10 01 78 00`,
   `c4 10 01 3c 00`, `40 10 01 1e 00`, `a0 10 01 14 00`) were acknowledged and not taken (read
   back `03 00`); 10 (`dc 10 01 0a 00`) and 5 were taken. With quarter hours the limit is 16 and 20
   exceeds it, as it exceeded the former reading of 10. Values 11 to 19 were not tried, so the
   upper bound 16 rests on the display range, not on a write test. The writes of 4 and 2 (`fs1`,
   2026-11-15; `fs2` and `fs3`, 2026-11-18) and their restore to 3 are unchanged in raw terms.
4. **Fixtures.** The readings of `evidence/fixtures.toml` keep their telegram bytes; the
   decoded value is the raw value times 15 (3 → 45, 2 → 30, 10 → 150 where recorded).

## Display test of the owner

On 2026-11-29 the owner stated in the session that the factor 15 was proved on the display of the
room unit (setting 503, maximum optimisation lead time). He did not give the figures he read: the
values shown and the raw values read on the bus at those moments are **not recorded**, and the
bus holds no trace of the test: the bridge's hourly reads of `SwitchOnRuntime` (21:20 and 21:47
the same evening, `fs1`, `fs2`, `fs3`) all give raw 3, the value of the setting after the test and
before it. This record therefore rests on the vendor service tool (raw 3 shown as 45 min on two
units and two dates) and on the display range 00:15 to 04:00; the owner's statement is added to
them and weighs no more than its stated result.

## Offline check of the write direction (2026-11-29)

No bus, no device. The ebusd of `scripts/check.sh` (v26.1-weishaupt.2, Linux aarch64, run in a
container) loaded the files of the archive `weishaupt-ebusd-config-2.0.0` (1 104 messages), with
source address `ff` and a fake adapter of the workbench's own making: a TCP server that sends SYN,
echoes every byte it receives and never answers. ebusd therefore sent each telegram whole and
gave up waiting for the slave; the bytes it sent are in its log (`send message:`). Command:
`write -c fs1 SwitchOnRuntime <minutes>`, data bytes after the length byte `05`:

| Written (min) | Bytes sent (`QQ ZZ PB SB NN` data) | Raw register | Remark |
|---|---|---|---|
| 45 | `ff 35 50 23 05 d8 10 01 03 00` | 3 | the check byte `d8` and the data are the telegram recorded on 2026-11-15 for the value 3 |
| 30 | `ff 35 50 23 05 84 10 01 02 00` | 2 | the telegram recorded on 2026-11-18 for the value 2 |
| 240 | `ff 35 50 23 05 8c 10 01 10 00` | 16 | not recorded on a device |
| 0 | `ff 35 50 23 05 3c 10 01 00 00` | 0 | not recorded on a device |
| 50 | `ff 35 50 23 05 d8 10 01 03 00` | 3 | not a multiple of 15: sent without error, rounded to the nearest raw (3.33 to 3, 45 min) |
| 3, 7 | `ff 35 50 23 05 3c 10 01 00 00` | 0 | the value of 1.6.0 written to 2.0.0 sets raw 0: rounded (0.2 and 0.47), no error |
| 255 | nothing sent | | `ERR: argument value out of valid range` (above 240) |
| 45 on `fs2`, `fs3` | `ff 75 50 23 05 d8 10 01 03 00`, `ff f5 50 23 05 d8 10 01 03 00` | 3 | same data, the address of the unit |

The check byte is the one the CSV asks ebusd to compute over the register and the value; where the
telegram was recorded on a device (raw 3 and 2) it is the same byte.

Read direction, canned answers injected into the same ebusd (`--inject`, no adapter), request
`50 22` `b1 10 01`: raw 3 reads 45, raw 1 reads 15, raw 16 reads 240, raw 0 reads 0, raw 10 reads
150, on `fs1`, `fs2` and `fs3` alike.

What follows for a client: the range 0 to 240 is enforced by ebusd, the step 15 is not (a value off
the step is rounded to the nearest quarter hour, so a client must check it itself); a client that
still writes raw values, as with 1.6.0, sets a number of minutes below 15 as raw 0.

## Write through the real ebusd (2026-11-30)

On the installation, with definitions 2.0.1 in the bridge (installer route, source `ff`, ebusd 26.1 with the run-time
checksum, the vendor service tool disconnected), one WCM-FS room unit, with the owner present:

- 45 -> 60 minutes: the write was taken and the entity read back 60 (range 0 to 240, step 15);
- 60 -> 45 minutes: restored, read back 45.

Two writes in all. No write reached a boiler controller. The write switches were off again at the end. This settles that
ebusd sends the factor correctly (`-15` in its divisor column) and that the unit takes and returns the value in
minutes, for 45 and 60. It adds no new raw value against a screen: the factor itself still rests on raw 3 = 45 minutes.

## Second and third value against the service tool (2026-12-01)

The operator changed the setting in the vendor service tool on the single-circuit room unit (`f5`), window of the
room unit, tab "Engineer HC", line "383 On Opti Max". The tool offers a list, not a free entry: 15 min, 30 min,
45 min, 1 h, 1 h 15 min, 1 h 30 min, 1 h 45 min, 2 h and further by quarter hours (screenshot of the open list, kept
outside the repository); 15 min is the first entry visible on that screenshot; the operator later chose "0" in the tool (below), so the tool does offer it. The bridge's ebusd
listened; the telegrams are in its log (source `ff`, the tool's own services `09 03` write and `09 02` read):

| Time | Chosen in the tool | Write `ff f5 09 03 04 10 01 ..` | Read back `ff f5 09 02 03 10 01 02` |
|---|---|---|---|
| 09:39:32 | (before) 45 min | | `03 00` |
| 09:40:04 | 1 h 30 min | `06 00`, acknowledged | `06 00` |
| 09:40:22 | 4 h | `10 00`, acknowledged | `10 00` |
| 09:40:56 | 45 min | `03 00`, acknowledged | `03 00` |
| 09:50:14 | 0 | `00 00`, acknowledged | `00 00` (09:50:20) |
| 09:51:03 | 45 min | `03 00`, acknowledged | `03 00` (09:51:07) |

Between the two last lines ebusd read 0 on `fs3` and 45 on `fs1` and `fs2`; after the last one, 45 on the three.
The unit takes and returns raw 0, the published minimum; it stayed under a minute. The times are those of the bridge's log (UTC).

So 90 min is raw 6 and 240 min is raw 16: with 45 min = raw 3, three values give the factor 15, and the unit takes
and returns the upper bound 16. At 09:41:33 ebusd read 45 on the three units (`fs1`, `fs2`, `fs3`). Nothing was
written from ebusd during the test.

With each change the tool also wrote four other registers of the tab with constant filler values (`af 06` `00 00`,
`3b 01` `ff ff`, `28 01` `00 80`, `71 09` `ff 00`), all acknowledged. `3b 01` and `28 01` read afterwards `15 00`
and `01 00`, not the filler; `af 06` and `71 09` read `00 80`, as on 2026-11-29
([service-tool-pass-2026-11-29.md](service-tool-pass-2026-11-29.md)). None of the four took the filler.

## Equipment

Two WCM-FS room units (software 327.26): one for circuits 1 and 2 (`35`, `75`), one for circuit 3
(`f5`); vendor service tool, build 5.5.19b, with the vendor's bus interface (source `ff`); bridge
with ebusd 26.1 listening.

## Date

2026-11-15 (write tests), 2026-11-18 (writes on `fs2`, `fs3`), 2026-11-19 and 2026-11-29 (service
tool), 2026-11-29 (display ranges), 2026-11-30 (write
through the real ebusd), 2026-12-01 (90 min and 4 h in the service tool).

## Not verified

Checked offline above: the encoding of the write for 0, 30, 45, 240 and the refusal of 255, and the
decoding of raw 0, 1, 3, 10 and 16. Still resting on the installation and its owner:

- Raw 0: the installation manual of the room unit (83277504, 3/2012-10, p. 80, P503) gives the possible settings as
  "Arrêt" (off) or 00:15 to 04:00 h, and its screen shows the range "--;00:15 - 04:00". The owner states that 0 and
  "Arrêt" are the same setting (2026-12-01): raw 0 is the start optimisation switched off. This rests on the manual,
  on the unit taking 0 as the only value below 15 min, and on the owner's statement; the room-unit display was not
  photographed while the value was 0, and the effect on a morning start was not observed.
- Raw 5 and 7 to 15 were never read against a screen; the tool's list and the three values above stand for them.
- How the regulation uses the value; only the unit of the register is established.
- The offline check with the fake adapter, which never answers, does not exercise the acknowledgement of a write
  by a unit; the writes of 2026-11-15, 2026-11-18 and 2026-11-30 are the evidence of that.
