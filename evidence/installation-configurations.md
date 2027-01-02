# Possible installations and bus addresses, from the manuals, against our files

## What

Which devices of the WCM family can stand on one bus, how each gets its address, and what the
definition files (branch `weishaupt`, `cb1b458`) do in each case. Continues
[larger-cascades.md](larger-cascades.md), which covers boilers C and D and modules #4 to #8.

## How it was established

The vendor's manuals (French editions, partner portal), read on 2026-12-25 by family, then the cited pages
reopened by a second reading whose corrections are included. Pages are PDF pages. Nothing was read
from or sent to a bus. Many drawings lose their lines in text extraction: what rests on a drawing's labels
is marked *(figure)*. Only the gateway manual prints bus addresses in hexadecimal: the other manuals give
switch positions and letters.

Manuals, by short name: **KA3** 83258404 (1/2013-04), **KA2** 83258405 (1/2009-03), **KA1** 83240604
(1/2006); **FS2** 83277504 (3/2012-10), **FS1** 83251205 (1/2009-05), **EM1** 83053204 (1/2005), **FB**
83053404 (1/2005); **SOL** 83277604 (3/2012-10); **GW** 83272304 (1/2024-05); **GB** 83251704
(1/2025-01), **A15** 83053005 (1/2005), **A45** 83240704 (1/2020-08), **OB** 83314005 (1/2024-06);
planning guides **P45** 83162905 (10/2004), **PGB** 83190305 (08/2012), **POB** 83505405 (11/2023);
**WR21** 83287604 (1/2013-07), **WR11** 83278404 (1/2012-04).

## 1. Addresses

Slave = master + 5 ([larger-cascades.md](larger-cascades.md), section 1). "Seen" is a scan or a read on
record; the rest of the column is that rule applied to the gateway's table (GW p. 7, 40).

| Device | Setting | Master | Slave | Slave seen | Our file |
|---|---|---|---|---|---|
| Boiler, single | P12 = 1 (factory) | `03` (single boilers on record) | `08` | yes | by automat software, else `08..hc` |
| Boiler A | P12 = A | `03` | `08` | yes | the same |
| Boiler B | P12 = B | `13` | `18` | yes | by automat software (`bc2`, `ga12_2`, `ga315_2`, `ob_2`) |
| Boiler C, D | P12 = C, D | `33`, `73` | `38`, `78` | no | by automat software (`bc3`, `bc4`, `ga12_3` …) |
| Boiler E | P12 = E | `f3` | `f8` | no | by automat software (`bc5`, `ga12_5`, `ga315_5`, `ob_5`) |
| System manager WCM-KA | none | `10`, `f1` | `15`, `f6` | yes | `15.w.ka` |
| Direct circuit of the manager | P311 of the KA on | – | `50` | yes | `50.w.em1` |
| Solar controller WCM-SOL | module switch on 1 (0, E, A, F are service positions) | `10`, `f1` | `15`, `f6` | no | `15.w.wcmsol.SW4241` for 42.41 ([record](wcm-sol-identification.md)); any other: `15.w.ka` loads |
| Module WCM-EM #2 … #8 | module switch 2 … 8 | – | `51` … `57` | `51` … `53` | `51.w.em2` … `57.w.em8` |
| Room unit #1 … #3 | FS P312, FB P311 | `30`, `70`, `f0` | `35`, `75`, `f5` | yes | `fs1`, `fs2`, `fs3` |
| Room unit #4 | the same | `17` | `1c` | a module only | `1c.w.fs4` |
| Room unit #5 … #8 | the same | `37`, `77`, `f7`, `1f` | `3c`, `7c`, `fc`, `24` | no | `fs5` … `fs8` |
| Room unit for circuits 1 and 2 | FS `#1+2`, FB `#2*` | `30` and `70` | `35` and `75` | yes | `fs1` and `fs2` |
| Central room unit | FS `#L` | not stated | not stated | no | unknown |
| Gateway 2.0 | rotary switches | `10`, `11` or `00` | – | – | none |
| WRSol 2.1 | 04-020, 2 … 16 (factory 2) | not stated | not stated | `15`, `06` | none for its software |
| WRSol 1.0, 1.1, 2.0 | no address setting found | not stated | not stated | `15`, `fc` | `tem/`, software 2522 and 2422 |

Sources of the settings: P12 GB p. 46, A45 p. 46, A15 p. 42, OB p. 47; EM switch FS2 p. 103; FS P312 FS2
p. 105; FB P311 FB p. 9; SOL switch SOL p. 64; KA without address KA1 p. 16, own circuit KA3 p. 53–54;
gateway GW p. 8, 39; WRSol WR21 p. 110, 155.

- **P12 = A does not prove a cascade.** A single boiler is set to A beside a WCM-SOL (SOL p. 10–11, POB
  p. 232–239 *(figure)*), or under an external controller (GB p. 46).
- **`10` / `15` and `f1` / `f6` do not name a device.** They are the manager or the solar controller (GW p. 7,
  40); without either, single boilers on record answer at `f6` themselves. Without a manager or
  solar controller the gateway takes `10` and drives boilers A … E (GW p. 8, 39).
- **The combined address `#1+2` is the only one**: no `#1+3`, no `#2+3` (FS2 p. 105).

## 2. Installations the manuals describe

| # | Installation | Conditions | Source |
|---|---|---|---|
| 1 | one boiler, no bus partner | P12 = 1 | A15 p. 47, A45 p. 51, GB p. 54 |
| 2 | one boiler + room unit #1 | direct circuit 1 on the boiler | FS2 p. 9 |
| 3 | one boiler + one room unit `#1+2` + EM #2 | not with EM #2 as hot-water module (fault 202) | FS2 p. 11, 108 |
| 4 | one boiler + EM #2 … #8, a room unit on each, **none at #1** | room unit #2 is then the clock | FS2 p. 10 |
| 5 | one boiler + central unit `#L` + EM #2 … #8 **without room unit** | no room unit at #1 or `#1+2` | FS2 p. 13, 97 |
| 6 | the same, room units on some modules only | | FS1 p. 10, 12 *(figure)*, 76 |
| 7 | EM as hot-water module, beside the boiler's own hot water; several allowed | any of #2 … #8; a module does one job | FS2 p. 12, 25–26; POB p. 66 |
| 8 | room units and modules **without a Weishaupt boiler** | outside sensor on EM #2 | FS2 p. 14 |
| 9 | cascade: WCM-KA + up to four boilers A … D | lettered without gaps, smallest at A; the boiler that alone heats the hot water must be A | KA3 p. 8, 115 |
| 10 | cascade, circuit 1 run by the manager | no room unit #1; `#L` is allowed | KA3 p. 17, 54 |
| 11 | cascade, circuit 1 run by room unit #1 | the manager then turns its own circuit off | KA3 p. 54, 118 |
| 12 | cascade + EM #2 … #8, with fewer room units than modules | first KA: at least one room unit | KA1 p. 52–53, 59 *(figure)* |
| 13 | cascade with boilers of different output | example: 45 kW at A, 60 kW at B … D | KA3 p. 80, 115 |
| 14 | one boiler at **A** + WCM-SOL + room unit, with or without EM | the room unit at `#L`, #1, `#1+2` or #2 | SOL p. 10–11, 66 |
| 15 | WCM-SOL without a Weishaupt boiler | room unit #2, EM #2, EM #8 for hot water | SOL p. 12–13 |
| 16 | boilers A … E without manager, driven by the gateway or an external controller | | GW p. 7, 8, 39 |
| 17 | WRSol beside a boiler or a cascade | its manuals describe contacts to the boiler, no bus exchange with it | 83258305 (1/2008) p. 78; P45 p. 45 *(figure)* |

**Limits and exclusions**

- Eight circuits: one direct, seven on modules (FS2 p. 7); six modules (#2 … #7) when the boiler takes an
  analogue set point, which counts as address 8 (A45 p. 51, POB p. 59).
- One WCM-KA or one WCM-SOL, not both (KA3 p. 21, FS2 p. 16, SOL p. 9). The gateway manual draws both on one
  line as what it can read (GW p. 7) *(figure)*: not taken as permission.
- `#L` excludes a room unit at #1 or `#1+2` (FS2 p. 97).
- WCM-FB does not go with WCM-EM 2.0 or 2.1 (FS1 p. 18; 83277804, 1/2012-03, p. 6). FB and FS on one bus: neither
  allowed nor forbidden in writing. FS 1 and FS 2, EM 1, 2.0 and 2.1 may share a bus (FS2 p. 16).
- The gateway 2.0 excludes a WCM-FB and a WCM-COM on its bus (GW p. 8).
- **Oil boilers in a cascade**: their manuals offer A … E and an alarm for a lost cascade manager (OB p. 47,
  108); the KA manuals name gas boilers only (KA3 p. 8). An oil and gas mix, or WTC-A with WTC-GB, is
  neither allowed nor forbidden in what was read.
- **Boiler E** never goes with a WCM-KA (four places); it exists for case 16.
- Not this bus: WTC-GW and WTC-GB of series B, WTC-GW 80/100-A, WTC-GB 70-A (WEM, CAN bus: 83307204,
  83314504, 83323705, 83329904, all 1/2025-01) and WTC-GB 470/620-A (Modbus: 83322104, 1/2026-04).

## 3. Our files against these installations

**Agree with the manuals**: every address in a file name or a passive message (`03`, `13`, `33`, `73`; `10`,
`f1`; `30`, `70`, `f0`, `17`, `37`, `77`, `f7`, `1f`; `51` … `57`), the pairing of room unit and module of
one number, `50` for the manager's own circuit, no EM #1, room unit `#1+2` at `35` and `75`, one file
`15.w.ka` for both addresses of the manager.

**To correct** (read in the source; D1, D2 and D5 since reproduced on the bench)

| # | Gap | Where | Installations |
|---|---|---|---|
| D1 *stated limit* | A module without its room unit answers at the room unit's address. `fs2` and `fs3` load all their messages there, 17 and 124 write lines included; only `fs4` tests the software | `75.w.fs2`, `f5.w.fs3` | 5, 6, 12. On record: 72.03 at `75`, 32.34 at `f5`. **2026-12-25**: a condition on the software takes the messages from a real room unit whose module announces itself first; files unchanged, limit in the release readme ([record](room-unit-or-module.md)) |
| D2 *corrected* | The test of `fs4` lets modules 23.xx and 67.xx through as room units (it excludes 72xx and 32xx) | `1c.w.fs4`, `@condition` | 5, 6, 12 with an older module #4. **2026-12-25**: one rule in the files of circuits 4 to 8; 23.xx and 67.xx as a precaution ([record](room-unit-or-module.md)) |
| D3 *corrected* | Boilers C and D: their status and power to the manager (`33`, `73` to `10`) have no message; A and B have | `15.w.ka` | 9, three or four boilers. **2026-12-25** ([record](mixed-cascades.md)) |
| D4 *corrected* | Heat demand of the manager to boiler A (`10` to `03`) exists only for software 1104 | `ga12`, `ga315`, `ga306`, `ob` | 9, 13, 14, 16 with another automat. **2026-12-25**, except `ga306`, which has no message of the manager ([record](mixed-cascades.md)) |
| D5 *stated limit* | `ga306` sends its reads to `f6`, the boiler only when it stands alone; under a manager or a WCM-SOL `f6` is that device | `08.w.ga306` | 9, 14 with software 03.06. **2026-12-25**: ebusd does not tell the two cases apart safely; file unchanged, limit in the release readme ([record](wtc15a-sw0306-third-party-reads.md), section 4b) |
| D6 *corrected for software 42.41* | A WCM-SOL gets the manager's file, 17 write lines included, and `ka/Status`. ebusd does not see the type byte that tells them apart | `15.w.ka`, `broadcast` | 14, 15. **2026-12-31**: a file of its own for 42.41, without a write; `ka/Status` and any other software unchanged ([record](wcm-sol-identification.md)) |
| D7 | `fs2` is built for the unit at `#1+2`: a unit at #2 alone has settings and programs nobody can write, and the metadata points to `fs1`, not loaded | `75.w.fs2`, `shared_with` | 4 |

D6 was accepted on 2026-12-18 ([file-layout-proposal.md](../docs/design/file-layout-proposal.md)); the manuals add that a
WCM-SOL never stands beside a WCM-KA. D7 is a stated limit of the release readme.

**No file yet**: WCM-SOL of another software than 42.41; WRSol 1.1 and 2.1; hot-water modules as such: a module's number does not tell heating from hot
water, and `em2` … `em8` hold heating messages only.

**Address conflicts to tell users**: a WRSol at `15` cannot share the bus with a WCM-KA or WCM-SOL; a WRSol at
`fc` cannot share it with room unit #7 (master `f7`). For a file at `fc`, the manufacturer of the scan (`TEM`
or Kromschröder) tells them apart.

**Test bench**: installations 1, 2, 3, 6, 9 and 12 have a profile or part of one in `bench/profiles/`. None covers 5
as documented (`#L`), 7, 8, 14, 15.

## Equipment

None: manuals and source files only.

## Date

2026-12-25.

## Not verified

- The address of a room unit at `#L`.
- The addresses of a WCM-SOL on a bus: one scan on record, 42.41 at `15` and `f6`, a WCM-SOL most probably ([record](wcm-sol-identification.md)).
- What decides between `10` and `f1` for a message of the manager or solar controller: GW lists both.
- Whether modules 23.xx and 67.xx answer at the room unit's address as 72.03 and 32.34 do.
- What an automat other than 1104 broadcasts under a manager, and whether it still answers at `f6`.
- Pages not reopened by the second reading: the first-generation KA drawings, the WRSol 1.0 and 2.0 manuals
  beyond their connection and parameter chapters, the oil manuals other than those cited.
