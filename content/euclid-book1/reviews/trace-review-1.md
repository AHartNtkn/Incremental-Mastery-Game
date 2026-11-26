# Trace review 1: Book I worked solutions and productions

2026-11-26. Independent review of P step 2 (*Trace*) for Book I, against
note 15 §7.16 rules 1–3 and 8–13 and §7.17, note 40, note 43 (base),
note 51 (suppositions), `procedure/README.md` (step format) and
`procedure/check.py`, with the domain in `DOMAIN.md` and
`procedure/domain/` (families.json, forms.json, items.csv). Reviewed:
`procedure/productions.py`, `procedure/tools/solve.py`, `trace.py`,
`bank_params.json` and the 25 stored problems in `procedure/bank/`.

The question asked of each trace is §7.16 rule 2's: would a careful
teacher of Book I accept it as a complete, correct worked solution of its
problem? Subject content appears freely here.

## Verdict

**Not accepted yet.** Most traces are sound. Read as a teacher reads them,
24 of the 26 stored traces (25 problems; `ont1873a_6` has two methods) are
complete and correct for their drawn instance; `cop1889_9` and
`csc1874jan_4` are not. Four findings block:

1. One production family is stronger than Book I: a square, rhombus or
   rectangle counts as a parallelogram by definition. One stored trace
   (`cop1889_9`) relies on this, and the result it assumes is another bank
   problem (`cop1889_6b`).
2. `csc1874jan_4` takes the two bisectors and their meeting point O as
   given, although the problem gives only the quadrilateral.
3. The method of three families works only on part of the parameter box
   the family declares: `rectangle_point_squares` (P must be strictly
   inside), `bisect_parallelogram_from_point` (fails at the centre, on the
   diagonal AC, at the vertices, and, through a solver bug, whenever the
   line cuts AD) and `quad_bisectors_angle` (convex only, although the
   family declares re-entrant figures). Each stored instance is correct,
   but items drawn elsewhere in the declared box have no trace.
4. The family checkers (✓) are not independent of the traces. Every ✓
   compares against a `goal` that `solve.py` itself writes into the givens,
   so the author of a trace also sets the test it must pass. That is how
   finding 2 got through.

Counts: 4 blocking, 7 should fix, 9 minor.

## What was run

- `python3 content/euclid-book1/procedure/tools/solve.py` in a scratch
  copy of `content/euclid-book1`: "wrote 25 bank problems". The 25 files
  are byte-identical to the repo's `procedure/bank/` (`diff -r` clean), so
  the stored bank is what the solver produces.
- `python3 procedure/check.py content/euclid-book1`: fails only on the
  missing `split.json` and `anchors.json` (expected at this stage). Every
  trace step passes its production, and every last step passes its
  family's ✓.
- A parameter sweep (scratch only), outside the repo's checks: each solver
  was run on 300 random draws from its family's declared box, or 3,000 for
  the quadrilateral families, filtered to the declared constraints. 21
  families passed every draw. The failures by case are given under B3.

## Blocking

### B1. Square, rhombus and rectangle are treated as parallelograms by definition

**Where.** `productions.py`: `def.parallelogram`
(`_def_parallelogram_check` accepts `pg`, `sq`, `rect`, `rh`), `I.34`
(`_I34`), and `I.35`/`I.36` (`_I35_36`). In the bank: `cop1889_9` steps
s21–s22 ("the opposite sides of the square are parallel"), and the I.33,
I.30, parallelogram and I.36 steps that follow from them.

**What is wrong.** In Simson's Book I, Def. 30 makes a square equilateral
and right-angled, and Def. 32 makes a rhombus equilateral and not
right-angled. Neither says the opposite sides are parallel. That a
square's opposite sides are parallel is a theorem (I.28 applied twice),
and it is exactly bank problem `cop1889_6b`, which the bank proves in 8
steps. So `cop1889_9` assumes the result of another rider in one
definitional step. For a rhombus, `I.34` on `["rh", ...]` would grant
equal opposite angles, which is the whole of `csc1873aug_5b`. That trace
does not use it, but the production accepts it. The production is
stronger than Book I and lets a learner skip a step that a teacher would
require.

**Fix (general).** A figure kind carries only what its own definition
says. `def.parallelogram`, `I.34`, `I.35` and `I.36` should accept only
`["pg", ...]`, which `def.parallelogram_from` produces. For a square or
rhombus, the parallel sides come from I.28/I.27 steps, or from a call
step (§7.16 rule 8) to the node that proves them. In `cop1889_9`, replace
s21–s22 with that call or with the 7 inline steps of `cop1889_6b`, then
`def.parallelogram_from` on ABCD.

For `rect`, record which definition governs. CSC-FA uses Simson's text,
where the word "rectangle" is Book II Def. 1, "a right-angled
parallelogram", so `def.parallelogram` on `rect` is defensible there.
`def.rectangle` then grants all four right angles, where the definition
gives one; the other three follow by I.29/I.34. See M6.

### B2. `csc1874jan_4` (quad_bisectors_angle) assumes the construction and the meeting point

**Where.** `solve.py` `quad_bisectors`; the bank givens `O`, `h1`
(BAO = DAO) and `h2` (ABO = CBO).

**What is wrong.** The family's givens are A, B, C, D, and its requested
result begins "the bisectors of angles A and B … meet at a point O". The
trace starts with O placed and the two bisections stated as hypotheses.
The learner never bisects the angles (I.9), never marks where the
bisectors meet, and never shows that they meet. That last step needs
Simson's Axiom 12 (Post. 5): the half-angles OAB and OBA together are less
than two right angles because DAB and ABC are. The trace therefore
assumes what the problem does not give. The ✓ passes only because the
solver's own `goal` leaves out the "meet" clause (see B4).

**Fix.** Register a construction tool `c.I9` (bisect a given angle: the
new point on the bisector, with the fact that the two parts are equal)
and start the trace with `c.I9` at A, `c.I9` at B, and `g.mark` of O
where the two bisectors meet. Either add the steps showing they meet
(I.32/I.17 with Axiom 12 as a production), or, if the item's words ("the
angle between the bisectors") are read as presupposing the meeting,
remove "meet at a point O" from the family's `requested` and record the
reason in families.json. The two must agree.

### B3. Three families are traced on only part of their declared parameter box

The drawn instance of each is correct. The method, as `solve.py` writes
it, does not extend to the rest of the box the family declares, so any
other item from that family has no checked trace (§7.16 rule 2). Note 15
§7.18 (support certification at Translate) will need one.

- **`rectangle_point_squares` (`csc1874jan_6`).** The family declares P
  "inside, outside, on a side or at a vertex" (u, v in [-1, 2]). The trace
  passes only for 0 < u, v < 1, which is 52 of 400 draws. Outside the
  rectangle, `I.29.int` (`_right_at_foot`), `fig.same_angle` or `I.13`
  fails, because E or G falls on a side produced. On a side or at a
  vertex, the triangles PEA and so on are degenerate.
  *Fix:* give the solver one trace per configuration cell, chosen from the
  figure the way `parallels_equal_inclinations` already does: P inside;
  P beyond one pair of sides; P beyond both; P on a side; P at a vertex.
  In each, the right angles at the feet come from I.29 with the transversal
  on the correct side, and the degenerate cases drop the vanishing square.
  Alternatively, restrict the family's box and record the restriction (the
  domain then changes, so note it in DOMAIN.md).
- **`bisect_parallelogram_from_point` (`ont1873b_7`).**
  - Whenever the line EO cuts AD and BC instead of AB and CD (190 of 400
    draws), the solver raises `KeyError 'sAD'`. `mark` looks up
    `"s" + sorted(side)` = `sAD`, but `segs("AB","BC","CD","DA")` stores
    `sDA`. This is a solver bug, not a gap in the method: with the lookup
    fixed (tested in scratch), all 400 draws pass.
  - E at the centre O fails (the line EO is undefined). The family's own
    constraint says every line through the centre is an answer.
  - E anywhere on the diagonal AC (u = v), including at A or C, fails:
    the line is AC itself.
  - E at B or D fails ("cut end not on the figure").
  *Fix:* correct the key lookup (use the `segs` naming, or normalise both
  sides). Add a decision step, with options "E is the centre" and "E is
  not the centre" and the feature "E coincides with the intersection of the
  diagonals". For the centre, draw any line through O; for E on a
  diagonal, the diagonal itself, by I.34's "the diameter bisects it". Each
  case is its own trace.
- **`quad_bisectors_angle` (`csc1874jan_4`).** The family's constraint
  says "convex or re-entrant (Simson Def. 22)". Every re-entrant draw fails
  (897 of 897 in the sweep): `fig.ang_sum` when the re-entrant vertex is A
  or B, `I.32.quad` (which asserts convexity) when it is C or D. Book I has
  no angle of two right angles or more, so at a re-entrant C or D the
  statement "half the sum of the angles C and D" names a magnitude Book I
  does not have. The natural fix is therefore to restrict the family to
  convex quadrilaterals, with this reason recorded in families.json and
  DOMAIN.md. Otherwise each re-entrant case needs its own trace together
  with a production for the re-entrant angle, which Book I does not supply.

### B4. The family ✓ is written by the trace author

**Where.** `productions.py` `CHECKERS` (all three are `_goal`), which reads
`g["goal"]`. Each solver in `solve.py` writes that `goal` into the givens.

**What is wrong.** §7.16 rule 2 requires the last result to pass the
family's ✓. Here ✓ checks the trace against a target that the same code
chose, so a trace that proves a weaker claim passes (B2). The goal also
sits among the givens, where a step could name `given:goal` as an input.
None does; checked.

**Fix (general).** Make each family's goal a function of the family and
its parameters that lives outside `solve.py`. For example, a
machine-readable `goal` per family in families.json, written over the
family's named points, and a `CHECKERS` entry that builds it. Keep the
goal out of the displayed givens, and have `check.py` refuse an input
that names it. For construction families, ✓ should also confirm the
constructed object exists as the problem requests: for example, that the
isosceles triangle's vertex is a point produced by a step.

## Should fix

### S1. `c.I3.on` reads its hypothesis ("the greater") off the coordinates

`_want_I3` asserts `k < 1`, a comparison of lengths measured on the
drawing. I.3 requires the line cut from to be the greater, which is a
fact. The module's own docstring says facts never come from how the
drawing looks.

- In `cop1889_2`, each of the four suppositions (expansion step s1)
  depends on the supposition only through this coordinate test and the
  scope figure. The supposed fact `arg:0` is never an input, so the stored
  dependency of the argument on its supposition is invisible. That is
  what note 51 N1 makes `arg:0` explicit for.
- In `csc1873may_5` s8, "OF greater than OA" is never shown.

*Fix:* give `c.I3.on` the inequality as an input (`[">", AB-side, CD-side]`) and check that. `cop1889_2` then passes `arg:0`. For uses where
only a point on the line is needed (`csc1873may_5`), use a cut on the line
produced as needed (the circle of Post. 3 meeting the line), which needs
no magnitude test.

### S2. Propositions whose hypothesis is "a triangle" do not take its vertices

`I.4`, `I.5`, `I.6`, `I.8`, `I.18`, `I.19`, `I.47` and `I.48` read only
facts, so they never test that the three points make a triangle. That
breaks the module's own rule: "a rule whose hypotheses include where points
lie receives those points". No stored trace misuses them (the numeric
guard would catch it), but a production should not accept what Book I
does not give. *Fix:* add the vertices as inputs and assert
non-collinearity, as `I.20`, `I.17` and `I.32.sum` already do.

### S3. Bank instances not drawn on their declared parameters

- `csc1873aug_6`: `bank_params.json` has no value for the family
  parameter `mirror`, so the instance is not a point of the declared box.
  The solver ignores `mirror` and always draws the DC-produced case.
  *Fix:* give `mirror` a value, and have the solver honour it (swap the
  roles of B and D).
- `cop1889_5b`: the solver draws R at `QR * 0.5` (0.3 for QR = 0.6) but P
  at `dist`, so the shape (the ratio QR : PQ) is not the declared one.
  Scale is free (DOMAIN.md), but this distorts the shape. *Fix:* draw R
  at `QR`, and scale the whole figure if it must fit the canvas.

### S4. `supplements_of_same_angle_equal`: declared range contradicts its constraint

`angle_deg` is declared on [1, 89], but the constraint says the
supplementary case reads it on [1, 179]. The certificate at Translate
will read the declared range. *Fix:* split the range by `kind`, or declare
[1, 179] with the complementary case restricted to [1, 89] as a
constraint. The bank instance (supplementary, 70°) lies in both.

### S5. Several tools fold in a figure reading that should be its own commit

`c.I31` ("through P draw the parallel … meeting CD at F") and `c.I11`
(perpendicular "meeting CD") each do the construction and the base step
`g.mark` of the meeting point in one step. `c.I3` does Post. 2
(produce) and I.3 in one step. In `csc1874jan_6`, one line through P is
drawn twice by two `c.I31` steps (E and G, then H and F). §7.16 rule 12
and rule 8's last paragraph ask that each result come from its own step.
The mark is a base commit (rule 3). *Fix:* split each into the
construction (a line, with its fact) and `g.mark` of the meeting point.
Draw each line once and mark both of its meetings.

### S6. Decisions are not computed (§7.16 rule 10)

No trace has a `decision` step, because no palette or mask is declared
per item. In the meantime, choices exist that §7.12 item 3 would pose:

- the case split in `parallels_equal_inclinations` (where AC falls
  relative to the angles);
- which side to produce in `isosceles_least_perimeter` (producing AB or
  CB both work; see "Methods");
- the centre and non-centre cases of B3.

*Fix:* declare the palette, compute the decisions, and record
options and feature on the trace before Split.

### S7. Case splits are stored as "methods"

`parallels_equal_inclinations` names its three configurations
(`joining_line_outside`, `joining_line_beyond`, `joining_line_inside`) as
the trace's `method`. These are cases of the figure, not alternative
methods. G10 matches interface routes to stored methods (§7.16 rule 11),
so a case label stored as a method will be read as an alternative route.
*Fix:* keep `method` for the method, and record the configuration
separately (for example a `case` field, or a decision step as in S6).

## Minor

- **M1. `ax.halves` is stronger than Simson's Axiom 7.** Axiom 7 is
  "halves of the same are equal". The production also halves an
  inequality (used in `csc1873may_6`'s last step). It is true, and a
  teacher accepts it, but it is not that axiom. Either name it as its own
  rule (it follows from Axiom 6 and trichotomy) or note it in the
  docstring.
- **M2. `g.state` is a base gesture not in the stated base.** The module
  docstring lists the base as join, circle, produce, mark and point;
  `g.state` (a conjunction of facts) is registered with `gesture="state"`.
  Note 43 Q1 makes a base production only one whose gesture the declared
  interface performs. Declare the "state" gesture with the others or make
  it an `infer` rule.
- **M3. `def.circle` takes "Q on the circle" from coordinates alone.** A
  point that merely measures the right distance would be accepted. It is
  unused. Require Q to be a result of `g.mark` or `g.point` on that circle.
- **M4. `c.I12` does not assert that P is off the line.**
- **M5. `csc1873may_5` re-proves I.11 inline** (I.1, I.8, Def. 10)
  where every other trace cites constructions as tools. This is a grain
  inconsistency, not an error. Note 40 F5 and §7.17 item 2 leave the grain
  to Split.
- **M6. `def.rectangle` grants all four right angles**, where Simson
  Book II Def. 1 gives "a right-angled parallelogram". The other three
  follow by I.29/I.34. A teacher of the period accepts it; record the
  definition chosen.
- **M7. `isosceles_perpendiculars_sum` numeric guard near the box edge.**
  3 of 300 draws (AD/AB ≈ 0.99, or base angle ≈ 88°) fail the
  `trace.py` numeric guard. The tolerance is absolute (1e-6) on angles
  formed by very short segments. The proof is unaffected; make the
  tolerance relative.
- **M8. Instructed constructions given as points.** In `ont1874_7` the
  item says "From AC cut off AD equal to AB, and join BD", and in
  `cop1888_10b` "AD be joined". The traces take D, or the segment AD, as
  given, consistent with the family's givens. If the translation keeps the
  instruction, the cut-off and the join are base or tool commits and
  belong on the trace.
- **M9. `perpendicular_shortest` states the hypothesis as "angle PQR is
  right".** The item gives "PQ perpendicular to BC". Both right angles at
  Q follow by Def. 10, and R on BC makes PQR one of them. This is
  acceptable, but the given should be the perpendicular, with the angle at
  R obtained by `fig.same_angle`.

## Each trace

| Problem | Family | Teacher verdict on the drawn instance | Family box covered | Notes |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | M8 |
| cop1888_3b | supplements_of_same_angle_equal | accept | yes (both kinds) | S4 |
| cop1888_6ii | parallels_equal_inclinations | accept | yes (3 cases) | S6, S7 |
| cop1889_2 | equiangular_is_equilateral | accept (after the manner of I.6, no I.6 cited) | yes | S1 |
| cop1889_3b | sss_equal_in_every_respect | accept (I.8 then I.4) | yes, mirror included | |
| cop1889_5b | perpendicular_shortest | accept (I.17, then I.19 "from this") | yes | S3, M9 |
| cop1889_6b | square_opposite_sides_parallel | accept (I.28 twice) | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept (perpendicular bisector of BC meets the parallel through A; I.4, I.37) | yes | B4 (construction ✓) |
| cop1889_8 | bisecting_diagonals_parallelogram | accept (I.15, I.4, I.27 twice) | yes | |
| cop1889_9 | square_midpoint_squares | **not accepted**: s21–s22 assume the result of cop1889_6b | yes | B1; otherwise correct (twice the square) |
| csc1873aug_5b | rhombus_opposite_angles | accept (I.8 on each diagonal; uses only Def. 32's equal sides) | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept (I.16, I.17, I.19) | DC case only | S3 (mirror) |
| csc1873may_5 | square_on_diagonal | accept | yes | S1, M5 |
| csc1873may_6 | quad_sides_exceed_diagonals | accept (I.20 four times) | yes, re-entrant included | M1 |
| csc1874jan_4 | quad_bisectors_angle | **not accepted**: bisectors and O assumed | convex only | B2, B3 |
| csc1874jan_6 | rectangle_point_squares | accept for P inside | **P inside only** | B3, S5, M6 |
| ont1873a_6 | kite_right_angles | accept, both methods (I.5 with I.6; I.47 twice) | yes | |
| ont1873a_7 | trapezium_midline_halves | accept (I.38 twice, area split) | yes | |
| ont1873a_8 | midpoints_line_parallel | accept (I.38 twice, I.39) | yes | |
| ont1873b_6 | isosceles_perpendiculars_sum | accept (parallel through D to BC; I.26, I.34) | yes, including the foot G beyond C | M7 |
| ont1873b_7 | bisect_parallelogram_from_point | accept for the AB/CD case | **no** (AD/BC case: solver bug; centre, diagonal, vertices) | B3 |
| ont1874_6 | two_isosceles_same_base | accept (I.8, I.4, Def. 10) | yes (both heights) | |
| ont1874_7 | right_triangle_cut_off | accept (I.5, I.32, Axiom 3) | yes | M8 |
| ont1875_6 | parallel_bisects_other_side | accept (parallelogram DBFE, I.29, I.26) | yes | |
| ont1875_7 | isosceles_least_perimeter | accept (reflect C in B's line; I.29, I.4, I.20) | yes (both sides of B) | S6 |

Every last step states the family's requested result, or a conjunction
that contains it, except `csc1874jan_4` (B2). Every reason I read is true
of its figure. Every step's result follows from its inputs by its
production: `check.py` confirms this mechanically, and I re-read the
inference productions by hand for the uses in the bank (I.4/I.8/I.26
correspondences, I.27–I.29 configurations, I.37–I.39 bases and
parallels, the area splits).

Suppositions (`cop1889_2`): each carries `supposed`, a scope figure and an
expansion ending in `ax.absurd` (registered `contradiction=True`). Only
`arg:`, `fig:` and in-scope `step:` inputs are used, and each result is
`["not", supposed]`. Two suppositions per pair are combined by
`ax.not_unequal`. This conforms to note 51 N1–N4, except that `arg:0` is
never used (S1).

## Methods (§7.16 rule 11)

Only `kite_right_angles` stores two methods. Standard alternatives that a
teacher of the period would accept and that the trace does not have:

- `midpoints_line_parallel`: produce DE to F with EF = DE, then I.4, I.27
  and I.33.
- `square_opposite_sides_parallel`: the diagonal with I.8 and I.27 instead
  of I.28.
- `isosceles_least_perimeter`: produce CB instead of AB (the alternate
  angle replaces the exterior angle).
- `two_isosceles_same_base`: bisect AB at E, then I.8 in both pairs of
  triangles.
- `perpendicular_shortest`: I.16 or I.32 in place of I.17 (both still end
  in I.19, as the item requires).

Rule 11 does not require these now. It binds admitted routes: a route the
interface admits must match a stored trace (G10). Until interfaces exist,
the obligation is that the route search of brainstorm 08 §4 will find
them, and each admitted one must then get its own checked trace, or the
interface must refuse it. Writing the alternatives listed here now would
save a round trip at G10. Nothing in §7.16 requires it before Split.

## Order of fixes

B1 and B4 first: they change productions and the ✓, and every trace is
re-checked after them. Then B2 (one trace, one new tool `c.I9`) and B3
(solver cases or family restrictions; a family restriction changes the
domain, so record it in DOMAIN.md). Then S1–S5, rerun `solve.py`, and
review again before Split.
