# Theory review 24 of note 106: certifying real parameter boxes (round 12, reader B)

- **Reviewer:** thread "Review note 106 rounds 9–12 (reviewer B)", reader B of round 12 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 24 on the pairs' pattern (reader A 23); reader A works in parallel.
- **Not read:** reader A's review of round 12 (review 23). It landed on main while I worked, and I
  have not opened it. Review 21 (round 11, reader A) is read now, only to check round 12's answers
  to it.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §12 at `c5cb0754`:
  the defect commit `e042baff` (method (a)), then the side commit `c5cb0754`. The draft is
  [`docs/ask-drafts/real-box-certificates-12.json`](../../ask-drafts/real-box-certificates-12.json),
  with the note's [`search.py`](../../theory/106-measurements/search.py),
  [`edges.py`](../../theory/106-measurements/edges.py) and
  [`a2_past_exit.py`](../../theory/106-measurements/a2_past_exit.py).
- **Checked against:** `docs/research-asks.md` A2 (the recorded search, "Enter every hit as a
  constraint row"); note 105 R1, R2, R7; note 103 R2, R3; resolution 38 §6, "Restriction of Θ";
  P §7.18 rules 11 and 12; the entries `search.py` finds and the reasons it gives for those it
  disposes of; Book I's `productions.py` (`side_ratio`, the ratio stop, `param_bounds`); reviews 21
  and 22, every finding.
- **Method:** [`106-real-box-certificates-review-24-check.py`](106-real-box-certificates-review-24-check.py)
  (run from the repository root; writes nothing; `--edges` also runs `edges.py`). Beyond the note's
  scripts, I checked `search.py`'s patterns for misses: citations of rule 12 inside a range (for
  example "rules 10-14"), bare "rule 12" in Book I or certification entries, and the
  `construct.select` and `joint_best` forms. I found none. I also read each of the 20 dispositions
  against its entry.

## Verdict

**Fail.** Blocking B1. No editorial findings.

## What holds

- **The scripts reproduce the note.**
  - Past the exit, nothing is refused (84 rows; exit A2 on `proof_reach` and `float_bound`).
  - `search.py` finds 51 entries, with 31 rows, 20 disposed of and none left over.
  - `edges.py` gives:
    - reject direction: 0 of 168 edges (125 with some draw left out);
    - admit direction: 168 of 168 edges at 5e-10;
    - ratio stop: a stored triangle with ratio 0.199999995847 passes, its error bound is 3.39e-9,
      and an exact triangle rounding to it has ratio 0.199999993503, 6.5e-9 under 1/5.
- **The search is now a construction** (reviews 21 B1, 22 B1). It states what "names a component"
  means and takes `construct.py` and `check.py` whole. It fails on an undisposed hit. Its pattern
  for rule 12 catches range and conjunction citations ("rules 10 and 12"). Narrowing rule 12 to
  P §7.18's is right: CLAUDE.md's rule 12 is row `computed`.
- **The four hits I raised are rows,** and their quotes lie in their entries:
  - `free_def` (note 91 adopted);
  - `ranking_switch` (note 98);
  - `computed_unit` (note 77's anchor);
  - `anchor_support_read` (check.py's reproduction of the anchors, which the rerun found).
- **The admit direction is stated right** (review 22 E1). `param_bounds`' slack and the fixed 1e-9
  predate the fix, which widened the stated bounds' slack. The extent is `FLOAT` plus up to twice a
  bound's error term, and `edges.py` part 3 shows it at the ratio stop. Rows `box_slack`,
  `code_productions` and `float_bound` match `productions.py`.
- **Note 103 R3 and R2.**
  - The defect and side fixes are two commits.
  - §12.3 item 4 names (b) next.
  - Book I has no instances stage (`pipeline.py status`), so the side fix's "played only once an
    instances stage stores it" holds.

## Blocking

**B1. One disposition misstates its entry, and the entry bears on the split decision's
"mandatory" question, which the table's rows are kept to serve (item 2).**

- **The entry.** 2026-11-26 "Book I's step builder after trace review 5" (a hit on `check.py`)
  ends: "every refusal it produced was fixed in the solvers' steps or the families' boxes".
- **The disposition.** `search.py` disposes of it as "a step-builder rule and the replay that
  reports it; its tests are on the certified path, whose inventory float_bound takes from the
  code". That reason does not cover the sentence that records Book I's boxes being narrowed to
  remove refused θ.
- **The same sentence elsewhere.** The trace review 4 entry, the source of row `numeric_guard`,
  says the same: "every refusal they produced was fixed in the inputs (a solver's step or a
  family's box)". The row quotes only its tolerance.
- **Why it bears.** §12.1 says: "'Mandatory' has no definition for Book I, so it goes by 'How to
  settle' step 3". It names a narrower box as the fix for a cell where P(θ) fails, "whether it is
  lawful is the 'mandatory' question". It states that rows such as `keep_passing` and
  `restriction` "serve the split decision. They stay here because they also bound what component 1
  may certify".
  - These two entries are the project's record of how Book I has treated its boxes when the code
    refused a θ: as inputs to be narrowed.
  - That is the nearest precedent for whether Book I's Θ is mandatory. No row or sentence of §12
    draws on it.
- *For a pass:* enter the sentence as a row for the split decision (from either entry, or both),
  and correct the disposition of the review 5 entry. Or say why a box narrowed at the trace stage,
  before any certificate, does not bear on whether Θ is mandatory.

## Reviews 21 and 22

Review 21's findings are the other reader's. I checked §12's answers to them only where they meet
mine (the search, and the admit direction).

| Finding | Status at round 12 |
|---|---|
| R22 B1 (note 98, note 91, note 77 entries unentered; `construct.py` searched in part) | Resolved: rows `ranking_switch`, `free_def`, `computed_unit` (and `anchor_support_read`); `construct.py` and `check.py` searched whole. One disposition of the wider search misstates its entry: B1 |
| R22 E1 (the admit direction predates the fix) | Resolved |
