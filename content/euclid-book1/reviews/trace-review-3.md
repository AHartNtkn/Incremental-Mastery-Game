# Trace review 3: Book I worked solutions and productions

2026-11-26. This is the third independent review of P step 2 (*Trace*) for
Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.12 items 3, 4 and 7, §7.15 items 10
  and 13, and §7.17;
- note 40, note 43 (the base), notes 51 and 52 (suppositions), note 54
  (choices at inference sites) and note 55 (granted results);
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief).

The domain comes from `DOMAIN.md`, `procedure/domain/families.json`,
`items.csv` and `forms.json`.

Reviewed at commit 7150fed (main):

- `procedure/productions.py`;
- `procedure/tools/solve.py`, `tools/trace.py`, `tools/menus.py` and
  `tools/bank_params.json`;
- the 34 stored problems in `procedure/bank/`. Two of them store two
  methods each (`ont1873a_6`, `ont1875_7`), so there are 36 traces.

The repo was not changed. All scratch work is in
`/tmp/claude-0/scratch/review3/`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Read as a teacher reads them, all 36 stored traces are
correct and complete for their drawn instances. Every finding of review 2
that touched a trace's argument is fixed (table below). Two things block:

1. **The menus are not complete, though the work claims they are exact**
   (B1). `tools/menus.py` cannot find a rival whose production is only
   *checked*, not run. So `ax.subst`, `ax.add`, `ax.subtract`,
   `def.square`, `def.parallelogram` and `def.rhombus` never appear as a
   rival. They are among the most used productions in the bank, and
   `ax.subst` alone is used 110 times. Add them back and 442 of the 565
   pick sites gain at least one rival, and one step that has no pick gains
   one. A second defect drops a pick inside a supposition. The menus fix
   the choice step types that Split labels (`pick:<goal>:<rule>`, note 54
   C2), so Split cannot start on them.
2. **Two families' methods fail on part of their declared box** (B2). In
   `bisect_parallelogram_from_point`, every instance with E on a diagonal
   fails the figure check. That includes the centre and the vertices,
   which the family's constraints name explicitly. In
   `isosceles_perpendiculars_sum`, the solver raises at a base angle of
   exactly 45°. Both cases have measure zero, so neither uniform sweep
   (review 2's or the author's) could hit them.

Counts: **2 blocking, 3 serious, 7 minor, 3 open questions.**

## What was run

- `python3 procedure/check.py content/euclid-book1` fails only on the
  missing `split.json` and `anchors.json`.
  `python3 -m unittest discover procedure/tests` passes all 59 tests.
- **Sweep** (`sweep.py`). Each of the 34 families got 150 draws from its
  declared box, filtered by the constraints as stated now: 1° angles,
  ratios within [1/5, 5], convexity where declared. Each draw ran
  `solve.SOLVERS[family]`, then `P.CHECKERS["family"]`, then
  `P.figure_findings`, then `procedure/check.py`'s own `steps_ok` on the
  generated steps. All 5,100 draws pass.
- **Edge draws** (`edge.py`, `edge2.py`, `edge3.py`). These target the
  measure-zero cases the boxes declare:
  - `rectangle_point_squares` and its oblong reading: P on every side's
    line, at every outside region and at the centre (60 points each). All
    pass.
  - `bisect_parallelogram_from_point`: a 9 × 9 grid of (u, v) at five
    angles. 85 of 405 fail, and they are exactly the instances with E on
    a diagonal (B2).
  - `isosceles_perpendiculars_sum`: base angles 1°, 44°, 44.9°, 45°,
    45.1°, 46°, 60° and 89°. Only 45° fails (B2).
  - `angles_about_point_four_right` with the produced line falling on
    another line. All the admissible cases pass. The cases that failed in
    my first attempt broke the 179° gap rule, so they are outside the box.
  - The ends of every range in 17 further families. All pass.
  - `parallels_equal_inclinations` on an 11 × 11 grid of C at three
    inclinations. Only C = A fails, and the constraints exclude it.
- **Menus** (`fixmenus.py`, run on a copy of `procedure/`). This reran
  `menus.main()` with `try_rule` taught to use a production's `options`
  and the candidate results of the three `def.*` checks. It compares every
  pick before and after (B1).
- **Obligations** (`oblig.py`). For each bank problem, this tried every
  palette production on the givens alone, looking for a binding that
  concludes a goal fact (§7.12 item 4). There are two hits:
  - `supplemental_angles_two_right` with I.13. I.13 is granted, which is
    correct under note 55 G1.
  - `sss_equal_in_every_respect` with I.8. That concludes one of the
    goal's several facts, not the goal, so it is not an obligation.
- Every trace was read step by step (`show.py`, dump in `all.txt`).
  Productions were tested by hand with adversarial inputs.

## Review 2's findings: status

| Finding | Status | Evidence |
|---|---|---|
| B1 (a) menus at inference sites | **Implemented, incomplete** | `pick` fields exist at 580 steps, but check-only rivals are never found. See B1. |
| B1 (b) method choice | **Fixed** where two methods are stored | `plan` decision first in both traces of `ont1873a_6` and `ont1875_7` (note 54 C4). |
| B1 (c) palette declared | **Fixed** | Every family has `palette`. `_family_check` refuses a masked rule, inside suppositions too (`uses_masked`). |
| B2 unrecorded figure branches | **Fixed** | `rec.between`, `rec.inside`, `rec.meets`, `rec.ray`, `rec.side`, `rec.on_line` and `rec.sector` on every branch listed. But see S3 (redundant recognitions) and M7. |
| S1 rectangle | **Fixed in the traces** | Two readings: `pg` with one right angle, and the oblong with four. Dead code remains (M4). |
| S2 undrawn lines | **Fixed** | `figure_findings` holds on the whole bank and on every sweep draw except B2. `ont1873b_7` s2 joins AC. `cop1889_7b` s6 joins AF. But see M1 (produce without a drawn line) and M6. |
| S3 folded drawing steps | **Mostly fixed** | `c.I11` gives the point only. `c.I31` is removed. `ont1873a_8` marks nothing extra. Produce-on-undrawn remains (M1). |
| S4 false reason in `ont1875_6` | **Fixed** | s19 says "between the equal angles", which is correct (ASA). |
| S5 boxes | **Fixed for the families named** | Two families not named in review 2 break the same rule (M5). |
| S6 free picks | **Partly fixed** | `free` is on 5 steps. Three unmarked free picks remain (M3). |
| M1, M2 | **Fixed** | `I.32.quad` is gone. "Twice" is one `ax.subst`. |
| M4, M5, M8, M9, M10 | **Fixed / kept as stated** | |
| M6 reasons | **Fixed for the two named** | Other reasons still claim more than the step states (M2). |
| M7 hypothetical constructions | **Fixed** | One rule in DOMAIN.md, applied (`cop1888_10b` AD given). |
| O1, O2 | **Fixed** | Note 55. `granted` is recorded for the I.13 and I.32 families, and I.32 Cor. 1 is masked in `exterior_angles_four_right`. `oblig.py` finds no ungranted obligation. |
| O3 | **Fixed** | `goal_reading` is recorded. |
| O4 | **Fixed** | Note 54. |
| O5 | **Settled** | The parallels are drawn in `ont1873a_8`. |

## Blocking

### B1. The menus omit applicable rivals, so the recorded choices are wrong

**Where.**

- `tools/menus.py:142–152` (`try_rule`). A production is tried only if it
  has `run` or is a construction in `P.WANT`. Otherwise it returns
  `None`, and `search` counts that as "no binding". Ten productions are
  check-only: `g.mark`, `g.point`, `ax.add`, `ax.subtract`, `ax.subst`,
  `def.square`, `def.parallelogram`, `def.rhombus`, `def.rectangle` and
  `plan`. Six of them are taught palette productions that the bank uses:
  - `ax.subst` 110 times;
  - `ax.add` 27;
  - `def.square` 12;
  - `def.rhombus` 4;
  - `def.parallelogram` 3;
  - `ax.subtract` 2.

  None of them appears as a rival on any menu in the bank. Each appears
  only on the menu of a step that uses it itself.
- Example: `cop1888_10b` s6 (I.32.sum, goal `=:a`). Its menu has no
  `ax.subst`, yet `ax.subst` on (s1, s4) is bindable there and concludes
  an equality of angles. It is exactly the step s5 just took. The same
  step's menu also lacks `def.square` on h2 (which gives CBD = R) and
  `ax.add` on (h1, h1).
- Example: `cop1889_5b` s5 (`ax.cancel`, goal `>:a`). Its menu lacks
  `ax.subst` on (s3, s2), which s4 had just used.
- Rerun with `try_rule` fixed (`fixmenus.py`), 442 of 565 pick sites gain
  rivals. The counts by rival:
  - `ax.add` 345;
  - `ax.subst` 304;
  - `ax.subtract` 168;
  - `def.square` 55;
  - `def.parallelogram` 5;
  - `def.rhombus` 2;
  - `c.I31.line` 1.

  `csc1874jan_6` s2 (`c.I31.line`) has no pick now but must have one:
  `def.parallelogram` on h1 is a rival concluding `par`.
- `tools/menus.py:244–249`. `used` is keyed by the bare step id, so the
  outer trace and every supposition share one namespace. A step's goal is
  the kinds of its result that later steps use (note 54 C1). A collision
  widens the goal to "all kinds" and empties the menu:
  - In `cop1889_2`, the outer s6 (`ax.not_unequal`) is used whole, so
    each supposition's s6 (I.4, used only as `s6#3`, an equality of
    triangles) gets the goal {=:s, =:a, =:t} and no pick.
  - Its true goal is `=:t`. `fig.area_split_tri` on (C, A, B, D), the
    scope's own next step, is bindable at s6 and concludes `=:t`. So all
    four suppositions lack a pick at s6.
- `tools/menus.py:110–140` (`learn`). A production is tried only on the
  input signatures and conclusion kinds it shows in the bank, plus
  `EXTRA`. Productions of variable arity (`fig.area_split`, `I.32.cor1`,
  `I.29.alt`, `I.30`, `I.33`, `I.37`, `I.38`, `rec.on_line`) are never
  tried at other arities. So "exact" holds only relative to the bank's
  own uses. Note 54 C3 asks for the menu over the palette, not over the
  bank's past uses.

**What the governing text says.**

- Note 54 C1: `menu` lists "the production ids in the declared palette
  that have a binding on what the learner has at that point and conclude
  a statement of that kind".
- C3: "The menu is computed, not written … If the computation cannot
  finish … the step carries … `complete: false`."
- §7.15 item 13: the choice gate "must present the union of the menus at
  which any caller makes that pick".
- §7.16 rule 10: decisions are fixed with the trace.

The menus stored are neither complete nor marked incomplete. The status
line in `CLAUDE.md` ("exact menus of rival results at every inference
step") and the response to review 2 ("which is exact; every menu in the
bank is complete") are false. `check.py` cannot see this, because it
checks only the form of `pick`.

**Fix.**

1. Make every production searchable:
   - Run `options` where a production has it.
   - Give each check-only `def.*` a function that lists its candidate
     results, or turn it into a `run` that returns the conjunction.
   - Make `search` fail closed: a production it cannot run is reported
     as `complete: false`, never silently absent.
2. Key `used` by (scope, step id).
3. Take input signatures from the production's declared ports, not from
   the bank's uses. Declare ports on every variable-arity production,
   then remove `EXTRA`.
4. Add a test to `procedure/tests` with a planted check-only rival, and a
   supposition whose step ids repeat the outer trace's.
5. Rerun `solve.py`, and correct the status line in `CLAUDE.md`.

### B2. Two methods fail on part of their declared box

**Where.**

- `bisect_parallelogram_from_point`, case "E on a diagonal". This covers
  E anywhere on AC or BD, produced or not, including the centre and the
  four vertices (u, v) ∈ {(0,0), (1,0), (1,1), (0,1)}. The trace is:
  - s1 `rec.on_line`;
  - s2 `g.join` of that diagonal;
  - s3 I.34 on h1, as the last step.

  `figure_findings` reads every conjunct of the last result
  (`productions.py:2041`). I.34's conjunction includes the triangles cut
  by the *other* diagonal (ABD = BCD, or ABC = ACD), and that diagonal is
  never drawn. So `check.py` fails every such instance with "the last
  step s3 speaks of the straight line BD, which is not drawn". This was
  85 of 405 edge draws, which is every grid point on a diagonal.

  The family's constraints include these cases in so many words ("on a
  side or at a vertex are all included"; "when E is the centre … the
  item's 'a given point' includes it").
- `isosceles_perpendiculars_sum` at `base_angle_deg = 45`, which is inside
  [1, 89]. The apex angle is then right, so the foot G of the
  perpendicular from A on BC is C itself. `rec.ray` (`solve.py:758`)
  asserts the foot is distinct from C (`productions.py:1442`), so no
  trace is produced. The two cases the solver knows, "G between B and C"
  and "G beyond C", leave out "G at C", where the perpendicular from A is
  the side AC.

**What the governing text says.**

- §7.16 rule 1: each bank problem stores a trace for every step a learner
  takes.
- §7.16 rule 2: every step passes the check.
- The family's declared box is what Translate certifies
  (`procedure/README.md`: `support` with `status: "certified"` over the
  declared parameter set).

Review 1 B3 classed a method that covers only part of its box as
blocking. The response to review 2 reports uniform sweeps only. These
cases have measure zero, and only edge draws reach them.

**Fix.**

1. `bisect_parallelogram_from_point`: end the on-diagonal case with
   `g.state` of the one conjunct the goal needs, the drawn diagonal's
   halves. Alternatively, make `figure_findings` read, on the last step,
   only the facts the family's ✓ consumes. Prefer the first, because the
   trace should state what it concludes.
2. `isosceles_perpendiculars_sum`:
   - Either add the third case, recognized by a third `rec.ray` option:
     at a right apex, AC itself is the perpendicular from A, the
     parallel through D meets AC, and the argument is the same with H on
     AC.
   - Or exclude 45° in the constraints with its reason and record it as
     `restricted`.
3. Add edge draws to the sweep for every measure-zero case that a
   family's constraints name, and run them before calling a box covered.

## Serious

### S1. `c.I31.line` states a false parallel when the point is on the line

**Where.** `productions.py:1534` (`_want_I31_line`) does not check that P
is off the straight line AB. With A (0,0), B (1,0) and P (0.5,0), the
production accepts the step and records `["par", "AB", "PK"]` for a K on
AB itself. The numeric guard in `trace.py` passes it as well, because
cross product 0 counts as parallel. `menus.py` runs the same function, so
degenerate bindings also count as rivals.

**What the governing text says.**

- The module docstring: "Facts are never assumed true because the
  drawing makes them look true."
- §7.16 rule 12: "the step check … fails on inputs outside its ports or
  bounds".
- I.31 is "through a given point" off the line. Euclid's parallels never
  meet (Def. 35), and a line is not parallel to itself.

The bank never takes this branch today: `rectangle_point_squares` and
`bisect_parallelogram_from_point` recognize "on a side" first. But
nothing stops a trace or a rival binding from taking it.

**Fix.** Assert `not collinear(P, A, B)` in `_want_I31_line`, as `_want_I12`
already does. Then rerun the menus.

### S2. `equiangular_is_equilateral` admits a three-step route that skips "the manner of I.6"

**Where.**

- `productions.py:922–938` (`_I26`): `other = (tris[0] - {first}) or
  {first}` lets a triangle be paired with itself.
- With h1 (ABC = ACB), `ax.common` on the angle at A and `ax.common` on
  BC, I.26 on (A, B, C) ↔ (A, C, B) returns AB = AC (tested). I.4
  accepts the same self-pairing (Pappus's proof of I.5).
- The family masks only I.6.

**What the governing text says.** The item asks for a proof "after the
manner of Euclid's sixth proposition". `families.json` records the item
as "by supposing two sides unequal and reaching an absurdity, not by
citing I.6".

- Note 55 G2 and §7.12 item 7: what the statement withholds is withheld
  by the family's mask, which the checker enforces.
- §7.16 rule 11: at G10 every admitted route must match a stored trace.

The stored trace (two suppositions per pair of sides, `c.I3.on`, I.4 and
the whole and its part) is the right one. The palette lets the item be
answered without it.

**Fix.**

1. Mask I.26 in this family, with the reason: the self-pairing is
   Pappus's argument, not I.6's.
2. Whether I.4, I.8 and I.26 should accept a triangle paired with itself
   at all is O2. Until O2 is settled, the mask is the safe fix.

### S3. Recognitions that decide a position a recognition already decided

**Where.**

- `csc1874jan_6` and `csc1874jan_6_oblong`, through `_right_transfer`
  (`solve.py:841`). s16, s22, s25, s29, s35 and s38 (s15–s37 in the
  oblong reading) are six `rec.ray` decisions each.
  - They decide E on the ray AB, P on the ray EG, B beyond E from A, G on
    the ray DC, P on the ray GE and C beyond G from D.
  - s3 ("away from K, between A and B") and s7 ("towards K, between D
    and C") already settle every one of them.
- `cop1889_7b` s8 (`rec.ray`: E on the ray DK) restates s4 ("towards
  K").
- Together that is 13 of the bank's 14 `rec.ray` steps. Only
  `ont1873b_6` s2 decides something new.

**What the governing text says.**

- §7.16 rule 1: the trace lists the steps a learner takes. A learner who
  has seen that E falls between A and B does not decide it again.
- §7.16 rule 4: every trace step is a graded commit.
- Rule 7: the method must not be inflated.

These steps also put `rec.ray` into Split as a recognition unit that
almost no step of the bank needs.

**Fix.** Pass the earlier `rec.meets` outcome into `_right_transfer` and
drop a `rec.ray` whose answer it settles. Keep `rec.ray` only where no
earlier step decided the position.

## Minor

- **M1. `g.produce` draws a line that was never drawn.**
  - `_produce` (`productions.py:277`) does not require the finite line
    AB, and `_covered` (`productions.py:1976`) counts a ray as covering
    the line from its origin.
  - 11 of the bank's 22 produce steps produce an undrawn line:
    - `cop1889_7b` s5;
    - `csc1874jan_4` s3 and s4;
    - `csc1874jan_6` s4 and s8, and both of these in the oblong reading;
    - `ont1873b_6` s5;
    - `ont1873b_7` s4 and s5;
    - `ont1875_6` s3.
  - The reasons say so ("draw the straight line EO and produce it beyond
    O", "draw the bisector from A and produce it"). Post. 1 and Post. 2
    are two declared gestures (note 43 Q1), and these steps fold the join
    into the produce.
  - Fix: either require the segment in `_produce` and add the joins, or
    declare a third base gesture ("draw the straight line through two
    points, as far as need be") with its gesture contract.
- **M2. Reasons that say more than the step states** (§7.16 rule 1).
  - `cop1888_3b_common_segment` s1: `g.point` with no object accepts any
    point. Its reason places E "on the same side of AC as D, beyond BD
    from C", and nothing checks that.
  - `csc1873aug_6` s1: `rec.on_line` adds "the triangle to use is ADC".
  - `ont1873b_6` s2: `rec.ray` "same" is reported as "G is between B and
    C".
  - `ont1873b_7` s6: `rec.sector` adds "so the line EO cuts the sides AB
    and CD".
  - `ont1874_6` s1: `rec.between` adds "so CD produced beyond D meets
    AB".
  - Fix: state only the classification; put the consequence in the reason
    of the step that uses it.
- **M3. Free picks still unmarked.**
  - `cop1888_3b_about` s1: which of the k lines is produced.
  - `ont1875_5` s20–s21, and every `exterior_angles_four_right` instance:
    the corner the fan of diagonals is drawn from.
  - `csc1873may_5` s2: which side of AC the equilateral triangle is
    described on.
  - Fix: add `free` with the class, as review 2 S6 asked.
- **M4. The rejected rectangle definition is still in the signature.**
  - `def.rectangle` is registered (`productions.py:754`), and its
    docstring still argues for granting all four angles.
  - `def.parallelogram` (`:679`), I.34 (`:1068`), I.35/36 (`:1657`,
    `:1662`), `norm` and `_lines_named` all still accept the `rect` kind.
  - No family uses it, but it sits in every family's full palette. Any
    future `rect` given would revive the union of two definitions that
    review 2 S1 removed. Fix: delete `def.rectangle` and the `rect` kind.
- **M5. Two boxes break DOMAIN.md's ratio rule** (ratios within
  [1/5, 5]). `trapezium_midline_halves` has AB and CD in [0.1, 0.8]
  (AB/CD up to 8). `right_triangle_cut_off` has AB and BC in [0.1, 0.6]
  (up to 6). Review 2 S5 missed them. Bound the ratio in the constraints.
- **M6. `figure_findings` does not see the triangles of triangle
  propositions.**
  - Squares (`S:`) are exempt, and `with_triangles` checks only that the
    vertices are not in one straight line. So I.47 (whose result names
    only squares) on a triangle with an undrawn side passes, and so do
    `lem.sq_of_equal` and `lem.equal_squares`.
  - No stored trace does this today: kite method 2 joins AC first.
  - Fix: have `figure_findings` read the triangle a `triangles=`
    production is given.
- **M7. `perpendicular_shortest` branches on the sign of QR in code**
  (`solve.py`, `X, h = ("C", h2) if qr > 0 else ("B", h1)`).
  - The step sequence is the same, and `fig.same_angle` reads the side.
    But the trace's `case` does not say which right angle the learner
    takes, so conformance will meet the mirror route without a record.
  - Fix: record `case`, or mark it `free` with the class "the right angle
    on R's side".

## Open questions (nothing governing settles them)

- **O1. Are constructions and identities rivals at an inference site?**
  - With the kind function at relation × magnitude type (`=:a`, `>:s`,
    …), most angle sites carry the same cards: `c.I9` on 344 menus,
    `c.I12` on 345, `c.I11` on 312, and `ax.common` (X = X) on 415.
  - Note 54 C1 and §7.15 item 13 read literally make them rivals. A
    construction "concludes" a fact about a point it creates, and
    `ax.common` concludes an identity.
  - Item 13 says the choice gate presents the union of every caller's
    menus. With B1 fixed, a pick such as `pick:=:a:I.32.sum` would be
    graded among about 15 cards, most of which make no statement about
    the figure the learner is reasoning on.
  - Whether a pick at an inference site ranges over constructions and
    trivial identities, and how fine the subject's kind function must be,
    is a procedure question for `docs/theory/` (an amendment to note 54).
    It must be settled before Split, not by convention here.
- **O2. Self-pairing in I.4, I.8 and I.26.** Pappus's proof of I.5 pairs
  a triangle with itself. Whether the admissible editions accept that use
  of I.4 and I.26 in a rider decides whether the productions may accept
  `first == other`. It is an edition question (H4), like review 2 O5.
  S2 is the safe fix until it is answered.
- **O3. Methods still not stored.** Review 2's "Methods" list still
  stands, except kite and least-perimeter, which are now stored. It
  includes:
  - `midpoints_line_parallel` by I.4, I.27 and I.33;
  - `square_opposite_sides_parallel` by I.28 in its exterior form, or by
    the diagonal;
  - `two_isosceles_same_base` by bisecting AB;
  - `perpendicular_shortest` by I.16 or I.32;
  - `square_midpoint_squares` by EFGH as a square;
  - `square_on_diagonal` by `c.I11`;
  - `parallel_bisects_other_side` by the parallel through C, or by
    I.38–I.40.

  Rule 11 binds these at G10, not now. But every one that G10 admits
  turns into a `plan` decision on both traces (note 54 C4), and that
  changes the step types Split sees. Decide now which of them the
  palette admits. Store those, or record why the route is refused.

## Each trace

"Box" means the stored method passes ✓, the figure check and `steps_ok`
on the sweep and the edge draws.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept (I.32 twice, angle of the square) | yes | B1 |
| cop1888_3b_about | angles_about_point_four_right | accept | yes, on-a-line included | M3 |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | |
| cop1888_3b_common_segment | no_common_segment | accept (note 52 supposition) | yes | M2 |
| cop1888_3b_half_difference | half_difference_of_supplements | accept (sum form, `goal_reading`) | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes (k = 2 and k = 22 edges) | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes | |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted, note 55) | yes | |
| cop1888_6ii | parallels_equal_inclinations | accept | yes, all four cases | |
| cop1889_2 | equiangular_is_equilateral | accept (I.6's argument four times) | yes | B1 (scope picks), S2 |
| cop1889_3b | sss_equal_in_every_respect | accept | yes | |
| cop1889_5b | perpendicular_shortest | accept | yes | M7 |
| cop1889_6b | square_opposite_sides_parallel | accept | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept | yes | S3 (s8), M1 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes | |
| cop1889_9 | square_midpoint_squares | accept (106 steps) | yes | O3 |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes, both sides | M2 |
| csc1873may_5 | square_on_diagonal | accept (82 steps) | yes | M3 |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes | |
| csc1874jan_4 | quad_bisectors_angle | accept | yes | M1 |
| csc1874jan_6 | rectangle_point_squares | accept, minus the six redundant recognitions | yes | S3, M1 |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept, minus the six redundant recognitions | yes | S3, M1 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes | M5 |
| ont1873a_8 | midpoints_line_parallel | accept | yes | O3 |
| ont1873b_6 | isosceles_perpendiculars_sum | accept | **no: fails at 45°** | B2, M1, M2 |
| ont1873b_7 | bisect_parallelogram_from_point | accept | **no: fails with E on a diagonal** | B2, M1, M2 |
| ont1874_6 | two_isosceles_same_base | accept | yes | M2 |
| ont1874_7 | right_triangle_cut_off | accept | yes | M5 |
| ont1875_5 | exterior_angles_four_right | accept (fan of triangles; Cor. 1 masked) | yes, n = 3–12 | M3 |
| ont1875_6 | parallel_bisects_other_side | accept (s19 now ASA) | yes | M1 |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes | |

## The productions

These were checked by hand against Book I, many with adversarial inputs.

- **Sound as registered:**
  - the base gestures;
  - `fig.*`;
  - the axioms, including the unequal forms, `ax.cancel` on ">" and
    `ax.whole_part_sum`;
  - I.13 (with note 52's input), I.15, I.16, I.17, I.19, I.20, I.27,
    I.28.int, I.28.ext, I.29.alt, I.29.int, I.29.ext, I.30, I.32.sum,
    I.32.ext, I.32.cor1, I.33, I.34, I.35/36, I.37/38, I.39/40, I.47 and
    I.48;
  - `def.circle`, `def.right`, `def.square`, `def.square_from`,
    `def.parallelogram_from` and `def.rhombus`;
  - the tools `c.I1`, `c.I3`, `c.I3.on`, `c.I9`, `c.I10`, `c.I11` and
    `c.I12`;
  - `ax.absurd` and `ax.not_unequal`.
- **Accepts what it should refuse:** `c.I31.line` with the point on the
  line (S1). I.4 and I.26 with a triangle paired with itself (S2, O2).
- **Accepts a step that folds a base gesture:** `g.produce` (M1).
- **Dead:** `def.rectangle` and the `rect` kind (M4).
- **Base and readers (note 43):** `BASE` is exactly the six productions
  with a gesture, and `READERS` is empty. Both are consistent.
- **Suppositions:** `cop1889_2` (four) and `cop1888_3b_common_segment`
  conform to note 51 N1–N4 and note 52 P1–P4. Only `arg:`, `fig:` and
  scope steps are used as inputs. Each supposition ends in `ax.absurd`,
  and each result is `["not", supposed]`.
- **Grants (note 55):** they are recorded with their words for the seven
  I.13 families and for I.32 in `exterior_angles_four_right`. I.32
  Cor. 1 is masked there with its reason. `oblig.py` finds no other
  obligation.

## Order of fixes

1. **B1.** Repair `menus.py` (searchable checks, scoped ids, declared
   ports, fail closed), add the planted tests, and rerun. Every pick and
   every step type Split will see depends on it. Settle O1 at the same
   time, in `docs/theory/`, because it decides what the repaired search
   should count.
2. **B2, S1, S3**, in one pass of `solve.py` and `productions.py`. Add
   edge draws to the sweep for the measure-zero cases each family's
   constraints name.
3. **S2 and O2.** Mask I.26 in `equiangular_is_equilateral` now. Answer
   O2 from the editions.
4. **M1–M7.** M1 needs a base decision: join first, or declare a line
   gesture.
5. **O3.** Decide the admitted methods before Split, because each one
   adds a `plan` decision.
6. Rerun `solve.py`, then review again before Split.

## Response (2026-11-26)

| Finding | What was done |
|---|---|
| B1 | [Note 57](../../../docs/theory/57-rivals-at-inference-sites-resolution.md) settles O1 and states the search's requirements (R1–R3). Every taught production now declares its input ports (typed fact ports where it refuses other kinds) and the kinds it concludes, in `productions.py` (`DECL`), and every run is held to both (`ContractError`, which no search catches). A production with a missing declaration fails at import. `menus.py` searches the declared ports only (no signatures learnt from the bank, no `EXTRA`), runs `options` as listed results (the `def.*` checks now list theirs), fills a monotone `fact*` port with every accessible fact, supplies a parallel's extra points lazily as the step builder does (`extras=k`, `P.extra_names`), keys uses by (scope, step id), and marks a menu incomplete when a palette production cannot be evaluated. Several productions now read their inputs fail-first (I.4, I.8, I.26, I.27, I.28.ext, I.35/36, I.39/40, `c.I3.on`) so that the exact search ends within its bound. `tools/test_menus.py` plants a listed-results rival, a supposition with repeated step ids, an unsearchable production, a contract breach and a typed-port refusal. Every menu in the bank is complete. The status line is corrected. |
| B2 | `bisect_parallelogram_from_point`: the on-diagonal case ends with `g.state` of the halving conjunct of I.34. `isosceles_perpendiculars_sum`: `rec.ray` answers "at" when the point is the vertex, and the trace takes the case "G falls at C". The sweep now takes edge draws: the 405-point grid and the base angles 1°, 44.9°, 45°, 45.1° and 89° all pass. |
| S1 | `c.I31.line` refuses a point on the line. |
| S2 | I.26 is masked in `equiangular_is_equilateral`, with its reason. O2 is settled below, so the self-pairing route is refused as well. |
| S3 | A recognition's outcome is recorded (`seen_order`, `seen_ray` in `line_meet`), and `ray_side` takes a `rec.ray` only where no earlier step decided the position. |
| M1 | `g.produce` takes the drawn straight line it produces (Post. 2); `Trace.produce` joins first (Post. 1) where the line is not drawn. No third gesture. |
| M2 | The five reasons state only the classification. `cop1888_3b_common_segment` takes "a point E", marks it `free` with its class, and adds `rec.between` for BD inside the angle EBC. |
| M3 | `free` on the produced line (`angles_about_point_four_right`), the first diagonal of the fan, and the side of AC for the equilateral triangle. |
| M4 | `def.rectangle` and the `rect` kind are deleted. |
| M5 | The two families bound their length ratios to [1/5, 5]. |
| M6 | `figure_findings` reads the triangles a triangle proposition is given: each side must be drawn. |
| M7 | `perpendicular_shortest` recognizes R's side (`rec.ray`) and records the case. |
| O1 | Note 57: role does not exclude a card; the grain is note 54 C1's. |
| O2 | `search/self_pairing.tsv`: of the 39 editions, 35 have OCR, and none pairs a triangle with itself; I.4, I.8 and I.26 now refuse it (DOMAIN.md, Editions). |
| O3 | Stored, each with a `plan` decision on every trace: `perpendicular_shortest` by I.17, I.16 and I.32; `square_opposite_sides_parallel` by interior angles, an exterior angle and a diagonal; `midpoints_line_parallel` by I.4, I.27 and I.33; `square_on_diagonal` by I.11; `parallel_bisects_other_side` by the parallel through C. Not routes in this palette: `two_isosceles_same_base` by bisecting AB needs two perpendiculars at one point on one side to coincide, and no production concludes that; `parallel_bisects_other_side` by I.38–I.40 needs equal triangles with one vertex on bases in one line to have equal bases, which is not in Book I. Not yet stored: `square_midpoint_squares` by EFGH as a square. Rule 11's route search at G10 finds what is left, and a method added there is split before the DAG is built. |
