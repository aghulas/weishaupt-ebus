# Room unit 8002 with a Weishaupt heat pump (third party, 2026-10)

Source: a pull request on its author's own fork,
[rouzbeh/ebusd-configuration#1](https://github.com/rouzbeh/ebusd-configuration/pull/1)
(2026-10-30, branch `weishaupt-heatpump`). This project's contact session read it on 2026-12-18 and
compared it with the 3.5.0 files. The author answered our questions on 2027-01-02: see
[the last section](#answer-of-2027-01-02), which corrects some points. Nothing here was read on this project's bus. The author published
the definitions he checked against the display, but no telegrams.

## Equipment

- Room unit `Kromschroeder;W;8002` at `35`.
- A Weishaupt heat pump at `f6` (manufacturer byte `0x00`), model not named.
  john30/ebusd-configuration#461 shows the same 8002 with a WWP L7.
- 26 read-only `50 22` messages. The author stated that each value equals the display, and
  withdrew it on 2027-01-02 for `0x028a`, `0x0181` and mode 20.

## Check bytes

- **All 26 requests carry the check byte of our routine** ([register-crc.md](register-crc.md)).
- **The author reports that a read gave the same answer with the right check byte, with `00` and
  with a wrong byte,** on both the 8002 and the heat pump. This is his statement; no telegrams were
  published.
- **This is a counterpoint to the WTC 25-A**, which did not answer a `50 00` read with a wrong
  byte. The rule may differ by device family.

## Against `35.w.fs1` (3.5.0)

- **Shared:**
  - 13 registers: `0x0112`, `0x0116`, `0x0181`, `0x028a`, the six holiday dates, `0x013d`,
    `0x0b9a` and `0x0b9b`;
  - the seven program-1 day registers `0x1410`–`0x1470`. His reads skip the enabled bit 7.
- **Not in our files:**
  - `0x006d`, presence;
  - `0x06a7`, active room target;
  - `0x06a8`, room temperature;
  - `0x06b1`, DHW target;
  - `0x06bf`, normal setpoint (P112);
  - `0x06c1`, setback setpoint (P113).

  `0x06a7`, `0x06a8` and `0x06b1` are also among the WWP writes to `f1` on
  john30/ebusd-configuration#461.
- **Conflict on `0x028a`:** he reads it as the DHW minimum (P573); our file has the reduced DHW
  setpoint (P133). Open.
- **Mode 20:** he names it "standbyWtc", without evidence. Our `OperatingMode` has no value 20.
- **Coverage:** `35.w.fs1` loads for `W;8002` at `35`. Its room temperature and setpoint
  registers (`0x0005`, `0x0008`, `0x0011`–`0x0013`) probably answer `0x8000` on this unit, so
  3.5.0 covers only the shared registers there. Not verified.

## Presence `0x006d`

This is the third independent source, after the esp-ebus WTC-60 writes and the WCM-COM's ID 109
([wcm-com.md](wcm-com.md)). The polarity is the same: 1 = absent. It is the first source tied to
the physical absence button on the unit. While absent, `0x06a7` drops to the setback setpoint.

Pressing the button puts no write of `0x006d` on the bus (answer of 2027-01-02).

## Answer of 2027-01-02

Source: [the author's comment on the same pull request](https://github.com/rouzbeh/ebusd-configuration/pull/1#issuecomment-8309102357),
which allows its use with credit. All of it is third-party data. Every check byte below agrees with our routine.
Where this section and the ones above differ, this one is right.

**Equipment.** Heat pump WWP L 11 AERS. Scan: `35` = `Kromschroeder;W ;8002;-`, `f6` = `0;;0381;0381`, the same
lines as the WWP L7 of john30/ebusd-configuration#461: a scan does not tell the two apart. The room unit reads 380
in `0x0199` and 2 in `0x019a`: software 380.02, which gives the scan code 8002 as 327.26 gives 2726.

**Absence button.** `0x006d` read at `35` is 0, then 1, then 0 over two presses. No message on the bus carries it:
`grab result all` held twelve different `50 23` messages, all from `30` to `f1`, none with `0x006d`. What changes is
what the unit writes to the heat pump every 30 seconds (times within 3 s; the same pattern on 2026-10-16):

```
15:19:14  30 f1 50 23 09 7c a7 06 b9 00 5d 01 00 00   0x06a7 = 18.5
15:19:14  30 f1 50 23 09 bc b4 06 b9 00 5d 01 00 00   0x06b4 = 18.5
15:19:41  0x006d reads 1
15:19:45  30 f1 50 23 09 44 a7 06 a0 00 5d 01 00 00   0x06a7 = 16.0
15:19:45  30 f1 50 23 09 84 b4 06 a0 00 5d 01 00 00   0x06b4 = 16.0
15:20:29  0x006d reads 0
```

18.5 and 16.0 are the normal and the setback setpoint (`0x06bf`, `0x06c1`).

**Check byte on reads.** The right byte, `00` and a wrong one get the same answer on both devices:

```
35 50 22 03 92 a8 06 -> 02 ca 00    f6 50 22 03 22 41 06 -> 02 78 00
35 50 22 03 00 a8 06 -> 02 ca 00    f6 50 22 03 00 41 06 -> 02 78 00
35 50 22 03 93 a8 06 -> 02 ca 00    f6 50 22 03 23 41 06 -> 02 78 00
```

**Withdrawn: `0x028a`, `0x0181` and mode 20 were not compared with the display.** The name of mode 20
("standbyWtc") and that of `0x028a` (P573, minimum) came from the earlier repository of this project, so neither is
an independent reading. The author has seen only 11 and 12 in `0x0112`, with programs 1 and 2 on the display.
`0x028a` reads 400 = 40.0: the lower limit of the hot-water setting P132 on the display (45 °C, 40 to 65), and also
the factory value of the reduced setpoint P133 of a WCM-FS 2.0. The unit has shown a reduced hot-water status while
`0x06b1` read 450. Open on this unit; its manual speaks against P133 (last section). P132 agrees with `0x06b1`.

**Our `fs1` registers, read one by one** (the 3.5.0 file was not loaded): all 161 reply, 136 with a value. Below
`0x1000`, 27 of 52 do, among them `0x0011`, the same room temperature as `0x06a8`. These 25 return `0x8000`:

```
0002 0004 0005 0008 000c 0012 0013 0023 0028 010e 0110 0111 012b
0141 02be 0587 0973 09b1 0a0c 0a13 0a14 0a1a 0a1d 0b9c 0b9d
```

Heating programs 1 to 3, the hot-water and circulation programs and the summer time dates give a value; only
program 1 was compared with the display. So the expectation above holds for `0x0005`, `0x0008`, `0x0012` and
`0x0013`, not for `0x0011`.

**Writes, tried by the author on this unit: none was taken.** The form of a WCM-COM to `30` for the mode
(`ff 30 50 23 09 ec 12 01 04 00 5d 01 00 00`) and for the presence (`ff 30 50 23 09 70 6d 00 01 00 5d 01 00 00`),
from `ff` and from `31`; the same with the ending `9d 01 00 00`; the presence as a 5-byte `50 23` to `35` from all
25 master addresses; the presence as `09 03` to `35` from `ff`. No unit 8002 that takes a write is on record: the
write lines of `35.w.fs1` are proven on software 2726 only.

## In the definitions

From 5.0.1: five reads of `35.w.fs1`, listed by ebusd only when the unit identifies as software 8002, read only:

| Message | Register | What it rests on |
|---|---|---|
| `HpRoomTemp` | `0x06a8` | answer `ca 00` = 20.2; `0x0011` gives the same temperature |
| `HpRoomSetpointTemp` | `0x06a7` | 18.5, and 16.0 while the absence button is on |
| `HpRoomNormalTemp` | `0x06bf` | P112 on the display, read back after a change on the unit |
| `HpRoomSetbackTemp` | `0x06c1` | P113 on the display, read back after a change on the unit |
| `HpDHWSetpoint` | `0x06b1` | 450, with P132 at 45 °C on the display |

On the other room units `0x06b1` carries the hypothesis `SolarYieldDHWCondition` (register 1713); on `fs1` ebusd lists
it for every software but 8002.

Their names end in "(heat pump)": the unit also has the messages of a WCM-FS, and a client refuses two entities of one name.

`0x06b4` is left out: it follows `0x06a7` in the trace, and nothing tells the two apart. The unit's other messages,
writes included, are those of the WCM-FS. The installation is composed on the bench
(`bench/profiles/heatpump-room-unit-8002.toml`).

## The manual of the remote control (read 2027-01-02)

The manual of the hydraulic unit of the WWP L 7 and L 11 AERS-HE (83279604, p. 29 and 51) connects one remote control
to its eBUS, the WP-FS, so the unit 8002 is taken to be a WP-FS; its type plate was not seen. From the WP-FS manual
(83279704, 1/2013-08), which names no register:

| Parameter | Meaning | Range | Factory value | Here |
|---|---|---|---|---|
| P112 (p. 16) | room setpoint, heating | 16 to 35 °C | 21.5 | `0x06bf` |
| P113 (p. 16) | setback room setpoint, heating | 4 to 21.5 °C | 16 | `0x06c1` |
| P114, P115 (p. 16) | the same two for cooling | 18 to 28, 24 to 40 °C | 24, 28 | register not known |
| P132 (p. 17) | hot-water setpoint | 40 to 65 °C | 45 | `0x06b1` |

- **P112 to P115 act only with room influence on the unit's sensor** (P315 = WP-FS, p. 21).
- **There is no P133 and no reduced hot-water setpoint.** The reduced hot-water status (p. 12) means that the electric
  heater of the tank is locked. So that status does not support reading `0x028a` as P133 on this unit. 40.0 is the lower
  limit of P132: the author's first reading, a hot-water minimum, fits better. `0x0181`, which the author read as the
  maximum, would then hold 65.0; its value was not given.
- **P134 is another setting** here (pump of heating circuit 1) than on a WCM-FS.
- **The fault codes (p. 33 to 35) are a list of their own**, 03 to 200: the labels of the WCM codes do not apply to
  `0x0b9b` of this unit.

The vendor's Modbus TCP table for heat pumps (83807304, 1/2025-11, p. 3) covers the WAB, WBB, WSB and WGB series, not the
WWP L, and numbers its data points its own way: nothing in it applies to this unit.
