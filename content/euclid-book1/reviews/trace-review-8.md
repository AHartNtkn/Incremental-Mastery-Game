# Trace review 8: Book I worked solutions and productions

2026-11-26. This is the eighth independent review of P step 2 (*Trace*)
for Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.12 items 3, 4 and 7, §7.15 items 10
  and 13, and §7.17;
- note 40, note 43 (the base), notes 51 and 52 (suppositions), note 54
  (choices at inference sites), note 55 (granted results), note 56
  (construction), note 57 (rivals at inference sites), note 58 (the goal
  of the last step), notes 59 and 60 (degenerate figures and the one name
  of a place), and note 61 (co-exact and exact features, stated data, free
  points on a construction's line, and snapping within the angle margin);
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief);
- the decisions on Book I's step builder after trace reviews 4, 5, 6 and 7
  (`docs/decisions.md`, 2026-11-26), and the Response table of review 7.

The domain comes from `DOMAIN.md` and `procedure/domain/families.json`.

Reviewed at commit 03ac8c8 (main):

- `procedure/productions.py`;
- `procedure/tools/solve.py`, `tools/trace.py`, `tools/menus.py`,
  `tools/test_menus.py` and `tools/bank_params.json`;
- `procedure/domain/families.json`;
- the 34 stored problems in `procedure/bank/`, which hold 44 traces and 860
  picks.

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review8/`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Every fix in review 7's Response table holds on the cases
review 7 failed: K at C, the bands near 45°, near E at F, near O at K, near
a side's line and near the parallelogram's diagonals, centre and vertices.
The 45° trace now proves DE ∥ BC from the right angles, and a careful
teacher would accept it. The 44 stored traces are correct proofs of their
drawn instances.

Note 61 itself is sound: Manders's line between co-exact and exact
features is the right one, and F1–F4 follow from it. Its implementation
is partial, and four serious findings remain:

1. **Exact relations the boxes meet that no family declares** (S1). In
   `isosceles_perpendiculars_sum` the foot E (or F) falls on C for a curve
   of base angles from 1° to about 37.8°. That is inside the box, and the
   solver refuses there ("the given points C and E are at one place"). In
   `angles_about_point_four_right`, the produced line falls along a given
   line whenever two of the lines are opposite. The trace then reads that
   collinearity off the figure and produces a line already drawn. Within
   1° of that line (6.5% of constrained draws) it reads a sector the
   figure cannot show.
2. **Snapped relations are not stated data** (S2). Where the figure snaps
   E onto a diagonal or a side, or P onto a side's line, the givens carry
   no fact saying so. The recognitions (`rec.on_line`, the "at" readings
   of `rec.meets`, `rec.foot`, `rec.sector`) read the exact relation off
   the coordinates. Even at 45°, `rec.foot` does not take the stated right
   angle h4 as an input.
3. **Points still fall within the margin of each other** (S3).
   `free_point` judges "apart" by the largest angle at which any drawn
   point sees the two places, not by F4's measure. A point taken
   (`g.point`) has no rule at all. So K is placed 1.25·10⁻⁴ from E (0.018° by
   F4) in `isosceles_equal_to_triangle`, and the trace reads "DK meets AF
   beyond K". In `bisect_parallelogram_from_point`, E 1.000° off the
   diagonal BD is not snapped, but X, where EO meets AB, is 0.57° from B.
   The trace reads "between A and B" there.
4. **The snap leaves the box** (S4). The rectangle's P, 1.27° to 1.40°
   from a corner, is in the box by the family's text, but it snaps onto
   the corner and is refused. In a thin parallelogram the crossing rule
   moves E by up to 35° (in F4's measure) onto a vertex.

Counts: **0 blocking, 4 serious, 4 minor, 2 open questions.**

## What was run

- **Checks.**
  - `python3 procedure/check.py content/euclid-book1` fails only on the
    missing `split.json` and `anchors.json`.
  - `python3 -m unittest discover -s procedure/tests` passes 70 tests.
  - `cd content/euclid-book1/procedure/tools && python test_menus.py`
    passes 23 tests.
- **Reproduction.** On a copy of `procedure/`, `tools/solve.py` rewrites all
  34 bank files byte for byte (`diff -r` reports nothing): 860 picks, none
  incomplete, and no fault.
- **Menus.** Against 18f07d5, the bank changed only in the `feature` text of
  the `rec.meets` decisions (11 lines in 7 files, review 7 M4). Every step,
  option, goal and menu is unchanged, so review 7's menu check stands.
- **Review 7's failing cases**, rerun with its scripts:
  - `kc_locus.py`: both named quadrilaterals, L at D, and 200 K-at-C locus
    draws all pass;
  - `r6cases.py`, `coinc_quad.py` and `coinc_quad2.py`: 4, 12 and 8 pass;
  - `atK_seam.py` (18 offsets) and `ef_seam.py` (20) pass;
  - `near45.py`: 720 draws within 10⁻² to 10⁻¹¹ of 45° pass;
  - `nearloci.py`: 2,736 draws near the parallelogram's sides, diagonals,
    vertices and centre pass;
  - `seam2.py`: every rectangle offset passes;
  - `prodtests7.py`: the mark and the point taken under a drawn name are
    refused;
  - `sup_replay.py`: the duplicate join inside the supposition is now
    reported.
- **Sweeps** (review 7's `sweep5.py`, unchanged: the step check,
  `figure_findings`, the family's ✓, *one name, one place* at 1e-7, and the
  dead-step checks).
  - Every family: 140 box draws, 4,760 in all. The 287 failures all break
    a stated constraint, as before: gaps over 179°, re-entrant
    quadrilaterals, a kite with AC < AB.
  - The ten constrained samplers: 3,000 draws. The one failure is a
    self-crossing ten-sided figure, which is outside the box.
  - Thin triangles (smallest angle 1° to 4°): 600 draws each of
    `isosceles_equal_to_triangle`, `midpoints_line_parallel` and
    `parallel_bisects_other_side`. None fails.
  - Grids on 0.05: 2,500 draws for each of five families, and 1,500 for
    `square_on_diagonal` (with |AC| ≥ 0.1). None fails.
  - Edge grids (`edge5.py`): perpendiculars 15,120, parallelogram 8,748,
    rectangle and oblong 3,773, and the ends of the other ranges 1,520.
    None fails.
- **New searches at the margin's scale** (note 61 F4: a gap is measured as
  the angle it subtends from the figure's shortest given segment):
  - `given_search.py` looks for exact relations among the *given* figure.
    It covers two points at one place, a point on the line of two others,
    and two given segments parallel, perpendicular or equal. For each
    family, 200 constrained draws find the nearest approaches. Relations
    that hold in every draw are identities. Nelder–Mead drives the 25
    nearest of the others to zero, and the solver then runs on each locus.
    Review 7's search recorded only points that steps make, so it could
    not see these relations.
  - `free_search.py` measures each free point (`FREE_ON`) against every
    other point of the finished figure, marked points included, in F4's
    measure, and minimizes that distance in eight families.
  - `case_boundary.py` takes pairs of draws whose decisions differ,
    bisects to the boundary, and asks two questions there. Is the boundary
    a jump, such as a snap edge or a free point moving to another place?
    Or is it a continuous exact relation, read by a recognition on both
    sides? It covers all 34 families.
  - `coinc_search.py` (review 7's search for points that steps make) was
    rerun at this commit.
- **Reading.** I generated and read the new and changed cases (`gen_show.py`):
  - the 45° trace;
  - the parallelogram with E snapped onto a diagonal, a side, a vertex and
    the centre;
  - the rectangle with P snapped onto a side's line;
  - `quad_bisectors_angle` and `isosceles_equal_to_triangle` with their
    free points moved;
  - `angles_about_point_four_right` on and within 1° of a line.

## Review 7's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1 I.9's point on a vertex | **Fixed** | `free_point` takes K and L off C, D and O. `kc_locus.py`: 0 of 200 refused, and the named cases pass. No construction now names a drawn point once (0 in 1,360 draws, `namedonce.py`). |
| S2 the 45° trace | **Fixed** | At 45° the angle ACB is the stated hypothesis h4. s2–s8 prove DE ∥ BC by I.28 from h2 and h4, and no parallel is drawn. The proof is complete and a teacher would accept it. `test_every_hypothesis_used_with_the_right_angle` passes. S2 below notes that s1 still reads "at C" without h4 among its inputs. |
| S3 bands of 10⁻⁷ | **Fixed on its reproductions**. The margin-scale version remains (S3, S4) | Every reproduction passes: near45 720, nearloci 2,736, seam2, ef_seam, atK_seam. The Response's claim that the margin separates the cases holds for the given points the snap measures. It fails for free points placed by `_apart` and for fixed points whose gap differs from the snapped witness (S3). |
| M1 marks under a drawn name | **Fixed** | `prodtests7.py`: both are refused; `test_mark_never_names_a_drawn_point`. |
| M2 replay inside suppositions | **Fixed** | `sup_replay.py`: "in the supposition at s1: step sX joins CD, which is already drawn". |
| M3 the vertex case | **Fixed**, with a vacuous option set (M4) | s1 is `rec.on_line`, and the case is "E on a diagonal (a vertex)". |
| M4 feature text | **Fixed** | The eight features now name "at either". |
| M5 two live texts | **Fixed** | The note 59 bullet is struck with a pointer, and the docstring is restated. The pointer says a fixed point is named once "only on a stated datum", which nothing holds (M3). |
| M6 the 1° bands | **Settled by note 61 F4**, but measured differently from F4 (M1) | The constraint now cites F4. |
| O1 reading against proving | **Settled in principle by note 61** and implemented in part | F1–F4 are sound. S1, S2 and S3 show where the implementation falls short. |
| Also: \|AC\| ≥ 0.1 | **Accepted** | Scale is free (DOMAIN.md), so a smaller figure is the same problem. 1,500 grid draws pass. |
| Rerun | **Reproduced** | 34 problems, 44 traces, 860 picks, byte for byte; 23 and 70 tests pass; `check.py` fails only on Split and Anchor. |

## Blocking

None.

## Serious

### S1. Exact relations the boxes meet that no family declares (note 60 E2, note 61 F2, F4)

Note 61 ends: "Each family declares the exact relations its box meets:
snapped and stated where meaningful, left out with the margin where
degenerate." `given_search.py` finds two such relations that a step or
the given figure depends on, and neither is declared.

**(a) `isosceles_perpendiculars_sum`: the foot E or F at C.**

- E, the foot of the perpendicular from D on AC, is at C exactly when DC ⟂
  AC. With A = (0, 0), B = (1, 0) and C = (½, ½ tan θ), that is when
  AD/AB = (1 + tan²θ)/2. This lies in the box [0.2, 0.8] for every base
  angle θ from 1° to 37.8°. F at C is the mirror image: AD/AB =
  (1 − tan²θ)/2.
- The statement still describes its figure there: the perpendicular from D
  meets AC at C, and DE + DF = AG holds (note 60 E1). So it is a case of
  the item.
- **Reproduction** (`perps_EC.py`): base 0.5, base angle 30°, turn 0,
  AD/AB = 2/3 gives "solver: AssertionError the given points C and E are at
  one place". AD/AB = 1/3 gives the same for C and F. Every base angle
  tried inside the box (10°, 20°, 25°, 30°, 35°) is refused within 10⁻⁹ of
  the locus. So are 40° and 44°, where the locus lies just past the AD/AB
  range.
- The family has no `one_name` for this place, no snap and no constraint.
  Within the margin (0.6% of box draws come within 1° of E or F at C),
  the given figure is drawn with "AE" when E lies beyond C and with "CA"
  otherwise. That is a co-exact feature the figure cannot show at that
  distance.
- The edge grids and every sweep miss it. It is a curve in a
  three-parameter box, and review 7's search looked only at points that
  steps make.

**(b) `angles_about_point_four_right`: the produced line along a given
line.**

- The method produces the first line through B and takes D on the part
  produced. `rec.sector` then reads where BD falls among the other lines.
  Its options include "on one of them" ("BF").
- When two given lines are opposite, BD lies along a given line, and the
  trace takes the case "on a line". It reads that A, B, F are one straight
  line (`on_ray`, an exact feature) and uses it at once: s4 is "BE stands
  on the straight line AF" (I.13). D is taken and never used again, and s1
  produces a line already drawn (BF).
- **Reproduction** (`aap_line.py`): k = 4, directions 10°, 100°, 190° + d,
  300°, turn 0.
  - At d = 0 and ±10⁻⁶ the case is "on a line" (`rec.sector` "BF"), and
    review 7's dead-step check reports `produce-covered s1`.
  - At d = 10⁻³, 0.1 and 0.5 the case is "between two lines" ("EBF"): the
    trace reads which side of BF the produced line falls on, 10⁻³° away.
  - Nothing snaps: `SNAP` has no entry for the family.
- How often: in 2,000 constrained draws, 129 (6.5%) have the produced line
  within 1° of a given line. With k up to 22 lines this is common, not a
  thin set.
- The stored instance (`cop1888_3b_about`: 10°, 80°, 150°, 230°, 290°) is
  far from the locus.

**What the governing text says.**

- Note 60 E2: two letters at one place, with the statement meaningful, is a
  problem of the item. "The family gives that place one name, recorded
  with the family … Each method meets the case under note 59 D3."
- Note 61 F1: "A step reads only co-exact features off the figure." F2:
  "An exact relation among the given points that holds in a configuration
  is a datum of the problem there. The family states it with the problem."
- Note 61 F4: a figure within the margin of such a relation "is shown and
  sampled on it". Its *What this changes* asks each family to declare the
  relations its box meets.
- §7.16 rule 2: the last result passes ✓ for every problem of the family.

**Fix.**

- `isosceles_perpendiculars_sum`:
  - declare E at C and F at C, each snapped within the margin, with one
    name for the place (`one_name`) and the incidence as a datum;
  - meet the case in the method (with E = C, DE is DC, and the I.26
    triangles and the parallelogram are as before, with C for E);
  - add both curves to the edge grid.
- `angles_about_point_four_right`:
  - declare "two given lines in one straight line" as a snapped, stated
    datum;
  - in that case, do not produce the line: take the stated straight line
    AF directly, which removes the dead produce and D;
  - snap within 1°, so that no "between" reading lies in the band.
- Build the list of declared relations by a construction, not from review
  findings. The decision-boundary search of this review (`case_boundary.py`)
  and the given-relation search (`given_search.py`) enumerate candidates.
  O1 asks which of them must be declared.

### S2. Snapped relations are read off the figure, not stated (note 61 F1–F2)

**Where.** `SNAP` moves E onto a diagonal, a side, a vertex or the centre
(`_snap_bp`, `solve.py:136`), and P onto a side's line (`_snap_rect`). The
givens then hold no fact that records the relation. Only the 45° case adds
one (h4, through the family's `hyp` by case). The recognitions read the
relation from coordinates at `same_place`/`collinear`'s 10⁻⁷:

- `bisect_parallelogram_from_point`, E snapped onto AC (AB 0.4, AD 0.3,
  angle 70°, u 0.3, v 0.302 → v 0.3): the givens are the points, the four
  sides and h1 = pg ABCD. s1 `rec.on_line` [E, A, C, B, D] → "AC". Its
  inputs are points only.
- The same family with E on AB (u 0.4, v 0): s5 `rec.meets` → "at E,
  between A and B", read by `collinear`.
- `rectangle_point_squares` (width 0.4, height 0.3, u 0.003 → 0, v 0.4):
  s1 `rec.on_line` → "DA", with no datum among the givens.
- `isosceles_perpendiculars_sum` at 45°: s1 `rec.foot` [A, B, C] → "at C".
  Its reason says "the angle ACB is given right", but h4 is not among its
  inputs, and the option is decided by `_place_on` on coordinates.
- `angles_about_point_four_right` "on a line" (S1b): `rec.sector` → "BF".
- The options of `rec.meets` still offer "at K" and "at L" for free points
  that F3 keeps off the meeting. Those options can never be the reading.

**What the governing text says.**

- Note 61 F1: an exact relation enters a trace only as a datum or by a step
  that proves it. F2: "The family states it with the problem … A
  recognition may read a stated datum, and a step may use it as a given."
- The step format (`procedure/README.md`): a step's inputs are what it
  reads. Note 52 already gives the pattern for a position the figure
  cannot show: the recognition takes the fact as an input (`arg:0`), and a
  `POSITIONAL_FACTS` value "is accepted from no other input".
- The decision after review 7 says the relation is "a stated datum, with
  case-dependent hypotheses where it adds one". That reads F2 as stating
  only magnitude relations. F2's own examples begin with "a given point on
  a given line".

**Why it matters.** The snap guarantees that the coordinates and the datum
agree, so the readings are true. But the learner's problem, as the givens
present it, does not say that E is on AC. A careful teacher asks "how do
you know E lies on the diagonal?", and the trace has no answer except the
drawing. That is exactly what F1 forbids. The interface built from these
givens (note 56 §4) would also have nothing to state.

**Fix.**

- Give each family's snapped relations a fact form: an incidence (E on
  AC), a coincidence (E at the vertex, already a `one_name`), or a
  magnitude (h4). State the relation that holds among the givens, by case,
  as the 45° case does.
- Make every recognition that reads an exact relation take that fact as an
  input, and refuse it otherwise, in the production itself (as note 52
  does). The 45° `rec.foot` should cite h4.
- Drop "at" options that no case can reach, or read them only from a
  stated datum.

### S3. Points still fall within the margin of each other (note 61 F3, F4)

**(a) Free points.**

- `free_point` (`solve.py:332`) accepts a place when `_apart` holds for
  every drawn point and every point the method will mark.
- `_apart` (`solve.py:320`) asks whether *some drawn point* sees the two
  places at least 1° apart. A drawn point near both sees a tiny gap at a
  large angle. Note 61 F4 measures a gap "by the angle its gap subtends
  from as far away as the figure's shortest given length", so the two
  measures disagree near any drawn point.
- **Reproductions** (`free_search.py`, `free_verify.py`):

| Family | Parameters (turn 0) | Free point and the point it nearly meets | Gap | F4 measure | `_apart` |
|---|---|---|---|---|---|
| `isosceles_equal_to_triangle` | A = (0.525089181, 0.520251092), B = (0.110503422, 0.31425714), C = (0.442099733, 0.071333404) | K and E (where DK meets AF) | 1.25·10⁻⁴ | 0.018° | true (seen from A, 0.0072 away, at 1.00008°) |
| `rectangle_point_squares` | width 0.342214994, height 0.348844442, turn 331.42, u −0.017787798, v −0.999695398 | K and E | 1.06·10⁻⁴ | 0.018° | true |
| `quad_bisectors_angle` | A = (0.561842565, 0.860336518), B = (0.70992525, 0.542918849), C = (0.407745954, 0.048456347), D = (0.122875906, 0.252235724) | L and O | 2.3·10⁻³ | 0.38° | true |
| `isosceles_equal_to_triangle` | A = (0.719819176, 0.607210352), B = (0.712143538, 0.389411748), C = (0.490863076, 0.155857825) | F and E | 2.5·10⁻³ | 0.66° | true |

- Each of these is in the box. The triangles and the quadrilateral have
  every angle over 1° and sides within a ratio of 5, and the triangles are
  scalene with the margin. The rectangle's P is 1.02° from the line AD, so
  it is not snapped. (The same draw is outside the oblong's box, by its
  text's doubled margin, M1.)
- In the first case, s4 reads "the straight line DK meets AF beyond K,
  beyond A". E lies 1.25·10⁻⁴ beyond K. That is the band review 7's S3
  removed, now at the margin's scale.

**(b) Fixed points snapped through another witness.**

- `_snap_bp` measures E's gap from each line. The trace also reads the
  points that E determines, such as X, where EO meets AB. A relation can
  hold within the margin for X while E is outside it.
- **Reproduction** (`bp_XB.py`): AB 0.201437384, AD 0.213651645, angle A
  19.321145008°, turn 0, u 1.357691901, v −0.37514729.
  - E is 1.000° from BD in F4's measure, so it does not snap.
  - X, where EO meets AB, is 2.0·10⁻³ from B, which is 0.57°.
  - s5 reads "the straight line EO meets AB between E and O, between A and
    B". The figure cannot show whether X is short of B or beyond it.
  - The coincidence X = B is the same relation as E on BD (F3: a fixed
    point's coincidence "is an exact relation among the givens"), but the
    snap measures it on E only.

**(c) Points taken.**

- `g.point` is a free choice too, but no rule places it. In
  `no_common_segment` the method takes E on the bisector of the angle DBA,
  at 0.2 from B ("any point E for which BD lies inside the angle EBC").
- **Reproduction**: angle CBD 179°, BD 0.3, turn 0. E is 0.5° from BD and
  0.5° from BA as seen from B. Its gap from the line BD, 0.2·sin 0.5° =
  1.7·10⁻³, is 0.33° against BD.
- Every angle CBD above 178° puts E within the margin of both lines. The
  sweeps pass, but the step "EB stands on the straight line AC" (I.13) is
  made with E within the margin of AC. E could be taken farther from B to
  keep the margin.

**What the governing text says.**

- Note 61 F3: a free point is taken "at least the margin (F4) away from
  every point drawn and every point the method will mark". "A method's
  free choices avoid exact relations": that covers points taken as well as
  `FREE_ON` points.
- F4 gives one measure and says why: "A rule without a resolution leaves
  bands where the figure shows one thing and the data say another."
- Note 56 §1: one rule, one implementation.

**Fix.**

- Measure "apart" in `free_point` by F4's measure: the gap against the
  shortest given segment, the same function the snap uses. Apply the same
  rule to points taken (`g.point`), measuring from points and from lines.
- Snap a relation when *any* point the method reads it through comes
  within the margin. Equivalently, measure the relation on every witness a
  recognition reads (E and X here), and snap if any is within the margin.
- Add a check that reproduces the construction: no two points of a
  finished figure within the margin unless named once on a datum.
  `free_search.py` is a model.

### S4. The snap leaves the box (note 61 F4, `families.json`)

**(a) The rectangle's corner.**

- `families.json` keeps out "P … within the margin of [a corner]", which is
  a disc about each corner.
- `_frame_snap` snaps P onto both side lines whenever it is within the
  margin of each. So it moves onto the corner from a square of half-side
  s·tan 1° (where s = min(width, height)). The square's corners lie up to
  1.41° from the corner, and those draws are refused.
- **Reproduction** (`rect_corner.py`): width 0.4, height 0.4, turn 0,
  u = 1 + 0.99·tan 1°, v = −0.99·tan 1°. P is 1.40° from B, so it is in the
  box by the text, and the run gives "solver: AssertionError the given
  points B and P are at one place". The same holds at 1.27° and for the
  shapes (0.3, 0.5) and (0.6, 0.2), in both families and on every side of
  the corner tried (30 in-box draws, all refused).

**(b) Thin parallelograms.**

- The same crossing rule snaps E onto a vertex or the centre whenever it is
  within the margin of two lines. When the angle A is small, the side AB
  and the diagonal AC are both within the margin of points far from A.
- **Reproduction**: AB = AD = 0.4, angle A 3°, u 0.6, v 0.1. E snaps to A,
  a move of 0.28, which is 35° in F4's measure. With angle 10°, u 0.2 and
  v 0.02, the move is 12.4°.
- The traces are correct for the snapped figure. But the problem posed is
  far from the one drawn, and F4's own measure of "E at A" is 35°.

**What the governing text says.** Note 61 F4: a figure snaps "to an exact
relation it fails by less than the domain's angle margin", and a
degenerate snapped configuration "is outside the item. So the box leaves
out the degenerate set together with its margin". The box and the snap
must leave out the same set.

**Fix.**

- (a) Either state the corner exclusion as the snap's square (both side
  lines within the margin), or snap to the corner only within the margin
  of the corner itself. Then the text, the snap and the refusals agree.
- (b) Snap to a crossing only when the crossing itself is within the
  margin (O2 asks the general rule). Add both to the edge grids.

## Minor

### M1. The margins in `families.json` are measured differently from note 61 F4 and the code

- **Rectangle and parallelogram.** The `snap:` constraints say "the angle at
  the farther corner" (or end). `_snap_rect` and `_snap_bp` measure the gap
  against min(width, height) and min(AB, AD), as F4 says. For width 0.6,
  height 0.2, u −1, v 0.05 (`m1_measures.py`), the gap 0.01 is 0.48°
  from the farther corner, so the text snaps it, and 2.86° by the code, so
  the code does not.
- **The oblong.** "Within 1° of half a right angle" leaves out |atan(h/w) −
  45°| < 1°. F4 measures two unequal lengths "by the difference of the base
  angles of the triangle they make", here 2·|atan(h/w) − 45°|. So the text
  leaves out twice F4's band. For example, a diagonal at 44.3° is 1.4° by
  F4, which is in the box, but out by the text.
- **`parallels_equal_inclinations`.** "The angles CAB and CAP each at least
  1°" measures the collapse "C on the line AB" by the angle at A. F4
  measures a point off a line by its gap against the shortest given
  length: atan(AC·sin CAB / shortest). With AC up to 5·AB these differ by
  a factor of up to 5.

*Governing text:* note 61 F4 (one measure), CLAUDE.md (never two live
versions). *Fix:* state each margin in F4's terms and point to the one
function that computes it.

### M2. F3 is held by the callers only

- `Trace.tool` takes the default place unless `at` is passed, and does not
  test the margin. Three calls of `FREE_ON` constructions do not go
  through `free_point`:
  - `solve.py:407–408`, `midpoints_line_parallel` (K and L, c.I31.line);
  - `solve.py:1006`, `square_on_diagonal` (F, c.I11).
- No in-box draw landed them within the margin: the nearest in the box
  were 3.5° and 26.6° (`free_search.py`). But nothing holds that.
- *Fix:* make `Trace.tool` place every `FREE_ON` point by the one rule, or
  refuse a free point within the margin of the figure.

### M3. A fixed point named once needs no stated datum in the builder or the replay

- `named_once` still accepts any construction whose point lands on a drawn
  point under that point's name. `prodtests7.py`: `c.I10` of A, B named E,
  where E is drawn at the midpoint, is accepted, and `figure_findings`
  reports nothing.
- Note 61 F3 and the new banner in note 60 say a fixed point is named once
  "only on a stated datum". No method now names a point once (0 in 1,360
  draws), so the permission is unused but open.
- *Fix:* accept a construction at a drawn place only when a given fact
  states that coincidence (S2's datum), in the builder and the replay
  alike.

### M4. The vertex case's recognition cannot be answered wrongly

- With E at a vertex, s1 is `rec.on_line` [E, A, C, E, D]. It asks whether
  E lies on the diagonal ED, which is drawn from E itself. The options are
  AC, ED, AC+ED and none.
- "AC+ED" and "AC" cannot hold, and "ED" holds by its letters. The
  feature that settles the case, E being a vertex, is a stated datum (the
  family's one name), and no option names it.
- *Governing text:* §7.16 rule 1 (a decision records the options and the
  feature that settles it); §7.12 item 3.
- *Fix:* make the options of the one recognition "a vertex", "on AC",
  "on BD", "both" and "neither", read from the datum where E is a vertex.

## Open questions

### O1. Which exact relations must a family declare?

**Where.** `given_search.py` finds many exact relations among the givens
inside the boxes that no family declares and no step reads. Examples:

- `isosceles_perpendiculars_sum`: AD = DB (so DE = DF), and the
  equilateral triangle at 60°;
- `two_isosceles_same_base`: AC ⟂ BC, AB = CD, and others;
- `bisect_parallelogram_from_point`: the rhombus (AB = AD) and the
  rectangle (angle A = 90°);
- `square_on_hypotenuse_angles`: AB = AC;
- `no_common_segment`: AC ⟂ BD;
- `rectangle_point_squares`: P on a diagonal.

Read literally, note 61 ("Each family declares the exact relations its box
meets"; F4, "A figure snaps to an exact relation it fails by less than
the … margin") asks for all of them. The families declare only those the
reviews found.

**Why it is open.** Snapping a relation no step reads changes nothing in a
trace, but it changes the sampled distribution (§7.2) and the interface.
Not snapping one that a step does read gives S1. The note does not say
which relations count, so whether a family is complete cannot be checked.

**What would settle it.** An amendment to note 61 that says one of two
things:

- either every exact relation among the givens is declared;
- or only those on which a reading, a construction's place, or the
  drawing of the given figure depends. Then it names a construction that
  enumerates them per family. Boundaries of decisions found by bisection
  (`case_boundary.py`) and refusals on given-relation loci
  (`given_search.py`) are one such construction.

### O2. Two relations each within the margin, whose meeting is not

**Where.** S4(b). E is within the margin of the line AB and of the line AC,
but 35° from their meeting point A.

**Why it is open.** F4 speaks of one relation at a time. It does not say
what the figure snaps to when two relations are each within the margin
and cannot both hold within it. There are three candidates:

- the nearer relation alone;
- both, only if their joint relation is within the margin;
- leaving the configuration out as unreadable.

The code takes both always.

**What would settle it.** A clause in note 61 F4 that chooses among these
by the same reasoning as F4 itself (what a figure at the domain's
resolution can show), and then the rectangle's corner text (S4a) restated
by it.

## Box exclusions under note 60 and note 61 F4

- **Consistent:**
  - the rhombus's right angle (|A − 90°| ≥ 1, F4's angle measure);
  - the scalene triangle (no two angles within 1°, F4's measure for two
    lengths);
  - the 45° snap (|C − 90°| < 1);
  - |AC| ≥ 0.1 in `square_on_diagonal`;
  - the length-ratio rules and the 1° angle margins carried over from
    review 7.
- **Measured otherwise than F4:** the rectangle's and parallelogram's snap
  text, the oblong, and `parallels_equal_inclinations` (M1).
- **The box and the snap disagree:** the rectangle's corner (S4a).
- **Not declared:** E or F at C, and two lines in one straight line (S1).
  O1 covers the relations no step reads.
- **Coincidences of points that steps make** (`coinc_search.py`, rerun):
  - review 7's out-of-box loci recur (collinear triangles in
    `midpoints_line_parallel`; C on AP or AB in
    `parallels_equal_inclinations`);
  - no free point reaches a drawn point exactly any more. But in
    `isosceles_equal_to_triangle` F comes within 7.9·10⁻⁵ of E (0.017°)
    inside the box (S3a). The quadrilateral pairs it found (K near C, O
    near K) are on re-entrant figures, which are outside the box;
  - in `bisect_parallelogram_from_point`, X and Y come within 2·10⁻³ of a
    vertex without a snap (S3b);
  - in `no_common_segment`, the point taken E comes within 0.5° of the
    lines BD and BA (S3c);
  - the other pairs found stay above the margin, or lie outside the box.

## Each trace

"Box" means the stored method passes the step check, the figure check, ✓
and *one name, one place* on this review's sweeps, grids, edge grids and
loci. Every stored step is unchanged since review 7 apart from the
feature text of `rec.meets`. So the teacher verdicts on stored instances
are review 7's, rechecked, and the new verdicts concern generated cases.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | O1 |
| cop1888_3b_about | angles_about_point_four_right | accept the stored instance. **Reject the "on a line" case**: it reads A, B, F as one straight line off the figure and produces a line already drawn. | **no**: the "on a line" locus fails the dead-step check, and within 1° of it the trace reads an unreadable sector | S1, S2 |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | |
| cop1888_3b_common_segment | no_common_segment | accept | yes; but E is taken within the margin of BD and AC when the angle CBD is over 178° | S3, O1 |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes | |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | |
| cop1888_6ii | parallels_equal_inclinations | accept | yes | M1 |
| cop1889_2 | equiangular_is_equilateral | accept | yes | |
| cop1889_3b | sss_equal_in_every_respect | accept | yes | |
| cop1889_5b | perpendicular_shortest | accept, all three methods | yes | |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept, including the generated cases with K and F moved along their lines | yes (2,500 grid, 600 thin, 3,000 constrained); but K is placed within 0.02° of E (S3a) | S3 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes | |
| cop1889_9 | square_midpoint_squares | accept both | yes | |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes | |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes (1,500 grid draws) | M2 |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes | |
| csc1874jan_4 | quad_bisectors_angle | accept. K and L are moved off C, D and O, and the meeting is always O. | yes (200 K-at-C locus, 2,500 grid, 300 constrained); but L comes within 0.38° of O (S3a) | S3 |
| csc1874jan_6 | rectangle_point_squares | accept, and the generated case with P snapped onto AD | **no**: refused 1.27°–1.40° from a corner | S2, S3, S4, M1 |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept | as above | S2, S3, S4, M1 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, both methods | yes (2,500 grid draws) | M2 |
| ont1873b_6 | isosceles_perpendiculars_sum | accept the stored instance (55°), and **accept the 45° case** as generated: I.28 from h2 and h4, then I.29, I.5, I.6, the parallelogram DECF, I.34, and the sum | **no**: refused where E or F falls on C (base angles 1°–37.8°) | S1, S2 |
| ont1873b_7 | bisect_parallelogram_from_point | accept the stored instance and the generated cases (E on a diagonal, on a side, at a vertex, at the centre, off all of them) | yes on 8,748 edge and 2,736 near-locus draws; but the snap moves E up to 35° in thin figures, and X is read within 0.57° of B | S2, S3, S4, M4, O1 |
| ont1874_6 | two_isosceles_same_base | accept | yes | O1 |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept (Cor. 1 masked, I.32 granted) | yes, n = 3–12 | |
| ont1875_6 | parallel_bisects_other_side | accept both | yes (2,500 grid, 600 thin) | |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes | |

## The productions

- **Changed since review 7, and sound as far as tested:**
  - `FREE_ON` and `free_place_ok`. A free point is accepted anywhere on its
    line, on the ray for I.9, and not at the start
    (`test_free_point_on_its_line`).
  - `_tool_point` with a rule, and `Trace.tool(at=)`, which asserts that
    `at` is given only for a `FREE_ON` rule.
  - `_case` with integer keys and "else". The solver's `right_C` and the
    check's `hyp` agree, because the solver snaps the caller's parameters
    in place. `solve.py`'s main loop and the menus' search use the same
    dictionary for both.
  - Marks and points taken are refused at any drawn place, in
    `Trace.step`, `_figure_findings` and `_builder_refusals`.
  - `_builder_refusals`, which runs inside every supposition.
- **Short of note 61:**
  - `_apart` (S3);
  - the recognitions that read exact relations without a datum input (S2);
  - `named_once` with no datum (M3);
  - `Trace.tool` without the margin rule (M2).
- **Ports and faults:** no `ContractError` and no fault arose in the
  reproduction or the sweeps.
- **Base, grants and masks:** unchanged since review 7.

## Order of fixes

1. **S2 first**, because it fixes the form the others need. Give snapped
   relations a fact form among the givens, by case. Then make each
   recognition of an exact relation take the fact as an input, and refuse
   it otherwise.
2. **S1**: declare E or F at C and the two lines in one straight line,
   meet both in the methods, and build the declared list by a
   construction (O1).
3. **S3**: one measure of "apart" (F4's), used by the snap and
   `free_point` alike, and applied to every point a recognition reads.
4. **S4** with **O2**: make the snap and the box leave out the same set.
5. **M1–M4**, then rerun `solve.py`, the edge grids (with E or F at C,
   lines in one straight line, the corner square and thin
   parallelograms), and review again before Split.

## Response (2026-11-26)

| Finding | What was done |
|---|---|
| S1(a) | The foot E or F at C is declared (`one_name` {"C": ["E", "F"]}) and snapped within the margin. At C the trace names the foot C and reads the right angle at C from the stated hypothesis, which `rec.foot` now requires. |
| S1(b) | The produced line along a given line is a stated datum ("on", hypothesis by case). The stated case draws no produced line; otherwise the method produces a line clear of the given ones by note 63 H4. |
| S2 | Note 61 F1–F2: a snapped relation is a parameter ("on") and a given fact `["line", ...]`. `rec.on_line`, `rec.meets`, `rec.foot` and `rec.sector` read an exact relation only from such a datum and refuse a figure that shows one without it. `check.py` admits a given positional fact as an input. Tests: the meeting at a drawn point reads a datum, and refuses without one. |
| S3(a) | One measure of "apart", F4's as fixed by note 63 H3 (asin of gap over scale), used by the snap, `free_point` and the reading check. |
| S3(b) | Note 62 G3: a relation is measured on every point a reading shows it through (`_bp_witness`, the rectangle's foot witness, the perpendiculars' snap). A narrow triangle shows the relation whose gap is its shortest side, which settles which line a witness near a corner counts for. |
| S3(c) | Note 63 H4: a method's free extents (produced lengths, points taken) are free choices kept out of the margin. Midpoints taken and the square's F go through `free_point`; a reading no free choice can avoid is the item's and leaves the configuration out. |
| S4(a) | Note 62 G4: within the margin of two lines, the snap moves to their meeting only if the meeting is within the margin; at the rectangle's corner it leaves the configuration out (`OutsideBox`). |
| S4(b) | Families declare their collapses (`collapse` in families.json); the box leaves out the margin of a declared collapse by F4's measure, and a reading within the margin of one leaves the configuration out. |
| M1 | Margins are measured by F4 as note 63 H3 reads it; the constraint texts are restated. The scale is a length the box bounds (note 63 H5, `scale`). |
| M2 | `Trace.tool` refuses a free point not placed by `free_point`. |
| M3 | `new_place` replaces `named_once`: no step puts a new point at a drawn place. |
| M4 | The vertex case opens without the recognition. |
| O1 | Note 62 G1–G2: a family declares the relations its readings depend on, and the reading check (every reading held to the margin, in `Trace.step` and the replay) finds any it misses. Note 63 settles the measure of three points on one line (H1, H2). |
| O2 | Note 62 G4. |
| Rerun | Sweeps of 500 per family with the reading check: 0 failures in every family. Edge grids iso 15,120, bp 8,748, rect 3,773, ends 1,520: 0 failures. 34 problems, 860 picks; 23 menu tests and 70 procedure tests pass; `check.py` fails only on Split and Anchor. |
