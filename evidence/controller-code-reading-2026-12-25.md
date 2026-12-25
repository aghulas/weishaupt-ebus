# Room units, manager, solar module and Development windows of the vendor tool, read in the code

Static reading of the vendor service tool, version 5.5.19, 2026-12-25; nothing was run and nothing was sent to a bus. The build
used on the simulator is a later one: where the two differ, the simulator record stands. The code shows what the tool asks and how it
converts, never what a device answers.

## The tool can write without a user action

If a remote control WCM-FB #1 answered at `35` and a system manager answered at `f6`, a timer of the main window reads register 40 (maximum
flow temperature) at `35` every 120 s. When the answer is 8.0 °C or less, the tool writes back the last good value, or 30.0 °C if it knows none
(`09 03`). The switch for this in its settings file is on by default. A WCM-FS does not trigger it. **On a real installation with a WCM-FB, the
tool is therefore not a pure reader, even when no button is pressed.** Not seen on a bus or on the simulator yet.

## Registers 5105 and 5107

Whole word: 1 is checked, 0 and any other number are clear, `0x8000` is no value and greys the box. Written as 1 or 0.

| Window | 5105, solar use during the legionella function | 5107, circulation during the legionella function |
|---|---|---|
| WCM-FS 2.0 | at the unit | at the unit |
| first WCM-FS | at the unit, software 23 or 27 only | not asked |
| manager | at `15` | at `15` |
| solar module | yes | yes |
| WCM-FB | not asked | not asked |

## Who is asked what

- **Order of the bus scan**: `f6`, `08`, `18`, `38`, `78`, `f8`, `84`, `35`, `75`, `f5`, `1c`, `3c`, `7c`, `fc`, `24`, `15`.
- **Fifth boiler**: after an answer from `f8` the next address is one the scan does not know, and it stops: no room unit is listed. This agrees with
  [larger-cascades.md](larger-cascades.md).
- **Module of a unit**: `75`, `f5`, `1c`, `3c`, `7c`, `fc`, `24` go with `51` to `57`; `35` is its own module. So the window of a module started from the
  simulation menu, which asks `05`, does so by an artefact of that menu.
- **At the module**: 12, 15, 82, 83, 86, 87, 100, 320, 384, 399, 410, 645, 857, 1193, 1257, 2601, 2661, 65019. At the unit: all else, among them 14, 13,
  129, 271, 277, 3105.
- **Manager**: software 66 is read at `15`, an older one at `f6`. 2702, 2624, 64932 and 1415 only from 66.18.
- **WCM-FB**: only its flow temperature is read at the module; a write of the user tab goes to the unit and to its module.
- **Solar module**: identified at `15`, read at `f6`. The daily (1640 to 1650) and monthly yields (1620 to 1628) and the history (2970 to 2979) are read after
  writing a selector: no definition reads them.

## Codings

| Register | Coding | Bears on |
|---|---|---|
| 118, 120, 2624 | tenths of a degree, signed; a sensor counts as fitted above -40.0 | h006, h007 |
| 425, 426 | tenths of a volt and of a milliampere | h008, h009 |
| 2600, 65010, 65008, 2702 | whole word, 1 is on | h010, h011, h012, h013 |
| 83, 86, 87, 82, 100, 2601 | whole word, 1 is on, all else off | h019, h020, h440, h441 |
| 65019 | 0 manual off, 1 manual on, 2 automatic off, 3 automatic on | h021 |
| 12, 1257, 14 | tenths of a degree, signed, -100.0 is no value | h022, h428 |
| 645 | plain number labelled PWM, no unit | h439 |
| 257, 19 on a WCM-FB | asked only at `35`, with hot water; never at `75` | h302, h310 |
| 270 on a WCM-FB | tenths, 2.5 to 40, raw 0 is no value | h306 |
| 384 | two scales: the list index on the first WCM-FS, tenths of it on a WCM-FS 2.0 | h427: minutes hold for the WCM-FS 2.0 only |
| 2481 | 15 s a step less 2; the window shows the entry after the right one | the definition stands |
| 1711, 1713 | carry two status bits each: `0x2` and `0x4`; `0x200` and `0x400` | none |

Programme slots: steps of 15 minutes, `60` is 24:00, a byte above `60` is no time, `00 00` is a real entry from 00:00 to 00:00. An empty slot is written
`ff ff` on a WCM-FB and `80 80` elsewhere; both read as empty everywhere.

No support, and no contradiction, for h421, h422, h429, h432, h433 and h435: these windows do not ask those registers there.

## Development windows

| Window | What it does on the bus |
|---|---|
| Variables | reads memory; opens only at a higher access level, writes only at the highest |
| Test data | reads EEPROM `0x1ee` to `0x1f6` (WTC-GB), `0x7c` to `0x87` (WTC-A); its writes and its four resets ask for no confirmation |
| EEPROM | whole blocks of settings, their second copy, the statistics, free reads; every write goes out without a confirmation |
| CM controller | plays a boiler controller: `05 07`, `50 03`, `50 04`, `50 09`, `50 22`, `50 23` |
| Bus trigger | its handler is empty |
| BCC, BCC analysis | queue on a second connection the program never creates: nothing can reach the bus |
| System time | writes the date and time to `35`, field by field |
| Special access | loads and saves a parameter file, at the highest access level only |
| Manager, WCM-FB, solar | open a saved parameter file; a file dialog comes first |

A window whose symbol table lacks a name reads, and writes, address 0 without a word: never copy an address 0 out of a log.

**Not understood by the simulator**: `50 03`, `50 04`, `50 09` and `05 07` sent to a master, several pairs in one `50 23`, and the whole sequence of the
system time.

The counters at EEPROM `0x1dd`, `0x1e0` and `0x1e3` of the WTC-GB are shown by the EEPROM window and already read by `EventCounters`. What these windows did
on the simulator: [development-windows-simulated-2026-12-25.md](development-windows-simulated-2026-12-25.md).
