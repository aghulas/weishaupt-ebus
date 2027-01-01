# ka — settings without a value while the boiler sequence is fixed (532, first place of 534), 2026-12-28

While `SequenceChange` (531) of the system manager stands on `Sequence1`, `ChangeOverTime` (532) and `BoilerSequence2First` (534, first place) answer `00 80`, "no value". Both came back unchanged once 531 was on `ByTime` again.

**In the definitions (after 4.13.0)**: the descriptions of the two messages say so. No condition is added: the manager already answers "no value", and ebusd prints it as such. The places of the sequences stay read only.

## Equipment

The installation of the [third write session](write-tests-3-2026-12-27.md): the system manager WCM-KA (software 66.18, `15`, circuit `ka`), two WTC-GB boilers in cascade, A and B. ebusd of the fork, loaded with the messages of the test program only. The software version is the one on record; it was not read again.

## What was done

With the owner's consent, a program that can send only the telegrams of its table was to exchange the two boilers in sequence 2, then in sequence 1, and put them back. The plan for sequence 2: put 531 on `Sequence1`, so that the sequence changed is not the one in use, write its two places, read them back, write
the first values again, put 531 back. Reads are `50 22` from `31`, writes `50 23` from source address `ff` ([register-write-crc.md](register-write-crc.md)).

1. 18:05 to 19:50: three read-only runs. 531 stood on `ByTime`, 532 on 50 h, sequence 1 on A then B, sequence 2 on B then A. One read in the first run was different, see "Not verified".
2. 19:59 to 20:04: the run with writes. 531 was written to `Sequence1` and taken. From then on the first place of sequence 2 had no value, so the program stopped before the exchange: **no other order was ever sent**. It wrote the first values of sequence 2 again, twice; both were acknowledged, and the first place still had no value.
3. 20:06 to 20:08: a run to restore. It refused to write, since it could not read the first value, and found 532 without a value too. 531 stayed on `Sequence1`.
4. 2026-12-31, 10:34: 531 on `ByTime` again. At 10:42 and again at 11:02 all six settings read as before the trial. 79 others watched had not moved.

Nothing reported a fault, and the heating went on with sequence 1.

## Results

| message | no. | read request | 531 on `ByTime` | 531 on `Sequence1` | 531 on `ByTime` again |
|---|---|---|---|---|---|
| `SequenceChange` | 531 | `61 ed fd` | `02 00` | `00 00` Sequence1 | ByTime |
| `ChangeOverTime` | 532 | `3d ec fd` | 50 h | `00 80` no value | 50 h |
| `BoilerSequence1First` | 533 | `95 ca fd` | `00 00` A | `00 00` A | A |
| `BoilerSequence1Second` | 533 | `c9 cb fd` | `01 00` B | `01 00` B | B |
| `BoilerSequence2First` | 534 | `e9 d4 fd` | `01 00` B | `00 80` no value | B |
| `BoilerSequence2Second` | 534 | `b5 d5 fd` | `00 00` A | `00 00` A | A |

Where the table gives a name or a number without bytes, the value was read decoded.

It fits what the settings are for: with a fixed sequence no running time changes it, and the other sequence is not used. The second place of sequence 2 kept its value all the same.

On 2026-12-27 ([third session](write-tests-3-2026-12-27.md), line 4) 531 stood on `Sequence1` for some seconds. The places were read after it was back on `ByTime`, so that session could not show this.

## For a client

- No value in 532 or 534 does not mean that the setting is lost. Do not write it again for that reason.
- A program that changes a sequence cannot check the first place of sequence 2 while 531 is on `Sequence1`.

## Not verified

- `Sequence2` and `ByLoad`: whether the same settings, or those of sequence 1, lose their value.
- **One read without a value on `ByTime`**: at 18:09:22, in the first read-only run, `BoilerSequence2First` answered `00 80` with 531 read as `02 00` in the same second. Nine seconds before, and in the two other runs, it read B. Not explained. So a single answer without a value proves nothing here; during the run with writes about 55 in a row did.
- Whether the writes of the places, acknowledged while the first place had no value, were taken: they carried the values already there.
- The exchange of the two boilers over the bus: not tried.

## Date

2026-12-28 and 2026-12-31.
