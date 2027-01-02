# WCM-SOL: the solar window of the vendor's tool on a simulated module

## What

The solar window of the vendor's tool, opened for the first time. It checks the code reading of [vendor-tool-window-catalogue.toml](vendor-tool-window-catalogue.toml) (window
`solar-module`): what the tool sends, where, and how it shows each value. **No real WCM-SOL answered.** That a module has these registers is not shown here, so nothing here is
established; by [../docs/reference/hypotheses.md](../docs/reference/hypotheses.md) a value found this way can only enter hidden: h661 to h711, from 5.0.0. The bench profile
`wtc-ob-5101-w4241-fs-em` reads five of them with made-up answers, to check that ebusd decodes the bits as the window shows them.

## Conditions

WCM-Diagnose, build `b`, against `scripts/toolsim.py`, 2026-12-31. A WTC 25-A 03.15 at `08`; at `15` and `f6` a composed device `50 57 04 00 00 00 42 41 51 00`: software and hardware
of the device in [wcm-sol-identification.md](wcm-sol-identification.md), type byte `04`, the rest zero. Every register held a value of its own, so that the screen names its source.
Two writes, on the simulator only.

## Recognition

| Type byte | Tree | Window |
|---|---|---|
| `04` | "SOL-WST" (heat control), "WCM-SOL" | "WCM-SOL 342.41" |
| `01`, all else equal | "KA-WST", "KA" | "KA 4241": Process values, Expert, DHW, Circulation |

The type byte alone decides; the software `4241` does not. The tool puts a 3 before the software of a WCM-SOL, which agrees with the 342 a WCM-COM reports. One look at the raw `07 04`
answer of a real 42.41 therefore settles what it is.

**Read at `f6`**, with `09 02`, not at `15`: this was inferred. The "KA 4241" window reads at `f6` too, except registers 1 and 14 at `15`.
The heat-control window of the module opened empty and asked for nothing: the simulated installation had no heating circuit.

## Process values, read again about every 7 seconds

| Register | Shown | Scale |
|---|---|---|
| 2601, 2602, 2603, 2604 | collector T1, reference T2, flow T3, return T4 | 0.1 °C, signed (-33.3 seen) |
| 118, 120 | buffer top B10, bottom B11 | 0.1 °C |
| 130 | flow rate (FlowRotor) | 0.01 l/min |
| 475, 1706 | yield, damped yield | 0.001 kW: a power |
| 725 | pump output | 1 % |
| 2 | system setpoint | 0.1 °C |
| 1 | fault number | 1 |
| 65008 | variable output, on at 1 and off at 0 | |

| Register | Bit | Indicator |
|---|---|---|
| 5006 | 1, 2 | surplus heating, overtemperature heating |
| 5006 | 9, 10 | surplus hot water, overtemperature hot water |
| 756 | 2, 3 | acceptance hot water, acceptance heating |

Bits 0 and 3 to 8 of 5006 and bits 0 and 1 of 756 light nothing. The `6060` a real 42.41 broadcast has none of the four bits of 5006 set.

**Operating state, register 753**: 0 stagnation, 1 collector frost protection, 2 controller in manual mode, 3 controller in emergency mode, 4 protection against pump standstill,
5 referencing of the lower working point, 6 referencing of the curve, 7 no solar gain, 8 no yield, 9 solar gain, 10 solar re-cooling, 11 collector protection, 12 special phase of the
DTR, 13 stabilisation, 14 yield, 15 control.

**Fitted sensors, register 16**: the buffer variant follows bit 3 (B10) and bit 4 (B11): none, no text; B10 alone P1; both P2; B11 alone P3. Seen with 7, 15, 31, 63 and 23.

## Settings

Shown rounded, mostly to the whole unit. In the tab "Engineer HC":

| Parameter | Register | Scale | |
|---|---|---|---|
| 521 | 65009 | list | 0 lockout, 1 hot-water pump, 2 circulation pump, 3 feeder pump (the code reading had 801) |
| 821, 822 | 64994, 64995 | 0.1 K | buffer switching difference, buffer boost |
| 823 | 1729 | 0.1 °C | changeover temperature P2/P1 |
| 841, 842 | 1730, 1731 | 0.01 l/min | lowest and highest flow rate |
| 843 | 955 | 0.1 °C, signed | collector frost protection |
| 844 | 2477 | 30 + 15 × raw | antifreeze concentration; the tool takes 30 and 45 % only |
| 845 | 949 | 1 W | switch-off threshold of the DTR |
| 861, 862, 863, 864 | 951, 404, 440, 405 | 0.1 °C or K | DTR: threshold, difference on, setpoint T3 - T2, difference off |
| 881, 882 | 948, 956 | 0.1 °C; 0 off, 1 on | solar surplus, re-cooling |
| 883, 884 | 946, 947 | 0.001 kW | solar priority heating, hot water: a power, which the code reading left open |
| 317, 318, 319, 320 | 961, 1615, 729, 1616 | lists; 319 a number | 961 counts from 1: 1 WA-Sol, 2 WES-C; 1615 and 1616: 0 and 1; 729 number of collectors |

In the tab "A-Parameter": A21 2555, A22 2554, A23 65000, A24 1734, A25 65001, A41 758, A42 1607, A43 1723, A44 1722 (0.1 °C or K, A24 off or on); A49 1608, A50 1609 (%); A61 1727, A62 1728,
A63 4901, A64 4902 and one without a number, 671 (whole numbers). Beside them, greyed: 1708 (%), 1707 and 1709 (0.01 l/min), and 1730 once more, there as 0.1 %.

**No hot-water tab and no configuration tab were shown**, though the code has them (registers 19, 650, 385 and others). What makes them appear is not known.

## Writes

`09 03` at `f6`, one register per telegram: register low byte first, value low byte first. Seen on 841 (6.0 to 6.5, `c2 06 8a 02`) and A43 (86 to 90, `bb 06 84 03`); both read back.

- **One change rewrites others.** The tool sends every field whose value on the screen, rounded, differs from the register: ten more with 841, five more with A43 (A41 112.4 became 112.0).
- **One value out of its range stops the whole tab**: with 844 at 75 % (our mistake) nothing was sent.

## Yield by day and by month

Opening or reading these tabs writes a selector first, then reads the row it chose:

| | Selector | Rows | Date | Hours | Yield | Re-cooling |
|---|---|---|---|---|---|---|
| days | 1640 = 0 to 13 | 14 | 1649 day, 1648 month, 1647 year | 1650 | 1642 kWh, 1641 thousandths | 1646, 1645 |
| months | 1620 = 0 to 23 | 24 | 1628 month, 1627 year | | 1622, 1621 | 1626, 1625 |

The year has two digits: 26 is shown as 2026, 2026 as 2010. A read alone gives the row chosen last, so a definition of these would need the write.

## Not verified

- Any answer of a real WCM-SOL: which of these registers it has, and whether its software changes them.
- What row 0 is, the newest or the oldest.
- The two missing tabs, and the pages of the heat-control window.
