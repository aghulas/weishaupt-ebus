# Vendor service tool on the simulator: the hot-water settings of a room unit

**Prepared and run 2026-12-24** ([record](../../../evidence/vendor-tool-dhw-settings-coding-2026-12-24.md)): h434, h423, h427
and h430 shown and written as predicted; the Manufacturer tab stayed empty. The text below is the plan as it was written;
the run corrected it on these points:

- the tab is called "Engineer WW";
- register 2586 is not shown in this window; the connection proof used registers 3, 13 and 2 (77.7, 66.6 and 55.5 °C);
- no window opened from a bus scan shows the three module settings. They are in the window opened from Development, Sim FS,
  EWW ("FS1.0 ?": no), which reads the module at `05` and the room unit at `f6`. That menu is closed by the general rules:
  the owner agreed to it for this session, on the simulator only.

For the session that drives the tool on the PC without eBUS adapter, against
`scripts/toolsim.py`. The rules of [vendor-tool-write-tests.md](vendor-tool-write-tests.md) ("Rules for every batch") apply:
connection proof, never while the tool is open on the real bus, state saved before and restored after, "go" from the
simulator side after every step, stop on any write not listed here. As in
[vendor-tool-settings-session.md](vendor-tool-settings-session.md), one Write press may carry several changed fields.

## What it settles

| Hypothesis | Setting | Register, read at | Real answer on record |
|---|---|---|---|
| h423 | P602, hot-water switching differential | 320 at `52` | `e2 ff` = -3.0 K |
| h427 | P604, maximum charging time | 384 at `52` | `00 00`: minutes or tens of minutes is open |
| h430 | P402, function of input H1 | 2661 at `52` | `00 00` |
| h434 | P607, legionella start time | 65012 at `f5` | `58 00` = 22:00 |
| h030 | boiler manufacturer settings | EEPROM `0x02` to `0x17` of `08` | 22 bytes, see part 2 |

It proves the **coding** in the vendor's software (scale, sign, unit, list). It never proves that a real device takes a write.
**h030** claims raw bytes and their order only, which the tool's developer window already showed for the real boiler `08` on 2026-11-19
([record](../../../evidence/service-tool-ui-exploration.md), "FS-Paras"). Part 2 is a short, read-only try at what is left: the scales of the S
codes. On the real bus the Manufacturer tab stayed empty at this access level, and its Write needs the hardware key.

## Why the tab was missing on 2026-12-23, and what opens it

- The tool chooses the tabs from the configuration byte of the room unit's identification: `08` = with a heating module, `48` = with
  a hot-water module ([vendor-tool-bus-scan.md](../../../evidence/vendor-tool-bus-scan.md)). Our `f5` answers `08`, hence no hot-water tab.
- Here the simulated `f5` answers `48`. This identification is **composed**; no device on record gave it.
- Read in the code of build 5.5.19 (`0x57d063` to `0x57d123`), not seen running: the module address follows from the room unit's
  master address (`f0` gives `4d`, so slave `52`), whatever the module's type. The `05` seen on 2026-12-18 came from a "Sim FS" entry, whose
  master address is not a room unit's and leaves 0 (so slave `05`). Step 1 checks this.

## Preparation (simulator side)

Make the profile and the run folder, from the repository root:

```bash
mkdir -p out/toolsim/dhw && sed 's/0a 50 57 02 00 08 00 27 26/0a 50 57 02 00 48 00 27 26/' bench/profiles/two-wtc-gb-manager-two-em.toml > out/toolsim/dhw/profile.toml
```

Exactly one identification changes, that of `f5`. Start with an empty state file; the two addresses are those of the earlier
sessions and are not written here:

```bash
python3 scripts/toolsim.py out/toolsim/dhw/profile.toml --bind "$SIM_ADDRESS" --allow "$TOOL_PC" --unknown nan --unknown-mem zero --step-port 63155 --log out/toolsim/dhw/toolsim.log --state out/toolsim/dhw/toolsim-state.json
```

At the console: `save`, copy the state to `state-before.json`, then type the seeds. They are test values, not readings. They fill
every field of the tab, because the tool writes values of its own into fields it could not read.

```
set f5 reg 45 100
set f5 reg 257 1
set f5 reg 385 600
set f5 reg 1415 600
set f5 reg 1712 0
set f5 reg 1713 0
set f5 reg 2481 600
set f5 reg 5105 0
set f5 reg 5107 0
set f5 reg 65012 88
set 52 reg 320 0xffe2
set 52 reg 384 120
set 52 reg 1193 450
set 52 reg 2661 1
set f5 reg 2586 0xfea0
```

## Part 1: FS#3 (`f5`), Engineer DHW tab (3 Write presses)

**Step 0, connection proof.** Connect, Busscan, open FS#3, Process values. Go on only if the tool shows **-35.2 °C** and the log
holds, between the markers, the read of register 2586 at `f5`.

**Step 1, Read.** Open Engineer DHW, press Read, no Write. Note the exact text of every field, and open the lists of P604 and P402
without choosing. From the log: the address each register was asked at.

- **No such tab:** note the tabs shown and stop part 1. Do not use the "Sim FS" menu for the writes: its windows talk to other devices.
- **Module registers asked at `05`, not `52`:** no write. Seed `05` with the four `52` lines above, read again and note the display;
  the writes then need a new table.
- **A field empty, or a register the state does not hold:** `set` it, Read again, before any Write.

**Steps 2 to 4.** Choose the four values, one Write, wait for "go", Read, note what the tool shows.

| For | Field | Step 1 shows | Step 2 | Step 3 | Step 4 |
|---|---|---|---|---|---|
| h423 | switching differential | -3.0 K | -4.5 K: `ff 52 09 03 04 40 01 d3 ff` | -10.0 K: `ff 52 09 03 04 40 01 9c ff` | -1.0 K: `ff 52 09 03 04 40 01 f6 ff` |
| h427 | maximum charging time | 120 min | 60 min: `ff 52 09 03 04 80 01 3c 00` | 180 min: `ff 52 09 03 04 80 01 b4 00` | off: `ff 52 09 03 04 80 01 00 00` |
| h430 | function of input H1 | (1) heat source lock | (2) circulation request: `ff 52 09 03 04 65 0a 02 00` | (0) standby with frost protection: `ff 52 09 03 04 65 0a 00 00` | (1) heat source lock: `ff 52 09 03 04 65 0a 01 00` |
| h434 | legionella start time | 22:00 | 08:30: `ff f5 09 03 04 f4 fd 22 00` | 23:45: `ff f5 09 03 04 f4 fd 5f 00` | 00:00: `ff f5 09 03 04 f4 fd 00 00` |

These telegrams are predictions. For P604, if the register counted tens of minutes, step 1 would not show 120 min and 60 min would go out as
`06 00`. If a list lacks an entry, note it and take the nearest one; its telegram is then the result. If P402 is not on this tab,
look for it on Configuration, read only, and report before writing.

## Part 2: boiler 1 (`08`), Manufacturer tab, read only

**Never press Write on this tab** (it stamps the key into the automat). A key or password dialog: Cancel, note its text, part 2 ends.
The check byte `0x18` is left unset on purpose: the simulator computes it.

**Step 5.** Bytes both real boilers answered, then open the tab and Read:

```
set 08 mem 2 0x02 47 32 23 50 64 2c 28 c2 60 78 69 5f 1e 14 28 05 05 60 03 01 05 15
```

If the fields fill, the place is right when they show S12 105 °C, S13 95 °C, S21 5.0 s, S22 10.0 s, S23 8.0 s, S24 3.5 s and S34 5.
If all stay empty, as on the real bus, part 2 ends and h030 stays open.

**Step 6,** only if they filled. Other values, then Read:

```
set 08 mem 2 0x02 38 3e 1b 5b 7b 5a 50 22 5a 6e 62 58 2d 21 39 07 09 4a 06 02 03 1a
```

Expected by the catalogue: S01, S02, S03 and S41 off, S42 off (inverted bit), S43 on; S21 6.2 s, S22 12.3 s, S23 9.1 s, S24 2.7 s; S31 5.7, S32 4.5,
S33 3.3 µA; S34 3; S44 7 s, S45 9 s; S51 5400 rpm; S52 raw 90, S53 raw 80, S55 raw 1; S61 4 %, S62 10 %, S63 6 %, S64 120 rpm; S11 raw 26;
S12 98 °C, S13 88 °C. If the log shows the tab asking RAM from `0x2f`, type the same 22 bytes at `set 08 mem 1 0x2f`.

## Restore

`save`, then:

```bash
python3 scripts/toolsim_statediff.py out/toolsim/dhw/state-before.json out/toolsim/dhw/toolsim-state.json --restore
```

Send the commands it prints, `save`, and compare again without `--restore`: it must print `identical`.

## After the session

- One record under `evidence/`: build of the tool, bytes and screens, both quoted, for each value.
- **h423, h427, h430, h434** can be proposed for promotion if the screen and the telegrams agree. Show the owner this limit: some real
  answers come from grouped reads of the survey, the form already accepted for h424 to h426 and h431.
- **h427** also needs its text settled if the unit differs from minutes.
- **h030:** its raw bytes rest on the record of 2026-11-19; the scales of the S codes stay open unless part 2 showed them.
