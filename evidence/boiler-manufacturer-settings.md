# Manufacturer settings of the WTC-GB automat (S codes): the vendor tool's names against the bus

## What

`bc1` to `bc4` `ManufacturerSettings1` (EEPROM `0x02` to `0x0d`) and `ManufacturerSettings2` (`0x0e` to `0x17`), read
only, automat software 11.04. Together they replace the hypothesis h030 (`ManufacturerSettings`,
[hypotheses.md](../docs/reference/hypotheses.md)), confirmed on the owner's word on 2026-12-24 from readings already on record.

Established: the place, the order and the raw value of each byte. **Not established: units and scales.** The fields are
published raw.

## Requests and answers

Source `31`, `<zz> 50 00`, 2026-12-18 ([record](ebusd-test-session-2026-12-18.md)); the first byte of the answer is the
status byte. The vendor tool sent the same two requests to `08` on 2026-11-19 for its manufacturer tab and got the same
bytes ([record](service-tool-ui-exploration.md)).

| Boiler | Message | Request | Answer |
|---|---|---|---|
| `08` | `ManufacturerSettings1` | `c6 b2 02` | `00 47 32 23 50 64 2c 28 c2 60 78 69 5f` |
| `08` | `ManufacturerSettings2` | `09 a2 0e 02 2d` | `00 1e 14 28 05 05 60 03 01 05 15 a9 17` |
| `18` | `ManufacturerSettings1` | `c6 b2 02` | `00 47 32 23 50 64 2c 28 c2 60 78 69 5f` |
| `18` | `ManufacturerSettings2` | `09 a2 0e 02 2d` | `00 1e 14 28 05 05 60 03 01 05 15 a9 17` |

The hypothesis read the 22 bytes with one request (`32 b2 02 92 0e`). No answer to it is on record, and it would be
longer than any answer a boiler has given here (15 bytes with the status byte). Hence two messages, with the requests that answered.

`a9` (EEPROM `0x18`) is the check byte of the block: the vendor's algorithm over `0x02` to `0x17` gives it. `17`
(EEPROM `0x2d`) is not identified. Both are ignored.

## Names

On 2026-11-19 the developer window of the vendor tool, reading boiler `08`, listed the 23 bytes `0x02` to `0x18` one by one,
each with its symbol and its raw value: 71, 50, 35, 80, 100, 44, 40, 194, 96, 120, 105, 95, 30, 20, 40, 5, 5, 96, 3, 1, 5,
21, 169 ([record](service-tool-ui-exploration.md), "FS-Paras"). They equal the bytes above, in order. The S code of
each symbol comes from the tool's own manufacturer tab ([catalogue](vendor-tool-window-catalogue.toml)).

- **S42.** The symbol is `OPTNOLDW`, "no air pressure switch", and the tool's tab inverts the bit before it shows S42. The field is
  the bit as stored: `NoAirPressureSwitch`, 0 here. The hypothesis named it `AirPressureSwitch`, the wrong way round.
- **Bits 3 and 7** of the first byte have symbols (`OPT_NGIST`, `OPTNOEMERGENCYB`) but are not on the manufacturer tab;
  their meaning is not known.

## Limits

- One set of values: both boilers hold the same bytes, and the names were shown for one of them. No value was
  changed, and no display of a boiler was compared.
- Two boilers of one installation, software 11.04. `bc3` and `bc4` have the same messages by their software, without a reading: hypotheses since 2026-12-25 ([record](confirmed-hypotheses-bus-answers-2026-12-25.md)).
- The manufacturer tab stayed greyed and empty at the access level of that day: its scales are known from the
  tool's code only.
