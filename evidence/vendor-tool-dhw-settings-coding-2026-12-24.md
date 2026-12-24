# Vendor service tool on the simulator: hot-water settings of the room unit (2026-12-24)

## What

The coding of four hot-water settings, shown and written by the vendor's service tool (WCM-Diagnose
5.5.19, build `b`) on the simulator: the legionella time of the room unit (register 65012, h434) and
three settings of its hot-water module (320, 384, 2661: h423, h427, h430). The session also tried the
manufacturer tab of the boiler (h030), which stayed empty.

## How it was established

- **Closed loop.** The tool ran on a PC without an eBUS adapter and reached `scripts/toolsim.py`
  over its "Mobile" connection. All bytes were set by us. Nothing here comes from a real device.
- **Proof of connection.** Before each window, its Process values showed the marker values set at
  the console (77.7, 66.6, 55.5 degrees C in the first run; 77.7 and 55.5 in the second; 77.7 in the "EWW" window).
- **Bytes** are from the simulator's log, split by step markers; **screens** are the operator's
  reading. Log, console commands and state stay outside the repository.

## Legionella time, register 65012 at `f5` (field 396, tab "Engineer WW")

Identification at `f5`: type `02`, configuration `48`. The field is a list of 96 entries, 00:00 to
23:45. The value is the rank in that list: quarters of an hour since midnight, low byte first.

| Step | Bytes | Request seen | Screen |
|---|---|---|---|
| read of the set value | `58 00` (88) | read 65012 | 22:00 |
| 08:30 chosen, Write, Read | `22 00` (34) | `ff f5 0903 04 f4 fd 22 00` | 08:30 |
| 23:45 chosen, Write, Read | `5f 00` (95) | `ff f5 0903 04 f4 fd 5f 00` | 23:45 |
| 00:00 chosen, Write, Read | `00 00` (0) | `ff f5 0903 04 f4 fd 00 00` | 00:00 |

One telegram per Write, equal to the prediction written before the session; no other field
changed.

## Other fields of that tab, read only

| Field | Register | Bytes set | Screen |
|---|---|---|---|
| 391 maximum temperature | 385 | 600 | 60.0 degrees C |
| 395 legionella function | 257 | 1 | Monday (list: off, Monday to Sunday, daily) |
| 606 legionella set point | 1415 | 600 | 60.0 degrees C |
| 397 circulation time | 2481 | 600 | 10:30 min |

Circulation time: the list has 158 entries, 1:00 to 20:00 by 15 s, and 600 s is shown as 10:30
here, while the system manager's window shows 10:00 for the same value. The cause was not looked
for; an offset in this list of the tool is possible. It is no reason to change the definition.

## Module settings, registers 320, 384 and 2661 at `05`

Window "EM-WW#2 267.00", opened from the tool's simulation menu (Development, Sim FS, EWW; "FS1.0 ?"
answered no), with the owner's agreement for this window. There the tool reads the module at `05` and the
room unit at `f6`, both simulated. Tab "Engineer WW", section "Extension module". One Write per step,
three fields each, then Read. Each Write sent three telegrams `ff 05 0903 04 <register> <value>`, all
equal to the prediction written before the session; no other field changed.

| Step | 392 switching differential, 320 | 394 charging time, 384 | 332 function of input H1, 2661 |
|---|---|---|---|
| read of the set values | `e2 ff`: -3.0 K | `78 00`: 120 min | `01 00`: (1) heat source lock |
| write 1 | -4.5 K: `d3 ff` | 60 min: `3c 00` | (2) circulation request: `02 00` |
| write 2 | -10.0 K: `9c ff` | 180 min: `b4 00` | (0) standby with frost protection: `00 00` |
| write 3 | -1.0 K: `f6 ff` | off: `00 00` | (1) heat source lock: `01 00` |

After each Write the screen showed the chosen values again.

- **320**: signed tenths of a kelvin.
- **384**: whole minutes, 0 is off; the list has 19 entries, off and 10 to 180 min by 10. This settles
  the question left open in the record of h427 (minutes, or minutes divided by ten).
- **2661**: the list has exactly these three entries, the value is the rank.

The windows opened from a bus scan do not show these settings:

| Identification at `f5` | Window | Result |
|---|---|---|
| type `02`, configuration `48` | room unit with hot-water module | no field for 320, 384, 2661 |
| type `03`, configuration `48` | module alone ("EM-WW#3") | no field for them on any of its six tabs |

In both, the log holds no register read at a module address (`52` or `05`).

The logs of the session hold twelve register writes in all: three for 65012, nine for the module.

## Manufacturer tab of the boiler, `08`, read only

EEPROM bytes `0x02` to `0x18` were set to known values. On Read the tool asked `0x02`-`0x0d`,
`0x0e`-`0x18`, `0x25`, `0x2d` and `0x2e` with service `50 00`, and got them, but every field
stayed blank, without any message. So this session adds nothing on the scales of the S codes.

The empty tab still prints a unit beside each label. They are captions, not decoded values:

| Unit | Codes |
|---|---|
| degrees C | S12, S13 |
| s | S21, S22, S23, S24 |
| microampere | S31, S32, S33 |
| rpm | S51, S64 |
| % | S11, S52, S53, S61, S62, S63 |

## Limits

- A simulated answer proves the tool's coding, not that a device takes a write, nor an address.
- The module window is the one of a hot-water module, at `05`. The messages of h427 and h430 are on the
  heating modules `51` and `52`, those of h423 also on the room units `35`, `75` and `f5`. The tool was
  not seen asking 320 at a room unit: that its copy there has the same meaning rests on its equal value.
- Real answers are on record for 65012 at `35`, `75`, `f5`; for 320 at `35`, `75`, `f5`, `51`, `52`; for
  384 and 2661 at `51` and `52` (sources in each record). None is on record for `fs4`, which the
  records of h423 and h434 also list.
