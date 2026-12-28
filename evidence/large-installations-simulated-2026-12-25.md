# Large installations in the vendor's tool, on the simulator

## What

Installations larger than any on record, simulated, to see which devices the vendor's tool finds, how it names them and whether it reads each at its own address. This shows what the tool
does. It does not show that such an installation exists, nor what its devices answer.

## Conditions

WCM-Diagnose, build `b`, against `scripts/toolsim.py`, 2026-12-25. Steps 34 to 37 only read; steps 38 to 44 write one setting each, to the simulator. Each device was given values of its own, so that a mixed-up address would show.

## Five boilers of three kinds, no controller

Boilers at `08`, `18`, `38`, `78` and `f8`; nothing answers at `f6` or `15`. The scan asked all five for their identification and the tool listed and opened all five.

| Address | Title in the tool | Flow set / shown | Outside set / shown | Normal room set / shown |
|---|---|---|---|---|
| `08` | WCM-CPU#A OB 32, 4.1a | 51 / 51 °C | not set / 0 | 24 / 24 °C |
| `18` | WCM-CPU#B WTC 15, 3.1f | 41 / 41 °C | 1 / 1 °C | 21 / 21 °C |
| `38` | WCM-CPU#C OB 32, 4.1a | 52 / 52 °C | not set / 0 | 25 / 25 °C |
| `78` | WCM-CPU-R4#D WTC 45, 12.0a | 42 / 42 °C | 2 / 2 °C | 22 / 22 °C |
| `f8` | WCM-CPU#E WTC 15, 3.1f | 43 / 43 °C | 3 / 3 °C | 23 / 23 °C |

- The tool picks the window and the memory places by the identification of each boiler, not by its address: oil and gas, and two gas generations, are read side by side.
- The fifth boiler, at `f8`, is letter E and is read like the others.
- The user settings were asked at EEPROM `0xc3` (04.10) and `0x3d` (03.15 and 12.00), on every address the same.

## Four WTC-GB, a system manager, eight heating circuits

Boilers at `08`, `18`, `38`, `78` (11.04), manager at `15` / `f6`, direct circuit and modules at `50` to `57`, room units at `35`, `75`, `f5`, `1c`, `3c`, `7c`, `fc`, `24`. From the telegrams
of the simulator's log and the screen.

- **Scan**: the tool asked `f6`, `08`, `18`, `38`, `78`, `f8`, `84`, then the room units `35`, `f5`, `1c`, `3c`, `7c`, `fc`, `24`, then `15`. It did not ask the unit at `75` nor any module.
- **Each room unit from the fourth on is read together with one heating module.** Opening the unit's window reads registers of both:

| Room unit | Address | Module read with it |
|---|---|---|
| #4 | `1c` | `53` |
| #5 | `3c` | `54` |
| #6 | `7c` | `55` |
| #7 | `fc` | `56` |
| #8 | `24` | `57` |

  This is the pairing of `1c.w.fs4` to `24.w.fs8` with `53.w.em4` to `57.w.em8`, until now taken from the address switches of the manuals.
- Registers read for the units #5 to #8: 1, 2, 4, 13, 17, 18, 274 and 2586 at the unit; 12, 15, 82, 86, 87, 645 and 2601 at the module. The unit #4 was read much further, its switching
  programs included; at the module `53`, 399, 1710 and 3103.
- The third and the fourth boiler were read at `38` and `78`: EEPROM from `0x1b`, 58 bytes, and `0x300` to `0x304`.
- **Tree**: the two boilers more are WCM-CPU-R5#C and #D. The units #1 and #2 share one node, `FS#1+2`; the others are `FS#3 EM-HZ#3` to `FS#8 EM-HZ#8`, unit and module in one node, so
  neither `75` nor a module has a node of its own. The manager is `KA`, the cascade `KA-WST`.
- **Shown for the unit #4**, as answered: room set point 14.0, room 28.4, flow set point 16.1, heat demand 45.8, mixed outside 9.2 °C. For #5 and #8 the flow temperature of the module, 20.9 °C.
  Most other registers of #5 to #8 were not seeded and stayed empty.
- **WTC-GB windows**: opening them gives the access violation already known for this software; the Heating specialist tab is filled, Process values and End user stay empty.

## Two WCM-FB and three modules, no boiler, no manager

The remote controls 26.34 at `35` and `75` and the modules 32.34 at `51`, `52` and `f5` of a third party's scan ([third-party-forum-and-repositories.md](third-party-forum-and-repositories.md),
section 1), without its boiler and controller.

- The scan asked the room-unit addresses, here `75` too, and not `51` nor `52`. The tree shows three devices: `FB#1`, `FB#2 EM#2` and `EM#3`.
- `FB#2` is read at `75` and `51`: mixed outside -4.5 °C from the first, flow 33.1 °C from the second.
- **The device that answers at `f5` as a module is shown as `EM#3`** (window title with 3234). **Its window read everything at `52`**, 31 registers, and nothing at `f5` after the scan: flow 34.2 °C is
  the value set at `52`; `f5` had 35.3. A module answering at a room unit's address thus makes the tool look for the circuit's settings at the module's own address.
- Tabs of the three windows: Process values, User, Expert, Heating 1 to 3. No normal room temperature among the user settings; fields 171, 172 and 173 (flow normal, flow setback, frost protection)
  were empty, not seeded.
- Confirmed with two different values: with 9.0 at register 299 of `52` and 9.9 at `f5`, the Expert tab of `EM#3` showed the minimum flow temperature (field 351) as 9.0 °C. The window of `FB#2` showed 8.5 °C,
  the value set at `75`. Field 352, the maximum (register 40), 75.0 °C in both. The fields can be edited; no write was made.

### Writes (steps 38 and 39)

**Step 38, `FB#2`, Expert, field 351, 8.5 to 9.5 °C.** One Write, no dialog; read again 9.5. On the bus, in this order, each with `09 03`:

| Register | At `75` | At `51` | |
|---|---|---|---|
| 265 room sensor correction | -17 to -15 | -15 | not touched on the screen, which showed -1.5 before too |
| 299 minimum flow temperature | 85 to 95 | 95 | the field changed |
| 272 switch-on advance | 3 to 0 | 0 | not touched on the screen, which showed 0 before too |

- **The tool writes each value twice, to the remote control and to its module.** For the older units the settings were seen written at the unit only.
- It also sends every field whose stored value is not one of its own list: the value of the nearest entry replaces it. Behaviour not to copy.
- The tool codes 272 of this unit in minutes (1/15 of the raw value is the entry of the list, so 3 falls on 0), not in quarter hours. The 3 came from the seeds, a value of the older unit.
- The empty lists and dashed fields of the tab were not sent.

**Step 39, `EM#3`, Expert, field 351, 9.0 to 10.0 °C.** One telegram: register 299 at `52`, 90 to 100. Nothing at `f5`, where the module answers the scan. 265 and 272 held 0, entries of the tool's
lists, and were not sent.

**Step 40, `FS#8`, Engineer HC, field 341, 9.5 to 10.5 °C.** The field changed went out first: register 299 at `24`, 95 to 105, and nothing at the module `57`. Then, unasked, 14 more registers at `24`:

- thirteen that held no value: 1711 = 0, 2578 = 0, 443 = 250, 444 = 3, 2204 = 450, 2205 = 4, 2206 = 4, 2207 = 3, 2208 = 550, 2209 = 13, 2210 = 3, 315 = `0xffff`, 2417 = 255;
- 296, from 1 to `0x8000`, "no value".

The tool fills what it could not read with values of its own. They are not readings of a device.

On the screen, before and after: the only visible change besides 341 was field 316, the heating circuit type (register 296), from "Radiator 75 °C" to empty. The fields 442 to 451 showed the tool's values already
before the Write, though the device had answered none of them. Field 383 showed 45 min for the raw value 3: quarter hours on this unit, against minutes on the WCM-FB.

**Step 41, `FS#4`, Engineer HC, field 341, 8.0 to 9.0 °C.** The registers the tool had filled in step 40 were seeded first with the very values it had written there. **One telegram this time**: register 299 at
`1c`, 80 to 90. Nothing at the module `53`. So the other writes of step 40 came from registers without a value, or with one the tool does not take.

Field 316 showed "Radiator 75 °C" here while register 296 held "no value": this field's text is not proof of the register's value, here nor in step 40.

**For anyone who uses this tool on a real installation:** steps 38 and 40 show that changing one setting may rewrite or erase others, without a message. Note every
value of the tab before, and read all of them after.

### Writes on the five mixed boilers (steps 42 to 44)

One field each, the normal room temperature of the End user tab. The Write goes to the master address of the boiler (`f3` for `f8`), service `50 01`.

**Step 42, boiler E (`f8`, 03.15), 23 to 24 °C.** `50 01 04 18 02 41 18`, `50 01 04 13 02 43 ab`, `50 01 07 c3 01 aa 18 01 ac ab`: EEPROM `0x41` and its check byte `0x43`, then the same two in RAM, `0xaa` and
`0xac`. The bytes are those computed beforehand. On the 12.00 the copies in RAM are at `0xd3` and `0xd5` (step 32: 21 to 22 °C, `16` and `b7`, the same three telegrams, at `03`). No other
boiler changed.

**Step 43, boiler C (`38`, oil, 04.10), 25 to 26 °C.** One telegram to `33`: `50 01 06 ce 05 e2 06 f0 1a`, that is `1a` at `0xe2f0` with the area code 6. Nothing went to the EEPROM, and no check byte was sent.
The address is the one read in the code beforehand: the user block of the EEPROM starts at `0xc3`, its copy in XRAM at `0xe2ec`, and the setting is the fifth byte of both (`0xc7`, `0xe2f0`).

The Read that follows takes the EEPROM block at `0xc3` again. The simulator does not copy one to the other, so it still answered `19`. Whether, and when, a real oil boiler copies the value to its EEPROM and
renews the check byte `0xce` is not shown here. The heating-specialist tab does the same with its memory settings ([record](vendor-tool-boiler-writes-simulated-2026-12-28.md)). No other boiler changed.

On the screen the field went back to 25 °C after the Read, with no message: on the simulator the tool gives no sign that the value it reads back is not the one it sent. "Unterschiedliche Firmware" did not
appear on this tab.

**Step 44, boiler D (`78`, 12.00), first try: no write.** After the Read the whole End user tab was greyed, with the right values (normal room 22 °C). The simulator held 19 bytes for this boiler and answered 0 for
the others; in step 32, with 210 bytes, the field of the same software could be edited.

**Second try: no write either.** With the 210 bytes of step 32 at `78`, this boiler's own settings kept, the tool read them all and the tab was still greyed, with no message. So the missing bytes are not the
cause. What still differs from step 32 is the installation: there the boiler was alone at `08`, here it is the fourth of five without a manager. Boiler E (03.15) could be edited in the same installation. Not
explained; the write to a 12.00 is known from step 32 only, at boiler A.
