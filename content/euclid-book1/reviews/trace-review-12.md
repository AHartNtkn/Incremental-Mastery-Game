# Trace review 12: Book I worked solutions and productions

2026-11-26. This is the twelfth independent review of P step 2 (*Trace*)
for Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.18 rule 1 (the family's ✓), and
  §7.2;
- notes 59–65, and notes 70 (the item's figure, closed snaps, the figure a
  move is measured on, stop grids) and 71 (a figure's inside), which are
  what review 11's fixes implement;
- note 69 §4–§5 (port sorts);
- `DOMAIN.md` and `procedure/domain/families.json`;
- the decisions "Book I: trace review 11 applied" and "Book I: port sorts
  for every production" (`docs/decisions.md`, 2026-11-26), and the Response
  table of review 11.

The trace-stage files were last changed at d881416:
`procedure/productions.py`, `procedure/tools/solve.py`,
`procedure/domain/families.json`, `DOMAIN.md` and the 34 stored problems.
Main moved to 71f4de5 while this review ran. The only change to these
files since d881416 is efd76d9, which edits `_anchor_check` (P step 4)
and touches nothing the trace stage runs.

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review12/`, and script names below are in that
folder. The harness (`sweep5.py`, `gen5.py`, `sweep5c_g.py`, `all.py`)
and review 11's reproductions are copied unchanged from
`/tmp/claude-0/scratch/review11/`. `strips.py` is copied from the
Response's `/tmp/claude-0/scratch/r11/strips.py`. Every solver is called
in memory (`solve.SOLVERS[fid](params)`); nothing writes `bank/`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Review 11's findings are fixed where they were measured:

- The item's figure now holds the points the statement constructs.
- Every snap is closed.
- The isosceles goal is stated over every base.
- The ratio stop binds every named figure.
- The stored methods no longer fail in the thin quadrilaterals and thin
  parallelograms.

The bank regenerates identically in memory: 34 problems, 44 traces and
1,031 steps. Every stored trace is a correct, complete proof of its drawn
instance. Sweeps of 500 per family find no failure.

But the new reading of note 71, and parts of note 70 as built, do not
hold:

1. **Reading (d) is not a reading of the item** (S1). It cuts the box
   where no method fails. In `sss_equal_in_every_respect` it leaves out 1%
   of the box, and every draw it leaves out passes. For the parallelogram,
   it is exactly half the declared collapse measure, so it doubles the
   collapse stop. N2's premise, that every argument about the area must
   read a point inside, is false on the stored methods themselves.
2. **The lines a conclusion names between given points are not in the
   item's figure** (S2). In `quad_sides_exceed_diagonals`, 1% of kept
   draws have a corner within the margin of a diagonal the conclusion
   names.
3. **The families' stated constraints are prose that no code applies**
   (S3). The box keeps draws that break them in three families. In one of
   them, the stored method fails in that gap. Note 70 L5's grid on "each
   constraint a family states" cannot be built from such a declaration.

Counts: **0 blocking, 3 serious, 6 minor, 2 open questions.**

## What was run

- **Checks.**
  - `python3 -m unittest content/euclid-book1/procedure/tools/test_menus.py`
    passes 33 tests. `python3 -m pytest -q procedure/tests` passes 142.
  - `python3 procedure/check.py content/euclid-book1` failed at d643a5b
    only on the missing `split.json` and `anchors.json`. It passes at
    71f4de5, after another thread wrote them.
  - `regen_cmp.py` regenerates all 34 bank problems in memory and compares
    the givens and every trace's id, rule, inputs, result and reason. The
    result: 34 identical, 44 traces, 1,031 steps. In the bank, only
    `csc1874jan_4` changed since review 11's commit 44a482b.
- **Sweeps at 500 per family** (`all.py 500 120`–`123`, outputs
  `sw_0.txt`–`sw_3.txt`): 0 failures in 34 families. The Response's "0
  failures" reproduces at a different seed. The box left out 373 draws of
  17,000 (see *Box exclusions*).
- **Review 11's reproductions** (output `repro11.txt`; see the status
  table).
- **New searches.**
  - On reading (d): `depth_check.py`, `bp_depth.py`, `bp_depth_why.py`,
    `d_cuts.py` and `tri_d.py`.
  - On the item's figure: `named_lines.py` and `diag_add.py`.
  - On stated constraints: `prose_constraints.py`, `near_iso.py` and
    `con_strips.py`.
  - On the stop grids: `strips.py` (the Response's tool, rerun),
    `strips_blind.py` and `fig_strips.py`.
  - On draws just inside each item reading's boundary: `near_read.py`.
  - On snaps: `snap_idem.py` and `iso_snap_range.py`.
  - On ports: `ports_check.py` and `ports_obj.py`.
  - On the rest: `bis_range.py` and `m2_rest.py`.

## Review 11's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1 item's figure without the statement's points | **Fixed for constructed points.** Lines the conclusion names between given points are still missing (S2 here) | `sfp.py 1000 11`: in five families, no kept draw has a statement-fixed reading within the margin, and the method fails in 0. `isosceles_perpendiculars_sum` shows 10 draws at the 45° case, where G is C and named once; the script does not rename. `qb_thin.py 400`: 250 kept, 0 method failures. `qb_fail.py`: review 11's failing draw is now left out by "B and O at one place 0.891°". |
| S2 snaps not closed | **Fixed** | `bp_resnap.py 600`: no failure. `rect_resnap.py 400`: 0 kept snaps newly within the margin. `snap_idem.py 4000 2`: snap(snap(x)) = snap(x) in all 3,876 draws the snaps keep, in the four snapping families. |
| S3 isosceles ✓ fixed to BC | **Fixed** | `ie_fail.py`: passes. `ie_rate.py 3000 9`: 9 answers on the base CA, all pass. |
| S4 ratio rule in one family | **Fixed** | `k4_sides.py 500`: 0 kept outside 1/5 to 5 in nine families. |
| S5 failures in narrow bands | **Fixed in the bands measured**, but the parallelogram band was removed by reading (d), which is S1 here. The grid evidence is partly blind (M5 here) | `bp_thin.py 600 3`: 80 kept, all pass. `thin_quads.py 300 3`: 600 kept, all pass. `bp_corner.py 3000 17`: every exclusion is a snap's G4 refusal or an item reading. |
| M1 square answer | **Fixed** (`_square_answer`) | |
| M2 bend for point questions | **Partly fixed.** Seven calls remain (M3 here) | `m2_rest.py` |
| M3 edge grids | **Not fixed as stated.** The stop grids are not in the repo, do not cover stated constraints, and cannot see a failure in a parametric family's named-figure strip (S3, M5 here) | `strips_blind.py` |
| M4 family texts | **Fixed** in the texts. The texts state which reading bounds each relation, and that snaps are closed | |
| O1, O2, O3 | **Settled** by note 70 L3, L4 and L5. L5's fourth kind of bound has no declaration to build from (S3) | |
| Rerun | **Reproduced**, except the stop grids (M5) | |
| Review 11 S1, its last bullet: the hand-set [2, 178] ranges | **Not done** (M6 here) | `bis_range.py` |

## Blocking

None. Every stored trace is a correct proof of its instance.

## Serious

### S1. Reading (d) cuts the box where nothing fails, and its premise is false (note 71 N1–N2 against note 59 D3, note 64 J1, note 70 L5)

**Where.** `productions.area_regions`, `depth`, and reading (d) in
`item_readings`, run by `box_check` in every family.

**What the code does.** `area_regions` implements N1 as written. It takes
every `t:` and `q:` term of a list goal, the intersection over an `any`
goal, and the figure of `divides_through`. Five families get regions:

- `sss_equal_in_every_respect` gets ABC and DEF;
- `bisect_parallelogram_from_point` gets ABCD;
- `isosceles_equal_to_triangle` gets ABC;
- `trapezium_midline_halves` gets ADNM and BCNM;
- `square_midpoint_squares` gets ABCD.

`d_cuts.py 3000 21` finds reading (d) leaving out draws in two of them:
the parallelogram (3) and the two triangles (29). In the other three it
leaves out none.

`depth` is correct for strictly convex polygons. `depth_check.py 4000 1`
compares it with an independent computation (the sides moved inward until
nothing is left, by bisection) over 4,000 convex polygons with 3–8
corners, thin parallelograms and trapezia, in both orientations. The
largest relative error is 1.4e-6, which is the reference's own precision.
It returns None, and the reading is skipped, wherever a corner is a
straight angle (M1).

**Why the rule does not hold.** N2 rests on one claim: "Every argument for
the area has to work inside the figure … in the band every such point is
within the margin of a side". Note 71's own preamble says the band is one
"where every stored method fails and every free choice fails with it".
The stored methods refute both statements.

- **Two triangles equal in every respect.** The goal includes t:ABC =
  t:DEF, because I.4 concludes that the triangles are equal. The method
  is I.8 then I.4. Neither names a point inside either triangle.
  - `d_cuts.py 3000 21`: reading (d) alone leaves out 29 of 3,000 draws
    (1.0% of the box). With reading (d) switched off, the stored method
    passes on all 29. Example: AB 0.178, AC 0.208, angle A 176.43°.
  - `tri_d.py 300 8` draws near-flat and thin triangles inside every
    stated bound. Of 226 draws with the largest angle in 174°–179°,
    reading (d) leaves out 51, all with the largest angle in 176°–177.9°.
    In 4 of 74 draws with the smallest angle under 4°, it does the same.
    The stored method passes on all 55.
  - So for these triangles the effective flat-angle stop is about 176°,
    where DOMAIN.md's is 179°. The given triangles still pass every J2
    reading. No point, side or angle of them is within the margin, and
    the I.4 argument reads none of them.
- **The parallelogram.**
  - `bp_depth_why.py 3000 5` prints reading (d) next to the declared
    collapse measure of ABCD (`collapse_gap`). In every draw of the band,
    reading (d) is exactly half the collapse measure: (0.632, 1.263),
    (0.861, 1.722), …, and the largest collapse measure among the draws
    it leaves out is 2.000°.
  - With the scale equal to the shorter side, which is the case under the
    ranges [0.2, 0.6], reading (d) is the parallelogram's collapse
    measured a second way, with a stop at 2° in place of 1°. J1 gives a
    relation one measure, fixed by its form, and this family already
    declares the collapse ABCD with its measure.
- **The band is not one where every method fails.**
  - `bp_depth.py 1500 4` puts E at a vertex, on a diagonal, or off both
    diagonals, with angle A in [1°, 3°] or [177°, 179°].
  - On a diagonal, the method is I.34 alone, and it reads no point
    inside. In 22 draws in the band, reading (d) leaves the figure out,
    and with reading (d) off the method passes.
  - Off the diagonals, `bp_depth_why.py 3000 5` finds 1,479 draws in the
    band. Of the draws no other reading leaves out, the stored method
    passes on 42 and fails on 28. The failures are `rec.meets` or
    `rec.sector` reading the centre against a long side. They depend on
    where E is, so they are the method's readings (K1), not the item's.
- **D3.** N2 grounds an item reading on what arguments must do. That is a
  claim about methods. D3 forbids cutting the box for a method, and a
  claim about every method is still a claim about methods. Here it is
  also false.

**Fix (general rule).**

- The box is cut only by readings in one of J2's forms (a point at a
  point, a point on a line, three points on one line) over the item's
  figure, as note 70 L1 defines that figure. A new form needs a note
  that derives it from F4 and J1. The note must show that it is not a
  second measure of a relation the family already declares.
- Withdraw reading (d), or restate N1 so that it meets that test.
- A method's failure in a thin band, where other draws of the same
  thinness pass, is removed by a free choice or a case of the method
  (K1, L5). An example is a diagonal chosen so that the meeting is not
  read against the near side. It is never removed by the box.
- Where a figure's area is spoken of only as part of "equal in every
  respect", see O2.

### S2. The lines the conclusion names between given points are not in the item's figure (note 70 L1, note 59 D1)

**Where.** `statement_figure` draws a family's `construct` points, the
lines through them, its `figure` `draws` and its extents. A line the
conclusion names between two given points is drawn only if a family lists
it under `draws`. No family without a `construct` entry does.

**Reproduction.**

- `named_lines.py 5` lists, for every family, the straight lines its goal
  names (the segment of an `s:`/`S:` term, the arms of an `a:` term, a
  `par` pair). It then checks which of them the box's item figure draws.
  - `quad_sides_exceed_diagonals`: AC and BD are not drawn. The
    conclusion is "AB + BC + CD + DA is greater than AC + BD".
  - `square_secant_exceeds_diagonal`: AC is not drawn.
  - The rest are free extents or a non-unique answer, which L1 leaves
    out on purpose.
- `diag_add.py 3000 6` adds the named diagonals to the item's figure for
  kept draws.
  - `quad_sides_exceed_diagonals`: 29 of 2,960 kept draws (1.0%) then have
    a corner within the margin of a diagonal: D on AC 11, B on AC 7,
    C on BD 7, A on BD 4. Example: A (0.3962, 0.1699), B (0.756, 0.6042),
    C (0.1306, 0.8581), D (0.2109, 0.6411), D 0.808° from AC.
  - The stored method passes on all 29, because it never reads a corner
    against a diagonal. The figure the item shows still has a corner on a
    diagonal, which F4 reads as an exact incidence the item does not
    state.
  - `square_secant_exceeds_diagonal`: 0 of 3,000.

**Fix (general rule).** Every family declares every line its conclusion
names, as L1's second rule already requires ("It also declares each line
the statement names"). This applies whether or not the line passes through
a constructed point. The declaration is generated from the goal's terms,
as `area_regions` is, and is never left to a hand list. Rerun
`diag_add.py` after the change.

### S3. The families' stated constraints are prose that no code applies (note 70 L5, note 56, DOMAIN.md)

**Where.** `families.json` "constraints" is a list of sentences. A search
of the repo for code that reads them finds one hit: `anchors.py` writes
an empty list. `box_check` applies the declared collapses, the named
figure's ratio stop and the item readings. Nothing else is applied.

**Reproduction.**

- `prose_constraints.py` breaks one stated constraint per case, keeping
  every parameter inside its range.
  - `two_isosceles_same_base` with |hC − hD| < AB/5 is kept, and the
    method passes.
  - `isosceles_least_perimeter` with |D_offset| < AC/5 is kept, and the
    method passes.
  - `isosceles_equal_to_triangle` with angles 60.3°, 59.7° and 60° breaks
    the stated scalene margin. The box does not leave it out. The stored
    method is refused by `rec.meets` (0.347°) with a ValueError, not by
    the box.
  - The other ratio constraints (perpendicular, kite, trapezium, cut-off
    triangle) happen to be covered by the named figure's ratio stop.
- `near_iso.py 300 3`: of 300 triangles inside every coded bound with
  two angles 0°–1° apart, the box keeps all 300. The stored method fails
  on 2 (`rec.meets` 0.169° and 0.210°).
- Note 70 L5 lists "each constraint a family states as a bound on a
  measure of its parameters or of its named figure" among the grids'
  bounds, built from the declarations. With prose, there is nothing to
  build from.
  - The Response's `strips.py` grids only range ends and the named
    figure's angle and ratio stops.
  - `con_strips.py 500 51` grids ten stated constraints by hand: 5,000
    draws, 0 failures. That shows the methods hold there. It does not
    show the box applies the constraints, and it is a hand list.

**Fix (general rule).**

- Every stated constraint is a declared predicate on the parameters or
  the named figure, with its measure and bound. The box applies it and
  the grids are built from it. The prose stays only as the reason.
- A constraint that names a relation the statement excludes, as
  "scalene" does, is read by F4 like any declared relation. Within the
  margin, the box leaves the draw out.

## Minor

### M1. Reading (d) and the ratio stop are skipped silently when a figure's letters are renamed or a corner is straight (note 60 E2, note 65 K4)

`area_regions` and `named_figures` name figures in the family's letters.
When E falls at a vertex, the parallelogram is renamed (for example EBCD),
"ABCD" no longer matches, and both readings are skipped.

- `bp_depth.py 1500 4`: 67 thin parallelograms with E at a vertex and
  depth within the margin are kept. The same figure with E elsewhere is
  left out.
- `depth` returns None for a convex figure named with a straight corner.
  `depth_check.py` shows a square named with a corner at the middle of a
  side, and a quadrilateral with a 179.5° corner. The reading is then
  dropped without a word.

*Fix (general rule):* the box applies a family's figure declarations
after the one-name renaming (E2). A declared reading that cannot be
computed is an error, never a skip.

### M2. A snap can move a parameter outside its stated range (note 70 L2)

`_snap_iso` sets AD/AB to (1 ± tan²θ)/2 without checking the range [1/5,
4/5]. The range is DOMAIN.md's ratio rule for AD and DB.

- `iso_snap_range.py 600 4`: 4 of 81 snapped draws end outside the range.
  Example: base 0.62384, base angle 37.79°, AD/AB 0.79678 snaps to
  0.80073.
- The draw is kept, and DB is then under a fifth of AB.

*Fix (general rule):* closing a snap (L2) includes the stated bounds. A
snapped figure outside a stated bound is left out, as a snap whose move
exceeds the margin is.

### M3. Seven point-on-line questions still read the bend (note 64 J2; review 11 M2)

These `collinear` calls ask whether one named point lies on the line of
two others, but pass no `ask=`:

- `_par_on_line` (line 1103);
- `_on_two_lines` (1625–1626);
- I.37/38 and I.39/40 (1923, 1971);
- `_inside` (2166);
- `_ray` (2184);
- `_want_I11` (2409).

`m2_rest.py`: a point 0.008 from the line V(0, 0) Y(1, 0) at the scale
0.5 has a gap of 0.917°, which is within the margin. `rec.inside` logs
the bend as 1.834° and accepts the reading.

*Fix (general rule):* the one in review 11 M2. Every reading of one
point against the line of two others passes `ask=`. A test lists every
`collinear` call and its question.

### M4. Port sorts admit carriers the runs refuse (note 69 §4–§5)

- `ports_check.py 40 3`:
  - (1) 45,042 generated steps in 34 families fit their ports
    (`construct.fits`), as do the stored steps.
  - (2) Bindings inside the declared signatures that the runs refuse:
    - `rec.on_line`'s `pt{3,None}` admits an even number of points, but
      the run needs a point and pairs of ends (20 of 20 samples, both one
      point fewer and one more);
    - every recognition's `fact{0,None}` admits a conjunction, which
      `_split_data` refuses (20 of 20 for `rec.meets`, `rec.foot`,
      `rec.on_line` and `rec.sector`).
- `ports_obj.py`: the single `obj` sort admits a segment, a ray and a
  circle.
  - `g.produce` takes only a segment.
  - `def.circle` takes only a circle.
  - `c.I3` takes only a ray.
  - The ports admit all three kinds for each of them.
- Note 69 §4 rule 1 offers every binding the ports allow. Each mismatch
  is an offered act that no production can evaluate. Each fact port
  without a refinement also offers every subset of the facts on display.
  The recognitions read only `line` facts (`rec.foot` reads `=:a`).

*Fix (general rule):* a port's sort is the set of carriers its run
accepts. Where runs differ in kind of object or count, the sort says so:
`obj` refined by kind, a fact port refined by the kinds the run reads,
and a count given by signatures. A test binds, for every production,
each declared sort's members to every port and checks that the run does
not refuse on sort or count.

### M5. The stop grids behind the Response are not in the repo and cannot see a failure in a parametric family's named-figure strip (note 70 L5)

- `strips.py`'s `figure()` runs the whole solver to find a parametric
  family's named figure. It returns None on any exception, and the strip
  skips the draw. A method that fails in such a strip is therefore never
  counted.
  - `strips_blind.py` shows this on a parallelogram draw whose method
    fails (`rec.meets` 0.993°, with reading (d) off). `figure()` returns
    None for it.
  - The strip lines confirm it. `bisect_parallelogram_from_point fig
    minang 1 4` reports 390 draws, 0 left out and 0 failures, where
    `bp_thin.py 600 3` leaves out 520 of 600 with angle A within 3° of 0°
    or 180°.
- `fig_strips.py 300 61` redoes the 54 named-figure strips of the 18
  parametric families with a named figure. It takes the given figure where
  the box is first applied, then runs every check. It places 3,510 draws
  (1,239 left out by the box) and finds 0 failures. 31 strips contain no
  draw in 12,000 tries, because the families' ranges never reach those
  stops. So the Response's result stands, but its evidence could not have
  shown otherwise.
- The grids are a scratch script with hand-written special cases. They
  are not on the trace stage's path and not built from the declarations,
  as L5 asks. The rerun of `strips.py` (`st_0.txt`–`st_3.txt`) found 0
  failures in the 65 strips it had completed; see *Grids* below.

*Fix (general rule):* the stop grids are a tool in the repo, run with the
sweeps. They are built from the declared ranges, the named figures and
the declared constraints (S3). They place a draw in a strip from the
given figure alone, never from a run that can fail.

### M6. A hand-set range still cuts the box where nothing fails (review 11 S1; note 59 D3)

`bisector_bisects_reentrant` and `bisectors_of_supplements_right` keep
the range [2, 178].

- `bis_range.py 400 2` draws the angle in [1, 2) and (178, 179].
  - `bisectors_of_supplements_right`: the item's readings leave out all
    200 draws at each end (A and E, or A and F, at one place). The range
    is redundant.
  - `bisector_bisects_reentrant`: the readings leave out all draws in
    [1, 2). All 200 draws in (178, 179] are kept by the readings, and the
    stored method passes. The hand-set upper end cuts 1° of the box for
    no reason.

*Fix (general rule):* the rule in review 11 S1. A parameter's range is the
domain's (DOMAIN.md: 1°–179°), and the item's readings cut what cannot be
shown.

## Open questions

### O1. Whether a figure's thinness is a relation apart from its collapse (note 64 J1)

S1 shows that, for a parallelogram, the depth is half the collapse
measure. For a triangle, it is a different function of the same three
points as the bend.

- J1 gives each relation one measure, fixed by its form.
- F4 on a region (note 71's "the reader sees the sides and nothing
  between them") is an argument for a second form.

*What would settle it:* a note that says whether "no point readable
inside" is a relation of the item's figure distinct from "its corners on
one straight line". If it is, the note must say which measure the
declared collapse then takes, so that one relation still has one measure.
The note should argue from what the reader sees, as F4 is argued.

### O2. Whether "equal in every respect" speaks of a figure by its area (note 71 N1)

N1 counts any triangle "the goal compares by area". In
`sss_equal_in_every_respect`, the area comes with the sides and angles
from I.4's superposition. The item asks about the triangles, not about
their insides.

*What would settle it:* a rule for when an area term in a goal makes the
figure an area figure. One candidate: when the item asks for an area (to
divide, to compare or to construct). Another: whenever any equal-area
term appears. The rule should be argued from what the item asks the
reader to see.

## Box exclusions

From `sw_0.txt`–`sw_3.txt`: 500 draws per family, left out by the box,
373 in all. Families whose stated constraints the harness's generic draw
does not apply (S3) include draws that break them.

| Family | Left out of 500 | Reasons |
|---|---|---|
| `bisect_parallelogram_from_point` | 55 | the snap's G4 refusal 20; item readings 35 (the answer line within the margin of a corner) |
| `perpendicular_shortest` | 53 | ratio stop of PQR (includes draws breaking the stated QR bound) |
| `bisecting_diagonals_parallelogram` | 52 | ratio stop 49; collapse 2; a reading 1 |
| `trapezium_midline_halves` | 43 | ratio stop (includes draws breaking the stated ratios) |
| `isosceles_perpendiculars_sum` | 34 | item readings: the feet E, F and G within the margin of each other or of a side |
| `sss_equal_in_every_respect` | 28 | ratio stop 14; readings 10; **reading (d) 4** (S1) |
| `isosceles_least_perimeter` | 20 | ratio stop 15; readings 5 |
| `intersecting_lines_four_right` | 19 | collapse |
| `rectangle_point_squares_oblong` | 14 | readings |
| `parallels_equal_inclinations` | 13 | collapse 12; a reading 1 |
| `quad_sides_exceed_diagonals` | 11 | collapse |
| `rectangle_point_squares` | 10 | readings 9; G4 1 |
| `right_triangle_cut_off` | 6 | ratio stop |
| `quad_bisectors_angle` | 5 | readings (O within the margin) |
| `angles_about_point_four_right`, `supplemental_angles_two_right` | 3 each | a reading; collapse |
| `midpoints_line_parallel`, `no_common_segment` | 2 each | readings |
| all others | 0 | |

- **Consistent with the notes:** every reason except reading (d).
- **Narrower than the notes:**
  - reading (d) in `sss_equal_in_every_respect` and the parallelogram
    (S1);
  - the hand-set [2, 178] in `bisector_bisects_reentrant` (M6).
- **Wider than the notes:**
  - the lines a conclusion names (S2);
  - the prose constraints (S3);
  - renamed figures (M1);
  - snaps past a stated bound (M2).
- **Draws just inside each item reading's boundary** (`near_read.py 2000
  41 1.5`): 2,067 kept draws in 34 families, with the smallest item
  reading 1°–1.5°, all pass.

## Grids

- `con_strips.py 500 51` (stated constraints, by hand, 10 strips, 5,000
  draws): 0 failures. Near their bounds, the perpendicular, trapezium and
  cut-off triangle strips are 35–59% left out by the named figure's ratio
  stop, which is stricter than the stated bound there.
- `fig_strips.py 300 61` (named-figure stops of 18 parametric families,
  54 strips, 3,510 draws): 0 failures.
- `strips.py 500 130`–`133` (the Response's tool, rerun at new seeds,
  `st_0.txt`–`st_3.txt`): when this review was written, 65 strips in 12
  families had finished, with 30,276 draws and 0 failures. The rest were
  still running. Its named-figure strips of parametric families cannot
  show a failure (M5).
- `near_read.py 2000 41 1.5` (draws just inside each item reading's
  boundary): 2,067 kept draws in 34 families whose smallest item reading
  is 1°–1.5°, with 0 failures.

## Each trace

"Box" means the stored method passes the step check, the reading check at
the family's scale, ✓, *one name, one place* and the dead-step checks, on
this review's sweeps and targeted draws.

Only `csc1874jan_4` changed since review 11 read all 44 traces, so I read
it again in full. Its free point K now lies at least the scale along the
bisector, and its 26 steps are a correct, complete proof. A teacher
accepts it. I also re-read `cop1889_3b`, `csc1873may_6` and `ont1873b_7`,
which S1 and S2 bear on.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | |
| cop1888_3b_about | angles_about_point_four_right | accept | yes | |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | M6 (range redundant) |
| cop1888_3b_common_segment | no_common_segment | accept (Simson's) | yes | |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes, but (178°, 179°] is cut by hand | M6 |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | |
| cop1888_6ii | parallels_equal_inclinations | accept | yes | |
| cop1889_2 | equiangular_is_equilateral | accept | yes | |
| cop1889_3b | sss_equal_in_every_respect | accept | yes, but reading (d) leaves out 1% of the box where the method passes | S1, O2 |
| cop1889_5b | perpendicular_shortest | accept, all three methods | yes | |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept, both bases | yes on the stated box; the box keeps near-isosceles triangles, and the method fails on 2 of 300 | S3 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes | |
| cop1889_9 | square_midpoint_squares | accept both | yes | |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes | S2 (AC not in the item's figure; no effect found) |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes | |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes, but 1% of kept draws have a corner within the margin of a named diagonal | S2 |
| csc1874jan_4 | quad_bisectors_angle | accept (re-read) | yes | |
| csc1874jan_6 | rectangle_point_squares | accept | yes | |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept | yes | |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, both methods | yes | |
| ont1873b_6 | isosceles_perpendiculars_sum | accept: the stored instance, the 45° case and the foot-at-C case | yes, but a snap can leave AD/AB outside its range | M2 |
| ont1873b_7 | bisect_parallelogram_from_point | accept (re-read) | yes, by reading (d) in the thin band and kept unread at a vertex | S1, M1 |
| ont1874_6 | two_isosceles_same_base | accept | yes on the stated box; the box keeps \|hC − hD\| < AB/5 | S3 |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept | yes | |
| ont1875_6 | parallel_bisects_other_side | accept both | yes | |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes on the stated box; the box keeps \|D_offset\| < AC/5 | S3 |

Every finding concerns the box or generated configurations. Each stored
instance is a correct and complete proof, and a teacher accepts each.

## The productions

- **Changed since review 11, and sound as far as tested:**
  - `statement_figure` and `construct_point`, for constructed points;
  - the closing loop of `_frame_snap` and `_snap_about` (`snap_idem.py`);
  - `named_figures` and `side_ratio` in `box_check`;
  - `_where`'s check by position for `bisectors_meet`;
  - `free_point` placed at least the scale along its line;
  - the parallelogram's second diagonal;
  - the isosceles goal over every base;
  - `depth`, for strictly convex figures.
- **Short of the notes:**
  - reading (d) itself (S1);
  - lines the conclusion names (S2);
  - stated constraints (S3);
  - renaming and straight corners (M1);
  - snaps past a bound (M2);
  - bend readings (M3);
  - port sorts (M4).
- **Ports and faults:** no `ContractError` and no fault in the
  regeneration or the sweeps. `construct.port_table` accepts all 88
  productions.

## Order of fixes

1. **S1 first.** Withdraw reading (d), or restate note 71 so that it
   meets J1 and D3 (O1, O2). Then remove the parallelogram band's
   failures by a free choice or a case, and rerun `bp_depth.py`,
   `d_cuts.py` and `tri_d.py`.
2. **S2.** Declare every line the conclusion names, generated from the
   goal. Rerun `named_lines.py` and `diag_add.py`.
3. **S3 with M5.** Turn every stated constraint into a declared predicate
   that the box applies. Build the stop grids in the repo from the
   ranges, the named figures and those predicates. Rerun
   `prose_constraints.py`, `near_iso.py` and the grids.
4. **M1, M2.** Apply the figure declarations after renaming. Make a
   computation failure an error. Close snaps against the stated bounds.
5. **M3, M4, M6.**
6. Rerun the trace stage through the pipeline, the sweeps at 500 per
   family, the grids, `snap_idem.py`, `ports_check.py` and `regen_cmp.py`.
   Then review again before Split.

## Response

Applied in the commit that adds [note 73](../../../docs/theory/73-readings-through-known-lines-resolution.md) and the decision "Book I: trace review 12 applied".

- **S1, O1, O2.** Note 73 P1 withdraws reading (d) and supersedes note 71: the box is cut only by readings (a)–(c), and a figure's thinness is its declared collapse (O1); no reading depends on how the goal speaks of a figure (O2). The methods' failures in the thin band were readings of a point the method constructs on a line through a corner, against a side through that corner. Note 73 P2 measures such a reading as the relation it is, the third point on the line the trace holds, by the bend over that line's farthest named points; P3 stops `rec.meets` measuring a meeting point's order a second time. In a 1,500-draw band of thin figures (angle within 3° of 0° or 180°, every position of the given point) the stored method now passes on every draw the box keeps: 222 pass, 0 fail.
- **S2.** `goal_lines` generates the lines the conclusion names, and `statement_figure` draws those whose points are in the item's figure. `diag_add.py 3000 6`: 0 kept draws with a corner within the margin of a named line.
- **S3, M5.** Every stated constraint is a declaration in families.json "bounds" (ratios and lengths, a figure's angles, convex and simple figures, angles round a point, angles the statement makes unequal, parameter ratios), applied by the box (`stated_bounds`) or before the figure is made (`param_bounds`). `prose_constraints.py` and `near_iso.py`: every case breaking a stated constraint is now left out by the box. The grids are `tools/sweep.py`, a pipeline stage (`sweep.json`), built from the declarations; a draw is placed from the figure the box receives, and a failure before the box is counted. Result: 17,000 sweep draws (2,543 left out) and 251 strips (206 reached, 99,244 draws, 22,735 left out), 0 failures.
- **M1.** Named figures, stated bounds and collapses are read after the one-name renaming; a declared figure the box cannot read is an error.
- **M2.** Every parameter range is read again after a snap (`param_bounds`). `iso_snap_range.py 600 4`: no snapped draw is kept outside [1/5, 4/5].
- **M3.** The seven calls pass `ask=`; a test lists every `collinear` call and its question.
- **M4.** Drawn-object ports are refined by kind, recognitions' fact ports by the kind they read, and `rec.on_line` takes a point and pairs of ends; a test checks the cases the review found. The bank's menus are unchanged.
- **M6.** Both bisector families take the domain's range, 1° to 179°. `bis_range.py 400 2`: the readings leave out what cannot be shown, and the rest passes.

The bank regenerates through the pipeline with no change to any stored trace; split-anchor and check pass.
