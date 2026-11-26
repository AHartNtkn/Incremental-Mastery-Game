# Trace review 7: Book I worked solutions and productions

2026-11-26. This is the seventh independent review of P step 2 (*Trace*)
for Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.12 items 3, 4 and 7, §7.15 items 10
  and 13, and §7.17;
- note 40, note 43 (the base), notes 51 and 52 (suppositions), note 54
  (choices at inference sites), note 55 (granted results), note 56
  (construction), note 57 (rivals at inference sites), note 58 (the goal
  of the last step), note 59 (which configurations a box may leave out)
  and note 60 (what is degenerate when points fall together, the one name
  a family gives such a place, and which margin applies);
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief);
- the decisions "Book I's step builder and menu search after trace review
  4", "Book I's step builder after trace review 5" and "Book I's step
  builder after trace review 6" (`docs/decisions.md`, 2026-11-26), and the
  Response table of review 6.

The domain comes from `DOMAIN.md` and `procedure/domain/families.json`.

Reviewed at commit 18f07d5 (main):

- `procedure/productions.py`;
- `procedure/tools/solve.py`, `tools/trace.py`, `tools/menus.py`,
  `tools/test_menus.py` and `tools/bank_params.json`;
- `procedure/domain/families.json`;
- the 34 stored problems in `procedure/bank/`, which hold 44 traces
  (1,075 steps, scopes included, and 860 picks).

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review7/`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Every fix in review 6's Response table holds on the cases
review 6 failed, and the 44 stored traces are correct proofs of their drawn
instances. The new mechanisms (`named_once`, the "at" options of
`rec.meets`, `rec.foot`, the family's renaming) work on the loci they were
built for. Three serious findings remain:

1. **A coincidence locus the search missed** (S1). In
   `quad_bisectors_angle`, the point I.9 lays off on the bisector of the
   angle A (K, at half the shorter arm) falls on the vertex C when AC
   bisects the angle A and is half the shorter of AB, AD; likewise L on D.
   The solver refuses there ("c.I9: K would be at the place of C"), inside
   the box and at round coordinates: A = (0.5, 0.75), B = (0.98, 0.61),
   C = (0.5, 0.5), D = (0.02, 0.61). All 200 box draws built on the locus
   are refused.
2. **The new 45° trace reads by sight what the item's hypothesis proves**
   (S2). At a base angle of 45° in `isosceles_perpendiculars_sum`, the
   trace draws a parallel to BC through D, sees that it passes through E,
   and concludes that DE is parallel to BC. The hypothesis that DE is
   perpendicular to AC is never used. A careful teacher asks how the
   learner knows the parallel passes through E.
3. **Refusals in thin bands around every locus** (S3). The place test
   (`same_place`, 1e-7) and the "at" reading of `rec.meets` (`collinear`,
   whose threshold scales with the lengths), and the solvers' own case
   tests, disagree within about 1e-7 to 1e-6 of a locus. There the solver
   refuses, or names a meeting point by a drawn point that the place test
   says is elsewhere. This is reproduced in five families, two of them in
   code new in this commit.

Counts: **0 blocking, 3 serious, 6 minor, 1 open question.**

## What was run

- **Checks.**
  - `python3 procedure/check.py content/euclid-book1` fails only on the
    missing `split.json` and `anchors.json`.
  - `python3 -m unittest discover -s procedure/tests` passes 70 tests.
  - `cd content/euclid-book1/procedure/tools && python test_menus.py`
    passes 19 tests.
- **Reproduction.** On a copy of `procedure/`, `tools/solve.py` rewrites all
  34 bank files byte for byte (`diff -r` reports nothing). That gives 860
  picks, none incomplete, and no fault.
- **Menus.** Matched by step content (rule and result) against the bank at
  03c93be, which review 6 checked with its oracle: every pick in the seven
  changed files (`csc1874jan_4`, `ont1873b_6`, `ont1873b_7`, `cop1889_7b`,
  `csc1874jan_6` and the oblong reading, `ont1875_6`) has the same goal
  and the same menu (`cmp_content.py`: 0 differences). By step id, the
  only changed sites are the 17 in `csc1874jan_4`, `ont1873b_6` and
  `ont1873b_7` whose ids moved (`cmp_menus.py`). The other 27 files are
  unchanged. What did change is the options of the `rec.meets` decisions,
  which now list 21 places, "at" either end included.
- **Review 6's failing cases** (`r6cases.py`, `coinc_quad.py`,
  `coinc_quad2.py`): its three `isosceles_equal_to_triangle` draws, its
  rounded quadrilateral, and 12 + 8 fresh quadrilaterals on the two loci
  where O falls on K or L. All pass. The rounded quadrilateral is now
  traced as "the bisectors meet at K, beyond L".
- **Sweeps** (`sweep5.py`, review 6's checks, kept unchanged: the step
  check, `figure_findings`, the family's ✓, *one name, one place* at
  1e-7, and the dead-step checks).
  - Every family: 140 box draws (half with whole degrees), 4,760 in all.
    The 271 failures all break a stated constraint, as in review 6: a
    re-entrant quadrilateral, a kite with AC < AB, a gap over 179°.
  - The ten constrained families: 300 draws each from samplers that enforce
    the constraints (3,000, `sweep5c.py`). None fails.
  - Round-coordinate grids (`grid.py`): 2,500 draws on a 0.05 grid for each
    of `isosceles_equal_to_triangle`, `midpoints_line_parallel`,
    `parallel_bisects_other_side`, `quad_bisectors_angle` and
    `quad_sides_exceed_diagonals`, and 1,500 for `square_on_diagonal`.
    None fails.
  - Edge grids (`edge5.py`): `isosceles_perpendiculars_sum` 15,120 (45°
    included), `bisect_parallelogram_from_point` 8,748 (vertices
    included), `rectangle_point_squares` and the oblong reading 3,773, and
    the ends of the other ranges 1,520. None fails.
- **Coincidence search** (`coinc_search.py`, new). Each family's solver is
  instrumented to record, for every point a step makes, its distance to
  every other drawn point. 150 constrained box draws find the closest
  pairs, and Nelder–Mead then drives each of the six closest towards zero
  inside the parameter ranges. Any refusal met on the way is logged. Every
  pair that reached zero was then checked against the constraints and
  rebuilt exactly (`kc_locus.py`, `ef_seam.py`, `atK_seam.py`). Results
  are under S1, S3 and *Box exclusions*.
- **Bands near loci** (`near45.py`, `nearloci.py`, `seam2.py`): draws at
  offsets 1e-3 to 1e-11 from each locus, at this commit and at 03c93be
  (`old/`).
- **Productions** (`prodtests7.py`, `sup_replay.py`): marks, points taken
  and tools under a drawn point's name; a duplicate join inside a
  supposition, given to the replay.
- **Reading.** I read every changed stored trace step by step
  (`show.py`): `csc1874jan_4`, `cop1889_7b`, `ont1873b_6`, `ont1873b_7`,
  and the decision steps of `csc1874jan_6`, the oblong reading and
  `ont1875_6`. I also generated and read the new cases (`gen_show.py`):
  the bisectors meeting at K and at L, the foot at C (45°), E at a vertex,
  E on a side and on a side produced, and both ways
  `isosceles_equal_to_triangle` now lays K or F off.

## Review 6's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1 own coincidences | **Fixed on the loci review 6 named**, but see S1 and S3 | `isosceles_equal_to_triangle`: the three draws pass. Where E would fall on K, K is laid off below BC and KD is produced beyond D. Where E would fall on F, F is laid off the other way. 0 failures in 2,500 grid draws. `quad_bisectors_angle`: 20 fresh locus draws pass, traced as "at K" or "at L". The meeting point is that point, and ✓ finds O there (`_constructed_names`). A third locus, I.9's point on a vertex, is unmet (S1). |
| S2 cases never recognized | **Fixed** | `quad_bisectors_angle` recognizes the meeting with `rec.meets` (s3 of `csc1874jan_4`), and its `case` names it. `bisect_parallelogram_from_point` recognizes where EO meets each side (s5 and s9 of `ont1873b_7`), and its case names both. `line_through` is called only from `line_meet` and, after `rec.foot`, from `isosceles_perps`. The builder does not hold this: `line_through` does not ask for a recognition, which review 6's third fix bullet suggested. It holds by the callers only. |
| M1 one place, two tolerances | **Partly fixed** (S3) | `same_place` is used by the builder, the replay, `_covered` and the productions' place tests. But `rec.meets` reads "at" from `collinear`, whose threshold is 1e-7·max(1, \|cd\|·\|ck\|) on a cross product: a distance of up to 1e-7/\|cd\|. `parallel_meet` flips at 1e-6, and `isosceles_equal` at `same_place`. S3 shows the disagreements. |
| M2 search and builder | **Settled as stated** | `menus.try_rule` reads the held construction under the name "Z" and matches by fact kind. The kind does not depend on the name, so a binding the builder takes under a drawn name counts as it should. |
| M3 replay holds the builder's refusals | **Fixed at the top level** (M2) | `figure_findings` reports a join of a drawn line and a dead produce, and `Trace.__init__` refuses given points at one place. Inside a supposition the replay checks no figure (M2). |
| M4 old degeneracy rule | **Fixed in the two places named**; two live texts remain elsewhere (M5) | The docstring sentence is replaced, and `decisions.md` strikes it. |
| O1 degenerate figures | **Settled by note 60** and applied to the two families. One box exclusion is not restated under E3 (M6). The vertex case has no recognition (M3). | `bisect_parallelogram_from_point` keeps E at a vertex (`one_name`), and 8,748 edge draws pass. `isosceles_perpendiculars_sum` keeps 44°–46°, and 15,120 edge draws pass. The 45° trace is S2. |
| Rerun | **Reproduced** | 34 problems, 44 traces, 860 picks, byte-for-byte equal; 19 and 70 tests pass; `check.py` fails only on Split and Anchor. |

## Blocking

None.

## Serious

### S1. In `quad_bisectors_angle`, I.9's point can fall on a vertex (note 59 D3)

**Where.** `solve.py:832–833`, with `_want_I9` (`productions.py:1763`).

- K is laid off on the bisector of the angle DAB at half the shorter of AB
  and AD from A. K falls on C exactly when the diagonal AC bisects the
  angle A and AC is half the shorter of AB, AD. In a convex quadrilateral
  this needs a large angle A: over 120° when AB = AD, and 110° to 170° in
  the locus draws below. Likewise L falls on D.
- The builder then refuses: "c.I9: K would be at the place of C" (or "L
  would be at the place of D").
- **Reproductions** (`kc_locus.py`):
  - K at C: A = (0.5, 0.75), B = (0.98, 0.61), C = (0.5, 0.5), D = (0.02,
    0.61). The quadrilateral is convex, every angle is over 1° (the angle B
    is about 29°), and the sides are within a ratio of 0.985. AB = 0.5 and
    AC = 0.25.
  - L at D: A = (0.98, 0.61), B = (0.5, 0.75), C = (0.02, 0.61), D = (0.5,
    0.5).
  - 200 random convex quadrilaterals inside the box, built on the K-at-C
    locus with AB ≠ AD: all 200 are refused.
- The coincidence search found it at a distance of 1.0·10⁻⁷ (pair (K, C)).
  Review 6's locus search and the Response's sweeps looked only at O
  falling on K or L.

**What the governing text says.**

- Note 59 D3: a method meets its own coincidences; it "recognizes it as a
  case decision and names the point once, or it makes its construction so
  that it does not land there". The box is never cut for it.
- Note 60, *What this changes*: where the point "cannot be laid off
  elsewhere, the step names that point once".
- §7.16 rule 2: the last result passes ✓ for every problem of the family.

**Fix.**

- Either lay the I.9 point off elsewhere (I.9 fixes only the bisector, and
  where its point lies on it is the tool's choice, as `parallel_meet`
  already chooses for I.31). Or name it once: K is C, so AC is the
  bisector, and `rec.meets` then reads where AC meets BL.
- Do the same for L and D, and add both loci to the edge grids.
- Search every remaining tool point for vertex loci the same way
  (`coinc_search.py` found no other in the box).

### S2. The 45° trace of `isosceles_perpendiculars_sum` reads by sight what the hypothesis proves

**Where.** `solve.py:1012`, which calls `parallel_meet` with E at 45°.
Generated at base 0.5, base angle 45°, AD/AB 0.3 (`gen_show.py`):

- s1 `rec.foot`: "the perpendicular from A falls at C".
- s2 `c.I12` named C: the angle ACB is right.
- s3 `c.I31.line`: "through D draw a straight line parallel to BC" (K).
- s4 `rec.meets`: "the straight line DK meets AE between D and K, at E".
- s5 "join DK".
- s6 `fig.par_on_line`: "E is on the parallel through D, so DE is parallel
  to BC".
- s7–s16: I.29 and I.5, then I.6 gives AE = DE. s17–s28: DECF is a
  parallelogram, so CE = DF, and AC = DE + DF.

What is wrong:

- **The proof is about the point where the parallel meets AC, and the
  conclusion is about the foot of the perpendicular from D.** That these
  are one point is read off the drawing at s4. The given hypothesis h2 (the
  angle AED is right), which is what makes them one point, is never used.
  No step has `given:h2` among its inputs. In the generic trace, I.26
  uses it.
- A careful teacher would ask how the learner knows that the parallel
  through D passes through E. In this figure it follows from the item:
  DE and BC are both at right angles to AC, so DE is parallel to BC (I.28).
  The trace never says so.
- **s3 and s5 draw a line already on the figure.** DE is a given segment,
  and DK lies along it. The join DK draws DE again and carries it on past
  E to K, which nothing uses. The builder accepts it because DK is not
  wholly covered, and the replay needs it because the fact from s3 speaks
  of DK.
- The other identifications in the new cases do not carry such content.
  At K or L in `quad_bisectors_angle`, the proof uses only that the
  meeting point lies on both bisectors, which holds by construction. With
  the foot at C, the goal itself speaks of the foot (AG, renamed AC). So
  S2 is a teacher's finding about this trace, and O1 asks for the general
  rule.

**What the governing text says.**

- §7.16 rule 2: would a careful teacher accept it? Rule 1: every step a
  learner takes, and only those (the decision after review 5: no step a
  learner does not take).
- `productions.py`, module docstring: "Facts are never assumed true
  because the drawing makes them look true: equalities come only from
  givens, constructions, definitions and propositions." Here a
  parallelism comes from an incidence that holds only because of h2, and
  the incidence is read, not proved.

**Fix.** At 45°, prove DE ∥ BC from the right angles: AED (h2) and the
angle ACB (s2), which are interior angles on the same side, or exterior
and interior, so I.28 applies. Then draw no parallel. The rest (I.29.ext,
I.5, I.6, the parallelogram DECF, I.34, and the sum) stands as written.
Add a test that every hypothesis of `isosceles_perpendiculars_sum` is
used in each of its cases.

### S3. Refusals in thin bands around the loci: two tests of one place

**Where.** `rec.meets` decides "at P" or "at K" by `collinear` (`_meets`,
`productions.py:1598–1604`). `named_once`, `_mark_check` and the builder
decide one place by `same_place`. The solvers make their case choices by
yet other tests: `same_place(hit, f0)` in `isosceles_equal`;
`dist(hit, k0) < 1e-6` in `parallel_meet`; `same_place(foot, C)` for `Gn`
in `isosceles_perps`. Near a locus these tests give different answers, and
the solver refuses or names wrongly. Reproductions:

| Family | Parameters | What happens | New in this commit? |
|---|---|---|---|
| `isosceles_perpendiculars_sum` | base 0.8, base angle 45.00001°, AD/AB 0.2, turn 0 | G is 2.0·10⁻⁷ from C, so the generic route is taken; H then falls within 1e-7 of E: "g.mark: H would be at the place of E". At base 0.5: "g.mark does not accept …" (AG is read as the drawn AC). In draws at ±10⁻⁴° and ±10⁻⁵° from 45°, 12 and 16 of 36 fail (`near45.py`). | yes |
| `isosceles_equal_to_triangle` | A = (0.35953466945199253, 0.024650646102881438), B = (0.2964722549061941, 0.45140566863927906), C = (0.661848606468749, 0.928526873344772) | The meet is 1.66·10⁻⁷ from F, so F is not laid off the other way. But `rec.meets` reads "beyond D, at F", E becomes F, and the solver's later step about the angle BDE fails: "ax.subst: 0 readings". | yes |
| `quad_bisectors_angle` | the first locus quadrilateral of `coinc_quad.py`, with C turned about B by 10⁻⁶ rad (`atK_seam.py`) | `rec.meets` reads "at K, beyond L", but the meet is 3.1·10⁻⁷ from K and `same_place` says it is another place. The trace names K the meeting point, and ✓ accepts it. | yes |
| `rectangle_point_squares` | width 0.378, height 0.43, turn 0, u = 10⁻⁶, v = −0.46 | `rec.on_line` reads P off AD, then I.13 refuses (it reads E, A, D as collinear). The refused band is u from 6.3·10⁻⁷ to 1.3·10⁻⁶ (`seam2.py`). | no (same at 03c93be) |
| `bisect_parallelogram_from_point` | AB 0.2, AD 0.6, angle 65°, turn 0, u = 0.3, v = 0.300001 (near a diagonal); also u = 0.500001, v = 0.5 (near the centre) and u = 1.000001, v = 10⁻⁶ (near a vertex) | AssertionError in the solver. Out at u = 1.5, the band near a diagonal reaches 10⁻⁵ ("the cut lies along a side"). | no (same at 03c93be) |

Each band has a positive but very small measure. Random draws never meet
them, but the box contains them. Note 60 E3 says that near a point
collapse "the figure is readable, and only the set itself fails", so
these configurations are problems of the item, and §7.16 rule 2 asks for
a trace there.

**What the governing text says.** Note 56 §1 (one rule, one
implementation). The decision after review 6: "one tolerance and one
function for 'the same place'". Note 59 D3 and §7.16 rule 2.

**Fix.**

- Read "at" in `rec.meets` from the meeting point itself:
  `same_place(at, k)`, computed as now. Where that is unstable at small
  crossing angles, widen the place test for both readers together, not
  for one.
- Make every solver choose its case by the same reading. `isosceles_equal`
  and `parallel_meet` should flip exactly when `rec.meets` would say "at".
  `isosceles_perps` should choose `Gn` from the reading that later decides
  H.
- Add the band offsets (10⁻⁵ to 10⁻⁷ around each locus) to the edge grids.
  Fix the two older bands as well, which predate this commit.

## Minor

### M1. Marks and points taken accept a drawn point under its own name

**Where.** `Trace.step` and `_figure_findings` apply `named_once` to every
point result. `_mark_check` refuses only the place of its inputs.
Reproduction (`prodtests7.py`): with A = (0, 0), B = (1, 0),
C = (0.5, −0.5), D = (0.5, 0.5) and E = (0.5, 0) given:

- "mark E where AB meets CD" is accepted;
- "take a point E on AB" (`g.point`) is accepted;
- `figure_findings` reports nothing for either.

Neither step makes a point. The same mark under a new name is refused.

**What the governing text says.** The decision after review 6 accepts
under a drawn name only "a construction whose point lands on a drawn
point". Note 60's last bullet speaks of a construction too. For a meeting
at a drawn point, `rec.meets` "at" is the step. The decision after review
5 adds: no step a learner does not take.

**Fix.** Apply `named_once` to tool results only. Refuse a `g.mark` or
`g.point` whose result is at any drawn place, in the builder and in
`figure_findings` alike.

### M2. The replay checks no figure inside a supposition

**Where.** `check.py` runs `figure_findings` on the top-level steps only,
and `_figure_findings` does not descend into `expansion`. The builder's
sub-trace (`Trace(…, scope=True)`) refuses a join of a drawn line there.
Reproduction (`sup_replay.py`): in `cop1889_2`, insert a copy of the
supposition's join s2 (CD) right after it. `steps_ok` reports no error,
and `figure_findings` reports nothing.

**What the governing text says.** The decision after review 6: "The
replay holds the builder's refusals". Note 56 (a check stays only as a
reproduction of a construction).

**Fix.** Run the figure checks on every expansion, with the supposition's
figure as its givens.

### M3. The vertex case of `bisect_parallelogram_from_point` has no recognition

**Where.** `solve.py:1279–1296`. With E at a vertex the trace is "join the
diagonal EZ", I.34, and state. Its `case` is "E a vertex", but no
`decision` step records it. Every other case of the family begins with
`rec.on_line` ("see whether E lies on a diagonal"). So the learner's first
act differs by a feature of the figure that the trace does not record.

**What the governing text says.** §7.16 rule 1: a decision records the
options and the feature that settles it. §7.12 item 3: emit a recognition
where the learner must locate or classify among display candidates.

**Fix.** Open with the same recognition, with "a vertex" among its options
(or a `rec.on_line` whose options include the vertices), and set `case`
from it.

### M4. The feature of `rec.meets` does not mention "at"

**Where.** `line_meet` (`solve.py:192–193`) writes the feature as
"between P and K, beyond K or beyond P, and whether between C and D or
beyond an end". The options now include "at" either end. Eight stored
traces carry the old wording: `cop1889_7b` s4, `csc1874jan_4` s3,
`csc1874jan_6` and the oblong reading (s3, s8), `ont1873b_6` s4,
`ont1873b_7` s5 and s9, and both methods of `ont1875_6` (s3).

**What the governing text says.** §7.16 rule 1: the decision records the
feature that settles it.

**Fix.** Name "at either end" in the feature, then rerun `solve.py`.

### M5. Two live texts still say the builder refuses a drawn place

**Where.**

- `docs/theory/59-degenerate-figures-resolution.md`, *What this changes*,
  last bullet: "The step builder refuses any new point at a drawn place,
  so a method that reaches one inside a box fails when its trace is made
  (D3)." The banner added in this commit points to note 60 only for D1
  and D2.
- `productions.py`, module docstring: "a construction, a mark or a point
  taken never makes a point where a point already is (the step builder
  refuses it too)". The paragraph's own later sentence ("the step names
  that point once") contradicts it.

**What the governing text says.** `CLAUDE.md`, *Repo conventions*: never
leave two live versions.

**Fix.** Strike the note 59 bullet, with a pointer to note 60. Restate the
docstring sentence to match `named_once`, and M1 if adopted.

### M6. `parallels_equal_inclinations` keeps 1° bands that E3 does not give

**Where.** `families.json`: "the angles CAB and CAP each at least 1°".
The statement names the angles BAP and DCQ, not CAB or CAP. As CAB → 0 the
lines AB and CD fall into one, and as CAP → 0 the lines AP and CQ fall
into one. These are collapses of two lines the statement requires to
differ, so they are sets, not angle collapses. The family already lists
both sets exactly ("C is not on the line AB", "C is not on the line AP").
The solver meets the bands: 0 failures at CAB and CAP of 0.05°, 0.3° and
0.7° on 9 settings each.

**What the governing text says.** Note 60 E3: "The angle margin applies
where the collapse is an angle: an angle the statement requires becoming
nothing or two right angles … Where the collapse is a set of places …
exactly that set is left out". "A configuration that is not degenerate
under E1 is not left out by either clause."

**Fix.** Drop the 1° clause, or restate it under a rule that E3 allows. The
sampler should then leave out exactly the two lines.

## Open questions

### O1. When may a coincidence be read from the figure, and when must it be proved?

**Where.**

- The "at" options of `rec.meets` and `rec.foot`, and a tool named once,
  read an exact coincidence from coordinates. That two points are one, or
  that a point lies on a line not drawn through it, is an exact fact.
- The other readings that recognitions make (between, beyond, inside, on
  which side) are positions a figure shows at a glance and that survive
  small changes of the figure.
- Some coincidences only name a place, and the proof never needs more
  than what the construction gives the point. The meeting point at K is
  one. Others carry a relation the proof needs and the hypotheses could
  prove. E on the parallel at 45° is one (S2).
- The module rule ("facts are never assumed true because the drawing makes
  them look true") and note 60 ("the step names that point once") do not
  say which is which.

**Why it is open.** Under note 60, measure-zero configurations are in the
box, and a learner can drag a figure onto one. There the item's data do
not state the coincidence, so either the learner reads it (as the traces
now do) or the method proves it. A rule stated on single traces (S2) does
not settle the next family.

**What would settle it.** An amendment to note 60 (or a new note) that
says three things:

1. Whether a coincidence inside the box is a datum of the problem (the
   interface states it, for example by snapping and labelling) or an
   observation the learner makes.
2. If it is an observation, whether it may be used only through the
   properties the construction or the meeting gives the point.
3. Where the proof needs the drawn point's own defining hypothesis to hold
   of it, whether the identification must be proved, as in S2.

Each family's identifications should then cite the clause they use.

## Box exclusions under note 60

- **Consistent with E1–E3**: every constraint of the other families. These
  are the 1° angle margins on angles the statement requires (triangle and
  quadrilateral angles, the base angle, the angle A of the parallelogram,
  the halves of angles), the length-ratio rule, and the exact sets: P not a
  corner of the rectangle (PA is no line), width ≠ height (the oblong),
  the rhombus not right-angled (Simson's definition), the given triangle
  scalene (the item says "scalene"), C not on AB or AP, and R not Q.
- **Not consistent**: M6.
- **Coincidence search** (`coinc_search.py`). The pairs that reach zero are
  these:
  - in the box: K at C and L at D in `quad_bisectors_angle` (S1), and the
    loci the methods already meet (E at K or F; O at K or L; G at C; E on
    a side or at a vertex; P on a side's line);
  - outside the box: `isosceles_equal_to_triangle` E at A (an isosceles
    triangle) and E at D (A on BC); `midpoints_line_parallel` (collinear
    A, B, C); `parallels_equal_inclinations` E on Q, P or B (C on AP or
    AB); `quad_bisectors_angle` O at A (a zero angle).
  - `exterior_angles_four_right` comes within 3·10⁻⁶ of a pair only on
    re-entrant figures, which the box leaves out.
  - Thirteen families make no point (their figures are given whole). The
    other pairs stay above 10⁻⁴.

## Each trace

"Box" means the stored method passes the step check, the figure check, ✓
and *one name, one place* on the sweeps, grids, edge grids and loci of this
review. For traces whose steps are unchanged since review 6, the verdict is
review 6's, rechecked against the menus.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | |
| cop1888_3b_about | angles_about_point_four_right | accept | yes | |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | |
| cop1888_3b_common_segment | no_common_segment | accept | yes | M2 (its supposition is not figure-checked by the replay) |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes | |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | |
| cop1888_6ii | parallels_equal_inclinations | accept | yes | M6 |
| cop1889_2 | equiangular_is_equilateral | accept | yes | M2 |
| cop1889_3b | sss_equal_in_every_respect | accept | yes | |
| cop1889_5b | perpendicular_shortest | accept, all three methods | yes | |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept. Both new ways were generated and read. With K laid off below BC, KD is produced beyond D, and I.13 carries the right angle across D. | yes on the loci (2,500 grid draws, review 6's three); **no** in the band near E at F | S3, M4 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes | |
| cop1889_9 | square_midpoint_squares | accept both | yes | |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes | |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes (1,500 grid draws) | |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes | |
| csc1874jan_4 | quad_bisectors_angle | accept. s3 recognizes "beyond K, beyond L" before either bisector is drawn. The at-K and at-L cases were generated and read: they are correct, and the meeting point is named once. | **no**: refused where K falls on C or L on D (200 of 200 locus draws), and wrongly named in the band near O at K | S1, S3, M4 |
| csc1874jan_6 | rectangle_point_squares | accept | yes, except the band near P on a side's line (present at 03c93be too) | S3, M4 |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept | as above | S3, M4 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, both methods | yes (2,500 grid draws) | |
| ont1873b_6 | isosceles_perpendiculars_sum | accept the stored instance (55°). s1 `rec.foot` replaces `rec.ray` and comes before the construction. **Reject the 45° case** as generated. | yes on 15,120 edge draws; **no** in the band at 45° ± 10⁻⁴° | S2, S3, M4 |
| ont1873b_7 | bisect_parallelogram_from_point | accept the stored instance, and the generated cases with E on a side, on a side produced, and at a vertex | yes on 8,748 edge draws; **no** in the bands near a diagonal, the centre and a vertex (present at 03c93be too) | S3, M3, M4 |
| ont1874_6 | two_isosceles_same_base | accept | yes | |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept (Cor. 1 masked, I.32 granted) | yes, n = 3–12 | |
| ont1875_6 | parallel_bisects_other_side | accept both | yes (2,500 grid draws) | M4 |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes | |

## The productions

- **Changed since review 6, and sound as far as tested:**
  - `same_place`, `place_of` and `named_once`;
  - `_place_on` and `meets_options`. The options leave out "at" both ends,
    since two drawn points are never one place.
  - `rec.foot` (`_foot_place`), which refuses a point on the line;
  - `_want_I12`, which names the foot at either end and states the right
    angle with the other end;
  - `_tool_point`;
  - `dead_produces`, shared by the builder and the replay;
  - `_constructed_names`, `_given_names` and `_renamed`. On every generated
    case the check reads the goal with the trace's names: AKB at K, AC at
    45°, the parallelogram with E for the vertex. A family point that no
    step makes and that no single drawn point occupies is refused (None).
- **Implemented differently in two places:**
  - "at" in `rec.meets` against `same_place` (S3);
  - `named_once` applied beyond constructions (M1).
- **Ports and faults:** no `ContractError` and no fault arose in the
  reproduction or the sweeps.
- **Base, grants and masks:** unchanged since review 6.

## Order of fixes

1. **S1**: let `quad_bisectors_angle` meet K at C and L at D, and add both
   loci to the edge grids.
2. **S3**: read "at" and every solver's case choice by `same_place` on the
   meeting point, and add band offsets around each locus to the edge
   grids. This settles the two older bands too.
3. **S2**: prove DE ∥ BC at 45° by I.28 from h2 and the right angle at C,
   and test that every hypothesis is used.
4. **M1–M6**, then **O1** (an amendment to note 60 on reading against
   proving a coincidence).
5. Rerun `solve.py` and review again before Split.

## Response (2026-11-26)

| Finding | What was done |
|---|---|
| S1 | Research note 61 F3: a construction whose point only names its line takes that point where the method chooses on the line. `c.I9`, `c.I11` and `c.I31.line` accept any place on their line (`FREE_ON`); `free_point` takes the default place unless it is within the margin of a drawn point or a point the method will mark, and then the first clear place along the line. `quad_bisectors_angle` takes K and L away from C, D and O, so no meeting at K or L remains. `kc_locus.py`: 0 of 200 refused; `coinc_quad*.py`, `grid.py`: 0 failures. |
| S2 | Note 61 F1–F2: an exact relation is a datum or proved, never read. At 45° (snapped, F4) the angle ACB is a stated hypothesis (`hyp` by case); the trace proves DE ∥ BC by I.28 from h2 and that datum, and draws no parallel. Test `test_every_hypothesis_used_with_the_right_angle` (all hypotheses used at 30°, 45° and 60°). |
| S3 | Note 61 F4: each family snaps to the exact relations among its givens within the angle margin (gaps measured against the shortest given length), so no configuration lies in a band between a relation and its margin. The perpendiculars' family snaps to 45°, the parallelogram's E to sides, diagonals, vertices and the centre, the rectangle's P to the lines of the sides. Method coincidences are avoided by F3. `near45.py`, `ef_seam.py`, `atK_seam.py`, `seam2.py`, `nearloci.py`: no failures. `rec.meets` reads "at" from the end lying on the other line, which agrees with `same_place` wherever the margin separates the cases. |
| M1 | Only a construction names a drawn point once; `g.mark` and `g.point` are refused at any drawn place, in the builder and `figure_findings`. `prodtests7.py` confirms; test `test_mark_never_names_a_drawn_point`. |
| M2 | `figure_findings` replays the builder's refusals inside every supposition (`_builder_refusals`); `sup_replay.py` now reports the duplicate join. |
| M3 | The vertex case opens with the same `rec.on_line` as the other cases ("E is a vertex, so on the diagonal through it"); case "E on a diagonal (a vertex)". |
| M4 | The feature of `rec.meets` names "at either" end; the eight traces were regenerated. |
| M5 | The note 59 bullet is struck with a pointer to notes 60 and 61; the `productions.py` docstring is restated. |
| M6 | Note 61 F4 replaces note 60 E3's exact-set clause: a degenerate set is left out with its margin, so the 1° bands on CAB and CAP stand, now citing F4. The other exact-set exclusions are restated the same way (the rectangle's corner, the oblong's square, the rhombus's right angle, the scalene triangle). |
| O1 | Research note 61 (Manders's exact and co-exact features): F1 a step reads only co-exact features; F2 exact relations among the givens are stated data; F3 a method's free choices avoid exact relations, and a fixed point is named once only on a datum; F4 the figure snaps within the angle margin. |
| Also | The coincidence search drove `square_on_diagonal` to |AC| ≈ 10⁻⁴, where fixed tolerances fail; scale is free (DOMAIN.md), so the box takes |AC| ≥ 0.1. |
| Rerun | 34 problems, 44 traces, 860 picks, every menu complete, no faults; 23 menu tests and 70 procedure tests pass; `check.py` fails only on Split and Anchor. Edge grids iso 15,120 (44.5°–45.5° included), bp 8,748, rect 3,773, ends 1,520; constrained sweeps; `grid.py`; all pass. |
