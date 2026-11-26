# Trace review 10: Book I worked solutions and productions

2026-11-26. This is the tenth independent review of P step 2 (*Trace*) for
Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.12 item 3, and §7.2;
- notes 51 and 52 (suppositions), note 56 (construction), and notes 59–63
  as notes 63 and 64 amend them;
- note 64 (J1–J7: one measure per form of relation, readings by form, the
  charging of narrow readings, snaps in the figure, the scale, the box is
  the item's, sweeps at a stated risk);
- `DOMAIN.md` and `procedure/domain/families.json`;
- the decisions "Book I: trace review 8 applied" and "Book I: trace review
  9 applied" (`docs/decisions.md`, 2026-11-26), and the Response table of
  review 9;
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief).

Reviewed at commit d867aa1 (main):

- `procedure/productions.py`;
- `procedure/tools/solve.py`, `tools/trace.py`, `tools/menus.py` and
  `tools/test_menus.py`;
- `procedure/domain/families.json`;
- the 34 stored problems in `procedure/bank/` (44 traces, 860 picks);
- `procedure/check.py` at the repo root.

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review10b/`. Review 9's reproductions, copied
unchanged, are in `repro9/`. New scripts are in `new/`. Script names below
are in those folders.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Review 9's Response holds on most of the cases review 9
failed:

- The parallelogram snap now moves in the figure.
- The thin, attributed and half-bend cases no longer snap from beyond the
  margin.
- The rhombus keeps 178°–179°.
- `no_common_segment` keeps its whole box with Simson's E.
- Every family's scale follows J5.
- The statement's incidences are stated and checked in the trace, the
  replay and the menus.

Every sweep, edge grid and reproduction the Response cites passes again.
The 44 stored traces are correct proofs of their drawn instances. The 13
problems that changed (stated lines, and E in `no_common_segment`) are as
good as before, or better.

Note 64 is not implemented as written in three places:

1. **The angles-about-a-point snap still depends on the method's free
   choice** (S1). The family snaps two given lines onto one straight line
   only where the method cannot produce a third line clear of the others.
   The Response says this snap now holds "whatever the method". It does
   not. In 2,000 box draws, 714 (36%) have two given lines within the
   margin of one straight line (as close as 0.18°). None of them is
   snapped or stated.
2. **A snap that is not an incidence still moves the figure beyond the
   margin** (S2). In `isosceles_perpendiculars_sum`, the right-angle snap
   moves C up to 2.47° and the foot F up to 1.96°, by F4's measure at the
   figure's scale. J4 says "a move larger than the margin is not a snap".
3. **J4's "readings of the points the statement fixes" are a hand-written
   list in one family** (S3). The parallelogram's witness leaves out 6.6%
   of the box. Part of that cut rests on points that are not in any
   figure, such as where the answer line meets a side's line outside the
   side, and on a diagonal no method draws. No other family has such a
   list, so J4 is applied wherever the stored method happens to refuse.

Counts: **0 blocking, 3 serious, 7 minor, 3 open questions.**

## What was run

- **Checks.**
  - `python3 -m pytest -q` passes 26 tests in
    `content/euclid-book1/procedure/tools/` and 70 in `procedure/`.
    One test in `test_menus.py` is shadowed (M5).
  - `python3 procedure/check.py content/euclid-book1` fails only on the
    missing `split.json` and `anchors.json`.
  - On a copy of `procedure/` (`proc/`), `tools/solve.py` rewrites all 34
    bank files byte for byte: 860 picks, no fault (`solve_run.txt`).
- **Changes since review 9.** In the bank, 13 files changed:
  - 12 gain stated straight lines as givens (`l1`, `l2`, …): the
    midpoints and parallel families, the perpendiculars, four angle
    families, the intersecting lines, the shortest perpendicular, the
    bisected diagonals, the midpoint squares and the secant;
  - `cop1888_3b_common_segment` takes E at right angles to AC and states
    ABC.

  I read each changed trace.
- **Review 9's reproductions** (`repro9/`):
  - `bp_frame.py`: the thin case (E 3.06° off AC) is no longer snapped,
    and the other two move by exactly their gap;
  - `bp_snapdist2.py`: 18,292 kept and 2,395 snapped. None moves more
    than 1°, and none lands on a line it is 1° or more from;
  - `bp_attr.py`: the 26° case is left out by J4 (witness 0.987°);
  - `bp_half.py`: 1.8°–3° off AC is not snapped. At 2·AC the
    configuration is left out (see S3: that cut is sound, because the
    answer line's meeting points read within the margin of AC);
  - `rect_band.py`: no snap from 1.2°–1.4°;
  - `rectcorner9.py`: 17,500 draws, 0 failures;
  - `rhombus_chord.py`: 178.0°–179.0° kept;
  - `perps_EC.py`, `aap_line.py` and `s3a.py`: pass, or are left out by a
    stated rule;
  - `no_common_segment` at 1.0°, 1.5°, 178.0°, 178.5° and 179.0°: kept,
    with E at right angles to AC.
- **Sweeps** (J7 asks for 500 per family; the brief asked for a few
  hundred):
  - `sweep5.py 300 11`: 300 uniform box draws per family. Every failure
    breaks a stated constraint:
    - re-entrant figures in `quad_bisectors_angle` and
      `exterior_angles_four_right`;
    - angles between successive lines outside 1°–179° in
      `angles_about_point_four_right`;
    - a kite outside its `AB < AC` bound;
    - one triangle with a 0.8° angle in `parallel_bisects_other_side`.

    `s_box.txt` tabulates the exclusions.
  - `sweep5c.py 300 12` (`s_c.txt`): 300 constrained draws in each of ten
    families, none failing.
  - Edge grids (`edge5.py`):
    - perpendiculars 15,120, parallelogram 8,748 and rectangle 3,773, all
      passing;
    - range ends 1,520, with 2 failures, both in the trapezium at a ratio
      of 8, outside its stated `[1/5, 5]`.

  This reproduces the Response's rerun row.
- **New searches** (`new/`):
  - `about_snap.py` and `about_freq.py`: two given lines from B near one
    straight line, with and without a clear line to produce;
  - `iso_anglesnap.py`: how far the right-angle snap moves each given
    point;
  - `bp_witness_vs_trace.py`, `bp_wit26.py`, `which_read.py` and
    `onray_gap.py`: the parallelogram witness's cuts against the readings
    the stored method makes, with `on_ray` measured by the bend and by
    the gap;
  - `excl.py`, `iso_out.py`, `rect_out.py` and `ext_collapse.py`: what
    each box leaves out, and why;
  - `meets_end.py`: `rec.meets` with an end of one line within the margin
    of the other, over 1,758 builds in six families;
  - `menu_newplace.py`: menus recomputed with the step builder's
    one-name-one-place check added to construction rivals. 860 picks, 0
    changed.

## Review 9's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1 frame snap | **Fixed** for incidences (J4). Not applied to the angle snap (S2 here) | `bp_snapdist2.py`: 0 of 2,395 snaps move over 1°. `bp_frame.py`: the 3.06° case is not snapped. `iso_anglesnap.py`: C moves 2.47°. |
| S2 attribution | **Fixed** by J3 | `_frame_snap` leaves out a witness reading within the margin whose relation is not. `bp_attr.py`: left out. `rectcorner9.py`: 17,500 with 0 failures. The witness's own scope is S3 here. |
| S3 half bend, drawn chord | **Fixed** | `bend_deg` is read on the shorter arm with nothing drawn. `collapse_reading` is gone. `rhombus_chord.py`: 178°–179° kept. |
| S4 scale | **Fixed in code** (`figure_scale`, `scale_of`; no family has a "scale" list) | `exterior_angles_four_right` still has no side bound, and J5 cuts instead (M2). |
| S5 `no_common_segment` | **Fixed** | The box cut is withdrawn. E is at right angles to AC. Kept at 1°–179°. The trace is Simson's, and a teacher accepts it. |
| S6 incidences | **Fixed** | 13 problems state their lines. `collinear` refuses three named points on one line that no known line holds, in `Trace.step`, `reading_findings` and `menus.search`. `test_incidence_needs_a_datum`. A step does not cite the datum among its inputs: the registry stands in for the citation (see *The productions*). |
| M1 banners | **Fixed** | Notes 52, 59, 61, 62 and 63 point onward. |
| M2 box texts | **Fixed** | The parallelogram, rectangle and perpendicular texts name the J1 measure and the witnesses. |
| M3 `side` and `collinear` | **Fixed by predicate.** The forms are tied to predicates, not to what a reading asks (M1 here) | `which_read.py` |
| M4 unlogged readings | **Mostly fixed** | `_I32_cor1` reads by `side`, and `_meets` logs the crossing angle. `_meets` still decides whether an end lies on the other line with no measure (M4 here). `_I33`'s raw `dot` sign has a boundary the given parallel keeps far away. |
| M5 recognitions settled by data | **Fixed**: the rule is recorded | |
| M6 "at K" | **Kept** as a rival, with a reason (note 57) | |
| O1 sweeps | **Settled by J7.** Its edge-grid clause is not met for every declared relation (M6 here) | |
| O2 H3 against the angle margin | **Settled by J1 and J5** | |
| O3 the box depends on the method | **Not settled.** J6 says what kind of relation is declared, not over which readings. Two live cases (S1, S3). Carried as O1 here | `about_freq.py`, `bp_wit26.py` |
| Rerun | **Reproduced** | See *What was run*. |

## Blocking

None.

## Serious

### S1. The angles-about-a-point snap depends on the method's free choice (note 64 J6, note 59 D1, note 61 F4, note 62 G1; review 9 O3)

**Where.** `_snap_about` (`solve.py:2138`) snaps only
`if "on" not in p and _about_produced(th) is None`. That is, it snaps only
where no line's part produced falls clear of the others, which is the
method's own H4 choice. The family text says the same: "where the part
produced of every line falls within the 1° margin of another line … the
first line and the line nearest its part produced are one straight line …
Otherwise the method produces a line whose part produced falls clear of
the others (note 63 H4)".

The Response's O3 row says "`_snap_about` snaps the statement's relation
(two given lines in one straight line) whatever the method". The code
does not do that.

**Reproduction.**

- `about_snap.py`: k = 4, th = (10, 189.2, 300, 100), turn 0. The lines
  at 10° and 189.2° are 0.8° from one straight line through B. The
  configuration is kept with `on` = None and no stated line, and the
  sweep passes.
- `about_freq.py`: 2,000 constrained box draws. 714 (36%) have two given
  lines within the margin of one straight line, and 0 of them are stated.
  One example: k = 14, th4 = 56.149° and th10 = 236.329°, which is 0.18°
  from straight.

**What the governing text says.**

- J6: "The relations a family declares (G1) … are relations among the
  given points", and "H4 tests every placement the item admits, not the
  range one method writes".
- Note 59 D1's *Why*: otherwise "a different method would see a different
  domain".
- F4: a configuration within the margin of a declared relation "is shown
  and sampled on it".

The family declares the relation, then snaps it only where the stored
method has no other line to produce. So the sampled distribution (§7.2)
depends on the method. A learner shown two lines 0.18° apart sees one
straight line through B, but the problem states nothing. A learner who
uses that line with I.13 is refused for reading an exact relation (F1).

**Fix (general rule).**

- A snap's condition is a function of the given figure alone. Whether
  a relation is declared is decided over the item, not over one stored
  method (O1 below).
- Either declare "two given lines in one straight line" and snap it
  wherever it is within the margin, with G4 for two such pairs at once.
- Or withdraw the declaration and the snap, with a G1 argument that no
  reading of the item depends on it.
- In both cases `_about_produced` stays only as the method's free choice
  (H4). It never gates a snap.

### S2. The right-angle snap moves the given figure beyond the margin (note 64 J4, note 61 F4)

**Where.** `_snap_iso` (`solve.py:246`):
`if P.within_margin(abs((180 - 2*base_angle) - 90)): base_angle = 45`. The
failure is measured as an angle (F4's third bullet), but the move of the
points is never measured. J4: "The distance is measured in the figure by
F4 … A move larger than the margin is not a snap."

**Reproduction** (`iso_anglesnap.py`). Base angle 44.51° or 45.49°, at
every base length and AD/AB in {0.2, 0.5, 0.8}. Each point's move is
measured by `apart_deg` at `figure_scale`:

| AD/AB | C moves | E moves | F moves |
|---|---|---|---|
| 0.2 or 0.8 | 2.43°–2.47° | 0.49° or 1.96° | 1.96° or 0.49° |
| 0.5 | 1.37°–1.40° | 0.69° | 0.69° |

The foot snap in the same function does check the move (D, E, F), so the
two snaps of one family follow two rules.

**Why it matters.** A learner who drags C to 90.9° sees the apex jump
2.5° of the figure's scale. That is the "problem the drawing does not
resemble" of G4's *Why*. It also fixes which configurations are sampled
at the 45° case (§7.2).

**Fix (general rule).**

- Every snap passes its before and after figures through one function.
  That function measures each given point's move by `apart_deg` at the
  figure's scale, and leaves the configuration out (J4) where any move
  exceeds the margin.
- `_frame_snap`, `_snap_iso` (both snaps) and `_snap_about` call it.
- Whether the right angle at C is still a snap, a case, or left out
  where the move is too large is O2 below.

### S3. J4's readings of the points the statement fixes are a hand-written list in one family (note 64 J2, J4, J6; note 62 G2)

**Where.** `_bp_witness` (`solve.py:197`) lists, by hand, the readings the
parallelogram's box tests:

- E, O and each end of a diagonal (bend);
- where the line EO meets the *line* of each side through that end, apart
  from the end;
- that meeting against the other lines through the end.

No other family has a list. Their readings of statement-fixed points are
tested only where the stored method happens to make one, and there a
reading within the margin is a refusal (`Trace.step`), not a J4
exclusion.

**Reproduction** (`bp_witness_vs_trace.py`, `bp_wit26.py`; 2,000 box
draws).

- The witness leaves out 132 draws (6.6%).
- For 26 of these, the stored method builds a trace with no reading
  within the margin once the witness is off:
  - 9 are cut on where EO meets the line of side DC *outside* the side.
    Example: AB 0.2918, AD 0.4864, angle A 145.75°, u 1.9602, v 1.8861,
    reading 0.862°. That point is in no figure: the answer line ends at
    the sides it meets.
  - 17 are cut on the meeting X with AB, read against the diagonal BD.
    Example: AB 0.3928, AD 0.5786, angle A 96.31°, u −0.9137, v 1.9795,
    reading 0.998°. The method never draws or reads BD.
- The other 106 are sound cuts. `which_read.py` shows that at E = 2·AC,
  3° off AC, the method's own I.29.alt reads X and Y within 0.97° of AC:
  the answer line crosses AC at a small angle. J3 and J4 rightly leave
  that out.

**What the governing text says.**

- J4: "a reading of points that the statement fixes is within the
  margin, but no relation it bounds is" leaves the figure out.
- J6: the box is the item's.
- G2: the declared set "is found by a construction, not by review".
- J2: "One function computes each form … A co-exact reading made outside
  these functions is a defect."

The measures here are the right functions, but *which* readings are
tested is chosen by hand. One family's box is cut by points no figure
contains, and every other family's by whichever readings its stored
method happens to make. That is the method dependence J6 removes.

**Fix (general rule).**

- Construct J4's set from the item.
  - The points: the given points and the points the statement fixes,
    including the construction it asks for, as far as that construction
    is drawn.
  - The lines: the given lines and the lines that construction draws.
- Apply J2's forms to every pair (apart) and to every point against
  every such line it is not on (gap), in one function
  (`item_readings(family, params)`), which `box_check` runs for every
  family.
- Remove hand-written witnesses.
- This needs the scope settled first (O1).

## Minor

### M1. J2's forms are tied to predicates, not to what a reading asks (note 64 J2)

J2 measures "whether it is on the line" by the point's gap, and "whether
three points make a triangle" by the bend. But every caller of
`collinear` logs the bend, even where the question is whether one named
point lies on the line of two others:

- `on_ray`, `between`, `rec.ray`, `_on`;
- I.13's off-line checks, `rec.inside`;
- `lines_match`, `fig.par_on_line`.

Only `side` logs a gap.

*Reproduction* (`which_read.py`). Parallelogram 0.4 × 0.4 at 80°, with E
at 2·AC, 3° off AC. `rec.sector` logs "off a line 0.999°" from
`on_ray(E, O, A)`, which is the bend at the shorter arm OA. E's own gap
from OA is 3°. In 2,000 draws (`onray_gap.py`), measuring `on_ray` by the
gap changes no box verdict, because another reading cuts the same
configurations.

*Fix:* give `collinear` the point a reading asks about, where it asks
about one, and log that point's gap. Keep the bend for `triangle` and for
collapses.

### M2. The polygon's sides are still unbounded, and J5's premise reads DOMAIN.md as bounding every given length (DOMAIN.md "ratios of lengths are bounded by the length boxes"; note 64 J5; review 9 S4)

Review 9 asked that `exterior_angles_four_right` bound its sides "as
DOMAIN.md's ratio rule already requires". It does not. J5 instead treats
a side shorter than a fifth of the longest as a gap.

`ext_collapse.py` and `excl.py` show the effect:

- 27 of 300 constrained draws (9%) are left out as "collapses".
- Their corners are bent by 1.7°–10.9°, beside sides as short as 1/180
  of the longest (arms 0.0042 and 0.2412 at a bend of 7.6°).

The box text does say that the collapse measure "replaces the angle
stated above wherever the two differ", so the cut is stated.

But J5's premise, "the domain bounds ratios of given lengths at 1/5 to
5", is DOMAIN.md's rule for *length parameters*. The note itself then
needs lengths that escape it: DE, PA, polygon sides. The longest length J5
divides by can also be one the box does not bound, such as PC from a
point placed far from the rectangle.

*Fix:* bound the polygon's sides by the domain's ratio rule (a
constraint, as the other free-point families have one). State J5 over
"the given lengths the box bounds" for both the least and the longest.

### M3. `_snap_iso` measures at its own hand-listed scale (note 64 J2, J5)

`_snap_iso` uses `scale_of([AB, DE, DF, max(AE, AC), max(BF, BC)])`. The
trace uses `figure_scale(givens)`, over AB, AC, BC, DE and DF. The two
differ where a foot lies beyond C.

*Fix:* every snap builds the given figure and calls `figure_scale`, as
`_frame_snap` effectively does.

### M4. `rec.meets` decides whether an end lies on the other line with no measure (note 64 J2; note 62 G2)

`_meets` calls `incident(…, read=False)`, so the reading "the end is not
on the other line" logs nothing. The only reading it logs is the order
reading, measured by the end's distance from the meeting point. Where the
lines cross at an angle φ, the end's gap from the other line is that
distance times sin φ. So at shallow crossings the logged reading
overstates how readable the configuration is.

`meets_end.py` found no box configuration with an end within the margin
of the other line, in 1,758 builds across the six families that use
`rec.meets`. Nothing excludes one, though.

*Fix:* log the end's gap from the other line (J2: a point on a line) as
the boundary of "at K" against "beyond K".

### M5. A shadowed, stale test (CLAUDE.md rule 12; review 6 M2, review 8 M3)

`test_menus.py` defines `test_builder_refuses_a_drawn_place` twice (lines
144 and 188), so the first never runs. Its fixture, a given M on AB with
no stated line, is now refused by `box_check` before the test's own
check runs.

The behaviour it was meant to test still holds: with `l1 = AMB`, both
"N" and "M" are refused. But no test runs that check.

*Fix:* rename the first test and state the line in its fixture.

### M6. The edge grids do not cover every declared relation (note 64 J7)

J7: "Edge grids cover each declared relation and collapse". Some declared
relations have no grid:

- the collapses of `quad_sides_exceed_diagonals`, `quad_bisectors_angle`
  and `exterior_angles_four_right`;
- the angles-about-a-point snap.

`edge5.py`'s "ends" grid samples range ends only, which do not reach a
collapse boundary inside the box.

*Fix:* one edge grid per declared relation and collapse, built from the
families.json declarations rather than listed by hand.

### M7. The given-figure exclusions are not stated in the families' box texts (note 62 G4, note 64 J4 "the box's text states that set")

`box_check`'s given-figure check is stated once, in DOMAIN.md. The family
texts do not name what it removes:

- `isosceles_perpendiculars_sum`: 4.0% (`iso_out.py`, 40 of 1,000):
  - 30 because a foot lies within the margin of the other perpendicular,
    at base angles 1°–4°;
  - 4 because E lies within the margin of BC near C, at base angles
    10°–35°.

  The Response says 6%.
- `rectangle_point_squares`: 49 of about 2,200 (`rect_out.py`): a corner
  within the margin of the segment from P to the opposite corner, with P
  up to 1.93° from the diagonal by its own gap.

The `isosceles_equal_to_triangle` text still cites G3's "measured on E as
well". J3 re-reads that G3 clause, though the outcome is the same.

*Fix:* each family's text names the given-figure exclusions that apply to
it. This can be generated from the declarations once S3's function
exists.

## Open questions

### O1. Over which readings G1 and J4 are read (review 9 O3, carried)

J6 says that the declared relations, and J4's leave-outs, are relations
among the given points and the points the statement fixes. It does not
say which *readings* of them count:

- those some admitted method makes;
- those the stored methods make;
- every co-exact feature among those points and lines.

S1 (a snap gated by the stored method) and S3 (a hand list in one family,
the stored method's refusals elsewhere) are the live consequences.

*What would settle it:* a note that defines the item's readings as a
construction over the statement's points and drawn lines, fixed before
any trace, and shows how §7.2's distribution then stays the same when a
method is added.

### O2. How J4 measures the move of a snap that is not an incidence

J4 measures "the distance … in the figure by F4". F4 measures an angle
relation by the angle, but the points that move are measured as points.

In S2, a right angle failed by 0.98° moves C by 2.47°. J4 does not say
whether such an angle snap is:

- allowed, by the angle;
- refused, by the point moves;
- or replaced by a case of the item.

*What would settle it:* a clause in note 64 that states the move measure
for every relation F4 lists, argued, as F4 is, from what the reader of a
dragged figure sees.

### O3. Whether J3 can tell "relation near" from "points near" for J1's bend

J3's reason: "Only the relation's own measure tells which." But J1's
measure of three points on one line, the bend read on the shorter arm, is
itself small whenever two of the three points are near.

So for bend relations the relation's measure is narrow exactly when the
reading is, and J3 cannot separate the two cases. In the polygon (M2),
corners bent by up to 10.9° are left out as collapses because one
adjacent side is short.

J1 also bends only "where none of them is named as a point on the line of
the other two", and no text defines "named". The rectangle and the
parallelogram measure their own relations by the gap (a point named on a
line) and their collapses by the bend.

*What would settle it:* a note that decides two things.

- Whether a bend beside a short arm is unreadable (and so a collapse), or
  whether a near pair is charged to the pair's own distance with its own
  margin.
- What makes a point "named" on the line of the other two.

Both should be argued from what a reader at the domain's resolution sees.

## Box exclusions

The figures below come from `excl.py`, `s_box.txt`, `iso_out.py`,
`rect_out.py` and `bp_witness_vs_trace.py`. Uniform draws over the
declared ranges count as in the box only where they meet the stated
constraints.

- **Consistent with the texts and the notes:**
  - the rectangle's corners (G4) and its corner-on-segment cuts (J3–J4;
    not named in the family text, M7);
  - the parallelogram's G4 crossings;
  - the 106 witness cuts the method's own readings confirm;
  - the foot at C, and its move check;
  - the perpendiculars' given-figure cuts (4.0%; text: M7);
  - `isosceles_equal_to_triangle`'s E at A;
  - the declared collapses of the quadrilaterals, rhombus, intersecting
    lines, parallels and bisected diagonals (0–4% each).
- **Stated, but resting on an unsettled reading of J1 and J5:**
  `exterior_angles_four_right`, 9%, mostly corners beside short sides
  (M2, O3).
- **Wider than the item:** the parallelogram witness's 26 cuts per 2,000
  on points outside the figure or an undrawn diagonal (S3).
- **Fitted to a method:** none cut. The angles-about-a-point *snap* is
  gated by the method (S1).

## Each trace

"Box" means the stored method passes the step check, the reading check at
the family's scale, ✓, *one name, one place* and the dead-step checks, on
this review's sweeps, grids and searches. The stored traces are review
9's, except the 13 listed under *What was run*, which I read again.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | |
| cop1888_3b_about | angles_about_point_four_right | accept, both the stored instance and the stated straight-line case | yes, but the snap that decides which configurations state a straight line depends on the method | S1 |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept (DBC now stated) | yes | |
| cop1888_3b_common_segment | no_common_segment | accept: Simson's proof, E at right angles to AC; the supposition's "BD inside EBC" is read in the supposed figure (note 51), valid at every angle | yes, 1°–179° | |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | M6 |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes | |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | |
| cop1888_6ii | parallels_equal_inclinations | accept | yes | |
| cop1889_2 | equiangular_is_equilateral | accept | yes | |
| cop1889_3b | sss_equal_in_every_respect | accept | yes | |
| cop1889_5b | perpendicular_shortest | accept, all three methods | yes | |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept | yes | M4, M7 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept (AOC, BOD stated) | yes | |
| cop1889_9 | square_midpoint_squares | accept both | yes | |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes, 178°–179° restored | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes | |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes | |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes | M6 |
| csc1874jan_4 | quad_bisectors_angle | accept | yes | M6 |
| csc1874jan_6 | rectangle_point_squares | accept | yes (17,500 corner draws, 0 failures) | M7 |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept | yes | M7 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, both methods (ADB, AEC stated) | yes | |
| ont1873b_6 | isosceles_perpendiculars_sum | accept: the stored instance, the 45° case and the foot-at-C case | **no**: the right-angle snap moves C up to 2.47° | S2, M3, M7 |
| ont1873b_7 | bisect_parallelogram_from_point | accept the stored instance and the generated cases (off the diagonals, on one, at the centre, at a vertex) | **partly**: 1.3% of the box is cut on readings no figure contains | S3, M1 |
| ont1874_6 | two_isosceles_same_base | accept | yes | |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept | yes as stated; 9% cut, mostly beside short sides | M2, M6, O3 |
| ont1875_6 | parallel_bisects_other_side | accept both | yes | |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes | |

Every "no" or "partly" concerns generated configurations of the family.
Each stored instance is a correct and complete proof, and a teacher
accepts each.

## The productions

- **Changed since review 9, and sound as far as tested:**
  - `apart_deg`, `off_line_deg` and `bend_deg`, with `collinear` logging
    the bend;
  - `collapse_gap` by J1;
  - `figure_scale` and `scale_of` by J5;
  - `_frame_snap`'s move in the figure, with its G4 move check and J3
    witness charging;
  - the foot snap's move check;
  - `box_check`'s given-figure check;
  - the incidence registry (`add_line`, `given_lines`, `step_lines`,
    `known_on`, and `collinear`'s refusal) in `Trace.step`,
    `reading_findings` and `menus.search`;
  - `_I32_cor1` by `side`;
  - `_meets`'s crossing angle;
  - `no_common_segment`'s E.
- **Short of note 64, or of one rule:**
  - `_snap_about`'s gate (S1);
  - `_snap_iso`'s right-angle snap and its scale (S2, M3);
  - `_bp_witness` (S3);
  - `collinear`'s bend for point-on-line questions (M1);
  - `incident(read=False)` in `_meets` (M4).
- **The registry and the step format.** A step that uses a stated
  incidence does not take the datum as an input. `collinear` checks the
  registry instead. The incidence is therefore checked wherever it is
  read, which is what note 61 F2 requires. But the trace does not record
  which datum each step relies on.
  - Review 9 proposed citing it.
  - The decision "trace review 9 applied" chose the registry.
  - Neither `procedure/README.md` nor note 61 says which is right.

  It is not a defect of any stored trace, because each problem's stated
  lines are among its givens. It is noted for the interface compiler
  (note 56 §4), which builds a step's selectable inputs from `inputs`.
- **Menus.** Rivals are held to the reading and incidence checks at scope
  0. With the builder's one-name-one-place check added to construction
  rivals, no menu changes (`menu_newplace.py`: 860 picks, 0 changed).
- **Ports and faults:** no `ContractError` and no fault arose in the
  reproduction or the sweeps.

## Order of fixes

1. **O1 first, as a note.**
   - Define the item's readings as a construction over the statement's
     points and drawn lines.
   - Then implement S3's `item_readings` in `box_check` for every family.
   - Remove `_bp_witness`.
   - Ungate or withdraw `_snap_about` (S1).
2. **O2 and S2.** State J4's move measure for angle relations. Route every
   snap through one move check.
3. **O3 and M2.** Settle how J3 treats bends beside short arms, define
   "named", and bound the polygon's sides.
4. **M1, M3–M7.**
5. Rerun `solve.py` and the sweeps at J7's 500 per family. Rerun edge
   grids generated from the declarations, `bp_snapdist2.py`,
   `rectcorner9.py`, `iso_anglesnap.py`, `about_freq.py` and
   `bp_wit26.py`. Then review again before Split.

## Response (2026-11-26)

Research note 65 settles O1, O2 and O3 from one requirement: the box is a
function of the item and its parameters, so adding a method cannot change
the sampled distribution.

| Finding | What was done |
|---|---|
| O1, S3 | Note 65 K1. The item's readings are J2's forms over the item's figure: the given points and lines, with the construction the statement fixes where every correct answer draws it. They are every two points (apart), every point against every drawn segment it is not put on, within the segment's span (gap), and every two drawn segments through a point on different lines (bend). `productions.item_readings` computes them, and `box_check` runs it for every family. The parallelogram's answer line and its meetings with the sides are `solve.ANSWER`, built from the given figure. `_bp_witness` is removed. The parallelogram now leaves out 26 of 500 draws (5.2%, against the witness's 6.6%), each on the answer line through a corner or a meeting at a corner, and none on an undrawn line or point. |
| S1 | Note 65 K1. `_snap_about` snaps any two lines within the margin of one straight line through B, whatever the method. Two pairs snap together, and a line within the margin of two others is left out (G4). The stated-line method takes the stated line wherever it falls round B. `about_freq.py`: 691 of 1,977 built draws have two lines within the margin, and all 691 are stated. `about_snap.py`'s (10, 189.2, 300, 100) states ABF. |
| O2, S2 | Note 65 K2. Every snap's move is measured on the points of the given figure, after the similarity that best matches before and after, by F4 at the figure's scale (`productions.snap_move`). The solver wrapper runs it for every snapping family (`solve.FIGURE`), so the right-angle snap and the foot snap follow one rule. Base angles 44.51°–45.49° over 15 base and AD/AB pairs: 1,125 kept, 360 left out, largest kept move 0.988°. |
| O3 | Note 65 K3. A point is named on the line of two others where the item's figure puts it there (a given segment or stated line, the fixed construction, or a stated snap); the relation is then measured by the gap. A bend beside an arm that is itself within the margin is charged to that pair's distance. Otherwise a bend within the margin is a collapse. |
| M2 | Note 65 K4. The ratio rule binds the sides of the figure the item names, so `exterior_angles_four_right` bounds every side to at least a fifth of the longest. J5's floor rests on the canvas fitting the whole figure. The polygon's exclusions fall from 9% to 0 of 500. |
| M1 | `collinear(..., ask=)`: where a reading asks whether one point lies on the line of two others, that point's gap is logged; `on_ray`, `between`, `incident` and the line tests pass it. `test_point_on_line_reads_the_gap`. |
| M3 | `_snap_iso` takes `figure_scale` of `_iso_figure`, the same given figure the solver builds. |
| M4 | `rec.meets` logs each end's gap from the other line through `incident`. |
| M5 | The first test is renamed `test_builder_refuses_a_given_place`, and its fixture states AMB. |
| M6 | Edge grids are built from the box itself: pairs of draws, one kept and one left out, are bisected to the boundary, and the full checks run at three points just inside. This reaches every boundary the box has, declared or found by the item's readings. 788 boundaries in 18 families: 0 failures. The other 16 families have no boundary inside their ranges. |
| M7 | Every family states the item's readings and K2's move rule. The parallelogram's, the angles-about-a-point and the perpendiculars' texts are restated. The isosceles answer's apex is the method's free choice (it is not unique), so the method takes as its base the first side whose apex falls clear of the opposite corner, and the box cut on E is withdrawn. |
| Method choices | Under K1 a method's reading within the margin is its own failure. The parallelogram method's three such draws per 500 are removed by its free choice of diagonal: it takes the one whose ends lie farther from the line through E and the centre. |
| Rerun | 34 problems, 860 picks, no stored trace changed; 30 menu tests and 70 procedure tests pass; `check.py` fails only on Split and Anchor. Sweeps of 500 per family (constrained generators where a family has constraints): 0 failures in 34 families. Box exclusions per 500: parallelogram 26, perpendiculars 18, intersecting lines 13, two triangles 13, rectangle 11, parallels 11, angles about a point 8, oblong 6, quadrilateral 6, least perimeter 4, no common segment 4, perpendicular shortest 3, supplemental angles 3, midpoints 2, bisected diagonals 2, all others 0. Edge grids: 788 boundaries, 0 failures. |
