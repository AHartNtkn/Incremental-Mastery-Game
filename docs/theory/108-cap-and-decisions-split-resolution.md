# 108. A cap on workflow notes, and splitting decisions.md (audit items)

**Status:** research (Claude, 2026-11-30); in review. D3 (cap workflow notes until a subject ships) ties with the status quo at the operating point, so W1 stands and no cap is added. D4 (split decisions.md) has no measured defect, so W1 opens no change. Governs: docs/workflow-correction.md W1; docs/decisions.md's layout; procedure/decide.py. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-30. Claude's research. Procedure only. Anthony's audit of
2026-11-30 17:33 UTC proposed two more changes, and his 17:54 message
asks that they be decided, not put to him. Note 107 took the audit's
other two review changes.

**The question.** D3: until one subject runs interfaces, gates,
durations and dag and loads in the game, is a new note on the workflow
itself (a "workflow note") opened only on a defect measured on a stage of
that chain? D4: is `docs/decisions.md` split into durable decisions and
per-change kernel justifications, with `decide.py` and `verify.py` reading
both?

## 1. The measurement (M17)

`python3 docs/theory/92-measurements/m17.py 1099dd28` (the commit that
added this note, which it counts) prints:

- **Theory commits by kind.** Since 2026-11-29, 311 commits touch only
  theory notes and their reviews. 131 are on workflow notes (87, 92 to
  94, 96, 97, 103, 105, 107, 108; the script's META set) and 177 on other
  notes, mostly grade 4's translate questions (98, 100, 101, 104).
- **decisions.md.** 211 entries, 94 with a **Licenses:** line, 343,178
  bytes.
- **Findings about a rule's text.** M5 classes 38 of its 623 findings as
  misread-rule or two-versions. Read by hand, one of the 38 is a defect
  located in `decisions.md`: trace review 6 of Book I, M4, a superseded
  sentence left unstruck there and in `productions.py`. The other 37
  misread or duplicate a note, `productions.py`, a stage file or a
  note's own text. (The script's text match flags 4 rows; it flags
  entries cited as sources read, so the hand reading is the count.)

Read from the threads' own reports at 17:40 to 17:53 UTC:

- **The critical path's stages each have an owner, and each waits on an
  input, not on a thread.** Grade 4's types, certify, rank and record
  stages are stale and their rerun takes about 4 to 5 hours of compute
  (the item compiler thread's report). The interfaces and gates stages
  wait on that record. Durations and dag wait on the interfaces'
  `items.json` and the gates' routes (the dag and durations thread's
  report).
- **Workflow notes settled since 2026-11-26.** Eight decisions: note 92
  C1 (status quo), C2 by note 96 (two readers: changed), C4 (any thread
  may change a tool: changed), note 93 (long stages keep finished units:
  changed), note 94 C3 (status quo), note 97 (status quo), note 103
  (status quo), note 107 (status quo). Note 93's change is what lets
  grade 4's 2.5-hour certify finish across 2-hour runs, a stage on the
  chain.

## 2. D3: a cap on workflow notes

**Options.** S (status quo): W1 governs when a workflow change starts,
"only on a defect shown on the stored work, on the work in flight, or on
an input the tool's ordinary use produces". C: as S, and until the first
subject's DAG loads in the game, a workflow note is opened only on a
defect measured on a stage of the interfaces-to-dag chain.

**Objective.** The audit's aim: the time until the first subject loads in
the game. Note 92 §2.1's I1 counts correct accepted work per agent time
and does not rank the chain's work above other work, so it does not
settle D3 by itself.

**Derivation.** C moves thread time from workflow notes to the chain only
if the chain waits on a thread. At the operating point (§1) every stage
of the chain has an owner and waits on compute or on an upstream output,
so C does not shorten the time to load. A note on a defect measured on
the chain (note 93's kind) is open under both options. So S and C tie on
the objective here. By W1 no change starts on a tie, and S stands.

C would separate only if a stage of the chain had its inputs ready while
no thread worked on it. That is a fact of thread allocation, which the
coordinator sees and acts on directly; it gives no rule for which notes
open.

## 3. D4: splitting decisions.md

**Options.** S: one file, as now. P: durable decisions in one file and
the entries that justify a kernel change in another, both read by
`decide.py`, `verify.py` and `pipeline.py bless`.

**Derivation.** W1: a change starts only on a measured defect. §1 finds
one defect located in `decisions.md` among M5's 623 findings, and it is
an unstruck sentence, which P would not change (it would move with its
entry). The size of the file has no measured defect on the record. P
also has no clean line to cut along: the 94 entries with a **Licenses:**
line are mostly rules a worker must follow (for example "Long stages
keep finished units and do not lock the tree"), so moving them by that
line would put live rules in the file workers are told to skip. So W1
opens no change, and S stands.

## 4. Rules

**R1 (D3).** No cap. W1 already decides when a workflow note opens.

**R2 (D4).** `decisions.md` stays one file. D4 reopens on a measured
defect: a finding that a worker missed or misread a decisions.md entry
because of how the file is laid out.

## 5. Residual (W9)

- "Waits on an input, not on a thread" (§1) is read from the threads'
  reports at one time. It can change within hours; the coordinator, not
  a rule, catches a stage whose inputs are ready and whose owner is busy
  elsewhere.
- §1's one defect in `decisions.md` is one reader's hand classing of M5's
  38 rows.
- The META set in `m17.py` is the author's list of notes about the
  workflow itself.
