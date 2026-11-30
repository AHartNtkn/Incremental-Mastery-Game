# Theory review 13 of note 106: certifying real parameter boxes (round 7, reader A)

- **Reviewer:** thread "Review note 106 round 7 (reviewer A)", reader A of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 13 as assigned; reader B works in parallel.
- **Not read:** reader B's review of round 7. None was on main when I started or when I committed.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `da61025`:
  defect commit `5c5c195` (method (b), rederived from A1), then side commit `da61025` (§9's
  heading). The brief named the defect commit `1fd8c353`; no such object exists, and `5c5c195` is
  the only round 7 defect commit on main. Its draft is
  [`docs/ask-drafts/real-box-certificates-7.json`](../../ask-drafts/real-box-certificates-7.json),
  with its A2 exit record.
- **Checked against:**
  - `docs/research-asks.md` A1 and A2 (the recorded search, "Enter every hit as a constraint row",
    the exit) and "How to settle"; CLAUDE.md rules 2, 4, 5, 11, 12 and 14; `procedure/ask.py` and
    `procedure/decide.py` on main;
  - notes 103 (R2, R3), 107, 96; note 105 (R3, R7, R8, the A2 exit, brief 5); notes 111 ("What
    runs") and 109; note 56 §1, §3 and P20; note 61 F1–F4; note 15 §7.18 rules 11, 12 and 14;
    resolution of problem 38 §6, including "Restriction of Θ";
  - decisions 2026-11-26 "Grade 4 certificates: what the checks implement", "Book I's step builder
    and menu search after trace review 4", "Book I's step builder after trace review 6", "Book I:
    trace review 11 applied", "Book I: trace review 14's box findings applied as input to
    translate's certification", the 11-26 rounding decisions; 2026-11-30 "Book I record stage …";
  - grade 4's `TRANSLATE.md` ("By proof"), `certify.py` (LIMIT, LARGER), `prove.py`; Book I's
    `productions.py`, `tools/solve.py`, `tools/trace.py`, `tools/sweep.py`, `tools/record.py`,
    `sweep.json`, `domain/families.json`; `procedure/construct.py` (`select`), `procedure/check.py`;
  - reviews 11 (`e7e0a8c`) and 12 (`bf1da8a`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-13-check.py`](106-real-box-certificates-review-13-check.py)
  (run from the repository root; writes nothing; about 5 s) re-runs A1 and A2 through ask.py on
  main with save and stage replaced in memory, diffs the draft against round 6's, counts the library
  calls and the tests' slacks, runs Book I's solver and box on 400 draws at a declared edge of Θ
  with and without the solvers' 9-place rounding, and reproduces every figure below.
  `ask.py next real-box-certificates-7` reports the A2 exit (status 0).

## Verdict

**Fail.** Blocking B1–B2; editorial E1–E5.

## What holds

- **ask.py.** A1 parses. A2 takes its exit on exactly `proof_reach` and `float_bound`. The steps
  and exit it writes equal the committed ones (date aside). The draft has 50 rows: round 7 adds 14,
  removes none and changes only `proof_reach` and `float_bound`, as §10.2 says. All 38 quoted rows
  with a source lie in it (check items 1, 2).
- **Notes 103 and 105.** Round 6 patched, so round 7 rederives (R2) and says so. Defect and side
  fixes are in separate commits (R3). The draft is saved with its A2 artefact (R7), and the status
  line and index row say round 7.
- **`proof_reach`.** The texts are quoted whole where they bear. Rule 12's computed-values clause,
  with "a certificate's parameter set", is quoted, and the note draws the right consequence: under
  either reading a proof never types Θ or Θ′. Grade 4's `TRANSLATE.md` "By proof", resolution 38
  §6's "For finite Θ enumerate it" and the grade 4 certificates decision are quoted. The third
  reading (§6 alone: any obligation, given a checked proof) is ruled out soundly. Rows `computed`,
  `workflow_decision` and `impossible` keep a check only where no function decides, and both (P)
  and (F) are narrower than that third reading. The conflict sits inside adopted texts (note 56 §3
  against P20), so step 2 and a `decide.py` entry are the right route. The amendments are listed
  where the conflict lives, and both rules 14 are named (review 11 E4).
- **No source bounds the library error.** I searched the repository for libm, glibc, ulp,
  "correctly rounded" and IEEE. The only hits are this draft, review 11, a Julia CI decision about
  `libopenlibm.so` that states no accuracy, and two unrelated correct-rounding notes (Decimal in
  note 49's bounds, a game-constants review). No decision, note or cited document bounds the error
  of `asin`, `acos`, `atan2`, `sin`, `cos`, `tan` or `hypot`. Outside the project, CPython's `math`
  documentation promises no accuracy for these functions. glibc's manual tables are, to my reading,
  errors its test suite has observed, not proven bounds. So the libm part of `float_bound` is
  correctly pending. B1 is about the claim that it is all that remains.
- **Review 11 B1 is resolved as posed.** `float_bound` now bears on O1, O1′ and O13. O0's standing
  paragraph agrees with it ("turns on `float_bound` for all three"). Review 2's 1-ulp widening is
  named as an assumption.
- **Rows added for review 11 B3 and review 12 B1.** `exact_checked`, `same_place`, `record_stage`
  and `sweep_input` are rows, and `float_bound` says what they leave. The sweep figures match
  `sweep.json` (n 500, seed 12, 17,000 sweep draws, 113,394 kept grid draws, 0 failures each).
- **The split and its rows (review 12 E5).** §10.1 says why removing component 2 leaves the
  comparison unchanged (row `rule12` counts whole-Θ certification, and Θ′ is a different declared
  scope). It names the rows that serve the split decision. It also requires the landing to record
  refuted cells apart from undecided ones. "Mandatory" goes by step 3 (review 11 E3).
- **O0 and what runs (note 111).** O0 runs, fails no constraint row and is not called derived
  while A2 is open. Nothing in note 109 §2 binds.

## Blocking

**B1. The reduction of `float_bound` to "a bound on the library calls" leaves out an error the
code adds by design, which exceeds a test's slack on declared parameters. So "what remains" is
misstated, and so is the remainder's scope.**

- §10.2: "for O1, O1′ and O13 alike, each test is certified by a forward error bound below its
  slack", and "What remains: an error bound for the library calls". Row `float_bound` says the same.
  On the true side, the claim is that "the float test agrees when the computed value's error is
  below the slack".
- **The 9-place rounding.** Book I's solvers place every given point through `trace.pt`, which
  stores `[round(x, 9), round(y, 9)]` (check item 3). Row `code` states this ("coordinates rounded
  to 9 places"), but the derivation never uses it (item 5). Rounding to 9 decimal places is up to
  5e-10 per coordinate. That is a forward error orders of magnitude above any ulp, and the stated
  bounds test against a slack of 1e-9. No libm bound can bring that error below the slack.
- **Measured at a declared edge of Θ.** Family `square_secant_exceeds_diagonal` declares
  `BE_over_side` real in [0.2, 0.8] and a stated bound BE/AB in [0.2, 5]. On every declared θ the
  exact BE/AB equals `BE_over_side`, so the exact bound holds on all of Θ. I took 400 draws at
  `BE_over_side` = 0.2, with side and turn drawn.
  - With the rounding, 63 of the 400 are left out by the box ("BE/AB is …, outside [0.2, 5]").
  - With `solve.pt` unrounded and nothing else changed, all 400 pass (item 6).
  - The least computed BE/AB − 0.2 is −4.5e-9, against a slack of 1e-9.
  - So the code rejects declared parameters. That is a refuted cell (resolution 38 §6's P(θ)
    fails on "geometric bounds"), whatever certificate form lands. It comes from a rounding that no
    row bounds and the derivation leaves out, not from libm.
  - Nine families state ratio bounds (15 bounds) with this slack.
- **The library calls are undercounted.** The certified object includes the solvers: row `code` has
  "the box applied inside the solver", and `rot` places every figure. The solvers call `cos` 25
  times, `sin` 25, `tan` 2, `atan2` 1 and `hypot` 4. Row `libm` and `float_bound` list only
  `productions.py`'s calls, and they omit `cos` and `tan` (item 3).
- **The slack list is incomplete.** §10.2 says the slacks are EPS scaled, 1e-9 at bounds and 1e-6
  at the margin's edge. `productions.py` also tests:
  - against 1e-6 at seven other sites (lines 573, 1357, 2762, 3391, 3454, 3458, 3469);
  - against 1e-15 (504) and 1e-7 (701);
  - against EPS unscaled at twelve sites (65, 1163, 1168, 1173, 1202, 1523, 2045–2046, 2604, 2645,
    2795, 2853);
  - with no slack at all in sign tests (399, 573, 812, 825, 2494, 2904, 3413–3414; item 4).

  The forward-error argument needs a slack or a gap at each one.
- **The margin premise is asserted, not derived.** "So inside the box, each exact relation that a
  test reads either holds exactly … or fails by at least the margin" rests on:
  - F4, which snaps declared relations;
  - the box, which measures the margin on computed values, for declared collapses and the item's
    readings only;
  - F3, which covers a method's free choices only.

  Points constructed by the solution are not covered by any of these. Line 701 is an example: it
  tests whether a constructed point is "the same" as another at 1e-7. The trace review 14
  decision records a grid failure the box did not exclude ("a two-point reading"). Review 12 B1
  named this exact risk ("some test may read a relation the margin does not cover"). Round 7
  states the premise without showing it.
- *For a pass:* redo the reduction over the certified object as it runs, from θ through the solver
  (`rot`, `pt`'s rounding) to each test.
  - Count every library call on that path.
  - List every test with its slack or the gap that replaces it.
  - Say which tests the margin premise covers, with its source, and what happens at the others
    (undecided cells, or a refuted cell where the code itself rejects a declared θ, as above).
  - Then restate `float_bound`'s remainder. At least two items have no source: the library bound,
    and how the 9-place rounding at Θ's edges is either bounded below each slack or recorded as a
    refuted cell. The second is a defect of the code's box, measured here, and its home must be
    named (the productions and solvers, under the trace review decisions that govern them). It is
    not the certificate form's concern.

**B2. The refuted-cell route sends every refuted cell to re-selection. But re-selection is joint,
and a refutation in the box does not depend on the realization, so the route's stated outcome
cannot occur. Its §6 source is also quoted without its condition.**

- §10.1: "the candidate realization is infeasible, and the joint selection is rerun without it.
  The family is left uncertified only when no feasible realization remains." Coverage is to land
  in `construct.select` as a feasibility criterion.
- `construct.select` chooses one joint tuple for all families. When no tuple is feasible, it
  raises "no recorded joint candidate is feasible" and the translate stage stops for the whole
  subject (item 7). A refuted cell that comes from the solver or the box (B1's edge case: the box
  runs in the solver, before any mode or template) is present in every candidate. Under the
  criterion as named, one such cell in one family makes every joint candidate infeasible. Selection
  then refuses Book I as a whole, and does not leave that one family uncertified. Nothing in the
  route takes a family out of the joint tuple, or separates a refutation that depends on the
  realization from one that does not.
- Row `another_realization` quotes §6's "Record it and seek another realization." The sentence
  before it in §6 is "If Θ is mandatory, any omitted parameter is a coverage failure" (item 7). For
  a Θ that is not mandatory, §6's "Restriction of Θ" says to "keep the passing cells" for a fixed
  template. Θ′ is then that template's largest support, each common assignment is evaluated
  separately, and the retained family is tested jointly. So the order "re-select first, then ask
  'mandatory' only when none remains" does not follow from §6. It can rest on rule 11 alone, if
  "parameter coverage (rule 12)" is read as coverage of the declared Θ until a Θ′ is declared. The
  note should make that argument and quote §6 whole, or put "mandatory" before the re-selection.
- *For a pass:*
  - Split refuted cells by whether they depend on the realization.
  - One that does not (the solver, the box, the productions) is a defect in those inputs. It has
    its own home (the stage and decisions that govern the box), not `construct.select`.
  - For one that does, say how the joint selection treats a family that no candidate covers. Does
    it drop the family from the tuple and leave it outstanding, and under which rule? Or does it
    refuse the subject?
  - Quote §6's antecedent, and derive the order of re-selection and "mandatory" from the texts.

## Editorial

- **E1. Row `libm` miscounts `asin`.** It says 4; `productions.py` has 2 (item 3; review 11 counted
  2). §10.2 repeats the 4.
- **E2. Book I's bound has no precedent to copy.** §10.3 item 1 says it is "sourced the way grade
  4's `TRANSLATE.md` sources LIMIT". `TRANSLATE.md` only states the 2,000,000. `certify.py` types
  it, and its `LARGER` table enumerates six families past it, up to 300,000,000 choice paths (item
  8). So LIMIT is a run setting, not a measured feasibility bound. Name the measurement Book I's
  bound needs without that precedent. Add to `proof_reach`'s (F) side that grade 4's own bound is
  unsourced and is exceeded by enumeration, which bears on whether P20 is a case of (F) at all.
- **E3. The search names `construct.py`'s `param_domain` and `cells_from_cuts` only.** `select` now
  lands with component 1 (row `select_code`, §10.1). Add it to the recorded search's components.
- **E4. "§6 says 'Record it and seek another realization'"** in §10.1 reads as unconditional. Quote
  the antecedent wherever it is cited (B2).
- **E5. The sweep's 0 failures count no draw the box leaves out.** `sweep.run` returns "out" for an
  `OutsideBox`, and B1's edge rejections are of that kind. Row `sweep` should say that left-out
  draws of declared θ are not failures there, so the sweep cannot show coverage of Θ's edges.

## Reviews 11 and 12, every finding

| Finding | Status at round 7 |
|---|---|
| R11 B1 (`float_bound` scope; library calls; §9.3 self-contradiction) | Resolved as posed: scope widened to O1, O1′, O13; libm named; O0's paragraph agrees. The new reduction is incomplete: B1 |
| R11 B2 (interim for a refuted cell; rule 11; `construct.select`; the record) | Interim restated from rules 11, 12 and 14; coverage criterion and refuted/undecided record land with component 1. The joint selection and §6's condition: B2 |
| R11 B3 ("tolerance" hits) | Resolved: `same_place`, `exact_checked` are rows |
| R11 E1 (rule 12's clause; grade 4 decision) | Resolved |
| R11 E2 ("would stand") | Resolved: "admitted, not excluded"; nothing for Book I until its bound |
| R11 E3 ("mandatory" is step 3) | Resolved |
| R11 E4 (which rule 14) | Resolved: both named |
| R11 E5 (row count) | Resolved: 14 added, 50 rows, matches |
| R12 B1 (four decision hits; derive `float_bound`) | Hits entered as rows; derivation attempted. It omits the 9-place rounding, the solvers' calls and most slacks: B1 |
| R12 E1 (row `obligations`; grade 4 "By proof") | Resolved: third reading ruled out; "By proof" quoted. Its LIMIT as precedent: E2 |
| R12 E2 ("would stand") | Resolved |
| R12 E3 (counts; §9 heading) | Resolved (side commit `da61025`) |
| R12 E4 (route of Book I's bound) | Route named; its precedent does not hold: E2 |
| R12 E5 (why the split leaves the comparison; rows; record) | Resolved |
| R12 E6 (the sweep as a row) | Resolved: rows `sweep_input`, `sweep`. What it counts: E5 |
