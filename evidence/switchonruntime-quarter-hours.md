# SwitchOnRuntime (`10 01`): the register counts quarter hours

## What

`SwitchOnRuntime`, the lead time of the optimised switch-on, on the three room units (`fs1`,
`fs2`, `fs3`; slaves `35`, `75`, `f5`): register `10 01`, `PBSB 50 22` read (ID `b1 10 01`) and
`50 23` write (CRC-checked), 16-bit value. Until 1.6.0 the field was `UIN` with the unit minute
and the range 0 to 10. From 2.0.0 the field is `UIN` with factor 15 (CSV divisor `-15`), unit
minute, range 0 to 240 in steps of 15: ebusd reads and writes minutes, the register keeps its
raw value (raw 3 reads 45). The read and the write telegram bytes do not change.

## How it was established

1. **The tool and the display agree on 45 min for raw 3.** The vendor service tool shows the
   setting as "Start optimisation, maximum" (383) and 45 min for the raw answer `03 00` on `f5`
   and on `35`, on 2026-11-29 and again as 45 min on 2026-11-19
   ([service-tool-pass-2026-11-29.md](service-tool-pass-2026-11-29.md), table of the single-circuit
   room unit and of the two-circuit unit, "`10 01`").
2. **The range on the display.** The room-unit display gives the same setting (503, "Optim.
   Démarr.", Max) the range "--" or 00:15 to 04:00
   ([on-site-displays-2026-11-29.md](on-site-displays-2026-11-29.md), section 3): 15 min to 4 h,
   that is raw 1 to 16 in quarter hours. The raw 0 of the published range is not on the display
   range; it is kept as published.
3. **The write tests do not contradict it.** On 2026-11-15, from `ff` on `fs1`
   ([settings-writes.md](settings-writes.md)): 120, 60, 30 and 20 (`90 10 01 78 00`,
   `c4 10 01 3c 00`, `40 10 01 1e 00`, `a0 10 01 14 00`) were acknowledged and not taken (read
   back `03 00`); 10 (`dc 10 01 0a 00`) and 5 were taken. With quarter hours the limit is 16 and 20
   exceeds it, as it exceeded the former reading of 10. Values 11 to 19 were not tried, so the
   upper bound 16 rests on the display range, not on a write test. The writes of 4 and 2 (`fs1`,
   2026-11-15; `fs2` and `fs3`, 2026-11-18) and their restore to 3 are unchanged in raw terms.
4. **Fixtures.** The readings of `evidence/fixtures.toml` keep their telegram bytes; the
   decoded value is the raw value times 15 (3 → 45, 2 → 30, 10 → 150 where recorded).

## Display test of the owner

PLACEHOLDER, to be filled by the session that holds the figures: the figures the owner read on
the room-unit display at setting 503 (maximum optimisation lead time), the raw value read on the
bus at the same moment, the date and which unit. Nothing is entered here until the owner has
given them.

## Equipment

Two WCM-FS room units (software 327.26): one for circuits 1 and 2 (`35`, `75`), one for circuit 3
(`f5`); vendor service tool, build 5.5.19b, with the vendor's bus interface (source `ff`); bridge
with ebusd 26.1 listening.

## Date

2026-11-15 (write tests), 2026-11-18 (writes on `fs2`, `fs3`), 2026-11-19 and 2026-11-29 (service
tool), 2026-11-29 (display ranges).

## Not verified

- The upper bound 16: from the display range only; 11 to 19 were never written.
- The factor itself rests on one value (raw 3 = 45 min) on two units and two dates, plus the
  display range; no other raw value was read against a screen. The owner's display test (above)
  is to add one.
- Whether the unit accepts raw 0 (the published minimum) as "no lead time", and whether the
  display's "--" is that state.
- How the regulation uses the value; only the unit of the register is established.
