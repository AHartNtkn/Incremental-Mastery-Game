# Theory review 17 of note 106: certifying real parameter boxes (round 9, reader A)

- **Reviewer:** thread "Review note 106 round 9 (reviewer A)", reader A of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 17, the next after round 8's 15 and 16; reader B works in parallel.
- **Not read:** reader B's review of round 9. None was on main when I started or when I committed.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §11 at `c5ed8a08`
  (method (b), rederived from A1), with its draft
  [`docs/ask-drafts/real-box-certificates-9.json`](../../ask-drafts/real-box-certificates-9.json) and
  its A2 exit record. Nothing in the note, the draft, `procedure/`, `decisions.md` or Book I changed
  between `c5ed8a08` and the commit this review is recorded on.
- **Checked against:**
  - `docs/research-asks.md` A1 and A2 (rows are the source's own text, every governing unit
    accounted for, the recorded search, the exit); CLAUDE.md rules 2, 3, 11, 12, 14 and "How to
    settle"; `UNDERSTANDING.md`; `procedure/ask.py`;
  - note 103 (R2, R3); note 91 §5; resolution of problem 38 §6 and its Result line; P §7.2, §7.18
    rules 11, 12 and 14 (`procedure/P.md`); note 15's §7 pointers;
  - decisions 2026-11-30 "Book I: the box reads a stated bound with the stored figure's rounding
    error", "Note 15 §7 moves to procedure/P.md" and 2026-12-01 "Revert the Nov 30 framing changes;
    note 15 §7 stays in procedure/P.md"; every decision that names Book I's `tools/translate.py`;
    the decisions rows `box_to_translate`, `sweep_input`, `record_stage`, `record_refuses`,
    `joint_feasibility`, `evidence_decision` cite;
  - Book I's `DOMAIN.md`, `productions.py`, `tools/solve.py`, `tools/trace.py`, `tools/translate.py`,
    `tools/bindings.py`, `tools/menus.py`, `tools/sweep.py`;
  - reviews 15 and 16 in full, every finding, and review 16's check script (row `float_path`'s
    source).
- **Method:** [`106-real-box-certificates-review-17-check.py`](106-real-box-certificates-review-17-check.py)
  (run from the repository root; writes nothing; about 1 minute, or `--quick` without item 7). It
  re-runs A1 and A2 through ask.py with save and stage replaced in memory, diffs draft `-9` against
  `-8`, checks every quotation in its source, lists the decisions that name Book I's
  `translate.py` against the rows, compares row `float_path` with the script it cites, runs A2's own
  R1 and R2 tests past the exit (the two pending rows given a stand-in source in memory), and runs
  Book I's solver and box at every declared parameter edge with and without `trace.pt`'s rounding.

## Verdict

**Fail.** Blocking B1–B3; editorial E1–E3; one item handed on.

## What holds

- **ask.py.** A1 parses; only `lands` changed from `-8` (`tools/translate.py` added). A2 takes its
  exit on exactly `proof_reach` and `float_bound`, and the steps and exit it writes equal the
  committed ones (date aside). 67 rows: the 9 added, 2 removed and 3 changed rows are exactly those
  §11.2 lists.
- **Note 103 R2.** Round 8 patched (a), so round 9 rederives (b), and §11.3 item 4 names (a) next.
  §10 carries a banner pointing to §11; the status line and the index row say round 9 and draft
  `-9`.
- **Review 15 B2 / review 11 B2 (the interim for a refuted cell).** The split decision is now a
  precondition of landing component 1 (§11.1, §11.3 item 3), and the reason is stated from rows
  `record_stage`, `select_code` and `joint_feasibility`. Until then O0 runs and decides no cell.
  This answers the finding as posed.
- **Review 15 B3 / review 16 B3 (the home of a realization-independent refutation).** The box and
  its coverage go to the translate stage's certification (rows `box_to_translate`, `sweep_input`),
  "whichever file the fix edits". Code faults (a computed test rejecting θ the exact predicate
  admits) are separated from P(θ) failing at a declared θ, whose fixes are another method or a
  narrower box; the latter is left to the split decision's "mandatory" question. The separation is
  derived from DOMAIN.md, which defines Θ as the declared ranges cut by the box (I read DOMAIN.md's
  box paragraph). `numeric_guard` is only the nearest precedent.
- **The box fix reproduces.** With the decision's `STORED` and `FLOAT` slack, no draw at any of the
  168 declared parameter edges is refused with `trace.pt`'s rounding and passed without it (item 7).
  The decision names the translate stage's certification as the finding's stage, and its residual
  (margin and incidence tests, the 1e-9 for arithmetic) is placed in `float_bound`.
- **Review 15 B1 / review 16 B1 (the inventory).** Round 9 no longer types counts. It fixes the
  certified path as every computation a §6 obligation reads from θ (solver, trace, productions and
  box, translate's evidence and places), names `translate.py` in `float_bound`'s landing, and makes
  the inventory the first artefact of `float_bound`'s own construction, made by a script. With
  `float_bound` a pending input, that is the A2 exit's own route ("settle it first … or an ask of
  its own from A1"), and review 16 B1 allowed it. The tolerance literals on the four files do run
  from 1e-15 to 1e-6 (item 3). `tools/bindings.py` and `tools/menus.py`, which `translate.py` calls
  for m, have no float operations of their own; they reach floats only through `productions.py`.
- **Editorial items of reviews 15 and 16.** Row `interval_cost` now states it was measured on the
  productions alone with an unsourced 1-ulp widening (15 E3). The hypot bound is no longer written
  into a row; it stays in the remainder, with the interpreter unpinned (15 E2, 16 E1). The three
  sources of the split decision's fourth point are rows `record_refuses`, `obstruction`,
  `common_assignment` (15 E5). §6 is introduced as "'Restriction of Θ' ends" (15 E6, 16 E2). The
  two `select` hits are rows `joint_feasibility` and `evidence_decision` (15 E7, 16 B2).

## Blocking

**B1. Three rows quote note 15 §7, which now holds only pointers. A1 lands in that pointer file,
and A2 does not account for the governing units the rows A1 names.**

- Decision 2026-12-01 "Revert the Nov 30 framing changes; note 15 §7 stays in procedure/P.md" puts
  P §7.1–§7.18 in `procedure/P.md`. Note 15 keeps one line per subsection: "Moved to [P 7.18]".
  CLAUDE.md's rows link `procedure/P.md#72-…` and `procedure/P.md#718-…`.
- Rows `rule12` ("Certify the whole declared parameter set."), `feasibility_first` and `domain_D`
  are sourced to `docs/theory/15-…#718-…` and `#72-…`. Their quotes are not there (item 1). They
  are in `procedure/P.md`. `render` sends a quote's enclosing paragraph from its source, so it would
  send nothing for these three, among them the rule this note decides how to certify.
- A1's `lands` names `docs/theory/15-skill-structure-formulation.md`, and the exclusion of "the
  stored instances as Θ" is sourced to its §7.18 pointer. §7.18 rule 14 lives in `procedure/P.md`,
  and so does the rule the landing would amend.
- A2's disposal lists the two note 15 headings. ask.py's own tests, run past the exit (item 6),
  refuse them: "is not a unit of the rows A1 names", and "units of the governing documents not
  accounted for (R1): ['procedure/P.md#718-…', 'procedure/P.md#72-…']".
- *Why it blocks.* A2 requires rows to be "the source's own text" and every governing unit to be
  accounted for. ask.py takes the pending-source exit before either test (see the item handed on),
  so the draft was never refused for them. Round 9 is a rederivation from A1, so the move had to be
  taken up here.
- *For a pass:* source `rule12`, `feasibility_first`, `domain_D` and the rule 14 exclusion to
  `procedure/P.md`'s sections, name `procedure/P.md` in A1's `lands` (and §11.1's "Lands in"), and
  dispose of the P.md units. Run ask.py's A2 tests past the exit, as item 6 does, until they
  report nothing but the exit.

**B2. A1 now lands in Book I's `tools/translate.py`, but the recorded search has no component for
it. Six decisions that name it are neither rows nor disposed of.**

- research-asks A2: "List the components where the decision lands (A1's files and rules). Search
  `decisions.md` … for each component … Enter every hit as a constraint row with its source." The
  search components are unchanged from round 8 and name no `translate.py` (item 2).
- The decisions that name Book I's `tools/translate.py` (item 2):
  - 2026-11-26 "Book I: the translate stage's first part, the step types";
  - 2026-11-29 "Book I types stage: tool review 1 answered …" and "… tool review 2 answered …";
  - 2026-11-30 "Book I types stage: a point taken anywhere is placed on free places over the
    frame". It governs `translate.py` `place_counts`, `grid`, `right_places`: the places that row
    `float_path` names. Its correction makes the commit where a point is taken anywhere ineligible,
    "an obstruction under note 69 §5", so m and a are not computed there at all;
  - 2026-12-01 "Compiled items take an act on every legal binding";
  - 2026-12-01 "Book I's ports pick is ordered …". It changes how m is counted ("m is the reading's
    count", `tools/bindings.py`), the count this round adds `translate.py` to bound over Θ.
- At least the last two named bear on what component 1 must certify (m and a over Θ, rows
  `freeness_over_theta` and `code`). Whether the others bear is for the search to record.
- *For a pass:* add `content/euclid-book1/procedure/tools/translate.py` (and the evidence count it
  reads) as a search component, and enter each hit as a row or say why it does not bear.

**B3. Summary rows whose source does not compute them.**

- research-asks A2: "Only operating-point and parameter rows, whose values are computed, may be
  summaries, and their source is then the script or code that computes them"; a model row is quoted
  unless sourced to "the code that runs the model". ask.py's R2 test, past the exit (item 6),
  refuses four rows:
  - `edge_fixed` (new this round), an operating-point summary sourced to a decision. The script that
    computes 4 and 0 of 168 is review 16's check item 6 (or this review's item 7);
  - `sweep`, a summary sourced to the data file `sweep.json`, not `tools/sweep.py`;
  - `grade4_rank`, a summary sourced to a decision;
  - `platform_pin`, a model row sourced to a decision and not quoted.
  The last three came with earlier rounds, but a method (b) round rederives every row from A1, and
  the reviews of those rounds could not see the refusal because the exit comes first.
- Row `float_path` (new) is a model row sourced to review 16's check script, which is not the code
  that runs the model, and which computes only part of the row's value. It tests the complex
  arithmetic in `snap_move`, the computed guard tolerance and `round(…, 9)` in `translate.places`,
  but not the builtin `sum` (or that it is compensated since CPython 3.12), the orders taken by
  float keys, the sign tests or the 1e-15 end of the tolerance range (item 3). Those come from the
  prose of reviews 15 and 16. §11.2 says "Rounds 7 and 8 typed counts here, and each count was found
  wrong"; this row types classes and attributes them to a script that does not produce them.
- *For a pass:* source each summary row to the script or code that computes it, or quote its
  source. For `float_path`, either quote the reviews that found each class (as documents, quoted),
  or drop the class list and leave the classes, like the counts, to `float_bound`'s script-made
  inventory, with row `code` fixing the path.

## Editorial

- **E1. "0 of 168 edges refuse" (§11.2).** At 125 of the 168 edges the box leaves out some draw,
  for reasons other than the rounding (item 7: every such draw is also left out without it). What
  was measured is the decision's "refusals that pass without the rounding". Say that. The
  measurement also reaches only the declared parameter edges, not the boundaries of stated bounds
  that lie inside the parameter box (review 15 E4's length, angle and turn-round bounds). The fix
  covers those by construction, but nothing measured them. Say which.
- **E2. Row `code`'s source is `productions.py` alone.** Its value now describes `tools/solve.py`,
  `tools/trace.py` and `tools/translate.py` as well (`pt`'s 9 places, `tool`'s 12, m and a), which
  `productions.py` does not contain. Source the row to the files it summarises, or split it.
- **E3. Note 103 R3: one commit.** Round 9 is the single commit `c5ed8a08`. Its side and citation
  fixes (review 15 E2, E6, E7; review 16 E2, E3) are in the commit with the defect fixes. R3: "the
  author commits fixes to defects on the question and fixes to side or citation items as two
  separate commits." Round 7, also method (b), kept a side commit. A rederivation still answers the
  side items, and M14's counts need them apart.

## Handed on

- **ask.py's A2 exit comes before its R1 and R2 tests.** `parse("A2")` calls `exit_at` on a row
  whose source does not resolve before it checks quotes, summary sources or governing units. So a
  draft stopped at A2 is saved without those tests. B1 and B3 went unseen for this reason, and
  reviews 13–16 checked quotes by hand but not units or summary sources. Changing the order is a
  workflow change (CLAUDE.md rule 14; the tool's owner in `procedure/owners.json`). It is not
  decided here (decision "A review answers its declared question; other findings are handed on to
  their stage").

## Reviews 15 and 16, every finding

| Finding | Status at round 9 |
|---|---|
| R15 B1 (inventory misses radians/degrees, `snap_move`, `sum`, slacks, sign and order tests) | Counts withdrawn; path fixed; inventory moved to `float_bound`'s script-made construction. The class list that replaces it is attributed to a script that does not compute it: B3 |
| R15 B2 (no interim for a refuted cell; split decision triggered too late) | Resolved: the split decision precedes landing |
| R15 B3 (home of realization-independent refutations; restriction is the split decision's) | Resolved: translate's certification; code faults separated from P(θ) failing |
| R15 E1 (row `code` stale) | Restated as the whole path; its source: E2 |
| R15 E2 (hypot and IEEE as rows) | Resolved: kept in the remainder, unpinned interpreter stated |
| R15 E3 (1-ulp assumption; productions only) | Resolved in row `interval_cost` |
| R15 E4 (nearest precedent; "every option but O0"; other bounds not measured) | Precedent resolved; O0 resolved (decision text); other bounds: E1 |
| R15 E5 (three sources for the split decision) | Resolved: three rows |
| R15 E6 ("§6 reads, whole") | Resolved |
| R15 E7 (`select` hit not entered) | Resolved: row `evidence_decision`. The new landing's hits: B2 |
| R16 B1 (translate on the path; calls, roundings, tests listed) | Path includes translate; `translate.py` in the landing. Class list: B3 |
| R16 B2 (two `select` hits) | Resolved: rows `joint_feasibility`, `evidence_decision` |
| R16 B3 (independent case settled without source; home; numeric_guard) | Resolved |
| R16 E1 (hypot row's source) | Resolved: row removed, bound left in the remainder |
| R16 E2 ("§6 reads, whole") | Resolved |
| R16 E3 (counts) | Moot: no counts typed |
| R16 E4 (extent of the edge defect) | Resolved: 4 of 168 in 2 families, then 0; wording: E1 |
