# Plan

State verified on 2027-01-02 (release `weishaupt-5.1.0`). When this file and a repository disagree, the repository is right: correct this file. Release history is in `CHANGELOG.md`; earlier milestones are in [archive/](archive/).

## Current state

### Repositories and releases

| Repository | Branch / tag | Content |
|---|---|---|
| `aghulas/ebusd-configuration` | `weishaupt` (`weishaupt-5.1.0`, 2027-01-02) | Unified `src/wolf/` + `tem/` definitions (`src/main.tsp`), `src/{fr,de,nl,pl,it}.yaml`, `metadata/weishaupt.toml`, library pin `v0.31.0-weishaupt.6`, access levels `install` / `NOT_YET_CONFIRMED` |
| `aghulas/ebus-typespec` | `weishaupt` (`v0.31.0-weishaupt.6`); `wcrc-decorator` `75c7d58` | `@crc`, `@wcrc`, `@fills`, `BI0_3`, `BI0_4`, `BI0_5`, `BI4_2`, `BI4_4`, `BI6_2` |
| `aghulas/ebusd` | `weishaupt` (`v26.1-weishaupt.3`); `crc` `492867d9` | Run-time `[WCRC]` register checksum + extension (`crc`, `fills`, IDs > 7 bytes) |
| `aghulas/weishaupt2mqtt` | `v2027.1.3` (add-on `2027.1.3`) | All-in-one MQTT bridge, definitions 5.1.0, `install` & `boiler` guards |
| `aghulas/ha-weishaupt` | `v2027.1.6` | Home Assistant integration, definitions 5.1.0 in 6 languages |

### Version numbers (decided 2026-12-31)

- **Definitions**: `<major>.<minor>.<patch>` (clients accept 0.6 to 5.x).
- **Integration, bridge and add-on**: `<year>.<month>.<n>` from `2027.1.0` onward (bridge and add-on share one number).

### Open pull requests

| Pull request | Branch | Status |
|---|---|---|
| [john30/ebusd-configuration#717](https://github.com/john30/ebusd-configuration/pull/717) | `aghulas:weishaupt-pr` `4cd5a54` | Open, mergeable, no review yet |
| [john30/ebusd#1825](https://github.com/john30/ebusd/pull/1825) | `aghulas:crc` `492867d9` | Open, mergeable, no review yet |
| [john30/ebus-typespec#8](https://github.com/john30/ebus-typespec/pull/8) | `aghulas:wcrc-decorator` `75c7d58` | Open, mergeable, no review yet |

Also posted (2026-11): `john30/ebusd#1814` (arbitration data point) and `john30/ebusd-configuration#616` (coordination with `J0EK3R/ebusd-configuration-weishaupt`). Upstream topic branches (`upstream/<topic>`) are cut on demand from `weishaupt` ([upstream-topics.md](upstream-topics.md)).

### Library forks maintenance

- Rebase `aghulas/ebusd` and `aghulas/ebus-typespec` within ~1 week of an upstream release (`v<upstream>-weishaupt.1`), keeping one topic per commit; publish library releases as normal GitHub releases (not pre-releases).
- Keep both `crc` column and `[WCRC]` comment marker (both clients still rely on `[WCRC]`).

---

## Open

### Candidates after 5.1.0

- **`OutputCommand`**: why the room units left it at 0 in normal heating here and not in spring 2026 ([record](../evidence/boiler-room-readings-2026-12-23.md)); **`DHWRelease`**: a tank charge watched beside it ([record](../evidence/em-hcmode.md)).
- **No rename**: `StorageTemp`, until its sensor is known.
- **Field checks** ([design](archive/design-field-checks.md)): tool 4 (write trial) released in `4.13.0` / `2027.1.2`, not yet tried on real devices (first trial planned on `fs3/RoomNormalTemp`).
- **Value lists on published numbers**: WTC-OB `P19`, `P21`, `P38`, `P40`, `P71`; `BuildingType` (`P21`) in `ga12`, `ga306`, `ga315`, `ga216`.
- **Labels**: `(P32)` and `(P34)` on `FlowDifferential` and `ShortCycleLock` of `bc1`.

### Boiler & automat open items

- **WTC-GB memory writes**: 25 settings written & restored on real boiler (`P14`–`P15`, `P18`, `P20`, `P23`, `P30`–`P32`, `P34`, `P36`–`P38`, `P40`–`P51`, `P70`); `P13`, `P16`, `P17`, `A14`, `A33` remain `not-tried`. Next: observe boiler running with a changed setting.
- **WTC-GB while firing**: `0x016f` (likely `FanSpeedActual`) and `0x0176` ([record](../evidence/hot-water-start-2026-12-27.md)) — need reading beside `FanOperation` / `0x0175`.
- **WTC-GB `ManufacturerSettings1/2`**: units and scales open ([record](../evidence/boiler-manufacturer-settings.md)).
- **WTC-A `12.00`**: `h044`–`h047`, `h049`, `h050`, `h055`, phases `7`/`9`, bit `10` of byte 3 against `P23`, and `I10` beside phase `8`; second fault with raw status.
- **WTC-A `03.15`**: `h036` (valve 1 vs valve 2, VA), phases `7`–`9`, and real `50 01` / `50 02` captures for writes.
- **WTC-A `03.06`**: `InstallerParameters14` (`h444`) and `P44`/`P45`/`P71` comparison against panel.
- **WTC-A `02.16`**: read EEPROM `0x44` and XRAM `0x29`.
- **WTC-OB**: `0x2b` bits 5–7, `0x27` bits 0/2–5/7, fault code pending value, `P70` `---` coding, `0x0410` EEPROM vs working copy.
- **`src/wolf/bits_inc.tsp`**: drop once `ebus-typespec` ships `BI3_5`, `BI0_2`, `BI2_6`, `BI5_3`.

### Controllers, solar & gateways

- **Room unit 8002 of a heat pump**: `0x0181` asked (650 would make `0x028a` and `0x0181` the limits of P132), `0x06b4`, and why it takes no write ([record](../evidence/heatpump-room-unit-8002.md)).
- **WCM-FB**: need real 2- and 6-byte answers from a `26.xx` unit (`h300`–`h419` stay open).
- **WCM-COM** ([record](../evidence/wcm-com.md), [design](design/design-wcm-com.md)): client `OperatingMode` select, foreign master detection/refresh, and bench capture.
- **WRSol / Larger installations**: real captures for `WRSol 2.1` (`6`..`16`), `bc3`–`bc5`, `em4`–`em8`, `fs4`–`fs8`; `em2` building construction.
- **Vendor tool study**: `5105`/`5107` simulator session; device recognition rules ([record](../evidence/vendor-tool-bus-scan.md)) and [file-layout-proposal.md](design/file-layout-proposal.md).

### Needs the owner / maintainer

- **Owner**: `EOSSCHFRE` (`#9`) panel info `i19`–`i48` and `W81` context; `jdanion` credit consent; `guido4096` (`#18`) DHW start confirmation at `11:59:25`; `storagetemp` (`B10`/`B11`) on boiler with both sensors; reply to `john30/ebusd#1814`; GitHub support ticket follow-up.
- **Maintainer**: reviews on `#717`, `#1825`, `#8`, responses on `john30/ebusd#1835`, `#167`, `ebusd-configuration#461`, and Wolf scan ID / `de.yaml` guidance.

---

## Conventions

- **Trunk & checks**: Work lands on `weishaupt` in `repos/ebusd-configuration` (one topic/commit, rebased on `upstream/master`). Run `scripts/integrate.sh` (`METADATA=required`) and `python3 -m unittest discover -s tests -v`. Details: [check.md](reference/check.md), [bench.md](reference/bench.md).
- **Files & circuits**: `ZZ.w.<circuit>.tsp`; keep `src/main.tsp` sorted by hand; circuit names identify the device (`wrsol`, `wcmsol`).
- **Translations**: Add keys to `src/{fr,de,nl}.yaml` (patterned entries via `scripts/i18n-patterns.py`; terms in `evidence/terms.md`; append-only at end of `de.yaml`). Details: [i18n.md](reference/i18n.md).
- **Metadata & fixtures**: `metadata/weishaupt.toml` validated against `schemas/metadata.schema.json`; `evidence/fixtures.toml` decoded by real `ebusd` (`--inject=stop`). See [companion-contract.md](reference/companion-contract.md).
- **Versions & releases**: Breaking changes require a major bump (`renamed_from` in metadata). Regenerate the notice table in [release-readme.md](release-readme.md) with `scripts/settings-table.py`, build with `scripts/release.sh <version>`, tag both repos `weishaupt-<version>`.
- **Safety & hygiene**: Never hardcode `@qq` (use `-s ff` at runtime), never write while vendor service tool is connected, no site-specific data, no AI tool mentions.
