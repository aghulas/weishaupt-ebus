# Changelog

What each version of the definitions changes for you, in a line or two. In full: the notice of each [release](https://github.com/aghulas/ebusd-configuration/releases) and, up to 4.11.0, [docs/archive/changelog-2026.md](docs/archive/changelog-2026.md).

A new first number means that names or types change. Every 4.x can replace the 4.x before it, except where a line says **check**.

## 5.x

- **5.1.0** (not released): each heating circuit says whether its room unit releases the hot water, and the modules of circuits 2 and 3 show the outputs their room unit commands. Read only. **Check**: with the integration connected directly to ebusd, update it first (2027.1.6), or it leaves `HcMode` out (pump, mixer and flow temperature of the circuits). Through the bridge, nothing to do.
- **5.0.1** (2027-01-02): five readings for the room unit of a heat pump that identifies as software 8002 (room temperature, setpoints, hot-water setpoint), read only. Nothing else changes.
- **5.0.0** (2027-01-02): 30 stored settings of a WTC-GB can be written through the bridge, off by default; the boiler boost offset, the input H1 of the modules and the order of two boilers too. Names and values that were wrong or bare numbers change, on gas boilers WTC-A, oil boilers WTC-OB, and in two messages between the devices. **Check**: update the bridge (2027.1.1) and the integration (2027.1.3) first, then take ebusd's files and the metadata of the same version.

## 4.x

- **4.13.1** (2027-01-01): the descriptions of two settings of the system manager (532, 534) say that they have no value while the boiler sequence is fixed. Nothing else changes.
- **4.13.0** (2027-01-01): flue gas temperature and changeover valve of the WTC-A 12.00, and its stored settings confirmed at the display by an owner. The metadata names the three settings a write trial may be made on. **Check** if you validate the file against your own copy of the schema: take the new one.
- **4.12.1** (2026-12-31): I40, I41 and P42 of the WTC-A 03.15 confirmed at the display by an owner. The user settings of that boiler now say that they are its own, not those of the remote control.
- **4.12.0** (2026-12-31): questions an owner can answer by looking at a display, for the page Checks of the integration. Metadata only. **Check** if you validate the file against your own copy of the schema: take the new one.
- **4.11.0** (2026-12-31): a solar controller WCM-SOL 42.41 no longer gets the settings of a system manager. New readings on the WTC-GB (outside sensor configured), the WTC-A 03.15 (I40, I41) and the WTC-A 02.16. **Check** if you wrote a setting on a WCM-SOL.
- **4.10.1** (2026-12-30): a missing sensor can be told from a temperature in four more readings. Metadata only.
- **4.10.0** (2026-12-28): the minimum pump speed (P42) of a WTC-A 03.15 can be written, at a level of its own. The write rests on one owner's report.
- **4.9.3** (2026-12-28): the hot-water switching differential of the room units can be written.
- **4.9.2** (2026-12-28): the flow temperature of the boiler, as the room unit holds it.
- **4.9.1** (2026-12-28): cycle lock, changeover valve and hot-water demand of the WTC-A 03.15.
- **4.9.0** (2026-12-27): 97 more settings of the system manager, the room units and the heating modules can be written. **Check** automations on `ka/InputH1Function`: two choices change name.
- **4.8.0** (2026-12-26): a setting without a value reads "no value". The WTC-A 02.16 has its own file. **Check** if you have one: the reads and writes of the former file are gone.
- **4.7.1** (2026-12-26): no more 32768 or 3276.8 for a register without a value. Fault codes of the WTC-A. The integration connected directly to ebusd needs 2.14.0.
- **4.7.0** (2026-12-25): a fifth boiler, cascades of WTC-A and WTC-OB, room units of circuits 5 to 8. **Check**: a few reads of 4.5.0 and 4.6.0 that no device had answered are hidden again.
- **4.6.0** (2026-12-24): most stored settings of the WTC-A, hot-water settings of modules and room units, read only.
- **4.5.0** (2026-12-24): heating circuit 4, collector power of the WRSol 2.40.
- **4.4.0** (2026-12-24): room sensor correction of the remote control WCM-FB, by DanielKnoop.
- **4.3.0** (2026-12-24): 21 more installer settings can be read, on the WTC-GB and the WTC 15-A 03.06.
- **4.2.0** (2026-12-23): 42 hidden readings become public.
- **4.1.0** (2026-12-22): second paths to known values, at the level `service`.
- **4.0.0** (2026-12-21), **breaking**: installer settings are written only with the ebusd level `install`; unproven readings are hidden behind `NOT_YET_CONFIRMED`. Polish and Italian. First file for the WTC 15-A 03.06.

## Before 4.0

- **3.x** (2026-12-15 to 2026-12-19): WTC-A 12.00 and 03.15, WRSol, up to four boilers and eight circuits. **Breaking**: names of the boiler status in 3.0.0; `fluegastemp` gone in 3.1.0; two pressure names of the WTC-OB in 3.2.0; the circuit `sol` becomes `wrsol` in 3.7.0; `ErrorId` becomes `HistorySelector` in 3.9.0.
- **2.x** (2026-11-29 to 2026-12-15): oil boiler WTC-OB, German and Dutch. **Breaking**: `SwitchOnRuntime` in minutes.
- **1.x** (2026-11-22 to 2026-11-28): first stable names, metadata, fault codes.
- **0.x** (2026-11-17 to 2026-11-22): first versions.
