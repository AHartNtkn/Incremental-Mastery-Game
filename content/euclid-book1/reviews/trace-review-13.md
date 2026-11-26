# Trace review 13: Book I worked solutions and productions

2026-11-26. This is the thirteenth independent review of P step 2 (*Trace*)
for Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, and §7.18 rule 1 (the family's ✓);
- notes 59–65 and 70, and note 73, which supersedes note 71 and is what
  review 12's fixes implement;
- `DOMAIN.md` and `procedure/domain/families.json` (with its new "bounds");
- the decision "Book I: trace review 12 applied" (`docs/decisions.md`) and
  the Response at the end of review 12.

The trace-stage files were last changed at d187fc5. That commit touched
`productions.py`, `tools/solve.py`, `tools/menus.py`, the new
`tools/sweep.py`, `families.json`, `pipeline.json`, `DOMAIN.md` and
`sweep.json`. In `bank/`, it changed only three anchor files, and only the
order of two keys (B and C) in each. No stored trace changed.

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review13/`, and the script names below refer to that
folder unless they say `review12/`. Review 12's scripts were rerun
unchanged from `/tmp/claude-0/scratch/review12/`. Every solver is called in
memory, and nothing writes `bank/` or `sweep.json`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Review 12's findings are fixed where they were measured:

- reading (d) is gone;
- the lines the conclusion names are in the item's figure;
- every stated constraint is declared and applied;
- renaming, snap ranges, bend readings, port sorts and the bisector ranges
  are fixed.

The bank regenerates identically: 34 problems, 44 traces and 1,031 steps.
Every stored trace is a correct, complete proof. A fresh sweep at seed 77
finds 0 failures. So do probes on every declared collapse and on the
item's readings.

Three things do not hold:

1. **Note 73 P2 is not derived from notes 61, 64 and 65 (S1).** It does
   three things those notes do not allow:
   - it measures a point-on-a-line question by a bend, which can be double
     the point's gap;
   - it lets that measure depend on how far the trace has named the line;
   - it treats a reading as a relation of two lines even where the two
     points that fix the line are one place to the reader.

   It accepts readings a careful reader cannot make. Fully specified cases
   are below. The stored methods do not use these holes today: P2 and P3
   change no outcome in 6,800 uniform draws, and no passing trace has two
   points within the margin.
2. **Reading (b) measures a declared collapse a second time, at half its
   measure (S2).** This is the argument note 73 P1 used to withdraw reading
   (d), applied to a reading that is still in force. It leaves out 17% of
   near-flat triangles in `sss_equal_in_every_respect` where the method
   passes. In `quad_sides_exceed_diagonals` it does the same at the newly
   drawn diagonals.
3. **The stop grids count draws the box leaves out as coverage (S3).** At
   seed 77, 14 of the 206 reached strips run the method on fewer than 30
   draws, and three on none. The grids have no strip on any declared
   collapse or declared relation, which note 64 J7 asks for.

Counts: **0 blocking, 3 serious, 4 minor, 2 open questions.**

## What was run

- **Checks.**
  - `python3 -m unittest content/euclid-book1/procedure/tools/test_menus.py`
    passes 35 tests. `python3 -m pytest -q procedure/tests` passes 147.
  - `python3 procedure/check.py content/euclid-book1` passes.
  - `pipeline.py status euclid-book1`: trace, sweep, split-anchor and check
    are current.
  - `review12/regen_cmp.py`: 34 problems regenerate identically, with 44
    traces and 1,031 steps.
- **The sweep tool.** `python3 tools/sweep.py --n 300 --seed 77 --jobs 3
  --out .../review13/sw.json` (output `sw.json`, `sw.txt`) ran in 8 m 25 s
  and exited 0:
  - sweeps: 10,200 draws, 1,535 left out, 0 failures;
  - grids: 251 strips, 206 reached, 59,531 draws, 13,671 left out, 0
    failures.
- **Review 12's reproductions**, run unchanged from `review12/` (outputs
  here with the same names): `prose_constraints.py`, `near_iso.py 300 3`,
  `diag_add.py 3000 6`, `iso_snap_range.py 600 4`, `bis_range.py 400 2`,
  `m2_rest.py`, `ports_obj.py`, `ports_check.py 10 3` and
  `named_lines.py 5`. Scripts written for this review reproduce what the
  removed functions' scripts tested: `m1.py` and `sss_flat.py` in place of
  `bp_depth.py`, `d_cuts.py` and `tri_d.py`.
- **On note 73.**
  - `p2_unit.py` and `p3_unit.py`: fully specified cases.
  - `p2_cf.py 200 11` (all families) and `p2_cf.py 1500 5 band
    bisect_parallelogram_from_point`: each draw is run five ways:
    - as committed;
    - with P2's lines measured by J2's gap;
    - with P2 off;
    - with P3 off;
    - with both off.
  - `p2_log.py 1500 5 band …`: every reading P2 lifts out of the margin.
  - `pairs.py 200 13` (all families) and `pairs.py 400 3 bandE …`: passing
    traces with two named points within the margin.
- **On the box.** `flat_b.py 200 5 …` and `sss_skip_b.py` (reading (b) at near-flat corners),
  `pairwise.py` and `why_out.py 100 4`.
- **On the grids.**
  - `blind.py`: a failure injected after the box is counted.
  - `edges.py 300 31`: strips that sweep.py does not build. One is on each
    declared collapse, with the collapse measure in 1°–4°. The other is on
    the item's readings, with the least item reading in 1°–4°.

## Review 12's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1 reading (d) | **Fixed.** `area_regions` and `depth` are gone; `item_readings` has (a)–(c). Note 73 P1 is sound (see *Note 73*) | `sss_flat.py`: of 400 triangles with angle A in [1, 4] or [174, 179], none is left out by an inside reading. But reading (b) now does what (d) did at the flat end (S2 here). `m1.py`: a thin parallelogram is treated alike with E at a vertex or elsewhere |
| S2 lines the conclusion names | **Fixed** (`goal_lines`) | `diag_add.py 3000 6`: 0 of 2,931 and 0 of 3,000 kept draws with a corner within the margin of a named line. `named_lines.py`: the only undrawn lines run to an answer's free point (AE, BE, CE), which L1 leaves out. The new diagonals bring a second measure of the collapse (S2 here) |
| S3 prose constraints | **Fixed** | `prose_constraints.py`: all nine breaking cases are left out by the declared bound or the ratio stop. `near_iso.py`: every near-isosceles draw is left out by `differ`. The audit of every constraint is below; one is undeclared but covered (M4) |
| M1 renaming | **Fixed** | `m1.py`: at 1.5° the parallelogram is left out wherever E is (vertex or not). At 3° it is kept and passes wherever E is |
| M2 snap past a range | **Fixed** | `iso_snap_range.py 600 4`: every snapped draw is inside [0.2, 0.8] (40 and 37 snapped, 6 left out) |
| M3 bend for point questions | **Fixed** | grep: the only `collinear` without `ask=` is `triangle()`. `m2_rest.py`: `rec.inside` now logs the gap, 0.917° |
| M4 port sorts | **Fixed** | `ports_obj.py`: each port admits exactly the kind its run accepts. `ports_check.py 10 3`: 11,246 generated steps fit their ports. The only refusals of admitted bindings are `rec.sector`'s geometric "falls nowhere" and a repeated point, neither of which is a sort or a count |
| M5 grids in the repo | **Fixed as a tool that counts failures** (`blind.py`). Its strips are not the coverage L5 and J7 ask for (S3 here) | |
| M6 bisector ranges | **Fixed** | `bis_range.py 400 2`: (178, 179] is kept and passes in the re-entrant family. The readings leave out the rest |
| O1, O2 | **Settled** by note 73 P1 | |

## Note 73 on its merits

- **P1 is derived.**
  - D1 and K1 put the box's readings on the item's figure, and reading
    (d)'s ground was a claim about methods (D3).
  - Its O1 answer, that thinness is the declared collapse, follows from
    J1's one measure for each relation.
  - But the same J1 argument also applies to reading (b) at a corner that
    is near flat, which P1 leaves in force (S2).
- **P3 is sound as stated**, given J2's measure of the incidence.
  - The meeting point lies on the second line exactly. Its distance from
    P is then gap(P, CD) / sin φ, where φ is the angle between the lines,
    so it is never less than P's gap.
  - So the distance never bound before P2, and P3 changes nothing.
    `p2_cf.py`: switching P3 off changes no outcome in 6,800 uniform draws
    or in the 1,500-draw thin band.
  - It becomes unsafe only together with S1's P2. Once P2 lifts the
    incidence's measure, P3 removes the one distance that still showed a
    meeting point within the margin of an end (`p3_unit.py`).
- **P2 is not derived** (S1).

## Blocking

None. Every stored trace is a correct proof of its instance.

## Serious

### S1. Note 73 P2 measures a point-on-a-line question by a bend, over the line's named extent, and through a pair that may be one place (note 64 J1–J3, note 65 K3, note 61 F4)

**Where.** Note 73 P2. `productions._through_known_line`, called by
`collinear`, `side` and the cut-inside reading of `fig.area_split`, and so
by `incident` in `rec.meets`.

**What the texts fix.**

- J1 measures "a point on a line" by the point's gap.
- J1 keeps the bend for "three points … none of them named as a point on
  the line of the other two".
- J2 gives "which side of a line a point lies, or whether it is on the
  line: the point's gap from the line".
- K3: where the narrowness comes from two points being near ("points
  near"), the reading is charged to their coincidence and measured by
  their distance.
- J1 forbids anything drawn to enter a measure.

**What P2 does, and why each part goes beyond the texts.**

1. **The bend measures a point named on a line.** P2 asks whether the
   third point lies on a held line, which is a point named against a line.
   It then measures that question by the bend over the line's farthest
   named points and the point. Where the point is off the middle of the
   line, that bend is about twice its gap. This is note 63's conflict the
   other way round: note 64's *Why* rejects the middle point's gap because
   it halves the margin, and P2 doubles it.
   - `p2_unit.py` case 1: A (0, 0), B (2, 0), and Z (1, sin 0.6°) at the
     scale 1.
     - Z's gap is 0.600°, within the margin.
     - With AB held, `collinear(A, B, Z, ask=2)` and `side(Z, A, B)` both
       log 1.200°, and the reading is accepted.
     - A reader sees Z 0.6° off the line, which the margin says cannot be
       read.
2. **The measure depends on what the trace names.**
   - `p2_unit.py` case 2: the same Z, with the held line named from A to
     M (0.8, 0). The reading is 0.600°.
   - When a method also names N (2, 0) on that line, the same reading of
     the same three points is 1.200°.
   - So one relation gets different measures depending on which points a
     method names on the line. Note 73's own reason against measuring on
     the constructed point says J1 rules this out.
3. **"Two points fix a line" is taken without asking whether the two are
   two.**
   - P2's equivalence holds only where the reader can tell the two points
     on the held line apart. X on line AB lies on line AC exactly where X
     is A or the lines are one.
   - P2 takes the largest of the equivalent readings and never reads the
     pair's distance. So it lifts a reading that is narrow only because two
     points are near, which K3 charges to their coincidence.
   - `p2_unit.py` case 3: A (0, 0) and B (1, 0), with X on AB 0.3° from A
     (one place to a reader), and C 20° off AB. The question "is X on AC"
     is 0.103° in its own form. With ABX held it logs 20.000°, and the side
     reading also logs 20.000°.
   - `p3_unit.py`: P lies on a held line BD, 0.3° from D, so it is 0.212°
     off CD. `rec.meets(P, K, C, D)` answers "beyond P, between C and D",
     and every reading it logs is at least 85°.
     - The order is no longer measured by distance (P3), and the
       incidence is lifted through BD.
     - A reader sees the line PK meet CD at the place of P and D.
     - Without the held line, the same call logs 0.212° and is refused.
4. **No banner.** Notes 64 J1–J2 and 65 K3 do not point to note 73. So for
   a point against a held line, two measures are live at once.

**What it changes in the bank and the sweeps.**

- `p2_cf.py 200 11`, over all 34 families and 6,800 draws: the five
  variants give the same outcome on every draw (5,766 pass, 1,034 out).
- `p2_cf.py 1500 5 band bisect_parallelogram_from_point` (angle A within
  3° of 0° or 180°):
  - 198 draws are kept;
  - 8 of them pass only with P2;
  - all 8 also pass when P2's lines are measured by J2's gap.

  So the stored methods need only P2's change of line, never its bend.
- `p2_log.py`: in the band, P2 lifts 568 readings out of the margin. None
  is through a pair within the margin of one place.
- `pairs.py`: no passing trace has two named points within the margin of
  one place. There were 5,777 passing traces over 6,800 draws, and 280 in
  the band with E 1°–3° from a diagonal.

**Fix (general rule).**

- A reading through a line the trace holds is charged to the third point's
  incidence with that line only where the two points that fix the line are
  not within the margin of one place (reading (a)'s measure).
- That incidence is measured by J2's form for the question it is: the
  third point's gap from the line of those two points, never the bend over
  the line's named extent.
- Where the pair is within the margin, the reading is charged to their
  coincidence (K3) and measured by their distance.
- The largest over the equivalent forms then stays. `p2_cf.py` shows that
  the gap form keeps every outcome the stored methods need.
- Banner note 64 J1–J2 and note 65 K3 with the amendment. Rerun
  `p2_unit.py`, `p3_unit.py` and `p2_cf.py`.

### S2. Reading (b) measures a declared collapse a second time, at half its measure, at every near-flat corner (note 64 J1; note 73 P1's own argument; note 65 K1(b))

**Where.** `item_readings` (b), for a corner of a declared collapse or of
the named figure, read against the segment that joins its two neighbours.
In a triangle that segment is the opposite side. In a four-sided figure it
is a diagonal that `goal_lines` now draws.

**Why it is a second measure.**

- The corner's gap from that segment is the middle point's gap from the
  chord. Note 64 J1's *Why* rejects that measure because it is about half
  the bend.
- The relation it bounds is the declared collapse (`collapse`), or the
  named figure's angle stop. Each already has its J1 measure.
- Note 73 P1 withdrew reading (d) on this ground: "half the declared
  collapse measure, so it was the same relation with a doubled stop (J1)".
  Reading (b) at a corner near 180° is the same case.

**Reproduction** (`flat_b.py 200 5`, `sss_flat.py` and `sss_skip_b.py`).

- **`sss_equal_in_every_respect`.**
  - Draws with the named figure's greatest angle in [176°, 179°]: 30 of
    200 are left out by "A on BC" (or its like) alone. In those draws the
    J1 bend is 1.41°–1.80°, outside the margin, and reading (b) is
    0.90°–0.98°.
  - With the corner readings of the two given triangles skipped, 51 of 300
    draws with angle A in [176°, 179°] change from out to pass. The method
    passes on all 51.
  - So the box's effective flat stop for these triangles is about 178°,
    where DOMAIN.md's is 179°.
- **`quad_sides_exceed_diagonals`.**
  - 19 of 200 draws with a corner in [176°, 179°] are left out by that
    corner's reading against the diagonal of its neighbours. The bend is
    1.41°–1.70° and the gap is 0.75°–0.93°.
  - With that reading skipped, the method passes on all 19.
  - This cut arrived with review 12 S2's fix. The diagonals are named
    lines, and drawing them added the reading.
- **Not affected:** `midpoints_line_parallel`, `parallel_bisects_other_side`
  and `isosceles_equal_to_triangle`. In those families the "angles" bound
  or the ratio stop leaves out most of the band first, and what is left
  out by reading (b) there is a point the statement fixes against a side,
  not a corner.

**Fix (general rule).** A reading whose three points are three points of
one declared collapse, or a corner of the named figure and its two
neighbours, bounds that relation and is measured by the relation's J1
measure (the bend), not by the corner's gap. Where that measure is outside
the margin, the reading does not cut the box. Settle O1 first: it is the
conflict between J4's letter and J1. Rerun `flat_b.py` and `sss_flat.py`.

### S3. The stop grids count draws the box leaves out as coverage, and cover no declared collapse or relation (note 70 L5, note 64 J7)

**Where.** `tools/sweep.py`: `grid()`, `strips()` and `sweep.json`.

**What holds.** A failure is counted.

- `blind.py` injects a failure after the box (every `rec.meets` raises).
  `grid()` counts it in a named-figure strip (22 of 60) and in a parameter
  strip (50 of 60), and the sweep counts it too (54 of 60).
- A run that fails before the box is counted.
- The strips come from the declarations: parameter ranges, named figures,
  and the entries of "bounds".

**What does not hold.**

- **Draws left out count toward the strip's N.** J7 and L5 ask for 500
  draws of the box within three margins of each bound, and every stored
  method runs on them. `grid()` stops at N draws, counting outs.
  - At seed 77, 14 reached strips run the method on fewer than 30 draws.
  - The two `quad_bisectors_angle` least-angle strips and
    `isosceles_perpendiculars_sum`'s greatest-angle strip each keep 0 of
    300.
  - `exterior_angles_four_right`'s five strips keep 4–18 of 300.
  - `sweep.json` reports these as reached with 0 failures. They could not
    have shown a failure.
- **Placement ignores the box's other bounds.** `why_out.py 100 4`:
  - In `quad_bisectors_angle`'s least-angle strip, 82 of 100 draws are
    re-entrant figures that the `convex` bound leaves out.
  - In `exterior_angles_four_right`, 47 of 100 are collapses and 23 are
    re-entrant.
  - So the strip measures the draw generator, not the stop.
- **Partial strips pass silently.** 17 strips stop short of N at the try
  cap. Examples: `parallels_equal_inclinations` AC/AB low end has 79 draws
  (seed 12), and `kite_right_angles` BC/AB low end has 131.
- **No collapse, relation or item-reading strip.**
  - J7: "Edge grids cover each declared relation and collapse".
  - `strips()` builds none for `collapse`, for snapped relations, or for
    K1's readings.
  - `edges.py 300 31` built them by hand, from the given figure the box
    receives: 3,363 draws with the collapse measure in 1°–4° and 6,640
    with the least item reading in 1°–4°, with 0 failures. Some of these
    strips came out thin: `trapezium_midline_halves` 4 draws,
    `two_isosceles_same_base` 45, `perpendicular_shortest` 81 and
    `exterior_angles_four_right` 63 on its collapse.
  - So the result stands, but the stage's evidence does not cover it.

**Fix (general rule).**

- A strip's N counts draws the rest of the box keeps. A draw is placed by
  the strip's measure, then the box applies its other bounds, and only a
  kept draw counts.
- A strip that cannot reach N kept draws within its try budget is reported
  with the reason (unreachable by the ranges, or emptied by a named bound),
  never shown as covered.
- Strips are built for every declared collapse, every declared relation's
  snap boundary, and the least item reading, from the given figure, as
  for the other bounds.

## Minor

### M1. `sweep.json` does not say why a draw is left out (note 59 D3)

The stage records only "out" counts. A box cut too wide, as reading (d)
was and as S2 is, cannot be seen in the stage's output. Review 12's table
of exclusions had to be rebuilt by hand, and so did S2 here.

*Fix (general rule):* record, for each sweep and strip, the box's reasons
for leaving draws out, grouped by declaration (a collapse, a stated bound,
the ratio stop, a named item reading, a snap's move).

### M2. A `param_ratio` strip reads the ratio with its sign, though the bound reads its size

`param_bounds` reads |p/q|, but `grid()` places by p/q.

- In `perpendicular_shortest`, QR ranges over [−0.8, 0.8]. The bound
  |QR|/dist ≥ 1/5 has two edges, near QR = ±dist/5.
- The strips place only the positive side: 202 and 264 draws at seed 12,
  all with QR > 0. The negative edge is never gridded.

*Fix (general rule):* a strip reads a bound's measure with the bound's own
function (`param_bounds`' value), never a reimplementation.

### M3. One stated constraint has no declaration (note 70 L5)

`angles_on_one_side_two_right` states that "the k directions … differ
pairwise by at least 1 degree". It has no "bounds" entry, so it gets no
strip.

- `pairwise.py` shows that the box applies it exactly, through reading (a)
  on the rays' ends: every draw with a least gap under 1° is left out, and
  every draw at 1.05° or more passes.
- But that is because every ray is as long as the scale, not because of a
  declaration.

*Fix (general rule):* every stated constraint is either a "bounds" entry or
names the declared collapse or item reading that applies it. The grid then
builds its strip from that.

### M4. Note 73's banner is missing on notes 64 and 65

This is the same as S1's fourth point. It is listed here so that it is not
lost if S1 is settled by a note that keeps P2. Notes 64 J1–J2 and 65 K3
must point to whatever rule replaces their measure for a point against a
held line (CLAUDE.md: never two live versions).

## Open questions

### O1. Does J4 leave out a figure whose reading is within the margin when the relation it bounds is declared and outside it? (note 64 J3–J4 against J1 and note 73 P1)

- **J3–J4's letter:** where a reading is within the margin and no relation
  it bounds is, the figure "cannot be shown". This would keep S2's cut, and
  it would have kept reading (d).
- **J1's *Why* and note 73 P1:** a reading that is a second, smaller
  measure of a relation already measured is no new boundary. This removes
  both.

*What would settle it:* a note that says when a reading's narrowness is
the relation it bounds, measured twice (so J1 governs and the reading
does not cut), and when it is a separate fact the reader cannot see (so J4
governs). It could take K3's test: are the reading's points near one
another? It should be argued from what the reader sees, and checked
against review 12's (d) case and S2's two families.

### O2. Which J1 form does a triangle reading take when two of its points lie on a held line?

`_through_known_line` with `ask=None` takes the larger of the bend of the
three and the third point's measure against the held line.

- J1 gives the bend to three points "none of them named as a point on the
  line of the other two".
- K3 calls a point named where the item's figure holds the incidence, but
  not where a trace holds it.

*What would settle it:* a sentence in the note that replaces P2, saying
whether an incidence the trace holds (F2) names a point in K3's sense.

## Stated constraints against "bounds"

Every constraint in families.json was read against its declaration
(`fams.txt`). Each reads what its prose says, apart from M3:

- **Ratios and lengths:**
  - `square_on_diagonal` AC ≥ 0.1;
  - `square_secant_exceeds_diagonal` BE, EC and CF against the side;
  - `kite_right_angles` AB/AC ≤ 5/√26 and BC/AB;
  - `trapezium_midline_halves` CD/AB and the height (D|AB) against both;
  - `isosceles_perpendiculars_sum` AD, DB and AC against AB;
  - `two_isosceles_same_base` CD/AB;
  - `right_triangle_cut_off` AB/BC;
  - `isosceles_least_perimeter` BD/AC;
  - `parallels_equal_inclinations` AC/AB;
  - `perpendicular_shortest` |QR|/dist and QR/PQ.

  The parameter ranges carry `BE_over_side`, `AD_over_AB` and `base_angle
  ≤ 84.26`.
- **Angles:** the "angles" bound in
  - `quad_sides_exceed_diagonals` and `quad_bisectors_angle`;
  - `midpoints_line_parallel` and `parallel_bisects_other_side`;
  - `isosceles_equal_to_triangle`;
  - `exterior_angles_four_right` ("corners" is the given corners in
    letter order, which is the figure's order).

  "round B" in `angles_about_point_four_right`.
- **Shape:**
  - `simple` (`quad_sides_exceed_diagonals`);
  - `convex` (`quad_bisectors_angle`, `exterior_angles_four_right`), which
    tests one way round and a total turn of 360°.
- **Unequal angles:**
  - `rhombus_opposite_angles` |BAD − R|;
  - the oblong's |ABD − ADB| = 2·|atan(h/w) − 45°|, as the prose states;
  - the three scalene pairs.
- **Covered otherwise:**
  - `half_difference_of_supplements` ABD ≥ 1°, by angle_deg ≤ 89;
  - "C not on AB or AP", by the declared collapses;
  - "P not within the margin of a corner", by reading (a) and the solver's
    G4 refusal;
  - the bisector ranges, by the domain's range;
  - the pairwise directions, by reading (a) (M3).

## Each trace

No stored trace changed since review 12. I read three again in full:

- `ont1873b_7`: 31 steps, the centre method;
- `csc1873may_6`: I.20 four times, then the halves;
- `ont1874_7`: I.5 and I.32 on the cut-off triangle.

A teacher accepts each. The other 31 stand on review 12's reading,
unchanged, and on this review's regeneration and sweeps.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1889_3b | sss_equal_in_every_respect | accept | yes, but reading (b) leaves out about 17% of the band at 176°–179° where the method passes | S2 |
| csc1873may_6 | quad_sides_exceed_diagonals | accept (re-read) | yes, but the drawn diagonals give each corner a second, halved flat stop | S2 |
| ont1873b_7 | bisect_parallelogram_from_point | accept (re-read) | yes. In the thin band, 8 of 198 kept draws pass only by P2's change of line, which the gap form keeps | S1 |
| ont1874_7 | right_triangle_cut_off | accept (re-read) | yes | |
| cop1889_5b | perpendicular_shortest | accept | yes; the negative edge of the QR bound is not gridded | M2 |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes; the pairwise constraint is applied by reading (a) | M3 |
| all 28 others | | accept, as in review 12 | yes | |

## Order of fixes

1. **O1, then S2.** Settle whether J4 or J1 governs a reading that is a
   second measure of a declared relation. Then apply that one rule to
   reading (b) at a near-flat corner. Rerun `flat_b.py` and `sss_flat.py`.
2. **S1, with M4.** Restate P2:
   - J2's gap for the third point;
   - the pair on the held line read apart (K3);
   - the largest over equivalent forms kept.

   Settle O2 in the same note, and banner notes 64 and 65. Rerun
   `p2_unit.py`, `p3_unit.py`, `p2_cf.py` and `pairs.py`.
3. **S3, with M1–M3.** Count only kept draws toward N, report strips that
   cannot reach it, and add strips for collapses, relations and the least
   item reading. Read every bound by its own function, and record the
   box's reasons in `sweep.json`.
4. Rerun the trace stage and the sweep stage through the pipeline, then
   `regen_cmp.py`, and review again before Split.

## Response

Applied in the commit that adds [note 74](../../../docs/theory/74-one-relation-one-reading-resolution.md) and the decision "Book I: trace review 13 applied".

- **O1, S2.** Note 74 Q1: a reading whose boundary is a declared relation of the same points (a named figure's corner with its neighbours, or any three points of a declared collapse where the family snaps none) takes that relation's J1 measure, the bend. J4 governs only a reading with no declared relation behind it. `box_readings` builds those figures from the declarations and passes them to `item_readings`, which measures reading (b) of such a point by the bend.
- **O2, S1.** Note 74 Q2 supersedes note 73 P2: a reading through a line the trace holds is the third point's gap from that line (an incidence the trace holds names its points, in K3's sense), or, where the line's two points are within the margin of one place, their distance (K3). The largest of the equivalent readings is taken. `_through_known_line` applies it; the test covers the near-pair case.
- **S3.** Note 74 Q3: a strip counts only draws the box keeps, each run in full, up to N within its try budget. A short strip is reported with its reason and never shown as covered. Strips are built for every declared collapse and for the least item reading.
- **M1.** `sweep.json` records the box's reasons for leaving draws out, grouped by declaration, for each sweep and strip.
- **M2.** A `param_ratio` strip places draws by `param_bounds`' own value.
- **M3.** The constraint's prose names the reading that applies it (reading (a) on the rays' ends), and the least-item-reading strip covers it.
- **M4.** Notes 64, 65 and 73 carry banners pointing to note 74.

The new grids found two failures, both fixed by general rules. A draw that puts two given points at one place now leaves the box by reading (a), instead of failing in the trace builder. And the point that names a parallel, where one parallel is met with two lines, is kept off every line it will meet (note 61 F3), not only the first.

Result through the pipeline: 17,000 sweep draws (2,534 left out), 0 failures; 305 strips, 211 at N, 42 short because the box leaves their draws out, 52 that no draw in the ranges reaches; 114,012 kept grid draws, 0 failures. No stored trace changed; split-anchor and check pass.
