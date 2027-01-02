# WTC 15-A (automat 12.00): raw reads in four states, and the stored settings beside the panel

Third-party data by RobinSkoge, whose reads may be added and credited (2026-12-23), from a [comment](https://github.com/aghulas/weishaupt-ebus/issues/17#issuecomment-8262979405) of 2026-12-31 on
aghulas/weishaupt-ebus#17. Nothing was read or sent by this project. "Counted by the owner" marks what rests on the owner's own count over all passes; their log, published on 2027-01-01, is read further down.

## What

| Message (`ga12`) | Memory | Request | Hypothesis | Result |
|---|---|---|---|---|
| `AutomatChangeoverValve`, bit `08` | RAM `0x28` | `74 01 28` | h048 | confirmed, as the command |
| `AutomatFlueGasTemp` | RAM `0x60` | `3c 01 60` | h053 | confirmed beside I31, twice |
| `InstallerParameters`, `2`, `3`, `8` to `11` | EEPROM `0x17` to `0x3c` | below | | the requests answer; 29 values as on the panel |
| `Status`, byte 3 bit `40` (`BurnerRunning`) | broadcast `50 0a` | | | on with the burner for heating, off with the burner for hot water |
| `AutomatDemandBits`, bit `02` | RAM `0x21` | `7d 01 21` | h045 | confirmed for hot-water demand (log); bits `04` and `08` leave the message |
| `AutomatOutsideTemp` | RAM `0x5f` | `03 01 5f` | h052 | confirmed beside the broadcast (log) |
| `AutomatSupplyTemp` | RAM `0x68` | `34 01 68` | h055 | confirmed beside the broadcast (log) |
| seven other RAM reads | below | below | h044, h046, h047, h049 to h051, h054 | answer, bytes on record; stay hypotheses |

## Equipment

The boiler of [wtc15a-sw1200-third-party-reads.md](wtc15a-sw1200-third-party-reads.md): WTC 15-A, software `1200` (I44 `12.0`), no system manager; room unit WCM-FS at `35`, `2724` in the scan, 327.24 on its display.

## How it was read

2026-12-28 and 29, 209 passes over 15 hours, one output of ebusd's `grab` per pass, read only. The settings: one read each, 2026-12-29, with the field layout of 4.10.0.

## Four states

`Status` whole. For the others the post gives the second byte of the answer; the `00` before it is put back here, as in the answers of the same automat given whole below.

| Message | Request | Heating, burner on | Heating, burner pausing | Hot water, burner on | Just after hot water, burner off |
|---|---|---|---|---|---|
| `Status` | | `01 06 7f 42 20 42 ff 80 00 08 88 05 1f` | `01 00 47 02 00 40 ff 80 00 08 8b 05 1f` | `01 06 7f 92 64 88 ff 60 00 04 bd 05 21` | `01 00 47 92 14 8e ff 6e 00 04 bb 05 21` |
| `AutomatStandby` | `7c 01 20` | `00 74` | `00 50` | `00 70` | `00 30` |
| `AutomatDemandBits` | `7d 01 21` | `00 55` | `00 74` | `00 f6` | `00 54` |
| `AutomatReleaseBits` | `7e 01 22` | `00 85` | `00 85` | `00 95` | `00 95` |
| `AutomatInputs` | `7b 01 27` | `00 fd` | `00 f5` | `00 fd` | `00 f5` |
| `AutomatChangeoverValve` | `74 01 28` | `00 14` | `00 10` | `00 1c` | `00 18` |
| `AutomatOutputs` | `77 01 2b` | `00 63` | `00 40` | `00 e3` | `00 c0` |
| `AutomatIgnition` | `70 01 2c` | `00 40` | `00 01` | `00 40` | `00 01` |
| `AutomatFlueGasTemp` | `3c 01 60` | `00 1d` | `00 1c` | `00 4e` | `00 4a` |
| `AutomatSupplyTemp` | `34 01 68` | `00 22` | `00 1f` | `00 44` | `00 44` |

- **Changeover valve.** Bit `08` is set in both hot-water columns and clear in both heating ones, as on the 03.15 ([record](wtc25a-sw0315-hot-water-cycle-2026-12-27.md)). Counted by the owner: on in all 7 passes with the burner on for
  hot water and just after the burner went off (08:00:32), off again by 08:03:35, never on in heating. I20 of the panel showed `H` in heating and `W` during a hot-water run on 2026-12-31 with the bit on. It is the command; nothing here reports where the valve stands.
- **Flue gas temperature.** Counted by the owner: the read and I31 agreed both times they were compared, 29 °C in heating and 54 °C during hot water. `1d` is 29; the byte of the 54 is not given.
- **Flow temperature.** 34, 31, 68, 68 against 33, 32, 68, 71 in the broadcast of the same pass. Not compared with the panel; the log below settles h055.
- **Hot-water demand.** Bit `02` of `21` is set with the burner on for hot water only, as on the 03.15. The log below settles h045.

## `Status`, byte 3

- **Bit `40`, `BurnerRunning`.** On in heating with the burner on, off in the pause, **off with the flame on for hot water**. Counted by the owner: on in all 90 passes with the burner on for heating, off in all 7 with the burner on for hot water.
  In two passes during a start it was on before the flame (phases 0 and 2). So on the 12.00 too the name is wrong, and "burner on for heating" is not exact either: the bit comes before the flame. The telegram `05 07` of the room
  unit was the same in the heating and pause passes: the bit does not follow that demand.
- **Bit `80`, `Ukn3_8`.** As bit `08` of RAM `0x28` in all four columns.
- **Bit `10`, `Ukn3_5`.** Set at 4 °C outside, clear at 8 °C in the table. Counted by the owner: on at 4 °C or below, off at 5 °C or above in all 209 passes, bit `10` of RAM `0x22` with it. P23, the frost protection, is 5 °C here. It fits; P23 was not changed to
  test it, and the bit stays unnamed. A second value of P23 agrees: on a WTC 15-A with software 03.15 and P23 = 1
  ([record](wtc15a-sw0315-forum-2026-12-22.md)) the bit is clear in a broadcast at 3 °C. One telegram, on another software version.

## The log of the 209 passes

Published by the owner on 2027-01-01 ([comment](https://github.com/aghulas/weishaupt-ebus/issues/17#issuecomment-8281138835), [gist](https://gist.github.com/RobinSkoge/641b23f99edc545bba91fc7dbb0d658a)): each pass has the status broadcast from just before the reads, the reads, and ebusd's `grab`. Times are local. Five reads failed, none of `AutomatDemandBits`.
Counted again here, without the try-out pass at the head of the file.

- **Bit `40` of status byte 3 and bit `01` of RAM `0x21`** agree in 207 passes. The two others (19:22:53, 19:28:25) are a burner stop and a start between the broadcast and the read; the next broadcast agreed. The bit goes off with the flow at 34 to 35 °C and on again at 27 to 29 °C in the runs at setpoint 31: it follows the burner cycle, off in each pause.
  Off in the 7 passes with the burner on for hot water. No vendor symbol for bit `01` is on record and no field is defined for it.
- **Before the flame.** At 18:25:39 (phase 0) and 18:46:12 (phase 2) bit `40` is on with the flame and gas valve bits of byte 2 off. At 18:25:39 bit `01` was read on with the flame bit of RAM `0x27` off. The flame is on with bit `40` off in the 7 hot-water passes only.
- **Bit `10` of byte 3** is bit `10` of RAM `0x22` in all 209 passes: set with the outside temperature byte of `03 01 5f` at 3 or 4, clear from 5 to 8.
- **Phases** in the broadcasts: 0, 2, 6, 8 and 13. Neither 7 nor 9.

Counted on 2027-01-02, the try-out pass included (210 passes), each read against the last broadcast of its own pass:

| Read | Against | Result |
|---|---|---|
| `03 01 5f` | outside temperature, byte 9 | equal in 210 of 210, 3 to 8 °C: `00 08` with 8 |
| `34 01 68` | flow temperature, byte 5 | 208 pairs, 22 to 71 °C: within 1 °C in 181, within 5 in all. The read comes some ten seconds after the broadcast |
| `7d 01 21`, bit `02` | byte 3 bit `80`, hot water | agree in 209 of 210, on in 7. The other one, 08:00:32, is the pass just after the burner went off (`00 54` above): demand off, broadcast still on hot water |
| `7b 01 27`, bit `08`, flame | byte 2, flame | agree in 207 of 210; the others are a start or a stop of the burner |
| `77 01 2b`, bits `01` and `02`, gas valves | byte 2, gas valves | agree in 205 of 209, the two bits always together; the others are starts and stops |
| `70 01 2c`, bit `20`, ignition | | on once, at 18:25:39, in phase 0 before the flame |

- **Still open.** The two gas valves were never seen apart, and the outputs MFA and VA never on, here and on the 03.15 ([record](wtc25a-sw0315-hot-water-cycle-2026-12-27.md)): h049 stays a hypothesis.
  The inputs H1 (always on) and H2 (always off) did not change: h047 stays one too, for its flame bit repeats what the broadcast carries. One pass is not enough for the ignition (h050).
- `07 01 5b` answered `00 b8` and `3a 01 66` `00 7f` in every pass: a raw byte that never moved (h051), and the buffer temperature of a boiler without a buffer (h054). Neither tells a meaning.
- **Bits `04` and `08` of RAM `0x21`**, winter operation and chimney sweep in the vendor tool, were on and off in all 210 passes: no state to compare, so the message leaves them out, as on the 03.15.

## Stored settings

| Message | Request | Answer |
|---|---|---|
| `InstallerParameters` | `ef 92 17` | `00 4e 03 e5 6e 82 54 54 ff 03 28` |
| `InstallerParameters2` | `dd b2 19` | `00 e5 6e 82 54 54 ff 03 28 3c 64 0f ff` |
| `InstallerParameters3` | `54 82 1c` | `00 54 54 ff 03 28 3c 64 0f ff` |
| `InstallerParameters8` | `d8 b2 1c` | `00 54 54 ff 03 28 3c 64 0f ff 02 00 1e` |
| `InstallerParameters9` | `ec b2 28` | `00 50 51 34 0f 8f 19 00 92 20 2b 61 3c` |
| `InstallerParameters10` | `7c 82 34` | `00 32 78 d6 08 2d f0 51 11 d7` |
| `InstallerParameters11` | `a1 02 19` | `00 e5` |

- The seven answers join without a gap, `0x17` to `0x3c`, and agree wherever two read the same byte. The byte at `0x3c`, `d7`, is the check byte that the rule of
  [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md) gives for the 37 bytes before it.
- **29 values as on the panel**, compared by the owner: P11 E, P13 1, P14 1, P15 1, P17 3, P20 0, P21 0, P22 12.5, P23 5, P30 8, P31 78, P32 3, P33 120, P34 5, P35 16.0, P36 33, P37 100, P38 100, P39 0.2, P40 0, P41 3, P42 40, P43 60, P45 60, P50 15,
  P51 -7, P52 30, P70 500 (times 10 h), P72 0.5. P39, P50, P51, P70 and P72 are not at the factory setting.
- **Nine values the panel does not show**, on the bus only: P18 60, P44 4, P53 -15, P71 on, A7 45, A8 84, A9 1, A12 0, A13 24.

## Not verified

- The log carries no panel value: none has its bytes and its time beside it, except as the owner reports them.
- Which valve command a boiler with a charging pump at the output MFA gives on this software.
- Flue gas temperature below 0 °C or without a sensor.
- `inputh1` reads on with nothing connected to H1, P15 being 1: not explained. `inputh2` off fits an open contact (P17 3, a floor heating thermostat that had not tripped).
- One boiler. The circuits `ga12_2` to `ga12_5` send the same requests to another address ([mixed-cascades.md](mixed-cascades.md)).
