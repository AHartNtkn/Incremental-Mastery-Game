# Theory review 21 of note 106: certifying real parameter boxes (round 11, reader A)

- **Reviewer:** thread "Review note 106 round 9 (reviewer A)", now reader A of round 11 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 21, the next after round 10's 19 and 20; reader B works in parallel.
- **Not read:** reader B's review of round 11. None was on main when I started or when I committed.
  I read review 20 (round 10's reader B) to check that its findings are answered.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §12 at `70a5e154`:
  defect commit `ec98bd65` (method (b), rederived from A1), then side commit `70a5e154`. Its draft is
  [`docs/ask-drafts/real-box-certificates-11.json`](../../ask-drafts/real-box-certificates-11.json),
  with its A2 exit record, and its measurements
  [`edges.py`](../../theory/106-measurements/edges.py) and
  [`a2_past_exit.py`](../../theory/106-measurements/a2_past_exit.py). Nothing in the note, the draft,
  `procedure/`, `decisions.md` or Book I changed between `70a5e154` and the commit this review is
  recorded on.
- **Checked against:** `docs/research-asks.md` A1 and A2 (rows are the source's own text; "Enter
  every hit as a constraint row"); CLAUDE.md rules 2, 3, 11, 12 and 14; `procedure/ask.py`; note 103
  (R2, R3); resolution of problem 38 §6; P §7.18 rules 12 and 14; Book I's `DOMAIN.md`,
  `pipeline.json`, `productions.py` (`side_ratio`, the 1/5 stop, `stated_bounds`, `param_bounds`),
  `tools/trace.py`, `tools/solve.py`, `tools/sweep.py`; every `decisions.md` entry that names a search
  component; decisions 2026-11-30 "Book I: the box reads a stated bound …", "Note 91 adopted …",
  2026-12-01 "Compiled items are posed on their family's stored instances"; reviews 19 and 20.
- **Method:** [`106-real-box-certificates-review-21-check.py`](106-real-box-certificates-review-21-check.py)
  (run from the repository root; writes nothing; about 5 s). It re-runs A1 and A2 through ask.py with
  save and stage replaced, runs `a2_past_exit.py` on `-11`, diffs `-11` against `-10`, lists the
  entries that name a search component against the rows and §12.2, and builds a figure that passes
  the box's 1/5 ratio stop while the exact figure that rounds to it lies outside it. I also ran
  `edges.py`: 168 edges; reject 0; other refusals at 125; `param_bounds` holds 5e-10 outside at 168
  of 168; `FLOAT` 1e-9, as §12.2 states.

## Verdict

**Fail.** Blocking B1 and B2; editorial E1 and E2.

## What holds

- **ask.py.** A1 parses. A2 takes its exit on exactly `proof_reach` and `float_bound`, and the steps
  and exit it writes equal the committed ones (date aside). Past the exit, `a2_past_exit.py` reports
  nothing. 80 rows: the 5 added (`posed_instances`, `cells_cuts`, `stated_bounds`, `box_fix`,
  `box_slack`) and 5 changed (`code_solve`, `code_trace`, `edge_fixed`, `float_bound`,
  `grade4_rank`) are those §12 lists.
- **Note 103.** Round 10 was (a), so round 11 rederives (b), and §12.3 item 4 names (a) next and
  says why (20 E2). Defect and side fixes are two commits. The two review 19 editorial items done in
  the defect commit are named, with the reason.
- **Review 19 B1.** Both hits are rows (`posed_instances`, `cells_cuts`), with quotes in their
  entries.
- **Review 19 B2, in part.** The box is stated to err both ways. The fix is said to have moved the
  fault, not to have fixed it in both directions. Which direction a sound box may err in goes to
  the split decision and `float_bound`. `param_bounds`' admit at every edge is measured by the
  note's own script (but see B2 on the stated bounds).
- **Editorial items of reviews 19 and 20.** `code_trace` gives `pt` 9 places and `Trace.tool` 12;
  `code_solve` names the free point's 12 places (19 E1). "A look that finds a wrong template …" is
  disposed of on its own, with rule 14 named (19 E2). §12.1's code-fault point reads in order (19
  E3). `edge_fixed` is sourced to `edges.py`, which runs (20 E1). `grade4_rank` is a model row
  (20 E3).
- **The search's new dispositions.** The 21 entries on `translate.py`/`bindings.py`, the 13 on
  `families.json` and both on `cells_from_cuts`/`param_domain` are each a row or named in §12.2
  (item 2). The anchor and "other stages' choices" groups give reasons that hold for the entries I
  read.

## Blocking

**B1. §12.2 says every entry a component names is a row or is listed. It is not so, and the list
is typed, not computed.**

- §12.2: "Every entry of `decisions.md` a component names is a row, or is listed here with why it
  does not bear." Item 2 finds entries that name a component and are neither:
  - **2026-11-30 "Note 91 adopted: a commit where every legal response is a correct act that
    continues a route is free …"** (component `check.py` translate). It governs "the translate
    selection and check.py's evidence check". It defines a free commit by "every legal response, at
    every θ of the certified Θ". That is the obligation of row `freeness_over_theta`, stated over the
    certified Θ, so it bears. Row `evidence_decision` cites a different entry.
  - **2026-11-26 "Productions declare their port sorts as data (note 69 §5)"** (components
    `productions.py`, `check.py`). It governs "each subject's productions.py ports, SORTS and
    REFINE", and `check.py`'s reproduction of them. Like the port entries §12.2 disposes of, it
    likely reaches m only through `ports_reading`, but it is not listed.
  - **2026-11-26 "game/tools constructors and gates are kernel (subject class)"** (component
    `productions.py`). It is likely not bearing, but it is not listed.
- The per-component counts ("8 of 23 on rule 12; 6 of 10 on `select`; 2 of 7 on `check.py`; …")
  come from no script. Item 2's own match of "names a component" finds 9 on `check.py` and 13 on
  `productions.py`, where the note has 7 and 9, so what "names" means is not stated. §12.2 withdrew
  the typed inventory of the path because "each list was found to say more than its source
  computes". The search is the same kind of artefact, and rounds 9 and 10 each missed hits on it.
- *For a pass:* enter "Note 91 adopted …" as a row, or say why it does not bear, and list the other
  two. Make the search a script among `106-measurements/`: it states what "names a component" means
  and prints each hit against the rows and the dispositions. Source the counts to it.

**B2. Row `box_slack` understates how far the box admits, and its source does not measure the part
it states.**

- The row: "`stated_bounds` and the 1/5 ratio stop widen every bound by `FLOAT` = 1e-9 beyond the
  rounding error, so the box admits a figure outside a bound by up to that slack." §12.1 and §12.2
  repeat "up to `FLOAT`".
- The widening by the error bound itself admits too. The stop refuses only when
  `r < 0.2 - FLOAT - err`, with `err` a bound on |stored − exact|. So a stored figure passes while
  its exact figure lies as far as `FLOAT + 2·err` below the bound. The error-bound term is the
  larger part.
- Item 3 builds one. The stored triangle (0,0), (0.100020829,0), (0,0.49) has ratio
  0.199999995847 and `err` 3.39e-9, and it passes the stop. An exact figure, each coordinate within
  4.9e-10 of it and rounding to it, has ratio 0.199999993695. That is 6.3e-9 below 1/5, six times
  `FLOAT`. `stated_bounds` (line 655, `v_ >= lo - e_` with `e_ = FLOAT + ` the error) admits the
  same way.
- `edges.py` part 2 measures only `param_bounds` and prints `FLOAT`. It calls no stated bound and no
  ratio stop, so the row's claim about them is not computed by its source. That is the defect §12.2
  withdrew `float_path` for.
- *For a pass:*
  - state the admit extent as `FLOAT` plus up to twice the bound's error term (and `param_bounds`'
    1e-9);
  - measure it for the stop and the stated bounds in `edges.py`, or limit the row to what
    `edges.py` computes;
  - carry the corrected extent into §12.1, §12.2 and `float_bound`'s pending text.

## Editorial

- **E1. "Such a θ can be drawn, stored and played (row `posed_instances`)" (§12.1).** Book I has no
  instances stage. Its stages are sample, trace, split-anchor, check, types, sweep, translate,
  interfaces and dag (item 4). Its stored instances are the bank problems. `sweep.draw` draws
  uniformly within each declared range, so a θ outside a parameter range, the case `edges.py`
  measures, is never drawn. A θ the stated bounds or the stop wrongly admit can be drawn, and it is
  played only once an instances stage stores it. Say "can be drawn and, once an instances stage
  stores it, played", or source the claim to a stage that stores drawn θ.
- **E2. "the eight game-constants and coin entries" (§12.2).** The eight rule 12 hits it stands for
  include "Problem 49 answered: …" and "The game constants review declares its question" (item 2).
  Name the eight, since a disposal by group cannot be checked against the hits.

## Reviews 19 and 20, every finding

| Finding | Status at round 11 |
|---|---|
| R19 B1 (two hits unentered) | Resolved: rows `posed_instances`, `cells_cuts`. Other hits not accounted for: B1 |
| R19 B2 (the box's slacks admit; the fix moved the fault) | Named, and the fix stated as moving it. Its extent is understated: B2 |
| R19 E1 (`code_trace`) | Resolved |
| R19 E2 (the "A look …" disposition) | Resolved |
| R19 E3 (order of the code-fault point) | Resolved |
| R20 E1 (`edge_fixed`'s source did not run) | Resolved: `edges.py` |
| R20 E2 (next method) | Resolved |
| R20 E3 (`grade4_rank`'s kind) | Resolved: a model row |
