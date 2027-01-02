# weishaupt-ebus

Workbench for eBUS message definitions of Weishaupt heating systems for
[ebusd](https://github.com/john30/ebusd): they are published from a fork and proposed to the
official project in parallel.

![Weishaupt eBUS Ecosystem](docs/images/architecture.svg)

**In Home Assistant**, the recommended way is the MQTT bridge
[weishaupt2mqtt](https://github.com/aghulas/weishaupt2mqtt): one add-on (**Weishaupt2MQTT**, from
the add-on repository `https://github.com/aghulas/ha-addons#weishaupt`) that holds ebusd, the
definitions and guarded writes, and publishes the heating system on MQTT; the integration
[ha-weishaupt](https://github.com/aghulas/ha-weishaupt) turns that into devices and entities. Start
with the bridge's README: it gives the installation, the checks, how to write a setting and how to
undo, and its limits. Nothing has to be downloaded from here for that way (integration 1.5.0 or
later; earlier versions create their entry against an ebusd add-on only).

**To use the definitions with ebusd alone**, go to the latest release
[weishaupt-5.1.0](https://github.com/aghulas/ebusd-configuration/releases/tag/weishaupt-5.1.0)
of the fork: its notice (also the `README.md` inside each archive) explains how to install them
with ebusd or the Home Assistant ebusd add-on, how to write settings, and their limits. From 1.0.0
the message and field names, types and the metadata structure are stable (they change only with a
new first number): 4.0.0 was a major release adding ebusd access levels (`install` on installer
settings, `NOT_YET_CONFIRMED` on hypotheses; see the changelog); the Home Assistant integration
reads it from 2.7.0 and the MQTT bridge from 0.5.0. A stock ebusd 26.1 writes the settings published here end to end (they are all
on non-boiler controllers, which take a placeholder checksum); the write-capable build is for the
composite reads, not required to write. Problems and reports from
other installations: [issues](https://github.com/aghulas/weishaupt-ebus/issues) of this repository, or
[issues](https://github.com/aghulas/ebusd-configuration/issues) of the configuration fork, where the
releases are.

The definitions cover Weishaupt WTC condensing boilers and their Kromschröder WCM controllers:
the system manager (WCM-KA, also called cascade manager), the heating modules (WCM-EM) and the
room units (WCM-FS). They are developed and checked on one installation: two WTC-GB 250 boilers
in cascade, a WCM-KA 3.0, two WCM-EM heating modules and two WCM-FS room units (one addressed for
heating circuits 1 and 2), three heating circuits.

## What is here

- `docs/plan.md` — current state, roadmap, conventions (index in `docs/README.md`)
- `CHANGELOG.md` — release history in short; in full up to 4.11.0 in `docs/archive/changelog-2026.md`
- `docs/upstream-checklist.md` — what a change must satisfy before it enters the fork or is proposed upstream
- `docs/discoveries.md` — findings from the field that are not yet in definitions
- `evidence/` — how each definition was established, and `evidence/fixtures.toml`
- `docs/reference/companion-contract.md` — the metadata and fixtures files released with the definitions
- `docs/reference/mqtt-contract.md` — the MQTT topics and payloads of the bridge `weishaupt2mqtt`
- `schemas/` — JSON Schemas (Draft 2020-12) for metadata (schema 1) and fixtures (schema 2)
- `scripts/` — setup, checks (commit hygiene, format, compile, `ebusd --checkconfig`, translations, metadata, fixtures, schema validation), integration worktree check, release archive
- `tests/` — unit tests for the workbench scripts and schemas
- `AGENTS.md` — instructions for coding agents working in this repository

The definitions themselves are not here. They are written in TypeSpec on the `weishaupt` branch
of a fork of [ebusd-configuration](https://github.com/john30/ebusd-configuration), from which
releases are published and upstream pull requests are cut on demand.

## Releases

| Release | Content |
|---|---|
| [weishaupt-5.1.0](https://github.com/aghulas/ebusd-configuration/releases/tag/weishaupt-5.1.0) (latest; **breaking** since 5.0.0: names and values change on the gas boilers WTC-A, the oil boilers WTC-OB and in two messages between the devices; ebusd and the metadata file must be of the same release; see the notice and [CHANGELOG.md](CHANGELOG.md)) | the definitions: compiled ebusd CSV in English, French, German, Dutch, Polish and Italian with the installation notice, and the metadata file (labels in six languages, heating curves); read by the bridge from 0.7.0 and the integration from 2.17.0. The versions that carry it and write the settings of a boiler WTC-GB, bridge and add-on 2027.1.1 and integration 2027.1.3, were released the same day |
| [weishaupt-4.13.1](https://github.com/aghulas/ebusd-configuration/releases/tag/weishaupt-4.13.1) (last of 4.x; compatible with 4.0 to 4.13.0 but for a few entries, see [CHANGELOG.md](CHANGELOG.md)) | definitions with ebusd access levels, in six languages; requires integration 2.7.0+ (2.14.0+ when it is connected directly to ebusd) and bridge 0.5.0+ (add-on 0.7.0+); earlier clients stay on 3.9.0 (2.5.1 for pre-3.x) |
| [weishaupt-3.9.0](https://github.com/aghulas/ebusd-configuration/releases/tag/weishaupt-3.9.0) (last of 3.x, for clients before 4.0) | definitions without access levels, in English, French, German and Dutch (integration 2.1.0–2.6.0, bridge 0.2.1–0.4.7) |
| [weishaupt-2.5.1](https://github.com/aghulas/ebusd-configuration/releases/tag/weishaupt-2.5.1) (last of 2.x, for clients before 3.x) | the definitions: compiled ebusd CSV in English, French, German and Dutch with the installation notice, and the metadata file the Home Assistant integration reads (integration 1.6.0 and later, bridge 0.1.5 and later read the 2.x files) |
| [ebusd v26.1-weishaupt.3](https://github.com/aghulas/ebusd/releases/tag/v26.1-weishaupt.3) | ebusd with the run-time checksum (john30/ebusd#1825), composite reads and IDs longer than 7 bytes; it computes the checksum, but a stock ebusd 26.1 writes the settings here end to end, so it is not required for writing; two static executables. For Home Assistant the same build is the add-on "eBUSd (Weishaupt CRC)": add `https://github.com/aghulas/ha-addons#weishaupt` in the add-on store (that form is for the store only; to read it in a browser, open [`/tree/weishaupt`](https://github.com/aghulas/ha-addons/tree/weishaupt)) |
| [weishaupt2mqtt](https://github.com/aghulas/weishaupt2mqtt) 2027.1.3 (definitions 5.1.0), reads the definitions 2.x–5.x | the MQTT bridge: ebusd v26.1-weishaupt.3, the definitions and the write guards in one container; a Home Assistant add-on (**Weishaupt2MQTT**, same add-on repository as above) or a Docker image built from the repository; topics in `docs/reference/mqtt-contract.md` |
| [ha-weishaupt](https://github.com/aghulas/ha-weishaupt/releases) 2027.1.6 (definitions 5.1.0) | the Home Assistant integration, over the MQTT bridge or over ebusd; accepts 5.x from 2.17.0, 4.x from 2.7.0 (3.x from 2.0.0, 2.x from 1.6.0), in six languages |
| [ebus-typespec 0.31.0-weishaupt.6](https://github.com/aghulas/ebus-typespec/releases/tag/v0.31.0-weishaupt.6) | library build with the `@crc`, `@wcrc` and `@fills` decorators and the bit-field types these definitions use, needed only to compile the definitions from source |

## Open pull requests

| Pull request | Subject |
|---|---|
| [john30/ebusd#1825](https://github.com/john30/ebusd/pull/1825) | CRC calculated at runtime for Weishaupt memory and register messages |
| [john30/ebusd-configuration#717](https://github.com/john30/ebusd-configuration/pull/717) | Kromschröder/Weishaupt WTC read definitions in `src/wolf` |
| [john30/ebus-typespec#8](https://github.com/john30/ebus-typespec/pull/8) | `@crc` and `@wcrc` decorators for message IDs with a leading CRC-8 |

## Getting started

```sh
scripts/setup.sh   # clones the forks under repos/
scripts/check.sh   # commit hygiene, format check, compile, ebusd --checkconfig, i18n, metadata, fixtures
scripts/integrate.sh   # checks `weishaupt` in a clean worktree (out/integration); jobs, timing and caches: docs/reference/check.md
scripts/release.sh <version>   # builds reproducible CSV archives, JSON assets and checksums under out/release/
python3 -m unittest discover -s tests -v   # unit tests for workbench scripts and schemas
```

Requires Node.js (LTS major pinned in `.nvmrc`), Docker and the GitHub CLI.

## Related

- [weishaupt2mqtt](https://github.com/aghulas/weishaupt2mqtt) — the MQTT bridge (ebusd, definitions and guarded writes in one add-on or container)
- [ha-weishaupt](https://github.com/aghulas/ha-weishaupt) — Home Assistant integration built on these definitions, over the bridge or over ebusd
- [ha-addons, branch `weishaupt`](https://github.com/aghulas/ha-addons/tree/weishaupt) — the fork ebusd add-on (run-time checksum and composite-read distribution)

## Contributors

Besides the owner of the test installation, these people contributed earlier work, and data and
reviews from their own installations; what they provided is marked as third-party data in
`evidence/`:

- [@J0EK3R](https://github.com/J0EK3R): the 2016–2018 ebusd files for WTC boilers
  ([ebusd-configuration-weishaupt](https://github.com/J0EK3R/ebusd-configuration-weishaupt))
  that most Weishaupt setups started from, and the check byte of the Weishaupt requests
  (CRC-8, polynomial `0x5C`), found on the FHEM forum in January 2017; every request of
  these definitions uses it; and the answer of a WTC 15-A (automat software 02.16) that the
  file for this software rests on.
- [@francisdb](https://github.com/francisdb): reads and checks on an oil boiler WTC-OB 35-B
  (automat software 05.20) against its panel, which the WTC-OB file rests on, and a review of
  the Dutch terms against the vendor's Dutch WTC-OB manual
  ([issue 2](https://github.com/aghulas/weishaupt-ebus/issues/2)).
- [@turbolooser](https://github.com/turbolooser): the captures of a WTC 25-A with a WCM-FS
  published with [ebus2mqtt](https://github.com/turbolooser/ebus2mqtt), the identification of
  `f6`, heat-demand and memory-block samples, compared with these definitions
  ([issue 1](https://github.com/aghulas/weishaupt-ebus/issues/1)); the memory blocks and display
  values the file for automat software 03.15 rests on.
- [@ThomasPietrzak](https://github.com/ThomasPietrzak): the scan answers and a status
  broadcast of a second WTC 25-A (automat software 03.15) with its display values, which showed
  byte 6 of the status to be a temperature in half degrees, and the reads of a WRSol 2.0 solar
  controller compared with its display (temperatures, yields, pump speeds, collector power),
  which the WRSol file rests on; and the version register of two room units WCM-FS 96.33 and
  of a heating module 23.05, which tells one from the other
  ([issue 8](https://github.com/aghulas/weishaupt-ebus/issues/8)).
- [@Acemach1ne](https://github.com/Acemach1ne): the captures of a WTC 15-A (automat software
  03.15) with a WCM-FS, and the reading of the room unit's `HcMode` telegram that showed its
  setpoint and room temperature to sit one byte later than defined
  ([issue 3](https://github.com/aghulas/ebusd-configuration/issues/3)).
- [@EOSSCHFRE](https://github.com/EOSSCHFRE): the first installation report, from an oil
  boiler WTC-OB 18-B H-O (automat software 05.20) with WCM-FS room units, a WCM-EM and no system
  manager, which became a bench profile and showed the service counter apart from the burner
  hours and the oil automat's fault codes in its fault history
  ([issue 9](https://github.com/aghulas/weishaupt-ebus/issues/9)).
- [@BoomWizardry](https://github.com/BoomWizardry): the memory blocks of a WTC 25-A (automat
  software 03.15) compared with its recorded settings and its panel, 28 installer settings, which
  showed how a service interval switched off is stored; and its live values and counters read beside the
  panel with the burner off and in operation, which confirmed ten of them; and the report that a
  room unit WCM-FS 96.22 reads 32768 for a value it does not hold, with the right guess why
  ([issue 21](https://github.com/aghulas/weishaupt-ebus/issues/21)); and three captures of a hot-water
  push on that unit, which showed what the heat demand says meanwhile, what P609 times, and two registers
  that hold the setpoint and the circulation request
  ([issue 1 of the integration](https://github.com/aghulas/ha-weishaupt/issues/1)); and two more registers of the
  unit, its clock and the flow temperature of the boiler ([issue 21](https://github.com/aghulas/weishaupt-ebus/issues/21)).
- [@DanielKnoop](https://github.com/DanielKnoop): the scan result of a WRSol 2.40 solar
  controller (software 2422) at `fc` and a file of its values
  ([ebusd-configuration-weishaupt](https://github.com/DanielKnoop/ebusd-configuration-weishaupt)),
  compared with the vendor's RAM map, which the identification of the WRSol 2.40 file rests on;
  and notes on the parameter block of a WTC 15-A (automat software 03.06), compared with the
  vendor's parameter table, then the definitions of eight more of its installer settings; and
  the room sensor correction of a WCM-FB remote control (software 96.34), the collector power and error words of the
  WRSol 2.40, and the total burner starts and hours of the WTC 15-A.
- [@kneschi2](https://github.com/kneschi2): the scan result of a second WRSol 2.40 solar
  controller (software 2422) at `fc` and a file of its values
  ([issue 635](https://github.com/john30/ebusd-configuration/issues/635)), compared with the
  vendor's RAM map and with the first 2422 file, which the identification of the WRSol 2.40
  file rests on.
- [@B-o-r-i-s-M](https://github.com/B-o-r-i-s-M): the scan answers of an oil boiler WTC-OB 18-B
  (automat software 05.10, the second software on record for the WTC-OB file) and its flow
  temperature read against the panel's i30, compared with these definitions; then, beside his panel,
  the statistics memory of software 05.10 (service counter, oil consumption, burner hours and starts,
  confirmed in 4.1.0) and the counter, operating phase and flame registers that became alternate
  paths in 4.1.0, and the grouped reads of the three counter pairs, alternate paths in 4.2.0 ([issue 2](https://github.com/B-o-r-i-s-M/Weishaupt-WTC-OB-ebusd-Home-Assistant/issues/2)).
- [@RobinSkoge](https://github.com/RobinSkoge): the first reads of the memory of a WTC 15-A with
  automat software 12.00, compared with its status broadcast, which corrected the description of
  the status bit `burnerrunning`; then the raw bytes of 15 hours in heating and hot water, and its stored settings
  beside the panel, which confirmed 29 of them, the flue gas temperature and the changeover valve
  ([issue 17](https://github.com/aghulas/weishaupt-ebus/issues/17)).
- [@guido4096](https://github.com/guido4096): the scan answers and two bus logs of a WTC-60
  (automat software 12.00) with three mixed circuits and a WCM-COM, which became a bench profile;
  the first answers of a module at `53`; the module that answers at `1c` for a circuit without room
  unit; and the writes of a WCM-COM with its address
  ([issue 18](https://github.com/aghulas/weishaupt-ebus/issues/18)).
- [@rouzbeh](https://github.com/rouzbeh): the absence button of a heat pump's room unit (software 380.02) with the register that
  follows it, its check-byte tests, and the list of our room-unit registers that answer there
  ([pull request 1](https://github.com/rouzbeh/ebusd-configuration/pull/1)).

## License

GPL-3.0, like the upstream ebusd-configuration repository. See `LICENSE`.
