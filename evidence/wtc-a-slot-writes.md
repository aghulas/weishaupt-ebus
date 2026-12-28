# Settings of a WTC-A written through the display slots (`50 04`)

**Status: reported, not captured.** One owner reports the write of P42 and its read-back, without the raw answers. Whether the
automat renews the check byte of its stored settings was not seen on a real boiler. In the definitions: `proof = "reported"`,
`open = ["check-byte"]`, level `boiler`. The complete sequence of the bridge ran against a simulated automat only.

| Message | Parameter | Slot | EEPROM | Request |
|---|---|---|---|---|
| `ga315/PumpSpeedMin` | P42 | `2a` | `0x20` | read `08 50 03 01 2a`, write `03 50 04 02 2a <value>` |
| `ga315/PumpSpeedMax` | P43 | `2b` | `0x21` | read `08 50 03 01 2b`; the write (`03 50 04 02 2b <value>`) is not offered: read only until a trial of its own; it bounds P42 |

## Established

- **The slots read P42 and P43.** WTC 25-A, software 03.15: [second-installation-ebus2mqtt.md](second-installation-ebus2mqtt.md),
  section 6. In the answer the value is the second byte.
- **The two boiler parameters are at EEPROM `0x20` and `0x21`**, same record.
- **A change of P42 at the panel reaches the working copy** (RAM `0x89`) on another 03.15:
  [wtc25a-sw0315-pump-and-load.md](wtc25a-sw0315-pump-and-load.md).

## Reported by the owner, raw answers not given

[Comment of 2026-11-27, 13:34 UTC](https://github.com/aghulas/weishaupt-ebus/issues/1#issuecomment-7219676424), and the comments and tests of
[turbolooser/ebus2mqtt](https://github.com/turbolooser/ebus2mqtt) at `d377209`; all on 2026-11-23, one WTC 25-A, software 03.15.

- **`50 04` was taken**, sent from `31` to the master address `03`: P42 from 60 to 70 at 17:34, P43 from 70 to 80 at 17:46, both
  "confirmed by read-back of slot and EEPROM". Whether and how they were put back is not said.
- **The vendor's network gateway (WCM-COM) uses the same telegram**: `ff 03 50 04 02 1e 28` at 15:00, P30 from 41 to 40.
- The block read at 14:42, before these writes, has the right check byte (`dd`). The owner adds that a room-led control moves P31, a byte of
  this block, several times a day. If those changes go through `50 04`, the automat renews the byte. **Inferred only**: neither the
  telegram of these changes nor the time of the last one before the read is on record.

## What a wrong check byte would do

The installation manual of the WTC 15/25-A (83053005, p. 56) gives fault 51 the cause "data base not valid" and the remedy: configure the
boiler again with P10, then compare the stored parameters. A fault locks the boiler (p. 55). When the automat checks the byte
(at its start, at times, never) is not known; no real block with a wrong byte was ever read. With the old value the old byte fits
again, by the rule of the byte.

## Not established

- The check byte at EEPROM `0x3c` after `50 04`. With P42 from 40 to 41 it must go from `29` to `f2` on the installation where
  the test is agreed (the rule is in [bc-parameter-block-check-byte.md](bc-parameter-block-check-byte.md), the block of
  the WTC-A in [wtc-a-stored-settings-map.md](wtc-a-stored-settings-map.md)).
- Whether the automat sends a `50 02` afterwards, as the vendor tool waits for.
- Any other software (12.00, 03.06, 02.16), and any other slot.
