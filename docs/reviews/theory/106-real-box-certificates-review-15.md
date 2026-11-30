# Theory review 15 of note 106: certifying real parameter boxes (round 8, reader A)

- **Reviewer:** thread "Review note 106 round 8 (reviewer A)", reader A of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 15 as assigned; reader B works in parallel.
- **Not read:** reader B's review of round 8. None was on main when I started or when I committed.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `f7269f92`:
  defect commit `b2c29eb3` (method (a), patching round 7), then side commit `f7269f92`. Its draft is
  [`docs/ask-drafts/real-box-certificates-8.json`](../../ask-drafts/real-box-certificates-8.json),
  with its A2 exit record. Nothing in the note, the draft, Book I's code, `procedure/` or
  `decisions.md` changed between `f7269f92` and the commit this review is recorded on.
- **Checked against:**
  - `docs/research-asks.md` A1 and A2 (the recorded search, "Enter every hit as a constraint row",
    the exit) and "How to settle"; CLAUDE.md rules 2, 4, 5, 11, 12 and 14; `procedure/ask.py`;
  - notes 103 (R2, R3), 107, 96; note 105 (R3, R7, R8, the A2 exit); notes 111 and 109; note 56 §1,
    §3, P20; note 61 F1–F4; note 83 ("Left to the translate stage"); note 15 §7.18 rules 11, 12, 14;
    resolution of problem 38: its Result line and §6, including "Restriction of Θ";
  - decisions 2026-11-26 "Grade 4 certificates: what the checks implement", "Book I's step builder
    and menu search after trace review 4", "… after trace review 6", "… after trace review 7",
    "Book I: every reading is held to the margin (notes 62, 63)", trace reviews 8, 9, 10, 11, 13 and
    14 applied, "A review answers its declared question; other findings are handed on to their
    stage"; 2026-11-27 "… read at half the bend"; 2026-11-30 "Book I record stage …", "A family
    refused under rule 7(d) is a reported obstruction", "Evidence is taken over required commits …
    (note 91 rule 1 in procedure-p)";
  - Book I's `productions.py`, `tools/solve.py`, `tools/trace.py`, `tools/sweep.py`,
    `domain/families.json`, `DOMAIN.md`; grade 4's `certify.py` and `TRANSLATE.md`;
    `procedure/construct.py` (`select`), `procedure/owners.json`;
  - reviews 13 (`6bf9edf`) and 14 (`06b1a1c`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-15-check.py`](106-real-box-certificates-review-15-check.py)
  (run from the repository root; writes nothing; about 2 s) re-runs A1 and A2 through ask.py with
  save and stage replaced in memory, diffs draft `-8` against `-7`, greps the three files on the
  path from θ to the tests for every library call, tolerance and float-keyed comparison, and checks
  each quotation below in its source. I also ran `ask.py next real-box-certificates-8` (A2 exit,
  status 0) and review 13's item 6 against draft `-8`: the edge measurement still gives 63 of 400
  left out with the 9-place rounding, 0 without, least BE/AB − 0.2 = −4.48e-9.

## Verdict

**Fail.** Blocking B1–B3; editorial E1–E7.

## What holds

- **ask.py.** A1 parses and is unchanged from `-7`. A2 takes its exit on exactly `proof_reach` and
  `float_bound`. The steps and exit it writes equal the committed ones (date aside). 60 rows: 10
  added, none removed, and the changed rows are exactly the eight §10.2 lists (`float_bound`
  included). All 46 quoted sourced rows lie in their sources.
- **Note 103.** Round 7 was rederived (b), so round 8 patches (a) and says so; §10.3 item 4 names
  (b) next. Defect and side fixes are in separate commits (R3). The status line and index row say
  round 8 and draft `-8`.
- **The one-bound reduction is withdrawn**, as claimed, and `float_bound` is restated as a method
  question over the whole path with a pending source. "Margin clearance is a cell obligation" is
  stated from row `every_reading`, and the tests outside `_read` (`same_place`, `_on` for a circle,
  the 1e-15 meet, the 1e-6 area and placement tests) are named as having no sourced false-side
  separation (review 14 B1, B2's second half).
- **The seven "margin" hits are rows.** A search of `decisions.md` for entries that contain both
  "margin" and "productions" finds exactly the seven review 14 B2 listed, and each is a row
  (`margin_tr7` to `margin_tr13`, `every_reading`, `half_bend`); `principles.md` has none.
- **Counts that hold.** `productions.py`: `hypot` 11, `atan2` 5, `asin` 2, `acos` 2, `sin` 1, float
  `**` 9 (lines 230, 247, 858, 2817, 2840). `solve.py`: `cos` 25, `sin` 25, `tan` 2, `atan2` 1,
  `hypot` 4, `dist` 12, `sqrt` 2, `**` 8. `trace.py`: `atan2` 1, `**` 2. The productions' slacks:
  EPS scaled 2 (316, 1064), unscaled 14 occurrences, 1e-7 at 701, 1e-9 at 9 lines, 1e-6 at 8, 1e-15
  at 504. Nine families state 15 ratio bounds. Review 13 E1 (asin), review 14's pow and hypot points
  are taken up.
- **§6 and the order.** Row `another_realization` now carries the antecedent ("If Θ is mandatory
  …") and the release sentence, and §10.1 no longer claims an order. Withdrawing round 7's order to
  the split decision answers reviews 13 B2 and 14 B3 as posed (but see B2 and B3).
- **The side fixes.** `feasibility_first` and `grade4_by_proof` are quoted whole where the argument
  uses them; `platform_pin` is a model row; `grade4_limit` and §10.3 item 1 say LIMIT is a run
  setting with no precedent for Book I's bound; row `sweep` says an `OutsideBox` draw is "out"; the
  third reading is excluded under both senses; the search names `construct.py select`.

## Blocking

**B1. The inventory that §10.3 item 2 makes "its domain" leaves out library calls, slacks and
tests on the path it defines.**

Round 8 states the certified object as "the path from θ to each test" and lists "library calls on
that path". It names `solve.rot` as the first step. §10.3 item 2 then gives `float_bound` "its own
construction from A1 … with §10.2's inventory as its domain". Review 13 B1's pass condition was
"Count every library call on that path. List every test with its slack or the gap that replaces
it." Grepping the three files (check items 2 and 3) finds four gaps.

- **`math.radians` and `math.degrees` are missing.** `solve.py` calls `radians` 23 times, and
  `productions.py` calls it once and `degrees` 7 times.
  - `rot`'s own first operation on θ is `t = math.radians(turn_deg)`.
  - `gap_deg` is `math.degrees(math.asin(...))`, so every margin test goes through `degrees`.
  - Neither is in row `libm`, nor in any of §10.2's three classes. Both are a multiplication by a
    rounded constant inside CPython, not a correctly rounded operation, and no row bounds them.
- **`snap_move` is on the path and uses operations none of the classes cover.** The solver runs
  `P.snap_move` for every snapped family and refuses θ on its result (solve.py line 84). It works in
  complex numbers.
  - `abs` of a complex (lines 858 and 862) is computed by the C library's `hypot`, not by
    `math.hypot`'s own algorithm. So the documented "under 1 ulp" for `math.hypot` does not cover
    it.
  - The builtin `sum` is used there, in `rot`'s centroid, at line 571 and five times in `trace.py`.
    Since 3.12, CPython sums floats with a compensated algorithm. That is not the sequence of
    correctly rounded additions which §10.2's "+ − × ÷ … correctly rounded" covers, and no row gives
    its bound.
- **Slacks are given for `productions.py` only.** `solve.py`'s 13 lines include absolute 1e-12
  (181, 1635) and 1e-15 (262) tests on cross products and determinants. Review 14 B1 showed that
  this kind of test is not covered by an error bound even with correctly rounded arithmetic.
  `trace.py`'s guard tolerance is computed (`1e-6 + 100 * sum(rounding_error(...))`). §10.2 gives
  neither.
- **The sign tests are "at least 8", from `productions.py` only.**
  - `solve.py` line 140 (`0 < s_ < 1`) is a sign test with no slack, and so is any test of that
    kind outside `productions.py`.
  - Comparisons that pick a name or an order by a float key change the discrete outcome, and they
    have no slack: `sorted`/`min`/`max` with `key=` at `productions.py` 675, 1146, 1148 and 3416,
    and at `solve.py` 254 and 283. The `sorted` of float tuples at `productions.py` 593 is another.
  - "At least" is not an inventory.

*Why it blocks.* `float_bound`'s remainder is stated as "a bound for each library function without
one" and "each test outside the margin's reach". The round's claim, and item 2's use of the list as
a domain, make the list itself the content. As it stands, the next construction would start from a
domain that leaves out functions which need a bound and tests which need a slack. *For a pass:*
- produce the inventory by a script, so its counts are computed and not typed (CLAUDE.md rule 12),
  as an operating-point row sourced to that script;
- cover every call, builtin and float comparison on the path from `rot` and the snaps to each test,
  in all three files;
- class each one, with a source for each class;
- give every tolerance line's slack;
- list the sign and order tests.

**B2. Round 8 withdraws round 7's interim for a refuted cell and puts nothing in its place. The
split decision is triggered only after the state it would govern exists.**

- Round 7 landed coverage in `construct.select` with component 1 (re-selection as the interim).
  Reviews 13 and 14 counted this as resolving review 11 B2's request for an interim. Round 8 drops
  it. Now "One thing lands with component 1": the record. "What happens next is the split
  decision's", and that decision "opens when a landed certificate first records one" (§10.3 item
  3).
- So once component 1 lands and records a refuted cell that depends on the realization, the family
  is still in the selected tuple, with a refuted support. No row covers that state.
  - Row `record_stage` makes a support outstanding only "until its cell proofs over the real ranges
    exist". The proofs then exist, and they refute.
  - Row `feasibility_first` makes parameter coverage a feasibility condition, which `select` does
    not apply (row `select_code`).
  - Row `refused_family`'s mechanism is for rule 7(d) (§10.1's own reading).
- The split decision's content is lawful, and it has a home in this note's program index, on
  note 92's pattern. Its trigger, though, comes after the landing whose output it must govern.
  Review 11 B2 is reopened.
- *For a pass:* either make the split decision a precondition of landing component 1 (open §10.3
  item 3 before item 4's landing, not after), or state what the record and the stage do with a
  refuted family until it is taken, with each step sourced.

**B3. The home given to refutations that do not depend on the realization contradicts adopted
text. Removing such a refutation may be a restriction of Θ, which is the split decision's own
question.**

- §10.1 says a cell refuted by "the solver, the box or the productions … is a defect in those
  inputs. It is fixed at their stage (Book I's trace stage …), not by selection". §10.2 and §10.3
  item 2 send row `edge_rounding` to "Book I's trace stage (book1-tools)".
- The adopted texts send the box to the translate stage (check item 4):
  - Decision "A review answers its declared question; other findings are handed on to their
    stage": "Margins of a figure's measurement and the coverage of a parameter box are properties
    of the rendered item and its certified range (§7.18 rules 10 and 12), so the translate stage
    reviews them."
  - Decision "Book I: trace review 14's box findings applied as input to translate's
    certification": the box findings are handed "on to the translate stage's certification of the
    parameter ranges".
  - Note 83: "The translate stage's certification takes it up with the rest of the box."
  - The trace review's declared question cannot carry a box finding, so the note hands back to the
    trace stage what that stage has handed to this one.
  - Who edits `productions.py` is a separate matter (owners.json; any thread may change a tool).
    The finding's stage is translate.
- Not every refutation of this kind is a defect with a fix that keeps Θ.
  - `edge_rounding` is one: changing the slack keeps the declared box.
  - A method's reading that enters the margin at a declared θ (row `every_reading`) is another
    kind. The sweep's two-point reading, which note 83 left to this stage, may be one. Its only
    fixes are another method or a narrower box.
  - A narrower box is a restriction of the declared Θ. Whether that is lawful is the "mandatory"
    question, which §10.1 assigns to the split decision for realization-dependent cells only.
- *For a pass:* give these refutations the translate stage's certification as their home, as the
  decisions do, with a code change to `productions.py` or the solvers where one applies. Split
  them by whether the fix keeps the declared Θ. Put the ones whose only fix narrows Θ in the split
  decision's scope.

## Editorial

- **E1. Row `code` is stale.** It still says "incidences tested as abs(cross) < EPS * max(1, ...)
  with EPS = 1e-7, reach tests against 1e-9". §10.2 now finds EPS scaled at 2 sites and unscaled at
  14, with 1e-6, 1e-7 and 1e-15 elsewhere. State the object as §10.2 does, or point to the
  inventory.
- **E2. The hypot source is not a row.** Review 14 B1 asked for "CPython's `hypot` bound as a row".
  Round 8 writes it into row `libm`'s value, and the source of `libm` is `productions.py`, which
  does not say it. The same holds for "sqrt and + - * / are correctly rounded (IEEE 754)". Give
  each its own row with its document as source (CPython's `math` documentation; IEEE 754 §5.4,
  §9.2).
- **E3. Review 2's 1-ulp assumption is dropped.** Round 7 said "review 2's interval replay (row
  `interval_cost`) assumes 1 ulp". Round 8 removes the sentence, and `interval_cost` is still used
  in O0's standing and as the model for Book I's bound (§10.3 item 1). It was also measured on the
  productions, not on the path round 8 defines (`rot`, `pt`'s rounding). Say both.
- **E4. `edge_rounding`'s fix over-reads `numeric_guard`.** That decision governs the guard in
  `tools/trace.py` (`numeric`), an oracle on facts. The slack that refuses is
  `productions.stated_bounds`' 1e-9. "Which row `numeric_guard` would set" should say "the nearest
  precedent". The fix is for the change's own rule-14 procedure to choose. Also, "every option
  refutes the cells at those edges" should read "every option but O0": O0 decides no cell. And
  "Nine families state ratio bounds" counts ratio bounds only. The `length`, `angles` and `round`
  bounds read rounded coordinates against the same 1e-9, so measure them or say they are not
  measured.
- **E5. The third point of the split decision leaves out two sources.**
  - Decision "Book I record stage" already says that `record.py` "refuses each type with no
    feasible candidate, and each family using one, with lost mass" before `construct.select` runs.
    So the stage does not refuse the subject for a type-level infeasibility.
  - Row `refused_family`'s reason rests on resolution 38's Result line: "A problem for which this
    construction fails has a reportable obstruction. It need not have a hands-on translation." That
    line is not limited to rule 7(d).
  - §6's "Evaluate each common assignment separately and then test the retained family jointly"
    bears on the same point.
  - Name all three for that decision's A1. "That decision is for rule 7(d) only" understates what
    the texts already say.
- **E6. "§6 reads, whole:"** introduces the last three sentences of §6's "Restriction of Θ"
  paragraph, not §6. Say which sentences they are.
- **E7. The new search component has an unentered hit.** `construct.select` appears in decision
  "Evidence is taken over required commits; free commits are listed beside it (note 91 rule 1 in
  procedure-p)". It does not bear on the certificate form, but A2 asks for every hit to be entered
  or disposed of with its reason (review 14 B2's standard). The other hit is the record stage
  decision, already row `record_stage`, whose other sentence is E5's.

## Reviews 13 and 14, every finding

| Finding | Status at round 8 |
|---|---|
| R13 B1 (the reduction leaves out the 9-place rounding; calls undercounted; slacks incomplete; margin premise asserted) | Reduction withdrawn; rounding measured as `edge_rounding`; margin is a cell obligation. The inventory still misses calls, slacks and tests: B1. The rounding defect's home: B3 |
| R13 B2 (refuted-cell route; joint selection; §6's condition) | Order withdrawn to the split decision; §6 quoted with its antecedent. The interim is gone: B2; the realization-independent home: B3 |
| R13 E1 (asin 4) | Resolved: 2 |
| R13 E2 (LIMIT as precedent) | Resolved: a run setting; the route is a measurement (and see E3) |
| R13 E3 (search names `select`) | Resolved; its hit: E7 |
| R13 E4 (§6's antecedent wherever cited) | Resolved |
| R13 E5 (sweep counts no left-out draw) | Resolved |
| R14 B1 (premise unshown test by test; hypot sourced; pow missing; counts) | Premise withdrawn and the tests outside `_read` named; pow added; counts right. Hypot not a row: E2. Calls and slacks still missing: B1 |
| R14 B2 (seven "margin" hits) | Resolved: seven rows, verified by search |
| R14 B3 (§6 quoted without its condition) | Resolved as posed; what replaced the order: B2, B3 |
| R14 E1 (quotes cut mid-phrase) | Resolved |
| R14 E2 (the gap's length; a bend's gap in degrees) | Moot: the gap derivation is withdrawn with the reduction |
| R14 E3 (third reading under both senses) | Resolved |
| R14 E4 (Decimal precedent) | Resolved: row `decimal_precedent` |
| R14 E5 (`platform_pin` kind) | Resolved: model row |
