# Weishaupt / Kromschröder definitions for ebusd — @VERSION@

eBUS message definitions for Weishaupt WTC condensing boilers and their Kromschröder WCM
controllers, compiled to ebusd CSV: the system manager (WCM-KA, also called cascade manager),
the heating modules (WCM-EM) and the room units (WCM-FS). These devices identify themselves on
the bus as manufacturer `Kromschroeder`. Unofficial: not made or endorsed by Weishaupt or
Kromschröder.

**Clients.** 3.0 renames values a client reads or writes ("Changes" at the end of this notice
says which). The Home Assistant integration [ha-weishaupt](https://github.com/aghulas/ha-weishaupt)
reads 3.x from 2.0.0 on, the MQTT bridge [weishaupt2mqtt](https://github.com/aghulas/weishaupt2mqtt)
from 0.2.0 on; with an earlier integration or bridge, stay on 2.5.1. **3.1 needs ha-weishaupt
2.1.0 and the bridge / add-on Weishaupt2MQTT 0.2.1, or later.** With an older integration or
bridge, stay on 3.0.2: otherwise the "flue gas temperature" of the boiler status (key
`fluegastemp`) disappears and its entity goes unavailable without a replacement, because 3.1
reads that byte as `storagetemp`. On a gas boiler of the WTC-A series whose automat has software
12.00 or 03.15, the boiler status moves from `KaStatus` to `ga12/Status` or `ga315/Status`, in a
device of the new type `gas_boiler_a`, which only those versions know. On an oil boiler WTC-OB,
the status it broadcasts is decoded as `ob/Status` with the meaning of the oil automat (see
"Known limits").
**3.2 renames two values of the oil boiler WTC-OB** (`systempressure` → `waterpressure`,
`SystemPressureMin` → `WaterPressureMin`): use it with the ha-weishaupt and Weishaupt2MQTT
releases that ship 3.2.0, which move the entities; with an older client stay on 3.1.2. With plain
ebusd, scripts that name the former keys or topics are to be changed ("Changes").

**4.10.0 lets a client write one setting of a boiler**, the minimum pump speed (P42) of a gas boiler WTC-A with software 03.15. No client
sees the write unless ebusd grants it the level `boiler`. **It rests on the report of one owner, and one thing was not seen on a real
boiler: whether the boiler renews the check byte of its stored settings. If not, it may lock with fault 51.** Do not write it with ebusd
alone ("A setting of a boiler", under "Write").

**5.0.0 changes names and values**, on the gas boilers WTC-A, the oil boilers WTC-OB, and in two messages between the devices. Update the bridge (2027.1.1) and the integration (2027.1.3) before you install it, and take the CSV files
and the metadata of the same version: the table of old and new names is under "Changes". **It also lets the bridge write stored settings of a
WTC-GB**, off by default: the boiler was not seen working with a changed value. Read "Changes" before you turn this on.

**4.7.0 withdraws reads that 4.5.0 and 4.6.0 had made public**, because no device has answered them at these
addresses. They are hypotheses again, which ebusd hides from a client not granted the level `NOT_YET_CONFIRMED`:
`DHWSwitchDiff` and `LegionellaStartTime` of `fs4`, `ManufacturerSettings1` and `ManufacturerSettings2` of `bc3` and
`bc4`. And a heating module of software 23.xx or 67.xx at `1c` (`fs4`) no longer gets the messages of a room unit, only
the eleven of a module. An entity or script that uses one of them gets no value any more. Nothing else is withdrawn or
renamed, and every write stays ("Changes").

**Checked on one installation:** two Weishaupt WTC-GB 250 condensing boilers in cascade
(automat software 11.04), a WCM-KA 3.0 system manager, two WCM-EM heating modules and two WCM-FS
room units, one of them addressed for heating circuits 1 and 2; three heating circuits. Other
equipment may answer differently. The file of the oil boiler WTC-OB (`08.w.ob.HW5103`, from
2.4.0, read only) rests on third-party data: the reads one owner of a WTC-OB 35-B reported, see
"Known limits". So do the files of the gas boilers of the WTC-A series (`08.w.ga12.SW1200`,
`08.w.ga315.SW0315`, from 3.1.0, `08.w.ga306.SW0306`, from 4.0.0, and `08.w.ga216.SW0216`, from 4.8.0, read only): captures and
reads of other installations.

**Your responsibility.** Reading changes nothing. Writing changes the settings of a gas heating
appliance: do it only if you understand the setting, note its value first, and expect no help
from the manufacturer for an installation changed this way. When in doubt, leave settings to
your heating installer.

<!-- RC-BEGIN -->
## Testing the release candidate

This is a release candidate, @VERSION@: a GitHub pre-release, not the Latest release. The Latest
release stays the previous stable one until the final release of the same number, which follows
when the candidates bring no report that needs a change (a second candidate otherwise). Nothing
updates to a candidate by itself: installing it is a choice, and can be undone.

- **Stock ebusd** (or the Home Assistant ebusd add-on): download the archive of this pre-release
  from its release page,
  `https://github.com/aghulas/ebusd-configuration/releases/tag/weishaupt-@VERSION@`, and point
  `--configpath` at the unpacked folder, as described in "Read with a plain ebusd" and "Read with
  the Home Assistant ebusd add-on" below. Back: point `--configpath` at the folder of the Latest
  release again.
- **Add-on Weishaupt2MQTT and the Home Assistant integration:** no version of them carries this candidate. Theirs,
  2027.1.1 and 2027.1.3, come out with the final 5.0.0. Until then the boiler settings of a WTC-GB cannot be
  written: do not send these writes with ebusd alone.

Reports on a candidate, good or bad, are what decide the final release: see "Report a problem"
(the add-on's GitHub report gathers everything a report needs).
<!-- RC-END -->

## Use

Two ways. In Home Assistant, the MQTT bridge described first below, which needs nothing from this
archive. Anywhere, ebusd with the files of this archive, described after it.

What you need for the second: an eBUS adapter connected to the bus of the WCM controllers, and
ebusd (any 26.1 build both reads and writes the settings here — see "Write"; the fork build only
adds the composite-read distribution). In Home Assistant that is the add-on **eBUSd** (stock) or
**eBUSd (Weishaupt CRC)** (the fork build); either writes these settings.

The files are installed by pointing ebusd at the unpacked folder with `--configpath`. ebusd then
uses these files instead of the definitions it would fetch online: message and entity names
change for an installation that used other definitions before (MQTT topics, automations).

### Home Assistant: the MQTT bridge (recommended)

For Home Assistant the recommended way is the add-on **Weishaupt2MQTT**
([aghulas/weishaupt2mqtt](https://github.com/aghulas/weishaupt2mqtt)): one add-on with ebusd, these
definitions and a bridge that publishes the heating system as JSON on MQTT (`weishaupt/…`) and
takes guarded write commands, off by default. For MQTT alone (your own MQTT sensors, another
tool) you then need **nothing from this archive**: the add-on downloads the definitions itself
when it is built, and no `--configpath`, no `ebusctl` and no copy into an add-on folder is
involved. The same holds with the integration ha-weishaupt from its version 1.5.0 (step 5).

1. An eBUS adapter reachable over the network, and the **Mosquitto broker** add-on with the MQTT
   integration. Stop any ebusd add-on that uses the adapter.
2. In the add-on store, ⋮ → Repositories, add `https://github.com/aghulas/ha-addons#weishaupt`
   (see "Write" below for what that address is) and install **Weishaupt2MQTT**; it is built on your
   machine, which takes several minutes.
3. Set its option `ebus_device` to your adapter (ebusd's form, for example `ens:<address>:9999`)
   and start it.
4. Check: *Settings → Devices & services → MQTT → Configure → Listen to a topic*, `weishaupt/#`.
   `weishaupt/bridge/state` reads `online`, `weishaupt/bridge/info` lists the devices found, and
   one `weishaupt/<device code>/state` per device follows.
5. For entities, the panel and confirmed writes, the integration
   [ha-weishaupt](https://github.com/aghulas/ha-weishaupt), **1.5.0 or later**: *Settings →
   Devices & services → Add integration → Weishaupt → Weishaupt2MQTT (MQTT bridge)*, with the
   base topic `weishaupt`. Earlier versions cannot create their entry with the bridge alone; an
   entry that already exists against an ebusd add-on is switched from its *⋮ → Reconfigure* menu
   (1.4.0 or later). Its README, "With Weishaupt2MQTT (MQTT)", says what differs in that mode.

The bridge's README is the manual: the options, the first start, the topics, how to write a
setting or a program over MQTT, how to undo, and its own limits (read them; take the bridge
0.1.4 or later: in 0.1.3 the clock option stopped all reading and `online` did not follow the
bus). The
bundled definitions are those of the add-on's version, which may be older than this archive:
`weishaupt/bridge/info` gives `definitions_version`. Checked on the same single installation.

The rest of "Use" is the other way: ebusd alone, with these files, for use without Home Assistant
or with ebusd's own MQTT or `ebusctl`.

### Read with a plain ebusd

1. Download `@BASE@.tar.gz` (English comments) or the same name ending in `-fr` (French comments)
   or `-de` (German comments) or `-nl` (Dutch comments) or `-pl` (Polish comments) or `-it` (Italian comments) and `sha256sums-@VERSION@.txt` from the release page, check and unpack (this notice uses
   `@NAME@`, the archive it came in):

   ```sh
   sha256sum -c --ignore-missing sha256sums-@VERSION@.txt    # macOS: shasum -a 256 -c --ignore-missing …
   tar xzf @NAME@.tar.gz
   ```

2. Optional dry check, without a bus: `ebusd -f --checkconfig --configpath=/path/to/@NAME@`
   prints `found messages: @COUNT@ (…)` and no error.

3. Start ebusd on the folder, with a scan so that each device gets its file (the scan asks every
   device for its identification), and keep your other options (adapter, MQTT, and `--address`
   if you set one):

   ```sh
   ebusd --scanconfig --configpath=/path/to/@NAME@ --device=<your adapter> …
   ```

4. Check, once the scan has run (a minute or two):

   ```sh
   ebusctl scan result                 # one line per device: address;manufacturer;ID;software;hardware
   ebusctl info                        # version, signal, then one "address …" line per device
   ebusctl read -c ka OutsideTemp      # a temperature in °C
   ebusctl read -c ka LegionellaStartTime   # a time, e.g. 08:30
   ```

   On the test installation `scan result` lists twelve addresses, for example
   `15;Kromschroeder;W ;6618;-` (system manager) and `08;Kromschroeder;W?;1104;0501` (boiler
   automat; ebusd prints the identification as the devices send it, `W` and a second character
   that differs): nine get a file (`08`, `18`, `15`, `50`, `51`, `52`, `35`, `75`, `f5`), three none
   (`05`, `0c`, `f6`), which is expected. `ERR: element not found` on a read means the file of
   that device was not loaded (see "Device identification" under Known limits).

### Read with the Home Assistant ebusd add-on

The steps are the same for the stock add-on "eBUSd" and for "eBUSd (Weishaupt CRC)" (see
"Write"). The add-on's `/config` is a folder of its own, `/addon_configs/<prefix>_ebusd/` on the
host (the prefix depends on the add-on repository; `ls /addon_configs/` shows it): not the
`/config` folder of Home Assistant.

**A shell inside the add-on**, for the checks below: install the add-on **Advanced SSH & Web
Terminal** (community add-ons), switch its **Protection mode** off on its own Info page, open it,
then `docker ps` shows the ebusd add-on's container (`app_<prefix>_ebusd` on the test
installation); every command below runs as `docker exec <container> <command>` (prefix both with
`sudo` if your user needs it). This is the route used on the test installation. The ebusd add-on's
own documentation also offers a terminal under **Open Web UI**; that page was not opened there.

1. Copy the unpacked folder `@NAME@` into `/addon_configs/<prefix>_ebusd/` (Samba share
   `addon_configs`, the Studio Code Server add-on, or SSH).
2. In the add-on's **Configuration**, **Additional ebusd options (one flag per entry)**, add two
   entries, each in a field of its own, and keep the others (`--mqttjson`, and `--address=…` if
   one is there):

   ```text
   --scanconfig
   --configpath=/config/@NAME@
   ```

3. Dry check, before the restart: `docker exec <container> ebusd -f --checkconfig
   --configpath=/config/@NAME@` prints `found messages: @COUNT@ (…)` and exits; it reads the
   files only and opens no adapter.
4. Restart the add-on and wait for the scan (a minute or two).
5. Check with the `ebusctl` commands of step 4 above, each as `docker exec <container> ebusctl …`,
   with the same expected answers.

Home Assistant integrations reach the add-on's ebusd by its internal host name (`<prefix>-ebusd`,
port 8888) without publishing a port. Publishing 8888 on the add-on's **Network** page opens
ebusd's command port, writes included, to your whole network.

With the MQTT integration file the add-on seeds (`mqtt-hassio.cfg`, `filter-direction = r|u`),
Home Assistant gets read-only entities; writable messages become entities only if you change
that filter (see "Write" below before enabling writes), and from 4.0.0 the installer settings
only if `filter-level` takes `install` too (see "Access levels" under "Write").

### Write

**The ebusd build and the checksum.** Each write telegram carries a checksum over its register and
value. The official `ebusd 26.1` does not compute it yet (john30/ebusd#1825) and sends a
placeholder; the build [@EBUSD@](https://github.com/aghulas/ebusd/releases/tag/@EBUSD@) computes
it. Every setting in the table below is on a non-boiler controller — the system manager (`ka`), the
heating modules (`em1`–`em3`) and the room units (`fs1`–`fs3`) — and these accept the placeholder
and take the value, so a stock `ebusd 26.1` writes them all end to end (established on the system
manager, a room unit and a heating module, sources `ff` and `31`; the boiler automats are never
written). The build stays useful for reads — it distributes the composite reads and
loads message IDs longer than 7 bytes — but it is not required to write the settings here. To run
it anyway (for the composite reads, or by preference):

- **Home Assistant:** in the add-on store, ⋮ → Repositories, add
  `https://github.com/aghulas/ha-addons#weishaupt`. That form is for the add-on store only: in a
  browser it opens the default branch `main`, not this add-on; the page to read is
  `https://github.com/aghulas/ha-addons/tree/weishaupt`. Install **eBUSd (Weishaupt CRC)**; it is
  built on your machine at install (there is no prebuilt image), so the install takes a while.
  If the stock eBUSd runs, stop it (one adapter, one add-on) and set the new one up as above: its
  folder, options and host name are its own, nothing carries over, so copy the definitions and
  enter the options again.
- **Plain ebusd:** the release holds two static executables, `ebusd-aarch64` (64-bit ARM) and
  `ebusd-amd64` (64-bit x86); no other machine is built for (no 32-bit ARM). They have MQTT, no
  TLS, no KNX. Check yours against its `sha256sums.txt`, make it executable (`chmod +x`), and
  start it by its own path with your usual options. Keep it apart from a packaged ebusd (for
  example `/usr/local/bin/ebusd-weishaupt`, with the service pointed at it): an update of the
  package replaces a packaged `ebusd` with the stock build. In Docker, mount it into the official
  image and start it as the entry point: `docker run --entrypoint /ebusd-weishaupt -v
  /path/to/ebusd-amd64:/ebusd-weishaupt:ro … john30/ebusd:v26.1 <your options>`.

**Which ebusd runs.** The first line of `ebusctl info` is the version of the running ebusd: the
build shows `version: ebusd 26.1.p20261120`; a stock 26.1 shows another string (for example
`26.1.26.1`). Which one you started: in Home Assistant, the add-on's Info page names **eBUSd
(Weishaupt CRC)** with a version matching `@EBUSD@`; on a plain install, the executable
you start is the one whose checksum matches the release's `sha256sums.txt`
(`sha256sum /path/to/ebusd`). The Home Assistant integration tells the two builds apart by
itself, without sending anything: the attribute `run_time_checksum` of its write switch reads
`present` with the build and `absent` with a stock ebusd.

**Access levels (from 4.0.0).** The settings the room unit, the heating module and the system
manager show only on their installer level (menu key held 3 s) have their write line at the
ebusd access level `install`: the column *Level* of the table below, 128 write lines, among them
`NormalSupplyTemp` and `SetbackSupplyTemp` of `em2` and `em3`, which are on the user level but bounded by two of these settings, the summer-time dates of `fs1` and `fs3`, and the operating mode of `ka`. ebusd
hides a line with a level from every client not granted it, so without it `ebusctl find -w`
does not list these settings and `ebusctl write` answers `ERR: element not found` and sends
nothing (also `write -h` with the bytes). Reading them needs no level. To write them, start
ebusd with `--accesslevel=install` (plain ebusd, or one more entry in the add-on's **Additional
ebusd options**), or grant `install` to one user in an ACL file (`--aclfile`) and use that user.
Home Assistant discovery (`mqtt-hassio.cfg`) also filters on the level: with
`filter-level = ^$` (the file's default) it announces no line with a level, so to get these
settings as entities change it to `filter-level = ^$|install`, besides `filter-direction`. The
MQTT bridge's add-on (Weishaupt2MQTT) grants its ebusd `install` from 0.6.0 (bridge 0.5.0), the
first version to take definitions 4.x; its installer switch stays the gate.

**How to write.**

- **Before:** read the value and note it (`ebusctl read -f -c ka BlockingTime`). **After:** read it
  again with `-f` (from the device, not ebusd's cache); only that read shows that the value was
  taken. To restore, write the noted value.
- **The command** is `ebusctl write -s ff -c <circuit> <name> <value>`, with the circuit, name
  and range of the table "What can be written" below. `ebusctl find -w -c <circuit>` lists the
  writable names of a circuit, without their range.
- **Source address.** The devices acknowledge a write from any address but take most settings
  only from `ff`, the address of the vendor's service tool, hence `-s ff`. Taken from ebusd's own
  address (no `-s`): the flow limits `SupplyMaxTemp` and `SupplyMinTemp` of `51.w.em2` and
  `52.w.em3` (the column "Source" of the table) and every program slot. A wrong source is
  acknowledged and not taken: only the read-back shows it.
- **Not while the vendor's service tool is connected** to the bus: it uses `ff` too.
- **Program slots** (`ebusctl write -c <circuit> <HCProgram…> "<end>;Enabled;<start>;Enabled"`)
  take four values, end first: the field order of the message is `totime`, `toenabled`,
  `fromtime`, `fromenabled`, times in quarter hours (`06:30`, `18:00`). Written programs: the five
  of `35.w.fs1` and of `f5.w.fs3`, the hot-water and circulation programs of `50.w.em1`.
- **Date and time** (`Broadcast/Datetime`): not given here as a command. Its first field is an
  outside temperature; the clock master replaces it with its own sensor within a minute, but what
  the other controllers do with the value sent meanwhile is not established. The Home Assistant
  integration sends it, with the outside temperature the clock master last sent, at second 00 of
  the minute it carries: a late broadcast sets the installation late until the next one.
- **Settings to treat with care:** `ControlVariation` of the room units, one of `ConstantFlow`
  (constant flow temperature), `Outside` (outside temperature, the factory setting),
  `OutsideAndRoom` (outside and room temperature) and `Room` (room temperature) (while
  `ConstantFlow` was set on site, the heating modules raised their flow setpoint, on one circuit
  to its maximum; with `OutsideAndRoom` or `Room` set and the room above its setpoint, the room
  unit withdrew its heat demand); the holiday years `HolidayStartYear` and `HolidayEndYear` (the
  year on two digits, 0 = no period; range 0 to 99 since 3.9.0, before which no client offered
  them); `OperatingMode` of a room unit: **after `Standby` and back both holiday years are 0**, the period
  is gone (day and month stay), so read the years before, write them again once the unit has left `Standby`, and read them back;
  `HeatingCircuitType` of a room unit: a change **resets the slope and can change the maximum flow temperature** of the circuit, so read `GradientCurve` and `SupplyMaxTemp` before;
  if the type goes back, write them again and read them back, if the new type stays, set values that fit it (each type has its own slope range, and a floor type allows 50 °C at most; ebusd does not check this);
  `InputH1Function` of a room unit: with the contact at H1 closed a change acts within seconds (`StandbyFrostProtection` holds the circuit at frost protection), and on the unit for circuits 1 and 2 it is one setting for both;
  the settings of `15.w.ka`, which act on the whole cascade: with its `OperatingMode` on `HolidaySummer` the room and flow setpoints of
  all three heating circuits read 5.0 °C in the test, and `Standby` was not tried on a manager; the function of an output (`OutputMFA1Function`, `OutputMFA2Function`, `OutputVAFunction`) must match what is connected to it;
  the choices of its `InputH1Function` are those of the WCM-KA 2.0 and 3.0 (`BoilerLock` on the 3.0 only): **on a first WCM-KA do not write it**, by the vendor tool `BoilerStandby` would set the standby of the system there and `SystemStandby` the special level.
- **Write sparingly.** The devices keep their settings over a power cut; how many writes their
  memory bears is not known.
- **A stock ebusd is enough for these writes.** The system manager, the room units and the heating
  modules take a write with a placeholder checksum (established 2026-11-22/23 on `15`, `35` and
  `51`, sources `ff` and `31`), so the build's run-time checksum is not needed for them. The boiler
  automats are never written; whether one would check the checksum is untested, so do not write a
  boiler with a stock ebusd.

The MQTT bridge (see "Home Assistant: the MQTT bridge" above) and the Home Assistant integration
[ha-weishaupt](https://github.com/aghulas/ha-weishaupt) do all this for you (build check, source
address, read-back, a confirmation for the settings that act on the regulation).

### A setting of a boiler (level `boiler`)

Two boilers have settings with a write line: the WTC-A with software 03.15, for one setting, and the WTC-GB, for 30 (from 5.0.0). None is in the table
below.

**WTC-A 03.15:** `PumpSpeedMin` of `ga315` (P42, 20 to 99 %, not above P43). It is not in the table: it was not changed on a boiler by this project. One owner of a WTC 25-A with software 03.15 reports writing it this way and
reading it back on the display slot and in the permanent memory; the raw answers were not given.

The boiler keeps its settings in one block with a check byte. Whether it renews that byte after this write was not seen on a real
boiler. A byte that does not fit may lock the boiler with fault 51 (settings not valid), at once or at its next start: no heating and
no hot water until its settings are entered again.

**Do not write it with ebusd alone.** The bridge Weishaupt2MQTT 0.8.0 (add-on 0.17.0) reads the block and its check byte before and
after, follows the status of the boiler, and blocks further writes when something does not fit. A fault that shows up only after this
check, at the next start of the boiler for example, is not seen. The bridge was tried on a simulated boiler
only. Its option is off by default. ebusd shows and accepts the write line only with `--accesslevel=install;boiler`.

**WTC-GB (`bc1`, `bc2`), from 5.0.0:** this boiler acknowledges the write of a register and does not take it. The write lines go to its
permanent memory instead, the value together with the check byte of its block. ebusd cannot work that byte out: the sender must read the whole block
just before. A wrong byte can lock the boiler with fault 51. **Leave it to the bridge Weishaupt2MQTT 2027.1.1**, option `boiler_writes_enabled`, off by default.
It refuses while the burner is on, and some settings have a bound that depends on another one (P30 stays below P31 by P32 at least).
25 settings were changed and set back on one real boiler with software 11.04; five (P13, P16, P17, A14, A33) on a simulated boiler only.
Not seen: that the boiler works with the new value. Other software versions of the WTC-GB were not tried.

### What can be written

The 186 settings by circuit and message name (the six holiday dates of `fs2` are those of `fs1`,
one period for both, written on `fs1`; their write lines stay in the CSV). *Values*: the range ebusd refuses to leave (`ERR:
argument value out of valid range`, nothing sent), or the value list (an entry
that is not in it is refused too). `none` for `LegionellaStartTime`: a time of day in quarter hours, 00:00 to 23:45, which ebusd does not check. `*`: the range is in the metadata only (the CSV cannot carry it); ebusd does
not refuse a value outside it. Until 3.8.0 the holiday years had no range (`none`); the Home
Assistant integration did not offer these six in its 2.x versions. *Step*: the step of
the setting; ebusd does not refuse a value off the step. *Source*: `ff` = `-s ff`, `31` = ebusd's
own address. *Level*: `install` = written only by an ebusd client granted that access level (see
"Access levels" under "Write"). Generated from `weishaupt-metadata-@VERSION@.json` by `scripts/settings-table.py` of
the workbench.

<!-- SETTINGS-TABLE-BEGIN -->
| Circuits | Message | Values | Step | Unit | Source | Level |
|---|---|---|---|---|---|---|
| ka | `BlockingTime` | 0 to 30 | 1 | min | `ff` | `install` |
| ka | `BoilerSequence1First` | A, B |  |  | `ff` | `install` |
| ka | `BoilerSequence1Second` | A, B |  |  | `ff` | `install` |
| ka | `BoilerSequence2First` | A, B |  |  | `ff` | `install` |
| ka | `BoilerSequence2Second` | A, B |  |  | `ff` | `install` |
| ka | `CalorifierExcessTemp` | 0 to 10 | 0.5 | K | `ff` | `install` |
| ka | `CalorifierSwitchDiff` | 1 to 7 | 0.5 | K | `ff` | `install` |
| ka | `ChangeOverTime` | 0 to 250 | 1 | h | `ff` | `install` |
| ka, fs1, fs3 | `CircWithLegionella` | off, on |  |  | `ff` | `install` |
| ka | `DHWExcessTemp` | 10 to 30 | 0.5 | K | `ff` | `install` |
| ka, fs1, fs3 | `DHWLegionellaDay` | off, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday |  |  | `ff` | `install` |
| ka | `DHWLoadTime` | 0 to 180 | 10 | min | `ff` | `install` |
| ka | `DHWLoadingPriority` | Priority, Parallel |  |  | `ff` | `install` |
| ka | `DHWMaxLoad` | 10 to 100 | 1 | % | `ff` | `install` |
| ka | `DHWMaxTemp` | 8 to 65 | 0.5 | °C | `ff` | `install` |
| ka | `DHWSetbackTemp` | 8 to 80 | 0.5 | °C | `ff` | `install` |
| ka | `DHWSetpoint` | 40 to 60 | 0.5 | °C | `ff` | `install` |
| ka, em2, em3, fs1, fs3 | `DHWSwitchDiff` | -10 to -1 | 0.5 | K | `ff` | `install` |
| ka | `DeCoupleExcessTemp` | 1 to 10 | 0.5 | K | `ff` | `install` |
| ka | `DeCoupleMaxTemp` | 8 to 78 | 0.5 | °C | `ff` | `install` |
| ka | `DeCoupleMinTemp` | 8 to 78 | 0.5 | °C | `ff` | `install` |
| ka | `InputH1Function` | HeatingRelease, DHWRelease, BoilerStandby, SystemStandby, SpecialLevel, BoilerLock |  |  | `ff` | `install` |
| ka | `InputN1Signal` | Voltage2To10, Current4To20 |  |  | `ff` | `install` |
| ka | `LegionellaCirculationTime` | 180 to 1200 | 60 | s | `ff` | `install` |
| ka | `LegionellaSetpoint` | 40 to 80 | 0.5 | °C | `ff` | `install` |
| ka, fs1, fs3 | `LegionellaSolar` | off, on |  |  | `ff` | `install` |
| ka, fs1, fs3 | `LegionellaStartTime` | none |  |  | `ff` | `install` |
| ka | `ModulationDiffTemp` | 5 to 20 | 0.5 | K | `ff` | `install` |
| ka | `ModulationMax` | 30 to 100 | 1 | % | `ff` | `install` |
| ka | `ModulationMin` | 30 to 100 | 1 | % | `ff` | `install` |
| ka | `OperatingMode` | Standby, HolidaySummer, HeatingProgram1 |  |  | `ff` | `install` |
| ka | `OutputMFA1Function` | Fault, DHWPump, CirculationPump, FeedPump |  |  | `ff` | `install` |
| ka | `OutputMFA2Function` | Fault, DHWPump, CirculationPump, FeedPump, NeutralisationPump |  |  | `ff` | `install` |
| ka | `OutputVAFunction` | Fault, DHWPump, CirculationPump, FeedPump |  |  | `ff` | `install` |
| ka | `RegulationI` | 10 to 200 | 1 |  | `ff` | `install` |
| ka | `RegulationP` | 10 to 300 | 1 |  | `ff` | `install` |
| ka | `SequenceChange` | Sequence1, Sequence2, ByTime, ByLoad |  |  | `ff` | `install` |
| ka, fs1, fs3 | `SummerTimeEndDay` | 1 to 31 | 1 |  | `ff` | `install` |
| ka, fs1, fs3 | `SummerTimeEndMonth` | January, February, March, April, May, June, July, August, September, October, November, December |  |  | `ff` | `install` |
| ka, fs1, fs3 | `SummerTimeStartDay` | 1 to 31 | 1 |  | `ff` | `install` |
| ka, fs1, fs3 | `SummerTimeStartMonth` | January, February, March, April, May, June, July, August, September, October, November, December |  |  | `ff` | `install` |
| ka, em1, fs1, fs2, fs3 | `SupplyMaxTemp` | 8 to 82 | 0.5 | °C | `ff` | `install` |
| em1, em2, em3, fs1, fs2, fs3 | `GradientCurve` | 2.5 to 40 * | 0.5 |  | `ff` |  |
| em1, em2, em3, fs1, fs3 | `RoomFrostProtectionTemp` | 4 to 16 | 0.5 | °C | `ff` |  |
| em1, em2, em3, fs1, fs2, fs3 | `RoomNormalTemp` | 16 to 35 | 0.5 | °C | `ff` |  |
| em1, em2, em3, fs1, fs3 | `RoomSetbackTemp` | 10 to 21.5 * | 0.5 | °C | `ff` |  |
| em1, em2, em3, fs1, fs2, fs3 | `SummerWinterChangeOverTemp` | 8 to 30 | 0.5 | °C | `ff` |  |
| em1, fs1, fs2, fs3 | `SupplyMinTemp` | 8 to 82 | 0.5 | °C | `ff` | `install` |
| em2, em3 | `CirculationReturnSetTemp` | 8 to 60 | 0.5 | °C | `ff` | `install` |
| em2, em3 | `FrostProtectionTemp` | -10 to 10 | 0.5 | °C | `ff` | `install` |
| em2, em3 | `InputH1Function` | StandbyFrostProtection, HeatSourceLock, CirculationRequest |  |  | `ff` | `install` |
| em2, em3 | `MaxDHWChargingTime` | 0 to 180 | 10 | min | `ff` | `install` |
| em2, em3 | `MixerParameter` | 1 to 24 | 1 | K | `ff` | `install` |
| em2, em3 | `NormalSupplyTemp` | 8 to 85 | 0.5 | °C | `ff` | `install` |
| em2, em3, fs1, fs3 | `OperatingMode` | Standby, HeatingOperation, SetbackOperation, HolidaySummer, HeatingProgram1, HeatingProgram2, HeatingProgram3 |  |  | `ff` |  |
| em2, em3 | `OutsideSensorCorrection` | -4 to 4 | 0.5 | K | `ff` | `install` |
| em2, em3 | `PumpSpeedMax` | 20 to 100 | 1 | % | `ff` | `install` |
| em2, em3 | `PumpSpeedMin` | 20 to 100 | 1 | % | `ff` | `install` |
| em2, em3 | `PumpSpeedVariant` | ByOperatingLevel, ByCurve |  |  | `ff` | `install` |
| em2, em3, fs1, fs3 | `ReducedOperation` | Antifreeze, Setback |  |  | `ff` | `install` |
| em2, em3 | `RoomInfluenceP` | 1 to 20 | 1 |  | `ff` | `install` |
| em2, em3 | `RoomThermostatFunction` | -1 to 3 | 1 | K | `ff` | `install` |
| em2 | `SetbackSupplyTemp` | 8 to 85 | 0.5 | °C | `ff` | `install` |
| em2, em3 | `SolarSetpointReduction` | 0 to 10 | 0.1 | K | `ff` |  |
| em2, em3 | `SolarYieldHC` | Off, HeatingProgram3, SupplyMax |  |  | `ff` | `install` |
| em2, em3 | `SupplyMaxTemp` | 8 to 82 | 0.5 | °C | `31` | `install` |
| em2, em3 | `SupplyMinTemp` | 8 to 82 | 0.5 | °C | `31` | `install` |
| em3 | `SetbackSupplyTemp` | 8 to 80 | 0.5 | °C | `ff` | `install` |
| em1, em2, em3, fs1, fs2, fs3 | `BoilerMCBoostTemp` | 0 to 20 | 0.5 | K | `ff` | `install` |
| fs1, fs3 | `BuildingConstruction` | Heavy, Light |  |  | `ff` | `install` |
| fs1, fs2, fs3 | `ControlVariation` | ConstantFlow, Outside, OutsideAndRoom, Room |  |  | `ff` | `install` |
| fs1, fs2, fs3 | `DHWLoadingPriority` | Priority, Sliding, Parallel |  |  | `ff` | `install` |
| fs1, fs3 | `DHWMaxTemp` | 8 to 80 | 0.5 | °C | `ff` | `install` |
| fs1, fs3 | `DHWSetbackTemp` | 8 to 85 | 0.5 | °C | `ff` |  |
| fs1, fs2, fs3 | `DHWSetpoint` | 40 to 60 | 0.5 | °C | `ff` |  |
| fs1, fs2, fs3 | `FrostProtectionLimitTemp` | -20 to 0 | 0.5 | °C | `ff` | `install` |
| fs1, fs2, fs3 | `HeatingCircuitType` | FloorBaseHeating, FloorHeating, Radiator60, Radiator70, Convector, Universal |  |  | `ff` | `install` |
| fs1, fs3 | `HolidayEndDay` | 1 to 31 | 1 |  | `ff` |  |
| fs1, fs3 | `HolidayEndMonth` | 1 to 12 | 1 |  | `ff` |  |
| fs1, fs3 | `HolidayEndYear` | 0 to 99 | 1 |  | `ff` |  |
| fs1, fs3 | `HolidayStartDay` | 1 to 31 | 1 |  | `ff` |  |
| fs1, fs3 | `HolidayStartMonth` | 1 to 12 | 1 |  | `ff` |  |
| fs1, fs3 | `HolidayStartYear` | 0 to 99 | 1 |  | `ff` |  |
| fs1, fs2, fs3 | `HolidayTempLevel` | Antifreeze, Setback |  |  | `ff` |  |
| fs1, fs3 | `InputH1Function` | StandbyFrostProtection, SetbackLevel, NormalLevel |  |  | `ff` | `install` |
| fs1, fs3 | `LegionellaCirculationTime` | 30 to 1200 | 15 | s | `ff` | `install` |
| fs1, fs3 | `LegionellaSetpoint` | 8 to 80 | 0.5 | °C | `ff` | `install` |
| fs1 | `RoomSensorCorrection` | -5 to 5 | 0.1 | K | `ff` |  |
| fs1 | `SwitchOnAdvance` | 0 to 270 | 5 | min | `ff` |  |
| fs1, fs2, fs3 | `SwitchOnRuntime` | 0 to 240 | 15 | min | `ff` | `install` |
| fs1, fs3 | `WTCDelay` | 0 to 240 | 10 | s | `ff` | `install` |
<!-- SETTINGS-TABLE-END -->

### Hypotheses (level NOT_YET_CONFIRMED)

Some read-only messages are in the archive at the ebusd access level `NOT_YET_CONFIRMED`: their
meaning comes from the vendor's service tool alone (its forms and symbol files), and no display
comparison has established it. Most answered on the test installation. On `ga12` (software 12.00)
the owner of a WTC 15-A gave the bytes of nine RAM reads in four states: the flue gas temperature and the changeover valve command are
confirmed from 4.13.0, the seven others have no panel value beside them. On `ga315` the owner of a WTC 25-A read ten of them and the total counters (EEPROM) beside the panel: five and the
counters are confirmed from 4.7.1, the actual fan speed, the pump signal, its range and the burner load from 4.8.0, the outputs in part. From 4.9.1 the burner cycle lock, the changeover valve command and the hot-water demand are confirmed too. After 4.10.1, `Counters` gives I41 and I40, the burner hours and starts since the last reset, the starts in steps of 4.
The same boiler has answered every other request of `ga315`, without a panel value beside the bytes. If you own one, your raw bytes beside the
panel are wanted, above all while it shows a fault: one fault number of a WTC-A is on record, 33 (outside sensor), in the phase of the status
broadcast of a 03.15 while `Ukn2_8` is set; `AutomatFaultCode` has only been read without a fault, as 0. The same holds for the `Fb` reads of
the remote controls WCM-FB (in `35.w.fs1` and `75.w.fs2`, for hardware `0000` only): no remote control has
answered them; the FS 2.0 room units answer the same `09 02` requests. ebusd hides them from every client
not granted that level (`find`, `read`, MQTT, Home Assistant discovery), so an installation sees
nothing of them unless its owner asks. Their comments end with "hypothesis, not established";
the metadata gives each one `status: "hypothesis"` and what to compare on the panel.

To check one against your panel: start ebusd with `--accesslevel=install;NOT_YET_CONFIRMED`
(or `NOT_YET_CONFIRMED` alone), read the message (`ebusctl read -f -c em2 Adaptation`), compare
with the value the panel shows, and report it (see "Report a problem"; with the add-on 0.6.0, its
GitHub report carries the experimental reads). A confirmed hypothesis
loses the level in a later release; a refuted one is removed. Name, list and scale may change.

### Alternate paths (level service)

From 4.1.0, some read-only messages are a second, proven path to a value another message already
publishes: the oil automat's counter registers (thousands and remainder of burner starts, burner
hours and oil consumption, from 4.2.0 also both halves in one read, and the time since
service), its operating phase, flame and flow
temperature registers, the gas automats' burner hours register, from 4.7.1 the flow, hot-water and
outside temperatures of the gas automat 03.15 (`ga315`), from 4.8.0 its burner load, and the room units' hot-water setpoint in force
and circulation request (`fs1` to `fs8`), and the system manager's
hot-water and circulation program slots read at `15`. They carry the ebusd access level `service`
on every line and are hidden from every client not granted it; the metadata lists them under
`alternates`, each naming its public twin. Read them with `--accesslevel=service` (added to any
level you already use), for example to compare a panel value with the register the panel reads.

### Report a problem

On https://github.com/aghulas/weishaupt-ebus/issues (or https://github.com/aghulas/ebusd-configuration/issues, beside the releases), with: the release you use, the output of
`ebusctl scan result` and of `ebusctl info` (replace the adapter's address and any host name),
what you ran and what it answered. A device that answers another identification than those
above, or gets no file, is worth a report: it is how the definitions reach another installation.

### Build from the sources

The archives are compiled from the branch `weishaupt` of
https://github.com/aghulas/ebusd-configuration (each release is the tag `weishaupt-X.Y.Z`). The
branch holds TypeSpec sources only, no CSV. To build them, in a fresh clone (a current Node.js LTS):

```sh
npm install   # not "npm ci": the branch has no lock file
npx tsp compile --emit @ebusd/ebus-typespec --option @ebusd/ebus-typespec.translations=src/fr.yaml src/main.tsp --output-dir outcsv.fr
```

(`npm run compile-en` builds English into `outcsv`; `src/de.yaml`, `src/nl.yaml`, `src/pl.yaml`,
`src/it.yaml` the other languages.) Then point ebusd's `--configpath` at the `@ebusd/ebus-typespec` folder of the output,
after copying its folder `wolf` to `kromschroeder` next to it: the devices identify as manufacturer
Kromschröder, so ebusd looks for their files in `kromschroeder/`, while the sources keep them in the
Wolf folder of upstream (the release archives hold the copy already).
`npm install` must fetch the library build named in `package.json` (`0.31.0-weishaupt.x`, with the
decorators `crc`, `wcrc` and `fills`): an error "Unknown decorator" on one of them means a
`node_modules` holding the stock library, for example copied from a clone of john30's repository;
delete `node_modules` and run `npm install` again. The same applies to an existing clone when a
release pins a newer library build (3.7.0 pins `0.31.0-weishaupt.3`): an error such as "Unknown
type" on `BI0_4` or `BI4_2` means `node_modules` still holds the previous build; delete
`node_modules` (and `package-lock.json` if one was created) and run `npm install` again. The branch is rebased on the upstream
repository from time to time: update a clone with `git fetch` and `git reset --hard origin/weishaupt`,
not `git pull`. Between releases it may hold changes that passed our checks but no real bus yet.

## Known limits

- **One installation checked** (see the top). Other models and software versions may differ.
  Compared since with the captures another project publishes from a second installation (one
  WTC 25-A, one room unit at `35`; third-party data, not a read of this project): the room-unit
  registers it reads and the three heating programs of `35.w.fs1` decode to its own values.
- **Boiler automats: software 1104 only.** The files of the two boiler automats
  (`08.w.bc1.SW1104`, `18.w.bc2.SW1104`) were established on WTC-GB automats that answer the
  scan with software `1104`; `SW1104` in the name makes ebusd load them for that software only.
  A WTC 25-A (software `0315`) is reported to answer the memory reads of `InstallerParameters1`
  to `5` with other contents, and the registers of other software are not established. An
  automat with another software (except 1200, 0315, 0306 and 0216, below) gets, at `08`, the upstream Wolf file `08..hc` (Wolf
  definitions, which decode nothing of a Weishaupt automat), at `18` no file. Renaming the file
  to drop `SW1104` loads it again, unchecked: compare each value with the boiler's display first,
  and report it (see "Report a problem"). From the vendor service tool's symbol tables (static
  analysis, no such automat read): the tool uses one memory layout for every software 11.xx of
  this automat generation; 10.xx differs in three live values of `Operation` and `FanOperation`;
  earlier versions also in the first fault counters and two temperatures; a WTC 25-A uses another
  layout altogether. Registers (`50 22`) are not covered by those tables.
- **Boilers C and D, heating modules #4 to #8: from the manuals, not read.** The system manager
  drives up to four boilers (addresses A to D, slaves `08`, `18`, `38`, `78`); heating modules
  EM#2 to EM#8 answer at `51` to `57`. The files of `38`, `78` and `53` to `57` repeat those of
  boiler 2 and module 3, whose requests do not depend on the bus address; no device at these
  addresses has been read (one module at `53` has been seen in a scan). On `em4` to `em8` the
  settings are read only: no write was tried on a module #4 to #8. The same holds, read only, for a WTC-A (12.00, 03.15) or a WTC-OB
  (hardware 5103) as boiler B, C or D (circuits `ga12_2` … `ob_4`), for boiler E of a cascade without a system manager (`f8`: `bc5`,
  `ga12_5`, `ga315_5`, `ob_5`), and for the room units of circuits 5 to 8 (`3c`, `7c`, `fc`, `24`: `fs5` to `fs8`): the reads are proven on the
  same device type at another address. A scan and one read from such an installation would confirm them. The manuals neither allow nor
  forbid a mix of oil and gas boilers, or of WTC-A and WTC-GB. Not covered: software 03.06 in a cascade. **Room unit #4 (`1c.w.fs4`), read only**: read on one installation, where
  the heating module of circuit 4 answers at `1c` because no room unit is fitted. The messages of a real room unit are those of circuits 1 to 3, not read there.
- **A circuit without a room unit.** Its heating module then answers at the room unit's address. At `1c`, `3c`, `7c`, `fc` and `24` ebusd lists
  only the values a module answers. **At `75` and `f5` it lists every message of a room unit, writes included: do not write there if circuit 2 or 3
  has no room unit of its own.** Use the settings of its module instead, `em2` (`51`) or `em3` (`52`), as the vendor's tool does. `VersionMajor` of `fs2` or `fs3` tells: 323 and 372 are modules WCM-EM, 196 and 327 room units WCM-FS (other generations not on
  record). The files cannot hold the writes back safely: after a power cut a module announces itself under its room unit's address, and ebusd
  would then take the writes from a real room unit.
- **Remote control WCM-FB: do not write `SwitchOnRuntime`.** In the vendor's tool, a remote control of software 26.34 holds this setting in minutes, a
  room unit WCM-FS 2.0 in quarter hours. The files use quarter hours: 45 would be written as 3. No real remote control has been read there;
  `FbSwitchOnAdvance`, a hidden hypothesis, reads it in minutes.
- **The vendor's service tool may change other settings than yours.** On a simulated bus, one Write in WCM-Diagnose also rewrote settings nobody had touched, and
  erased one (the type of heating circuit), without a message. Note the values of a tab before you write with it, and read them again after. A write through ebusd
  sends the one setting.
- **Gas boilers of the WTC-A series (`08.w.ga12.SW1200`, `08.w.ga315.SW0315`), read only,
  third-party data.** This project has no such boiler. ebusd loads the first for an automat that
  answers the scan with software `1200` (seen on WTC 15-A, 25-A and 45-A), the second for
  software `0315` (WTC 15-A and 25-A); other software of this series still gets upstream's
  `08..hc`. Both read the status broadcast, with the phase names of the vendor manual of the
  WTC 15-A to 32-A. The 1200 file reads P31, P32, P41 and P42 from memory: established from
  memory dumps of one WTC 45-A taken around changes on its panel. After 3.6.0 it also reads P34, P11
  and P43; from 4.6.0 the other 28 settings, coded as the vendor tool shows them on a simulated automat. A WTC 15-A
  answers all these requests, and the 29 values its panel shows are the same. The 0315 file reads P42 and P43 from memory, compared with
  the display of one WTC 25-A; P30 and P20 through the display, compared with the displays of
  two WTC 25-A (from 3.2.3; before, the two reads sent a wrong request and showed a wrong value);
  and, from 3.5.0, P20 and P30 from memory too, compared with the display of one WTC 25-A; from
  3.6.0 also P31 and P41 from memory, compared with the same display; from 4.6.0 30 more settings, coded
  as the vendor tool shows them: a third WTC 25-A answered every request for stored settings, and 22 of the 30
  were compared with a panel or recorded settings (not P18, P44, P71, A7, A8, A9, A12 and A13); from 4.8.0 `UserSettings` on both, coded as the vendor tool shows and writes
  them, the request itself not seen answered; without the flow setpoints on 0315, the hot-water setpoint on 1200 and the summer/winter flag on both, which the tool was not seen sending; for the boiler at `08` only; from 4.7.1 the flue gas
  temperature, the ionisation signal and the total counters, read beside the panel of that third WTC 25-A.
  Phases 7 and 8 follow the later manuals of the series (2013, 2020): 7 is the check of the gas valve relays and 8 the post-purge, without 9; the manual of 2005 differs. The flue gas byte of the broadcast is not established on these boilers.
- **Gas boiler automat software 03.06 (`08.w.ga306.SW0306`, from 4.0.0), read only, third-party
  data.** Loaded at `08` for software `0306` (seen on WTC 15-A), in place of upstream's `08..hc`;
  its reads go to `f6`, the automat's second participant. It first sent only the three memory
  reads one WTC 15-A owner sent to `f6`, and read only what that owner compared with the panel:
  P31, P41, P51, P52, from 4.3.0 also P20, P32, P34, P36, P37, P38, P50 and P53, from 4.6.0 the totals I42 and
  I43, the total operating hours (place proven by the same answers) and eight settings coded as the vendor tool
  shows them, answered by the same boiler (P11, P21, P22, P39 and P40 agree with its owner's settings; P44, P45 and P71 are not
  compared), and the counters
  I40 / I41 (both since a reset; I40 runs to 999, I41 was not seen above 255). No status broadcast of this
  software is on record, so it has none. **For a single boiler only:** with a system manager WCM-KA or a WCM-SOL on the bus, `f6` is that
  device, and the reads of this file would go to it; do not read them there. ebusd cannot hold them back safely. On a single boiler without a device that addresses `08`,
  ebusd may not scan `08` at all and so not load the file: start it with `--scanconfig=08` there
  (the same holds for the other WTC-A files).
- **Gas boiler automat software 02.16 (`08.w.ga216.SW0216`, from 4.8.0), read only, third-party data.** Loaded at `08` for software
  `0216` (seen on a WTC 15-A and a WTC 25-A), in place of upstream's `08..hc`. Public: `UserSettings` (flow, hot-water and room setpoints and the
  summer/winter changeover) and ten measured values (flue gas temperature, setpoints, ionisation and its setpoint, gas signal, fan speed and signal, pump signal and its range, cycle lock), which
  one boiler showed in the vendor tool. Four more (outside, flow and hot-water temperature, load), a second path to values of `KaStatus`, are at the level `service`. The other 30 reads are hidden hypotheses from the vendor tool's
  table for this software; the flags and the fault code among them agree with the tool so far, but were not seen in every state. Three of them (`CircuitDemands`, `CircuitStates`, `SystemSetpoint`) go to `f6`: for a single boiler only, since with
  a system manager or a WCM-SOL on the bus `f6` is that device. The status broadcast is still decoded as `KaStatus`. The reads and
  writes of `08..hc` are gone for this boiler: they are Wolf registers with a check byte this automat does not expect, and no answer to one
  is on record. If one of them gave you a value, please report it. Software 02.15 and 01.40 still get `08..hc`.
- **Oil boiler WTC-OB (`08.w.ob.HW5103`), read only, third-party data.** This project has no
  oil boiler. The file rests on the reads that the owner of one WTC-OB 35-B (automat software
  05.20, hardware 5103, single boiler without system manager) reported on
  https://github.com/aghulas/weishaupt-ebus/issues/2 and compared with the boiler's panel, and on
  the oil tables of the vendor service tool (static analysis). ebusd loads it for hardware
  `5103` only. Established that way: flow and return temperature, the heating-specialist
  parameters (P12 left out: it read 0 where the panel showed 1), the statistics, the F12 / W12
  counters, the history pointer and one history entry (entry 5, a W12, equal to the panel's
  fault memory 1). The fifteen parameters A17 to A43 are named from the manuals; their values
  stay raw, most in tenths. The phase of a history entry reads the oil automat's list (1 to 9 from its manual, 0
  idle, 12 seen once during a W12 cutoff; the labels of the new names follow the manual); the service
  counter is in hours and is a counter of its own: a WTC-OB 18-B H-O read 903 against 3661
  burner hours. History entries are numbered
  in memory order: the most recent is the one `FaultHistoryPointer` names, not entry 1. The
  other history entries share the layout of entry 5 but no F code was read yet. The nine
  registers added in 2.5.0 (i11 load, i12, i13, i31, i33, i34, register 466, register 1, P31)
  rest on one raw answer each from the same boiler, compared with its panel. So does
  `SensorValues` (3.1.1: i19 system pressure, field `waterpressure` from 3.2.0, i16, i30, i31,
  i36, i37 from the automat's memory), one answer with burner and pump off; the system pressure
  moves by 0.1–0.2 bar with the pump on or off. And `PumpLoad` (3.1.2: i22, the heating pump's set value in percent), two
  answers, pump off and pump just started with the burner off; not read while firing. `ErrorStatus` is
  the raw value of register 1, read 0 only: no fault has been pending there, so how the oil
  automat codes a pending fault is not known. The status this
  boiler broadcasts (`50 0a` from `f1`) decodes, from 3.0.0, as `ob/Status` with the oil
  meaning of its bytes: phase of the oil list, `flame`, `solenoidvalve1` / `solenoidvalve2`,
  `cutoff` (W12), `heatingrelease` (input H1), `diverterheating` / `diverterdhw`. **On a
  WTC-OB, `broadcast/KaStatus` therefore stays empty**, as does an own definition of `50 0a`
  without a source. Established on one boiler without system manager, source `f1`: a WTC-OB
  under a manager, or at another address, is not known; the bits not named were never seen set. Nothing is written, and no
  write of an oil boiler was captured. The German comments of this file are provisional (the
  German manual of the WTC-OB was not read); the Dutch ones follow the Dutch WTC-OB manual. A WTC-OB with another hardware gets no file from
  this folder: report it (see "Report a problem").
- **Device identification.** The files are named after the identification the devices answer to
  the scan: address, `W`, name (`15.w.ka`), and for the boiler automats the software
  (`08.w.bc1.SW1104`). A device that answers another identification gets no
  file from this folder, or the upstream Wolf file of the same address (`08..hc`, `50..mc`): its
  values are then decoded with another manufacturer's definitions. `ebusctl info` shows which file
  each address got.
- **Room unit of a heat pump (software 8002, `35.w.fs1`).** One installation, third-party data. Only the five `Hp` readings (from
  5.0.1) are made for it; the other messages are those of a WCM-FS, and many have no value there. No write is known to work: do not write.
- **Room unit 2 (`75.w.fs2`).** On the test installation one room unit is addressed for circuits
  1 and 2 and answers at `35` and `75`. `75` answers heating programs 1, 2 and 3, the stored
  hot-water and circulation programs, and the setback and frost setpoints from the store of `35`:
  they are read only in `75.w.fs2` and written through `35.w.fs1`. A room unit at `75` addressed
  for circuit 2 alone may keep its own.
- **Two copies of each circuit setting.** A room unit and its heating module answer the same
  setting registers as independent stores, sometimes with different values. On the test
  installation (active-heating test on circuit 2), the regulation loop follows the room-unit
  (`fs`) copy, while changing the heating-module (`em`) copy does not move the flow setpoint.
- **`ControlVariation` (`41 01`) of the room units.** Raw 0 to 3 are `ConstantFlow`, `Outside`,
  `OutsideAndRoom` and `Room`: 0 and 1 were written and read back through ebusd, 2 and 3 set
  with the vendor service tool on one room unit and read back; the tool lists its entries in
  the order of the values. Not verified: the names of 2 and 3 against the room-unit display, and
  what tells 2 from 3 in regulation (with either, the room above its setpoint, the room unit
  withdrew its heat demand).
- **Status broadcast of the system manager (`ka/Status`).** Established on one manager
  (software 66.18) with two WTC-GB, over ten days of telegrams compared with the manager's own
  registers. `boilerdemand` matched the power request to at least one boiler in 99.3 % of the
  telegrams; `pump` was off exactly while the three room units sent no heat demand; phase, load
  and flue gas never carried a value (phase 0, `load` and `fluegastemp` empty); `powerrequested`
  and `powerrequesttaken` were never set there (names and labels are those of the boiler status), and the bits not
  named were never seen set or are not explained. Not known: another manager software, one
  boiler or more than two under a manager.
- **System manager with a WTC-A (software 12.00 or 03.15) or a WTC-OB.** The status broadcast
  from `f1` goes to `ka/Status`, the manager's, whichever automat sits at `08`, once ebusd has the
  manager's scan answer; before that, and on a bus without a manager, to the boiler's `Status`
  (or `KaStatus`). Checked offline in ebusd 26.1 with the scan answers on record, both load
  orders; no such installation was read
  ([record](https://github.com/aghulas/weishaupt-ebus/blob/main/evidence/status-broadcast-owner.md)).
  `ka/Status` is defined in `broadcast.csv` with a condition on the scan answer at `15`, and
  ebusd prints its circuit `Ka`; it reads `-c ka` as before.
- **Room-unit hot-water and circulation programs** are stored only: on the test installation hot
  water follows the system manager's program (`50.w.em1`).
- **Boiler status: `powerrequested` and `powerrequesttaken`** (`fan` and `burnerstatus` up to
  2.x). In `Boiler1Status` and `Boiler2Status` the two values follow the power request the
  system manager sends to the boiler: on from the request to its end, also with the burner off,
  and off during post-purge (ten days of telegrams on the test installation, two WTC-GB under a
  system manager, and one start and one stop read against the fan speed). What tells the two
  apart is not established (`powerrequested` turns a moment first), nor what they do on a boiler
  without a manager. For the burner, read `operatingphase` (6 = burner in operation) and `flame`;
  for the fan, `FanOperation` of `bc1` / `bc2`.
- **`SwitchOnRuntime` (`10 01`):** published in minutes, 0 to 240 in steps of 15; the register
  counts quarter hours. 0 switches the start optimisation off (the manual's "off" below 00:15;
  a room unit took and returned 0, but its display was not read with 0 set). The upper limit:
  4 h set in the vendor service tool read raw 16 (240 min); through ebusd, raw values above 10 (150 min)
  were not written on the test installation.
- **`OperatingMode` (`12 01`):** written on `fs1`, `fs3`, `em2` and `em3`, with the seven choices of the panel, and on `ka` with `Standby`, `HolidaySummer` and `HeatingProgram1`; read only elsewhere. Standby and back clears the years of a room unit's holiday dates. The value list is the one the vendor's eBUS /
  Modbus gateway manual gives for the operating mode (83272304, p. 46). That it is the list of
  this register rests on the value 11 (heating program 1), seen on the bus; 1, 4, 5 (on `ka`) and 12 were written and read back
  since, the others are taken from the list. Not defined on `50.w.em1`.
- **`DHWLoadingPriority`:** `0` (`Priority`), `1` (`Sliding`) and `2` (`Parallel`), the list of the vendor's tool; the room units took 1 and 2.
  Written with the three entries on `fs1`, `fs2` and `fs3`, each circuit its own; on `ka` with `Priority` and `Parallel`.
- **`DHWExcessTemp`:** parameter 576 of the system manager.
- **`ForcedVenting` (operating phase 9):** never seen on the bus. The name is the phase 9 of the
  oil boiler WTC-OB (its manual, 83314005); a WTC-GB lists phases 0 to 8 only, and a WTC 15-A …
  32-A uses 9 for its post-purge.
- **Participant at master `00` / slave `05`:** answers the scan as Kromschröder with an empty ID
  (software `0120`) and scans the bus from master `00`. On the test installation it is the bus
  interface of the vendor's service tool, left connected (its version registers hold the version
  the tool displays for its interface); it is not a part of the heating system and no file is
  defined for it.
- **WRSol 2.40 (`tem/fc..wrsol.SW2422`, from 3.7.0): from a vendor document, not read.** Its
  seven addresses are those of the RAM map the vendor document "Implementierte eBUS-Befehle der
  Weishaupt-Geräte" (2007, chapter 11) gives for internal version 2.40. Each holds the value of
  the same name in the WRSol 2.0 file (software 2522), compared there with the display, at a
  constant shift between the two maps, and two published files for software 2422 use the same
  addresses; but no unit with software 2422 has been read next to its display. The two tank
  values are the storage tank's sensors TSO / TSU (`StorageTopTemp` / `StorageBottomTemp`); on
  other hydraulic variants than 54 which tank they measure is not established. Compare each
  value with the controller's display before relying on it, and report the result (see "Report
  a problem").
- **`storagetemp` of the boiler status:** a storage tank temperature in half degrees, compared
  with a display once (third-party data). Which sensor it is (buffer top B10 or bottom B11 on a
  WTC 15-A … 32-A) is not established; without such a sensor it is not available.
- **Absent temperature sensors** read as an ordinary number (-100.0 on the system manager and the
  modules, -40.0 on the boilers), not the eBUS replacement value.
- **Memory reads (`50 00`), field `firstbyte`:** `0` in a normal answer. Rarely the boiler returns
  the number of bytes asked for in `firstbyte` and zeros for the data: when `firstbyte` is not 0,
  discard the reading.

## Content and counts

- `kromschroeder/` — one file per device address: `08.w.bc1.SW1104`, `18.w.bc2.SW1104` (boiler
  automats 1 and 2, software 1104), `38.w.bc3.SW1104`, `78.w.bc4.SW1104` (boiler automats 3 and
  4 of a cascade, addresses C and D, from 3.3.0), `08.w.ob.HW5103` (oil boiler automat WTC-OB, hardware 5103,
  read only, from 2.4.0), `08.w.ga12.SW1200` and `08.w.ga315.SW0315` (gas boiler automats of the
  WTC-A series, software 12.00 and 03.15, read only, third-party data, from 3.1.0),
  `08.w.ga306.SW0306` (gas boiler automat of the WTC-A series, software 03.06, its reads sent to
  the second participant `f6`, read only, third-party data, from 4.0.0), `08.w.ga216.SW0216` (the same series, software 02.16,
  read only, third-party data, from 4.8.0), `15.w.ka`
  (system manager), `15.w.wcmsol.SW4241` (solar controller WCM-SOL, software 42.41: only the boiler status it receives;
  any other software of it still loads `15.w.ka`, whose settings are not its own: write nothing there), `50.w.em1` (heating circuit 1, the system manager's own direct
  circuit), `51.w.em2`, `52.w.em3` (heating modules EM#2 and EM#3, circuits 2 and 3), `53.w.em4` to
  `57.w.em8` (heating modules EM#4 to EM#8, circuits 4 to 8, settings read only, from 3.3.0), `35.w.fs1`,
  `75.w.fs2`, `f5.w.fs3`, `1c.w.fs4`, `3c.w.fs5`, `7c.w.fs6`, `fc.w.fs7`, `24.w.fs8` (the room-unit addresses of circuits 1 to 8,
  circuits 4 to 8 read only), `f8.w.bc5.SW1104` (boiler E), the files of the automats WTC-A and WTC-OB at the boiler addresses B to E
  (`18.w.ga12_2.SW1200` … `f8.w.ob_5.HW5103`, read only), and `broadcast.csv`.
  The numbers are the vendor's circuit numbers. The folder also holds the upstream Wolf files that
  share it (the official configuration keeps Kromschröder and Wolf definitions in one folder).
- `tem/15..wrsol.SW2522` (from 3.4.0; `15..sol.SW2522` up to 3.6.x) — the WRSol 2.0 solar
  controller (circuit `wrsol`, `sol` up to 3.6.x), which answers the scan at `15` as
  manufacturer TEM with software 2522 (display version 2.51), whatever its device ID: storage
  tank top and bottom (named buffer tank up to 3.6.x), collector and collector maximum
  temperatures, partial and total yield, solar pump hours; read only, with `09 00`, third-party
  data. `tem/fc..wrsol.SW2422` (from 3.7.0) — the WRSol at internal version 2.40 (circuit
  `wrsol`, as the 2.0), which answers the scan at `fc` (master `f7`) as `TEM;WRSol;2422;1112`: the same
  seven values, at the addresses of the vendor's RAM map for that version, **not yet read on a
  unit with software 2422** (see "Known limits"). Only the upstream TEM files are left out of the
  folder. A WRSol with other software (the 2.1, software 0201) or at another address than `15`
  and `fc` is identified by the scan and gets no file:
  ebusd logs `no file from tem with prefix … found` or `unable to load scan config …` for it, as
  for any device without a file. 3.1.0 to 3.2.1 shipped a file of that name holding only the
  identification read, which ebusd refused after a scan; 3.2.2 to 3.3.x had no `tem/` folder.
- `broadcast.csv`, `memory.csv` — general files of the official configuration.
- `sha256sums.txt` — checksums of the files of the archive.

Counts, and where each comes from:

- **@COUNT@ messages** loaded by ebusd (`--checkconfig`): every read, write and passive line of the
  folders, the Wolf and general files included.
- **@META_COUNT@ messages** in the metadata file: the Weishaupt messages by name, a read and a write line of
  the same name counting once.
- **Written: 195 settings** of `15.w.ka`, `35.w.fs1`, `75.w.fs2`, `f5.w.fs3`, `50.w.em1`,
  `51.w.em2` and `52.w.em3` (141 numbers, 51 choices, 3 times of day; the six holiday dates of `fs2` counted), **252 program slots** (the five programs of
  `35.w.fs1` and of `f5.w.fs3`, the hot-water and circulation programs of `50.w.em1`) and the
  date and time broadcast. Each setting was changed on the test installation, read back with the
  new value and restored: 93 up to 4.8.0, by one step, 97 on 2026-12-27, 2 on 2026-12-28 and 3 on 2027-01-01, to one other value,
  by a program that sends only the telegrams of its table through ebusd; for the programs, one slot of each of
  the 12 was, the others follow the same register scheme. The writes up to 4.8.0 went through ebusd with
  the files loaded, which sent each telegram only after matching it to a write line of the files.
  Not counted: `PumpSpeedMin` of `ga315`, whose write this project did not try ("A setting of a boiler").
  With the 2.x definitions the Home Assistant integration offered 83 of the 92: it left out
  `ControlVariation`, then a number, and the two holiday years of the three room units; which
  of them its 3.x versions offer, their release says. `ControlVariation` is a value list of four
  names, all four set (two through ebusd, two with
  the vendor service tool) and read back. Not verified: these names against the room-unit display
  with 2 or 3 set, and what tells 2 from 3 in regulation.

The release also holds `weishaupt-metadata-@VERSION@.json` and `weishaupt-fixtures-@VERSION@.json`
for user interfaces built on these definitions (labels, menus, write conditions; captured
telegrams with their decoded values), and `sha256sums-@VERSION@.txt`. ebusd needs none of them.

## Languages

One archive per language, with the same files, message, field and circuit names, value-list
entries (e.g. `BurnerInOperation`) and units: `@BASE@.tar.gz` with English comments, the same
name ending in `-fr` with French comments, `-de` with German comments, `-nl` with Dutch
comments, and from 4.0.0 `-pl` with Polish and `-it` with Italian comments. `read`, `write`, MQTT topics and automations work the same with any of them. French,
German and Dutch terms follow the vendor's manuals in that language where they print one; the
Dutch ones are those of the vendor's Belgian Dutch editions ("vertrektemperatuur",
"stookkring"). Polish and Italian are written by the project in ordinary heating vocabulary: no
Polish or Italian edition of the manuals was read.@PROVISIONAL_SENTENCE@ Wolf messages and the general files carry the comments of
the official configuration: English in `-fr`, German in `-de` where its German translation file
has a key for them, English in `-nl`, `-pl` and `-it` except where a key of that language's
file equals their comment ("temperature", "date", "time", "hours", "minutes", "outside temperature", "percent":
one line of `broadcast.csv`, a few lines of `kromschroeder/broadcast.csv` and of
`kromschroeder/08..hc.csv`).

The metadata file has every label (devices, menus, messages, fields, value-list entries, fault
codes) in the same languages: English, French, German and Dutch since 3.0.1, Polish and Italian
since 4.0.0. German, Dutch, Polish and Italian labels are proposed (`status.languages`): the
German and Dutch ones follow the same manuals, the Polish and Italian ones no manual; no German-,
Dutch-, Polish- or Italian-speaking reader has checked them yet; corrections are welcome as an
issue or a pull request. A client without texts of its own in a language shows English there
(the Home Assistant integration up to 2.6.0 knows en, fr, de and nl).

## Glossary

- **Device codes** (circuit names in ebusd, `-c`): `bc1` to `bc5` boiler automats (`ga12_3`: the automat `ga12` as boiler 3 of a cascade); `ka` system
  manager; `em1` heating circuit 1 (the system manager's direct circuit), `em2` to `em8` heating
  modules; `fs1`–`fs8` room units by circuit. Elsewhere "circuit" means a heating circuit.
- **Addresses** are hexadecimal bus addresses: `08`, `15`, `35` … are devices; `ff` is the address
  of the vendor's service tool; `31` is ebusd's usual own address (option `--address`).
- **Vendor's service tool:** Weishaupt's installer software (WCM-Diagnose) with its bus interface.
- **The build** (with the run-time checksum): ebusd @EBUSD@. **Stock ebusd:** any official build.
  `[WCRC]` at the start of a comment marks a message whose checksum the build computes.
- **Register:** a numbered value inside a device that ebusd reads (`50 22`) or writes (`50 23`); a
  setting is one register. **Scan:** ebusd asks each device for its identification and, with
  `--scanconfig`, loads the file named after it. **Master / slave:** a device that sends
  requests on the bus (ebusd at `31`, the tool at `ff`) / one that answers them (`08`, `15` …).
  **Wolf file:** a file of the official configuration for Wolf devices, which share the folder.
- **Protection mode:** a switch on the Info page of a Home Assistant add-on; off, the add-on may
  run `docker` commands. **MQTT integration file** (`mqtt-hassio.cfg`): tells ebusd which values to
  publish as Home Assistant entities; its `filter-direction` says reads only or writes too.
- **Telegram:** one exchange on the bus. **Slot:** one period of a weekly program (three per day).
  **Store:** the memory a device answers a value from. **Acknowledged / taken:** a device
  acknowledges every well-formed write and takes (stores) the value only from the right source.
  **Passive:** a message ebusd only listens to. **Clock master:** the device whose clock the
  others follow. **Memory read (`50 00`):** a read of the boiler automat's memory rather than of a
  register. **Replacement value:** the eBUS code for "no value", shown as `-`.

## Changes in @VERSION@

The history of every release is in
[`CHANGELOG.md`](https://github.com/aghulas/weishaupt-ebus/blob/main/CHANGELOG.md).

- **New in 5.1.0, compatible with 5.0.x:** one hidden field gets a name and one reading is added; no write is added, and nothing public is renamed, retyped or removed.
  **Release of the hot water (`em1` to `em8`, `HcMode`, field `dhwrelease`):** on while the room unit of the circuit releases the hot water. It was the hidden field `ukn1_1`, 0 or 1; it now reads `off` or `on`.
  It agrees with the heat demand the same unit sends (`PowerDemand`) in 242 of 242 exchanges of the test site, and with the raw telegrams of four other installations. It is not the holiday program, and it does not say that the tank is being charged; the charge itself was not watched against it.
  **Home Assistant integration connected directly to ebusd:** install 2027.1.6 first. The versions before it compare the field names and leave the whole `HcMode` out while ebusd and the integration have different ones: pump, mixer and flow temperature of the circuits are then missing. Nothing is read wrongly. Through the bridge nothing is lost.
  **Outputs commanded by the room unit (`em2` and `em3`, `OutputCommand`, register 2592, read on demand):** pump, mixer opening, mixer closing, and the output test of the unit, where they were watched on site.
  It is not the state of the outputs: on the test site it stays at 0 in normal heating while a pump runs. For that, use the pump and the mixer in `HcMode`.
- **New in 5.0.1, compatible with 5.0.0:** five readings are added for one room unit; no write is added, and nothing public is renamed, retyped or removed.
  **Room unit of a heat pump (`fs1`, software 8002; probably the remote control WP-FS):** `HpRoomTemp` (room temperature), `HpRoomSetpointTemp` (setpoint in effect), `HpRoomNormalTemp` and `HpRoomSetbackTemp` (normal and setback setpoints, P112 and P113) and `HpDHWSetpoint` (hot water, P132).
  This unit keeps these values in registers of its own; most of the readings known from a WCM-FS have no value there. ebusd lists the five only when the unit at `35` identifies as software 8002, so other installations see no change.
  They rest on the reads of [rouzbeh](https://github.com/rouzbeh), two of them compared with the display after a change, and on a simulated bus. **Do not write to this unit:** the write lines of `fs1` are listed there too, but they are those of a WCM-FS, and no write this owner tried was taken.
  On the same unit the hypothesis `SolarYieldDHWCondition` is no longer listed: its register holds the hot-water setpoint there.
- **5.0.0 is not compatible with 4.13.1:** names, values and the place of fields change. Writes are added, none is removed.
  **Before you install it**, update the bridge and the integration: 2027.1.1 and 2027.1.3 come out with it. Bridges before 0.7.0 and integrations before 2.17.0 refuse it or read it wrongly; those in between read it, but do not write the boiler settings. Then take the CSV files and the metadata **of the same version**:
  a field is added in the middle of `HcMode`, and with files of two versions a client may read the flow temperature as the outside temperature. The add-on brings both together.
  **Who notices:** owners of a WTC-A or a WTC-OB, and anyone whose scripts read MQTT or ebusd by name. Home Assistant keeps the entity and the history of what is renamed.

  | Up to 4.13.1 | From 5.0.0 | Value |
  |---|---|---|
  | `ga12/Status`, `ga315/Status`: `burnerrunning` | `burnerheating` | the same: on when the burner is requested for heating, a little before the flame; off for hot water. `flame` says whether it burns |
  | the same: `ukn2_8` (hidden) | `error` | 0, 1 → `off`, `on`; the phase then holds the number of the fault. Seen with one fault so far |
  | the same: `ukn3_5` (hidden) | `frostprotection` | 0, 1 → `off`, `on`: frost protection of the boiler, by its outside sensor and P23 |
  | the same: `ukn3_8` (hidden) | `dhwoperation` | 0, 1 → `off`, `on`: the boiler works for hot water, run-on of the pump included |
  | the same: `operatingphase` 7, 8, 9 | the same field | 7 `GasValve1Check` → `GasValveCheck`; 8 `GasValve2Check` → `PostPurge`; 9 `PostPurge` → the number, never seen |
  | `PowerDemand`: `ukn2` (hidden) | `action` | 3, 4, 5, 6 → `CirculationOff`, `CirculationOn`, `HeatingOff`, `HeatingOn` |
  | `bc1/Inputs` to `bc5/Inputs`: `ukn4`, `ukn5` (hidden) | `inputh1`, `inputh2` | 0, 1 → `off`, `on`: the inputs H1 and H2; with a flue gas damper, damper open and damper closed |
  | `bc1/Outputs` to `bc5/Outputs`: `ukn5`, `ukn6` (hidden) | `mfa2`, `pump` | 0, 1 → `off`, `on`: the output MFA2 and the pump of the boiler |
  | `HcMode` | the same, with `dhwsettemp` before `opmode` | the hot-water setpoint in force, where the room unit sends it |
  | `ob/InstallerParameters1`: `fluegasdamper` (P11) | the same field | 0, 1 → `off`, `on` |
  | `ob/InstallerParameters2`: `functionmfa1`, `functionmfa2`, `functionva1` (P13 to P15) | the same fields | 0 to 7 → `OperationSignal`, `FaultSignal`, `FeedPump`, `HeatingPump`, `DHWPump`, `CirculationPump`, `CirculationPumpByRoomUnit`, `HeatingPumpByRoomUnit` |
  | the same: `functionh1` (P16) | the same field | 0 to 3 → `HeatingRelease`, `HeatingReducedNormal`, `NotUsed`, `StandbyFrostProtection` |
  | the same: `functionh2` (P17) | the same field | 0 to 4 → `DHWRelease`, `DHWReducedNormal`, `SpecialLevel`, `BurnerLock`, `CirculationPump` |
  | `ob/InstallerParameters3`: `pumpcontrolmode` (P46) | the same field | 0, 1, 2 → `NotUsed`, `BurnerRating`, `FlowReturnDifference` |
  | `ob/ParameterA17` | `ob/CombustionAirCorrection` | 1000 → 100.0 % |
  | `ob/ParameterA23` | `ob/FlameStabilisationStage` | 1 → 1 |
  | `ob/ParameterA24` | `ob/ModulationUpRate` | 12 → 1.2 %/s |
  | `ob/ParameterA25` | `ob/ModulationDownRate` | 12 → 1.2 %/s |
  | `ob/ParameterA26` | `ob/PrePurgeFanSpeed` | 1000 → 100.0 % |
  | `ob/ParameterA27` | `ob/IgnitionStage` | 1 → 1 |
  | `ob/ParameterA28` | `ob/FlameStabilisationTime` | 100 → 10.0 s |
  | `ob/ParameterA32` | `ob/IgnitionFanSpeedCorrection` | 1000 → 100.0 % |
  | `ob/ParameterA35` | `ob/Stage2OpenFanSpeed` | 650 → 65.0 % |
  | `ob/ParameterA36` | `ob/Stage2CloseFanSpeed` | 600 → 60.0 % |
  | `ob/ParameterA37` | `ob/FlameSensorThreshold` | 40 → 40 µA |
  | `ob/ParameterA38` | `ob/ChamberPressureRiseStage1` | 5 → 0.5 mbar |
  | `ob/ParameterA39` | `ob/ChamberPressureRiseStage2` | 15 → 1.5 mbar |
  | `ob/ParameterA41` | `ob/PostPurgeFanSpeed` | 700 → 70.0 % |
  | `ob/ParameterA43` | `ob/FlueGasDamperMaxRunTime` | 25 → 25 s |

  The same names hold for `ob_2` to `ob_5`. An automation that compares one of these values must be changed: `GasValve2Check`, or 650 for A35.
  **New: 30 stored settings of a WTC-GB can be written** (27 on a boiler with a flue gas damper), such as the temperature limits P30 and P31, the pump P40 to P51, the burner rating P36 to P38, frost protection P23 and the outputs P14 and P15.
  They stand in the memory of the boiler, where the boiler room panel keeps them, next to a check byte that must fit: a wrong one locks the boiler with a fault. So ebusd shows these writes only at the level `boiler`, and only the bridge 2027.1.1 should send them:
  it reads the whole block first, refuses while the burner runs, writes the value with its check byte, and reads the block again. Off by default. Do not write them with ebusd alone.
  25 were changed and set back on one real boiler (software 11.04): each time the setting and its check byte had moved, and nothing else. **Not seen: that the boiler works with the new value.** P13, P16, P17, A14 and A33 were tried on a simulated boiler only.
  Gas type, flue gas and ignition (P11, P33, P35) and the address and supply of the bus (P12, P71) stay read only, on purpose.
  **New writes of the manager and the modules:** the boiler boost offset `BoilerMCBoostTemp` of `em1`, `em2` and `em3`, 0 to 20 K, at the level `install`, as on the room units. Each was changed and set back on the bus. No effect was seen in the minute it stood:
  a room unit holds the same setting, and which copy the regulation uses is not known.
  **Input H1 of the heating modules:** `InputH1Function` of `em2` and `em3` (P402), at the level `install`. Each took a new value and was set back; what it does on a module that runs a heating circuit was not seen.
  **The order of the boilers** (533, 534): `BoilerSequence1First`, `BoilerSequence1Second`, `BoilerSequence2First` and `BoilerSequence2Second` of `ka`, A or B, at the level `install`, for a cascade of two boilers. Swap them in pairs: write the first place, then the second at once; in between both name the same boiler.
  The first place of sequence 2 has no value while `SequenceChange` is `Sequence1`: change it while `SequenceChange` is `ByTime`, as in the test. Each was changed and set back with the burners off; the effect on the order of the starts was not seen.
  **WTC-A 12.00 (`ga12`):** `AutomatDemandBits` shows the hot-water demand. The outside and the flow temperature can be read at once, at the level `service`, instead of waiting for the next status; on the boilers of a cascade they are public.
  All three from a log of 210 passes by [RobinSkoge](https://github.com/RobinSkoge).
  **Solar controller WCM-SOL 42.41 (`wcmsol`):** 51 readings (temperatures, pump, yield, settings) as hypotheses: they come from the vendor's service tool, and no real controller has answered them yet. ebusd hides them, unless a client is granted the level `NOT_YET_CONFIRMED`.
  If you have one, its answers would settle them. `DHWAcceptance` (P134) of `em2` and `em3` is a hypothesis too.
  **Phases of the WTC-A:** two manuals of the series differ. In two logs of several hours, on 03.15 and 12.00, phase 8 came 22 times, always right after the flame, with both gas valves closed: a post-purge.
  **Fault numbers of the system manager and the room units:** the metadata no longer names the list of the WTC-GB for every installation, only the list for each type of boiler (`boiler_code_lists`, from 4.7.1).
- **New in 4.13.1, compatible with 4.13.0:** nothing is added, renamed, retyped or removed, and no write is added. Two descriptions change, in the CSV files of all languages.
  **System manager (`ka`):** `ChangeOverTime` (532) and `BoilerSequence2First` (534) have no value while `SequenceChange` (531) is `Sequence1`. The setting is not lost: it is back when 531 is on `ByTime` again. Seen on one installation; the other fixed sequence was not tried.
  **This notice** no longer repeats the changes before 4.8.0; see "Older versions" below.
- **New in 4.13.0, compatible with 4.12.1:** two readings are added for a WTC-A with software 12.00; no write is added, and nothing public is renamed, retyped or removed.
  **WTC-A 12.00 (`ga12`):** `AutomatFlueGasTemp`, the flue gas temperature (I31), and `AutomatChangeoverValve`, the changeover valve on hot water, as the boiler commands it, not the position of the valve. Both from reads by [RobinSkoge](https://github.com/RobinSkoge) on a WTC 15-A. Home Assistant discovery may offer them as new entities.
  **Stored settings of the same boiler** (`InstallerParameters`, `2`, `3`, `8` to `11`): the boiler answers these requests, and the 29 values its panel shows are the same. The nine it does not show (P18, P44, P53, P71, A7, A8, A9, A12, A13) are still from the vendor service tool alone.
  **Write trials:** the metadata marks three settings, `RoomNormalTemp`, `RoomSetbackTemp` and `DHWSetpoint` of the room units and heating modules, as fit for a trial (new key `trial`): one step, read back, then the first value again. It opens no write; a client that does not know the key ignores it. If you check the metadata against your own copy of the schema, take the new one: the former refuses the file.
  **`BurnerRunning` of `Status`** is off while the burner heats hot water, on 12.00 as on 03.15. Use `Flame` to know whether the burner is on.
- **New in 4.12.1, compatible with 4.12.0:** no message, field or write is added, renamed, retyped or removed. One description and the questions change.
  **WTC-A 03.15 (`ga315`):** [BoomWizardry](https://github.com/BoomWizardry) compared `Counters` (I40, I41) and `PumpSpeedMin` (P42) with the display of a WTC 25-A: they agree. `BurnerStarts` reads up to 3 below I40, as it moves in steps of 4, and should return to 0 after 1020.
  **`UserSettings` of the same boiler** are its own settings. With a remote control connected they are for emergency operation only, and the display hides them: the setpoints in force are those of the remote control.
  **Questions for owners:** two are settled and go, thirteen are left; the one on `UserSettings` is now for boilers without a remote control.
- **New in 4.12.0, compatible with 4.11.0:** nothing public is added, renamed, retyped or removed, and no write is added. Only the metadata changes; the CSV files are those of 4.11.0.
  **Questions for owners:** the metadata carries fifteen short questions, in six languages, on values of the WTC-A (03.15, 12.00, 02.16), the WTC-GB and the WTC-OB that nobody has yet compared with a display. The page Checks of the integration asks them once it carries this metadata. The owner starts each read; nothing is written and nothing is sent by itself.
  **Clients:** one that does not know the new key `questions` ignores it. If you check the metadata against your own copy of the schema, take the new one: the former refuses the file.
- **New in 4.11.0, compatible with 4.10.1:** no write is added, and nothing public is renamed, retyped or removed, except on a solar controller WCM-SOL, where the entries of the system manager go.
  **Solar controller WCM-SOL, software 42.41:** a file of its own, `15.w.wcmsol.SW4241`. Until now ebusd took this device for a system manager WCM-KA and offered that one's settings, with their writes. **If you wrote one of them there, compare your settings with the display.** Other software versions of the WCM-SOL still get the system manager's file: do not write to them.
  **WTC-GB (`bc1`, `bc2`):** `OutsideSensorConfigured`, whether the stored configuration of the boiler (P10) has an outside sensor; not that the sensor works.
  **WTC-A 03.15 (`ga315`):** `Counters`, the burner hours (I41) and starts (I40) since the last reset, from readings by [BoomWizardry](https://github.com/BoomWizardry) and the vendor tool. The starts come in steps of 4. Nobody has noted the panel beside a read yet.
  **WTC-A 02.16 (`ga216`):** ten measured values become public, four more are at the level `service`.
  **Oil boiler WTC-OB:** `ParameterA17` to `ParameterA43` are described from the manuals; the values do not change.
  **Metadata:** -100.0 is "no value" for `OutsideWeightedTemp` of the room units.
  **Clients:** no update is needed to go on as before; the bridge and the integration name the new readings once they carry the metadata of 4.11.0.
- **New in 4.10.1, compatible with 4.10.0:** nothing public is renamed, retyped or removed, and no write is added. Only the metadata changes; the CSV files are those of 4.10.0.
  **Missing sensors:** the metadata now says which number means "no value" for `RoomTemp` and `OutsideTemp` of the room units (-100.0), for `DHWTemp` of the oil boiler WTC-OB (-40.0) and for the hot-water temperature in its fault history (-60, -50 or -40).
  **Clients:** ebusd prints these numbers as before. The bridge and the integration show no value instead once they carry the metadata of 4.10.1.
- **New in 4.10.0, compatible with 4.9.3:** nothing public is renamed, retyped or removed.
  **WTC-A 03.15 (`ga315`):** `PumpSpeedMin` (P42) and `PumpSpeedMax` (P43) can be read, and P42 can be written at the new level `boiler`, by a client that checks the boiler before and after. Read "A setting of a boiler" first: the write rests on one owner's report.
  **Metadata:** risk class and level `boiler`, the proof `reported`, and `stored`, the place of a setting in the memory of the boiler. A client that does not know the class treats the setting as read only, as the bridge 0.7.0 and the integration 2.17.0 do.
- **New in 4.9.3, compatible with 4.9.2:** nothing public is renamed, retyped or removed.
  **Room units `fs1` and `fs3`:** `DHWSwitchDiff`, the hot-water switching differential (P602), can be written, -10 to -1 K, at the level `install`. Where a system manager prepares the hot water, its own `DHWSwitchDiff` is the one in use.
  **Five settings of `fs2` are those of `fs1`** where one room unit serves circuits 1 and 2, as on the test installation: `SwitchOnAdvance`, `DHWSetbackTemp`, `DHWMaxTemp`, `ReducedOperation` and `DHWSwitchDiff`. They are still read on `fs2` and written on `fs1`; a client may drop the `fs2` entities.
  **Clients:** the bridge and the integration offer the new write once they carry the metadata of 4.9.3.
- **New in 4.9.2, compatible with 4.9.1:** nothing public is renamed, retyped or removed, and no write is added or taken away.
  **Room units `fs1`, `fs2`, `fs3`:** `BoilerSupplyTemp`, read only, at the level `service`: the flow temperature of the boiler as the room unit holds it, from raw readings by
  [BoomWizardry](https://github.com/BoomWizardry). It repeats the value the boiler broadcasts, sometimes with a delay, not its own sensor. It has a value on installations without a system manager; behind one it reads `-`.
  It was compared with the status of a WTC-A 03.15 only, and no value has been seen on `fs3` yet. The status of the boiler stays the public way to this temperature.
  **`LegionellaStartTime` of `fs2` is that of `fs1`** where one room unit serves circuits 1 and 2, as on the test installation. It is still read on `fs2` and written on `fs1`, as before; the metadata now says so, and a client may drop the `fs2` entity.
  **Clients:** no update is needed.
- **New in 4.9.1, compatible with 4.9.0:** nothing public is renamed, retyped or removed, and no write is added.
  **Three readings of the gas boilers WTC-A with software 03.15 become public** (`ga315` to `ga315_5`), read only. They were hidden hypotheses until now; four hours of raw telegrams of a WTC 25-A,
  recorded by [BoomWizardry](https://github.com/BoomWizardry), prove them. `AutomatCycleLock`: the burner cycle lock in minutes, P34 while the burner heats, then the time left until it may start again for heating; 0 for hot water.
  `AutomatChangeoverValve`: the changeover valve on hot water, as the boiler commands it, not the position of the valve. `AutomatDemandBits`: the hot-water demand; its two other fields, never proven, are gone.
  The same names on 12.00, 02.16 and the WTC-GB stay hidden. Home Assistant discovery may offer the three as new entities.
  **Room units `fs1`, `fs2`, `fs3`:** `SystemTime` gives hour and minute in one read, at the level `service`; `SystemHour` and `SystemMinute` stay the public way to the time. Found by the same owner.
  **Clients:** no update is needed to go on as before; the bridge and the integration name the new readings once they carry the metadata of 4.9.1. A client that validates against a copy of the JSON Schema needs the new one,
  for the key `also` of `alternate`.
  **4.9.0 is not the last version before 5.0.0.** Its notice said so, and its entry below still does. Short versions 4.9.x come first, each with what owners of installations have just proved. 5.0.0 has no date;
  what it will change is still the list given for 4.9.0, and [what waits for 5.0.0](https://github.com/aghulas/weishaupt-ebus/blob/main/docs/archive/major-5.0.0.md) keeps it up to date.
- **New in 4.9.0, compatible with 4.8.0:** nothing public is renamed, retyped or removed. **97 settings that were read only can be written**: of the system manager (`ka`), the room units (`fs1`, `fs2`, `fs3`) and the
  heating modules (`em2`, `em3`). Each was changed on one installation, read back changed and set back on 2026-12-27; the list is under "What can be written". As before, a write needs ebusd with the run-time checksum and the
  source address `ff`; most of the 97 also need the level `install`. ebusd refuses a value outside the range, which is that of the vendor service tool.
  **Clients:** use Weishaupt2MQTT with bridge 0.7.0 and ha-weishaupt 2.17.0. Older ones read everything as before, but refuse to write eleven of the 97: `LegionellaStartTime` (`ka`, `fs1`, `fs3`), `OperatingMode` (`ka`, `fs1`, `fs3`,
  `em2`, `em3`), `DHWLoadingPriority`, `OutputMFA1Function` and `OutputVAFunction` (`ka`). A client that validates against a copy of the JSON Schema needs the new one, for the key `write.values`.
  **Four settings change more than themselves.** `HeatingCircuitType` resets the slope and can change the maximum flow temperature: read both before, check them after. `OperatingMode` of `ka` acts on all heating circuits.
  `OperatingMode` of a room unit set to `Standby` and back clears the years of its holiday period: write them again afterwards. `InputH1Function` of a room unit acts within seconds when its contact is closed.
  **On a first WCM-KA do not write `InputH1Function`**: its numbers mean something else there, and ebusd does not tell the managers apart.
  **Room unit for circuits 1 and 2:** eleven settings of `fs2` are those of `fs1`; they are read on both and written on `fs1`.
  **French label:** `CirculationRequest` is now "Demande de bouclage".
  **5.0.0 comes next, and 4.9.0 is the last version before it.** 5.0.0 changes names and values that have been kept so far. Planned, each only if its proof is complete:
  the settings P11, P13 to P17 and P46 of the oil boiler WTC-OB show a name instead of a number; `BurnerRunning` of the WTC-A status gets a name that fits what it shows (it is off while the burner heats hot water); in
  hidden or unnamed fields, `Ukn2` of `PowerDemand` becomes `Action`, `Ukn2_8` of the WTC-A status `Error`, and `HcMode` gives the hot-water setpoint in force, which moves its later fields by one place; the metadata drops
  `wtc-gb-faults` from the lists of the system manager's fault fields.
  **Before installing 5.0.0, update the bridge and the integration**: Weishaupt2MQTT with bridge 0.7.0 and ha-weishaupt 2.17.0, or later, accept it; older ones do not. ebusd and the metadata must then be of the same release. Nothing has to be done for 4.9.0. The list: [what waits for 5.0.0](https://github.com/aghulas/weishaupt-ebus/blob/main/docs/archive/major-5.0.0.md).
- **New in 4.8.0, compatible with 4.7.1 except for a WTC-A 02.16:** nothing public of the Weishaupt files is renamed or removed, and no write is added. `UserSettings` (03.15, 12.00) and
  `AutomatFanSpeed` (03.15), hidden until now, become public with fewer fields: see below. The Home Assistant
  integration connected directly to ebusd must be 2.14.0 or later, as for 4.7.1. The MQTT bridge with the ebusd it brings along is not concerned; one connected to another
  ebusd needs the same release on both sides: until then 54 settings (setpoints, flow limits, holiday dates, manager settings) are read only.
  **Fixed:** a setting without a value gave a range error, which BoomWizardry reported for a room unit; it reads `-` now, and so do the same settings of the system manager and the heating modules.
  For this these settings change type from `UIN` to `SIN`, which is why an integration connected directly to ebusd must be 2.14.0 or later: an older one drops them.
  **Gas boilers WTC-A, software 02.16:** new file `08.w.ga216.SW0216` in place of upstream's `08..hc`, whose reads and writes disappear for this boiler. `UserSettings` is
  public, the rest hidden (see "Known limits"). The metadata has a new device type for it, `gas_boiler_a_early`, without fault labels, since its fault numbers differ: a client that
  validates against a copy of the JSON Schema needs the 4.8.0 one.
  **Gas boilers WTC-A, software 03.15:** from the readings of BoomWizardry, the actual fan speed (I23), the signal of the heating pump (`AutomatPumpSignal`, no measured speed) and its
  range (`AutomatPumpSignalRange`: P42 and P43) are public. The set fan speed is no longer read. The burner load `AutomatLoad`, one panel comparison (I11), is public for boilers 2 to 5; at `08`, where `Status` gives the load
  already, it is a second path at the level `service`.
  **Software 03.15 and 12.00:** `UserSettings` is public, read only: summer/winter changeover and room setpoints, the hot-water setpoint on 03.15, the flow setpoints on 12.00, for the boiler at `08`. The flow setpoints on 03.15,
  the hot-water setpoint on 12.00 and the summer/winter flag, which the hidden message had, are left out: the vendor service tool was not seen to send them. Home Assistant
  discovery may offer them as new entities.
  **Holiday dates that are not set, room units:** the vendor service tool writes 0 when the dates are cleared; ebusd would have refused that 0 as out of range and now shows it.
  Not yet seen on a real unit. Over MQTT the value is the number 0: no date. What can be written stays.
  **Room units, level `service`, read only:** `DHWSetValue` (hot-water setpoint in force) and `CirculationRequest` (3 off, 4 on), second paths to `PowerDemand`, from the readings of BoomWizardry. A unit 96.22 that
  handles the hot water itself gave values; a unit 27.26 behind a system manager gave none and reads `-`. Whether the role or the software decides is not known.
  **Hidden, read only:** the fifth place of the boiler sequences (`ka`), the screed drying programme of the room units
  and 25 more reads of the remote control WCM-FB (`fs1`, `fs2`).
- **Since 4.0.0, access levels (breaking).** The 41 installer settings are written only by an
  ebusd client granted `install` (`--accesslevel=install`; Home Assistant discovery also needs
  `filter-level = ^$|install`); reading them needs nothing. 41 read-only hypothesis messages
  are in the archive at `NOT_YET_CONFIRMED`, hidden unless granted (see "Hypotheses"). In the
  metadata the room units' holiday dates and level are a comfort setting (the MQTT bridge takes
  them on `<circuit>/set`, no longer on `installer/set`), and the system manager's
  `DHWSetpoint` is a regulation setting behind the installer switch; new optional keys
  `write.level` and `level`. Clients that accept definitions below 4.0 only (Home Assistant
  integration up to 2.6.0, MQTT bridge up to 0.4.7) need their next release: the add-on
  Weishaupt2MQTT 0.6.0 (bridge 0.5.0) and the integration 2.7.0. The test channel
  ends here: its hypotheses are in this release. Polish and Italian: an archive each (`-pl`,
  `-it`) and labels in the metadata file (`languages` gains `pl` and `it`), proposed.
  A new read-only file for the gas automat with software 03.06, `08.w.ga306.SW0306` (from
  4.0.0-rc.3; see "Known limits").
- **Older versions.** Not repeated here; the full text of every version up to 4.11.0 is in
  [`docs/archive/changelog-2026.md`](https://github.com/aghulas/weishaupt-ebus/blob/main/docs/archive/changelog-2026.md). Names, types or units a client uses changed in 2.0.0, 3.0.0, 3.1.0, 3.2.0, 3.7.0, 3.9.0, 4.0.0 and 4.7.0: coming
  from an older version, read those entries first.

Source: branch `weishaupt` of https://github.com/aghulas/ebusd-configuration at @COMMIT@
(TypeSpec, `src/wolf`). How each definition was established:
[`evidence/`](https://github.com/aghulas/weishaupt-ebus/tree/main/evidence) of the workbench. The definitions are proposed to the official ebusd
configuration as well; this archive lets them be used meanwhile.

## Contributors

Besides the owner of the test installation, these people contributed earlier work, and data and
reviews from their own installations; what they provided is marked as third-party data in the
[`evidence/`](https://github.com/aghulas/weishaupt-ebus/tree/main/evidence) of the workbench:

- [J0EK3R](https://github.com/J0EK3R): the 2016–2018 ebusd files for WTC boilers
  ([ebusd-configuration-weishaupt](https://github.com/J0EK3R/ebusd-configuration-weishaupt))
  that most Weishaupt setups started from, and the check byte of the Weishaupt requests
  (CRC-8, polynomial `0x5C`), found on the FHEM forum in January 2017; every request of
  these definitions uses it; and the answer of a WTC 15-A (automat software 02.16) that the
  file for this software rests on.
- [francisdb](https://github.com/francisdb): reads and checks on an oil boiler WTC-OB 35-B
  (automat software 05.20) against its panel, which the WTC-OB file rests on, and a review of
  the Dutch terms against the vendor's Dutch WTC-OB manual
  ([issue 2](https://github.com/aghulas/weishaupt-ebus/issues/2)).
- [turbolooser](https://github.com/turbolooser): the captures of a WTC 25-A with a WCM-FS
  published with [ebus2mqtt](https://github.com/turbolooser/ebus2mqtt), the identification of
  `f6`, heat-demand and memory-block samples, compared with these definitions
  ([issue 1](https://github.com/aghulas/weishaupt-ebus/issues/1)); the memory blocks and display
  values the file for automat software 03.15 rests on.
- [ThomasPietrzak](https://github.com/ThomasPietrzak): the scan answers and a status
  broadcast of a second WTC 25-A (automat software 03.15) with its display values, which showed
  byte 6 of the status to be a temperature in half degrees, and the reads of a WRSol 2.0 solar
  controller compared with its display (temperatures, yields, pump speeds, collector power),
  which the WRSol file rests on; and the version register of two room units WCM-FS 96.33 and
  of a heating module 23.05, which tells one from the other
  ([issue 8](https://github.com/aghulas/weishaupt-ebus/issues/8)).
- [Acemach1ne](https://github.com/Acemach1ne): the captures of a WTC 15-A (automat software
  03.15) with a WCM-FS, and the reading of the room unit's `HcMode` telegram that showed its
  setpoint and room temperature to sit one byte later than defined
  ([issue 3](https://github.com/aghulas/ebusd-configuration/issues/3)).
- [EOSSCHFRE](https://github.com/EOSSCHFRE): the first installation report, from an oil
  boiler WTC-OB 18-B H-O (automat software 05.20) with WCM-FS room units, a WCM-EM and no system
  manager, which became a bench profile and showed the service counter apart from the burner
  hours and the oil automat's fault codes in its fault history
  ([issue 9](https://github.com/aghulas/weishaupt-ebus/issues/9)).
- [BoomWizardry](https://github.com/BoomWizardry): the memory blocks of a WTC 25-A (automat
  software 03.15) compared with its recorded settings and its panel, 28 installer settings, which
  showed how a service interval switched off is stored; and its live values and counters read beside the
  panel with the burner off and in operation, which confirmed ten of them; and the report that a
  room unit WCM-FS 96.22 reads 32768 for a value it does not hold, with the right guess why
  ([issue 21](https://github.com/aghulas/weishaupt-ebus/issues/21)); and three captures of a hot-water
  push on that unit, which showed what the heat demand says meanwhile, what P609 times, and two registers
  that hold the setpoint and the circulation request
  ([issue 1 of the integration](https://github.com/aghulas/ha-weishaupt/issues/1)); and two more registers of the
  unit, its clock and the flow temperature of the boiler ([issue 21](https://github.com/aghulas/weishaupt-ebus/issues/21)).
- [DanielKnoop](https://github.com/DanielKnoop): the scan result of a WRSol 2.40 solar
  controller (software 2422) at `fc` and a file of its values
  ([ebusd-configuration-weishaupt](https://github.com/DanielKnoop/ebusd-configuration-weishaupt)),
  compared with the vendor's RAM map, which the identification of the WRSol 2.40 file rests on;
  and notes on the parameter block of a WTC 15-A (automat software 03.06), compared with the
  vendor's parameter table, then the definitions of eight more of its installer settings; and
  the room sensor correction of a WCM-FB remote control (software 96.34), the collector power
  and error words of the WRSol 2.40, and the total burner starts and hours of the WTC 15-A.
- [kneschi2](https://github.com/kneschi2): the scan result of a second WRSol 2.40 solar
  controller (software 2422) at `fc` and a file of its values
  ([issue 635](https://github.com/john30/ebusd-configuration/issues/635)), compared with the
  vendor's RAM map and with the first 2422 file, which the identification of the WRSol 2.40
  file rests on.
- [B-o-r-i-s-M](https://github.com/B-o-r-i-s-M): the scan answers of an oil boiler WTC-OB 18-B
  (automat software 05.10, the second software on record for the WTC-OB file) and its flow
  temperature read against the panel's i30, compared with these definitions; then, beside his panel,
  the statistics memory of software 05.10 (service counter, oil consumption, burner hours and starts,
  confirmed in 4.1.0) and the counter, operating phase and flame registers that became alternate
  paths in 4.1.0, and the grouped reads of the three counter pairs, alternate paths in 4.2.0 ([issue 2](https://github.com/B-o-r-i-s-M/Weishaupt-WTC-OB-ebusd-Home-Assistant/issues/2)).
- [RobinSkoge](https://github.com/RobinSkoge): the first reads of the memory of a WTC 15-A with
  automat software 12.00, compared with its status broadcast, which corrected the description of
  the status bit `burnerrunning`; then the raw bytes of 15 hours in heating and hot water, and its stored settings
  beside the panel, which confirmed 29 of them, the flue gas temperature and the changeover valve
  ([issue 17](https://github.com/aghulas/weishaupt-ebus/issues/17)).
- [guido4096](https://github.com/guido4096): the scan answers and two bus logs of a WTC-60
  (automat software 12.00) with three mixed circuits and a WCM-COM, which became a bench profile;
  the first answers of a module at `53`; the module that answers at `1c` for a circuit without room
  unit; and the writes of a WCM-COM with its address
  ([issue 18](https://github.com/aghulas/weishaupt-ebus/issues/18)).
- [rouzbeh](https://github.com/rouzbeh): the absence button of a heat pump's room unit (software 380.02) with the register that
  follows it, its check-byte tests, and the list of our room-unit registers that answer there
  ([pull request 1](https://github.com/rouzbeh/ebusd-configuration/pull/1)).

## Checked with

- ebusd: @EBUSD@ and the official 26.1 (`--checkconfig`: @COUNT@ messages, no error)
- TypeSpec library: @LIB@
