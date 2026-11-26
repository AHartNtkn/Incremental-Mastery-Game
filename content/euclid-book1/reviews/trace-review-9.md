# Trace review 9: Book I worked solutions and productions

2026-11-26. This is the ninth independent review of P step 2 (*Trace*) for
Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.12 item 3, and §7.2;
- notes 51 and 52 (suppositions), note 56 (construction), and notes 59–61
  (degenerate figures, one name for one place, co-exact and exact
  features, snapping);
- note 62 (G1–G4: which relations a family declares, witnesses, two
  relations at once) and note 63 (H1–H5: three points on one line, the
  measure asin(gap / scale), free extents, the scale);
- the decisions "Book I: every reading is held to the margin (notes 62,
  63)" and "Book I: trace review 8 applied" (`docs/decisions.md`,
  2026-11-26), and the Response table of review 8;
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief).

The domain comes from `DOMAIN.md` and `procedure/domain/families.json`.

Reviewed at commit a5182b8 (main):

- `procedure/productions.py`;
- `procedure/tools/solve.py`, `tools/trace.py` and `tools/test_menus.py`;
- `procedure/domain/families.json`;
- the 34 stored problems in `procedure/bank/` (44 traces, 860 picks);
- `procedure/check.py` at the repo root.

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review9/`. Script names below are in that folder.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Review 8's Response holds on every case review 8 failed.
The foot at C is declared and its trace is a sound proof. Two given lines
in one straight line are stated, and that trace is sound too. Free points
keep F4's measure, the rectangle's corner text and code now agree, and no
step names a drawn point once. Every sweep and edge grid review 8 ran
passes again. The 44 stored traces are correct proofs of their drawn
instances, and the six that changed are as good as before.

Notes 62 and 63 do not hold together as written, and the code implements
them only where review 8 failed. There are six serious findings:

1. **The parallelogram snap still moves E far from the figure drawn**
   (S1). It moves E to the nearest point of the line in the frame's skewed
   coordinates, not in the figure. In thin parallelograms that is a move
   of up to 45° by F4's measure. In 20,000 box draws, 9.8% of the
   configurations kept move more than 1°, and further than E's own
   distance from the line. Review 8's S4(b) is fixed only where two lines
   cross.
2. **The witness attribution rule has no note, contradicts G3 as written,
   and is applied in one family** (S2). The rule says a narrow triangle
   shows the relation whose gap is its shortest side. Only the
   rectangle's snap applies it. The parallelogram's snap does not, and it
   moves E onto a diagonal from 26° away. The rectangle's snap applies it
   with a different measure (the altitude) and no rule for a tie. At the
   tie the reading check refuses an in-box figure.
3. **H1's fallback brings back the halving note 63 was written to remove**
   (S3). Where no line through two of the three points is drawn, the
   middle point counts. So the parallelogram snaps E from 3° off a
   diagonal. Where a method draws the chord, the margin halves again. The
   rhombus's box text keeps angle A up to 179°, but the method's diagonal
   leaves out everything past 178°.
4. **H5 is applied to the rectangle only** (S4). Every other family takes
   its scale from all its given segments, including lengths the box lets
   shrink to almost nothing. In `isosceles_perpendiculars_sum` at a base
   angle of 5°, the scale is DE. K is then placed 0.435° from the meeting
   point it must avoid, measured against the shortest side the box
   bounds. In `exterior_angles_four_right`, two corners 0.13° apart pass
   every reading.
5. **`no_common_segment` cuts the box for its method's choice** (S5). H4's
   "no free choice is left" is judged against the method's own narrow
   free range. Simson's construction (E at right angles to AC) passes the
   step check, the reading check and ✓ at every angle the cut leaves out.
6. **The incidences the statement gives are still read off coordinates**
   (S6). The S2 fix stated the snapped relations, and one statement
   incidence in `square_secant_exceeds_diagonal`. Thirteen other problems
   have given points on given lines (D on AB, E on AC, B on CD, O on the
   diagonals) with no datum. Productions read those incidences at 10⁻⁷,
   with no input that states them.

Counts: **0 blocking, 6 serious, 6 minor, 3 open questions.**

## What was run

- **Checks, reproduced as the Response states.**
  - `python3 -m pytest -q` passes 23 tests in `content/euclid-book1/procedure/tools/`
    and 70 in `procedure/`.
  - `python3 procedure/check.py content/euclid-book1` fails only on the
    missing `split.json` and `anchors.json`.
  - On a copy of `procedure/` (`proc/`), `tools/solve.py` rewrites all 34
    bank files byte for byte: 860 picks, no fault.
- **Changes since review 8.** In the bank, six files changed:
  - `cop1888_3b_about`: D taken farther, and the sector options are
    between-lines only;
  - `cop1888_3b_reentrant`, `cop1889_6b` and `ont1875_5`: produced points
    taken at least the scale beyond;
  - `csc1873aug_6`: h2 = "DCF" is stated, and `rec.on_line` reads it;
  - `ont1873b_6`: four steps reordered.

  I read each changed trace (`showbank.py`).
- **Review 8's reproductions** (copied scripts):
  - `perps_EC.py`: 84 pass;
  - `aap_line.py`: 8 pass, with the produced line moved to one clear of
    the others;
  - `rect_corner.py`: corner draws are left out (`OutsideBox`), as the
    restated text says;
  - `bp_XB.py` and `s3a.py` (the four free-point cases, the thin
    parallelograms and `no_common_segment`): pass, or are left out by a
    stated rule;
  - `prodtests7.py`: c.I10 at E is now refused;
  - `m1_measures.py`: the oblong text now uses F4's doubled measure.
- **Sweeps.**
  - `sweep5.py` now passes the family to `figure_findings`, so the
    reading check runs at the family's scale: 300 box draws per family.
    Every failure breaks a stated constraint. Each failing triangle has an
    angle under 1°, `perpendicular_shortest` has |QR| < dist/5, and the
    other failures are re-entrant or gap-violating draws.
  - `sweep5c.py`: 300 constrained draws in each of ten families, none
    failing.
  - Edge grids (`edge5.py`) reproduce the Response: perpendiculars
    15,120, parallelogram 8,748, rectangle 3,773 and range ends 1,520, all
    passing.
- **New searches.**
  - `rectcorner9.py`: 17,500 draws on a 25 × 25 grid about each corner of
    four rectangle shapes, in both families.
  - `bp_snapdist.py` and `bp_snapdist2.py`: 20,000 parallelogram box
    draws through `_snap_bp`. They measure how far each snap moves E and
    compare the move with E's own distance from the line it lands on.
  - `bp_half.py`, `bp_attr.py` and `bp_frame.py`: E off a diagonal, at
    set distances along it; `rect_band.py` and `rect_attr.py`: P near a
    rectangle's corner.
  - `scalesurvey.py`, `h5sweep.py`, `iso_scale.py` and `rescale.py`: the
    family scale against the longest given length, with readings replayed
    at a scale H5 allows.
  - `collread.py` and `rhombus_chord.py`: configurations that the box text
    keeps but a method's reading leaves out.
  - `sideh1.py`: `side()` measured by H1, 150 draws in each of 20
    families.
  - `ncs.py` and `ncs_perp.py`: `no_common_segment` in its cut band, with
    the method's E and with Simson's.
  - `about_stated.py` and `gen_show.py`: the stated straight-line case,
    the foot at C, the vertex and the centre.
  - A listing of given points on given lines with no stated datum, over
    the 34 bank files.

## Review 8's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1(a) foot at C | **Fixed** | `one_name` {"C": ["E", "F"]}, with a snap. At C, h2 is the angle ACD right, and `rec.foot` takes h4 at 45°. `perps_EC.py` 84/84. The trace (base angle 30°, AD/AB = 2/3) is a complete proof by I.29, I.26, I.28, I.34 with DC for DE. |
| S1(b) lines in one straight line | **Fixed** | `aap_line.py` 8/8. The stated case (`about_stated.py`) uses I.13 twice on the stated line AF and adds; a teacher accepts it. The snap applies only where no produced line is clear, so the declared set depends on the method (O3). |
| S2 snapped relations stated | **Fixed for snapped relations** in four recognitions. **Not extended** to the incidences the statement itself gives (S6) | `stated()`, `incident()`, `_split_data`. `check.py` admits a given positional fact. |
| S3(a) one measure of "apart" | **Fixed on review 8's cases**. The scale it measures against is wrong outside the rectangle (S4) | `s3a.py`: the four cases pass. `iso_scale.py`: K placed 0.435° from H. |
| S3(b) witnesses | **Fixed for X near B** (`bp_XB.py`). The witness rule overreaches and is not uniform (S1, S2, S3) | `bp_attr.py`, `bp_half.py`. |
| S3(c) points taken | **Not fixed as proposed**: the box is cut instead (S5) | `ncs_perp.py`. |
| S4(a) the rectangle's corner | **Fixed** by restating the text (G4). One seam remains at the attribution tie (S2) | `rect_corner.py`, `rectcorner9.py`. |
| S4(b) thin parallelograms | **Not fixed.** G4 handles two crossing lines; one-line snaps still move E up to 45° (S1) | `bp_snapdist2.py`. |
| M1 margins in F4's measure | **Mostly fixed** (the oblong, `parallels_equal_inclinations`, collapses). The rectangle's text omits the foot witness (M2) | `m1_measures.py`. |
| M2 `Trace.tool` | **Fixed** | An assert refuses a `FREE_ON` point not placed by `free_point`. |
| M3 named once | **Fixed** | `new_place`; `prodtests7.py` refuses all four. |
| M4 vertex case | **Fixed**, though the rule for when a datum settles a recognition is not uniform (M5) | The vertex case opens with the join. |
| O1 which relations to declare | **Settled in principle by note 62 G1–G2**. G2's completeness claim does not hold (O1) | `collread.py`, M4. |
| O2 two relations | **Settled by G4**, and implemented for crossings | `_frame_snap`. |
| Rerun | **Reproduced** | As under *What was run*. |

## Blocking

None.

## Serious

### S1. The parallelogram snap moves E far from the figure drawn (note 61 F4, note 62 G4; review 8 S4(b))

**Where.** `_frame_snap` (`solve.py:134`) moves E onto one line by
`k = (a·u + b·v − c)/(a² + b²)` in the frame's coordinates (u, v), where
E = A + u·AB + v·AD. For the rectangle the frame's axes are at right
angles, so that move is the perpendicular. For the parallelogram the
frame is skewed by the angle A and scaled by AB ≠ AD. The nearest point
in (u, v) can then lie far along the line from the nearest point in the
figure.

**Reproduction** (`bp_frame.py`, `bp_snapdist2.py`):

- AB 0.218737, AD 0.454008, angle A 3.439218°, turn 0, u 0.656962,
  v 1.973132 → u = v = 1.315047, "on" ACE.
  - E is 3.06° from AC by its own gap.
  - The snap moves it 45.2° by F4's measure, along the line, past C.
- 20,000 box draws: 19,104 kept, 3,642 snapped.
  - 1,871 (9.8% of those kept) move E more than 1° and further than its
    own distance from the line they land on.
  - The same draws at angle 70° with AB 0.4, AD 0.3 move by about the gap
    (0.078° for a 0.075° gap). The fault is the skew.

**What the governing text says.**

- Note 61 F4: a figure "snaps to an exact relation it fails by less than
  the domain's angle margin". The move is the failure, so it is within the
  margin.
- Note 62 G4's *Why*: snapping that "moves the figure farther than the
  margin … poses a problem the drawing does not resemble".
- The family's text: "E within the 1° margin of the straight line … is on
  it".

**Fix (general rule).**

- A snap moves the figure to the nearest configuration satisfying the
  relation, measured in the figure by F4's measure, never in a
  parameter chart.
- For a point snapped onto a line, that is the foot of the perpendicular.
  Compute it in the figure and convert it back to the parameters.
- Make the snap refuse (assert) any move larger than the margin. The
  constructor then enforces F4 instead of trusting the chart.
- Add an edge grid of thin parallelograms with unequal sides.

### S2. The witness attribution rule: no note, contrary to G3 as written, and applied in one family (note 62 G3, note 63 H1; CLAUDE.md "How to settle an open question")

**The rule.** The decision "trace review 8 applied" (*Witnesses*) says:
"A narrow triangle of three drawn points shows the relation whose gap is
its shortest side, so a reading counts for a relation only when that
relation's gap is the side that makes it narrow."

- No note states it. Notes 62 and 63 never mention it, and the only other
  place it appears is a code comment in `_snap_rect`.
- G3 as written says the opposite: a relation's failure "is the least of
  note 61 F4's measures over every reading that shows it". H2 restricts
  that only to drawn lines.

**Where it is applied, and where not.**

- `_snap_rect`'s witness applies it, keeping only the ends c with
  |cG| ≥ |PG|.
- `_bp_witness` does not.
- `_snap_iso`, `collapse_gap`, `collapse_reading`, `Trace.step` and
  `reading_findings` do not either.

**Reproductions.**

(a) **Not applied, with a 26° snap** (`bp_attr.py`).

- Parameters: AB 0.562613, AD 0.55176, angle A 173.497519°, turn 0,
  u 1.969547, v 1.522294.
- The diagonal AC is short, so O is 3.3° from A. The triangle E, O, A is
  narrow because OA is short, not because E is near AC.
- `_bp_witness` counts that triangle for "E on AC" at 0.987°.
- E, 26.4° from AC by its own gap, is snapped onto it (u = v = 1.745921)
  and passes every check.
- In 20,000 draws, 1,372 snaps (7.2% of those kept) land E on a line it
  is at least 1° from.

(b) **Applied, but measured by a different gap** (`rect_band.py`).

- In `_snap_rect` the attributed relation is P on the side (gap |PG|). The
  value used is the altitude of the right triangle P, G, end, which is
  |PG|·|Gc|/|Pc|, as low as |PG|/√2.
- Width 0.3, height 0.5, turn 0. P is 1.30 units (of tan 1°·0.3) from B
  along AB, and 1.20° off the line AB by the given lines, which is the
  text's measure. P snaps onto AB ("on" APB). Five units from the corner,
  the same gap does not snap.
- So near a corner the band is up to √2 = 1.41° wide, and the box text
  ("within the 1° margin … from the given straight lines") does not say
  so.

(c) **The tie** (`rectcorner9.py`, `rect_attr.py`).

- Width 0.3, height 0.5, turn 0 or 17. P beyond corner B with
  u = 1 + 1.25·tan 1°, v = −1.25·tan 1°·0.3/0.5, so |GB| = |PG| on both
  side lines.
- Both sides exclude B, nothing snaps, P is 1.77° from B, and it is in the
  box.
- The reading check then refuses: "I.30: reads off a line 0.884° from
  its boundary".
- This is the only failure in 17,500 corner draws. It sits on the
  diagonal through the corner, between 1 and √2 units out.

**Why it matters.** The rule decides which configurations snap, so it
fixes the sampled distribution (§7.2) and the problems learners get. It
is a research rule settled by a decision with no derivation. It conflicts
with G3 and is applied where one review found a failure. That is the
pattern CLAUDE.md's "How to settle an open question" forbids.

**Fix.**

- Write the attribution as a theory note amending G3. Say:
  - which relation a narrow reading shows (the relation whose boundary
    the reading's shortest gap measures);
  - what measure it then takes: that relation's own gap, or H1's
    altitude, one or the other;
  - what happens at a tie (both relations, so G4 applies).
- Implement it once, in the predicate that logs a reading. Make every
  witness, the snaps, `collapse_reading` and the reading check call that
  one function.
- Restate the rectangle's and the parallelogram's texts by it.
- Rerun `bp_snapdist2.py` and `rectcorner9.py`.

### S3. H1's fallback brings back the halving note 63 set out to remove (note 63 *The conflict*, H1, H2; note 59 D1; note 62 G4)

**The theory.**

- Note 63's conflict: with three points bent by δ at the middle one, the
  middle point is off the outer chord by δ/2. "Taking the least of the
  three … halves the domain's margin … which F4 forbids."
- H1 removes the chord only when some line through two of the points is
  drawn. "Where no straight line through two of the three is drawn, all
  three choices count", and then the middle point's δ/2 is the least
  again.
- H1 also lets a drawn chord count. When a method draws the chord, the
  middle point's gap from it counts, and the halving returns.

**Reproductions.**

(a) **No line drawn** (`bp_half.py`).

- Parallelogram AB = AD = 0.4, angle A 80°. E lies along the diagonal AC,
  past O.
- The witness's triangle E, O, A has O in the middle. Its comment says
  "(note 63 H1: no line through two of them need be drawn)".
- E at 0.95·AC snaps onto AC from 1.8° off. At 1.5·AC and 2·AC it snaps
  from 3.0° off.
- By E's own distance, the family text's measure, E is two to three times
  the margin away.

(b) **The method draws the chord** (`rhombus_chord.py`, `collread.py`).

- `rhombus_opposite_angles`, side 0.3, turn 0. The box text keeps angle A
  up to 179°.
- `box_check` keeps angle A of 178.4°, 178.63° and 178.9°: by the given
  sides, B is 1.37° off AD.
- The method joins the diagonal BD. `I.8` then reads A off BD at half the
  bend (0.800°, 0.685° and 0.550°), and `Trace.step` leaves the
  configuration out as "from a collapse".
- So the last degree of the box, and the first degree past 1° at the
  other end (1.73° in `collread.py`), are cut by the method's drawing,
  not by the box text.
- The same mechanism cuts configurations in:
  - `quad_sides_exceed_diagonals` (I.20, 0.706° and 0.942°);
  - `parallels_equal_inclinations` (I.29.int at 0.980°; rec.between at
    0.558°).

  That is 0.5–1% of each box.

**Why it matters.**

- (a) snaps E from up to three times the margin, which F4 and the family
  text forbid.
- (b) makes the box depend on the method's construction, which note 59
  D1 forbids ("a different method would see a different domain"). The box
  text does not state the set either, and G4 requires it to
  ("the box's text states that set").
- `collapse_reading` also does not test H4's condition ("which no free
  choice avoids"). It only checks that the reading's points belong to a
  declared collapse.

**Fix (general rule, needs a note amending H1).**

- Measure three points on one line by the outer chord's choice, the
  middle point excluded. This holds whatever is drawn, so a straight
  angle bent by δ is δ (note 63's own aim).
- Where the chord is drawn, the reading of the middle point against it
  is a reading of the same relation, still δ.
- Then implement it in `_three_gap`, so that the snaps, `collapse_gap`
  and the check all follow.
- Make `collapse_reading` leave a configuration out only after H4's test
  (another admitted free choice) fails. A box text should then state
  every cut by one measure.

### S4. H5 is applied to the rectangle only; elsewhere the scale shrinks with the gap (note 63 H5, note 61 F4, note 59 D1)

**Where.** `figure_scale` takes the shortest given segment unless the
family has `scale`. Only the two rectangle families have it.
`scalesurvey.py` lists the families whose default scale is a given
length well under a fifth of the longest:

| Family | Default scale | Least scale / longest in 120 draws |
|---|---|---|
| `exterior_angles_four_right` | a side of the polygon | 0.0047 |
| `isosceles_perpendiculars_sum` | DE or DF | 0.0166 |
| `bisecting_diagonals_parallelogram` | a side | 0.045 |

The box bounds none of these lengths:

- DE = AD·sin θ shrinks with the base angle.
- A thin parallelogram's sides shrink.
- The polygon's sides have no ratio bound at all, though DOMAIN.md says
  "ratios of lengths are bounded by the length boxes".

**Reproductions.**

- **`isosceles_perpendiculars_sum`** (`iso_scale.py`, `readlog.py`).
  - Base 0.5, base angle 5°, AD/AB 0.5, turn 0. The default scale is DE
    = 0.0218.
  - `free_point` places K 0.0019 from H, the meeting point it must avoid.
    That is 5° against DE, but 0.435° against the shortest side the box
    bounds (CA ≈ 0.25).
  - s5 reads "DK meets AG between D and K" across that gap. This is
    review 8's S3(a) band again, hidden by the scale.
  - In 400 draws with base angles from 1° to 15°, 20 (5%) have a reading
    within the margin at the bounded scale: rec.meets D…K, I.26 on DEA,
    I.13 on DFB.
- **`exterior_angles_four_right`** (`ext_p.json`).
  - n = 4, corners (0.2, 0.2), (0.8, 0.2), (0.8, 0.8), (0.799, 0.801),
    turn 0. Every interior angle is between 1° and 179°, so the
    configuration is in the box.
  - The scale is CD = 0.0014, so C and D, 0.13° apart against AB, pass
    `collapse_gap` and every reading.
  - Against AB, I.13, I.32.sum and fig.ang_sum read at 0.095°–0.135°.
  - `h5sweep.py`: 19 of 197 constrained draws have such readings.
- **`bisecting_diagonals_parallelogram`.** Half diagonals 0.1 and 0.1,
  angle 1.5°: A and B are 0.0026 apart. That is 0.75° against the
  diagonals the box bounds, and the trace reads I.4 on the triangle AOB.
  (O2 asks how H3 meets the angle margin here.)

**What the governing text says.**

- H5: F4's length is taken "over the given lengths that the box keeps
  away from nothing … A family names those lengths where its given figure
  has others".
- H5's *Why*: "a scale that shrinks with the gap measures every gap as
  large."
- Note 60 E1 and F4: two points the item names at one place, or a named
  line of no length, is a collapse that the box leaves out with its
  margin.

**Fix.**

- Make `scale` required of every family, constructed rather than
  declared. Its value is the given lengths whose ratio to the others the
  box bounds within [1/5, 5].
- A family with no such length bounds one. `exterior_angles_four_right`
  bounds its sides, as DOMAIN.md's ratio rule already requires.
- Declare the collapses that the corrected scale reveals: DE or DF of no
  length, a side of the polygon of no length, and A at B in the thin
  parallelogram. Rerun the sweeps.

### S5. `no_common_segment` cuts the box for its method's choice (note 59 D1–D3, note 63 H4)

**Where.** `solve.py:2349`. The method takes E on the bisector of the
angle DBA, with the free text "any point E for which BD lies inside the
angle EBC". Where DBA is under 2°, A and D read within the margin of BE.
The solver then raises `OutsideBox`, and the box text cuts angle CBD from
178° to 179° (H4).

**Reproduction** (`ncs.py`, `ncs_perp.py`).

- angle_deg 178.5 and 179.0, BD 0.3, turn 0: the solver leaves the
  configuration out.
- Take E at 0.2 from B at right angles to AC (Simson's construction for
  this corollary) and change nothing else. The trace is built by the
  step builder.
- `figure_findings`, reading check included, reports nothing, and the
  family's ✓ is true.
- The only reading of the real figure is E against AC (I.13). The
  "inside" reading is made in the supposition's figure, which note 51
  does not read.

**What the governing text says.**

- Note 59 D1: degeneracy "is a property of the item's figure, never of a
  method".
- D3: "The box is never cut for it."
- H4 narrows D3 only where "no free choice is left: there the
  configuration, not the method, makes every placement unreadable".
- At 178.5° a free choice is left. Only the method's own free range
  excludes it.

**Fix.**

- H4 tests every placement the item admits, not the range a method
  writes. A cut under H4 needs a statement that no admitted method's
  choice avoids the reading, so put the test in `free_point`'s search,
  not in a hand-written `OutsideBox`.
- Here: take E at right angles to AC (or anywhere off AC, at the scale),
  drop the cut and its box text, and restate the free text as "any point
  E off AC".

### S6. The incidences the statement gives are read off coordinates (note 61 F1–F2; review 8 S2)

**Where.** Note 61 F2's own first example is "a given point on a given
line". The S2 fix states snapped relations, and `square_secant_exceeds_diagonal`
now states F on DC (h2 = "DCF"). A listing of the 34 bank files finds 13
problems whose given points lie on given lines with no datum:

- D on AB and E on AC in `midpoints_line_parallel` and
  `parallel_bisects_other_side`;
- D on AB, E on AC and F on BC in `isosceles_perpendiculars_sum`;
- B on CD in four angle families, and B on AC in `no_common_segment`;
- E on AB and on CD in `intersecting_lines_four_right`;
- Q and R on BC in `perpendicular_shortest`;
- O on both diagonals in `bisecting_diagonals_parallelogram`;
- E, F, G, H on the sides in `square_midpoint_squares`;
- E on BC and on AF in `square_secant_exceeds_diagonal` itself.

The steps that use these incidences read them through `between`,
`on_ray` and `collinear`, at 10⁻⁷, with no input that states them:

- `fig.same_angle` ("D is on BA, so the angle DBC is the angle ABC");
- `fig.seg_sum`;
- `I.13` without its fifth input;
- `I.15`, `I.16` and `fig.par_on_line`.

The incidences hold. But nothing in the step distinguishes a stated
incidence from a coincidence, and `collinear` logs nothing when it holds.
So the reading check cannot see an exact incidence read without a datum.

**Why it matters.** It is the same question review 8 put: "how do you know
E lies on the diagonal?" Here the answer is in the statement, but the
trace does not cite it. The interface built from the givens (note 56 §4)
has no fact to show, and `I.13`'s docstring still says a positional fact
is "only ever an input as a supposed fact inside a scope" (M1).

**Fix (one rule).**

- Every incidence a family's statement gives is a given positional fact
  (`["line", ...]`).
- Every incidence a step uses is an input: such a datum, the step whose
  construction put the point on the line (a mark's or point's "on", a
  tool's facts), or a proved fact.
- The productions that read an incidence (`incident` for the
  recognitions; the `fig.*`, `I.13`, `I.15` and `I.16` checks) refuse
  without one, as the four recognitions now do.

## Minor

### M1. Texts the new rules supersede carry no banner (CLAUDE.md, "never leave two live versions")

- Note 59 D2 ("A box may leave out only degenerate configurations") and
  D3 ("The box is never cut for it") are narrowed by note 62 G4 and note
  63 H4. Note 59's banner points only to notes 60 and 61.
- Note 52 P2–P3 (a positional fact only as a scope's supposition) is
  extended by the decision that admits a given positional fact. Note 52
  has no banner, and `productions._I13`'s docstring still says "check.py
  admits it only as a scope's supposition".
- Note 61's banner names note 62 but not note 63, which re-reads F3 (by
  H4) and F4 (by H1, H3, H5).

*Fix:* banner each with a pointer in the commit that applies this review.

### M2. The rectangle's box text omits the foot witness (note 61 F4, M1 of review 8)

The text says P is snapped within 1° "by note 61 F4's measure as note 63
reads it (from the given straight lines, against the shorter side)". The
code also measures through the foot G, which the trace draws. That makes
the band up to 1.41° near a corner (S2(b)). The parallelogram's text says
"the 1° margin" while its snap reaches 3° (S3(a)) or 26° (S2(a)).

*Fix:* once S2 and S3 are settled, state each text in the one measure the
code computes, naming every witness.

### M3. `side()` does not measure by H1

`side(p, a, b)` logs p's gap from the line ab alone. `collinear` logs
`_three_gap`, the least over the drawn lines (H1). The two predicates
measure one boundary, three points on one line, in two ways.
`sideh1.py`, with `side` measured by H1, found no draw in 3,000 across 20
families where the difference changes a verdict, so this is minor.

*Fix:* log every reading whose boundary is three points on one line
through `_three_gap`.

### M4. Readings that bypass the logged predicates are invisible to the reading check (note 62 G2)

Several co-exact readings are decided with raw signs at `EPS`:

- `_I32_cor1`'s convexity (`turns > EPS`);
- `_meets`'s "the lines are parallel" (`abs(den) > EPS`), whose boundary,
  parallel lines, decides where the meeting point lies;
- `_on` for circles (`< 1e-6`).

None of them logs a distance, so G2's check cannot find their boundaries.
No current trace reads one near its boundary. In the parallelogram the
sector reading keeps EO away from parallel to a side (`bp_par.py`).

*Fix:* route every co-exact reading through a predicate that logs it, and
test that no production computes a sign of `cross`, `dot` or a
distance itself.

### M5. A recognition settled by a datum is emitted in some cases and not in others (§7.12 item 3, §7.16 rule 1)

- The vertex case of the parallelogram opens with no recognition (review
  8 M4).
- The diagonal and centre cases open with `rec.on_line` reading d1 and d2.
- `square_secant_exceeds_diagonal` opens with `rec.on_line` reading h2,
  whose options are "DC" and "BC".

In every one, the datum alone decides the answer.

*Fix:* one rule. Either the learner locates the case from the data (a
recognition with the datum as input, in all four), or a case the data
settle opens without one.

### M6. Unreachable "at K" and "at L" options remain (review 8 S2, third fix bullet)

`rec.meets` still offers "at K" and "at L" for points `free_point` keeps
off the meeting. `incident` refuses them without a datum, and no datum
can state them. The Response does not mention it.

*Fix:* drop options no configuration of the family can reach, or record
why they stay as rivals (note 57).

## Open questions

### O1. G2's completeness claim

G2 says a band "has positive measure, so a sweep of the box finds every
undeclared boundary as refusals". That does not hold as stated:

- a sweep of N draws misses a band of measure p with probability
  (1 − p)^N;
- the tie seam of S2(c) has measure zero;
- readings outside the logged predicates (M4) never refuse.

The Response's sweeps of 500 per family did not find S1–S4. What would
settle it: an amendment to G2 that says one of two things.

- Either the check is a construction: enumerate each reading's boundary
  in parameter space, which the predicates could export.
- Or the sweep certifies a stated band measure at a stated confidence:
  N per family from p and a risk level.

The amendment should also require that every co-exact reading be logged.

### O2. H3 and the domain's angle margin for arms shorter than the scale

H3 says F4's measure "and the domain's angle margin agree at the margin".
That holds only for a point as far along its arm as the scale. With H5's
bounded scale, an angle whose arms are shorter than the scale is measured
as less than itself. In `bisecting_diagonals_parallelogram` with half
diagonals at 0.1 and the diagonals as the scale, an angle AOB of 1.5° is
0.75°. The box texts' "collapse" clause says F4 replaces the angle
"wherever the two differ". That would cut every such family's box well
beyond its stated angle margin once S4 is fixed. What would settle it: a
clause in note 63 that chooses between these.

- F4 governs. The angle margins are then restated as the collapse
  measure.
- The angle at a vertex is measured as an angle. F4 then applies only to
  gaps that are not angles at a drawn vertex.

The choice should be argued from what a reader at the domain's
resolution can see, as F4 itself is.

### O3. The declared set and the box depend on the method

Several rules make the declared set, the snaps or the box depend on what
a method does:

- G1 declares the relations "a reading depends on", and readings belong
  to methods;
- `_snap_about` snaps only where *this* method has no clear line to
  produce;
- H4 cuts where a method's choices fail (S5);
- `collapse_reading` cuts on a method's readings (S3(b)).

Note 59 D1's *Why* forbids exactly this: "a different method would see a
different domain, and the distribution would depend on the work it is
meant to measure." What would settle it: a note that says whether G1 is
read over every method the item admits (the union, fixed before any trace
is made) or over the stored methods, and how §7.2's distribution stays
method-independent when a second method is added.

## Box exclusions under notes 59–63

- **Consistent with the texts:**
  - the rectangle's corner (G4, restated);
  - two crossing lines in the parallelogram (G4);
  - the isosceles triangle measured on E;
  - the foot at C;
  - the oblong's doubled measure.
- **Wider than the text:**
  - the parallelogram's one-line snaps (S1, S2(a), S3(a));
  - the rectangle's near-corner band (S2(b));
  - the rhombus and other cuts by a method's chord (S3(b)).
- **Fitted to a method:** `no_common_segment` from 178° to 179° (S5).
- **Hidden by the scale:**
  - DE of no length in `isosceles_perpendiculars_sum`;
  - a polygon side of no length in `exterior_angles_four_right`;
  - A at B in a thin `bisecting_diagonals_parallelogram` (S4).

## Each trace

"Box" means the stored method passes the step check, the reading check at
the family's scale, ✓, *one name, one place* and the dead-step checks on
this review's sweeps, grids and searches. The stored traces are review
8's, except the six listed under *What was run*, which I read again.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | |
| cop1888_3b_about | angles_about_point_four_right | accept, both the stored instance (D now farther) and the stated straight-line case (I.13 twice on AF, then add) | yes | O3 |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | S6 |
| cop1888_3b_common_segment | no_common_segment | accept the stored instance | **no**: 178°–179° is cut for the method's E, and Simson's E solves it | S5, S6 |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | S6 |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | S6 |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | S6 |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept (E taken farther) | yes | |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | S6 |
| cop1888_6ii | parallels_equal_inclinations | accept | partly: 0.5% of the box is cut by a method's reading, not the text | S3 |
| cop1889_2 | equiangular_is_equilateral | accept | yes | |
| cop1889_3b | sss_equal_in_every_respect | accept | yes | |
| cop1889_5b | perpendicular_shortest | accept, all three methods | yes | S6 |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods (E, F produced farther) | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept | yes | |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes at the family's scale, but thin figures pass only because a shrinking side is the scale | S4, S6, O2 |
| cop1889_9 | square_midpoint_squares | accept both | yes | S6 |
| csc1873aug_5b | rhombus_opposite_angles | accept | **no**: the method's diagonal cuts angle A over 178° (and near 1.7°), which the text keeps | S3 |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept; the opening recognition now reads the stated h2 | yes | S6, M5 |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes | |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | partly (I.20 cuts, as above) | S3 |
| csc1874jan_4 | quad_bisectors_angle | accept | yes | |
| csc1874jan_6 | rectangle_point_squares | accept | **no**: refused on the corner diagonal at the attribution tie, and snapped from up to 1.41° | S2, M2 |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept | as above | S2, M2 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, both methods | yes | S6 |
| ont1873b_6 | isosceles_perpendiculars_sum | accept the stored instance (reordered), the 45° case and **the foot-at-C case** (base angle 30°, AD/AB 2/3: DC for DE, I.26 on DCA and AHD, then as before) | **no**: at small base angles K is placed within the margin of H at the bounded scale | S4, S6 |
| ont1873b_7 | bisect_parallelogram_from_point | accept the stored instance and the generated cases (off the diagonals, on one, at the centre, at a vertex) | **no**: the snap moves E up to 45°, and snaps it from 26° and from 3° | S1, S2, S3, M5 |
| ont1874_6 | two_isosceles_same_base | accept | yes | |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept (produced points farther) | **no**: two corners within the margin of each other pass, because the scale is the side between them | S4 |
| ont1875_6 | parallel_bisects_other_side | accept both | yes | S6 |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes | |

Every "no" concerns generated configurations of the family. Each stored
instance is a correct proof, and the teacher accepts each.

## The productions

- **Changed since review 8, and sound as far as tested:**
  - the reading log and refusal in `Trace.step`, replayed by
    `reading_findings`, with the drawn lines passed in;
  - `gap_deg` (H3);
  - `incident`, `_split_data` and the four recognitions that read a
    datum;
  - `stated` and the "on" parameter;
  - `new_place`;
  - `Trace.tool`'s assert;
  - `produced_point` (H4);
  - G4 in `_frame_snap`;
  - `box_check` with `collapse_gap`.
- **Short of the notes, or of one rule:**
  - `_frame_snap`'s projection in the frame chart (S1);
  - the attribution in `_snap_rect` only (S2);
  - `_three_gap`'s fallback and drawn chords (S3);
  - `collapse_reading` without H4's test (S3);
  - `figure_scale`'s default (S4);
  - `no_common_segment`'s `OutsideBox` (S5);
  - incidences read with no input (S6);
  - `side()` (M3);
  - unlogged readings (M4).
- **The check.py change** (a given positional fact as an input) is
  recorded in the decision. Its governing note, 52, is not bannered (M1).
- **Ports and faults:** no `ContractError` and no fault arose in the
  reproduction or the sweeps.

## Order of fixes

1. **S2 and S3 first, as one theory note.** Amend G3 and H1. Say which
   relation a narrow reading shows (attribution) and by which gap it is
   measured. Measure three points on one line without the middle point,
   whatever is drawn. Then implement the measure in one function that the
   predicates, the witnesses, the snaps and `collapse_gap` all call.
2. **S1.** Snap in the figure, not the chart, and refuse any move over
   the margin.
3. **S4.** Construct every family's scale from the lengths the box bounds,
   give `exterior_angles_four_right` a length bound, and declare the
   collapses that appear.
4. **S5.** Test H4 over the placements the item admits. Restore
   `no_common_segment`'s box with E at right angles to AC.
5. **S6.** State the statement's incidences as data, and make every
   production that uses an incidence take one as an input.
6. **M1–M6**, then settle **O1–O3**. After that, rerun `solve.py`, the
   sweeps with the reading check at the corrected scale, `bp_snapdist2.py`,
   `rectcorner9.py`, `iso_scale.py`, `collread.py` and the edge grids, and
   review again before Split.

## Response (2026-11-26)

Research note 64 settles S2, S3, S4, S5, O1, O2 and O3 from one requirement:
a relation's measure comes from its own form and points, never from what a
method draws.

| Finding | What was done |
|---|---|
| S1 | Note 64 J4. `_frame_snap` measures each relation by its own form (the point's gap from the line, at the figure's scale) and moves the point to the foot of its perpendicular in the figure. A move larger than the margin is not a snap. `bp_snapdist2.py` (20,000 draws): 2,395 snapped, 0 moved more than 1°. The thin-parallelogram case of `bp_frame.py` is no longer snapped (E is 3.06° off AC). |
| S2 | Note 64 J1–J3. Each relation and each reading is measured by its form (`apart_deg`, `off_line_deg`, `bend_deg`), with nothing drawn. A narrow reading is charged only to the relations it bounds that are themselves within the margin. Where a reading of points the statement fixes is within the margin and no relation it bounds is, the figure cannot be shown and the box leaves it out (J4). The review-8 attribution rule is withdrawn. `bp_attr.py`'s 26° case is now left out by J4, not snapped. `rectcorner9.py`: 17,500 draws, 0 failures. `rect_band.py`: no snap beyond the gap. |
| S3 | Note 64 J1. Three points on one line are measured by the bend at the middle point, read on the shorter arm. The middle point's gap from the chord is never a measure, whatever is drawn. `rhombus_chord.py`: angle A from 178.0° to 179.0° is kept and solved. `bp_half.py`: E 1.8°–3° off AC is no longer snapped; where the points the statement fixes are read within the margin, the configuration is left out by J4. `collapse_reading` is removed. |
| S4 | Note 64 J5. The scale is the shortest given length, never less than a fifth of the longest. `figure_scale` and `scale_of` compute it, and the families' "scale" lists are removed. The given figure is read at that scale: two given points within the margin of one place, or a given point within the margin of a drawn given line it is not on, is left out (`box_check`; DOMAIN.md). In the perpendiculars' family that leaves out 6% of box draws, all at small base angles where the perpendiculars cannot be told apart. |
| S5 | Note 64 J6. `no_common_segment` takes E off AC at right angles, as far from B as the scale and clear of BD and of every drawn point. The cut and its box text are withdrawn, and the free text reads "any point E off the straight line AC". |
| S6 | Note 61 F2. The statement's incidences are a family's hyp "lines" (by case where the figure's case decides them), stated as givens in the order they lie. The trace keeps the straight lines it knows: given, stated, and each construction's. `collinear` refuses three named points on one line that no known line holds, in the trace, the replay and the menus. `test_incidence_needs_a_datum`. |
| M1 | Banners on notes 52, 59, 61, 62 and 63. `_I13` and `line_fact` docstrings restated. |
| M2 | The rectangle's and the parallelogram's snap texts are restated in note 64's measure, naming every reading. The rectangle now snaps to the diagonals too: P on a diagonal makes two of PA, PB, PC, PD one straight line, a relation the given figure is read by (G1). |
| M3 | Note 64 J2. `side` reads a point against a line, so it measures the point's gap; `collinear` reads three points, so it measures the bend. These are two forms, each with one function. |
| M4 | `_I32_cor1` reads each corner's turn with `side`. `_meets` logs the angle between the two lines. A point's place on a circle is a construction's own check, not a reading. |
| M5 | One rule: a recognition opens a case split wherever the learner finds the case from the figure or the data (the diagonal, the centre, the secant's side). Where the statement's own names settle it (the vertex, which has the point's one name), no recognition opens it. Recorded in the decision. |
| M6 | The options are the production's own set of places, the same for every item; "at K" is a wrong answer a learner may give, so it stays as a rival (note 57). |
| O1 | Note 64 J7. A sweep is a test at a stated risk: 500 draws per family miss a band of 1% of the box with probability under 1%. Every co-exact reading goes through a logged predicate (M4), and menus hold rivals to the same checks. |
| O2 | Note 64 J1 and J5. F4 governs: a bend is read on its shorter arm. With the scale never below a fifth of the longest given length, an angle between given lengths at the scale reads as itself. |
| O3 | Note 64 J6. The declared relations and the box are relations among the given points and the points the statement fixes. A method's own reading within the margin is the method's failure, fixed by its free choices, and never cuts the box. `_snap_about` snaps the statement's relation (two given lines in one straight line) whatever the method. |
| Rerun | 34 problems, 860 picks; 26 menu tests and 70 procedure tests pass; `check.py` fails only on Split and Anchor. Box sweeps of 500 per family: every failure breaks a stated constraint (the same draws as review 9's). Constrained sweeps of 500 in ten families: 0 failures. Edge grids iso 15,120, bp 8,748, rect 3,773: 0 failures; ends 1,520: 2, both with a ratio of 8, outside the box. `rectcorner9.py`, `bp_snapdist2.py`, `rhombus_chord.py`, `perps_EC.py`, `aap_line.py`, `s3a.py`: as above. |
