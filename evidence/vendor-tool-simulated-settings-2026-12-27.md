# Vendor tool on the simulated bus: manager input H1, boiler sequences, circuit type, adaptation, oil settings (2026-12-27)

## What

How the vendor's service tool (it shows version 381.05) shows and writes:

- the function of the input H1 of the system manager, `ka/InputH1Function` (register 65007), and the boiler sequences,
  `BoilerSequence1First` to `BoilerSequence2Second` (64970, 64971, 64980, 64981);
- the heating circuit type, `HeatingCircuitType` of a room unit (2419);
- the adaptation of the heating curve (277) on a remote control that has a module;
- twelve stored settings of a WTC-OB.

## How it was established

- **Closed loop, no real device.** The tool ran on a PC without an eBUS adapter against `scripts/toolsim.py`. Every byte it
  read was set by us, and every write was acknowledged by the simulator. This shows the tool's lists and telegrams. It does
  not show that a device takes a write, nor that one ever answers these values.
- The marker value set for the outside temperature, -35.3 °C, was on the screen before part A. Before part B the tool read
  the second marker, -35.4 °C, from the simulator (log); what the screen showed was not noted.
- **Bytes** are from the simulator's log, split by step markers; **screens** are the operator's reading. Log, commands and
  state files stay outside the repository.
- The simulated devices: a WCM-KA (66.18), a room unit 27.26 at `f5`, a remote control WCM-FB 26.34 at `75` with a module
  32.34 at `51`, a WTC-OB (04.10). At the end of parts A and B the state of the simulator was the one at the start.
- Requests are written as source, target, service, data; a register number stands low byte first.

## Input H1 of the system manager, register 65007 at `15` (parameter 524)

Request `ff 15 0902 03 ef fd 02`, one Read per value.

| Step | Bytes | Shown (our words) | Field of the special level (525) |
|---|---|---|---|
| 91 | `00 00` | heating release | dashes, greyed |
| 92 | `01 00` | hot-water release | dashes, greyed |
| 93 | `02 00` | standby of the boilers | dashes, greyed |
| 96 | `03 00` | standby of the system | dashes, greyed |
| 94 | `04 00` | special level | dashes, enabled |
| 95 | `05 00` | **lock of the boilers** | dashes, greyed |

The list has exactly these six entries in the order of their numbers. The tool's form as read earlier had five; this session
adds the sixth. The manual of the WCM-KA 3.0 has the same six choices (83258404 p. 75): with the last one, a closed contact
locks every boiler, frost protection stays, and the manager shows 149.

**Definition**: `BoilerLock` = 5. The numbers 0 to 4 are unchanged. The input was read only then; it is written since the third session of write tests ([record](write-tests-3-2026-12-27.md)), with the six entries.

## Boiler sequences (parameters 533 and 534)

0 is boiler A, 1 is boiler B. `f0 00` (240) is shown as dashes: an empty position. The list of position 1 has the three
entries A, B and dashes.

| Step | Change | Telegrams, in this order |
|---|---|---|
| 97 | sequence 1 from A B to B A | `ff 15 0903 04 ca fd 01 00`, `ff 15 0903 04 cb fd 00 00` |
| 98 | sequence 2 from B A to A B | `ff 15 0903 04 d4 fd 00 00`, `ff 15 0903 04 d5 fd 01 00` |
| 99 | both back in one Write | `ff 15 0903 04 ca fd 00 00`, `04 cb fd 01 00`, `04 d4 fd 01 00`, `04 d5 fd 00 00` |

- The positions are written one after the other, 0.06 to 0.16 s apart. Between the two telegrams both positions hold the
  same boiler (step 97: B B).
- Changing position 1 on the screen does not change position 2, and the tool gives no message.
- After each Write the Read showed the chosen order.

## Heating circuit type, register 2419 at `f5`

The list, by number: 0 and 1 underfloor heating (the same text twice), 2 radiator 60, 3 radiator 75, 4 convector,
5 universal. The definitions call 3 `Radiator70`, as the manual does. The value list of the tool's form, recorded earlier
([vendor-tool-window-catalogue.toml](vendor-tool-window-catalogue.toml)), and the manual (83277504 p. 48) tell 0 and 1 apart:
heating up a floor base, and floor heating. This screen does not. The names of the definitions follow the manual and stay.

| Step | Action | Telegrams | Afterwards |
|---|---|---|---|
| 100 | Read | `ff f5 0902 03 73 09 02` → `03 00`; `ff f5 0902 03 28 00 02` → `ee 02` | type 3, minimum flow 8.0, maximum flow 75.0 °C |
| 101 | type 1 chosen, one Write | `ff f5 0903 04 73 09 01 00`, then `ff f5 0903 04 28 00 f4 01` | type 1, maximum flow 50.0 °C |
| 103 | type 3 chosen, 75.0 typed by hand, one Write | `ff f5 0903 04 73 09 03 00`, then `ff f5 0903 04 28 00 ee 02` | as in step 100 |

- **Choosing a floor type lowers the maximum flow temperature (register 40) to 50.0 °C** on the screen, before Write and
  without a message. Write then sends both registers.
- Step 114, no Write, a Read before each choice: 0 and 1 lower it, 2, 4 and 5 leave 75.0. The minimum never moved.
- **Going back to a radiator type does not raise it**: it stayed at 50.0 (steps 103 and 104).
- The type 0 was chosen on the screen only, never written.

The manual gives the reason (83277504 p. 48): the type limits the range of the maximum flow temperature, to 50 °C for the two
floor types, 75 °C for the radiators, 80 °C for convectors, 82 °C for universal, and brings factory settings of its own.

**On real units** the type had only been read when this session took place. On the test installation: 2 at `35`, 3 at `75` and `f5`, each with a maximum flow
temperature of 75.0 °C ([survey-reads.md](survey-reads.md), [room-units-reads.md](room-units-reads.md)). On another
installation: 5 (universal) at `35` and 2 at `75`, both with a maximum of 60.0 °C ([report-issue-9.md](report-issue-9.md)).

**Since then, the same evening** ([record](write-tests-3-2026-12-27.md), lines 12 to 14): three real circuits got the type alone, Universal and then their own again. Afterwards the slope of the
heating curve read the factory value of the restored type on all three, and the maximum flow temperature of one had gone from 75.0 to 65.0 °C. So a unit rewrites settings by itself; which of
the two writes did it was not read. No floor type was written: whether a unit then lowers the maximum to 50.0 °C by itself is not known. The definitions write the
type of `fs1`, `fs2` and `fs3` since; its description says to check the slope and the maximum flow temperature after a change.

## Adaptation, register 277, remote control with a module

| Step | Change | Telegrams, in this order |
|---|---|---|
| 111 | off to on | `ff 75 0903 04 15 01 01 00`, `ff 51 0903 04 15 01 01 00` |
| 112 | on to off | `ff 75 0903 04 15 01 00 00`, `ff 51 0903 04 15 01 00 00` |

The tool writes the remote control, then the module of its circuit, and shows the new state after a Read of `75`. A real module
acknowledged a write to it alone and kept its value ([write-tests-2026-12-27.md](write-tests-2026-12-27.md), line 24). That
the unit has to get it first is one possible reason, not tried. On a room unit WCM-FS the tool wrote it to the unit
([vendor-tool-settings-coding-2026-12-23.md](vendor-tool-settings-coding-2026-12-23.md)).

## Settings of a WTC-OB, memory reads at `08`

The tab stayed empty on 2026-12-25; with the software number `04` answered to the tool, it filled its fields. Reads only,
eight sets of bytes. P11, P40, P71, P19 and P13 to P17 are the bytes `0x45` to `0x48` and `0x4c` to `0x50`; P21 `0x53`, P46
`0x59`, P38 `0x5c`, as in [oil-series-vendor-table.md](oil-series-vendor-table.md).

| Parameter | Stored number and what the tool shows (our words) | Manual 83314005, pp. 47 to 49 |
|---|---|---|
| P11 | 0 no, 1 yes (flue gas damper) | without, with |
| P13, P14, P15 | 0 operation signal, 1 fault signal, 2 feed pump before the hydraulic separator, 3 heating pump, 4 hot-water pump, 5 circulation pump switched by the input H2 (the manual: without a room unit, by the hot-water release or by the push at H2 with P17 = 4), 6 circulation pump by the circulation program of the room unit, 7 heating pump controlled by room unit 1 | the same eight; 5 has two triggers, the tool's text names only H2 |
| P16 | 0 heating release, 1 heating reduced / normal, 2 dashes, 3 standby with frost protection; a stored 4 shows an empty field | 0, 1 and 3; no 2 |
| P17 | 0 hot-water release, 1 hot water reduced / normal, 2 heating with the special level, 3 **emergency stop**, 4 circulation pump | the same, but 3 is a **burner lock** |
| P46 | 0 dashes, 1, 2; a stored 3 shows an empty field | dashes: no variable-speed pump; 1 by the output of the boiler; 2 by the flow / return difference |
| P19, P21, P38, P40, P71 | the stored number | texts for P19, P21, P38 and P40 |

No definition changes: the published fields are numbers, and a list would change what they decode to. The proposed lists are
in [major-5.0.0.md](../docs/archive/major-5.0.0.md).

## Not verified

- `BoilerLock` (5), and 0, 1 and 4, on a real manager: the only one read holds 3. It took 2 and gave it back ([record](write-tests-3-2026-12-27.md), line 5).
- 240 in a boiler sequence of a real manager.
- What a manager does while both positions hold the same boiler.
- What a room unit does by itself when its circuit type becomes a floor type or the convector, or is changed at its panel.
- The WTC-OB lists on a real boiler beyond the values its owner read (P11 0, P13 4, P14 1, P15 4, P16 0, P17 0, P46 1;
  [wtc-ob-third-party-reads.md](wtc-ob-third-party-reads.md)). That boiler has software 05.20, the simulated one 04.10.
  P17 = 3 is the one text on which tool and manual differ.

## Date

2026-12-27, 12:53 to 13:33.
