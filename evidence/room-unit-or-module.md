# Room unit or heating module at the address of a room unit

## What

A heating circuit without a room unit is answered for by its heating module at the room unit's address. The files of circuits 4 to 8
(`1c.w.fs4`, `3c.w.fs5`, `7c.w.fs6`, `fc.w.fs7`, `24.w.fs8`, all read only) give such a module only what a module answers, by one rule on the
software of the scan answer. **The files of circuits 2 and 3 (`75.w.fs2`, `f5.w.fs3`) have no such rule: a module there gets every message and every
write of a room unit.** The rule was written for them, failed on the bench for a real room unit, and was withdrawn.

## What is on record

| Software | Device | Address | Record |
|---|---|---|---|
| 72.03 | module | `1c`, `75` | [wtc60-sw1200-third-party-log.md](wtc60-sw1200-third-party-log.md), [third-party-forum-and-repositories.md](third-party-forum-and-repositories.md) |
| 32.34 | module of a remote control | `f5` | [third-party-forum-and-repositories.md](third-party-forum-and-repositories.md), section 1 |
| 23.04, 23.05 | module | module addresses only | `51` in the scans of the bench profiles `wtc32-0424-two-fs-em`, `wtc15a-1200-em2305` |
| 67.xx | none seen | – | the vendor's tool knows the number ([room-units-5-to-8.md](room-units-5-to-8.md)) |
| 26.33, 26.34 | room unit, WCM-FB (hardware 0000) | `35`, `75` | [remote-control-registers.md](remote-control-registers.md) |
| 27.24, 27.26, 27.30, 96.22, 96.31, 96.33, 96.34 | room unit, WCM-FS | `35`, `75`, `f5` | the same; [report-issue-9.md](report-issue-9.md) |
| 80.02 | room unit of a heat pump | `35` | [heatpump-room-unit-8002.md](heatpump-room-unit-8002.md) |

**Whether a module 23.xx or 67.xx answers at the address of a room unit is not on record.** Leaving them out is a precaution.

## The rule of circuits 4 to 8

`<=2299`, `2400-3199`, `3300-6699`, `6800-7199`, `>7299`: every software except 23xx, 32xx, 67xx and 72xx. Every room-unit software of the table
passes, every module software fails. `1c.w.fs4` left out 32xx and 72xx only; it now has the same rule. Compiled file before and after: the same
lines, 11 for any device and 166 under the condition; only the condition differs.

## Why not on circuits 2 and 3

- A module announces itself (`07 04` broadcast) **with the master address of its room unit**, and before it: on the WTC-60 log, `70` sends 7203,
  then 2726 1.6 s later ([wtc60-sw1200-third-party-log.md](wtc60-sw1200-third-party-log.md)). On our installation, after the whole system was switched off and
  on, `70` and `f0` sent 7203 first, then 2726 ([on-site-displays-2026-11-29.md](on-site-displays-2026-11-29.md), section 15).
- ebusd files the first such broadcast as the scan answer of the slave address of that master, here `75` or `f5`, and ignores the next ones
  (`BusHandler::notifyProtocolMessage`, 26.1, stock and fork). This accounts for the 7203 once shown at `75`, a real room unit 27.26
  ([choice-date-program-writes.md](choice-date-program-writes.md)).
- Probably the same on a third installation, a WTC 25-A with a module 23.05 at `51`: a first scan gave 2305 at `75`, a later one 9633, its real room unit
  (`aghulas/weishaupt-ebus#8`, 2026-12-16). That first scan also had read timeouts, so the cause is not proven.
- So with the rule in `75.w.fs2`, the real room unit 27.26 of the profile `wtc60-1200-three-em` lost its settings and all its writes: 18 messages
  in place of 178, no write in place of 17, on both builds. Whether it happens depends on what ebusd hears first.
- **By hardware**: module 72.03 and unit 27.26 both answer `ff ff`, and the answer filed is the same wrong one.
- **By the version register** (`99 01`, `VersionMajor`): the device at the address answers it itself, so the broadcast does not matter. On record: 327 for
  the unit 27.26, 372 for the module 72.03, and since 2026-12-25 196 for the units 96.22 and 96.33 and 323 for a module 23.05 (below). 327 for
  the unit 27.30 since 2026-12-29. Not on record: the remote control WCM-FB, the module 32.34.
  ebusd takes a condition on a register that is not answered as false: a unit that does not answer would lose its writes. Not tried on the bench.
  **To settle it, read only: `99 01` from a WCM-FB and a module 32.34.**

The rule has the same weakness in the files of circuits 4 to 8: a real room unit there may be listed as a module. It then lacks reads; no write is
concerned. It was so in `fs4` before.

## Register `99 01` read by two owners (2026-12-25)

Third-party data, `aghulas/weishaupt-ebus#8` (ThomasPietrzak, 2026-12-25, 19:29 UTC) and `aghulas/weishaupt-ebus#21` (BoomWizardry, 2026-12-25), sent with
`ebusctl hex`; the length byte of the answers is left out.

| Device | Address | Message | Request | Answer | Value |
|---|---|---|---|---|---|
| room unit WCM-FS 96.22 | `35` | `fs1/VersionMajor` | `45 99 01` | `c4 00` | 196 |
| room unit WCM-FS 96.33 | `35` | `fs1/VersionMajor` | `45 99 01` | `c4 00` | 196 |
| room unit WCM-FS 96.33 | `75` | `fs2/VersionMajor` | `45 99 01` | `c4 00` | 196 |
| heating module 23.05 | `51` | `em2/VersionMajor` | `45 99 01` | `43 01` | 323 |

- The value is 100 above the first number of the scan answer for 96.xx (196), 300 above for 23.05, 27.26 and 72.03 (323, 327, 372). It names the device apart from the scan answer.
- The device at `75` answered the scan (`07 04`) with `0a 50 57 02 00 18 00 96 33 ff ff`: 96.33, the room unit. So the 2305 of its first scan was not its own; a module that
  answers at the address of a room unit was not seen here.
- **No condition is written on it yet.** The WCM-FB and the module 32.34 are missing, and a unit that does not answer in time would lose its writes.
- **The unit 27.30 reads 327** (2026-12-29, decoded value from its owner, [record](wtc-ob-20a-25a-owner-report.md)), like the 27.26.

## Bench

Stock ebusd 26.1 and the fork's build, same results.

| Case | Profile | Before | After |
|---|---|---|---|
| 23.05 at `1c` (composed) | `wcm-em-at-1c-75-f5` | 177 reads | 11 reads; a write is refused (`element not found`) |
| 72.03 at `1c` | `wtc60-1200-three-em` | 11 reads | the same |
| 27.26 at `1c` (composed) | `wcm-fs-circuit-4` | 177 reads | the same |
| 72.03 at `75` | `wtc-ob-5101-w4241-fs-em` | 178 reads, 17 writes; a write went out on the simulated bus | the same: known limit |
| 32.34 at `f5` | `wtc25a-0216-two-fb-modules` | 179 reads, 124 writes; a write went out | the same: known limit |
| 27.26 at `75` and `f5` | `two-wtc-gb-manager-two-em`, `wtc60-1200-three-em` | 178 and 17; 179 and 124 | the same |
| 27.30, 96.33, 96.31 at `75` | `report-issue-9`, `wtc25a-0315-wrsol`, `wtc32-0424-two-fs-em` | 178 and 17 | the same |
| WCM-FB 26.34 at `75` | `wtc25a-0216-two-fb-modules` | 298 and 17 | the same (300 reads since batch 14) |

The counts of the real room units are now part of those profiles: a rule that takes a message from one of them fails the bench.

## What the vendor's tool does (simulator, 2026-12-25)

- A device that answers at `f5` as a module 32.34 is read and written **at the module's own address, `52`**, never at `f5` after the scan
  ([large installations](large-installations-simulated-2026-12-25.md), steps 37 and 39). The files `51.w.em2` and `52.w.em3` have these settings: they are the way to
  write to a circuit without a room unit.
- A setting of a WCM-FB at `75` is written **twice, to the unit and to its module `51`** (step 38). ebusd writes the address of the chosen message only. What a real
  installation does when the two differ is not known.
- This changes no rule above: the tool knows a unit from a module by the type byte, which ebusd does not see.

## Looked at again on 2026-12-25: the limit stays

A write at `75` or `f5` could be held back only by a condition that every real room unit meets and no module does.

- *Scan answer*: may be the module's, filed under the address of a real room unit. Tried, and a real 27.26 lost 160 of 178 reads and its 17 writes.
- *A register the device answers itself* (`VersionMajor`, or any other): ebusd takes a missing answer as "not met", and has no condition for "not a module". A unit that
  does not answer, or not at that moment, loses its writes. No WCM-FB 26.xx has answered anything but the scan. One of software 96.34 answers registers and weekly
  programmes ([register 265](wcm-fb-sw9634-2026-12-23.md), and the note below); 96.22, 96.33 and 27.30 have answered `99 01` (see above).
- *The type byte* of the scan answer: ebusd does not keep it.

So nothing safe can be written today, and the writes at `75` and `f5` stay as they are. What is right for a module there exists already: `em2` (`51`) and
`em3` (`52`) read and write the module's own address, as the tool does. What would settle it: `99 01` answered by a WCM-FB and a module 32.34, or a condition on
the type byte in ebusd.

**What the unit 96.34 answers** (corrected 2026-12-27). An earlier version said one register only. Its owner reads the heating and hot-water programmes of that unit at `35` too, and states
in the notes of their own fork ([DanielKnoop/ebusd-configuration-weishaupt, commit 1c22889](https://github.com/DanielKnoop/ebusd-configuration-weishaupt/commit/1c228898644e5286d27f39b145d2fa30368fc86e), 2026-11-15) that a slot holds the end, then the
start, in quarter hours, with `80 80` for an empty one, checked against the display and against a separate raw read. That is the order of our definitions. No bytes are
published, the circulation programme is not used there and no write was tried, so nothing is confirmed by it for the writes.

## Not verified

- Any answer of a module 23.xx or 67.xx at the address of a room unit; a room unit at `1c`, `3c`, `7c`, `fc` or `24`.
- In the vendor's tool the type byte tells a unit from a module, for the software bytes 23, 27, 66, 67, 72 and 96 alike; ebusd does not see it. A
  room unit 23.xx or 67.xx at the addresses of circuits 4 to 8 would lack its reads. Neither is on record.

## Date

2026-12-25; register `99 01` of two more installations added 2026-12-26.
