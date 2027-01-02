# Field checks: four tools for tests on real installations

Design, 2026-12-31. Tool 1 is released (2027.1.0). Tools 2, 3 and 4 are written and not published. Four tools for the Home Assistant integration (`ha-weishaupt`) and the bridge (Weishaupt2MQTT), so that an owner who agrees can
answer a precise question in a few minutes, and the answer arrives in a form an evidence record can quote:

1. **Compare**: one question at a time, read at the moment the owner looks at the display.
2. **Questions**: which ones to ask, shipped with the definitions.
3. **Before and after**: the owner changes a setting at the panel, the tool shows which values moved.
4. **Write trial**: read, write, read back, put back, report.

## What exists, and what is missing

| Exists | Where |
|---|---|
| A fixed list of reads, sent once, with raw bytes and a prefilled GitHub form; nothing is sent by the integration | `report.py`, `report_core.py`, `installation-report.yml` |
| Every hypothesis in the metadata, with what to compare, at which level of the panel, and for which devices | `hypothesis` in the metadata ([contract](../reference/companion-contract.md), "Hypotheses") |
| Each hypothesis read once with its bytes, when the option for experimental reads is on | `hypotheses.collect` of the bridge |
| Settings snapshots and their comparison | `panel_snapshots.py`, `snapshots.ts` |
| Guarded writes with read-back and journal; values put back after a side effect; a repair that names the value to set by hand | `writer.py`, `guard.py`, `put_back.py` |

326 hypotheses are open; a real device has answered 245 of them, so for most what is missing is the display, not the read. Today the owner gets a list of up to fifty lines with a `?` each, after the
read: the display is looked at minutes later, a temperature has moved meanwhile, and the file has to be attached by hand. The four tools change that, not the reads.

## Rules for all four

- **The owner starts each one**, an administrator of Home Assistant. No automation, no action (service) for tool 4, no reminder.
- **Nothing leaves by itself.** The result is shown in full, then offered as a link that fills in a GitHub form, and as text to copy into a thread that is already open. No token, no account to connect.
- **No site data**: devices, software, versions, requests, answers and what the owner typed. No host, name, address of the installation or serial number. The owner reads the text before it is sent.
- **Only messages of the loaded definitions.** No free bytes from the owner, the form or a question: the rule of `report_core.py` stays.
- **The setting levels of the panel are respected**: user level and display by default, installer level only when the owner ticks it, manufacturer level never asked.
- **One at a time**: no check while a report, a boiler write or another check runs. Same pace on the bus as the report, one request every 2 s.
- **A result is third-party data** (rule 3). It becomes a definition only through an evidence record.

## 1. Compare

A page of the panel, "Checks". One question fills it:

```text
Question 2 of 5                         WTC 25-A, software 03.15
Counter I40 on the boiler's display
Menu: info values
What does the display show?   [ 236      ]   ( ) not shown here  ( ) skip
                              [ Read and compare ]
```

Order, per question:

1. The owner types what the display shows. **The bus value is not on the screen yet**, so that it cannot suggest the answer.
2. *Read and compare* asks the device at once (`read -f`), twice, 5 s apart.
3. The page shows both and says *same*, *different*, *moved during the read* or *to be compared by hand*. The owner may correct a typing error; both entries are then kept.

Verdict: same means less than one unit of the last digit typed away (typed `41` against 41.3: same; a display rounds or cuts). When the two reads differ, the typed value has to lie between them, with that margin. The tool never says "confirmed": that is decided here.

*Different* is said only between two things of a kind: two choices of a list, two numbers, two times of day. A display may use a word of its own (P10 of a WTC-GB shows `HA` where the definitions read *on*): the
result is then *to be compared by hand*, `not comparable` in the text, with what was typed and what was read. It is no proof, and it does not close a question.

**A match can prove little.** The page marks as weak, and the report says why: a value of 0, "no value", and a value list seen in one state only
(a second state is needed, [hypotheses.md](../reference/hypotheses.md)). It then offers to come back once the value has changed.

What the bridge needs: the key `check` of `bridge/config/set`, with the names of at most ten messages of the loaded definitions. It answers, per message, with an entry of the form of `hypotheses.entries`
(telegram, answer, decoded, time). `refresh` does not do: it returns no bytes. Without a bridge, the integration reads through its own connection to ebusd as the report does. Hypotheses need the experimental reads, as today; when they are
off, the page says so and still asks the questions about public messages.

## 2. Questions

Most questions are in the metadata already: an open hypothesis with its `compare` is one. Two things are missing: which come first, and questions about messages that are not hypotheses (I40 and I41, a scale, a value list
seen in part). A list of its own in the sidecar, `metadata/weishaupt.toml`, published as the key `questions`:

```toml
[[question]]
id = "q001"                         # never reused
kind = "compare"                    # compare, change (tool 3) or write (tool 4)
circuits = ["ga315"]
message = "Counters"
fields = ["…"]                      # one or several, asked together
software = ["0315"]                 # empty: any
level = "display"                   # display, user or installer
priority = 1                        # 1 first
ask = { en = "…", fr = "…", de = "…", nl = "…", pl = "…", it = "…" }
hypothesis = "h477"                 # optional
until = "2027-03-31"                # optional: not asked any more after this date
```

- **Choice on an installation**: the questions of the devices on the bus, by priority, **five at most** per session. An owner who wants more asks for the next five. The hypotheses without a question come after, on request: their `compare` text is
  English only, and is shown as such.
- **No repeats**: an answered question is remembered on the installation and not asked again, except when it was weak.
- **A question goes** when its record is written: the next release of the definitions no longer has it. A new question needs a release of the definitions, not of the integration.
- **Checks here**: `scripts/metadata.py` refuses a question on a message that does not exist, without a text in the six languages, at manufacturer level, or a `write` question on a setting outside the list of tool 4.
- **Schema and contract**: a new optional key; a consumer that does not know it ignores it. An old copy of the schema refuses it, as for the keys before it: it enters with a minor release, announced in the changelog.

**As built** (2026-12-31), where it differs from the above, and why:

- **Two more keys, `divide` and `step`.** The boiler shows its totals in thousands of starts and hundreds of hours (I42, I43), cut off, and the starts read for I40 move in steps of 4. Compared as they are, right answers would have been called
  *different*.
- **I40 and I41 of the WTC-A 03.15** are public since 4.11.0, by a reckoning. Their question was the first one settled: an owner compared both on the page on 2026-12-31, and it goes with 4.12.1.
- **Only `compare` is accepted.** `change` and `write` are refused until tools 3 and 4 exist.
- **Ids taken out are listed** (`[question_ids] retired`). An installation remembers ids: one used again for another question would never be asked there.
- **A new question needs the integration too, or a file.** The panel uses the metadata bundled with the integration, or a newer metadata file the owner puts in the configuration folder, not what the bridge publishes. A definitions release alone brings no
  question to an owner. Reading `questions` from the bridge would change that; not done, as the panel would then show questions on messages its own metadata may not have.
- **The answer is kept with its text**, not only its id, on the installation, until the owner takes it back: asked once, an answer lost with the reload of the page would never come again. Kept answers can be sent later or asked again.
- **What is remembered**: *same*, *different* and *cannot find it*. A value that moved or a read that failed asks again at once. A weak answer (a zero, one state of a list) or one to be compared by hand comes back on the next visit, after the others. *Later* is not remembered.
- **Several values in one read**: a question on two or three values shows one field for each; one left empty counts as not found.
- **The hypotheses without a question** are not queued after the questions: they are in the free choice of a value, which stays, folded under the question.
- **The bridge does not change.** It passes `questions` on; with 15 questions its message grows by 18 kB, to 498 kB for a large installation, for a limit of 1.9 MB.

The raw reads of `report_core.py` stay in the integration: they are bytes that no definition covers. To ship those with the definitions too would let a metadata file, which can also arrive by MQTT, choose bytes to send. Not worth it: such
a question becomes a hypothesis first, which is a release of the definitions as well.

## 3. Before and after

For a setting or a state whose place is not known. **Nothing is written by the tool**; the owner changes the value at the panel.

1. The owner picks a device and types what they will change ("setback room temperature, from 16 to 17 °C"). The tool reads the messages of that device, hypotheses included, **twice**. What differs between the two reads moves by itself (temperatures, counters) and is set apart.
2. *Now change it at the panel.* The tool waits; the bus stays free.
3. It reads the device again, twice, and shows what moved, set-apart values below.
4. *Now put it back.* A last read, of what moved and of the settings a unit changes by itself. **A field that moved and came back is a candidate**; one that only moved is shown as such.

The report has all four reads of the fields that moved, with their bytes, and what the owner typed. It names candidates, never a meaning.

Limits, told on the page: a device takes one to several minutes per read; a place that no definition reads cannot be found; some settings change others by themselves (Standby and back clears the years of the holiday period, the type of a circuit resets its
curve). For these the page refuses the start or names the effect before it: the list is the one of `put_back.py`. It reminds the owner of the first value until the last read shows it again.

No setting of a boiler to begin with: a wrong value there may stop the heating, and an owner should not be led to try one.

As built (integration, `before_after.py`):

- **No new key of the bridge.** `check` is asked again and again, ten messages at a time with five seconds in between, so that the usual reading goes on. Each message is thus read twice in every pass. A key for a single read would halve the second pass; not needed to begin with.
- The weekly programs and the clock are left out: their places are known, and the programs alone are up to 210 messages of a room unit.
- The first value is found again when a *setting* moved and came back and no setting stayed changed. A temperature that happens to come back does not count. When the setting is at a place that is not read, nothing can show it: the owner confirms that the display shows the first value, and the report says so.
- The trial is on disk from its start. The reminder is on the page and in a repair of Home Assistant. A pass stopped by a restart is asked for again; definitions updated in the middle end the comparison, not the reminder.
- The type of a circuit is refused; for the operating mode of a room unit the effect is told before the start. The owner says which it is: the page cannot tell from a free text.

## 4. Write trial

**It adds no write.** A trial uses a write that the definitions already carry and the writer already offers, on a device or a software where nobody has seen it: the proofs come from one installation. It does not try out a hypothesis, which has no write line.

**Which settings**: a closed list in the metadata, `trial = true` on the write, with the step. The first list:

| Setting | On | Step | Why |
|---|---|---|---|
| `RoomNormalTemp`, `RoomSetbackTemp` | heating modules, room units | 0.5 K | comfort class; a wrong value is felt, not dangerous |
| `DHWSetpoint` | room units | 1 K, downwards only | comfort class; never hotter |

Never on it: every setting of a boiler (its own sequence stays), operating modes, circuit type, holiday dates, legionella functions, limits of temperature or pump speed, controller terms, manufacturer settings, and anything that clears a counter or a fault. A
setting joins the list when its write **and its way back** are on record.

Sequence, one setting per trial:

1. Conditions: writes enabled by the owner in the options, as for any write; the value read twice, equal, inside its range; no other write under way; the vendor's tool not on the bus. A setting shared by several units names them.
2. The page shows the value held, the value to be written, how long it takes and **the value to set by hand if the trial stops**. The owner confirms this one trial.
3. The first value is stored on disk **before** the write.
4. Write, read back at once and after 60 s.
5. Put the first value back, through the same path, and read back at once and after 60 s. The other settings of the same device are compared with a read from before: a side effect ends up in the report.
6. Result: *taken and put back*, *not taken*, *taken, changed again by the device*, or **not put back**.

**When it stops halfway** (Home Assistant restarts, the bus is lost, the owner closes the page): nothing is written after a restart. A repair stays open with the setting, the device and the value to enter, until a read shows that value again. The way back is tried once,
not in a loop. While that repair is open no other trial starts.

**What it proves**: that this device with this software takes this write and keeps it. The proof in the metadata stays as it is until a record quotes the report. The setting is seen as in effect only when the owner also compares the display: tool 1 is offered between steps 4 and 5.

On the test installation the write trials stay with the owner (rule 7), like any other.

**As built** (2026-12-31, on local branches, tried on a simulated bus only):

- `write.trial = { step, down }` in the sidecar, checked against a closed list (`TRIALS` of `scripts/metadata.py`). The integration keeps the
  same list with the steps, and offers a setting only when both agree and its writer offers it. `em1` is left out: it is the system
  manager's own circuit. Room units and heating modules on which no write is proven have none.
- The value goes down one step, or up one for a room temperature that cannot go down (range, or the other room temperature). At the bottom of its range the hot
  water setpoint gets no trial. Nor does a value that could not be written back: outside the range, or between two steps.
- Two confirmations of the facts: the reads first (nothing written), then the owner's yes for the two values shown, good for 15 minutes. The value is read once
  more; if it moved, nothing is written.
- Both writes must fit within the hourly limit before the first goes. Through a bridge its own count is taken, which covers every client.
- **The way back only over the value of the trial.** Another value was set by someone, or by the device: it stays, the repair too, and the owner puts
  the first one back or keeps the one found. A value set in the second between the read and the way back is lost; the result says so.
- When the bus is away after the write, the reads are tried again for some four minutes; the way back is not.
- The first value is read back from the disk before the write, and nothing is written without it: Home Assistant only logs a disk that refuses.
- A setting shared by two units (`shared_with`) is tried where it is kept, and names both. A setting that repeats another one is not offered.
- The display is not compared by tool 1: the page asks during the minute, and the answer goes into the report.
- The repair ends when a read asked for by the owner finds the first value, not on a reading that came by itself: such a reading may be older.

## The GitHub form

A second form, `field-check.yml`, beside the installation report. A field check is short: a few lines per question fit in the link itself, so **there is no file to attach**. Of six threads with owners looked at on 2026-12-31, one has a report file attached. Fields: `devices` (models and
software), `results`, `remarks`. Past 6 000 characters the oldest answers go to a second link. The label is `field check`; `scripts/report_from_issue.py` learns to read `results`, one JSON line per question in a folded block under the readable text.

An owner who already has a thread uses *Copy as text* instead.

## Order

| Version | Content | Depends on |
|---|---|---|
| A | tool 1 on public messages and hypotheses, the form, copy as text; bridge key `check` | nothing |
| B | tool 2: `questions` in the metadata, six languages, five at a time | A; a minor release of the definitions |
| C | tool 3 | A |
| D | tool 4, two settings | A; the write tests of January on the test installation |

Each one ships alone. The bridge comes before the integration, the add-on last. A and B first go to the test installation, then to two owners who already asked for something to test. D was to go to nobody outside before it ran at the test installation, stopped
halfway on purpose included; the owner decided on 2027-01-01 to release C and D together, and the release notes say that D has run on a simulated installation only.

**Tests without a bus**: the bench has profiles of several installations. Each tool runs against it: a value that moves, a device that does not answer, a write not taken, a restart between write and way back.

## Is it worth going on

After version A has been with two owners for a month: how many questions were answered, and how many records came out of them. With fewer than ten answers, C and D are not built, and asking by hand goes on.

## Decided by the owner, 2026-12-31

1. Version A alone first, on the test installation, then with two owners.
2. The first list of tool 4: the three settings above, not before the write tests of January.
3. Tool 3: no setting of a boiler to begin with, only room units and modules.
