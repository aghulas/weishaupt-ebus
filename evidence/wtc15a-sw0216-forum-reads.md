# WTC-A, software 02.16: the memory map and what a boiler answered

## What

The file `08.w.ga216.SW0216` for a gas boiler automat that answers the scan with `W`, software `0216`, hardware `0101`. Read only.

- `UserSettings`, public: the six end-user settings, EEPROM `0x3d` to `0x43`.
- 44 hypotheses (h579 to h619, h622 to h624) at the level `NOT_YET_CONFIRMED`: live values, counters, fault history, heating-specialist settings, and the
  demand and state of the heating circuits.

From 2013 there are complete telegrams of two more boilers, one of them beside the vendor tool: h586 to h589 and h591 to h600, the measured values, are confirmed by them ([record](wtc15a-sw0216-tool-screen.md)). The rest of this
record is as written on 2026-12-26.

Nothing here was read by this project. The answers are those of a public thread; place and coding are those of the vendor tool.

## Sources

- The FHEM thread on the WTC and ebusd (topic 61017). J0EK3R's boiler, a WTC 15-A, answers `0216` / `0101`: raw answer
  `0a 50 57 0f 00 00 b1 02 16 01 01` in msg803760. A second boiler with this software belongs to misc2000 (WTC 25-A, msg565978).
- The [window catalogue](vendor-tool-window-catalogue.toml) of the vendor tool, table 0002360.
- J0EK3R's public definition files, used to compare addresses and for the requests behind two posted answers. No table of them is copied.

## Which table serves 02.16

The tool holds the tables 0001360 and 0002360 for this automat generation. Three findings give 0002360:

1. The naming rule of the tables ([record](vendor-tool-bus-scan.md)): the software version stands in the name.
2. J0EK3R's definitions, written for this boiler, place the fault counters, the service hours and the counters of the day where table
   0002360 has them (`0xa3`, `0xa7` to `0xe2`, `0xe3` to `0xe6`), and not where 0001360 has them. So do the requests to RAM `0x7c` and XRAM `0x08` to `0x0b`.
3. On a simulated 02.16 the tool asked for the addresses of this table on every tab ([record](wtc-a-user-settings-simulated-2026-12-26.md)).

## Answers on record

The definitions of the thread skip the first byte of an answer; only the `ebusctl hex` line shows it.

| Date | Request (`50 00`) | Answer, as given | Post |
|---|---|---|---|
| 2017-01-24 | `c1 62 3d` | decimal 22, 22, 20, 55, 25, 15, 125, that is `16 16 14 37 19 0f 7d` | msg568602 |
| 2017-01-24 | `09 21 20 11 27 11 2b 01 61` | decimal 85, 229, 14, no value, 212, 111, 64, 70, that is `55 e5 0e`, no value, `d4`, `6f 40`, `46` | msg568602 |
| 2017-01-14 | `a8 32 9c` | `00 05 2e e4 02`, first byte included | msg560991 |
| 2017-01-06 | twelve short reads from EEPROM `0x9b` and `0x9c` | `0b 04 33 e4 06 00 00 00` from `0x9b` on | msg554682 |

The two answers of msg568602 are posted by message name with decoded values. Their requests and the address come from the author's definition files, whose messages have
these names; the post does not quote a request. The check byte supports the first: `7d` is the one of the six bytes before it, as the block `0x3d` to `0x43` has it.

### User settings

The request is the very one of `UserSettings`. The first six bytes in the coding of the tool: flow 22 °C normal and setback, changeover 20 °C with the
top bit 0 (winter operation, in January), hot water 55 °C, room 25 °C and 15 °C. The seventh, `7d`, is the check byte the tool computes for
the six others. On a simulated 02.16 the tool showed and wrote each of the six in this coding ([record](wtc-a-user-settings-simulated-2026-12-26.md)). The same rule gives `e3` and `12` on two blocks of the 03.15 and `18` on one of the 12.00, as recorded there.

The coding of a setting may come from the vendor tool where the device itself answered the request. That is the case here. No panel value stands beside the bytes.

### Status bits

The longer read was taken with the burner on. In the masks of table 0002360: winter operation, heating release, both gas valves, both outputs and the pump on; standby,
hot-water demand, changeover valve and ignition off; ionisation 70. All this goes together, but it confirms no single bit. The byte `0x27`, with the flame, has no value in the post.

### Fault history

The newest entry is number 6 on 2017-01-06 and number 2 on 2017-01-14, at `0x9f`. The last four bytes of entry 6 (`0x9b` to `0x9e`) are plausible as ionisation 11,
4 °C outside, 51 °C hot water and a gas valve signal of 228. The last three read `05 2e e4` on 2017-01-14.
Entry 6 changed while the place went from 6 to 2. In a ring of six filled upwards that takes at least eight new entries in eight days, which nothing confirms.

## What differs from the later WTC-A automats

- Fan speeds are bytes times 60, where 03.15 and 12.00 have 30. The fan signal stands at RAM `0x7c`, the burner load at XRAM `0x09`, the cycle lock at `0x0a`.
- The heating release has mask `0x04` in RAM `0x22`; two more flags belong to combi boilers.
- The fault counters start at `0xa7`, with the codes 68, 37 and 32 and without 39, 38, 30 and 18. The total counters start at `0xee`.
- The fault history stands at `0x63` to `0x9e`, entry 1 first, and the place of the newest entry at `0x9f`.
- Settings: the gas type is one bit (`0x19`, mask `0x80`), P51 a whole byte. P15 has a heat exchanger function, with its time factor P16. P60 to P62 belong to combi boilers.
  P44, P45, P71, P72, A12 and A13 do not exist in this table.

The settings stand at the address of their RAM copy less `0x69`, as on the other automats of the series ([map](wtc-a-stored-settings-map.md)); the user settings above confirm that distance on this one.

## What the file replaces

Until now ebusd loaded the upstream Wolf file `08..hc` for this software. Its lines are no longer offered at `08`: 28 reads with the service `50 22` and
12 writes. They are Wolf registers sent with the check byte `00`, which a Weishaupt automat does not expect ([record](bc-automat-software.md)).
No answer of a 02.16 to any of them is on record. Nor is a refusal.

## Left out

- **Status broadcast** (`50 0a`). Three decoded broadcasts of this software are in the thread (msg566995, msg568578, msg569243), and the layout looks like that of the other WTC-A. No raw telegram was on
  record on 2026-12-26; three are now ([record](wtc15a-sw0216-tool-screen.md)). `KaStatus` of the broadcast file keeps decoding it, as before.
- The sensor at RAM `0x66` and the byte `0x5b`, whose meaning on this generation is uncertain; A1 to A6, A9 and A14; the manufacturer settings (S codes).
- Software 02.15 and 01.40: not claimed.
- The list of fault codes of the WTC-A: it holds from version 3.0 on, and 31, 33, 34 and 35 mean other sensors before ([record](wtc-a-fault-codes.md)). The boiler therefore has a device
  type of its own in the metadata, `gas_boiler_a_early`, which no list by type of boiler names: a client shows the bare number.
- The parameter number of the rating at ignition: the tool's form gives A8 to another parameter of this software.
- Addresses `18`, `38` and `78`: no cascade with this software is on record.

## Not verified

- Any message but `UserSettings` on a boiler with its own request; h579 to h585, h590, h601 to h619 and h622 to h624: open.
