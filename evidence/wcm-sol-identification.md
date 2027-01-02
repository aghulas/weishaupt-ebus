# wcmsol — the device 42.41 at `15` and `f6`: a WCM-SOL, not a system manager

## What

`15.w.wcmsol.SW4241` (fork, `src/wolf/15.w.wcmsol.SW4241.tsp`), circuit `wcmsol`: a file for the Kromschröder device that answers the
scan at `15` with software 4241. It holds one received message, `Boiler1Status`. Before it, ebusd loaded the file of the system manager
WCM-KA (`15.w.ka`, no software condition) for this device, with settings that are not its own and their write lines.

## How it was established

**Source.** One installation, an oil boiler `0510/5101`: ebusd log of 2025-01-12 (FHEM topic 61017,
[msg1330261](https://forum.fhem.de/index.php/topic,61017.msg1330261.html)), quoted in
[third-party-forum-and-repositories.md](third-party-forum-and-repositories.md), sections 1 and 8. Third-party data.

**ebusd takes the manager's file.** The scan gives `Kromschroeder;W ;4241;5100` at `15` and at `f6`, and the log says `for ID "w", SW4241, HW5100`
at `f6`. `w` is also the ID of a WCM-KA, so `15.w.ka` matches at `15`. This answers what the archive of the plan left open on 2026-12-18.

**The device is a WCM-SOL: inferred, not proven.** The log prints ebusd's text, not the raw `07 04` answer, so its type byte (`04` for a
WCM-SOL in the vendor's tool, `01` for a WCM-KA) is not on record.

| Clue | Source |
|---|---|
| A WCM-COM reports a WCM-SOL as software 342. The same step stands between scan and version elsewhere: 27.xx is 327, 72.03 is 372, 66.xx is 266 | [`sebastianrak/ha-weishaupt-wcm-com`](https://github.com/sebastianrak/ha-weishaupt-wcm-com); [room-unit-or-module.md](room-unit-or-module.md), [wcm-com.md](wcm-com.md) |
| `f1` broadcasts registers 118, 120, 756 and 5006 (`09 03`), all on the solar form of the vendor's tool. A real WCM-KA answers "no value" (`00 80`) for 756 and 5006 | the log; [register survey](register-survey/README.md) |
| The poster states solar thermal and a WCM-COM | the thread |
| A WCM-KA and a WCM-SOL are never installed together; both use `10` / `15` and `f1` / `f6` | manual 83277604 p. 9; gateway manual 83272304 p. 7 |

On the simulator the tool calls this very identification a WCM-SOL with the type byte `04` and a "KA 4241" with `01`: the byte alone decides ([record](wcm-sol-window-simulated-2026-12-31.md)).

The file does not depend on the name: software 4241 is that of no WCM-KA on record (66.18).

**`Boiler1Status`.** `03` → `10` `50 0a`, twice in the log: `0d 01 00 00 50 00 52 ff 60 00 fc 80 fd 08`. Read as the status of a boiler:
phase 0, flame and valves off, load 0 %, flow 41.0 °C, outside -4.0 °C. The status `f1` broadcasts in the same log has the same outside
bytes and phase. No panel value stands beside it; the layout is that of [bc1-boiler-status.md](bc1-boiler-status.md).

## The broadcasts of `f1`

| Telegram data | Register | Value | Meaning on the solar form |
|---|---|---|---|
| `76 00 90 01` | 118 | 40.0 °C | buffer top, B10 |
| `78 00 91 01` | 120 | 40.1 °C | buffer bottom, B11 |
| `f4 02 00 00` | 756 | 0 | acceptance: heating, hot water; none set |
| `8e 13 60 60` | 5006 | `6060` | surplus and overtemperature; none of the four named bits set |
| `2b 13 b1 00` | 4907 | 177 (396 on 2024-10-23) | not on the form: unknown |

Not defined: no display stands beside them, and other senders broadcast 118 and 120 too.

## What is missing

- The raw `07 04` answer (`hex 15070400`), or register 409, which would read 342.
- Any answer of the device to a read. Reads that `15.w.ka` offered there are gone, right or wrong. From 5.0.0 the file has the 51 registers the solar window of the
  vendor's tool shows, read with `09 02` at `f6`, as hypotheses h661 to h711 at the level `NOT_YET_CONFIRMED`
  ([record](wcm-sol-window-simulated-2026-12-31.md)); no client sees them unless granted that level.
- Other software versions of the WCM-SOL: they still get `15.w.ka`. ebusd does not see the type byte.
- `ka/Status` (in `broadcast`) still decodes the status of `f1` as the manager's: its condition is the manufacturer at `15`.

## Equipment

Third-party installation only. The test installation has a WCM-KA 66.18, whose file does not change.

## Date

Log of 2025-01-12; identified and checked on the bench on 2026-12-31.
