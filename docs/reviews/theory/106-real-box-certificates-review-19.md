# Theory review 19 of note 106: certifying real parameter boxes (round 10, reader A)

- **Reviewer:** thread "Review note 106 round 9 (reviewer A)", now reader A of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 19, the next after round 9's 17 and 18; reader B works in parallel.
- **Not read:** reader B's review of round 10. None was on main when I started or when I committed.
  I read review 18 (round 9's reader B) to check that its findings are answered.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §11 at `7207860b`:
  defect commit `2acc244c` (method (a), patching round 9), then side commit `7207860b`. Its draft is
  [`docs/ask-drafts/real-box-certificates-10.json`](../../ask-drafts/real-box-certificates-10.json),
  with its A2 exit record, and its check
  [`docs/theory/106-measurements/a2_past_exit.py`](../../theory/106-measurements/a2_past_exit.py).
  Nothing in the note, the draft, `procedure/`, `decisions.md` or Book I changed between `7207860b`
  and the commit this review is recorded on.
- **Checked against:** `docs/research-asks.md` A1 and A2; CLAUDE.md rules 2, 3, 11, 12 and 14;
  `procedure/ask.py`; note 103 (R2, R3); resolution of problem 38 §6; P §7.18 rules 12 and 14
  (`procedure/P.md`); Book I's `DOMAIN.md`, `productions.py`, `tools/trace.py`, `tools/sweep.py`,
  `sweep.json`; every `decisions.md` entry that names Book I's or grade 4's `translate.py` or
  `bindings.py`, `construct.cells_from_cuts` or `param_domain`, or "rule 12" with §7.18; decision
  2026-11-30 "Book I: the box reads a stated bound with the stored figure's rounding error";
  reviews 17 and 18 in full.
- **Method:** [`106-real-box-certificates-review-19-check.py`](106-real-box-certificates-review-19-check.py)
  (run from the repository root; writes nothing; about 5 s). It re-runs A1 and A2 through ask.py
  with save and stage replaced, runs `a2_past_exit.py`, diffs draft `-10` against `-9`, lists the
  decisions that name the search components against the rows and the note, reads the box's slacks
  in `productions.py` and calls `param_bounds` just outside a declared range, and compares row
  `code_trace` with `tools/trace.py`.

## Verdict

**Fail.** Blocking B1 and B2; editorial E1–E3.

## What holds

- **ask.py.** A1 parses. A2 takes its exit on exactly `proof_reach` and `float_bound`; the steps and
  exit it writes equal the committed ones (date aside), and the exit is dated 2026-12-01 (review 18
  E5). Past the exit, `a2_past_exit.py` reports nothing for A1 or A2: every quote lies in its
  source, every summary is sourced to code or a script, and the governing units are accounted for.
  75 rows: the 10 added, 2 removed and 8 changed are exactly those §11.2 lists.
- **Review 17 B1 / review 18 B1 (P §7).** `rule12`, `feasibility_first`, `domain_D`, the rule 14
  exclusion, A1's `lands` and the disposal name `procedure/P.md`.
- **Review 17 B3 / review 18 B1 (summaries).** `edge_fixed` is sourced to the script that measures
  it and states that script's result (review 17 item 7: 0 edges, 125 with other refusals). `sweep`
  is sourced to `tools/sweep.py`, and `sweep.json` gives n 500, seed 12, 17,000 draws, 113,394 kept
  grid draws and 0 failures, as the row says. `grade4_rank` and `platform_pin` are quoted.
  `float_path` is withdrawn, and the inventory is left whole to `float_bound`'s script. Row `code`
  is split by file.
- **Review 17 B2 / review 18 B2 (the translate search).** `tools/translate.py` and
  `tools/bindings.py` are components. 21 entries name either file: the six Book I entries are rows,
  and fifteen are disposed of with reasons.
- **Note 103.** Round 9 was (b), so round 10 patches (a). Defect and side fixes are two commits,
  and §11 lists which of round 9's fixes were side fixes (17 E3, 18 E3).
- **Editorial items of reviews 17 and 18.** The edge measurement's reach is stated (17 E1).
  `proof_reach`'s texts and "what runs" are carried into §11 (18 E1). "the first and third of these
  three" (18 E4). The reverse direction is named (18 E2), but see B2.

## Blocking

**B1. Two hits on standing search components are neither rows nor disposed of.**

Round 10 adds the hits for its new components. The components it keeps from round 9 also have
hits that no round has entered (item 2):

- **2026-12-01 "Compiled items are posed on their family's stored instances"** (component P §7.18
  rule 12). "A compiled item is posed on its family's stored instances", "seeds past the stored ones
  wrap round them", and "G16 replays the recorded parameter support (§7.18 rule 12)" through
  `atTheta(θ)`, which is "undefined where the draw has no instance at θ".
  - This decides what is played and how the recorded support is replayed. The note's last row on
    that, `served` (round 2), was dropped after round 3.
  - It bears on the rule 14 exclusion ("the stored instances as Θ"). It also bears on §11.1's new
    reason that a θ admitted outside Θ "is played": under this decision only stored instances are
    played.
- **2026-11-26 "Procedure P answers tool review 1 …"** (component `construct.py param_domain and
  cells_from_cuts`). Its F3: `cells_from_cuts` "refuses a cut outside lo < cut <= hi on a range",
  and "a range with no least value, because no cell of it has a least corner to represent it". It
  "broke the 'covering and disjoint by construction' promise of §7.18 rule 12's cell partition".
  That is a constraint on the cells that O1, O1′ and O13 would produce.
- *For a pass:* enter each as a row, or say why it does not bear.

**B2. The reverse direction is placed on the margin readings only. The box's own slacks admit
figures outside a bound by construction, so the edge fix is not "already fixed" under the note's
two-direction definition.**

- §11.1 now classes as a code fault "a computed test that admits a θ the exact predicate leaves
  out". It then says "The box's margin readings are still read on the rounded figure …, so this
  direction is open". Then: "Its fix keeps the declared Θ. Row `edge_fixed` is one, already fixed."
- The box fix made the bounds admit. `productions.py` line 655 passes a stated bound when
  `v_ >= lo - e_`, with `e_ = FLOAT + ` the rounding error. So a figure whose exact measure lies
  below `lo`, by less than `e_` less the actual rounding, passes. Line 340 does the same for the
  domain's 1/5 ratio stop (`r < 0.2 - FLOAT - err`). Line 671 (`param_bounds`) passes a parameter
  up to 1e-9 outside its declared range; `param_bounds` with `BE_over_side` = 0.2 − 5e-10 holds
  (item 3).
- So the fix that row `edge_fixed` records moved the fault from rejecting θ in Θ to admitting
  θ outside it, by up to the slack. That slack is not 0: `FLOAT` "is not itself a derived bound",
  as the decision's residual says. The measurement covers the reject direction only.
- *For a pass:* name the box's slacks (`stated_bounds`, the ratio stop, `param_bounds`) as a source
  of the admit direction beside the margins. Restate `edge_fixed` as having fixed the reject
  direction at the parameter edges and opened the admit direction by the slack, or derive that the
  admitted set is empty or certified. Leave which direction a sound box may err in to the split
  decision or `float_bound`, the two places that already name both directions.

## Editorial

- **E1. Row `code_trace` misstates its source.** It says "pt rounds a given point's coordinates to
  9 places, and a constructed point's to 12". In `tools/trace.py`, `pt` rounds only given points, to
  9 places. `Trace.tool` rounds constructed points to 12 (item 4). Round 9's wording ("`pt` rounds
  givens to 9 places, `tool` rounds constructed points to 12") was right, and §11.2 still says so.
  `solve.py`'s 12-place rounding of a free point (line 200) is in no row; row `code_solve` could
  name it.
- **E2. "A look that finds a wrong template …" is disposed of under "grade 4's files".** Its
  Governs line is "note 15 §7.18 rules 1, 8, 10, 11, 14; CLAUDE.md rule 5", not a grade 4 file. Its
  own reason (it fixes a template, not Θ) may hold. List it on its own, and note that it governs
  rule 14, the source of an exclusion.
- **E3. §11.1's code-fault point now reads out of order.** "Its fix keeps the declared Θ. Row
  `edge_fixed` is one" follows the sentences on the reverse direction, so "Its" and "one" read as
  referring to the admit direction. Put the reject direction's fix and example before the reverse
  direction (and see B2).

## Reviews 17 and 18, every finding

| Finding | Status at round 10 |
|---|---|
| R17 B1 (note 15 §7 sources, `lands`, units) | Resolved; past-exit tests report nothing |
| R17 B2 (no search component for `translate.py`) | Resolved: components added, 6 rows, 15 disposed of; other components' hits: B1 |
| R17 B3 (summary rows; `float_path`) | Resolved |
| R17 E1 ("0 of 168 edges refuse"; reach) | Resolved |
| R17 E2 (row `code`'s source) | Resolved by the split; `code_trace`'s wording: E1 |
| R17 E3 (note 103 R3) | Resolved: round 9's side fixes listed; round 10 in two commits |
| R18 B1 (eleven past-exit refusals; `float_path`; `code`) | Resolved |
| R18 B2 (search not redone for `translate.py`) | Resolved |
| R18 E1 (§10.2 still live) | Resolved: texts carried into §11 |
| R18 E2 (the reverse direction) | Named; placed on the margins only: B2 |
| R18 E3 (note 103 R3) | Resolved |
| R18 E4 ("first and third") | Resolved |
| R18 E5 (exit date) | Resolved: 2026-12-01 |
