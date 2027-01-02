# eBUS on Weishaupt Heating Systems: Architecture, Protocol, and `ebusd` Definitions

This document synthesises what reverse engineering, live bus captures, static analysis of the
vendor's diagnosis software, bus-simulator sessions, and contributor reports have established about
eBUS communication on Weishaupt heating systems (WTC condensing gas and oil boilers, Kromschröder
WCM controllers, and TEM WRSol solar controllers), and explains how the `ebusd` message definitions
published from this workbench are structured.

Every protocol fact stated here traces back to an evidence record under `evidence/` or a design
specification under `docs/reference/` (notably [ebus-protocol.md](ebus-protocol.md),
[ebusd-extension-spec.md](ebusd-extension-spec.md), [hypotheses.md](hypotheses.md), and
[companion-contract.md](companion-contract.md)). Facts observed only in the vendor's service tool
or on the bus simulator are explicitly distinguished from facts verified on real hardware.

**Notation.** Bytes are written in hexadecimal (`0x` prefix in prose, bare pairs in telegrams).
A master-to-slave telegram is written `QQ ZZ PB SB NN <master data> / NN <slave data>`, where `QQ`
is the source (master) address, `ZZ` the destination address, `PB SB` the two-byte service code,
and `NN` the payload byte count. Master-to-master and broadcast (`ZZ = fe`) telegrams have no slave
data section.

---

## 1. Bus Addressing and Device Identification

### 1.1 eBUS Master and Slave Address Pairs

eBUS separates participants into **masters** (allowed to initiate a telegram after winning bus
arbitration) and **slaves** (allowed only to answer a request addressed to them). A physical device
that both initiates and answers holds a pair of addresses related by the standard eBUS rule:

```
slave_address = (master_address + 5) & 0xFF
```

Valid master addresses have each nibble in `{0, 1, 3, 7, F}` (whose bit patterns determine priority
during open-collector wired-AND arbitration on the two-wire 2400-baud bus); for example, master `03`
pairs with slave `08`, master `30` with slave `35`, and master `ff` wraps around (`0xff + 5 = 0x104`)
to slave `04`. Slave-only expansion modules (such as the WCM-EM heating modules) hold only a slave
address (`51`–`57`) and never initiate traffic.

```mermaid
flowchart LR
    subgraph Bus["Two-Wire eBUS (2400 Bd, SYN 0xAA)"]
        direction TB
        KA["System Manager WCM-KA<br/>Masters: 10, f1 | Slaves: 15, f6, 50 (em1)"]
        B1["Boiler A (WCM-CPU)<br/>Master: 03 | Slave: 08"]
        B2["Boiler B..E (WCM-CPU)<br/>Masters: 13..f3 | Slaves: 18..f8"]
        EM["Heating Modules WCM-EM #2..#8<br/>Slaves only: 51..57"]
        FS1["Room Unit WCM-FS #1 (or dual #1+#2)<br/>Master: 30 (and 70) | Slave: 35 (and 75)"]
        FSN["Room Units WCM-FS #3..#8<br/>Masters: f0..1f | Slaves: f5..24"]
        SOL["Solar WRSol (TEM) / WCM-SOL<br/>Slave: 15 or fc (or 06..16)"]
        EXT["External Masters<br/>ebusd: 31/36 | Service Tool: ff/04 | WCM-COM: ff/04"]
    end
```

### 1.2 Address Map of Weishaupt / Kromschröder Systems

Combining live scans across installations (`evidence/ebus-protocol.md`,
`evidence/bench-third-party-installations.md`), the vendor's eBUS/Modbus gateway manual (83272304,
pp. 7–8, 40), and disassembly of the diagnosis tool's scan tables (`evidence/vendor-tool-bus-scan.md`):

| Device Class | Master (`QQ`) | Slave (`ZZ`) | `ebusd` Circuit | Notes |
|---|---|---|---|---|
| **Boiler automats A … E** (WCM-CPU, parameter `P12` = 1…5) | `03`, `13`, `33`, `73`, `f3` | `08`, `18`, `38`, `78`, `f8` | `bc1`–`bc5`, `ga12` / `ga12_2`–`5`, `ga315` / `ga315_2`–`5`, `ga306`, `ga216`, `ob` / `ob_2`–`5` | Reads go to the slave (`08`…); heat demands and memory/slot writes go to the master (`03`…). The vendor tool's scan table also has a 6th slot at `84`. |
| **System manager** (WCM-KA, cascade manager) | `10`, `f1` | `15`, `f6`, `50` | `ka` (`15`), `em1` (`50`) | One physical unit answering at three slave addresses: `15` (cascade/system), `f6` (heat-control side), and `50` (its integrated direct heating circuit #1). |
| **Boiler's own heat controller** (standalone boiler, no WCM-KA) | `f1` | `f6` | *(read via `ga306` at `f6`, or `08`)* | On single-boiler installations without a system manager, `f1`/`f6` is held by the boiler's internal heat-control side (`WWST`). |
| **Solar module** (WCM-SOL, Kromschröder `0x50`) | `10`, `f1` | `15`, `f6` | `wcmsol` | Shares the `15`/`f6` address slot with the WCM-KA; distinguished by identification byte 2 (`0x04`) and software version (e.g. `42.41`). |
| **Solar controller** (WRSol 2.0 / 2.40 / 2.1, TEM `0x10`) | — | `15`, `fc` (or `06`…`16`) | `wrsol` | Different manufacturer (`0x10`, TEM). Observed at `15` (WRSol 2.0 `SW2522`), `fc` (WRSol 2.40 `SW2422`), and `06` (WRSol 2.1 setting `04-020`, range 2…16). |
| **Heating modules #2 … #8** (WCM-EM) | — | `51` … `57` | `em2` … `em8` | Slave-only mixer/pump expansion boards. Circuit #1 (`50`) is on the WCM-KA or standalone mixer (`mc`). A hot-water module can sit at `05`. |
| **Room units / remote controls #1 … #8** (WCM-FS 1.x/2.0, WCM-FB) | `30`, `70`, `f0`, `17`, `37`, `77`, `f7`, `1f` | `35`, `75`, `f5`, `1c`, `3c`, `7c`, `fc`, `24` | `fs1` … `fs8` | One physical WCM-FS configured for two circuits answers at **both** `35` and `75`. When a circuit has a WCM-EM without a room unit, the module itself can answer at the room-unit slave address (`75`, `f5`, `1c`). |
| **Broadcast** | *(any)* | `fe` | `broadcast` | Unacknowledged one-way frames to all participants (`50 0a` status, `07 00` date/time, `fe 01` error text). |
| **`ebusd` daemon** | `31` (default) | `36` | — | Configurable via `--address`. Uses `-s ff` at runtime only when issuing privileged setting writes. |
| **Vendor diagnosis PC tool** (WCM-Diagnose) | `ff` | `04` | — | Default "PC address 255" in `Cxe.Ini`. |
| **Vendor active PC serial adapter** | `00` | `05` | — | Microcontroller interface (`SW 156.24`); master `00` scans 37 addresses with `07 04` every ~10 min (`evidence/master-00-slave-05.md`). |
| **Network gateway** (WCM-COM 1.0 Home / Expert) | `ff` (auto) | `04` | — | Documented as "automatic" address without `SYN` generator; observed operating as master `ff` on multiple installations (`evidence/wcm-com.md`). |
| **eBUS / Modbus gateway** (Unigate 2.0) | `00`, `10`, `11` | `05`, `15`, `16` | — | Uses `10` alone, `11` alongside a KA/SOL/FS, and `00` when writing values to room units or modules (83272304, p. 8). |

### 1.3 Scan Identification (`07 04`): What the Vendor Tool Sees vs. What `ebusd` Sees

Every addressable slave answers the standard eBUS identification service `07 04` (0 master data
bytes) with a **10-byte slave payload** (`evidence/vendor-tool-bus-scan.md`,
`docs/design/file-layout-proposal.md`):

```
QQ ZZ 07 04 00 / 0a  <MF> <ID0> <ID1> <ID2> <ID3> <ID4> <SW_hi> <SW_lo> <HW_hi> <HW_lo>
                      b0   b1    b2    b3    b4    b5    b6      b7      b8      b9
```

Example answers recorded on real buses:

- WTC-GB automat (`08`): `50 57 19 00 19 01 11 04 05 01` → Kromschröder (`0x50`), `'W'`, size/variant bytes, `SW=1104`, `HW=0501`
- WCM-KA manager (`15`): `50 57 01 00 00 00 66 18 ff 01` → Kromschröder (`0x50`), `'W'`, type `01` (manager), `SW=6618`, `HW=ff01`
- WCM-FS 2.0 dual-circuit unit (`35` & `75`): `50 57 02 00 18 00 27 26 ff ff` → type `02` (room unit), config `18` (circuits 1+2), `SW=2726`, `HW=ffff`
- WCM-FB remote control (`35`): `50 57 02 00 08 00 26 34 00 00` → type `02`, `SW=2634`, `HW=0000`
- Boiler's own controller (`f6`): `50 57 57 53 54 31 03 15 03 01` → ASCII `"WWST1"`, `SW=0315`, `HW=0301`

There is a fundamental mismatch between how the vendor's service tool and `ebusd` parse bytes `b1..b9`:

| Payload Bytes | Vendor Diagnosis Tool (`WCM-Diagnose`) | `ebusd` (`src/ebusd/scan.cpp`) | Practical Consequence for Definitions |
|---|---|---|---|
| `b0` (`MF`) | Must be `0x50` (Kromschröder); `0xc5` = DDC; `0x10` (TEM WRSol) = unknown | Maps `0x50` to manufacturer folder `kromschroeder/` (aliased to `wolf/` in `ebusd-configuration`), `0x10` to `tem/` | Weishaupt definitions live in `src/wolf/`, WRSol definitions in `src/tem/`. |
| `b1` (`ID0`) | `'W'` (`0x57`) check | Kept as lowercase `'w'` | File prefix is `ZZ.w.<circuit>…`. |
| `b2` (`ID1`, type) | Binary device family: `00`/`01` = KA, `02` = FS room unit, `03` = EM module, `04` = WCM-SOL, `57` (`'W'`) = `f6` heat control | Non-alphanumeric control bytes (`00`–`04`) are stripped; `'W'` survives (`wwst` at `f6`) | `ebusd` **cannot** tell a KA (`01`) from a WCM-SOL (`04`) at `15`, nor an FS room unit (`02`) from an EM module (`03`) answering at `75`/`f5`/`1c`, by ID alone. |
| `b3` (`ID2`) | Unused (`0x00` on KA, FS, EM) | **`0x00` terminates `STR:5` string parsing!** | Bytes `b4` and `b5` are never even read by `ebusd` on WCM controllers. |
| `b4..b5` (config / size) | Circuit mask (`08` = 1 circuit, `18` = 2 circuits, `48` = DHW module) or boiler rating | Lost (after `0x00`, or non-printable) | Dual-circuit mode and boiler kW rating are invisible to `ebusd`'s file selector. |
| `b6..b7` (`SW`) | Major byte `b6` selects firmware family / `.SYC` symbol table (`11`→R5, `96`→FS 1.x, `27`→FS 2.0, `26`→FB) | Parsed as 4-digit BCD `PIN`; file suffix `.SWxxxx` matches **exact 4 digits only** (no ranges or wildcards) | Boiler files key on exact `SWxxxx` (or `HWxxxx`); controller files omit `SW` so minor firmware revisions still load. |
| `b8..b9` (`HW`) | Board generation (`01`, `03`, `04`, `05` gas; `50`, `51` oil) and board revision | Parsed as 4-digit BCD `PIN`; **`0xff` in either byte yields replacement value `65535`** (`-`) | `HWff01` (KA) and `HWffff` (FS 2.0, EM 2.1) cannot be matched by `.HWxxxx` filenames, whereas WCM-FB (`HW0000`) and WTC-OB (`HW5103`) can. |

---

## 2. Telegrams, Services, and Bus Roles

### 2.1 Complete Service (`PB SB`) Reference

Weishaupt and Kromschröder equipment combine a few standard eBUS application-layer services
(`05 xx`, `07 xx`, `fe xx`) with two vendor-specific command namespaces: **`50 xx`** (`0x50` =
Kromschröder's manufacturer ID, carrying the Weishaupt payload CRC on register/memory access) and
**`09 xx`** (raw controller register/memory access without payload CRC).

| `PB SB` | Direction / Mode | Payload CRC (`0x5C`) | Role and Payload Summary |
|---|---|---|---|
| `07 04` | Master → Slave | No | **Device identification** (standard eBUS): empty request, 10-byte answer (`MF`, 5-byte ID, `SW`, `HW`). |
| `07 00` | Master → Broadcast (`fe`) | No | **System date, time, and outside temperature** (`Datetime`): 7 bytes (`temp2` outside temp, `btime`, `bdate`). Clock masters accept seconds literally: send at `:00` (`broadcast.tsp`). |
| `fe 01` | Master → Broadcast (`fe`) | No | **Error text broadcast**: ASCII status such as `E000` sent periodically by boilers, KA, and room units. |
| `05 07` | Master → Master (`03`..`f3`, `f1`) | No | **Heat and power demand** (`PowerDemand`, 9 bytes): flow setpoint, modulation / load request, DHW setpoint, status flags. Acts as a **10-minute safety heartbeat** on boilers. |
| `50 0a` | Master → Master (`10`) or Broadcast (`fe`) | No | **Status block 1** (`Status` / `KaStatus`, 13 bytes): operating phase (or fault number when error bit is set), burner/valve/pump flags, load %, flow/decouple/storage/DHW/outside temperatures. |
| `50 14` | Room Unit (`30`..) → Module (`50`..) | No | **Heating-circuit exchange** (`HcMode`): master sends requested flow setpoint, room temp, DHW setpoint & command flags; slave module returns operating mode, pump, mixer valves, actual flow & outside temps. |
| `50 09` | Room Unit / Gateway → `f1` or Boilers | No | **Installation start conditions**: 1-byte init notice (`03`) seen from room units (`30`, `f0` → `f1`) at start-up; sent cyclically (every 40 s or 15 min) by the Unigate gateway (83272304, p. 52). |
| `50 08` | Service Tool (`ff`) → Boiler (`08`) | No | **Internal automat state query**: two fixed requests issued by WCM-Diagnose after bus scan (`evidence/vendor-tool-bus-scan.md`). |
| `50 22` | Master → Slave | **Yes** (byte 0) | **Register read (CRC-protected)**: reads 1 to 4 (WCM) or up to 8 (boiler) 16-bit little-endian registers; slave returns `2 × N` value bytes. |
| `50 23` | Master → Slave (or Master) | **Yes** (byte 0) | **Register write (CRC-protected)**: writes one 16-bit register (`<crc> <reg_lo> <reg_hi> <val_lo> <val_hi>`) to slave (`/ 00` ack), or 9-byte gateway variant (`+ 5d 01 00 00`) to room-unit master. |
| `09 02` | Master → Slave | No | **Register read (unprotected)**: `<reg_lo> <reg_hi> 02` → `/ 02 <val_lo> <val_hi>`. Used by WCM-Diagnose on KA/FS and by room units polling modules every ~20 s. |
| `09 03` | Master → Slave (or Broadcast) | No | **Register write (unprotected)**: `<reg_lo> <reg_hi> <val_lo> <val_hi>` → `/ 00`. Same effect and `QQ` source restriction on WCM controllers as `50 23`. |
| `50 00` | Master → Boiler Slave (`08`..`f8`, `f6`) | **Yes** (byte 0) | **Automat memory read**: reads 1 to 4 slices (up to 16 bytes each) of RAM, EEPROM, or XRAM; slave answers `/ <N+1> <firstbyte> <data…>`. |
| `50 01` | Master (`ff`) → Boiler **Master** (`03`..`f3`) | **Yes** (byte 0) | **Automat memory write**: `<crc> [<area> <addr> <val> …]` (or area `05`/`06` 16-bit form on WTC-OB). Addressed to the boiler's master address, which acknowledges at the link layer and then sends `50 02`. |
| `50 02` | Boiler **Master** (`03`..`f3`) → Writer (`ff`) | No | **Asynchronous memory-write completion**: master-to-master callback `03 ff 50 02 01 00` (`00` = accepted, `01` = refused). |
| `50 03` | Master → Boiler Slave (`08`) | No | **Display-menu slot read** (WTC-A): `50 03 01 <slot>` → returns current parameter value, previous/next menu slot IDs, and lower bound (`evidence/wtc25a-sw0315-pump-and-load.md`). |
| `50 04` | Master → Boiler **Master** (`03`) | No | **Display-menu slot write** (WTC-A): `50 04 02 <slot> <val>`. Used by WCM-COM (`P30`) and third-party setups (`P42`/`P43`, `evidence/wtc-a-slot-writes.md`). |
| `09 00` | Master → WRSol Slave (`15`, `fc`) | No | **TEM solar controller RAM read**: `09 00 03 <addr_lo> <addr_hi> <len>` → returns `<len>` little-endian bytes (`src/tem/`). |

### 2.2 Autonomous Cyclic Traffic and Safety Watchdogs

Even with no external adapter connected, a Weishaupt eBUS carries continuous control loops
occupying roughly **13 % of bus capacity** (measured on the 2-boiler, 3-circuit test installation;
adding `ebusd` polling adds 2–3 %):

```mermaid
sequenceDiagram
    participant FS as Room Unit WCM-FS (30 / 70 / f0)
    participant EM as Heating Module WCM-EM (50 / 51 / 52)
    participant KA as System Manager WCM-KA (10 / f1)
    participant BC as Boiler Automat WCM-CPU (03 / 08)
    participant ALL as Broadcast (fe)

    loop Every ~10–20 s
        FS->>EM: 50 14 HcMode (flow setpoint, room temp, DHW req)
        EM-->>FS: / mode, pump, mixer valves, flow & outside temp
        FS->>EM: 09 02 / 09 03 background register sync
        FS->>KA: 05 07 PowerDemand (to master f1)
    end
    loop Every ~10–30 s (mandatory < 10 min or W80 lockout!)
        KA->>BC: 05 07 PowerDemand (10 -> 03, 13: setpoint, load %)
        BC->>KA: 50 0a Boiler Status (03 -> 10: phase, flame, load, temps)
        KA->>ALL: 50 0a System Status (f1 -> fe: manager state, B22, DHW, outside)
    end
```

Three architectural subtleties govern how `ebusd` decodes these passive frames:

1. **The 10-minute `05 07` watchdog (`W80`).** A boiler automat waiting for bus control must receive
   a `05 07` heat-demand frame within 10 minutes (from a WCM-KA, WCM-FS, solar controller, or
   gateway). Otherwise it locks out with warning **W80**, disables fault-report outputs, sets the
   alarm bit in `50 0a`, and puts `80` in the operating-phase byte (83272304, p. 52).
2. **Dual meaning of the `f1 → fe` status broadcast (`50 0a`).** On a standalone boiler (WTC-A,
   WTC-OB, WTC-GB without a WCM-KA), `f1` is the boiler's own controller and `50 0a` reports the
   **boiler's** burner phase, gas/oil valves, load, and temperatures every 30 s. When a WCM-KA
   system manager is on the bus, each boiler sends its `50 0a` privately to master `10`
   (`ka/Boiler1Status`…), while `f1` is the **system manager**, broadcasting its *own* aggregate
   state every 10 s (phase always `0`, load `0xff`, byte 5 = decouple sensor `B22` instead of
   boiler supply, `BoilerDemand` and `DHWLoad` flags; `evidence/kastatus-manager-fields.md`).
3. **Fault numbers multiplexed into `OperatingPhase`.** Both WTC-GB and WTC-A automats reuse byte 1
   (`OperatingPhase`) of `50 0a` to transmit the active fault/warning number (e.g. `33` for outside
   sensor fault, `80` for W80) whenever the error bit (`0x80` of byte 2) is set
   (`evidence/broadcast-kastatus.md`).

---

## 3. Checksums and Data Integrity: Three Distinct Layers

Reverse engineering uncovered **three completely different 8-bit integrity mechanisms** operating at
different layers. Confusing them causes either rejected frames or boiler lockouts:

| Layer | Where It Sits | Algorithm / Polynomial | Scope | Who Computes It |
|---|---|---|---|---|
| **1. eBUS Link-Layer CRC** | End of master part & end of slave part on the wire | CRC-8, poly **`0x9B`**, init `0x00`, over wire-escaped bytes (`0xA9`/`0xAA`) | Every eBUS telegram | eBUS hardware adapter & `ebusd` (`SymbolString::updateCrc`); invisible in payloads |
| **2. Weishaupt Payload CRC** | **First master data byte** (`data[0]`, right after `NN`) | CRC-8, poly **`0x5C`**, init `0x00`, no reflection, over unescaped `data[1..NN-1]` | Services `50 22`, `50 23`, `50 00`, `50 01` only | Precomputed in CSV for reads; computed at runtime by `ebusd` fork (`@wcrc` / `crc`) or bridge for writes |
| **3. Boiler EEPROM Block Check Byte** | Last byte of the stored parameter block in boiler EEPROM & RAM (`0x51` on WTC-GB, `0x3c` on WTC-A) | **1-bit-per-byte** left shift with XOR feedback **`0x21`** on overflow, inverted (`0xFF - v`) | 54-byte (`0x1b..0x50`) or 37-byte (`0x17..0x3b`) installer parameter block | Boiler panel, WCM-Diagnose, or `weishaupt2mqtt` guarded boiler-write sequence |

### 3.1 The Weishaupt Payload Checksum (CRC-8, Polynomial `0x5C`)

Originally spotted on WTC read requests by `@J0EK3R` (2017) and verified across all Weishaupt WCM
and Wolf controller writes (`evidence/register-crc.md`, `evidence/register-write-crc.md`), this
checksum protects the unescaped master payload bytes following it (`data[1:]`).

Starting from `init = 0x00` and shifting 8 bits per byte with polynomial `0x5C` (which is
mathematically identical to initialising `c = data[1]` and folding `data[2:]`):

```python
def weishaupt_crc(covered: bytes) -> int:
    """CRC-8 (poly=0x5C, init=0x00, no reflection) over master bytes after the CRC byte."""
    c = 0
    for b in covered:
        c ^= b
        for _ in range(8):
            c = ((c << 1) ^ 0x5C) & 0xFF if (c & 0x80) else (c << 1) & 0xFF
    return c
```

*(Note: in `c = covered[0]` form, the 8-bit shift runs on `c` **before** `c ^= next_byte`, which
produces the exact same result because starting at `0` shifts `0` eight times before XORing
`covered[0]`.)*

Verified vectors from live bus captures:

| Operation | Service | Covered Bytes (`data[1:]`) | CRC (`data[0]`) | Full Master Payload (`NN data…`) |
|---|---|---|---|---|
| Read register `0x0025` (`BlockingTime`) | `50 22` | `25 00` | `4c` | `03  4c 25 00` |
| Write `2` to register `0x0025` | `50 23` | `25 00 02 00` | `cc` | `05  cc 25 00 02 00` |
| Read 3 holiday registers (`0x011b`–`0x011d`) | `50 22` | `1b 01 1c 01 1d 01` | `d9` | `07  d9 1b 01 1c 01 1d 01` |
| Read 16 EEPROM bytes at `0x01d8` | `50 00` | `06 01 f2 d8` | `e8` | `05  e8 06 01 f2 d8` |
| Write `P32 = 5` (`0x45`) & check byte `0x3f` to EEPROM | `50 01` | `02 1d 45 02 51 3f` | `8f` | `07  8f 02 1d 45 02 51 3f` |
| 9-byte gateway write (`0x0142 = 4` + tail) | `50 23` | `42 01 04 00 5d 01 00 00` | `d8` | `09  d8 42 01 04 00 5d 01 00 00` |

**Crucial asymmetry between reads, controller writes, and boiler writes:**

- **Reads (`50 22`, `50 00`) have static payloads** (only register numbers or memory descriptors),
  so their CRC byte is constant and precomputed at TypeSpec compile time. Any stock `ebusd` can send
  every read definition.
- **Writes (`50 23`, `50 01`) include the value inside the CRC coverage**, so the right CRC changes
  with the written value. Stock `ebusd` has no dynamic CRC field and sends the precomputed read
  placeholder byte regardless of the value.
- **WCM controllers do not check the CRC on writes!** Systematic 24-write matrix testing on live
  hardware (`evidence/write-methods.md`) proved that the system manager (`15`), room units (`35`),
  and heating modules (`51`) accept `50 23` writes with an inverted or placeholder CRC identically
  to a valid CRC (just as they accept `09 03` without any CRC). **Therefore, stock `ebusd 26.1`
  writes every WCM controller setting end-to-end.**
- **Boiler automats (`50 01`) and strict Wolf registers do require a valid CRC**, which the fork
  `aghulas/ebusd` (`v26.1-weishaupt.3`, `crc=crc8;poly=5c` / `[WCRC]`) computes at send time and
  verifies on receipt.

### 3.2 Boiler EEPROM Parameter-Block Check Byte (`0x21` Shift-XOR)

The installer parameter block in a boiler automat's EEPROM is protected as a whole by a trailing
check byte (`evidence/bc-parameter-block-check-byte.md`, `evidence/wtc-a-stored-settings-map.md`):

- **WTC-GB (`SW1104`, table `WH11928`)**: 54 bytes at EEPROM `0x1b..0x50` → check byte at **`0x51`**
  (mirrored in RAM at `0xad..0xe0` → **`0xe1`**).
- **WTC-A (`SW0216`, `SW0306`, `SW0315`, `SW1200`)**: 37 bytes at EEPROM `0x17..0x3b` → check byte
  at **`0x3c`** (mirrored in RAM at `+0x69` → `0xa5` on `02.16`/`03.15`, or `+0x92` → `0xce` on
  `12.00`).

Unlike a standard CRC-8, this algorithm shifts left **once per byte** (not eight times):

```python
def parameter_block_check_byte(block: bytes) -> int:
    """Computes the trailing EEPROM check byte (0x51 on WTC-GB, 0x3c on WTC-A)."""
    v = 0
    for b in block:
        v <<= 1
        if v > 0xFF:
            v = (v - 0x100) ^ 0x21
        v ^= b
    return 0xFF - v
```

Verified across 13 full EEPROM reads on two WTC-GB boilers (5 distinct parameter states, 0
mismatches) and on WTC-A dumps plus WCM-Diagnose simulator writes
(`evidence/vendor-tool-boiler-writes-simulated-2026-12-28.md`). If a parameter byte is modified in
EEPROM without updating the check byte, WCM-Diagnose raises `"CRC-Error!"` on the next read and the
boiler manual documents **Fault 51** (*"database not valid"*, locking out the burner until
reconfigured via `P10`).

---

## 4. Multiple Access: Arbitration, Identities, Permissions, and Data Paths

Working with Weishaupt systems on eBUS involves four distinct "multiple access" phenomena: physical
multi-master contention, source-address permission gating, single devices wearing multiple bus
identities (or sharing backing stores), and multiple protocol paths exposing the same physical data.

### 4.1 Multi-Master Arbitration and the `ff` Address Collision Hazard

eBUS is a multi-master bus synchronized by `SYN` (`0xAA`) symbols generated every ~40 ms when the
bus is idle. Any master wishing to transmit puts its `QQ` byte on the wire after `SYN` and compares
each transmitted bit with the wired-AND bus state; a loser backs off cleanly **provided every master
has a unique `QQ` address**.

If two active participants transmit with the **same** source address `QQ` at the same `SYN`,
arbitration cannot separate them and their frames collide mid-payload:

- `ebusd` listens and polls at `QQ = 31` (`ZZ = 36`), which never collides with any Weishaupt
  device.
- However, **almost all WCM settings require `QQ = ff` to be accepted** (§4.2). Three external
  actors can claim `ff`:
  1. **WCM-Diagnose** (vendor PC service tool, hardcoded default `ff` / `04`);
  2. **WCM-COM** (vendor HTTP/LAN gateway, whose "automatic" master address was captured as `ff` on
     real installations, `evidence/wcm-com.md`);
  3. **`ebusd` / `weishaupt2mqtt`** when sending a setting write (`ebusctl write -s ff …`).
- **Rule of operation**: never hardcode `@qq(0xff)` in TypeSpec definitions (keep `ebusd` at `31`
  for all reads), never send `-s ff` writes while WCM-Diagnose is connected, and detect foreign
  master `ff` traffic when coexisting with a WCM-COM (`docs/design/design-wcm-com.md`).

### 4.2 Source-Address Access Control (*"Acknowledged Is Not Taken"*)

A 24-write controlled experiment (`evidence/write-methods.md`: 3 write encodings × 2 source
addresses `ff` and `31` × 4 registers across KA, FS, and EM) established how WCM controllers guard
their settings:

| Target & Register | Setting | From `QQ = ff` (or `00`) | From `QQ = 31` (`ebusd`) | Link-Layer Slave Reply |
|---|---|---|---|---|
| `15` `0x0025` | `ka/BlockingTime` | **Stored** | **Silently ignored** | `/ 00` (ACK) in **both** cases |
| `35` `0x011b` | `fs1/HolidayStartDay` | **Stored** | **Silently ignored** | `/ 00` (ACK) in **both** cases |
| `51` `0x0a14` | `em2/RoomFrostProtectionTemp` | **Stored** | **Silently ignored** | `/ 00` (ACK) in **both** cases |
| `51` `0x012b` | `em2/SupplyMinTemp` | **Stored** | **Stored** | `/ 00` (ACK) |
| `35`/`50`/`f5` `0x1410`..`0x1a72` | Weekly time-program slots | **Stored** | **Stored** | `/ 00` (ACK) |

Key takeaways:

1. **Permission is checked per register based on `QQ`**, independent of whether `50 23` (valid or
   bad CRC) or `09 03` is used. The Unigate manual confirms `00` is also accepted for external
   setpoint writes.
2. **Link-layer `ACK` (`00`) never proves a write succeeded.** A write from an unauthorized `QQ`
   (or an out-of-range value such as month `0` on a room unit, or a write to a shared-store mirror
   like `75`) is acknowledged `/ 00` while the register remains untouched. **Only a read-back from
   the device proves a write took effect.**

### 4.3 Multi-Identity Devices, Shared Stores, and Split Master/Slave Endpoints

Physical packaging and eBUS addressing do not map 1-to-1 on Weishaupt systems:

1. **WCM-KA System Manager (`10`/`15`, `f1`/`f6`, and `50`):**
   - `15` (`ka`) answers system/cascade settings and statuses, and receives boiler statuses at master `10`.
   - `50` (`em1`) is the manager's built-in direct heating circuit #1 and hot-water/circulation
     schedule store. Its 42 DHW and circulation program slots can be read identically at `15` and at
     `50`, so `em1` is the canonical read/write circuit and `ka`'s duplicate reads are marked as
     `@auth("service")` alternates (`evidence/modules-programs.md`).
   - `f1`/`f6` is the manager's heat-control identity (receiving room-unit `05 07` demands at `f1`
     and broadcasting `50 0a` from `f1`).
2. **Dual-Circuit Room Unit WCM-FS (`30`/`35` + `70`/`75` in one housing):**
   - Configured with circuit mask `0x18`, a single wall unit impersonates **both** room unit #1
     (`30`/`35`, `fs1`) and room unit #2 (`70`/`75`, `fs2`) — WCM-Diagnose skips scanning `75` when
     it sees `0x18` at `35`, whereas `ebusd` scans both.
   - **Split vs. shared backing store (`evidence/room-units-shared-store.md`):** Each address keeps
     its own heating curve (`GradientCurve`), circuit type (`HeatingCircuitType`), and flow limits
     (`SupplyMaxTemp`). However, weekly time programs (`HCProgram1/2`, `DHWProgram`, `CircProgram`),
     `RoomSetbackTemp`, `RoomFrostProtectionTemp`, `OperatingMode`, holiday dates, and DHW/legionella
     settings are answered by `75` directly from `35`'s non-volatile store (with zero bus traffic
     between `35` and `75`). **Writing a program slot or setback setpoint to `75` is acknowledged
     `00` and lost**; writes must target `35` (modeled in `metadata/weishaupt.toml` via
     `shared_with = "fs1/<Name>"`).
3. **Heating Modules Answering at Room-Unit Addresses (`75`, `f5`, `1c`…):**
   - When a heating circuit is driven by a WCM-EM without a dedicated room unit, the module answers
     `07 04` at the corresponding room-unit slave address (`type = 0x03`, software `23.05`, `72.03`,
     or `32.34`; `evidence/room-unit-or-module.md`). Because `ebusd` drops byte 2 (`0x03`), `fs2`
     or `fs3` can load on a module; clients check register `0x0199` (`UnitVersionMajor`: `323` or
     `372` = module vs. `196` or `327` = room unit) to suppress room-unit writes, while `fs4`–`fs8`
     gate room-unit messages by software version.
4. **Boiler Automats Split Across Slave (`08`..`f8`), Master (`03`..`f3`), and `f6`:**
   - Standard `ebusd` scans only slave addresses (`08`, `18`…), so all boiler definitions live in
     `08.w.*`, `18.w.*`, etc.
   - Yet three operations target a different address from inside that file via `@zz(...)`:
     - `PowerDemand` (`05 07`) is received passively at the boiler's **master** address (`@zz(0x03)`).
     - `50 01` EEPROM writes (`memwb`) and `50 04` slot writes must be addressed to the boiler's
       **master** address (`@zz(0x03)`, `@zz(0x13)`), which replies asynchronously as master `03` →
       `ff` with `50 02`.
     - On WTC-A `SW0306` (`08.w.ga306.SW0306.tsp`), the automat is identified by scanning `08`, but
       its `50 00` memory blocks are answered at **`@zz(0xf6)`**.

### 4.4 Multiple Software Paths to the Same Value

One physical quantity is often reachable in two to four ways on the bus:

- **Service equivalence on WCM controllers:** `50 22` (with CRC) and `09 02` (without CRC) return
  the exact same bytes for any WCM register; `50 23` and `09 03` write identically.
- **Cross-representation on boilers:** For example, on a WTC-GB, supply temperature appears in the
  `50 0a` broadcast, in `50 22` register `0x000d` (`0.1 °C`, info `i35`), and in `50 00` RAM `0x68`
  (`1 °C`); burner hours appear in `50 00` EEPROM `0x01e9` (24-bit) and `50 22` register `0x022a`
  (16-bit); parameter `P32` lives in EEPROM `0x1d` (`SupplySwitchDiff`), RAM `0xad`, and `50 22`
  register `0x0022` (`FlowDifferential`, which did not immediately refresh when EEPROM updated while
  idle; `evidence/bc-p32-memory-write-2027-01-01.md`).
- **Single vs. grouped requests in `ebusd`:** `ebusd` indexes definitions by `(QQ, ZZ, PBSB, ID)`.
  A grouped `50 22` read of 3 registers has a 7-byte ID and its own CRC, so in stock `ebusd` it is a
  separate message with a separate MQTT topic that **does not** update the single-register messages.

To give users and integrations **exactly one public message name per value** while still optimizing
bus polling and preserving diagnostic routes:

1. **Composite reads (`@fills`)** let an unpublished grouped "carrier" telegram populate and publish
   the individual single-register target messages in the fork build of `ebusd` (§6.4).
2. **Alternate paths (`@auth("service")`)** record proven secondary read routes (such as polling a
   register on a WTC-OB or WTC-A whose primary value normally arrives only in an unpollable passive
   `50 0a` broadcast) under the `service` access level, linked to their public twin in
   `metadata/weishaupt.toml` (`docs/reference/hypotheses.md`, "Alternate paths").

---

## 5. Registers and Memory Spaces

Static analysis of `WCM-Diagnose` (`evidence/vendor-software-analysis.md`, 3 447 decoded item
constructors across 39 forms and 36 `.SYC` firmware symbol files) confirmed that Weishaupt's product
line is split into two internal architectures:

1. **Register-addressed controllers** (`KA`, `FS`, `EM`, `FB`, `WCM-SOL`, plus a partial register
   interface on `WTC-GB` and `WTC-OB`);
2. **Memory-addressed boiler automats** (`WTC-GB`, `WTC-A`, `WTC-OB`, and `TEM WRSol`).

### 5.1 The 16-bit Register Model (`50 22` / `50 23` and `09 02` / `09 03`)

#### Framing and Endianness

Register numbers and register values are **16-bit little-endian** (`<lo> <hi>`):

```
# Read 1..k registers with CRC (50 22):
QQ ZZ 50 22 <1+2k>  <crc> <r1_lo> <r1_hi> … <rk_lo> <rk_hi>
/ <2k>  <v1_lo> <v1_hi> … <vk_lo> <vk_hi>

# Read 1 register without CRC (09 02):
QQ ZZ 09 02 03  <reg_lo> <reg_hi> 02
/ 02  <val_lo> <val_hi>

# Write 1 register with CRC (50 23) or without CRC (09 03):
ff ZZ 50 23 05  <crc> <reg_lo> <reg_hi> <val_lo> <val_hi>   / 00
ff ZZ 09 03 04        <reg_lo> <reg_hi> <val_lo> <val_hi>   / 00
```

*(Gateway / master-addressed write variant used by WCM-COM and Wolf gateways to room-unit masters
`30`, `70`, `f0`, `17`: `ff <master_ZZ> 50 23 09 <crc> <reg_lo> <reg_hi> <val_lo> <val_hi> 5d 01 00 00`.)*

#### Data Types, Sentinels, and Encodings

Every register returns 2 bytes on the wire, interpreted according to the register's codec:

- **Numeric & bit-field types** (the 7 register codecs of WCM-Diagnose): `UIN` / `SIN` (16-bit
  unsigned/signed, often `/ 10` for `0.1 °C` or `0.1 K`, or `* 10` for maintenance hours), low-byte
  `UCH` / `SCH` with high byte `0x00` (enums, percentages, dates), high-byte fields, 16-bit bitmasks
  (status words), and packed quarter-hour time slots (`<stop_15min> <start_15min>`, where `0x80 0x80`
  = unused slot, `0x00..0x60` = `00:00..24:00` in 15-minute steps).
- **Two distinct "missing" conventions (`evidence/no-value-registers.md`):**
  - **`0x8000` (`00 80` on the wire) = "no value"**: the function, circuit option, or parameter does
    not exist or is inactive (e.g. `FloorDryingTemp` when screed drying is off, cascade sequence
    slots when fixed). In `ebusd`, signed 16-bit types (`SIN` and derived scalars like `otemp10`)
    use `0x8000` as their native replacement value (`-` / `null`), whereas unsigned registers that
    can answer `0x8000` must use a type or replacement rule that recognises it.
  - **Ordinary negative sentinel = physical sensor not fitted**: an unconnected NTC input returns a
    valid signed integer representing **`-40.0 °C`** (`70 fe` = `-400`) on boiler automats, or
    **`-100.0 °C`** (`18 fc` = `-1000`) on WCM controllers (`KA`, `EM`, `FS`).

#### Grouping Limits and Indirect Selector Windows

- **Grouped `50 22` reads (`evidence/grouped-reads.md`):** Registers in a single `50 22` need not be
  contiguous. Every WCM device tested (`15`, `35`, `75`, `f5`, `51`, `52`) answers up to **4
  registers** (8 data bytes) per telegram; asking for 5 or 6 returns an empty `/ 00` answer, and 8
  times out. WTC-GB boilers answer **8 registers** (16 bytes) in one telegram.
- **No grouped `50 23` writes (`evidence/write-methods.md`):** Sending two `(register, value)` pairs
  in one `50 23` is acknowledged `/ 00`, **but the controller discards all pairs except the last
  one** (verified in both orders). Multi-register values (such as a 3-register holiday date) must be
  written one telegram per register.
- **Selector-indexed windows:** Fault histories on WCM controllers (`KA`, `FS`) use register
  `0x0b9a` (`2970`, `HistorySelector`) as an index pointer (`0..9`) that changes what registers
  `0x0b9b..0x0ba3` (`2971..2979`: code, type, device, timestamp) return. Because selecting an entry
  requires a prior write (`09 03` to `0x0b9a`), definitions expose only the currently selected slot
  read-only and `scripts/hypotheses.py` forbids selector-dependent reads (`NEEDS_WRITE`).

### 5.2 The Boiler and Solar Memory Model (`50 00`, `50 01`/`50 02`, `50 03`/`50 04`, `09 00`)

#### Why Boiler Automats Expose Raw Memory

WTC boiler automats (`WCM-CPU` across generations 1 to 5 and oil `WTO`/`WTC-OB`) run 8051-family
firmwares whose variables move between firmware revisions. Rather than maintaining a full register
abstraction, Weishaupt's service tool ships **36 binary `.SYC` symbol files** (`0001360`…`0012366`,
`WH04370`, `WH11928`). Each file maps internal C/assembly symbol names to 16-bit addresses across
five tables (`RAM`, `bits` at byte `0x20 + bit // 8`, `SFR`, `constants` holding `EEA_*` EEPROM
addresses and `BASE__SUFFIX` bitmasks, and `XRAM`). Because memory layouts differ by firmware,
boiler `ebusd` files are strictly keyed by software or hardware version (`.SW1104`, `.SW0315`,
`.SW0306`, `.SW0216`, `.SW1200`, `.HW5103`).

#### Reading Memory with `50 00`

A `50 00` request contains the `0x5C` CRC followed by one or more 2-byte **items**:

```
QQ ZZ 50 00 NN  <crc> <item_1> [<item_2> …]
/ <1 + total_bytes>  <firstbyte> <slice_1_bytes…> [<slice_2_bytes…> …]
```

Each 2-byte item `<code_byte> <addr_byte>` works as a mini state machine:

| `<code_byte> <addr_byte>` | Meaning | Example |
|---|---|---|
| `06 <hh>` | Sets the **high address byte** (`0xhh`) for the items that follow (`0x00` by default) | `06 01` → high byte `0x01` |
| `<n><z> <ll>` | High nibble `n` (`0..f`): reads **`n + 1` bytes** (1 to 16 bytes max per item). Low nibble `z`: **memory area**. `<ll>`: **low address byte** (`0xhhll`). | `f2 d8` (after `06 01`) → `0xf + 1 = 16` bytes from area `2` (EEPROM) at `0x01d8` |

Tested memory areas (`z`, `evidence/ebus-protocol.md` §6, `evidence/grouped-reads.md`):

- **`z = 1` (RAM):** live sensor temperatures, input/output bitfields (`0x20..0x2f`), operating
  state, and the RAM working copy of installer settings.
- **`z = 2` (EEPROM):** non-volatile installer parameters (`P` codes), manufacturer parameters (`S`
  codes), 24-bit operating/burner counters, per-fault counters, and the circular fault-history log.
- **`z = 3` (XRAM):** external RAM (`03 b2` addresses `0xf0b2`, e.g. burner load, fan set speed,
  cycle lock; or full 16-bit XRAM with `06 <hh>` on WTC-OB / WTC-A).
- **`z = 4` / `5`:** area `4` echoes the low address byte; area `5` returns zeros on WTC-GB and a
  2-byte ASCII firmware family tag (`"04"` at `0xf1`) checked by WCM-Diagnose on WTC-OB.
- **Safety warning on undocumented areas (`z = 0, 7..f`):** `0` returns NAK, `7` times out, and
  probing area `8` caused a live boiler automat to replay stale buffers and time out on the next
  request — **never probe areas `8..15` on a real boiler**.

**The mandatory `firstbyte` check:** Every `50 00` slave answer begins with one status byte before
the requested data. In a valid read, **`firstbyte == 0x00`**. Occasionally, when the automat is busy,
it sets `firstbyte` to a non-zero count (typically the number of requested or undelivered bytes) and
fills the data bytes with zeros or stale status bytes (`evidence/wtc25a-sw0315-live-values.md`).
Every `50 00` definition decodes `firstbyte` (and composite/conditioned reads require
`FirstByte == 0`); any answer with `firstbyte != 0` must be discarded.

#### Bit-Packed Parameters and Hardware-Dependent Meanings

In EEPROM parameter blocks, multiple installer settings frequently share a single byte (`BI0_4`,
`BI4_4`, `BI0_3`, single bits `BI0`..`BI7`), or change meaning depending on boiler options:

- On WTC-A (`03.15` / `12.00`), EEPROM `0x19` packs `P34` (bits 0–3), `P11`, and `P71`; `0x1f` packs
  `P41`, `P21`, and `P40`; `0x22` packs `P45` and `P51` (`evidence/wtc-a-stored-settings-map.md`).
- On WTC-GB (`11.04`), EEPROM `0x1d` holds `P32` in its low nibble (`BI0_4`); `0x38` packs `P41`
  (bits 0–6) and `P40` (bit 7); and bytes `0x47`–`0x48` encode `P13`/`P16`/`P17` **only when no flue
  gas damper is configured** in `0x4e` (`evidence/bc-packed-parameters.md`).

#### Writing Boiler Memory (`50 01` / `50 02`) and Display Slots (`50 03` / `50 04`)

1. **EEPROM vs. RAM mastership on WTC-GB (`evidence/bc-p32-memory-write-2027-01-01.md`,
   `evidence/bc-settings-memory-write-2027-01-02.md`):**
   - `50 01` is sent from `ff` to the boiler's **master** address (`03`, `13`…):
     `ff 13 50 01 07 <crc> 02 <eeprom_addr> <new_byte> 02 51 <new_check_byte>`.
   - The automat acknowledges the frame and immediately sends its own master-to-master telegram
     `13 ff 50 02 01 00` (`00` = accepted, `01` = refused).
   - Live tests proved that **EEPROM is the master and RAM is a periodic mirror**: writing RAM alone
     (`01 ad … 01 e1 …`) was overwritten from EEPROM within 18 seconds, whereas writing EEPROM alone
     propagated automatically to the RAM copy within 18 seconds!
   - Unlike WCM-Diagnose (which sends value, check byte, and RAM copies in 3–5 separate `50 01`
     telegrams and leaves the EEPROM corrupted with `"CRC-Error!"` if the second telegram fails;
     `evidence/vendor-tool-boiler-writes-simulated-2026-12-28.md`), sending **both the modified
     parameter byte and the recomputed `0x51` check byte in a single 7-byte `50 01` telegram** is
     atomic: the block is never left with an invalid checksum.
2. **WTC-OB hybrid writes (simulator only):** WCM-Diagnose writes some WTC-OB settings via `50 23`
   registers (`P36`, `P39`) and others via `50 01` 16-bit area-6 working-copy commands
   (`05 <hi> 06 <lo> <val>` at `EEPROM - 0x43 + 0xe2ac`) without touching EEPROM directly.
3. **WTC-A display-menu slots (`50 03` / `50 04`):** `50 03 01 <slot>` reads a 5-byte descriptor
   (`[current_value, prev_slot, next_slot, min_lo, min_hi]`) mirroring the boiler panel's linked
   menu list; `50 04 02 <slot> <value>` (to master `03`) writes the slot (`P30` from WCM-COM, `P42`
   reported by an owner; `evidence/wtc-a-slot-writes.md`).
4. **TEM WRSol RAM reads (`09 00`):** Solar controllers manufactured by TEM (`0x10`) return zeros to
   `09 02` but answer `09 00 03 <addr_lo> <addr_hi> 02` with 16-bit little-endian RAM values (e.g.
   `0xf48a` collector/tank temperatures, pump speeds, kW power, and kWh/MWh yields, shifted by
   `+0x0c` between `SW2422` and `SW2522`; `src/tem/`).

---

## 6. How Definitions Are Structured for `ebusd`

### 6.1 TypeSpec Source Pipeline and Multi-Language Compilation

CSV files are never edited by hand. Every definition is authored in **TypeSpec** using the
`@ebusd/ebus-typespec` compiler/emitter on the `weishaupt` branch of `aghulas/ebusd-configuration`:

```mermaid
flowchart LR
    TSP["TypeSpec Sources<br/>src/wolf/*.tsp + src/tem/*.tsp"] --> EMIT["ebus-typespec Emitter<br/>(v0.31.0-weishaupt.6)"]
    YAML["Translations<br/>src/{fr,de,nl,pl,it}.yaml"] --> EMIT
    EMIT --> CSV["6 Localized CSV Trees<br/>en, fr, de, nl, pl, it"]
    TOML["Sidecar Metadata<br/>metadata/weishaupt.toml"] --> META["scripts/metadata.py"]
    CSV --> META
    META --> JSON["Release Assets<br/>weishaupt-metadata.json<br/>weishaupt-fixtures.json"]
    FIX["Recorded Bus Bytes<br/>evidence/fixtures.toml"] --> CHK["ebusd --checkconfig & --inject<br/>+ 30+ Simulated Bench Profiles"]
    CSV --> CHK
```

- **Why `src/wolf/`?** Upstream `ebusd-configuration` maps manufacturer `0x50` (Kromschröder, shared
  by Wolf and Weishaupt WCM electronics) to `src/wolf/` (symlinked as `kromschroeder/` in compiled
  CSV archives). Solar controllers identifying as `0x10` (TEM) live in `src/tem/`.
- **Translations (`docs/reference/i18n.md`):** Doc comments in `.tsp` are English keys looked up in
  `src/{fr,de,nl,pl,it}.yaml` during compilation, producing six localized CSV archives whose
  non-comment columns are verified byte-identical by `scripts/check.sh`.

### 6.2 File Naming, `--scanconfig` Matching, and Conditional Collision Avoidance

`ebusd` selects configuration files at scan time according to the pattern:

```
<ZZ>.[<id>.]<circuit>[.HW<xxxx>][.SW<xxxx>].tsp   →   compiled to .csv
```

How the file layout accommodates `ebusd`'s scan rules (§1.3):

1. **Circuit identity decoupled from version qualifiers:** `ebusd` strips `.SWxxxx` and `.HWxxxx`
   when naming the circuit, so `08.w.bc1.SW1104.csv` creates circuit **`bc1`**, `08.w.ob.HW5103.csv`
   creates **`ob`**, and `tem/fc..wrsol.SW2422.csv` (empty `<id>` because TEM unit IDs vary per
   device!) creates **`wrsol`**.
2. **Strict version keys on boilers, generic files + runtime `@condition` on WCM controllers:**
   - Boiler automats have incompatible memory maps across firmware families, so every boiler file
     carries `.SWxxxx` or `.HWxxxx`; an unknown boiler firmware falls back harmlessly to upstream's
     `08..hc.csv` (which clients ignore).
   - WCM controllers (`15.w.ka`, `35.w.fs1`, `75.w.fs2`, `f5.w.fs3`, `50.w.em1`..`57.w.em8`) share a
     stable register map across firmware revisions and answer `HW=ffff` (`65535`), so their files
     omit `SW`/`HW`. Device variants at the same address (such as a WCM-FB remote control answering
     `HW=0000` at `35` or `75`) are gated inside the file with `@condition(Id.Id.hw, "0")`, which
     emits `[id_hw=0]` in the CSV (`docs/reference/typespec-decorators.md`).
3. **Preventing `duplicate ID` file truncation on `50 0a` (`evidence/status-broadcast-owner.md`):**
   - When `ebusd` loads two unconditional messages with the same `(QQ, ZZ, PBSB, ID)` key during a
     scan, it **aborts loading the second CSV file at that line**, dropping every message below it!
   - Because `ka/Status`, `ob/Status`, `ga12/Status`, and `ga315/Status` all match `f1 → fe 50 0a`,
     `ka/Status` is placed in `broadcast.tsp` (loaded before any `ZZ.*` scan file) with
     `@conditionExt(Id.Id.mf, 0x15, "80")`, and each boiler's `Status` carries
     `@conditionExt(Id.Id.mf, 0x08, "80")`. Because both are conditional, `ebusd` keeps both without
     truncation and routes `50 0a` to `ka/Status` whenever a manager is present at `15`, or to the
     boiler's `Status` (or fallback `KaStatus`) otherwise.
4. **Value-dependent conditions:** Where decoding a byte would be wrong under a hardware option (e.g.
   `InstallerParameters9` on WTC-GB when a flue gas damper is fitted), `@condition(InstallerParameters8.FirstByte, "0")`
   and `@condition(InstallerParameters8.FlueGasDamper, "0")` hide the message until the prerequisite
   memory block has been read and verified.

### 6.3 Modular TypeSpec Hierarchy and Model Patterns

To avoid duplicating thousands of lines across cascade boilers `A..E` and circuits `1..8`, `src/wolf/`
is layered into shared templates, family includes, and thin per-address files:

| File(s) | Role |
|---|---|
| `_templates.tsp` | Namespace `Wolf`, `alias MF = 0x50`, basic scalars (`temp10`, `percent`, `hours`), upstream Wolf `Register<T>` templates. |
| `bits_inc.tsp` | Narrow bit-field scalars (`BI3_5`, `BI0_2`, `BI2_6`, `BI5_3`) supplementing `@ebusd/ebus-typespec` (`BI0_3`, `BI0_4`, `BI4_4`, …). |
| `wtc_inc.tsp` | Core base models (`crcr`, `crcw`, `crcwi`, `memr`, `memrBare`), shared scalars (`otemp10` with `0x8000` replacement, `temp1`, `temp2`), value enums, and all reusable message models (`Wolf.SupplyTemp`, `Wolf.PowerDemand`, `Wolf.InstallerParameters1`..`9`, `Wolf.SupplySwitchDiff`, …). |
| `bc_inc.tsp`, `ga12_inc.tsp`, `ga315_inc.tsp`, `ob_inc.tsp` | Boiler-family namespaces included via `union _includes` into cascade boiler files `18`..`f8` (`bc2`–`bc5`, `ga12_2`–`5`, `ga315_2`–`5`, `ob_2`–`5`). |
| `room_inc.tsp` | Shared room-unit blocks (`Room_read_inc`, `Room_write_inc`, `Room_own_write_inc`, `Room_fb_inc`…) composed differently for `fs1` (full writes), `fs2` (omits writes for `shared_with` registers!), `fs3`, and `fs4`–`fs8`. |
| `hypotheses_inc.tsp` | Read-only templates for `NOT_YET_CONFIRMED` hypotheses (`09 02` twin reads, `50 22` reads, `50 00` memory slices). |
| `ZZ.w.<circuit>[…].tsp` & `broadcast.tsp` | Concrete circuit namespaces (`ka`, `bc1`..`bc5`, `em1`..`em8`, `fs1`..`fs8`, …) binding `@zz`, `@passive` overrides, and fixture-backed `@Ebus.example` annotations. |

Four idiomatic TypeSpec patterns appear throughout these files:

```tsp
// 1. Precomputed read-only register (works on any stock or fork ebusd):
//    0x74 is the precomputed 0x5C CRC of [0x0c, 0x00] (register 0x000c).
@ext(0x74, 0x0c, 0x00)
model OutsideTemp is CrcRead<otemp10>;

// 2. Read/write controller setting with separate read (unbounded) and write (bounded) fields:
//    @wcrc emits precomputed CRC 0x05 in the CSV ID (so stock ebusd reads & writes WCM devices)
//    PLUS `crc=crc8;poly=5c` and `[WCRC]` (so fork ebusd computes the dynamic write CRC).
@wcrc(0x09, 0x01)
@inherit(crcr, crcw)
@Ebus.example("value -1.7", "50 22 05 09 01", "ef ff")
model RoomSensorCorrection {
  @in(false) @unit("K") @divisor(10) value: SIN;
  @out(true) @minValue(-5) @maxValue(5) @unit("K") @divisor(10) Value: SIN;
}

// 3. Composite 3-register read (7-byte ID passes stock `--checkconfig`; fork distributes @fills):
@crc(0x5c, 0x0c, 0x00, 0x0d, 0x00, 0x0e, 0x00)
@inherit(crcr)
model InfoTemperatures {
  @fills(OutsideTemp) outside: otemp10;
  @fills(SupplyTemp)  supply: otemp10;
  @fills(DHWTemp)     dhw: otemp10;
}

// 4. Guarded atomic boiler EEPROM write (reads 1 byte at slave 0x08 with 50 00;
//    writes byte + block check byte 0x0251 to master 0x03 with 50 01 at level "boiler"):
@write @auth("boiler") @zz(0x03) @base(MF, 0x01) model memwb {}

@wcrc(0x02, 0x1d)
@inherit(memr, memwb)
model SupplySwitchDiff {
  @unit("K") value?: BI0_4;
  @out(true) StoredByte: UCH;
  @maxLength(2) @out(true) @constValue("0251") CheckAddress: HEX;
  @out(true) CheckByte: UCH;
}
```

### 6.4 Extensions in `aghulas/ebusd` and Stock `ebusd` Compatibility

The definitions are engineered so that **every published CSV file loads and works on a stock
`ebusd 26.1`**, while unlocking runtime CRC calculation and grouped-read distribution on the fork
`aghulas/ebusd` (`v26.1-weishaupt.3`, [ebusd-extension-spec.md](ebusd-extension-spec.md)):

| Feature | Emitted CSV Representation | Stock `ebusd 26.1` Behaviour | Fork `ebusd v26.1-weishaupt.3` Behaviour |
|---|---|---|---|
| **Dynamic payload CRC** (`@crc` / `@wcrc`) | Precomputed address CRC in `id`, message column `crc=crc8;poly=5c`, and `[WCRC]` comment prefix | Ignores `crc` attribute; sends precomputed `id` byte → **all reads work, and all WCM `50 23` writes work** (controllers ignore write CRC) | Computes `0x5C` CRC over `[from, to)` on send (required for boiler `50 01` writes) and checks it on receipt |
| **Composite reads** (`@fills(Target)`) | Field column `fills=<TargetName>`, no `@poll` priority on the carrier | Ignores `fills`; carrier has no poll priority so it stays silent and never creates duplicate MQTT entities | Redirects polling of targets to the grouped carrier telegram and distributes the slave bytes into each target's cache & MQTT topic |
| **IDs > 7 bytes** (4+ grouped registers = 9+ ID bytes) | Standard `id` hex string | Running daemon works, but `ebusd --checkconfig` fails above 7 bytes (3-bit key length overflow) | Raises key length cap; published carriers stick to 3 registers (7 bytes) where stock `--checkconfig` compatibility is required |
| **Evidence examples** (`@Ebus.example`) | Not emitted to CSV (zero runtime cost) | Unchanged | Verified at build time by `scripts/fixtures.py --examples` against real bus answers in `evidence/fixtures.toml` |

### 6.5 Four-Tier Access-Level Architecture (`@auth`)

From release `4.0.0` onward, `ebusd` user access levels separate everyday monitoring/control from
installer parameters, guarded boiler memory writes, alternate diagnostic paths, and unconfirmed
hypotheses:

| `ebusd` Level (`@auth`) | Applied To | Who Sees / Uses It | Purpose and Safety Invariant |
|---|---|---|---|
| *(empty / public)* | Proven reads & user-level writes (setpoints, modes, programs, holiday dates) | Every `ebusd` client by default | Proven on real hardware (`evidence/`); safe for direct `read` and `write -s ff`. |
| **`install`** | Write line (`crcwi`) of regulation / installer settings on `KA`, `EM`, `FS` | Clients granted `install` (`--accesslevel=install`, or bridge installer guard) | Everyone can **read** the setting publicly; writing requires explicit installer-level opt-in. |
| **`boiler`** | Write line (`memwb` `50 01` on WTC-GB, `50 04` on WTC-A) of boiler settings | Only `weishaupt2mqtt` guarded boiler-write engine (off by default) | **Never write via plain `ebusctl`!** Requires checking burner idle state, reading the full 54-byte EEPROM block twice, preserving neighbour bits, computing the `0x51` check byte, and verifying EEPROM + RAM read-back. |
| **`service`** | Every line of a proven read-only **alternate path** ([hypotheses.md](hypotheses.md)) | Diagnostic sessions (`--accesslevel=service`) | Exposes proven duplicate paths (e.g. register twins of `50 0a` broadcast values or `ka` mirrors of `em1` programs) without polluting public MQTT/HA entities. |
| **`NOT_YET_CONFIRMED`** | Every line of a read-only **hypothesis** from vendor software/maps | Contributors opting into experimental reads for installation reports | Strictly read-only, no prior write required (`NEEDS_WRITE` banned), tracked in `hypotheses/records.toml`. When testing a new field of an already-public `50 22` register, uses an `09 02` twin ID so `ebusd` never hits a duplicate-ID error. |

### 6.6 Companion Metadata Sidecar and Verification Bench

Because `ebusd` CSV rows can express wire codecs and units but know nothing about device grouping,
multi-language UI menus, shared EEPROM stores, heating-curve formulas, or multi-step write guards,
the configuration fork carries `metadata/weishaupt.toml`, compiled by `scripts/metadata.py` into
`weishaupt-metadata-<version>.json` ([companion-contract.md](companion-contract.md)):

- **Rich UI & safety semantics:** maps `<circuit>/<name>` messages to logical `devices` (`manager`
  merges `ka` at `15` and `em1` at `50`), menu trees, translations in 6 languages, manual parameter
  numbers (`vendor_codes` like `P32`, `i35`, `503`), fault-code tables (`vendor_code_lists`),
  `shared_with` links (`fs2 → fs1`), and per-setting `write` contracts (`source = "ff"`, `method`,
  `proof`, risk class).
- **Seven-stage automated gate (`scripts/check.sh` & `scripts/integrate.sh`):** every commit passes
  hygiene checks (no site data, no tool trailers), TypeSpec formatting and compilation in 6
  languages, `ebusd --checkconfig` on both stock and fork `ebusd`, combinatorial scan-loading checks
  (`scripts/scancheck.py`), hypothesis/level invariants (`scripts/hypotheses.py`), metadata schema
  validation, and live decoding of every recorded telegram in `evidence/fixtures.toml` via real
  `ebusd --inject=stop`.
- **End-to-end simulated bus bench (`bench/profiles/`, [bench.md](bench.md)):** over 30 recorded
  real-world installation topologies (single gas/oil boilers, mixed 5-boiler cascades, dual-circuit
  room units, WCM-FB remote controls, modules at room-unit addresses, WRSol solar controllers) are
  replayed over a simulated bus against both stock `ebusd` and fork `ebusd` before every release.
