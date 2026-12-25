# Boiler windows of the vendor tool, read in the code

## What

Batch 12 of the hypotheses (h498 to h530), 2026-12-25. Static reading of the windows WTC-GB, WTC-A (12.00 and 03.xx) and WTC-OB
of the vendor service tool, version 5.5.19, with their symbol tables: which byte a field reads, its scale, sign, range and
texts. Nothing was run and nothing was sent to a bus. The build used on the simulator is a later one, so each place still deserves
a look there. The code shows what the tool asks and how it converts, never what an automat holds: hence the level `NOT_YET_CONFIRMED`.

## New places

| Device | Messages | Place | Records |
|---|---|---|---|
| WTC-A (`ga12`, `ga315`) | `FaultHistoryPointer`, `FaultHistoryEntry1` to `6` | EEPROM `0x13c`; `0x100` to `0x13b`, ten bytes each | h498 to h511 |
| the same | `ManufacturerSettings1`, `2` | EEPROM `0x01` to `0x14` | h512 to h515 |
| WTC-OB (`ob`) | `UserSettings`, `InstallerParametersA` | EEPROM `0xc3` to `0xca`; `0xa1` to `0xaa` | h516, h517 |
| the same | `AutomatInputs`, `AutomatOutputs`, `AutomatPumpOutputs`, `AutomatFanSpeed`, `AutomatSupplySetpoint` | XRAM `0xe1fe`; `0xe31d`, `0xe31e`; `0xe246`; `0xe312`; `0xe462` | h518 to h522 |
| WTC-GB, WTC-A | `AutomatCycleLock` | XRAM `0xf0b3`; `0xf05a` (12.00); `0xff08` (03.xx); asked by the low byte alone, see below | h523 to h525 |
| WTC-GB | `AutomatDHWSetpoint` | RAM `0x6f` | h526 |
| WTC-A | `AutomatIonisationSetpoint`, `AutomatPumpSignal` | RAM `0xed`, `0xdc` (12.00); `0xc4`, `0xb3` (03.xx) | h527 to h530 |

The WTC-OB places come from the symbol table of software 04.xx. It has held for 05.20 at every place read so far; these have not been read.

### Fault history of the WTC-A

Six entries of ten bytes: fault number (0 = empty), operating phase in bits 0 to 6 with the diverter valve in bit 7, load, burner run
time in seconds (255 = longer than 4 min 15 s), flow temperature, flue gas temperature, ionisation signal, outside and hot-water temperature
(signed; the tool shows no value for -60, -50 and -40), gas valve signal. The pointer counts from 1 and names the newest entry; the older ones go
downwards and wrap at 6. The messages follow the order in memory. The published history of the WTC-GB is another layout.

### Points to mind

- **Season byte of the WTC-OB**: 1 is winter, 0 is summer. On the WTC-A and the WTC-GB it is the other way round.
- **Cycle lock**: seconds, high byte first, unlike most words of these automats. Whether it counts down is not known.
- **Manufacturer settings of the WTC-A**: the check byte of the one recorded dump (25-A, 03.15) fits the block.
- A user setpoint of a gas boiler below its setback, or a hot-water setpoint below 30 °C, is shown without a value and stored one step below the limit.

## What the reading says of the open hypotheses

- **h458 to h491**: the places and codes of the 31 counters of the WTC-A and the 53 of the WTC-OB agree in the code. No contradiction.
- **h492, h494** rest on symbol names only: no field of a window shows them.
- **h493**: flow setpoint normal 7 to 90 °C, setback 8 to 89, hot water 30 to 65, then the season: 0 winter, 1 summer.
- **P70 without an interval**: WTC-A stores 9, WTC-OB stores 8; the statistics tab of the WTC-GB takes 0 to 9 as none.

## Left out

- `0xc4` of the WTC-OB and bits 5 and 6 of `0x3f` of the WTC-A are not on a form.
- The ionisation curves of the WTC-A (`0x48` to `0x7a`): of use to the manufacturer only.
- Live values the definitions read by register already: flow, outside, hot water, operating phase, load.
- Service counters named in the symbol tables but shown by no boiler window: resets, shut-offs, build state (the Development windows show them on the WTC-GB).

## Request form of the XRAM bytes (added the same day)

On the simulator the tool asks the WTC-A automats for XRAM by the low byte alone, no page item: `33 58` on 12.00, `33 06` on 03.15. That is the rule traced in
[wtc-ob-xram-reads.md](wtc-ob-xram-reads.md): an address in the default page of the symbol table goes without its page. The requests of h523 to h525 first carried a page
item; they now have the tool's form.
