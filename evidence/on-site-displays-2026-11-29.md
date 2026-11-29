# Display readings on site, 2026-11-29

## What

Readings taken by the operator on the displays of the installation (one boiler, the system
manager, the two room units), compared with bus values read at the same time. Nothing was
written from the bus. This record is the source for:

- the scale and the field behind boiler info value i 23 (`FanOperation` of `bc1` / `bc2`);
- the display numbers of the room-unit settings, per circuit (vendor codes still open as
  circuit pairs and as `display`);
- which bus message the display's "Temp. Consigne" of a circuit carries;
- the meaning of the two values of `H1Status` (`29 0a`) on a heating module;
- the option text behind `ka/ConfigStatus` = 76.

Display texts are quoted as the French display shows them.

## Equipment

Two WTC-GB 250 (automat software 1104), WCM-KA 3.0 (display: version 266.18), two WCM-EM
(372.03), two WCM-FS room units (327.26): one for circuits 1 and 2 (answers at `35` and `75`),
one for circuit 3 (`f5`). Bridge `weishaupt2mqtt` 0.1.4 with definitions 1.3.1, ebusd
26.1.p20261120, source `31`, reads only.

## How it was established

Operator at the display, photographs of each screen; bus values from the bridge's MQTT state and
from the ebusd log of the bridge (times of the bridge host; the room units' own clock agreed to
the minute). Every settings screen was left with "Fin", without OK.

### 1. Boiler info values i 11, i 22, i 23 (boiler 1)

The bridge reads the boiler every 20 to 60 s; a pair is kept only where the bus read falls on
the display reading.

| Time | Display | Bus (`bc1`) | Result |
|---|---|---|---|
| 17:14 | i 10 = 0, i 11 = 0, i 22 = 0, i 23 = 0 | load 0, pump 0, fan 0 / 0 / 0 | agree (burner off) |
| 17:17 | i 10 = 3, 4, 5, 6 in turn; i 11 = 38 | 17:17:34: load 38, pump 60, fan set 32, actual 35, PWM 46 | i 11 = `Operation.load` |
| 17:18 | i 22 = 51, i 23 = 138, i 11 = 25 | 17:18:44: load 25, pump 51, fan set 23, actual 23, PWM 27 | i 22 = `Operation.pumpspeed`; 138 = 6 × 23 |
| 17:50 | i 23 = 210 | 17:50:28: load 38, fan set 34, actual 35, PWM 47 | 210 = 6 × 35 (set would give 204, PWM 282) |

So i 23 shows `fanspeedactual` × 6. The manual gives i 23 in 1/min × 10 (83251704, 1/2025-01,
p. 44): the raw bus value is revolutions per second (23 → 1 380 1/min, 35 → 2 100 1/min).
Also seen without a bus pair: 152 for a moment after the burner stopped (post-purge), 132.

A 43 s video of i 23 over a burner start (boiler 1, from 18:23:31) shows, second by second:
222, 216, 216, 216, then 210 for about ten seconds, 204, 198, 192, 186, 180, 174, 162, 156,
150, 144, 138, 132, 138. Every value is a multiple of 6: the display has no finer step than
the bus integer. The bus read inside the plateau, 18:23:41: `FanOperation` set 33, actual 35,
PWM 47, load 38 (210 = 6 × 35, a third exact pair); the next read, 18:24:50: 23 / 23 / 27.
The 152 noted by eye earlier is not a multiple of 6 and is taken as a misreading.

A second video (60 s from 18:59:07, boiler 1 at high load during the hot-water load of
section 11) pages through the Info menu. Bus reads of ebusd inside the video: 18:59:14–16
and, just after it, 19:00:24–26.

| Display | Value | Bus | Result |
|---|---|---|---|
| i 10 | 6 | burner firing | phase 6 |
| i 11 | 63, later 57 | `Operation.load` 63 (18:59:16) | identical |
| i 12 | 5 | `OutsideWeightedTemp` 5.1 | agree, whole degrees |
| i 13 | 62, later 58 | modulation field of the manager's `05 07` to this boiler: 62.0 (18:59:13), 58.0 (18:59:31–41) | identical: i 13 is the modulation demand in cascade |
| i 15 | --- | — | not available |
| i 22 | 76, later 73 | `Operation.pumpspeed` 76 (18:59:16) | identical |
| i 23 | 348 (about 18:59:22), later 324 | `FanOperation` set 58, actual 58, PWM 99 (18:59:16) | 348 = 6 × 58, fourth exact pair; 324 = 6 × 54, between the reads 58 and 48 |
| i 30 | 77 | `SupplyTemp` 74 then 76 | the eSTB sensor reads above the supply sensor |
| i 31 | 62 | `FlueGasTemp` 62 | identical |
| i 32 | 205 | `Operation.ionisation` 20.5 | identical, the display in tenths of µA |
| i 33 | 9 | `OutsideTemp` 9.0 | identical |
| i 35 | 75 | `SupplyTemp` 74 (18:59:14), 76 (19:00:24) | bracketed |
| i 37 | 65, later 66 | `ReturnTemp` 64 (18:59:14), 67 (19:00:24) | bracketed |
| i 43 | 202 | not compared here | burner hours × 100 |
| i 44 | 11.0 | automat software 1104 | agree |
| i 45 | read as 1.10 (frame not sharp) | — | — |
| i 46 | 50 | not compared here | hours since service × 10 |

i 20 and i 42 do not appear in the video (i 42 follows below).

A third video (23 s from 19:01:11) pages through the Info menu of boiler 2, burner off, no
outside sensor. Bus reads of ebusd: `Temperatures` 19:01:29, `Counters` 19:01:52.

| Display | Value | Bus (`bc2`) | Result |
|---|---|---|---|
| i 10, i 11, i 22, i 23, i 32 | 0, 0, 0, 0, 0.0 | `Operation` 0 / 0.0 / 0, `FanOperation` 0 / 0 / 0 | agree |
| i 13 | 8 | modulation field of the manager's `05 07` to this boiler: 0.0 | not the modulation here; 8 is the low setpoint of a boiler without demand |
| i 15 | --- | — | not available |
| i 30 | 65 | supply 63 | eSTB above the supply sensor, as on boiler 1 |
| i 31 | 40, then 41 | flue gas 41 | identical |
| i 35 | 63 | supply 63 | identical |
| i 37 | 67 | return 67 | identical |
| i 42 | 136 | third counter of `Counters`: 139472 | 139472 / 1024 = 136.2: the display counts in units of 1024, not 1000 |
| i 43 | 201 | second counter of `Counters`: 20143 | burner hours / 100 |
| i 44, i 45 | 11.0, 11.0 | automat software 1104 | agree (so i 45 of boiler 1, read as 1.10 above, is 11.0) |
| i 46 | 48 | — | not compared |

i 12 and i 33 are not shown on this boiler (no outside sensor); i 20 does not appear on
either boiler.

Boiler 1, 19:02:49: i 42 = 183; `Counters` of `bc1` at 19:02:23: `0;87447;20253;187743`.
187743 / 1024 = 183.3 (and 20253 hours for i 43 = 202). Both boilers agree: i 42 is the
burner-start counter divided by 1024. The operator checked that neither display has an i 20.

Access on the boiler display: installer menu, code 11, menu Info (83251704 p. 43–45).

### 2. System manager

- 513 "Conf WCM-KA": "Echan. à plaq", "ECS KA"; no further line. Bus: `ka/ConfigStatus` 76
  before and after.
- 512 "Config gén": "#A: 250 HA", "#B: 250 H".
- "Nouveau" on these screens runs the detection again ("Recherche con") and shows the same
  configuration; `ConfigStatus` stayed 76.
- The room units show, under 332 "Config KA": "Casse pression", "ECS". The two texts differ for
  the same installation (not explained).

### 3. Display numbers of the room units

Number printed in the title line of the open screen. A list page carries no number.

| Setting (display text) | Unit for circuits 1 and 2 | Unit for circuit 3 |
|---|---|---|
| Corr. Sonde amb / Contraste / Eclairage | 101 / 102 / 103 | not opened |
| Ambiance normale / réduite / antigel | 112 / 113 / 118 | not opened |
| Pente | 117 (circuit 1), 124 (circuit 2) | not opened |
| Commut. Été/hiver | 119 (circuit 1), 125 (circuit 2) | not opened |
| Vacances: Durée / Niveau temp. | 141 / 142 | not opened |
| Ty chauf | 313 (#1), 314 (#2) | not opened |
| Ty régul | 315 (#1), 316 (#2) | not opened |
| Extérieur / Config KA / Config. FS / Config EM / Temp Cons syst / Historique défauts | 331 / 332 / 335 / 336 / 337 / 338 | same |
| Version WCM-FS / KA / EM-Chauff. | not opened | 339 / 340 / 341 |
| H1-fct chauf / Test sortie Chauff | 401 / 403 | 401 / 403 |
| min départ | 421 (Réglage #1) | 421 |
| Max départ / Service ECS | not opened | 422 / 423 |
| Elév. Circ mélan / Param mélang. | 464 / 465 (Réglage #2) | 424 / 425 |
| Décalage WTC | 470 (Réglage #2) | 430 |
| Fct réduit / Lim antigel / Optim. Démarr. / Mode const | 501 / 502 / 503 / 504 | same |
| T. Ambiance / Départ#2 / EauChaudeSan | 522 / 523 / 524 | not opened |
| Cons. circ.chauff#1 / #2 | 526 / 527 | not opened |

Rule read from the table: a room unit uses 421–430 for its own circuit and 461–470 for the
second circuit of a two-circuit unit (seen: 464, 465, 470). At user level the second circuit
takes 124 and 125 against 117 and 119, not a fixed offset.

Other facts of the displays:

- 335 "Config. FS" is empty on both units. Parameter 312 "Adresse FS" is not shown in "Mise en
  service" on the unit for circuits 1 and 2 (two pages).
- The operating mode screen ("Fct", reached with the presence key) has no number in its title
  line; "Réglage #1" starts at 112.
- Value texts: 401 Standby / Réduit / Normal; 423 "Parall"; 501 "Réduit"; 504 "léger";
  313 "Radiateur60", 314 "Radiateur70", "Ty chauf#3" "Radiateur70"; 315, 316, "Ty régul#3"
  "Extérieur"; 336 "Mélang", "Ppe plus vit", "Alim aut Arrêt" for modules 2 and 3.
- Ranges shown: 101 −5 … 5 K; 112 14 … 35 °C; 113 8 … 21 °C; 118 4 … 14 °C (the bounds are the
  neighbouring settings' values: 21, 14, 14); 117 8 … 20 with "Radiateur60", 124 11 … 25 with
  "Radiateur70"; 119, 125 "--" or 8 … 30 °C; 421, 422 8 … 75 °C; 424, 464 0 … 20 K;
  465 1 … 24 K; 430, 470 0 … 240 s; 502 −20 … 0 °C or "--"; 503 "--" or 00:15 … 04:00.
- 338 fault history, origin "KA#" on every entry. Unit for circuits 1 and 2: 00 / 191
  alternating over the ten positions. Unit for circuit 3: the same with 181 in position 05, and
  other times. Each unit keeps its own history.

### 4. Display values against bus values

| Display | Value | Bus | Result |
|---|---|---|---|
| 331 Actuel / Pondéré / Mélangé | 8.0 / 4.7 / 7.1 (17:24); 8.0 / 4.8 / 7.2 (17:55, other unit) | `OutsideTemp`, `OutsideWeightedTemp`, `OutsideMixedTemp` of `fs1`–`fs3`: the same | identical |
| 337 Temp Cons syst | 46.0 | `ka/HeatDemandTemp` 45.9, 45.7; broadcast set temperature 46 | agree, rounded |
| 526 Temp. Consigne (circuit 1) | 16.9 | `fs1/SupplyHCSetTemp` 16.9, `HeatDemandTemp` 16.9 | agree, does not separate |
| 527 Temp. Consigne (circuit 2) | 17.0 | `fs2/SupplyHCSetTemp` 17.0, `HeatDemandTemp` 19.0 | `SupplyHCSetTemp` |
| 526 / 527 Temp Cons syst | 46.0 | as 337 | agree |
| 526 "Cons. circ.chauff#3", unit for circuit 3 (18:06): Status "Réduit", Temp. Consigne | 36.1 | `fs3/SupplyHCSetTemp` 36.1, `HeatDemandTemp` 38.1 (18:06:06) | `SupplyHCSetTemp`, on a circuit that heats |
| same screen, Temp Cons syst | 44.0 | `ka/HeatDemandTemp` 44.1; broadcast set temperature 44 | agree, rounded |
| 522 T. Ambiance, unit for circuit 3 | 25.0 | `fs3/RoomTemp` 25.0 (18:06:06) | identical |
| 523 Départ#3 | 35.1 | none: the bridge's last `em3` state dates from 2026-11-25 | not compared |
| 524 EauChaudeSan, unit for circuit 3 | 30.0 | `ka/DHWTemp` 30.9; broadcast 30.5 / 31.0 | below again, not explained |
| 522 T. Ambiance | 25.2 | `fs1/RoomTemp` 25.2 (17:37), 25.4 (17:43) | agree |
| 523 Départ#2 | 26.3 | `em2/SupplyHCTemp` 26.7 (17:38), 26.2 (17:43) | bracketed |
| 524 EauChaudeSan | 30.0 | `ka/DHWTemp` 30.6 | 0.6 apart, not explained |
| 464 / 424 Elév. Circ mélan | 2.0 K | `HeatDemandTemp` − `SupplyHCSetTemp` = 2.0 on `fs2` and `fs3` | agree |
| 341 Version EM-Chauff. | 372.03 | `em3` `VersionMajor` 372, `VersionMinor` 3 | identical |

### 5. Input H1 of heating module 2 (`29 0a`) and the standby it drives

Passive, from the ebusd log: the room unit reads `29 0a` at its module about every 20 s.

| Time | Telegram | Seen |
|---|---|---|
| 18:01:57 | `70 51 09 02 03 29 0a 02` / `02 00 00` | 0 |
| 18:02:17 | `70 51 09 02 03 29 0a 02` / `02 01 00` | 1 (the operator saw the relay on the input switch) |
| 18:02:31 | `fs1` `PowerDemand` | status 187 → 85, demand 34.69 → 15.19 |
| 18:02:33 | `fs2` `PowerDemand` | status 187 → 85, demand 37.38 → 17.19 |
| 18:02:45 | `fs1`, `fs2` `RoomSetpointTemp` | 14.0 → 8.0 |

`f0 52 09 02 03 29 0a 02` / `02 00 00` stayed 0 and `fs3` did not change (status 187, 38.12,
room setpoint 14.0). With 401 "H1-fct chauf" = Standby: 1 = contact closed, circuits 1 and 2
of the two-circuit unit in standby at the frost setpoint; the home screen then shows
"Status#1 H1-Standby". With the input at 0 the same unit showed "Normal", then "Réduit".

`PowerDemand` status of a room unit: 187 while it asks for heat (also in setback), 85 in
standby.

### 6. Presence key

One press of the presence key on the unit for circuits 1 and 2 (17:49) set "Présent" in place
of "Progr chauff.1" while H1 was closed: `RoomSetpointTemp` 8.0 → 21.0, `SupplyHCSetTemp`
16.9 → 56.1 (`fs1`) and 17.0 → 57.6 (`fs2`), status 85 → 187, system demand 46 → 66. Set back
to "Progr chauff.1" by the operator at 17:52. "Présent" overrides the H1 standby.

### 7. Status broadcast

Over the evening the bit decoded as `flame` of `KaStatus` followed the burner of boiler 1 (on
at 17:10 and 17:17, off at 17:14 and 17:24) while `operatingphase` stayed `BurnerOff`.

### 8. Holiday period: the third register is the year

On the unit for circuits 1 and 2, user level, 141 "Durée". Reads by the bridge on request
(`read -f`, source `31`), decoded values:

| Time | State of the display | `fs1` start day / month / third | `fs1` end day / month / third |
|---|---|---|---|
| 17:53 (hourly poll) | as found | 30 / 10 / 0 | 1 / 11 / 0 |
| 18:12:38 | "de 24.Déc 26", "jus 01.Jan 27", OK | 24 / 12 / 26 | 1 / 1 / 27 |
| 18:14:04 | the display offers no deletion; the operator entered a past day as start and end | 27 / 11 / 26 | 27 / 11 / 26 |

`fs2` read the same three rows: one holiday period for both circuits of the unit.
`HolidayStartThird` / `HolidayEndThird` hold the year on two digits. The unit is left with a
one-day period in the past, not the values found; `PowerDemand` of `fs1` and
`fs2` stayed 85 (standby by H1) throughout.

### 9. A program period entered on the display, read at `75` and `35`

Unit for circuits 1 and 2, user level, "Progr chauff.1", Sunday (empty before: the bridge's
program state of 17:51 shows no period on Sunday for `fs1` and `fs2`). Reads on request, source
`31`, decoded by ebusd:

| Time | Display | `fs2` `HCProgram1Sun1` | `fs1` `HCProgram1Sun1` |
|---|---|---|---|
| 18:16:41 | 02:00–02:15 entered, OK | `02:15;Enabled;02:00;Enabled` | the same |
| 18:17:23 | period emptied, OK | `00:00;Disabled;00:00;Disabled` | the same |

`HCProgram1Sun2` and `HCProgram1Sun3` read `00:00;Disabled;00:00;Disabled` on both at both
times. The unit stores the period in the first slot, answers it at both addresses, and the
state found is restored. So `75` holds and returns program periods; what it refuses is the
write over the bus.

### 10. Operating mode register (`12 01`) through the vendor service tool

The service tool (source `ff`) was connected from 18:27; passive capture of its reads
(`grab result all` of ebusd, and the ebusd log). It sent reads only (`09 02`, `50 00`,
`50 22`, `07 04`), no write. Its tab "User" labels the value "111 Type of operation", its
first tab "Type of operation".

| Time | Device | State | Telegram | Value | Tool shows |
|---|---|---|---|---|---|
| 18:28 | `f5` | setback by program (room setpoint 14.0) | `ff f5 09 02 03 12 01 02` / `02 0b 00` | 11 | "(0) Prog 1/DHW" |
| 18:32 | `35` | setback by program (H1 open since 18:23:13) | `ff 35 09 02 03 12 01 02` / `02 0b 00` | 11 | "(0) Prog 1/DHW" |
| 18:44 | `15` | system manager | `ff 15 09 02 03 12 01 02` / `02 0b 00` | 11 | "Automatic" |
| 18:50:12 | `35` | standby by H1 (closed 18:47:17), room setpoint `12 00` = 8.0, `PowerDemand` status 85 | `ff 35 09 02 03 12 01 02` / `02 0b 00` | 11 | — |

`12 01` holds the mode selected on the unit (11 = heating program 1) and does not follow the
state the circuit is in: it reads 11 in setback and in standby by H1 alike. Changes of the H1
input over the visit (`70 51 09 02 03 29 0a 02`): closed 17:07, open 17:50:26, closed
18:02:17, open 18:23:13, closed 18:47:17 (the 17:53 of section 6 is the operator's remark,
the bus says 17:50). The other reads of the tool's tabs are kept as snapshots outside the
repository and are not worked into this record yet.

The tool's window "System heat control" (entry "KA-WST"), read from the broadcasts without a
request of its own, at 18:50: "Heating demand HC" 15 / 17 / 37 for HC1 / HC2 / HC3, "Release
HC" unchecked / unchecked / checked, "Release DHW" checked on the three, against `PowerDemand`
of `fs1` / `fs2` / `fs3` at the same minute: 15.00 / 17.00 / 38.12 with status 85 / 85 / 187.
The status byte carries the releases: 85 heating not released, hot water released; 187 both
released. Which bit is which: not separated (no circuit seen without the hot-water release).

### 11. One-time hot-water load ("Push ECS") started on the system manager's display

The manager's hot-water screens ("Cons norm ECS" 50.0, range 8–60; "Baisse Cons. ECS" 8.0,
range 8–50; tank "Réel" 28.6) carry a key "Push ECS". Hot water was in its reduced period
(setpoint 8.0). The operator pressed the key at about 18:54:05; the service tool was
disconnected (its last telegram 18:51:37). Passive log of ebusd:

| Time | Message | Before | After |
|---|---|---|---|
| 18:54:07 | `KaStatus` (`f1 fe 50 0a`), last status bit (decoded `dhwpump`) | off | on |
| 18:54:07 | `KaStatus`, set temperature | 44 | 66 |
| 18:54:10 | `PowerDemand` of the manager to both boilers (`05 07`), hot-water setpoint field | 8.0 | 50.0 |
| 18:54:10 | same telegram, flow setpoint field | 56.62 | 78.69 |
| 18:54:20 … 18:55:10 | same telegram to boiler 1, modulation field | 2.0 | 38.0 rising to 50.0 |

Between 18:54:00 and 18:54:13 no telegram addressed the manager and the manager sent no write
(`09 03`, `50 23`): apart from the cyclic telegrams, the only changes are the ones above. The
push is a local function of the manager; the bus carries its consequence, the hot-water
setpoint of the `05 07` demand going from the reduced to the normal value. The status byte of
that demand to boiler 1 stayed 102.

### 12. Parameter menu of boiler 2, as its display lists it

Video of 19:04:45 (36 s), menu "Paramètres", display only; the five `InstallerParameters`
blocks of `bc2` read at 19:04:24 are the ones the service tool read (section 10 snapshots).

| P | Display | P | Display | P | Display |
|---|---|---|---|---|---|
| 10 | H- | 30 | 8 | 40 | 0 |
| 11 | EA | 31 | 80 | 41 | 1 |
| 12 | b | 32 | 4 | 43 | 4 |
| 13 | 9 | 33 | 120 | 44 | 50 |
| 14 | 2 | 34 | --- | 45 | 100 |
| 15 | 7 | 35 | 37 | 49 | 4 |
| 16 | 4 | 36 | 23 | 70 | 400 |
| 17 | 4 | 37 | 100 | 71 | 1 |

Not listed on this boiler: P 18, P 20, P 23 (no outside sensor), P 38, P 42, P 47. The service
tool showed P 34 as 0 where the display shows "---" (deactivated), and P 70 as 4000 h where the
display shows 400 (hours × 10).

### 13. Three parameters of boiler 2 changed by one step on its display, and set back

By the operator on the boiler display (burner off), one parameter at a time. The five
`InstallerParameters` blocks of `bc2` were read from source `31` before, after each change and
after each restore (`read -f`; raw answers kept outside the repository). Baseline 19:04:24:

| Request | Answer |
|---|---|
| `31 18 50 00 03 df b2 1b` | `0d 00 50 08 44 00 0c 0a 02 3c 00 28 5c 25` |
| `31 18 50 00 03 e3 b2 27` | `0d 00 19 e0 78 78 01 21 17 17 64 32 32 64` |
| `31 18 50 00 03 f7 b2 33` | `0d 00 62 25 14 28 19 01 3c 1e 50 0a 17 17` |
| `31 18 50 00 03 fb b2 3f` | `0d 00 64 64 03 09 08 0d 21 a1 41 22 a7 19` |
| `31 18 50 00 07 ab 62 4b 02 44 02 37` | `0a 00 c2 02 15 45 0c 4b c8 0d 19` |

| Time | Display | Bytes that differ from the baseline |
|---|---|---|
| 19:08:01 | P 41: 1 → 2 | EEPROM `0x38`: `01` → `02`; block 5, data byte 7: `c8` → `51` |
| 19:08:29 | P 41 back to 1 | none |
| 19:09:25 | P 49: 4 → 6 (the display steps by 2) | EEPROM `0x33`: `62` → `63`; block 5, data byte 7: `c8` → `c7` |
| 19:09:42 | P 49 back to 4 | none |
| 19:10:11, 19:10:26 | P 32: first attempt, not validated on the display | none |
| 19:11:10 | P 32: 4 → 5 | EEPROM `0x1d`: `44` → `45`; block 5, data byte 7: `c8` → `3f` |
| 19:11 | P 32 back to 4 | none |

So: P 41 is EEPROM `0x38`, whole byte, minutes (as `PumpRunOnHeating` has it). P 49 is the low
nibble of `0x33`, in steps of 2 s. P 32 is the low nibble of `0x1d`, in K. Data byte 7 of the
fifth block changes with every parameter and returns to its value when the parameter does: a
checksum over the parameters (it is one of the three bytes that differ between the boilers,
with the boiler address and the outside-sensor bit). The high nibbles of `0x33` (6) and `0x1d`
(4) did not move: other settings, not identified (P 43 also shows 4).

### 14. Reset key and power switch of boiler 2

Both by the operator, boiler 2 in standby (the manager asking it 0 %), boiler 1 firing.

**Reset key**, one press at about 19:12:50: nothing on the bus. The automat acknowledged every
`05 07` of the manager (one each 10 s) without a gap, sent no broadcast, `ka/ErrorStatus`
stayed 0, the five parameter blocks and the start counter were unchanged.

**Power switch of boiler 2 off at about 19:14:58, on at about 19:17:22.**

| Time | Seen |
|---|---|
| 19:14:58.769 | ebusd: `transport closed`, `signal lost` |
| 19:15:03.772 | ebusd: `re-opened`, then `device notice: reset, supports info` (the handshake of a new connection); signal acquired at 19:15:03.783. The adapter itself did not restart: its own status at 19:19 gives an uptime of 2 h 13 min, started 17:06 |
| 19:15:03.947 | last `05 07` of the manager acknowledged by `18` |
| 19:16:02 … 19:16:08 | reads of ebusd to `18`: `read timeout` |
| 19:16:00, 19:16:57 | `ka/ErrorStatus` 0; `KaStatus` unchanged, error bit off: no fault raised by the manager within two and a half minutes |
| 19:17:22.713 | broadcast `Error` from master `03` (boiler 1): `E000` |
| 19:17:24.850 | `05 07` of the manager acknowledged by `18` again |
| 19:17:34 | `Boiler2Status` relayed by the manager: phase not decodable, temperatures 100.0 / 100.0 / 124.0 (values of an automat that has not measured yet) |
| 19:17:44 | `Counters` of `bc2`: `0;83239;20143;139472` |
| 19:17:56 | the five parameter blocks: identical to the baseline of 19:04:24 |

The power-on did not disturb the adapter (`reconnects: 0` after it). The second counter of
`Counters` read 83238 at 19:01:52 and 83239 at 19:13:31, before the cut, and 83239 after it:
it does not count power-ups; it advanced by one within that hour (operating hours, likely).

### 15. Whole installation switched off and on

By the operator, at the boiler room's main switch; the eBUS adapter has its own supply and
stayed up (its status page answered during the cut).

| Time | Seen by ebusd |
|---|---|
| 19:22:17 | `KaStatus`: flame bit off, tank 49.5 (the one-time hot-water load of section 11 reaching its 50.0 setpoint); 19:22:21 the manager's `05 07` to boiler 1: status 102 → 85, modulation 0 |
| 19:22:22 | last telegram |
| 19:22:29 | `signal lost` |
| 19:23:18 | `signal acquired` |
| 19:23:26 … 19:23:32 | identification broadcasts (`07 04` answers) and sign of life, in this order: masters `70`, `f0` with software 7203 (the two heating modules), `70`, `f0` with 2726 (the two room units), `f1` then `10` with 6618 (the manager) |
| 19:23:30 | `Boiler1Status` / `Boiler2Status` relayed by the manager: burner off, no error |
| 19:23:34 | the manager's `05 07` to both boilers again: flow setpoint 24.0, hot-water setpoint field 0.0 |
| 19:23:38 | first `KaStatus`: everything off, tank 50.5, weighted outside temperature 9.0 = the current one (5.2 before the cut: the average starts again) |
| 19:24:05 | `ka/ErrorStatus` 0 |
| 19:24:13 … 19:24:24 | broadcast `Error` of masters `f1`, `30`, `f0`: `E000`, with the time 19:24 |
| 19:24:22 … 19:24:25 | `PowerDemand` of `fs1`, `fs2`, `fs3`: status 187, demand 32 to 34 °C; room setpoints 14.0 |
| 19:24:29 | `29 0a` read by both room units at their modules: 1 and 1 |

The displays of the manager and of both room units showed "Démarrage système / Attendre SVP"
with the right date and time (29 Nov 26, 19:23): the clock survived a cut of about fifty
seconds. Every participant was back in the scan list with its software version; the bridge
went `online` again by itself at 19:24:10.

## Date

2026-11-29, 17:10 to 19:25.

## Not verified

- `OperatingMode` (`12 01`) under "Présent" (the presence key) and with another program
  selected: not read.
- Which bit of `ConfigStatus` is which option: one configuration only.
- On the unit for circuit 3, read after the table of section 3 was written: "Pente" is 117
  (21.0, range 11 … 25) and "Ty régul#3" is 315, so a single-circuit unit takes the first
  number of each pair whatever its circuit. 315 offers four entries: "Const. Dép",
  "Extérieur", "Ambiance", "Exté./Amb." (order of the knob not noted); left on "Extérieur"
  with "Fin".
- 461 to 463
  are inferred from 464, 465 and 470. The unit for circuit 3 numbers its own circuit's screen
  526, as the other unit does for circuit 1.
- What a third register of 0
  meant before (never set, or set over the bus on 2026-11-23 without the year).
- Why the bridge has not refreshed `em3` since 2026-11-25.
- The meaning of "00" in the fault histories (read here as the fault clearing).
- 503 shows the same "Réel 00:24 h" on both units: shared value or coincidence.
- Why the relay on H1 switched at 17:53 and 18:02: it belongs to another system.
- How the one-time load ends and what the bus shows then (not followed to its end here unless
  noted below); the same key on a room unit was not pressed.
- The five-second loss of the host connection at 19:14:58 is not an effect of the cut: the
  adapter's own log shows `watch: restarting eBUS` at that second, and thirty such restarts
  between 17:34 and 19:14, always on a 120 s grid (every 2 to 6 minutes), each closing the
  host connection for about five seconds. What the watchdog reacts to, since when it does so,
  and whether the outage of 2026-11-27 is related: not established.
- Whether the manager raises a fault for a missing boiler after a longer time, or when it
  needs that boiler.
- What "Nouvelle config." of the menu "Chau ss cde dist" does: not opened.
