# WTC 15-A, software 03.06: total operating hours

## What

`TotalOperatingHours` of `ga306`: EEPROM `0xeb` to `0xed`, three bytes, low byte first, in hours with the mains on. Read only.

## How it was established

From the two answers to `50 00` `20 b2 e4` in [wtc15a-sw0306-total-counters.md](wtc15a-sw0306-total-counters.md), given by the
owner of the boiler. Counting from zero
after the status byte, bytes 7 to 9 are `0xeb` to `0xed`:

| Date | Bytes | Value |
|---|---|---|
| 2026-10-31, about 09:29 | `0e a3 02` | 172 814 |
| 2026-12-24, 11:59 | `1c a8 02` | 174 108 |
| difference | | **1 294** |

The two reads are 1 298.5 hours apart. The burner ran 301 hours in that time. A counter that follows the clock and not the burner is
the hours with the mains on. The vendor tool names the same place so (symbol `EEA_H_PON`, three bytes at `0xeb`, in the
[window catalogue](vendor-tool-window-catalogue.toml), table 0003362).

## Limits

- 4.5 hours are missing. The boiler may have been off for a while; its owner was not asked.
- No panel value: the counter is on none of the info values on record.
- The message has its own request, `50 00` with twelve bytes from `0xeb`. It was answered on the owner's boiler on 2026-12-25 (below);
  its area and length are those of the answered ones.

## Its own request answered (2026-12-25)

From [`aghulas/weishaupt-ebus#20`](https://github.com/aghulas/weishaupt-ebus/pull/20#issuecomment-8063224266), third-party data from the
owner of the boiler, one-shot reads decoded offline with release 4.6.0, nothing sent from here, no setting changed:

| Time (CET) | Request | Reply |
|---|---|---|
| 11:08:32 | `31 f6 50 00 03 2f b2 eb` | `0d 00 34 a8 02 85 64 d7 03 04 ff ff ff ff` |

Bytes `34 a8 02` at `0xeb` to `0xed` are 174 132 h: 24 counts in about 23 h 09 min after the 174 108 h of 2026-12-24 at 11:59, a counter that
follows the clock. The overlapping bytes give 25 733 burner hours and 263 127 starts, 4 h and 37 starts after the first I43 / I42 reads of the
day before. `InstallerParameters12` and `13` were answered in the same minute
([wtc15a-sw0306-third-party-reads.md](wtc15a-sw0306-third-party-reads.md), section 3e). The limit "no panel value" stands.
