# Trace review 14: Book I worked solutions and productions

2026-11-26. This is the fourteenth independent review of P step 2 (*Trace*)
for Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, and §7.18 rule 1 (the family's ✓);
- notes 59–65 and 70, note 73 (P1, P3) and note 74, which supersedes note
  73 P2 and is what review 13's fixes implement;
- `DOMAIN.md` and `procedure/domain/families.json`;
- the decision "Book I: trace review 13 applied" and the Response at the
  end of review 13.

The trace-stage files were last changed at d90731a ("apply trace review 13
(note 74), stop grids by note 74 Q3"). The repo was not changed apart from
this file. All scratch work is in
`/tmp/claude-0/-home-user/c96b27a9-e216-5653-bd4d-f83dc792d3c4/scratchpad/r14/`,
and script names below refer to that folder. Review 13's scripts were
copied there from `/tmp/claude-0/scratch/review13/` and adapted only to the
new signatures (`item_readings(..., figures=)`, `given_figure` returning
the box's measures, `measure(fid, seen, how)`). Every solver is called in
memory as `tools/sweep.py`'s `run()` calls it; nothing writes `bank/` or
`sweep.json`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Review 13's findings are fixed where they were measured:

- Note 74 Q2 measures a reading through a held line by the third point's
  gap and charges a near pair to its distance; review 13's three unit
  cases now log 0.600°, 0.600° and 0.300° (refused).
- Q1 measures a named figure's corner against its neighbours' segment by
  the bend: 193 of 200 `sss_equal_in_every_respect` triangles with the
  greatest angle in [176°, 179°] are now kept and pass (review 13: 30 of
  200 cut), and no `quad_sides_exceed_diagonals` corner is cut by its
  diagonal.
- The grids count only kept draws, report short strips, cover each
  collapse and the least item reading, place `param_ratio` strips by
  `param_bounds` (both signs of QR), and `sweep.json` records the box's
  reasons. Its totals match its lists.

The bank regenerates identically (34 problems, 44 traces, 1,031 steps).
Every stored trace read is a correct, complete proof. A fresh `sweep.py`
run at seed 1414 and draws at the corners of every parameter box find 0
failures.

Three things do not hold:

1. **Q1 is applied only to a named figure's corners and to collapses of
   families that snap nothing (S1).** In the two rectangle families, a
   corner read against the join of P to another corner is the middle
   point's gap, a second and smaller measure of the declared, snapped
   relation "P on that side or diagonal line". It cuts 1.5% and 1.7% of
   the box, and the methods pass on every draw it cuts.
2. **The box reads two given triangles against each other although the
   item does not relate them (S2).** In `sss_equal_in_every_respect`, 2.1%
   of the box is cut by a vertex of one triangle near a side of the other.
   Their relative place is the generator's layout. The cut rises from 0.3%
   to 3.9% with angle A, and the method passes on all 83 such draws.
3. **A named triangle's flat stop has two measures across families (S3).**
   `sss_equal_in_every_respect` stops a near-flat triangle by J1's bend and
   keeps least angles down to 0.49°. Three free-point families stop it by
   an "angles" bound on each angle. That bound leaves out about half the
   near-flat band whose bend is at least 1°. Lifting it exposes 9 method
   failures in 300 band draws of `parallel_bisects_other_side`.

Counts: **0 blocking, 3 serious, 3 minor, 1 open question.**

## What was run

- **Checks.**
  - `python3 -m unittest content/euclid-book1/procedure/tools/test_menus.py`
    passes 35 tests.
  - `python3 procedure/check.py content/euclid-book1` passes.
  - `pipeline.py status euclid-book1`: trace, sweep, split-anchor and check
    are current.
  - `regen_cmp.py` (review 12's, unchanged): 34 problems regenerate
    identically, with 44 traces and 1,031 steps.
- **The sweep tool.** `python3 tools/sweep.py --n 200 --seed 1414 --jobs 3
  --out .../r14/sw1414.json` (output `sw1414.json`, `sw1414.txt`) ran in
  14 m 37 s and exited 0:
  - sweeps: 6,800 draws, 1,031 left out, 0 failures;
  - grids: 305 strips, 210 at N, 43 short with draws placed, 52 that no
    draw reaches; 45,656 kept, 87,157 left out, 0 failures.

  The committed `sweep.json` (n 500, seed 12) was recounted from its own
  lists, and every total matches.
- **Review 13's reproductions.**
  - `p2_unit.py` and `p3_unit.py`;
  - `flat_b.py 200 5` on five families and `sss_skip_b.py`.
- **New scripts.**
  - `q2_unit.py`: Q2 where the asked point is the third point (M1).
  - `nearline.py 150 4`: every gap reading a method makes against a line
    through two points within the margin, in all 34 families.
  - `rect_second.py 3000 7` (S1) and `bp_answer_reads.py 3000 9`, the
    contrast case where the reading is not of the same points.
  - `sss_cross.py 4000 14` (S2).
  - `stops.py 400 21`: each kept draw read against the domain's stops and
    every stated bound, independently of the box (S3).
  - `tri_least.py 300 8` on the three triangle families with an "angles"
    bound (S3).
  - `iso_apex.py 150 3` (O1).
  - `snap_edges.py 300 14`: strips on every snapped relation, in [0°, 1°)
    and [1°, 4°] (M3).
  - `reach.py`: a hill-climbing search for each strip reported as one no
    draw reaches.
  - `corners.py 400 33`: draws at the corners of every parameter box.
  - `m2_sign.py`: the sign of QR in the `param_ratio` strips.
  - `view.py`: prints a trace with its suppositions' expansions, used for
    the trace reading.

## Review 13's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1 P2 by a bend, over the named extent, through a near pair | **Fixed** by note 74 Q2 and `_through_known_line` | `p2_unit.py`: case 1 logs 0.600° for collinear and side; case 2 logs 0.600° whether the line is named to M or to N; case 3 logs 0.300° (the pair's distance) and is refused. `p3_unit.py`: `rec.meets` now logs 0.300° and 0.212° and is refused. One residue: M1 |
| S2 reading (b) a second measure at a near-flat corner | **Fixed for the named figure's corners and for collapses in families that snap nothing.** Not applied to snapped relations (S1 here) | `flat_b.py 200 5`: `sss_equal_in_every_respect` 193 kept and 0 cut by a corner's reading (was 30), `quad_sides_exceed_diagonals` 0 cut by a corner against a diagonal (was 19). `sss_skip_b.py`: skipping the corner readings changes no outcome in 300 draws (287 pass both ways) |
| S3 grids count outs, no collapse or reading strips | **Fixed as stated in note 74 Q3.** Two residues: short strips are given a false reason (M2), and declared snapped relations have no strip, which J7 and review 13's fix asked for (M3) | `sweep.json`: 305 strips; `grid()` stops only on kept draws; collapse and least-reading strips exist for every family. `reach.py`: none of the 52 strips reported unreachable is reached by search (nearest misses: `isosceles_least_perimeter` greatest angle 175.91° against [176°, 179°], `trapezium_midline_halves` least angle 4.76° against [1°, 4°]) |
| M1 reasons in `sweep.json` | **Fixed** | each sweep and strip has `out_why`, grouped by the box's message with numbers removed |
| M2 `param_ratio` strips by sign | **Fixed** | `m2_sign.py`: the QR/dist low strip places 92 draws with QR < 0 and 98 with QR > 0; the high strip 113 and 90 |
| M3 pairwise directions undeclared | **Fixed** as the prose naming reading (a) and the least-reading strip | `angles_on_one_side_two_right`'s constraint text; its least-reading strip is at N |
| M4 banners on notes 64, 65 | **Fixed** | notes 64, 65 and 73 carry banners pointing to note 74 |
| O1, O2 | **Settled** by note 74 Q1 and Q2. Q1's scope is too narrow (S1, O1 here) | |

## Note 74 on its merits

- **Q2 is derived.**
  - It replaces P2's bend with J1's gap for a point named on a held line,
    and charges a near pair to its distance (K3).
  - Its "largest of the equivalent readings" is sound wherever every
    candidate is a reading of the same relation.
  - Its near-pair clause has two defects (M1):
    - it is stated on "those two points", where the reader's question is
      whether the held line shows two points apart;
    - as built, the own-form reading of the third point can undo it.

  `nearline.py` finds no such reading in any method today.
- **Q1's rule is derived; its list is not.**
  - The rule is J1 applied to readings: a reading whose boundary is a
    declared relation of the same points takes that relation's measure.
    This is note 73 P1's ground, stated once.
  - Its list of "declared relations of three points" names only corners
    and collapses of families that snap nothing.
  - It says that where a family snaps, "the snapped relation names the
    point on the line, and J1 reads it by the gap". That is the relation's
    measure. It is not a reason to drop the readings of the same points
    from the rule, but the code (`box_readings`: `figures = [] if
    BOX.get("snaps")`) drops them. That is S1.
  - The clause is also family-wide where its reason is per relation. A
    family that snaps E loses Q1 for every collapse it declares, including
    ones that do not contain E. Today every such collapse is also covered
    by the named figure's corners, so nothing changes.
- **Q1 and K4 do not agree with the "angles" bounds (S3).**
  - K4 claims that a named figure's collapses "coincide with the domain's
    own angle bound".
  - At the small corners of a near-flat triangle they do not. J1's measure
    of the flat triangle is the bend at the large corner, about B + C. The
    per-angle bound reads min(B, C), which is at most half of that.
  - Note 74 did not notice that three families declare that second
    measure.
- **Q3 narrows J7 without saying so (M3).**
  - J7 asks for grids on "each declared relation and collapse", and
    review 13 S3's fix asked for every declared relation's snap boundary.
  - Q3 builds collapses and the least item reading only. J7 carries no
    banner saying why relations were dropped.

## Blocking

None. Every stored trace read is a correct proof of its instance, and no
method fails inside the box in any draw made for this review.

## Serious

### S1. Reading (b) still measures a declared, snapped relation a second time, at a fraction of its measure (note 74 Q1; note 64 J1 *Why*; note 73 P1)

**Where.** `productions.box_readings`. In a family with a snap, it passes
no collapse to `item_readings`, and it never passes the snapped relations.
This affects `rectangle_point_squares` and
`rectangle_point_squares_oblong`.

**The relation.** Both families declare and snap "P on the straight line
of a side or a diagonal" (`_snap_rect`, lines AB, BC, CD, DA, AC and BD).
J1 measures it by P's gap from that line, and the snap uses that measure.
The item joins P to every corner.

**The second measure.** Where P lies beyond a corner X on the line XY:

- the item reads X against the drawn segment YP (reading (b));
- its three points are the relation's own points (P, X, Y);
- X is the middle point, and its gap from YP is always less than P's gap
  from XY, as the middle point's gap from the chord is less than the bend
  (note 64 J1 *Why*).

Note 74 Q1 says such a reading "is that relation and is measured by the
relation's J1 measure". The code measures it by its own gap.

**Reproduction** (`rect_second.py 3000 7`).

- `rectangle_point_squares`: 45 of 3,000 uniform draws (1.5%) are left out
  by a reading "X on YP" with {X, Y} a side or diagonal. In every one, P's
  gap from XY is at least 1°. The smallest pairs of P's gap and the
  reading are (1.021°, 0.536°), (1.048°, 0.581°) and (1.057°, 0.796°).
  With that one reading skipped, the methods pass on all 45.
- `rectangle_point_squares_oblong`: 51 of 3,000 (1.7%), with the same
  pattern. Examples are (1.002°, 0.720°) and (1.025°, 0.573°). The methods
  pass on all 51.
- `sweep.json` at seed 12 shows the same cuts: 9 of 500 and 13 of 500.

**Contrast, not a finding.** In `bisect_parallelogram_from_point`, the
answer line through E and the centre passing near a corner is also bounded
by a snapped relation, E on a diagonal (`bp_answer_reads.py 3000 9`: 155
draws, with E's gap at least 1.01° in every one). Its points are not the
relation's points: the line runs through the centre, not through E and
the corner alone. With those readings skipped, the stored method fails on
20 of the 155 (`rec.meets` 0.50°–0.77°, `I.29.alt` 0.43°–0.97°). So Q1's
"same points" restriction is needed. The fix must keep it.

**Fix (general rule).**

- Every declared relation of three points takes part in Q1, whether or not
  the family snaps it:
  - a named figure's corner with its neighbours;
  - three points of a declared collapse;
  - three points of a declared incidence, a point and the two points that
    fix the line it is snapped to.
- A reading of exactly those three points is measured by that relation's
  J1 measure: the bend for the first two, the named point's gap for the
  third. It cuts the box only where that measure is within the margin.
- "Where the family snaps no point" is read per relation, never per
  family.
- Amend note 74 Q1's list to match. Rerun `rect_second.py`,
  `bp_answer_reads.py` and `flat_b.py`.

### S2. The box reads one given triangle against the other, though the item does not relate their positions (note 59 D1–D2; note 64 J3; note 65 K1 *Why*; DOMAIN.md "Position and scale are free")

**Where.** `item_readings` over the given figure of
`sss_equal_in_every_respect`. The solver lays the two triangles out with
their centroids at x = 0.28 and x = 0.72 (`rot(tri1, t1, 0.28, 0.5)`,
`rot(tri2, t2, 0.72, 0.5)`). They overlap whenever they are large or
obtuse.

**Why no relation of the item stands behind these readings.**

- D1's degeneracies are collapses of the item's figure: two points it
  names at one place, a line of no length, two of its lines falling into
  one, no area, or a named angle of nothing or two right angles. D2: the
  box may leave out only degenerate configurations.
- J3 reads a narrow reading as bounding a relation "where the givens fix
  those points".
- The statement fixes each triangle up to its shape. It fixes nothing
  about where DEF stands relative to ABC. So "C on line DE" is no relation
  of the item.
- J4's "cannot be shown" does not apply: the same pair of triangles is
  shown by laying them apart, which the canvas is free to do (DOMAIN.md).
- The cut depends on a layout constant, not on the item. K1's *Why*
  requires that "the box is a function of the item and its parameters".

**Reproduction** (`sss_cross.py 4000 14`).

- 83 of 4,000 uniform draws (2.1%) are left out by a reading that names
  points of both triangles ("B on EF", "F on AB", "E on BC" and the like).
  With those readings skipped, the method passes on all 83.
- The cut is shape-biased. By angle A it is 2/638 (0°–30°), 6/700,
  12/707, 14/640, 24/676, and 25/639 (150°–179°). So the sampled
  distribution (§7.2) under-weights large obtuse pairs.
- `sweep.json` at seed 12: 13 of the 18 draws left out of 500 are such
  readings. `flat_b.py`: 5 of 200 near-flat draws are too.

**Fix (general rule).**

- The item's readings are taken only among points whose relative position
  the statement fixes: within one connected given figure, or between
  figures the statement relates.
- Given figures the statement does not relate are laid out by the canvas
  so that no reading between them is within the margin, for example
  separated by at least the margin at the figure's scale. The box is never
  cut for their layout.
- State this in DOMAIN.md beside "Position and scale are free", and rerun
  `sss_cross.py`.

### S3. A named triangle's flat stop is measured two ways, and the box keeps angles below the domain's stop in one family while three others leave out triangles J1 keeps (note 64 J1; note 70 L5; note 65 K4; note 74 Q1's reason)

**Where.** `families.json`:

- `sss_equal_in_every_respect` declares the collapse ABC and DEF, with no
  "angles" bound;
- `midpoints_line_parallel`, `parallel_bisects_other_side` and
  `isosceles_equal_to_triangle` declare `{"angles": "ABC", "range": [1,
  179]}` and no collapse;
- `sweep.py` builds a "named figure's least angle" strip at [1°, 4°] in
  every family with a named figure.

**What the texts fix.**

- L5 lists "the domain's angle stops of the named figure: every angle at
  least 1° from a collapse, and every interior angle at most 179°".
- J1 measures three points on one line by the bend at the largest angle,
  read on the shorter arm, and says this is what "a collapse" uses.
- K4 claims the two coincide for the named figure.
- They do not coincide at the small corners of a near-flat triangle.
  There J1's measure is about B + C (the bend at A, on arms at least the
  scale), while the per-angle stop reads min(B, C), at most half of it.
  This is note 74 Q1's own reason ("it halves the margin"), and the
  doubled stop note 73 P1 withdrew for reading (d).

**Reproduction.**

- **`stops.py 400 21`:** `sss_equal_in_every_respect` keeps 12 of 380
  passing draws with a named angle under 1°, the least being 0.49°. Every
  other family with a named figure keeps none.
- **`tri_least.py 300 8`**, draws with the greatest angle in [176°, 179°].
  The box leaves out, by the "angles" bound's least-angle end alone, with
  J1's bend (`collapse_gap` over A, B and C, the measure the sss box uses)
  at least 1° in every case:
  - `midpoints_line_parallel`: 137 of 300;
  - `parallel_bisects_other_side`: 146 of 300;
  - `isosceles_equal_to_triangle`: 142 of 300.
- **With that end lifted:**
  - In `parallel_bisects_other_side`, the stored method passes 33 and
    **fails 9**. The failures are `rec.meets` "two lines meet", read
    0.63°–0.99° from its boundary, inside a box J1 would keep.
  - In `midpoints_line_parallel`, 45 pass, and 92 are left out by the
    midline's readings "A on DE", "D on AC" and "E on AB". See O1.
  - In `isosceles_equal_to_triangle`, 36 pass, and 106 are left out by its
    `differ` bounds.
- **The grid.** In `sss_equal_in_every_respect`, the "named figure's least
  angle" strip grids a stop the box does not apply. The band below it
  (0.49°–1°) is kept and is in no strip.

**Fix (general rule).**

- A named figure's angle stop has one measure in every family, fixed by a
  note that settles K4's claimed coincidence. Either:
  - the J1 bend of each three consecutive corners, with the per-angle
    "angles" bounds removed where they only restate the stop; or
  - the per-angle stop, applied in every family with a named figure
    (sss included) and stated as the declared relation that Q1's corner
    readings take.
- The stored methods then meet the band that measure admits (note 64 J6).
  Under the first choice, `parallel_bisects_other_side`'s `rec.meets`
  fails there and needs a free choice or a case.
- Rerun `stops.py` and `tri_least.py`, and the grid's least-angle strips.

## Minor

### M1. Q2's near-pair clause is undone where the asked point is the third point, and it is stated on the pair rather than on the held line (note 74 Q2; note 65 K3)

`_through_known_line` puts the pair's distance into the maximum as one
candidate. With `ask` on the third point, the maximum also holds that
point's gap from the line through the near pair, computed from their
coordinates. `q2_unit.py`, at the scale 1, with A (0, 0), X on a held line
0.3° from A, and C 20° off it:

- **Held line A–X only.** The two points fix no line to a reader.
  - `collinear(X, A, C, ask=C)` and `side(C, X, A)` log 20.000° and
    accept.
  - Q2 says this reading is charged to the pair and measured as 0.300°.
  - "X on AC" logs 0.300° and is refused, as it should be.
- **Held line A–X–B, with B 1 away.** The line is drawn, and a reader sees
  C 20° off it, so 20° is right. But Q2's letter, "those two points are
  within the margin", would refuse it.

`nearline.py 150 4` found no method reading against a line through a pair
within the margin in any family (5,100 draws), so no outcome changes today.

*Fix (general rule):* a held line fixes a line to the reader where it holds
two points not within the margin of one place. A point's gap is measured
only from a line so fixed, by that line's points. A reading whose only line
runs through a pair within the margin is that pair's distance (K3), and no
own-form gap through that pair enters the maximum. Amend Q2's wording to
match.

### M2. Short strips are given "the box leaves out the draws in it" when the box left out none (note 74 Q3)

`grid()` sets `short` to "no draw falls in it" if no draw was placed, and
otherwise to "the box leaves out the draws in it". A strip that runs out
of tries while the box keeps every placed draw gets the second reason.

- In the committed `sweep.json`, 7 of the 42 "box leaves out" strips have
  `out` = 0:
  - `isosceles_least_perimeter` side ratio, 455 kept;
  - `isosceles_perpendiculars_sum` side ratio, 366 kept, and AC/AB high
    end, 394 kept;
  - `kite_right_angles` side ratio, 135 kept, and BC/AB low end, 144 kept;
  - `square_on_diagonal` AC low end, 294 kept;
  - `square_on_hypotenuse_angles` side ratio, 158 kept.
- `sw1414.json` has the same 7.
- Their true reason is that the strip is a small part of the draws and the
  try budget ran out. The totals line counts them among the strips "short,
  the box leaving out their draws".

*Fix (general rule):* a short strip's reason is computed from its counts.
There are three: no draw placed; draws placed and the box left them out;
and the try budget spent with the box keeping what was placed. Better, a
strip draws within its own measure (as the `param` strips already do), so
the budget does not decide the count.

### M3. No strip covers a declared snapped relation (note 64 J7; review 13 S3's fix)

J7 says "Edge grids cover each declared relation and collapse". Q3 builds
collapse and least-reading strips only. There is no strip on any
snapped relation:

- P on a side or diagonal line;
- E on a side or diagonal;
- the isosceles apex right, or a foot at C;
- two lines through B in one straight line.

`snap_edges.py 300 14` built them, with the relation measured before the
snap as the snap measures it, in [0°, 1°) and [1°, 4°], in all five
snapping families. It kept 3,000 draws, with 0 failures. So the result
stands, but the stage's evidence does not show it. Q3 drops J7's
relations without a banner on J7.

*Fix (general rule):* the grid builds two strips for each declared relation
from its declaration: one in [0°, 1°), which snaps, and one in [1°, 4°],
just outside. The relation's measure is read as the snap reads it. Either
amend Q3 to say so, or banner J7 with the reason relations are dropped.

## Open questions

### O1. Is a reading whose boundary is a declared relation, through points the statement constructs from that relation's points, that relation (J1, Q1) or a separate fact (J4, K3)?

Note 74 Q1 is limited to "the same points". Two families show readings of
other points whose boundary is exactly a declared collapse, at a fraction
of its measure:

- **`isosceles_perpendiculars_sum`** (`iso_apex.py 150 3`).
  - E and F are the feet of the perpendiculars from D. D, E and F are on
    one line exactly when the apex C is a straight angle, and the angle
    EDF is 180° less C, read on the short arms DE and DF.
  - With the base angle in [1°, 4°] (apex 172°–178°), 566 of 589 draws
    are left out by "E on DF", "F on DE" and the like. With those readings
    skipped, the method passes on 496, and the rest are left out by other
    readings.
  - The box's effective apex stop is about 172° (largest kept in
    `stops.py`: 170.34°), not the domain's 179°.
- **`midpoints_line_parallel`.** A's gap from the midline DE is half its
  gap from BC, so "A on DE" reads the flat collapse at half its measure.
  It is the main reason left once S3's least-angle end is lifted (92 of
  137).

K3's short-arm rule ("the reader sees the corner as a straight line with a
point on it … left out with its margin") supports the cut in the first
family. Q1's reason ("it halves the margin") argues against it in the
second.

*What would settle it:* a note saying when a reading of points the
statement constructs from a declared relation's points is that relation.
For example:

- where the constructed points are fixed on the relation's own lines (a
  midpoint, a foot) and the reading's narrowness is the relation's angle,
  it is the relation (J1);
- where the narrowness comes from short arms (K3), it is a fact the reader
  cannot see (J4).

The note should be argued from what the reader sees and checked against
both families. `iso_apex.py` and `tri_least.py` then measure the result.

## Each trace

No stored trace changed since review 13. I read fourteen traces in full
for this review, including every supposition's expansion:

- `cop1889_3b`: I.8 then I.4;
- `cop1889_2`: I.6's argument twice, each supposition expanded;
- `cop1888_10b`;
- `cop1889_5b` (I.17);
- `ont1873a_8`: both methods;
- `ont1875_6` (`parallel_through_E`);
- `cop1888_6ii`;
- `ont1874_6`;
- `csc1873aug_6`;
- `csc1873aug_5b`;
- `cop1888_3b_reentrant`;
- `ont1875_7` (`produce_AB`);
- `cop1888_3b_about`;
- `ont1873a_6` (`squares`).

Each step has its inputs, rule, result and reason. Each case decision names
its deciding feature, and the conclusion is the item's goal. A teacher
accepts each one. Points checked closely:

- In `ont1875_6`, I.26's equal sides AD and EF lie between the equal angles
  in each triangle.
- In `cop1888_6ii`, I.29's interior angles are on the side of AC where B
  and D both lie.
- In `ont1873a_8`, I.33's joins DF and BC join the ends of the equal
  parallels DB and FC on the same sides.
- In `cop1889_2`, each I.4 inside a supposition pairs the cut-off side
  with the right side.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1889_3b | sss_equal_in_every_respect | accept (read) | 2.1% cut by readings between the two triangles; least angles down to 0.49° kept | S2, S3 |
| csc1874jan_6, csc1874jan_6_oblong | rectangle_point_squares(_oblong) | accept, as in review 12 | 1.5% and 1.7% cut by a second measure of P on a side or diagonal line | S1 |
| ont1873a_8 | midpoints_line_parallel | accept (read, both methods) | near-flat triangles cut at the least angle where J1 keeps them | S3, O1 |
| ont1875_6 | parallel_bisects_other_side | accept (read, `parallel_through_E`) | the least-angle end hides 9 method failures in 300 near-flat draws | S3 |
| cop1889_7b | isosceles_equal_to_triangle | accept, as in review 12 | least-angle end as above | S3 |
| ont1873b_6 | isosceles_perpendiculars_sum | accept, as in review 13 | effective apex stop about 172° | O1 |
| the eleven others read here | | accept | yes | |
| all others | | accept, as in reviews 12–13 | yes | |

## Order of fixes

1. **O1 with S1.** Write one note that completes Q1:
   - every declared relation of three points, snapped ones included,
     taken per relation;
   - when a reading through constructed points is the relation.

   Apply it in `box_readings`, then rerun `rect_second.py`,
   `bp_answer_reads.py`, `flat_b.py` and `iso_apex.py`.
2. **S3.** Settle K4: one measure of a named figure's angle stop. Make
   `families.json` declare it the same way in every family with a named
   triangle. Then meet the band in `parallel_bisects_other_side`'s method
   if the bend governs. Rerun `stops.py` and `tri_least.py`.
3. **S2.** State the layout rule for given figures the statement does not
   relate, and take item readings only within related figures. Rerun
   `sss_cross.py`.
4. **M1–M3.** Restate Q2's near-pair clause on the held line, and drop the
   own-form gap through a near pair. Compute a short strip's reason from
   its counts. Build snapped-relation strips, or banner J7.
5. Rerun the trace and sweep stages through the pipeline, then
   `regen_cmp.py`, and review again before Split.
