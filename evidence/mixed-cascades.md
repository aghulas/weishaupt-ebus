# Boilers B to D of a cascade with a WTC-A or WTC-OB automat

## What

Continues [larger-cascades.md](larger-cascades.md), which gave the files of the WTC-GB (software 11.04) for the boiler addresses
B, C and D. The same for the three other automats that have a file at `08` and are read at `08`:

| Automat | Shared part | B, `18` (master `13`) | C, `38` (master `33`) | D, `78` (master `73`) |
|---|---|---|---|---|
| WTC-A, software 12.00 | `ga12_inc` | `18.w.ga12_2.SW1200` | `38.w.ga12_3.SW1200` | `78.w.ga12_4.SW1200` |
| WTC-A, software 03.15 | `ga315_inc` | `18.w.ga315_2.SW0315` | `38.w.ga315_3.SW0315` | `78.w.ga315_4.SW0315` |
| WTC-OB, hardware 51.03 | `ob_inc` | `18.w.ob_2.HW5103` | `38.w.ob_3.HW5103` | `78.w.ob_4.HW5103` |

- **Circuit names.** The name at `08` does not change. Elsewhere it takes the number of the boiler, as `bc2` to `bc4` do: boiler B is number 2.
  Two boilers never share a name, with the same automat or with different ones.
- **One source per automat.** The reads stand in the shared part; a circuit file adds what depends on the bus address. The CSV of the
  files at `08` holds the same lines as before, plus the heat demand below.
- **Heat demand** (`PowerDemand`, `05 07` from the manager's master `10`), to `13`, `33`, `73`, and now to `03` at boiler A. At `08` it is
  available only where `15` answered the scan as Kromschröder: a boiler that stands alone sees no new message.
- **Status and power of boilers C and D to the manager** (`ka/Boiler3Status`, `Boiler3Power`, `Boiler4Status`, `Boiler4Power`: `50 0a` and `05 04`
  from `33` and `73` to `10`), as for A and B. Each is available only where that boiler answered the scan.
- **The status broadcast from `f1` is not in the files of B to D**: under a manager it is the manager's ([status-broadcast-owner.md](status-broadcast-owner.md)).
- **Phase and flame of a WTC-OB at B to D**: `OperatingPhaseRegister` and `FlameSignal`, second paths to `Status` at `08` (level `service`), are
  ordinary public reads there, since no `Status` of that boiler exists.
- Everything is read only. The hypotheses of these automats keep their level, `NOT_YET_CONFIRMED`, at the new addresses.

## How it was established

Nothing was read from or sent to a bus. **No automat of these three kinds has answered at `18`, `38` or `78`.** What the extension rests on:

1. *Addresses.* Masters `03`, `13`, `33`, `73` for P12 = A to D, for every WCM-CPU: gateway manual 83272304, pp. 7 and 40. The parameter
   exists on these automats: WTC 15-A … 32-A 83053005 p. 42, WTC 45-A 83240704 p. 46, WTC-OB 83314005 p. 47. Slave = master + 5
   (larger-cascades, section 1).
2. *Requests.* The check byte of a `50 22` or `50 00` request covers the register or memory address alone ([register-crc.md](register-crc.md)).
3. *Same automat, same answers.* On the WTC-GB the same requests were read at two addresses, `08` and `18`
   ([bc-automat-software.md](bc-automat-software.md)). The vendor's tool picks its form by the identification, not by the address, at `08`, `18`, `38`,
   `78` and `f8` ([vendor-software-analysis.md](vendor-software-analysis.md), [vendor-tool-bus-scan.md](vendor-tool-bus-scan.md)).
4. *Selection.* A file loads only for an automat that answers the scan at that address with that very software or hardware.

**Level.** The reads stay public, as those of `bc3`, `bc4`, `em4` to `em8` and `fs4` did on the same grounds: what is proven belongs to the automat,
and only the address is new. The alternative, `NOT_YET_CONFIRMED` on every line, would hide from an owner of such a cascade values proven on the
same automat.

## Which mixes the manuals allow

The manuals of the manager name gas boilers only (83258404 p. 8); those of the oil boiler offer A to E and an alarm for a lost cascade
manager (83314005 pp. 47, 108). A mix of oil and gas, or of WTC-A and WTC-GB, is **neither allowed nor forbidden** in what was read. The files make
no claim about it: each depends on its own boiler only.

## Left out

- **Software 03.06** (`ga306`): its reads were answered at `f6`, the automat's second participant. In a cascade `f6` is the manager, and no
  read of this software at its own address is on record.
- Software or hardware without a file at `08`: 04.24, WTC-OB 51.01 and others. Software 02.16 has a file at `08` from 4.8.0, and none at the other addresses.

## Not verified

- Any answer of these automats at `18`, `38` or `78`.
- The heat demand to an automat other than the WTC-GB: whether the manager sends it the same layout.
- `50 0a` and `05 04` from `33` and `73`, and the layout an automat other than the WTC-GB gives them. That holds for `13` and `03` as well.
- Whether these automats still answer at `f6` or broadcast from `f1` under a manager.

One scan of such a cascade and one read of `SupplyTemp` on each boiler settle the main point.

## Date

2026-12-25.
