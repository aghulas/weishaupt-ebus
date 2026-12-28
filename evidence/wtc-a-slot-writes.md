# Settings of a WTC-A written through the display slots (`50 04`)

**Status: incomplete.** The write is recorded by one owner. Whether the automat renews the check byte of its stored settings
was not read. The two messages below stay on a trial branch until it is.

| Message | Parameter | Slot | EEPROM | Request |
|---|---|---|---|---|
| `ga315/PumpSpeedMin` | P42 | `2a` | `0x20` | read `08 50 03 01 2a`, write `03 50 04 02 2a <value>` |
| `ga315/PumpSpeedMax` | P43 | `2b` | `0x21` | read `08 50 03 01 2b`; the write (`03 50 04 02 2b <value>`) is not offered: the check byte was not read after one |

## Established

- **The slots read P42 and P43.** WTC 25-A, software 03.15: [second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md),
  section 6. In the answer the value is the second byte.
- **`50 04` was taken** on that installation, sent from `31` to the master address `03`: the owner read P42 and P43 back on
  the slot and in the EEPROM at `0x20` and `0x21`. This is the owner's report; the raw answers were not given.
- **A change of P42 at the panel reaches the working copy** (RAM `0x89`) on another 03.15:
  [wtc25a-sw0315-pump-and-load.md](wtc25a-sw0315-pump-and-load.md).

## Not established

- The check byte at EEPROM `0x3c` after `50 04`. With P42 from 40 to 41 it must go from `29` to `f2` on the installation where
  the test is agreed (the rule is in [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md), the block of
  the WTC-A in [wtc-a-stored-settings-map.md](wtc-a-stored-settings-map.md)).
- Whether the automat sends a `50 02` afterwards, as the vendor tool waits for.
- Any other software (12.00, 03.06, 02.16), and any other slot.
