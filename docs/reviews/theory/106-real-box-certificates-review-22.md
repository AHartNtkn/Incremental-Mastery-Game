# Theory review 22 of note 106: certifying real parameter boxes (round 11, reader B)

- **Reviewer:** thread "Review note 106 rounds 9–11 (reviewer B)", reader B of round 11 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 22 on the pairs' pattern (reader A 21); reader A works in parallel.
- **Not read:** reader A's review of round 11 (review 21). It was not on main when I started, and
  it landed while I worked. I have not opened it.
  Review 19 (round 10, reader A) is read now, only to check round 11's answers to it.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §12 at `70a5e154`:
  the defect commit `ec98bd65` (method (b), §12 written whole), then the side commit `70a5e154`. The
  draft is [`docs/ask-drafts/real-box-certificates-11.json`](../../ask-drafts/real-box-certificates-11.json),
  with its A2 exit, and the note's [`edges.py`](../../theory/106-measurements/edges.py) and
  [`a2_past_exit.py`](../../theory/106-measurements/a2_past_exit.py).
- **Checked against:** `docs/research-asks.md` A1 and A2 (the recorded search: "Search decisions.md
  … for each component … Enter every hit as a constraint row"); note 105 R1, R2 and R7; note 103 R2
  and R3; `procedure/ask.py`; P §7.18; every entry of `decisions.md` that names a search component;
  Book I's `productions.py` (`param_bounds`, `stated_bounds`, `FLOAT`); reviews 19 and 20, every
  finding.
- **Method:** [`106-real-box-certificates-review-22-check.py`](106-real-box-certificates-review-22-check.py)
  (run from the repository root; writes nothing; `--edges` also runs `edges.py`, about a minute).
  I also ran the search myself, component by component, and compared each hit with the rows and
  with §12.2's list of what does not bear.

## Verdict

**Fail.** Blocking B1; editorial E1.

## What holds

- **The note's scripts reproduce its numbers.** Past the exit, ask.py's quote, summary and unit
  tests report nothing on draft `-11`; it has 80 rows, and its exit is A2's on `proof_reach` and
  `float_bound`. `edges.py` gives the reject direction as 0 of 168 edges, 125 with some draw left
  out, and the admit direction as 168 of 168 edges where `param_bounds` holds 5e-10 outside the
  range, with `FLOAT` = 1e-9. That answers review 20 E1: the rows cite the note's own script.
- **Review 19 B1.** `posed_instances` and `cells_cuts` are rows, and their quotes lie in their
  entries.
- **Review 19 B2.** §12.1 now names the box's slacks as a source of the admit direction, beside the
  margins. It restates `edge_fixed` as the reject direction only, and leaves which direction a sound
  box may err in to the split decision and `float_bound`. Row `box_slack` and `float_bound`'s
  pending text carry the slacks. (On the history behind this, see E1.)
- **The search's own counts check out where I could reproduce them.** "Rule 12" has 23 hits, 8 of
  them rows. Of the other 15, eight are game-constants or coin entries and the rest are named in
  §12.2, all citing CLAUDE.md's rule 12. `families.json` and `translate.py`/`bindings.py` hits are
  all rows or disposed of.
- **Review 19's editorial items and review 20's.**
  - 19 E1: `code_trace` and `code_solve` are now right against `trace.py` and `solve.py`.
  - 19 E2: the "A look …" entry is listed on its own, with its rule 14 point.
  - 19 E3: the code-fault point now reads in order.
  - 20 E2: §12.3 item 4 says (a) next, after (b).
  - 20 E3: `grade4_rank` is a model row with its quote.
  - Note 103 R3: the side commit holds only these items.

## Blocking

**B1. The rerun search still leaves out three entries that name a component and bear on what a
certificate must state over Θ.** §12.2 says that "every entry of `decisions.md` a component names
is a row, or is listed here with why it does not bear". None of these three is a row or listed
(item 2).

- **2026-11-30 "Ranking e: the range exception for |R_T| ≥ 2 needs both §7.2's reason and its
  consequence (note 98)".**
  - It names the joint selection (`construct.joint_best`) and amends rule 11's "largest least e".
  - Which law ranks a template switches on condition (a): some context "at which the item, by its
    verdict, accepts every value of R_T on every binding legal under that template's law". That is
    a condition over the contexts of Θ.
  - Row `masses` asks a certificate to "prove the required inequalities and ranking extrema". So
    this entry fixes which ranking extrema those are, and what must be decided over Θ to know.
- **2026-11-30 "Note 91 adopted: a commit where every legal response is a correct act that
  continues a route is free, not a required commit".**
  - Its Governs line includes "the translate selection and check.py's evidence check".
  - It defines a free commit by "every legal response, at every θ of the certified Θ". So freeness
    is a property of the certificate itself.
  - Rows `freeness_over_theta` (note 91's rule 5) and `evidence_decision` (a later entry quoting
    this one) stand near it, but the entry that puts the rules in force, with that definition, is
    neither a row nor disposed of.
- **2026-11-26 "A computed decision is one unit, keyed by its feature".**
  - It governs "`procedure/construct.py` split and anchor_order". A1 lands in
    `procedure/construct.py`, and the search narrows that file to `param_domain`,
    `cells_from_cuts` and `select`.
  - The anchor it constructs reads "its family's certified support, restricted to the parameters
    where the trace's atoms are the unit plus earlier ones … (applies where Θ is enumerated or proof
    cells state the atoms)".
  - So whether a cell certificate states the atoms decides whether a decision unit's anchor can use
    it. That is a requirement on the form this note chooses.

*For a pass:* enter each as a row, or say why it does not bear. Search `construct.py` as A1 names
it (the whole file it lands in, or every function the certificate's output reaches, `anchor_order`
among them), not a subset chosen in advance.

## Editorial

- **E1. "The box's fault moved from rejecting to admitting" misdates the admit direction.**
  - `param_bounds`' test `lo - 1e-9 <= p <= hi + 1e-9` is not part of the box fix. The fix's
    Governs line names `stated_bounds`, `side_ratio` and `box_check`, not `param_bounds`.
  - Review 16 found the same 1e-9 "in `productions.stated_bounds` and `param_bounds`" before the
    fix (item 3).
  - Before the fix, a stated bound read on the rounded figure with a fixed 1e-9 already admitted
    figures whose exact measure lay outside the bound. The fix widened that slack by the rounding
    error. It did not open it.
  - So §12.1's "The fix opened this direction by its slack: `param_bounds` holds 5e-10 …", and
    §12.2's heading and "So the fix is not 'already fixed' in both directions", should say this
    instead: the box admitted outside its bounds before the fix and after it, and the fix widened
    the stated bounds' slack.
  - This changes no conclusion, since both directions go to the split decision and `float_bound`.

## Reviews 19 and 20

| Finding | Status at round 11 |
|---|---|
| R19 B1 (`posed_instances`, `cells_cuts` unentered) | Resolved; the rerun still misses three hits: B1 |
| R19 B2 (the box's slacks admit; `edge_fixed` not fixed both ways) | Resolved in substance; the history is misstated: E1 |
| R19 E1 (`code_trace`, free point's rounding) | Resolved |
| R19 E2 ("A look …" listed with grade 4) | Resolved |
| R19 E3 (order of the code-fault point) | Resolved |
| R20 E1 (`edge_fixed`'s source no longer runs) | Resolved: `edges.py` |
| R20 E2 (next method) | Resolved |
| R20 E3 (`grade4_rank`'s kind) | Resolved: model row |
