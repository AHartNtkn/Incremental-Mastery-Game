# Theory review 2 of note 108: a cap on workflow notes, and splitting decisions.md (round 1, reader A)

**Verdict: fail. F1 is a finding on the question, and S1 and S2 are side
items.**
- **D3 and D4 still follow, and the scripted counts reproduce.**
- **F1: §1's hand classing of M5's 38 rows is wrong.** At least three of
  them are defects located in `decisions.md`, not one. All three are of
  the kind that D4's argument already covers, so R2 stands once the count
  and its sentence are corrected.

- **Reviewer:** reader A of round 1. Decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)" sets two readers per round. The procedure followed is that
  decision and these:
  - decision 2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)";
  - decision 2026-11-26 "Review findings are measured defects" (workflow-correction.md W1, read in full; note 87 R1);
  - decision 2026-11-26 "A review answers its declared question".
- **Reviewed:** [note 108](../../theory/108-cap-and-decisions-split-resolution.md)
  and `92-measurements/m17.py`, at `7c7dc210`.
- **Not read:** reader B's review of this round (review 1).
- **Read against:**
  - research-asks A4 and A6;
  - note 92 §2.1;
  - note 93 and its decision;
  - `docs/status.md` and `procedure/owners.json` at `7c7dc210`;
  - the 38 cited M5 rows, read in their review files, with `m5-kinds.csv`
    and `m1-findings.csv`.
- **Declared question:**
  - Do D3 and D4 follow from the measurements and W1?
  - Does every figure reproduce?
  - Do the critical-path claims match the repo?
- **Method:**
  - I ran `m17.py 1099dd28` in a worktree at `7c7dc210`.
  - I ran `procedure/verify.py` there.
  - I read every one of the 38 rows' findings by hand.

## Checked (holds)

- **m17.py's counts reproduce at `1099dd28`:**
  - 311 theory-only commits: 131 workflow, 177 other and 3 index or mixed;
  - 211 decisions.md entries, 94 of them with a **Licenses:** line,
    343,178 bytes;
  - 38 rows of the two kinds, 4 of them flagged by text.

  Notes 98, 100, 101 and 104 account for 150 of the per-note commits,
  which bears out "mostly".
- **The critical path matches `verify.py` and `docs/status.md` at
  `7c7dc210`.**
  - verify reports grade 4's types, certify, rank and record stale (tool
    files changed). It reports interfaces, gates, durations and dag
    "never run through the pipeline".
  - `owners.json` assigns a builder and a reviewer to item-compiler,
    gates, dag-builder and durations.
  - dag-builder's last review (`7c40c207`) fails "on W3 alone" (the stage
    has never run). So dag waits on its inputs, as §1 says, and not on an
    open defect in the tool.
- **Note 93's numbers are as §1 says:** 2.5 h for certify against a 2 h
  limit (note 93 §2).
- **D3 follows.** C is itself a workflow change. W1 starts one only on a
  measured defect, and §2's tie argument shows that the absence of C
  causes none: no stage on the chain waits on a thread. The objective is
  the audit's own aim. §2 says why I1 does not rank the chain above other
  work, and nothing in S's favour turns on that choice.
- **D4 follows from W1.** No defect is measured that comes from the
  file's layout, and R2 names the measurement that would reopen it.

## Findings on the question

**F1. At least three of the 38 rows are defects located in
`decisions.md`, not one.** §1 says one of the 38 is a defect located in
`decisions.md`, trace review 6 M4, and that "the other 37 misread or
duplicate a note, `productions.py`, a stage file or a note's own text".
It also says the four rows the script flags are only "entries cited as
sources read". Read by hand, three rows place stale text in
`decisions.md`:

- **Trace review 6 of Book I, M4.** This is the case §1 counts.
- **Theory review 6 of note 88, AB4.** This row is two-versions, and the
  script flags it. The finding lists live text still treating withdrawn
  quantities as open, "outside the note, `docs/decisions.md` 2026-11-27
  'Still open. The monument share φ and sizes D_j', the 2026-11-26
  entry's '(k, D_j)'", and asks for each to be bannered or struck. So
  `decisions.md` is a location of the defect, not a source the review
  read.
- **Tool review 17 of the game, H2.** This row is two-versions.
  `m1-findings.csv` row 772 reads "handed on: a decisions.md bullet still
  describes the replaced calculation". The review's second handed-on item
  says that "the 2026-11-27 entry's 'The calculation' bullet still
  describes the outer step by breakpoints of ℓ_max ... should be struck or
  pointed at §4b". m17.py never inspects this row: its regex cannot find
  the label "H2" in the file, so the row counts as unflagged without
  being read. That is how the script's text match misses it.

All three are unstruck or stale sentences inside an entry. P would move
each with its entry, so §3's argument covers them all, and R2 does not
move. But §1's count, its "other 37" sentence and §3's "one defect
located in `decisions.md`" each need to say three, of that one kind. The
residual's "one reader's hand classing" should also list the rows it
counts.

## Side items

**S1. The "waits on an input, not on a thread" bullet rests on reports
that are not stored.** §1 reads it from "the threads' own reports at
17:40 to 17:53 UTC", and those reports are not in the repo. The parts
the repo can show do match: verify's stale and never-run stages, the
owners, and dag-builder failing on W3 alone. Citing `verify.py` and
`owners.json` as the source would make the bullet reproducible. The
compute estimate of 4 to 5 hours would stay with the reports.

**S2. "Mostly rules a worker must follow" is not counted.** §3 says the
94 entries with a **Licenses:** line are mostly worker rules. The list
also holds tool-maintenance entries that no worker follows, for example
"CI pins Julia 1.10.5", later superseded by 1.10.14. Either give the count
or drop "mostly". D4 rests on W1, not on this sentence.
