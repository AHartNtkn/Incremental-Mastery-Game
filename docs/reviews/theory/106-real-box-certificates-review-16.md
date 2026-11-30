# Theory review 16 of note 106: certifying real parameter boxes (round 8, reader B)

- **Reviewer:** thread "Review note 106 round 8 (reviewer B)", reader B of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 16 as assigned; reader A works in parallel.
- **Not read:** reader A's review of round 8. None was on main when I started or when I committed.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `f7269f92`:
  defect commit `b2c29eb3` (method (a), patching round 7), then side commit `f7269f92`. Its draft is
  [`docs/ask-drafts/real-box-certificates-8.json`](../../ask-drafts/real-box-certificates-8.json),
  with its A2 exit record.
- **Checked against:**
  - `docs/research-asks.md` A1 and A2 (the recorded search, "Enter every hit as a constraint row",
    the exit) and "How to settle"; CLAUDE.md rules 2, 4, 5, 11, 12 and 14; `procedure/ask.py`;
  - notes 103 (R2, R3), 107 (R1), 96; note 105 (R3, R7, R8, the A2 exit); notes 111 and 109;
    note 56 §1, §3; note 61 F1 and F4; note 91 §5; note 15 §7.18 rules 11, 12 and 14; resolution
    of problem 38 §6, including "Restriction of Θ";
  - decisions 2026-11-26 "Grade 4 certificates: what the checks implement", "Book I's step builder
    and menu search after trace review 4", "… after trace review 6", "Book I: trace review 14's box
    findings applied as input to translate's certification", "Book I: every reading is held to the
    margin (notes 62, 63)", "Joint selection: feasibility on the declared law, and the fewest
    carriers last"; 2026-11-30 "Book I record stage …", "Evidence is taken over required commits;
    free commits are listed beside it (note 91 rule 1 in procedure-p)"; the 11-26 rounding
    decisions;
  - grade 4's `TRANSLATE.md` and `certify.py` (LIMIT, LARGER); Book I's `DOMAIN.md`,
    `productions.py`, `tools/solve.py`, `tools/trace.py`, `tools/translate.py`, `tools/sweep.py`,
    `sweep.json`, `pipeline.json`; `procedure/owners.json` (`book1-tools`, `book1-translate`);
  - reviews 13 (`6bf9edf`) and 14 (`06b1a1c`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-16-check.py`](106-real-box-certificates-review-16-check.py)
  (run from the repository root; writes nothing; about 45 s, or `--quick` without item 6) re-runs A1
  and A2 through ask.py with save and stage replaced in memory, diffs the draft against round 7's,
  counts the calls and tolerance lines by grep in the four files on the path, re-runs the A2 search
  on the new component, and runs Book I's solver and box at every declared parameter edge with and
  without `trace.pt`'s rounding. `ask.py next real-box-certificates-8` reports the A2 exit
  (status 0).

## Verdict

**Fail.** Blocking B1–B3; editorial E1–E4.

## What holds

- **ask.py.** A1 parses and is unchanged from round 7. A2 takes its exit on exactly `proof_reach`
  and `float_bound`; the steps and exit it writes equal the committed ones (date aside). 60 rows:
  10 added (the seven "margin" hits, `edge_rounding`, `decimal_precedent`, `refused_family`), none
  removed, 8 changed, as §10.2 says. All 46 quoted rows with a source lie in their sources.
- **Note 103.** Round 7 rederived, so round 8 patches (R2), and §10.3 item 4 names method (b) next.
  Defect and side fixes are two commits (R3); the side commit holds only quotes, kinds, counts and
  the search component.
- **The one-bound reduction is withdrawn**, and the margin premise with it. §10.2 now says that the
  margin decisions separate only readings logged through `_read` and declared relations, and names
  the tests outside them (`same_place`, a circle's `_on`, the 1e-15 parallel test, the 1e-6 area
  and placement tests) as having no sourced false-side separation. Margin clearance is stated as a
  cell obligation (row `every_reading`), as review 14 B2 asked.
- **What the inventory does list is right.** In `productions.py`: `hypot` 11, `atan2` 5, `asin` 2,
  `acos` 2, `sin` 1, float `**` 9; in `solve.py`: `cos` 25, `sin` 25, `tan` 2, `atan2` 1, `hypot` 4,
  `dist` 12, `sqrt` 2, `**` 8; in `trace.py`: `atan2` 1, `**` 2. The productions' slack classes
  (EPS scaled at 2 sites and unscaled at 14, 1e-7 at 1, 1e-9 at 9 lines, 1e-6 at 8, 1e-15 at 1)
  match the code line by line. `pow` behind every float `**` is named.
- **The seven "margin" hits** on `productions.py` are all rows now (check item 4), with quotes found
  in their sources.
- **§6's condition is quoted**, and the order of re-selection and restriction is no longer asserted:
  "mandatory" decides it, by step 3, in the split decision. The joint-selection question (drop the
  family or refuse the subject) is posed as open, with row `refused_family` as the nearest precedent
  and its limit stated.
- **`proof_reach`** is as round 7 left it, which reviews 13 and 14 found sound, with the side
  commit's fixes: grade 4's LIMIT is a run setting with no precedent for Book I's bound (row
  `grade4_limit`, verified against `certify.py`: LARGER enumerates six families up to 300,000,000),
  and the third reading is excluded under both senses.
- **The edge measurement reproduces** (item 6): the box refuses declared θ at an edge with the
  9-place rounding and passes it without.

## Blocking

**B1. The inventory is not complete. It leaves out a stage on the certified path, and on the path
it does describe it leaves out calls, roundings and tests. So `float_bound`'s domain and landing
(§10.3 item 2: "§10.2's inventory as its domain", "lands in `productions.py` and the solvers") are
misstated.**

- *The translate stage is on the path.* Resolution 38 §6's P(θ) is "representable inputs and
  required outputs, geometric bounds, rounding/readability, one-drag limits, evidence, valid layout
  and complete replay at θ", and item 3 asks to "bound or compute costs and evidence over the
  entire cell". Note 91 §5 rule 5: "Freeness is certified over Θ by the record stage, not only at
  the bank's instance". This note's own round 3 says the evaluation "has to bound the evidence
  counts m and a over rotation". Those counts are computed by `tools/translate.py` in floats (check
  item 3):
  - `places` samples circles and lines with `math.pi`, `cos`, `sin` and `dist`, truncates the
    count by `int(reach / step)` and `int(2 * math.pi * r / step)`, and deduplicates places by
    `round(…, 9)`: a float identity test with no slack;
  - `gives` counts a production's result as the step's when every coordinate is within 1e-6, and
    `on_object` uses 1e-7 scaled and 1e-6; there are 9 tolerance lines in all, with `sqrt` 3 and
    `dist` 12.

  m and a decide e = 1 − a/m, rule 8's feasibility and note 91's freeness. None of this is in row
  `libm`, §10.2 or §10.3 item 2.
- *On the path described* (θ → `rot` → `trace.pt` → the productions and the box):
  - `math.radians` 23 times in `solve.py` (every angle parameter enters through it), `math.degrees`
    7 times and `math.radians` once in `productions.py`, and `math.pi` in `solve.py` and
    `trace.py`. These are neither the IEEE operations §10.2 calls correctly rounded nor listed.
  - `productions.snap_move` fits the snap by complex arithmetic: complex `abs`, product and
    quotient. CPython's complex quotient is not one correctly rounded operation. It is not listed.
  - Every constructed point is stored as `round(at, 12)` by `trace.Trace.tool`, and the free point
    by `round(x, 12)` at `solve.py` line 200. §10.2 names only the 9-place rounding of the givens.
- *The tests are counted, not listed.* "Some 51 lines" and "at least 8 more" sign tests are not an
  inventory a construction can take as its domain. `productions.py` has 33 tolerance lines, not 34
  (line 699 is a comment), so 50 in the three files. Sign tests in `solve.py` and `translate.py`,
  and decisions taken by ordering floats (for example `sorted` by angle at `productions.py` line
  593, and `min(…, key=dist)` in `translate.py`), are not counted at all.
- *Why it blocks.* The coordinator's brief and the commit claim "every library call" and "51
  tolerance lines with their slacks". Review 13 B1 asked for every call and every test on the path
  from θ. A construction that starts from this domain would land in the wrong files and miss the
  evidence obligation.
- *For a pass:* fix the certified path as every computation a §6 obligation reads from θ (solver,
  trace, productions, box, translate's evidence and places). Inventory every call, rounding,
  tolerance, sign and order test on it, by file and line or as a reproducible grep. Name
  `translate.py` in `float_bound`'s landing. Or narrow the scope explicitly and name what is left
  out as part of the remainder.

**B2. The search's new component, `construct.py select`, hits two decisions that are neither rows
nor disposed of (research-asks A2: "Enter every hit as a constraint row").**

- Check item 4:
  - 2026-11-26 "Joint selection: feasibility on the declared law, and the fewest carriers last"
    (term "feasib"). It fixes what makes a candidate infeasible in `joint_best`/`select`: rule 8 on
    `e_declared`. That is what §10.1's third open point (how the joint selection treats a family no
    candidate covers) has to extend.
  - 2026-11-30 "Evidence is taken over required commits; free commits are listed beside it (note 91
    rule 1 in procedure-p)" (terms "certif", "Θ", "feasib"). It puts note 91 §5 in force and names
    rule 5, "certification over Θ by the record stage", as belonging to the record tool. That is an
    obligation of the certificate this decision chooses, and it bears on B1.
- The draft cites note 91 nowhere.
- *For a pass:* enter each as a row, or say why it does not bear.

**B3. The split decision's scope is narrowed by a ruling no text makes, and the home given to the
edge defect contradicts the decision that is already a row.**

- *§10.1 settles what it lists as open.* It says the split decision's A1 "starts from" whether a
  refutation depends on the realization. The same bullet then settles the independent case: "It is
  a defect in those inputs. It is fixed at their stage (Book I's trace stage …), not by selection."
  - For the box this can be argued: DOMAIN.md makes the declared box part of Θ, so the box refusing
    a θ in Θ is a numeric fault. The note does not make that argument.
  - For "the solver … or the productions" it does not follow. §6's P(θ) lists "complete replay at
    θ" and "geometric bounds", which hold or fail whatever the realization. §6's own route for a θ
    where P fails is restriction ("keep the passing cells"; "A release on Θ′ is a different
    declared scope") or, if Θ is mandatory, a coverage failure.
  - Whether a method that fails at a declared θ is fixed in the method or by narrowing Θ is the
    restriction and "mandatory" question this note hands to the split decision. Ruling it "fixed at
    their stage" takes that case out of the split decision without a source (CLAUDE.md rule 2:
    unsettled means research).
- *The home contradicts row `sweep_input`'s source.* Decision 2026-11-26 "Book I: trace review 14's
  box findings applied as input to translate's certification" says: "Trace review 14's findings
  concern the box and its grids, which the decision 'A review answers its declared question; other
  findings are handed on to their stage' hands on to the translate stage's certification of the
  parameter ranges". §10.2 sends a box finding (`edge_rounding`) to "Book I's trace stage
  (book1-tools)". The note does not reconcile the two.
- *The cited rule does not govern the fix.* §10.2 says row `numeric_guard` "would set" the box's
  slack. That decision's tolerance is the one in `trace.numeric`
  (`1e-6 + 100 · Σ rounding_error`) on a fact's check. The box's stated-bound slack is the separate
  1e-9 in `productions.stated_bounds` and `param_bounds`, which no decision ties to the rounding
  bound.
- *For a pass:*
  - leave the realization-independent case open in the split decision's A1, or derive from DOMAIN.md
    and §6 which refutations are code faults (a computed test rejecting a θ the exact predicate
    admits) and which are §6's P(θ) failing (restriction or mandatory);
  - give the edge defect a home consistent with the trace review 14 decision, or say why that
    decision does not reach it;
  - name the rule that would set the box's slack, or list it as pending.

## Editorial

- **E1. Row `libm`'s `hypot` bound is not in its source.** The row is sourced to `productions.py`,
  which says nothing of `hypot`'s accuracy or the interpreter. No file the setup reads pins Python
  3.10 or later (check item 2): `env-setup.sh`, README and CLAUDE.md name no version. The 1-ulp
  bound holds for whatever interpreter runs, which nothing fixes. Enter CPython's documentation as
  its own row with the interpreter as an input, or keep `hypot` in the remainder under "a pinned
  platform library".
- **E2. "§6 reads, whole:"** introduces the last three sentences of "Restriction of Θ", not §6.
  Write "§6's 'Restriction of Θ' ends:" or similar.
- **E3. Counts.** `productions.py` has 33 tolerance lines (line 699 is a comment), so the three
  files have 50, not 51 (B1 asks for a list anyway).
- **E4. Row `edge_rounding` measures one edge.** At every declared parameter edge (168, 40 draws
  each; item 6), the rounding refuses declared θ that pass without it at four edges in two
  families: `square_secant_exceeds_diagonal` `BE_over_side` at both ends (6 and 11 of 40), and
  `isosceles_perpendiculars_sum` `AD_over_AB` at both ends (4 and 5 of 40). Record the extent the
  fix must cover. "Nine families state ratio bounds with this slack" is the exposure; two are
  measured to fail.

## Reviews 13 and 14, every finding

| Finding | Status at round 8 |
|---|---|
| R13 B1 (reduction misses the rounding, the solvers' calls, the slacks; margin premise asserted) | Reduction and premise withdrawn; 9-place rounding, solver calls and the productions' slacks are listed and verified. Translate's evidence, radians/degrees/pi, complex arithmetic and 12-place roundings are missing, and tests are counted, not listed: B1. The edge defect's home: B3 |
| R13 B2 (re-selection is joint; split refuted cells by dependence; §6's antecedent) | Order withdrawn to the split decision; antecedent quoted. The independent case is settled rather than left open: B3 |
| R13 E1 (`asin` 4) | Resolved: 2 |
| R13 E2 (LIMIT not a precedent) | Resolved (row `grade4_limit`, §10.3 item 1) |
| R13 E3 (search component `select`) | Resolved; its hits are not entered: B2 |
| R13 E4 (antecedent wherever cited) | Resolved; "whole" wording: E2 |
| R13 E5 (sweep's "out" draws) | Resolved (row `sweep`) |
| R14 B1 (premise unshown; hypot sourced; pow missing; counts) | Premise withdrawn and the unreached tests named; `pow` added; counts corrected. Hypot's bound rests on an unpinned interpreter: E1. Inventory: B1 |
| R14 B2 (seven "margin" hits; margin clearance a cell obligation) | Resolved: seven rows; `every_reading` makes it a cell obligation |
| R14 B3 (§6's condition; order of re-selection) | Resolved: condition quoted, order moved to the split decision's A1 |
| R14 E1 (quotes cut mid-phrase) | Resolved |
| R14 E2 (the gap's length) | Moot: the margin-gap derivation is withdrawn |
| R14 E3 (third reading under both senses) | Resolved |
| R14 E4 (Decimal precedent) | Resolved: row `decimal_precedent`, named in §10.2 |
| R14 E5 (`platform_pin` kind) | Resolved: a model row |
