# Trace review 11: Book I worked solutions and productions

2026-11-26. This is the eleventh independent review of P step 2 (*Trace*)
for Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.18 rule 1 (the family's ✓), and
  §7.2;
- notes 59–64 as notes 64 and 65 amend them, and note 65 (K1–K4: the
  item's readings, the move of a snap, named points and short arms, the
  ratio rule and the scale), which is what review 10's fixes implement;
- `DOMAIN.md` and `procedure/domain/families.json`;
- the decision "Book I: trace review 10 applied" (`docs/decisions.md`,
  2026-11-26) and the Response table of review 10;
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief).

Reviewed at commit 44a482b (main):

- `procedure/productions.py` (`item_figure`, `item_readings`, `snap_move`,
  `box_check`, `collinear(..., ask=)`, the measures, `figure_scale`);
- `procedure/tools/solve.py` (the solver wrapper with `SNAP`, `FIGURE`,
  `ANSWER`; `_frame_snap`, `_snap_rect`, `_snap_bp`, `_bp_answer`,
  `_snap_iso`, `_iso_figure`, `_snap_about`; the about-point,
  `isosceles_equal_to_triangle`, `quad_bisectors_angle` and
  `bisect_parallelogram_from_point` solvers), `tools/trace.py`,
  `tools/menus.py` and `tools/test_menus.py`;
- `procedure/domain/families.json`;
- the 34 stored problems in `procedure/bank/` (44 traces, 860 picks);
- `procedure/check.py` at the repo root.

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review11/`. Script names below are in that folder.
`repro10/` holds review 10's reproductions, copied unchanged. The sweep
tools (`sweep5.py`, `gen5.py`, `sweep5c_g.py`, `all.py`, `boundary.py`)
are copied from the earlier sweep folder.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Review 10's Response holds on the cases review 10
failed:

- The angles-about-a-point snap no longer depends on the method.
- Every snap's move is measured on the points, and the right-angle snap
  now leaves out what it would jump.
- The parallelogram's hand-written witness is gone, and `box_check` runs
  one function over the item's figure for every family.
- `collinear` logs a point's gap where a reading asks about one point, in
  the functions the decision lists.
- The polygon's sides are bounded.

The bank regenerates byte for byte, and no stored trace changed since
review 10 read them. All 44 stored traces are correct, complete proofs
of their drawn instances.

But note 65 is not implemented as written in four places, and the
stored methods fail inside the box in places the sweeps do not reach:

1. **The item's figure leaves out the points the statement fixes in proof
   families** (S1). Note 59 D1 and note 64 J6 put the points the
   hypothesis draws and the conclusion names in the item's figure.
   `item_figure` takes only the givens and one family's answer. In
   `quad_bisectors_angle` the box keeps O within the margin of CD
   (0.8% of kept draws). In the quadrilaterals with a thin angle at A or B,
   the stored method fails in 46% of draws.
2. **A snap is not checked again after it moves the figure** (S2). In the
   parallelogram, E snapped onto one diagonal's line can land within the
   margin of the other. The box keeps it, unstated, and the stored method
   is refused.
3. **The isosceles answer's free base is refused by the family's ✓** (S3).
   The method may now take CA as the base, but the goal still names BC.
4. **K4's ratio rule is applied to one family only** (S4). Four families
   keep named figures whose sides break 1/5 to 5, in 2–11% of kept draws.
5. **The stored methods fail in narrow bands of the box** (S5). In thin
   parallelograms 31% of kept draws fail, and in thin quadrilaterals 46%.
   The bands are under J7's 1%, so a sweep of 500 rarely sees them, and
   the edge grids never reach the constraint boundaries they lie on.

Counts: **0 blocking, 5 serious, 4 minor, 3 open questions.**

## What was run

- **Checks.**
  - `python3 -m pytest -q content/euclid-book1/procedure/tools/test_menus.py
    procedure/tests` passes 100 tests (30 and 70).
  - `python3 procedure/check.py content/euclid-book1` fails only on the
    missing `split.json` and `anchors.json`.
  - On a copy of the repo (`repocopy/`), `tools/solve.py` rewrites all 34
    bank files byte for byte: 860 picks, no fault (`solve_run.txt`). The
    bank is also unchanged between review 10's commit (d867aa1) and
    44a482b (`git diff --stat`).
- **Review 10's reproductions** (`repro10/`):
  - `about_freq.py`: 1,977 built draws, 691 with two lines within the
    margin of one straight line, all 691 stated;
  - `iso_anglesnap.py`: now refused where C would move 1.65°.
    `iso_snap11.py` grids base angles 44.5°–45.5° (41 angles, 5 bases
    and 7 positions of D): 1,030 snapped and kept, 300 left out, and the largest kept move is 0.979°.
- **Sweeps at J7's 500 per family** (`all.py 500 110`–`113`, outputs
  `sw_0.txt`–`sw_3.txt`; constrained generators where a family has
  constraints). There are 3 failures in two families:
  - `bisect_parallelogram_from_point`, 1 of 500: `rec.on_line` reads
    0.380° (S2);
  - `isosceles_equal_to_triangle`, 2 of 500: the family's check fails
    (S3).

  The Response's "0 failures in 34 families" does not reproduce at a
  different seed.
- **New searches.**
  - `sfp.py`: the statement-fixed points of six proof and construction
    families added to the item's figure, over 500 draws (4,000 for three
    of them).
  - `qb_thin.py`, `qb_one.py`, `qb_fail.py`, `thin_quads.py` and
    `prev_qb.py`: quadrilaterals in the box with an angle under 2.5°, at
    44a482b and at its parent.
  - `bp_resnap.py`, `bp_corner.py`, `bp_thin.py` and `bp_flip.py`: the
    parallelogram after a snap, its exclusions by reason, its thin
    shapes, and the other diagonal (`flipcopy/`).
  - `rect_resnap.py`: the rectangle after a snap.
  - `bp_answer_move.py`: the snap's move on the answer's points (O1).
  - `ie_fail.py`, `ie_rate.py`: the isosceles check against the free
    base.
  - `band_measure.py`: the share of the quadrilateral box in the thin band.
  - `k4_sides.py`: named figures' side ratios in every family with derived
    sides.
  - `con_edges.py`: edge grids on stated constraints.
  - `range_ends.py`, `angle_bands.py` and `flat_poly.py`: each angle
    parameter within 2° of its range ends, and polygons with an exterior
    angle of 1°–3°.
  - `boundary.py` (the Response's edge-grid tool), rerun on four
    families.

## Review 10's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1 about-point snap gated by the method | **Fixed** | `repro10/about_freq.py`: 691 of 691 stated. `_about_produced` is only the method's choice. |
| S2 right-angle snap moves too far | **Fixed** by K2 and `snap_move`. Which measure triggers it is O2 here | `iso_snap11.py`: largest kept move 0.979°. |
| S3 hand-written witness | **Fixed** (`_bp_witness` removed; `item_readings` in `box_check` for every family). The item's figure is too narrow (S1 here) | `bp_corner.py`: no exclusion rests on an undrawn diagonal or an outside meeting. |
| M1 forms tied to predicates | **Partly fixed**. Several point-on-line readings still log the bend (M2 here) | |
| M2 polygon sides | **Fixed** for the polygon. K4 is not applied to the other families (S4 here) | `flat_poly.py`: 200 polygons with an exterior angle of 1°–3°, all pass. |
| M3 `_snap_iso`'s scale | **Fixed** | |
| M4 `rec.meets` unlogged | **Fixed** | |
| M5 shadowed test | **Fixed** | 30 distinct test names |
| M6 edge grids | **Partly fixed**. `boundary.py` reaches the box's own boundaries, not the stated constraints (M3 here) | `boundary.py 40 21`: 0 edges found in `isosceles_equal_to_triangle` and `quad_bisectors_angle`. |
| M7 family texts | **Fixed** in the texts. The isosceles goal was not changed with its method (S3 here) | |
| O1, O2, O3 | **Settled** by note 65 K1–K3. K2's scope and K1's grounding of an angle snap remain open (O1, O2 here) | |
| Rerun | **Reproduced** except "0 failures" (see *What was run*) | |

## Blocking

None. Every stored trace is a correct proof of its instance.

## Serious

### S1. The item's figure leaves out the points the statement fixes in proof families (note 59 D1, note 64 J6, note 65 K1)

**Where.** `productions.item_figure` takes the given points, the given
segments and stated lines, and `BOX["answer"]`. `solve.ANSWER` holds one
family's answer (the parallelogram's). The decision says this is "the one
family whose answer is unique". Every family text says "The item's figure
is the given points and lines".

**What the governing text says.**

- Note 59 D1: the item's figure is "the givens, the points and lines its
  hypothesis says are drawn, and those its conclusion speaks of".
- Note 64 J6: the declared relations and the collapses are relations
  "among the given points and the points the statement fixes, including
  the points of the construction it asks for".
- Note 65 K1 gives as its reason that a construction is in the item's
  figure "because every correct answer draws it". The same holds for
  every point a proof's statement fixes and names: every correct proof
  draws it.

Seven families declare such points under `construct`:

- O in `quad_bisectors_angle`, where the bisectors meet;
- M and N in `trapezium_midline_halves`;
- G in `isosceles_perpendiculars_sum`, the foot from A;
- E in `two_isosceles_same_base`, where CD produced meets AB;
- D in `right_triangle_cut_off`;
- B and D in `square_on_diagonal`, the unique answer (M1);
- E in `bisector_bisects_reentrant`, a free extent on a fixed line.

None is in the item's figure. K1 as written ("the construction the
statement asks for") narrows J6 without saying so, and K1's own reason
does not support the narrowing.

**Reproduction.**

- `sfp.py` adds these points and the segments the statement names (AO, BO;
  MN; AG with BC produced; CD produced to E; BD) to `item_readings`.
  - In `quad_bisectors_angle`, 32 of 3,999 kept draws (0.8%) have O
    within the margin of CD. The box keeps them, and nothing is stated.
    Example: A (0.2221, 0.8067), B (0.0338, 0.3493), C (0.3686, 0.0584),
    D (0.3691, 0.7362), O 0.533° from CD.
  - The other five families have no reading within the margin, except
    `isosceles_perpendiculars_sum` at the declared 45° case (G is C).
- `qb_thin.py` makes 400 quadrilaterals in the box (convex, every angle
  1°–179°, every side at least a fifth of the longest, coordinates in
  [0, 1]) with angle A under 2.5°.
  - The stored method is refused in 187 of them (47%): 146 by
    `fig.same_angle` and 41 by `rec.meets`.
  - Of the 99 draws with A under 2°, the item's figure with O and AO, BO
    reads within the margin in 81. D lies within the margin of the
    bisector AO, because the half-angle DAO is under 1°.
  - `thin_quads.py` puts the thin angle at any corner: 137 of 300
    refused. `prev_qb.py` gives the same rate at 44a482b's parent, so the
    failure is not new.
- `qb_fail.py` is one such draw from the plain constrained generator
  (1 in 4,000). Angles A 1.78°, B 178.32°, C 1.93°, D 177.97°: `rec.meets`
  reads 0.89°.
- Two other families reach the same rule by hand. `bisector_bisects_reentrant`
  and `bisectors_of_supplements_right` give their bisected angle the
  range [2, 178], so that each half keeps the 1° margin.

**Why it matters.**

- The box keeps figures whose drawn construction shows an exact relation
  it does not state (O on CD), against F4.
- It also keeps figures where every method that draws the bisectors meets
  a reading within the margin. A point the statement fixes is not a
  method's free choice, so K1's remedy ("removed by the method's free
  choices or by one of its cases") cannot apply.
- What the box keeps then depends on which readings the stored method
  happens to make, which is the dependence J6 and K1 remove.

**Fix (general rule).**

- The item's figure is note 59 D1's: the givens, the points and lines
  the hypothesis draws, the points the conclusion names, and the answer
  where every correct answer draws it.
- Each family declares these as a function of the given figure, from its
  `construct` entries, never as a list of readings. The function draws
  each one as far as the statement draws it: a free extent on a fixed
  line is not a point, but the line is.
- The [2, 178] ranges of the two bisector families then follow from the
  readings and need no hand-set range.
- Amend K1's first bullet to say this, with D1 and J6 as its source.

### S2. A snap is not checked again after it moves the figure (note 61 F4, note 62 G4, note 65 K1)

**Where.** `_frame_snap` finds the lines E (or P) is within the margin of
before it moves, and snaps to the first, or to two that cross (G4). It
does not measure the declared relations again after the move. `box_check`
then runs the item's readings, which see only drawn lines. Its docstring
assumes that "a relation the family declares has been snapped to and
stated before this runs".

**Reproduction.**

- `bp_resnap.py`, 600 parallelograms near the centre at angles 1°–10° or
  170°–179°: 8 are refused by `rec.on_line`.
  - Example: AB 0.2732, AD 0.4735, angle A 175.69°, u 0.6476, v 0.5141.
    Before the snap, E is 1.347° from AC and 0.442° from BD. It snaps onto
    BD and is then 0.909° from AC, which is neither snapped nor stated.
  - The diagonals are not drawn in the item's figure, so no item reading
    sees it. The method's `rec.on_line` reads it and is refused.
- `sw_2.txt` (the 500 sweep) shows the same failure: `rec.on_line` at
  0.380° after a snap onto BD.
- `rect_resnap.py`, 800 rectangles: 4 kept draws have P stated on AC and
  0.85° from BD by J1's gap. The stored method passes, but the figure is
  within the margin of a declared relation it does not state (F4).
- Where the second line is drawn, the item's readings catch it and the
  box leaves the figure out (`bp_corner.py`: "E on CD 0.134°" after a
  snap onto AD), even where G4 would snap both together.

**Fix (general rule).**

- A snap is closed: after the move, every declared relation is measured
  again on the snapped figure.
- Any relation then within the margin snaps jointly with the first, where
  the joint move is within the margin (G4, K2). Otherwise the box leaves
  the configuration out.
- One function does this for every snapping family, so that
  `snap(snap(x)) = snap(x)`.

### S3. The family's ✓ refuses the isosceles answer on a base other than BC (§7.18 rule 1; note 65 K1; review 10 M7)

**Where.** Review 10's Response made the base the method's free choice:
`isosceles_equal` takes the first of BC, CA, AB whose apex falls apart from
the opposite corner. The family's `goal` in `families.json` still states
BE = CE and ABC = BCE. `_family_check` compares the last result with that
goal. The method's own `g["goal"]` names the chosen base, but the family's
✓ does not read it.

**Reproduction.**

- `ie_fail.py`: A (0.6436, 0.5791), B (0.9523, 0.6058), C (0.7975,
  0.8531), with angles 55.7°, 62.9° and 61.4°, so scalene by the margin.
  The method takes the base CA and proves AE = CE and ABC = ACE, a correct
  construction that a teacher accepts. The check fails.
- `ie_rate.py`: 3,000 constrained draws, 8 on the base CA (0.27%), all 8
  refused.
- `con_edges.py`: 3 of 150 edges on the scalene margin fail the same
  way. The case lies at that boundary: where angles B and C differ by
  about 1°, the apex on BC falls near A.

**Why it matters.** ✓ is the independent oracle (§7.18 rule 1). Here it
refuses a correct answer that the item's words ("an isosceles triangle
equal to the given triangle") admit. K1 says that answer is not unique.

**Fix (general rule).** Where the answer is not unique (K1), the family's
goal states the whole answer set (here any base, as an `any` of the three
statements). It never states one method's choice. A change to a method's
free choice is checked against the family's ✓ before it is applied.

### S4. K4's ratio rule binds the named figure in every family, but is applied in one (note 65 K4; DOMAIN.md)

**Where.** K4: "It binds the sides of the figure the item names (a
triangle's, a quadrilateral's, a polygon's, a rectangle's), whether they
come from a length box or from free points." The decision applies it to
`exterior_angles_four_right` only.

**Reproduction** (`k4_sides.py`, 500 draws per family, stated constraints
applied, kept draws only):

| Family | Named figure | Kept draws outside [1/5, 5] | Smallest ratio |
|---|---|---|---|
| `bisecting_diagonals_parallelogram` | ABCD | 57 of 498 (11.4%) | 0.015 (angle 178.6°, halves 0.376 and 0.383) |
| `trapezium_midline_halves` | ABCD | 21 of 451 (4.7%) | 0.128 |
| `isosceles_least_perimeter` | ADC | 11 of 436 (2.5%) | 0.112 |
| `sss_equal_in_every_respect` | ABC, DEF | 9 of 493 (1.8%) | 0.065 (angle A 2.2°) |
| `perpendicular_shortest` | PQR | 3 of 457 (0.7%) | 0.196 |

Families with no such draws: the right triangle, the hypotenuse square,
the two isosceles triangles and the perpendiculars.

**Why it matters.**

- K4's own argument needs every side of the named figure to be at least
  the scale: "the collapses of the named figure then coincide with the
  domain's own angle bound".
- In these families a corner beside a short side is cut as a collapse,
  or kept, by J1's bend, not by the domain's angle bound. That is the case
  K4 says no longer arises.
- The sampled distribution (§7.2) differs from the domain rule the note
  names.

**Fix (general rule).** Every family whose named figure has sides derived
from its parameters bounds each of them, against every other side, at 1/5
to 5. The bound is a constraint derived from the named figure, the same
for every family, so no family states it by hand.

### S5. The stored methods fail inside the box in narrow bands that the sweeps cannot see (note 65 K1, note 64 J6–J7)

**Where.** K1: "A method's own reading within the margin is the method's
failure … removed by the method's free choices or by one of its cases."
The bands below are kept by the box. In them, the stored methods are
refused by readings no free choice they have removes.

**Reproduction.**

- **Parallelogram.** `bp_thin.py`, 600 draws with angle A within 3° of
  0° or 180°: 129 kept, of which 40 fail (31%):
  - 28 by `I.29.alt`;
  - 5 by `rec.meets`;
  - 5 by `rec.sector`;
  - 2 by `rec.on_line` (S2).

  `bp_corner.py 3000 17` finds the same in the plain box: 3 of 3,000
  (`I.29.alt` twice, `rec.on_line` once). `bp_flip.py` takes the other
  diagonal:
  - for AB 0.26565, AD 0.20726, angle 177°, u −0.85545, v 0.46526 it
    passes, so the method's rule for choosing a diagonal picked the
    failing one;
  - for AB 0.32306, AD 0.24543, angle 2.374°, u −0.84267, v 1.25164 both
    diagonals fail (`fig.area_split` 0.671°). The method needs a case, or
    the item's figure is missing a reading.
- **Bisectors of a quadrilateral.** Of `qb_thin.py`'s failures, 52 have
  A between 2° and 2.5°, where the item's figure, even with O, reads
  nothing within the margin. The method's free point K on the bisector is
  placed with a short arm AK, and `fig.same_angle`'s `triangle(K, A, D)`
  reads the bend on that arm (`qb_one.py`: 0.818°, with BO 0.0072).
  Placing K at least the scale from A is a free choice that would remove
  these.
- **Why the sweeps miss them.** The thin bands are about 0.01–0.2% of the
  box (`band_measure.py`: 2 of 20,000 constrained quadrilaterals
  have A or B under 2.5°). J7's 500 draws are sized for a 1% band.
  `boundary.py` bisects between a kept and a left-out draw, and these
  bands lie on the stated "every angle at least 1°" bound, which the
  generators enforce before the box sees a draw (M3).

**Fix (general rule).**

- Every stored method is run over a grid concentrated within a few margins
  of each stated bound of its family (every angle stop, every ratio stop,
  every scalene or convexity margin). Such a grid is built from the
  constraints, not listed by hand.
- Each failure there is removed by the method's free choices (an extent
  of at least the scale, the better diagonal), by a case of the method,
  or, where S1's readings show the item cannot be shown, by the box.

## Minor

### M1. `square_on_diagonal`'s answer is unique, but not declared (note 65 K1)

The square on a given diagonal is fixed by the statement: every correct
answer draws B and D at the same two places. `ANSWER` has no entry for
it. The decision's "the one family whose answer is unique" is therefore
wrong.

There is no effect on the box. `sfp.py` finds 0 of 500 draws with a
reading of B, D or the sides within the margin, as expected: B and D are
|AC|/√2 from A and C, and the corners are 45° or 90°.

*Fix:* follows from S1. Declare every family's statement-fixed
construction, the square included.

### M2. Some point-on-line readings still log the bend (note 64 J2; review 10 M1)

These `collinear` calls ask whether one named point lies on the line of
two others, but pass no `ask=` and log the bend on the shorter arm:

- `_on` (line 751);
- I.13's "A is off the line CD" (line 1317);
- I.15's (line 1325);
- `_foot_place`'s "the point is on the line" (line 2062);
- `_want_I12`'s (line 2149);
- `_want_I31_line` (line 2159).

No box verdict changed in this review's sweeps, but J2 says that "a
co-exact reading made outside these functions is a defect".

*Fix:* every reading of one point against the line of two others passes
`ask=` (that point's gap), and only the question "three points make a
triangle" reads the bend.

### M3. The edge grids do not reach the stated constraints (note 64 J7; review 10 M6)

The Response says the edge grids reach "every boundary the box has,
declared or found by the item's readings". `boundary.py` draws both ends
from the constrained generators, so a stated constraint (an angle stop,
the scalene margin, convexity, a ratio) is never crossed.

- `boundary.py 40 21`: 0 edges found in `isosceles_equal_to_triangle` and
  `quad_bisectors_angle`.
- `con_edges.py` bisects instead between a valid draw and a raw draw on
  the constraint itself. 150 edges in each of seven families: 3 failures,
  all S3's, at the scalene margin. Random segments rarely approach the
  thin-angle stop, so S5 needs targeted draws, not this grid.

*Fix:* the grids of J7 include every stated constraint, as S5's rule
says.

### M4. `box_check`'s stated premise is not true of every family (note 65 K1)

`box_check`'s docstring and every family's "readings" text say that a
declared relation "has been snapped to and stated before this runs".

- S2 is a case where it has not.
- `isosceles_perpendiculars_sum` declares a relation (the right angle at
  C) that no item reading bounds as the code builds the item's figure
  (O2).

*Fix:* follows from S1 and S2. State in the family texts which item
reading bounds each declared relation, generated from the declarations.

## Open questions

### O1. Whether K2 measures the answer's points (note 65 K2 against its own reason)

K2's text: "A snap's move is compared on the points of the item's
figure". K1 puts the answer's points in the item's figure. K2's reason:
"The move says whether the snapped figure is the one the reader was
shown". The reader is shown the given figure, not the answer.

The code measures only the given figure (`solve.FIGURE`).
`bp_answer_move.py` measures the parallelogram's snaps with the answer's
meeting points included, matched by the side they lie on. In 3,000 draws,
363 are kept snaps with E off the centre. In 132 of them (36%), a meeting
point moves 1° or more (up to 25° where E is near the centre). Example:
AB 0.5236, AD 0.2711, angle 161.54°, u 0.7279, v 0.0513 snaps E onto AB.
The meeting with AB moves 4.5°, while the given points move 0.66°.

*What would settle it:* a clause in note 65 that names the figure K2
measures (the shown figure, or the item's figure with its answer). It
should be argued from what the reader sees before and after answering,
as F4 is. The code and the family texts then follow it.

### O2. Which measure a relation with two forms takes, and which item reading grounds an angle snap (note 64 J1, note 65 K1)

`isosceles_perpendiculars_sum` snaps "the angle C within the 1° margin of
a right angle". Its text says the same relation makes the foot G of the
perpendicular from A fall at C.

- J1 gives each relation one measure "fixed by its form". The angle form
  gives |C − 90°|. The point form (G at C) gives `apart_deg(G, C)`, which
  is larger wherever AC exceeds the scale.
- `iso_snap11.py`: of 1,030 kept snaps, 600 (58%) have G 1° or more from
  C before the snap (up to 2.25°). There no point reading is within the
  margin.
- K1 declares a relation "where an item reading within the margin bounds
  it". Without G in the item's figure (S1) no item reading bounds the
  right angle. With G in it, the reading G-at-C bounds it at the narrower
  band.

*What would settle it:* a rule in note 64 or 65 for a relation that two
of J1's forms can state, deciding which governs the snap and why. It
should be argued from what the reader sees. Then K1's grounding of an
angle relation should be stated: which of the item's readings bounds it.

### O3. Whether J7's risk is per box or per stated bound

J7 sizes a sweep to miss a 1% band with risk under 1%. S5's bands are
0.01–0.2% of their boxes, and the stored methods fail in 31–47% of them.
J7's edge-grid clause ("cover each declared relation and collapse") would
catch them, if the domain's stops count as declared collapses. J7 does
not say whether they do.

*What would settle it:* a clause in note 64 J7 that states whether the
domain's stops (angle, ratio, scalene and convexity margins) are among
the boundaries the edge grids must cover. If they are, it should also
give the risk a grid within a few margins of each stop must meet.

## Box exclusions

From `sw_0.txt`–`sw_3.txt`: 500 draws per family, left out by the box.
Families whose constraints the generic draw does not apply (the
trapezium, the least perimeter, the shortest perpendicular, the rhombus,
the parallels, the right triangle) include draws that break them, so
their counts are upper bounds.

| Family | Left out of 500 | Reasons |
|---|---|---|
| `bisect_parallelogram_from_point` | 28 | G4 (5); the answer line within the margin of a corner, or a meeting at a corner (23) |
| `isosceles_perpendiculars_sum` | 21 | feet E, F within the margin of each other or of DF, DE, AC, BC (base angles 1°–4°) |
| `sss_equal_in_every_respect` | 11 | the collapse of a thin triangle (S4 bears on it) |
| `intersecting_lines_four_right` | 11 | the collapse ABCDE |
| `parallels_equal_inclinations` | 15 | the collapses ABCD and APCQ; P, Q, D or B on a drawn line |
| `rectangle_point_squares` | 9 | a corner within the margin of a join from P (J3–J4) |
| `rectangle_point_squares_oblong` | 9 | the same |
| `quad_sides_exceed_diagonals` | 8 | the collapse ABCD |
| `angles_about_point_four_right` | 7 | a line within the margin of two others produced (G4) |
| `supplemental_angles_two_right` | 5 | the collapse ABCD; D on AB |
| `bisecting_diagonals_parallelogram` | 3 | the collapse ABCDO; O on AB |
| `perpendicular_shortest` | 3 | the collapse |
| `isosceles_least_perimeter` | 2 | B and D at one place (draws that break |D_offset| ≥ AC/5) |
| `no_common_segment` | 2 | A or C within the margin of BD |
| all others | 0 | |

- **Consistent with the texts and the notes:** every reason above,
  including the parallelogram's answer-line cuts. `bp_corner.py` shows
  that each one is charged to "E on a diagonal's line", whose own J1
  measure (E's gap) is not within the margin (J3–J4).
- **Narrower than the notes:**
  - `quad_bisectors_angle` keeps O within the margin of CD, and the thin
    quadrilaterals where AO reads within the margin (S1);
  - the parallelogram and the rectangle keep figures within the margin of
    a declared relation after a snap (S2).
- **Wider than the domain rule:** the five families of S4 keep named
  figures outside 1/5 to 5.
- **Fitted to a method:** none cut. The isosceles family's ✓ is fitted to
  the base BC (S3).
- **Angle bands** (`angle_bands.py`, each angle within 2° of its range
  ends): no failures in the eleven parametric families. Most such draws
  in the intersecting lines (132 of 150), the perpendiculars (76) and the
  supplemental angles (38) are left out by their stated collapse
  measures.

## Each trace

"Box" means the stored method passes the step check, the reading check at
the family's scale, ✓, *one name, one place* and the dead-step checks, on
this review's sweeps and targeted draws. No stored trace changed since
review 10 read all 44, and they regenerate byte for byte. I read again
`cop1889_7b` and `csc1874jan_4`, the two whose solvers this review fails.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | |
| cop1888_3b_about | angles_about_point_four_right | accept, the stored instance and the stated straight-line case | yes (691 of 691 stated) | |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | S1 (range set by hand) |
| cop1888_3b_common_segment | no_common_segment | accept (Simson's) | yes | |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes | S1 (range set by hand) |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | M2 |
| cop1888_6ii | parallels_equal_inclinations | accept | yes | |
| cop1889_2 | equiangular_is_equilateral | accept | yes | |
| cop1889_3b | sss_equal_in_every_respect | accept | yes, but 1.8% of kept draws break the named figure's ratio | S4 |
| cop1889_5b | perpendicular_shortest | accept, all three methods | yes (0.7% marginally outside the ratio) | S4 |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept, and the generated base-CA trace too | **no**: ✓ refuses the base-CA answer (0.27%) | S3 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes, but 11.4% of kept draws break the ratio | S4 |
| cop1889_9 | square_midpoint_squares | accept both | yes | |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes | |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes | M1 |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes (300 thin quadrilaterals pass) | |
| csc1874jan_4 | quad_bisectors_angle | accept | **no**: refused in 46% of thin quadrilaterals; O within the margin of CD kept (0.8%) | S1, S5 |
| csc1874jan_6 | rectangle_point_squares | accept | yes, but a snap can leave P within the margin of the other diagonal, unstated | S2 |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept | as above | S2 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes, but 4.7% of kept draws break the ratio | S4 |
| ont1873a_8 | midpoints_line_parallel | accept, both methods | yes | |
| ont1873b_6 | isosceles_perpendiculars_sum | accept: the stored instance, the 45° case and the foot-at-C case | yes (largest kept move 0.979°) | O2, M4 |
| ont1873b_7 | bisect_parallelogram_from_point | accept the stored instance and the generated cases | **no**: refused after snaps (S2) and in 31% of thin parallelograms (S5) | S2, S5, O1 |
| ont1874_6 | two_isosceles_same_base | accept | yes | |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept | yes (0 of 500 left out; 200 near-flat corners pass) | |
| ont1875_6 | parallel_bisects_other_side | accept both | yes | |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes, but 2.5% of kept draws break the ratio of ADC | S4 |

Every "no" concerns generated configurations of the family. Each stored
instance is a correct and complete proof, and a teacher accepts each.

## The productions

- **Changed since review 10, and sound as far as tested:**
  - `snap_move`: the best similarity by least squares, then each point's
    move at the scale times the similarity's factor;
  - `item_readings`' three forms. Reading (b) is bounded by the segment's
    span, and reading (c)'s arms are taken from the segments through a
    named point. The function also skips stated incidences, as K3 says,
    and every stated line in the bank is drawn end to end by given
    segments, so reading (b) over segments sees every stated line;
  - `_bp_answer`: a meeting at a corner keeps the corner's name, and the
    line is drawn to E;
  - `_snap_about`'s pairs and its G4 refusal;
  - the solver wrapper's one move check for all four snapping families;
  - `collinear(..., ask=)` in `on_ray`, `between`, `incident` and the line
    tests.
- **Short of note 65:**
  - `item_figure` without the statement's points (S1);
  - `_frame_snap` without a closing check (S2);
  - the isosceles goal against the method's base (S3);
  - K4 in one family only (S4);
  - the remaining bend readings of point-on-line questions (M2).
- **New choices in the methods.**
  - The isosceles base rule and the parallelogram's diagonal rule are
    free choices (F3, H4). They are grounded, but the first breaks ✓ (S3)
    and the second is not the better diagonal in every case (S5).
  - `_snap_about` moves the later line onto the earlier one produced.
    Which line moves is not stated in any note, but K2 measures either
    move alike, so this is not a finding.
- **Ports and faults:** no `ContractError` and no fault in the
  regeneration. The faults in the sweeps are those listed above.

## Order of fixes

1. **S1 first.** Amend K1 to note 59 D1's item figure, and build each
   family's statement-fixed construction from its `construct` entries.
   Then rerun `sfp.py` and `qb_thin.py`.
2. **S2.** Close every snap: measure every declared relation again after
   the move, snap jointly or leave out (G4, K2).
3. **S3.** State the isosceles goal over every base. Check a method's free
   choice against ✓ before applying it.
4. **S4.** Derive the named figure's ratio constraint for every family.
5. **O1–O3** as notes, then **S5**. Build edge grids on the stated bounds
   (M3), and remove each failure there by a free choice, a case or the
   box.
6. **M1, M2, M4.**
7. Rerun `solve.py`, the sweeps at 500 per family, the constraint grids,
   `bp_thin.py`, `thin_quads.py`, `bp_resnap.py`, `rect_resnap.py`,
   `ie_rate.py` and `k4_sides.py`. Then review again before Split.

## Response (2026-11-26)

Research notes 70 and 71 settle the open questions. The decisions entries
"Book I: trace review 11 applied" and "Book I: port sorts for every
production" name each rule the code implements.

| Finding | What was done |
|---|---|
| S1 | Note 70 L1. The item's figure is note 59 D1's: the givens, what the hypothesis draws, the points the conclusion names with the lines it names through them, free extents drawn as far as the scale, and a unique answer. `productions.statement_figure` builds them from each family's `construct` entries and its declared `figure` (`named`, `draws`, `extents`). `square_on_diagonal` and `right_triangle_cut_off` declare their unique answers. `sfp.py 200 5`: the method fails in 0 of the kept draws in every family. The only readings its own construction reports within the margin are in `isosceles_perpendiculars_sum` at a base angle of exactly 45°, where the foot falls at C. L1's one-name rule names that point C, and the script does not apply that rule. |
| S2 | Note 70 L2. Every snap is closed. After a move, every declared relation is measured again and either snaps jointly or is left out (`_frame_snap`, `_snap_about`). A snapped figure snaps to itself (`test_the_items_figure_and_closed_snaps`). `bp_resnap.py 300`: no kept figure is newly within the margin. `rect_resnap.py 300`: 0. |
| S3 | The isosceles goal is stated over every base, with the three equivalent statements normalised. `ie_rate.py 500 3`: 500 pass. |
| S4 | Note 65 K4 in every family. `box_check` applies the named figure's ratio stop (`named_figures`, `side_ratio`). `k4_sides.py 300`: 0 kept outside 1/5 to 5 in nine families. |
| S5 | Note 70 L5 and note 71. Stop grids are built from the declarations on every stated bound: each parameter's range ends, and the named figure's angle and ratio stops. Each grid draws within three margins of its bound, 500 per strip. They found two kinds of failure. (1) A bisector's point near a vertex was checked by an angle compared at a short distance. It is now checked by its distance from the bisector, as midpoints and feet already are. (2) In parallelograms too thin to have a readable inside, the method read the centre against a side. Note 71 N1 adds reading (d): a figure the statement speaks of by its area is read by its depth, and the box leaves it out where that depth is within the margin. A free point is now placed up to four times the scale along its line, which removes the one thin-quadrilateral failure. Results: 198 strips in 32 families, 78,624 draws, 0 failures. 35 strips are bounds that the families' boxes never reach, such as a square's angle stops. `bp_thin.py 600 3`: 80 kept, all pass. `thin_quads.py 300 3`: 600 kept, all pass. `qb_thin.py 300`: 0 method failures. `bp_corner.py 3000 17`: every exclusion is one of the item's readings. |
| O1 | Note 70 L3. A snap's move is measured on the given figure, the figure the reader is shown, not on the answer's points. |
| O2 | Note 70 L4. A relation is snapped by the measure of the form its statement gives it, and the readings it bounds are charged to it. |
| M1 | `square_on_diagonal`'s unique answer is declared (`_square_answer`). |
| M2 | `collinear(..., ask=)` in `_on`, I.13, I.15, `_foot_place`, `_want_I12` and the point-on-line check. |
| M3 | Covered by the stop grids under S5. |
| M4 | The family texts state which reading bounds each declared relation, and that snaps are closed. |
| Ports | Every production declares the sort of carrier each port takes (note 69 §5). `check.py`'s fit passes on every stored step. |
| Rerun | 34 problems, 860 picks. The trace stage was rebuilt through `pipeline.py run euclid-book1 trace` with 0 outputs changed. 33 menu tests and 138 procedure tests pass. `check.py` fails only on Split and Anchor. Sweeps at 500 per family: 0 failures in 34 families. Box exclusions per 500 are 326 in all: bisected diagonals 57, perpendicular shortest 52, trapezium 41, parallelogram 37, two triangles 26, perpendiculars 24, intersecting lines 14, parallels 14, least perimeter 12, rectangle 10, oblong 10, angles about a point 7, quadrilateral 6, cut-off triangle 5, supplemental angles 3, and 2 each in four others. Most of the increase since review 10 comes from the ratio stop applied by the box, which the generators of those families had not applied. |
