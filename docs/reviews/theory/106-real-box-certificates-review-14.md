# Theory review 14 of note 106: certifying real parameter boxes (round 7, reader B)

- **Reviewer:** thread "Review note 106 round 7 (reviewer B)", reader B of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 14 as assigned; reader A works in parallel.
- **Not read:** reader A's review of round 7. None was on main when I started.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `da61025f`
  (round 7: defect commit `5c5c1958`, method (b); side commit `da61025f`), §10, and its draft
  [`docs/ask-drafts/real-box-certificates-7.json`](../../ask-drafts/real-box-certificates-7.json)
  with its A2 exit record. The brief named the defect commit as `1fd8c353`; no such object is on
  main, and `5c5c1958` is the round 7 commit there.
- **Checked against:**
  - `docs/research-asks.md` A1, A2 (the recorded search, "Enter every hit as a constraint row", the
    exit) and "How to settle"; CLAUDE.md rules 2, 4, 5, 11, 12 and 14; `procedure/ask.py`,
    `procedure/decide.py`, `procedure/construct.py` (`select`), `procedure/check.py` on main;
  - notes 103 (R2, R3), 107 (R1), 96; note 105 (R3, R7, R8, the A2 exit, brief 5); notes 111 and 109;
    note 56 §1, §3 and P20; note 61 F1–F4; note 15 §7.18 rules 11, 12 and 14; resolution of problem
    38 §6;
  - decisions 2026-11-26 "Grade 4 certificates: what the checks implement", "Book I's step builder
    and menu search after trace review 4", "… after trace review 6", "Book I: trace review 11
    applied", "Book I: trace review 14's box findings applied as input to translate's
    certification", "Book I: every reading is held to the margin (notes 62, 63)"; 2026-11-27 "Book
    I: a named figure whose centre the methods construct is read at half the bend"; 2026-11-30
    "Book I record stage …"; the 11-26 rounding decisions;
  - grade 4's `certify.py`, `prove.py`, `record.py`, `TRANSLATE.md` ("By proof"); Book I's
    `productions.py`, `tools/record.py`; `docs/theory/certificates/49-course-bounds.py`;
  - CPython 3.13's `Doc/library/math.rst` (`hypot`; the module's "thin wrappers around the platform
    C math library", Annex F); the interpreter here is 3.13;
  - reviews 11 (`e7e0a8cd`) and 12 (`bf1da8a0`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-14-check.py`](106-real-box-certificates-review-14-check.py)
  (run from the repository root; writes nothing) re-runs A1 and A2 through ask.py on main with save
  and stage replaced in memory, diffs the draft against round 6's, and reproduces every figure
  below. I also ran `ask.py next real-box-certificates-7`, which reports the A2 exit (status 0).
  The forward-error reduction I checked by reading every tolerance test in `productions.py`.

## Verdict

**Fail.** Blocking B1–B3; editorial E1–E5.

## What holds

- **ask.py.** A1 parses. A2 takes its exit on exactly `proof_reach` and `float_bound`; the steps and
  exit it writes equal the committed ones (date aside). 50 rows, 14 added, none removed, as §10.2
  says. All 38 quoted sourced rows lie in their sources; 38 units, 11 cited, 27 "does not bear".
- **`proof_reach`.** The texts are now quoted where they bear: CLAUDE.md rule 12 with its list of
  computed values ("a certificate's parameter set"), the correct-by-construction decision, note 56
  §3 and P20, resolution 38 §6 with "decidable language or … checked mathematical proof" and "For
  finite Θ enumerate it", §7.18 rule 12, grade 4's `TRANSLATE.md` "By proof" with its 2,000,000,
  and the grade 4 certificates decision. The conflict is text against text (note 56 §3 against
  P20), not text against code, so "How to settle" step 2 is right, and the record and the places it
  amends are named. The third reading (§6 alone) is out, and the argument that excludes it holds
  under both (P) and (F) (E3). Book I's bound has a route (a measurement sourced like LIMIT).
- **What follows a refuted cell has a home.** Removing it leaves component 1's comparison unchanged
  (row `rule12` counts whole-Θ certifications; Θ′ is another scope). Rule 11's "Feasibility first …
  parameter coverage (rule 12)" makes a refuted cell an infeasible realization in the joint
  selection, and §7.18 rule 14's "exhaustion proves infeasibility" ends it. The coverage criterion in
  `construct.select` (row `select_code`, verified: `select` filters by rule 8 and layouts only) and a
  refuted/undecided record land with component 1, named as a kernel change needing a decision and a
  blessing. "Mandatory" goes by step 3. (B3 on the second citation the route rests on.)
- **`float_bound` is widened** to every option that evaluates the productions, and §10.3 item 2 and
  O0's standing paragraph now agree with the row (review 11 B1's contradiction is gone).
- **The sweep** is a row, as evidence and not a certificate, and the trace review 14 failure is
  carried to the certificate as a cell it must decide.
- **Note 103.** Round 6 patched, so round 7 rederives (R2), and says so; §10.3 item 4 names method
  (a) next. Defect and side fixes are two commits (R3).

## Blocking

**B1. The forward-error reduction is asserted, not derived, and the remainder it names is wrong
both ways: one of its five functions has a source, and the function every distance goes through is
not among them.**

- *The premise is not shown for the code's tests.* §10.2 derives that "inside the box, each exact
  relation that a test reads either holds exactly … or fails by at least the margin", and so "each
  test is certified by a forward error bound below its slack". Review 12 offered this derivation
  with its caveat: "some test may read a relation the margin does not cover". Round 7 adopts it
  without checking the caveat (check item 3):
  - The margin is held only on readings logged through `_read` (decision "every reading is held to
    the margin": the builder refuses and the replay reports a logged reading within it). `same_place`
    (`dist(p, q) < EPS`, absolute and unscaled), `_on` for a circle (`abs(dist − r) < 1e-6`), the
    meet's parallel test (`abs(den) < 1e-15`), the area cut's equality (`1e-6`) and the placement
    test (`1e-6`) log nothing, and several callers switch the log off (`READING["log"] = None`). The
    note does not show, test by test, that the false side of each of these is margin-separated in
    the box, or which reading carries its boundary.
  - §10.2's list of slacks ("`EPS = 1e-7` scaled for incidences, `1e-9` at the box's bounds, and
    `1e-6` at the margin's own edge") omits the unscaled 1e-7, the absolute 1e-6 tests and the 1e-15.
    A forward bound below an absolute 1e-15 on a cross product of coordinate differences is not
    automatic: the product's own rounding error scales with its terms. So "one error bound below its
    slack" is unshown for that test even with correctly rounded arithmetic.
- *Hypot has a source.* CPython's documentation, for the interpreter the build runs (3.13): "Changed
  in version 3.10: Improved the algorithm's accuracy so that the maximum error is under 1 ulp". Row
  `libm` says "no row sources an error bound for any of the five" and does not record the search for
  one. With it, the remainder for the `math` calls is `atan2`, `asin`, `acos` and `sin` (taken from
  the platform's C library, whose accuracy neither IEEE 754, which only recommends correct rounding
  for them, nor C's Annex F bounds).
- *`pow` is missing.* `dist` is `((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5`. CPython computes
  a float `**` with the C library's `pow`, not `sqrt`, so `same_place` and every `EPS` test on a
  distance go through a libm call the row does not list (4 uses of `** 0.5`, 5 of `** 2`). §10.2's
  "the +, −, ×, ÷ and √ operations have one, because IEEE 754 rounds them correctly" does not cover
  them.
- *Counts.* Row `libm` and §10.2 say `asin` 4; `productions.py` has 2 (`gap_deg`, and the bend at
  line 2648).
- *Why it blocks.* §10.3 item 2 routes `float_bound` as "which library the productions call, and the
  bound it carries", landing in `productions.py`. If a test's false side is not margin-separated, no
  library bound certifies it, and that is a different remainder with a different route (a reading
  to log, or a change to the box). *For a pass:* list every tolerance test with its slack and the
  reading or datum that bounds its false side, or name those with none as part of the remainder;
  enter CPython's `hypot` bound as a row; add `pow` to row `libm` and correct the counts.

**B2. The search's new term "margin", over the component `productions.py`, hits seven decisions
that are neither rows nor disposed of (research-asks A2: "Enter every hit as a constraint row").**

- Check item 4: decisions "Book I's step builder after trace review 7", "Book I: every reading is
  held to the margin (notes 62, 63)", trace reviews 8, 9, 10 and 13 applied, and 2026-11-27 "…
  read at half the bend". Round 7 added "margin" to the terms; review 12 B1 asked for each hit to be
  entered "or dispose[d] of … with its reason".
- Two bear directly on B1's premise. "Every reading is held to the margin" makes the margin a check
  the step builder and the replay make on each logged reading, so margin clearance is a per-cell
  obligation the certificate must prove (and a cell where it fails is refuted), not a property the
  declared box gives. The half-bend decision changes how one family's box reads its figure's
  corners, so the gap one reading clears is set per family, not by one L·sin 1°.
- *For a pass:* enter each hit as a row or say why it does not bear, and state in `float_bound`'s
  derivation that clearing the margin is itself a cell obligation.

**B3. The refuted-cell route quotes resolution 38 §6's "seek another realization" without its
condition, which is the term the note says is open.**

- §6: "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another
  realization." Row `another_realization` quotes only the second sentence, and §10.1 cites it as
  making a refuted cell an infeasible realization. §10.1 then says "mandatory" is undefined for
  Book I and opens it only "when no realization remains".
- For a Θ that is not mandatory, §6's own line is restriction first: "In the cell procedure keep the
  passing cells … A release on Θ′ is a different declared scope." So §6 and rule 11 read together
  do not plainly put re-selection before the release question; "mandatory" may decide which comes
  first, and so when the split decision's trigger fires (§10.3 item 3).
- Rule 11 alone may carry the route (parameter coverage of the declared Θ is feasibility, and Θ′ is
  a different declaration). *For a pass:* rest the re-selection on rule 11 and say why rule 11
  governs the order when §6 conditions re-selection on "mandatory", or move that order into the
  split decision's open question. Quote §6's sentence with its condition.

## Editorial

- **E1. Row quotes cut mid-phrase.** Row `feasibility_first` quotes "Feasibility first: rules",
  which omits "parameter coverage (rule 12)", the words the argument uses; row `grade4_by_proof`
  ends at "a written". Quote the clauses the note relies on.
- **E2. The gap's length.** §10.2 measures the false-side gap "at the shortest given length L".
  `productions.gap_deg` divides by the figure's scale, `max(min, max/5)` (note 64 J5), which is at
  least L, so L·sin 1° is still a lower bound. Say so, and note that a reading measured as an angle
  (a bend) has its gap in degrees, not length.
- **E3. The third reading.** "A hand-reviewed proof of what a function decides is a check kept
  because it is easier" could read as choosing (P). Say that it excludes §6-alone under both senses
  of "can decide" ((P): at all; (F): within the bound), so it does not settle `proof_reach`.
- **E4. A precedent for the "correctly rounded library" route.**
  `docs/theory/certificates/49-course-bounds.py` computes a certificate with Python's `Decimal`
  because its "ln and exp are correctly rounded". Name it in §10.3 item 2 as a sourced instance of
  that candidate.
- **E5. Row `platform_pin`** is kind "parameter" but states a precedent, not a value the decision
  reads. It is a constraint or a model row.

## Reviews 11 and 12, every finding

| Finding | Status at round 7 |
|---|---|
| R11 B1 (libm calls; `float_bound` scope; §9.3 contradiction) | Scope widened to O1, O1′, O13; §10.3 and O0's paragraph agree. The library inventory is wrong (pow missing, asin miscounted) and hypot has a source: B1 |
| R11 B2 (refuted cell misread rule 12; no coverage in `select`; no record) | Resolved in structure: rule 11 re-selection, coverage criterion and record land with component 1. §6's citation drops its condition: B3 |
| R11 B3, R12 B1 (tolerance, record-stage and trace review 14 decisions) | Resolved: rows `same_place`, `exact_checked`, `record_stage`, `sweep_input`. The derivation they were asked for is asserted, not checked against the tests: B1; new hits on "margin": B2 |
| R11 E1 (rule 12's elided clause; grade 4 certificates decision) | Resolved |
| R11 E2, R12 E2 ("would stand"; nothing admitted for Book I) | Resolved |
| R11 E3 ("mandatory" is step 3) | Resolved |
| R11 E4 ("rule 14" ambiguous) | Resolved: CLAUDE.md rule 14 and §7.18 rule 14 both named |
| R11 E5, R12 E3 (counts; §9 heading) | Resolved: 14 rows added, verified; heading fixed in the side commit |
| R12 E1 (row `obligations`; grade 4 "By proof") | Resolved; third reading ruled out (E3 on wording) |
| R12 E4 (Book I's bound needs a route) | Resolved: a measurement sourced like LIMIT |
| R12 E5 (why the split leaves component 1; rows; record) | Resolved |
| R12 E6 (the sweep) | Resolved: row `sweep`, evidence not certificate, the n 100 reading carried to the certificate |
