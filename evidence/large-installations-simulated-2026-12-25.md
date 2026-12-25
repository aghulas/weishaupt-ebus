# Large installations in the vendor's tool, on the simulator

## What

Installations larger than any on record, simulated, to see which devices the vendor's tool finds, how it names them and whether it reads each at its own address. This shows what the tool
does. It does not show that such an installation exists, nor what its devices answer.

## Conditions

WCM-Diagnose, build `b`, against `scripts/toolsim.py`, 2026-12-25. Read only, no write. Each device was given values of its own, so that a mixed-up address would show.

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
