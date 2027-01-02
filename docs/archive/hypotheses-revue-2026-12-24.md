# Revue des hypothèses ouvertes, 24 décembre 2026

Portée : les 176 hypothèses ouvertes de `hypotheses/records.toml` (sans h445 à h457), comparées aux données déjà
collectées. Analyse seule : rien n'a été lu sur un bus, aucune définition ni fiche n'a été modifiée.

| Classe | Sens | Nombre |
|---|---|---|
| A | confirmable maintenant | 1 |
| B | il manque une observation, que l'on sait nommer | 165 |
| C | contredite | 0 |
| D | pas de donnée utile | 10 |

**Mise à jour après la séance au simulateur du même jour**
([relevé](../../evidence/vendor-tool-dhw-settings-coding-2026-12-24.md)) : h423, h427, h430 et h434 passent de B à A. L'outil
a montré et envoyé les octets prévus pour les quatre réglages, et de vrais appareils avaient déjà répondu à ces registres. Le
compte devient A 5, B 161. Réserves : aucune lecture réelle pour `fs4` (h423, h434) ; pour h423, l'outil n'a lu le
registre 320 qu'au module, jamais à la télécommande. Les tableaux ci-dessous restent dans l'état d'avant la séance.

**Depuis, le même jour :** h030, h423, h427, h430 et h434 sont confirmées
([réglages du module](../../evidence/module-hot-water-settings.md),
[heure anti-légionelles](../../evidence/legionella-start-time-room-units.md),
[réglages constructeur](../../evidence/boiler-manufacturer-settings.md)).

## A. Confirmables maintenant

| Id | Message | Preuve | Fichier |
|---|---|---|---|
| h030 | `bc1` à `bc4` `ManufacturerSettings` | WTC-GB 11.04, chaudière `08`, 2026-11-19 : la page de développement de l'outil, sur le vrai bus, a montré chaque octet avec son nom. Les 22 valeurs (71, 50, 35, 80, 100, 44, 40, 194, 96, 120, 105, 95, 30, 20, 40, 5, 5, 96, 3, 1, 5, 21) sont les 22 octets lus en EEPROM de `0x02` à `0x17` : `47 32 23 50 64 2c 28 c2 60 78 69 5f 1e 14 28 05 05 60 03 01 05 15` | `evidence/service-tool-ui-exploration.md:472` |

Règle pour h030 : la fiche n'affirme que la place, l'ordre et des octets bruts, montrés ici par l'outil pour les octets d'un appareil réel. Les
unités et les échelles des codes S restent ouvertes, et la preuve ne porte que sur la chaudière `08` avec l'automate 11.04.

Pour les autres, aucun cas ne réunit les octets d'un appareil réel et une valeur indépendante qui tranche. Les cinq plus proches :

| Id | Message | Ce qui est acquis | Ce qui empêche A |
|---|---|---|---|
| h422 | `bc1`, `bc2` `MaxDHWLoad` | WTC-GB 11.04, 2026-11-19 : `08 50 22 03 cd 59 01` → `e8 03` = 1000 = 100,0 % ; même réponse à `18` (`evidence/register-survey/register-survey-pass1-results.csv:342`, `pass2-results.csv:50`). P38 vaut 100 % sur les deux chaudières (`evidence/bc-installer-parameters.md:80`) | P37 vaut aussi 100 %, et le registre 319 répond aussi `e8 03` : la valeur ne distingue pas P38 de P37 |
| h421 | `bc1`, `bc2` `ShortCycleLock` | même relevé : `08 50 22 03 9d 43 01` → `00 00`, même réponse à `18` (`pass1-results.csv:321`, `pass2-results.csv:46`). P34 à l'arrêt (`evidence/boiler-room-readings-2026-12-23.md:32`) | un 0 s'accorde avec beaucoup de registres et ne montre pas l'unité |
| h434 | `fs1` à `fs4` `LegionellaStartTime` | WCM-FS : `75 50 22 03 d5 f4 fd` → `58 00` = 88 quarts d'heure = 22:00 ; même réponse à `f5` (`pass2-results.csv:272` et `:369`) | 22:00 n'est que la valeur d'usine du manuel ; P607 n'a été ni vu sur l'écran, ni montré par l'outil |
| h012 | `ka` `OutputMFA2State` | historique du printemps : à 1 dans les deux fenêtres de circulation anti-légionelles où il a été lu (`evidence/outputs-and-faults-history.md:98`) ; 0 et 1 montrés par l'outil | valeurs décodées sans octets ; deux passages à 1 d'environ 10 s (6 et 8 mai) restent inexpliqués (`:125`) |
| h435 | `fs1` à `fs4` `Presence` | WTC-60, `75` : `6c 6d 00` → `00 00` (`evidence/wtc60-sw1200-third-party-log.md:80`) ; l'effet de la valeur 1 est décrit par trois sources (`evidence/wcm-com.md:117`, `evidence/heatpump-room-unit-8002.md`) | les octets d'une réponse à 1 ne figurent nulle part |

h011 et h013 ont été confirmées sur le même historique, sans octets. Accepter h012 de la même façon serait une décision du
propriétaire ; avec la règle donnée pour cette revue, elle reste en B.

## B. Presque : qui peut trancher

### Une séance de l'outil du fabricant sur le simulateur (4)

Ce sont des réglages. L'appareil réel a déjà répondu ; il manque la preuve du codage par l'outil.

| Id | Message | Réponse réelle (relevé du 2026-11-19) | À montrer dans l'outil |
|---|---|---|---|
| h423 | `DHWSwitchDiff` (P602) | `e2 ff` = -3,0 K à `35`, `75`, `f5`, `51`, `52` | affichage et écriture d'une autre valeur |
| h427 | `MaxDHWChargingTime` (P604) | `00 00` à `51` et `52` | valeur non nulle : minutes ou dizaines de minutes |
| h430 | `InputH1Function` (P402) | `00 00` à `51` et `52` | les trois choix |
| h434 | `LegionellaStartTime` (P607) | `58 00` = 22:00 à `35`, `75`, `f5` | affichage et écriture d'une autre heure |

Il faut une configuration simulée qui ouvre l'onglet eau chaude : celle du 23 décembre ne l'avait pas
(`evidence/vendor-tool-settings-coding-2026-12-23.md`, « Not reached »). Séance préparée : `docs/archive/sessions-2026-12/vendor-tool-dhw-session.md`. Les réponses à `51`, `52` et `35`, et celles de
h423 partout, viennent de lectures groupées par quatre registres, forme déjà acceptée pour h424 à h426 et h431.

### Le propriétaire, sur sa propre installation (10)

| Id | Message | Observation manquante |
|---|---|---|
| h421 | `ShortCycleLock` | P34 réglé à une valeur non nulle sur l'écran, puis lecture du registre 323 |
| h422 | `MaxDHWLoad` | P37 et P38 différents, puis lecture des registres 319 et 345 |
| h010 | `ka` `InputH1State` | lecture pendant que le contact H1 est fermé, puis ouvert |
| h012 | `ka` `OutputMFA2State` | lecture avec octets pendant le test du relais ou la fenêtre anti-légionelles du lundi |
| h019, h020 | `MixerOpening`, `MixerClosing` | lecture pendant que la vanne s'ouvre, puis se ferme |
| h021 | `VoltageOutputState` | lecture dans un autre état que 2 (arrêt automatique), en regardant la sortie |
| h027 | `AutomatHeatingRelease` | lecture chaudière demandée, puis au repos |
| h026 | `AutomatDHWDemand` | lecture pendant une charge d'eau chaude ; le bit peut rester à 0 si seul le gestionnaire la commande |
| h028 | `AutomatFaultCode` | lecture pendant un défaut ou un avertissement affiché |

### RobinSkoge, WTC 15-A, automate 12.00 (10)

h044 à h050, h052, h053 et h055. Tous ces messages ont répondu pendant 45 minutes, et l'outil a montré leur place et leur codage.
**Il manque les octets** (`evidence/wtc15a-sw1200-third-party-reads.md`) ; des lectures brutes ont été annoncées le 23 décembre.

- Dès réception des octets, à comparer avec `Status` : h055 départ (100 sur 107 à 1 K près), h052 extérieur (106 sur 106).
- h047 : la flamme s'accorde (107 sur 107), mais H1 est toujours à 1 sans être câblée et H2 toujours à 0. Le sens des deux entrées reste à voir.
- h049 : vannes gaz et pompe s'accordent ; MFA et VA n'ont pas été comparées.
- h048 (vanne d'inversion, à 1 pour l'eau chaude) : le comportement rapporté s'accorde avec ce sens.
- h053 : température des fumées, à lire à côté de i31. h050 : allumage, à lire pendant un démarrage.
- h045 : aussi le bit été / hiver et le ramonage. h046 et h044 : un seul état vu, il faut l'autre.

### BoomWizardry ou ThomasPietrzak, WTC 25-A, automate 03.15 (13)

h031 à h043. L'outil a montré la place et le codage (`evidence/vendor-tool-wtc-a-live-values-2026-12-24.md`), mais aucune réponse
d'un 03.15 à une lecture de mémoire vive n'existe. Il manque : les octets à côté de l'écran, pour les températures (h039 à h043)
puis pour les états, au repos, en chauffage et en eau chaude. h038 et h042 demandent une sonde B11 ou B10.

### guido4096, WTC-60, automate 12.00, avec bouteille de découplage (4)

| Id | Message | Observation manquante |
|---|---|---|
| h051 | `AutomatSeparatorByte` | octets lus à côté de i39 ; il n'est pas établi que la sonde soit reliée à la chaudière |
| h435 | `Presence` | `75 50 22 03 6c 6d 00` avec la présence modifiée, puis rétablie |
| h433 | `DHWCircuit` | un circuit d'eau chaude, bit à 1. Le bit à 0 est vu sur un circuit de plancher : `1c 68 00` → `08 00` (`wtc60-sw1200-third-party-log.md:202`) |
| h432 | `DHWSetpointEnable` | une réponse à 1. À `1c` : `00 80`, sans valeur (`:204`) ; à lire à `75`, qui porte une consigne d'eau chaude |

### DanielKnoop, WTC 15-A, automate 03.06, WRSol (2)

- **h444** `InstallerParameters14` : codage prouvé par l'outil. Il manque une réponse à `31 f6 50 00 03 f4 b2 30`, avec P13, P14,
  P15, P17, P18, P23, P30, P33, P35, P70 et P72 relevés à l'écran.
- **h443** `ErrorBits` : 9 552 lectures, toutes à 0. Il manque une lecture pendant un défaut affiché. Un autre propriétaire de WRSol 2.40 peut aussi la faire.

### Tout propriétaire d'une télécommande WCM-FB 26.xx, matériel 00.00 (114)

h300, h301, h305, h308, h309, h311 à h314, et les 105 créneaux h315 à h419. L'outil demande ces registres et les affiche comme
prévu (`evidence/vendor-tool-wcm-fb-simulated-2026-12-24.md`), mais aucune réponse d'une vraie télécommande n'est dans nos données.
Comptes publics connus : thomaskilian (deux 26.34) et J0EK3R (26.33, puis 26.35).

- **Deux lectures suffisent pour commencer**, à côté de l'écran : `ff 35 09 02 03 14 0a 02` (protection antigel) et
  `ff 35 09 02 03 10 14 06` (les trois créneaux du lundi). La seconde tranche l'ordre début / fin de tous les créneaux.
- L'ancien codage des créneaux (fin en premier) était contredit par l'outil. Les fiches sont déjà corrigées : ce n'est plus un cas C.
- La WCM-FB 96.34 de DanielKnoop est un autre logiciel et ne peut pas servir de preuve ici.

### Un équipement que personne d'identifié ne possède (8)

| Id | Message | Équipement et observation |
|---|---|---|
| h006, h007 | `BufferTopTemp`, `BufferBottomTemp` | gestionnaire avec ballon tampon et ses sondes. Indice : sur une autre installation, les mêmes numéros sont diffusés avec `90 01` = 40,0 et `91 01` = 40,1 °C (`evidence/third-party-forum-and-repositories.md:339`), sans affichage à comparer |
| h008, h009 | `InputN1Voltage`, `InputN1Current` | gestionnaire dont l'entrée N1 reçoit un signal, mesuré à part |
| h022 | `em2`, `em3` `OutsideTemp` | module WCM-EM avec sa propre sonde extérieure |
| h029 | `AutomatDHWTemp` | WTC-GB 11.04 avec sonde d'eau chaude, à côté de i34 |
| h054 | `ga12` `AutomatBufferTemp` | WTC-A 12.00 avec sonde B10, à côté de i38 |
| h439 | `MixerPumpPWM` | module avec pompe à vitesse variable ; impossible ici, pompes tout ou rien |

## C. Contredites

Aucune, dans la rédaction actuelle des fiches.

## D. Pas de donnée utile

10 hypothèses.
