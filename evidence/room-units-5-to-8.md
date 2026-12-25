# Room units of heating circuits 5 to 8 (`3c`, `7c`, `fc`, `24`)

## What

`3c.w.fs5`, `7c.w.fs6`, `fc.w.fs7`, `24.w.fs8`: the contents of `1c.w.fs4` ([larger-cascades.md](larger-cascades.md), section 3), from the same shared source
(`room_inc`), read only. The heat demand to `f1` comes from the masters `37`, `77`, `f7`, `1f`.

## What gives what

| Point | Manual | Vendor's tool | Real answer |
|---|---|---|---|
| Masters `37`, `77`, `f7`, `1f` | gateway 83272304 p. 40 | – | none |
| Slaves `3c`, `7c`, `fc`, `24` | not printed; master plus 5 | its scan lists the room units #5 to #8 at these four ([vendor-tool-bus-scan.md](vendor-tool-bus-scan.md)) | none |
| Eight circuits | 83277504 pp. 7, 103, 105 | windows #1 to #8 | up to circuit 4 |
| Registers | – | one form for every number | circuits 1 to 3 on a WCM-FS 2.0; a module at `1c` |

**Nothing was read at these addresses.** The reads stay public, as those of `fs4`: they are proven on the same device type, and only the bus
address is new.

## Module or room unit

A heating module may answer at the address of the room unit it does not have: 72.03 at `1c` and `75`, 32.34 at `f5`. A few reads are
answered by both and are available whatever answers; the rest only where the scan finds no module. The condition leaves out 23.xx, 32.xx, 67.xx
and 72.xx.

- Seen as modules on real buses: 23.05, 32.34, 72.03. As room units: 27.26, 96.33.
- **67.xx is a precaution.** In the tool the type byte, `02` or `03`, tells a unit from a module, for the software bytes 23, 27, 66, 67, 72 and 96
  alike; ebusd does not see that byte. No 67.xx device is on record. If one proves to be a room unit, it lacks its settings here until the
  condition is widened; nothing false is shown.
- The same rule stands in the file of circuit 4, not in those of circuits 2 and 3 ([room-unit-or-module.md](room-unit-or-module.md)).

## Address `fc`

The solar controller WRSol 2.40 answers at `fc` as well, with master `f7`. The scan tells them apart: manufacturer TEM loads `tem/fc..wrsol.SW2422`,
manufacturer Kromschröder `fc.w.fs7`. Both cases are on the bench. The two cannot stand on one bus.

## Holiday program

The holiday program shared by circuits 1 and 2 is a fact of the one unit that answers at `35` and `75` ([room-units-shared-store.md](room-units-shared-store.md)). Circuits 4 to 8 take the
dates of a unit with its own store, as circuit 3, and no entry of theirs points to `fs1`.

## Not verified

Any answer at the four addresses; any software other than 27.26 there; writes, of which there are none.

## Date

2026-12-25.
