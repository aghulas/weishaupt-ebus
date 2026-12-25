# Summer / winter changeover: "off" is -40.0

## What

Register 278 (`16 01`), `SummerWinterChangeOverTemp` of the room units and heating modules, in tenths of a degree. The settings run from
8.0 to 30.0 °C. With the changeover switched off the device answers **-40.0 °C**, raw `70 fe`. From definitions 4.7.0 the
read lines decode it, and the metadata names it (`off = -40.0`). The write lines keep 8.0 to 30.0: "off" is not written.

## How it was established

- **Two real room units answer it.** WTC-OB 18-B H-O with two room-unit addresses `35` and `75` (scan software 2730) and a heating module `51`,
  third-party data, the bus log of 2026-12-18 its owner attached to
  [`aghulas/weishaupt-ebus#9`](https://github.com/aghulas/weishaupt-ebus/issues/9#issuecomment-7841340530)
  ([log](third-party-logs/wtc-ob-18b-bus-log-2026-12-18.log), addresses and week programs left out). Request of these definitions,
  source `31`, answers without their length byte:

  | Time | Message | Request | Answer |
  |---|---|---|---|
  | 12:20:35 | `fs1/SummerWinterChangeOverTemp` | `35` `25 16 01` | `70 fe` |
  | 12:20:52 | `fs2/SummerWinterChangeOverTemp` | `75` `25 16 01` | `70 fe` |

  The same answers came again at 13:22 and 13:31.
- **The vendor tool's list for this setting** has one value outside 8.0 to 30.0: -40.0
  (`vendor-tool-window-catalogue.toml`, register 278 at a room unit and at circuit 2, `special`).
- **The manual of the system manager** gives the setting "8.0 to 30.0 °C or off" (parameter 118,
  [vendor-codes.md](vendor-codes.md)).
- **Our reads refused it until 4.7.0**: `ERR: argument value out of valid range` in that log, so a circuit set to "off" gave no value at
  all. On `em4` to `em8`, whose read has no range, an unsigned type would have shown 6513.6.

## Definitions

Signed tenths (`SIN`) instead of unsigned: the same number for every setting. Circuits whose setting is written (`fs1` to `fs3`,
`em1` to `em3`): a read-only field from -40 to 30 and a write-only field from 8 to 30, as for
[the frost protection limit](frost-limit-off.md). Read-only circuits (`fs4` to `fs8`, `em4` to `em8`, and the hypothesis of the
remote control WCM-FB): no range.

**Frost protection limit, the same log.** `fs1` and `fs2` answered `0a 00` (+1.0, "off") to `b2 be 02` at 12:20:38 and 12:20:55, refused by the
definitions of that day (3.5.0). The range of 3.9.0 reads it as 1.0.

## Equipment

Third party: WTC-OB 18-B H-O (automat 0520 / 5103), room unit addresses `35` and `75`, module `51`.

## Date

2026-12-18 (log), 2026-12-25 (record).

## Not verified

- No panel reading beside the answers: that these circuits are set to "off" follows from the value, the tool's list and the manual.
- A heating module at "off" has not been read. Its register and setting are the same.
