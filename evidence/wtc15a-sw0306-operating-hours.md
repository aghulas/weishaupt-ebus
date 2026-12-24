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
- The message has its own request, `50 00` with twelve bytes from `0xeb`. That request was not seen answered; its area and length are those of the
  answered ones.
