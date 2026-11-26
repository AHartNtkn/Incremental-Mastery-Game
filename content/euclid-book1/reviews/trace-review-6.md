# Trace review 6: Book I worked solutions and productions

2026-11-26. This is the sixth independent review of P step 2 (*Trace*) for
Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.12 items 3, 4 and 7, §7.15 items 10
  and 13, and §7.17;
- note 40, note 43 (the base), notes 51 and 52 (suppositions), note 54
  (choices at inference sites), note 55 (granted results), note 56
  (construction), note 57 (rivals at inference sites), note 58 (the goal
  of the last step) and note 59 (which configurations a box may leave
  out);
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief);
- the decisions "Book I's step builder and menu search after trace review
  4" and "Book I's step builder after trace review 5" (`docs/decisions.md`,
  2026-11-26), and the Response table of review 5.

The domain comes from `DOMAIN.md` and `procedure/domain/families.json`.

Reviewed at commit 03c93be (main):

- `procedure/productions.py`;
- `procedure/tools/solve.py`, `tools/trace.py`, `tools/menus.py`,
  `tools/test_menus.py` and `tools/bank_params.json`;
- `procedure/domain/families.json`;
- the 34 stored problems in `procedure/bank/`, which hold 44 traces
  (1,073 steps, scopes included, and 860 picks).

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review6/`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Every fix in review 5's Response table holds on the cases
review 5 failed, and read as a teacher reads them all 44 traces are correct
proofs of their drawn instances. Two serious findings remain, and both
reach into what Split will read:

1. **Two methods do not meet their own coincidences** (S1). Note 59 D3 says
   a method meets the cases where its construction lands on a drawn point,
   and the box is never cut for them. In `isosceles_equal_to_triangle` and
   `quad_bisectors_angle` the meeting point can fall on an auxiliary point
   the method itself laid off (K or F; K or L). There the solver refuses,
   inside the declared box and at round coordinates: 16 of 2,500 draws on a
   0.05 grid for the first family, and 6 of 6 draws on the loci for the
   second. The family's box sweeps miss these loci because they have no
   area.
2. **Two families draw lines by a case they never recognize** (S2). The
   decision after review 5 says lines are drawn only as far as a meeting
   point needs, *after a recognition of where it lies*. In
   `quad_bisectors_angle` and `bisect_parallelogram_from_point` the solver
   reads the place from coordinates. The steps differ by case (join only,
   or join and produce; one produce or two), but no decision records it and
   the trace's `case` is the same.

Counts: **0 blocking, 2 serious, 4 minor, 1 open question.**

## What was run

- **Checks.**
  - `python3 procedure/check.py content/euclid-book1` fails only on the
    missing `split.json` and `anchors.json`.
  - `python3 -m unittest discover procedure/tests` passes 70 tests.
  - `cd content/euclid-book1/procedure/tools && python test_menus.py`
    passes 15 tests.
- **Reproduction.** On a copy of `procedure/`, `tools/solve.py` (its `main`
  writes the traces, then calls `menus.main()`, which also runs alone as
  `tools/menus.py [ids]`) rewrites all 34 bank files byte for byte
  (`diff -r` reports nothing), in 97 s. That gives 860 picks, none
  incomplete, and no fault.
- **Independent dead-step and place checks** (`sweep5.py`, carried over
  from review 5 and extended). Besides `check.py`'s `steps_ok`,
  `P.figure_findings` and the family's ✓, every draw is checked for:
  - *one name, one place* at 1e-7 (the solver's own test is at 1e-9);
  - a produce whose every use is a mark inside the segment it produces
    from, or which nothing needs;
  - a join of a segment the drawn objects cover, or a join nothing uses and
    `figure_findings` does not need (new);
  - a produce whose used part was already drawn (new).
- **Sweeps.**
  - Every family: 140 box draws (half with whole degrees), 4,760 in all.
    Failures occur only on draws that break a stated constraint (a kite with
    AC < AB, a re-entrant quadrilateral, a gap over 179°). For
    `quad_bisectors_angle` I confirmed this on 3,000 more draws: none
    inside the constraints fails. Two hits of the new produce check are
    false positives: the produced part is shorter than √EPS (about
    3·10⁻⁴), which `P._covered` treats as covered (see M1).
  - The ten constrained families: 300 draws each from samplers that enforce
    the constraints (3,000). None fails.
  - **Round-coordinate grids** (`grid.py`, new): coordinates on a 0.05 grid,
    2,500 draws for each of `isosceles_equal_to_triangle`,
    `midpoints_line_parallel`, `parallel_bisects_other_side`,
    `quad_bisectors_angle` and `quad_sides_exceed_diagonals`, and 1,500
    draws for `square_on_diagonal`. Results: 16 solver refusals in
    `isosceles_equal_to_triangle` (S1), and 2 near-coincidences in
    `quad_bisectors_angle` (M1).
  - **Coincidence loci** (`coinc_quad.py`, `coinc_quad2.py`, new): convex
    quadrilaterals inside the box, built so that one bisector passes
    through the other's construction point. All 6 are refused (S1).
- **Edge grids** (`edge5.py`, as in review 5):
  - `isosceles_perpendiculars_sum`: 11,880 draws. None fails, and none has a
    dead step.
  - `rectangle_point_squares` and the oblong reading: 3,773 draws. None
    fails.
  - `bisect_parallelogram_from_point`: 8,748 draws. 432 fail, all at the
    four vertices, which the box now leaves out. This includes E at the
    centre (u = v = ½), which is traced as "E on a diagonal".
  - The ends of every range in the other 19 families: 1,520 draws. None
    fails.
- **Menus.**
  - Independent oracle (`oracle5.py`, review 5's, unchanged: its own walk,
    goals, palette and backjumping binding search), with the transversal
    enumerator (`sem_patch.py`) where its budget ran out. Results are under
    *The menus*.
  - S3 regained sites: `oldbank/` (the bank at 3440b8e) against the current
    bank, on traces whose steps did not change.
  - Probe `procT/`: the search also refuses a tool's point at any
    accessible point's place. Menus were rerun and compared site by site
    (`cmp_menus.py`).
- **Productions.** Review 5's adversarial inputs (`prodtests5.py`), plus a
  replay of a trace with an extra join and a dead produce inserted
  (`steps_ok`, `figure_findings`).
- **Reading.** Every changed trace was read step by step (`all.txt`, and
  `gen_show.py` for generated cases). These are `cop1889_5b`, `cop1889_7b`,
  `cop1889_9` (the plan site), `csc1874jan_4`, `csc1874jan_6` and the
  oblong reading, `ont1873b_6`, `ont1873b_7` and `ont1875_6`. I also
  generated and read `isosceles_perpendiculars_sum` below 45°,
  `bisect_parallelogram_from_point` with E outside and at the centre, and
  the refused draws of S1. The other traces are step-for-step unchanged
  since review 5; only their menus changed (S3).

## Review 5's findings: status

| Finding | Status | Evidence |
|---|---|---|
| S1 steps a learner does not take | **Fixed in the bank and on review 5's grids**, but see S2 | No stored trace has a dead produce, a covered join, an unused join or an unused inference step (`bankcheck.py`, `unused.py`). On review 5's grids (11,880 + 3,773 + 8,748 + 1,520 draws) and the sweeps, no draw has a dead step. `isosceles_perpendiculars_sum` below 45° now produces BF beyond F (generated at 30°) and joins no BC. `bisect_parallelogram_from_point` produces only toward a side it meets. `Trace.dead_produces` runs in every registered solver. The lines are drawn by `solve.line_through`, which reads the place from coordinates. In two families no recognition stands before it (S2). |
| S2 one name, one place | **Fixed in the builder** (residues M1–M3) | `prodtests5.py`: with M at the midpoint of AB, `t.tool("c.I10", …)`, `g.mark` and `g.point` all raise "N would be at the place of M". `figure_findings` reports coincident givens and results. `bisect_parallelogram_from_point` leaves out the four vertices exactly (but see O1). |
| S3 `c.I11` at an end | **Fixed** | `SHARE["c.I11"]` holds, the tools' `check` calls the held `WANT`, and `test_I11_at_an_end` passes. Against the bank at 3440b8e, exactly 37 sites gain `c.I11`: `cop1888_10b` 9, `cop1889_6b` 9, `ont1873a_6` 7, `cop1888_6ii` 6, `csc1873aug_5b` 2, `csc1874jan_4` 2, `cop1889_3b` 1 and `ont1874_6` 1. These are review 5's 37, and no other menu changed. |
| M1 plan site | **Fixed** | `cop1889_9`: the two traces share s1–s38, and the plan is s39. `cop1889_5b`: the three methods share s1–s3 (R on QC, the angle PQR right), and the plan is s4. Each method uses s3. |
| M2 I.39 port | **Fixed** | I.39 refuses an unrelated second fact ("I.39 takes the triangles' equality twice") and accepts the same fact twice. |
| M3 `ont1873b_6` detour | **Fixed** | 36 steps (was 39). I.28.int names the line HA with the angle AGF (s25–s31). Below 45° it is the same (37 steps). |
| M4 dead `_want_I12` branch | **Fixed** | A foot at A or B is refused with its reason. `test_new_point_at_old_place_refused` now expects the refusal. |
| M5 search and builder refuse alike | **Partly fixed** (M2) | The held `WANT` refuses an input's place, but the builder refuses any drawn place, and the search reads only the held `WANT`. |
| O1 degenerate figures | **Settled by note 59**, and partly applied (O1, M4) | `families.json` restates both exclusions under note 59. The module docstring of `productions.py` still states the old rule, and the sentence in `decisions.md` is annotated, not struck (M4). |

## Blocking

None.

## Serious

### S1. Two methods do not meet their own coincidences (note 59 D3)

**Where.**

- **`isosceles_equal_to_triangle`** (`solve.py:1398–1407`). D bisects BC.
  F is laid off from A by `c.I31.line` at the distance BC in the direction
  B to C. K is laid off from D by `c.I11` at the distance BC on the left of
  B to C. `line_meet(t, D, K, A, F, "E")` then marks E where DK meets AF.
  Unlike `parallel_meet`, nothing chooses the way K or F is laid off, so E
  can fall on either:
  - E at K: A lies at the height BC above BC, on K's side. Here
    `rec.meets` asserts `dist(at, k) > EPS`, which is new in this commit.
    Reproduction: A = (0.7, 0.6), B = (0.2, 0.2), C = (0.6, 0.2). The
    triangle is scalene (0.64, 0.41, 0.40), every angle is over 1°, and
    every side is over 1/5 of the longest.
  - E at F: the foot of A on BC lies at the distance BC from D, towards B
    (F is laid off towards C). Reproduction: A = (0, 0.5), B = (0.2, 0.2), C = (0.6,
    0.2).
  - A third reproduction: A = (0, 0.6), B = (0.15, 0.55), C = (0.1, 0.6).

  Each raises `AssertionError` in `_meets` (`productions.py:1563`).
  On a 0.05 grid, 16 of 2,500 in-box draws fail this way (`grid.py`).
- **`quad_bisectors_angle`** (`solve.py:826–832`). K and L are `c.I9`'s
  points, at half the shorter arm along each bisector. O is where the
  bisectors meet. When the bisector from B passes through K (or the one
  from A through L), O falls on K (or L). `g.mark` then refuses: O is not
  beyond K on the ray AK, and it is at K's place. Six convex quadrilaterals
  built on the two loci (`coinc_quad.py`, `coinc_quad2.py`) are all refused
  ("g.mark does not accept {'pt': 'O', …}"). One example is A = (0.066008,
  0.239558), B = (0.806885, 0.125317), C = (0.525929, 0.575811), D =
  (0.063955, 0.889487), at full precision from the script. Rounded to 6
  places, as printed here, O misses K by 4.2·10⁻⁸ and the trace is
  accepted (M1).
- Neither family's box leaves these configurations out, and none should:
  nothing in the item's figure collapses there. The given triangle and
  quadrilateral are generic, and K, L and F are the method's auxiliary
  points.
- The Response to review 5 reports that every box sweep and edge grid
  passes. That is true, but random draws never reach a locus of zero area,
  and the grids did not include these.

**What the governing text says.**

- Note 59 D3: "When a construction the method makes would land on a point
  already drawn, inside the box, the method meets that case: it recognizes
  it as a case decision and names the point once, or it makes its
  construction so that it does not land there (for example, by laying an
  auxiliary point off on the other side). The box is never cut for it."
- Note 15 §7.16 rule 2: the last result passes ✓ for every problem of the
  family. A family whose solver refuses inside the box has no trace there.
- Note 15 §7.2: the box is the family's distribution, which Translate will
  certify over.

**Fix.**

- **`isosceles_equal_to_triangle`.** Lay K and F off the way `parallel_meet`
  does: compute the meet first. Where it falls on K, give `c.I11` its
  inputs the other way (`[D, C, B]`), so that K is on the other side.
  Where it falls on F, give `c.I31.line` `[A, C, B]`.
- **`quad_bisectors_angle`.** `c.I9`'s point cannot be laid off elsewhere,
  so the case must be met. Recognize, as a decision, whether the bisectors
  meet beyond K, between A and K, or at K (and likewise for L). This is the
  recognition S2 asks for. When they meet at K, name the meeting point K
  and continue with it.
- **Search for such loci.** For every `rec.meets` and `g.mark` in a solver
  whose lines pass through an auxiliary point, add a draw on the locus where
  the meet falls on that point. Extend the edge grids with these draws.
- Rerun `solve.py`. The stored instances (`cop1889_7b`, `csc1874jan_4`) are
  off the loci and need not change.

### S2. Two families draw lines by a case they never recognize

**Where.**

- **`quad_bisectors_angle`** (`solve.py:828–832`). `line_through` joins AK
  and produces it beyond K only when O lies beyond K. Otherwise it only
  joins, and the same holds for BL. No step before it recognizes where O
  lies. In 300 constrained draws the step sequence is join, produce, join,
  produce in 225; join, join, produce in 40; and join, produce, join in 35.
  The trace has no `case`. The stored `csc1874jan_4` (s3–s7) produces both
  bisectors "to meet the other bisector" with no recognition before it.
- **`bisect_parallelogram_from_point`** (`solve.py:1286–1293`). With E
  inside the parallelogram, the trace produces EO beyond O and OE beyond E.
  With E outside, it produces once and marks the second meeting point on
  the segment EO. The only recognitions are `rec.on_line` (on a diagonal;
  on the side AB or CD) and `rec.sector` (which angle at O the line OE
  falls in). Neither separates inside from outside. Over 300 box draws,
  263 have one produce and 37 have two, all under the one case "E off the
  diagonals". Reproduction: u = 0.3, v = 1.5 against the stored u = 0.3,
  v = 0.85 (`gen_show.py`).
- The decision after review 5: "Lines are drawn only as far as a meeting
  point needs, after a recognition of where it lies." `line_meet` holds to
  this (`rec.meets` comes first). These two families call `line_through`
  directly, so the solver's coordinates choose the steps.

**What the governing text says.**

- Note 15 §7.16 rule 1: "A decision records the options and the feature
  of the problem that settles it."
- Rule 10: decisions are fixed with the trace.
- The module docstring of `solve.py`: "Where a point or a line falls
  settles the steps that follow, the learner classifies the figure among
  candidates: a recognition, stored as a `decision` step with its options
  and the deciding feature (`rec.*` productions), and the trace's `case`."
- A route with one produce and a route with two both match "E off the
  diagonals", so conformance (rule 5) and Split cannot tell the learner's
  classification from the drawing.

**Fix.**

- **`quad_bisectors_angle`.** Before drawing, add a recognition of where
  the bisectors meet on each (between A and K, beyond K, or at K, as in
  S1). `rec.meets` with P = A, K = K, C = B, D = L gives the first, and
  its mirror gives the second. Set `t.case` from the recognitions.
- **`bisect_parallelogram_from_point`.** Before drawing, recognize where
  the line meets each side relative to E and O: beyond O, between E and
  O, or beyond E. `rec.meets` on (E, O, A, P2) and (E, O, C, P4) gives
  exactly this. Add that recognition to the `case`.
- Make `line_through` refuse to choose between a join and a produce unless
  a recognition of the same place stands earlier in the trace, so that the
  builder holds the decision (note 56).
- Rerun `solve.py`.

## Minor

### M1. "One place" has two tolerances

**Where.**

- `Trace.step` and `figure_findings` count two points as one place within
  1e-9.
- `_meets` refuses a meet within `EPS` = 1e-7 of an input.
- `P._covered` counts any segment with |xy|² < EPS (|xy| < 3.2·10⁻⁴) as
  drawn, and `Trace.drawn` uses it to refuse joins.
- Reproduction: the quadrilateral of S1, rounded to six places. The solver
  accepts O at 4.2·10⁻⁸ from K, with the step "produce AK beyond K, to
  meet the other bisector". My 1e-7 check reports O and K at one place.

**What the governing text says.** Note 56 §1: one rule, one implementation.
The decision after review 4 forbids two names for one place.

**Fix.** Use one tolerance for "the same place" in `trace.py` and
`productions.py`, with one function used everywhere. In `_covered`,
compare a length, not a squared length, with it.

### M2. The search still counts tool bindings the builder refuses

**Where.**

- The held `WANT` refuses a tool's point at an input's place, and
  `menus.try_rule` reads only that.
- `Trace.step` refuses the point at any drawn place.
- Reproduction: with A = (0, 0), B = (1, 0) and M = (0.5, 0) drawn,
  `P.WANT["c.I10"]([A, B], "N")` returns (0.5, 0), so the search counts
  the binding. `Trace.tool("c.I10", [A, B], "N", …)` raises "N would be at
  the place of M".
- On `procT/`, where the search also refuses the place of any accessible
  point, no stored menu changes (0 sites). The menus are right, but review
  5's Response says the search, the builder and the replay "refuse the same
  bindings", and they do not.

**What the governing text says.** Note 57 R2: a card is on the menu if the
learner can commit it there. Note 56 §1.

**Fix.** Pass the accessible points to the held construction, as the
builder passes `self.coords`, and refuse there. Add a test with a
non-input drawn point.

### M3. The replay does not hold the builder's new refusals

**Where.**

- The builder refuses a join of a line already drawn and, at solver
  registration, a dead produce. `check.py` (`steps_ok`, `figure_findings`)
  reproduces neither. In a copy of `ont1873b_7` with "join AC" a second
  time and "produce AB beyond B" inserted before the last step, `steps_ok`
  reports no error and `figure_findings` reports nothing.
- `Trace.__init__` accepts given points at one place. The solver writes a
  trace for `bisect_parallelogram_from_point` at u = v = 0, which the box
  leaves out, and only the replay's `figure_findings` reports it. The
  exclusion rests on the sampler.

**What the governing text says.** Note 56: a check stays only as a
reproduction of a construction, and a construction refuses bad inputs.

**Fix.**

- Move the covered-join and dead-produce tests into `figure_findings` (or a
  function the replay calls), and have the builder call the same function.
- Refuse coincident given points in `Trace.__init__`.

### M4. The old degeneracy rule is still live in two places

**Where.**

- `productions.py`, module docstring lines 43–44: "A case in which a
  construction would land on a point already drawn is a degenerate figure,
  kept out of the family's box."
- `docs/decisions.md`, the decision after review 4: the same sentence,
  unstruck, followed by an italic note that note 59 narrows it.

Both contradict note 59 D3, which is the rule S1 applies.

**What the governing text says.** `CLAUDE.md`, *Repo conventions*: when a new
rule supersedes old text, strike or banner it with a pointer in the same
commit, and never leave two live versions.

**Fix.** Replace the docstring sentence with a pointer to note 59 D1–D3.
Strike the sentence in `decisions.md` and keep the pointer.

## Open questions

### O1. What does note 59 D1 mean by a point "the item names"?

**Where.** Both of Book I's point-coincidence exclusions rest on reading D1
broadly:

- **`bisect_parallelogram_from_point`** leaves out E at a vertex, because
  "the given point E and the vertex, both named by the item, fall at one
  place". The item ("From a given point E … divide a given parallelogram")
  letters E but not the vertices. At a vertex no line, angle or area of the
  item's figure collapses. The answer is the diagonal through E, and the
  family's own method already traces that case as "E on a diagonal".
  `ont1873b_7` and the edge grid at u = v = ½ show it. The coincidence is
  between two of the family's letters.
- **`isosceles_perpendiculars_sum`** leaves out 44°–46°, because "the foot G
  of the perpendicular from A, which the conclusion names, falls at C".
  The item names "the perpendicular let fall from either extremity of the
  base on the opposite side" but does not letter its foot. At 45° that
  perpendicular is the side AC, and the item's conclusion still holds as
  stated (DE + DF = AC). Note 59 D2 has two clauses that both seem to apply
  here:
  - the parameter is an angle, so the 1° angle margin applies, giving a 2°
    band;
  - the collapse is a point falling on another, so exactly that set is
    left out, giving only 45°.

  The family takes the band.

**Why it is open.**

- Under a narrow reading of D1 (points the item's text letters), neither
  configuration is degenerate. D3 then requires each method to meet it, as
  the parallelogram's method nearly does already.
- Under a broad reading (every point of the figure the statement speaks of,
  lettered or not), both exclusions stand. The 45° case then still needs
  D2 to say which clause governs.
- Note 59 does not say which reading it means. Its *Why* ("the item's words
  no longer describe one figure") fits the rectangle's corner exclusion,
  where PA is no line, better than either of these.

**What would settle it.** An amendment to note 59 that answers two
questions:

1. Does a coincidence count as degenerate when only names collide, that
   is, when two of the figure's points fall at one place but no line,
   angle or area the item names collapses?
2. Which clause of D2 governs when an angle parameter carries a point onto
   another?

Each family's constraint should then cite the clause it uses. If the narrow
reading is chosen, the parallelogram case costs one recognition option
("E is a vertex") and the 45° case one case decision ("G falls at C", with
DECF a parallelogram whose angle at C is right).

## Each trace

"Box" means the stored method passes the step check, the figure check, ✓
and *one name, one place* on the sweeps, grids and loci of this review. For
traces whose steps are unchanged since review 5, the verdict is review 5's,
rechecked against the menus.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | |
| cop1888_3b_about | angles_about_point_four_right | accept | yes | |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | |
| cop1888_3b_common_segment | no_common_segment | accept | yes | |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes | |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | |
| cop1888_6ii | parallels_equal_inclinations | accept | yes | |
| cop1889_2 | equiangular_is_equilateral | accept: I.6's argument four times, I.18/I.19 masked | yes | |
| cop1889_3b | sss_equal_in_every_respect | accept | yes | |
| cop1889_5b | perpendicular_shortest | accept, all three methods. The plan now follows the right angle at Q, which every method uses. | yes | |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept. DK and AF are joined only, since E falls between D and K and between A and F. | **no**: refused where E falls on K or on F (16 of 2,500 grid draws) | S1 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes | |
| cop1889_9 | square_midpoint_squares | accept both. The plan is at s39, after the 38 shared steps. | yes | |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes | |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes (1,500 grid draws) | |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes | |
| csc1874jan_4 | quad_bisectors_angle | accept the proof. The produces of AK and BL have no recognition before them. | **no**: refused where O falls on K or L (6 of 6 draws on the loci) | S1, S2, M1 |
| csc1874jan_6 | rectangle_point_squares | accept. `rec.meets` reads E beyond P and G between P and K, and KP is produced only beyond P. | yes (3,773 edge draws) | |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept, as above | yes | |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, both methods | yes (2,500 grid draws) | |
| ont1873b_6 | isosceles_perpendiculars_sum | accept (36 steps, M3 of review 5 applied). The case below 45° was generated at 30° and read: BF is produced beyond F, and no BC is joined. | yes (11,880 edge draws), with the 44°–46° band left out | O1 |
| ont1873b_7 | bisect_parallelogram_from_point | accept the stored instance | yes off the vertices. The inside/outside case is not recognized. | S2, M3, O1 |
| ont1874_6 | two_isosceles_same_base | accept | yes | |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept (Cor. 1 masked, I.32 granted) | yes, n = 3–12 | |
| ont1875_6 | parallel_bisects_other_side | accept both. `parallel_through_E` joins EK only (F between E and K). `parallel_through_C` joins KC and produces it beyond C, and produces DE beyond E, as `rec.meets` reads. | yes (2,500 grid draws) | |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes | |

## The menus

The oracle (`oracle5.py`, with `sem_patch.py` for the transversal
propositions where its budget ran out) agrees with every stored menu and
goal it decided:

- `ont1873b_7` (21 taught steps: the oracle's budget left I.29.ext open at
  6 sites, and the enumerator decides them in agreement), `ont1875_6`
  (both methods), `cop1889_7b`, `cop1889_5b` (all three methods),
  `csc1874jan_4`, `ont1873b_6` (31 taught steps), `csc1874jan_6_oblong`
  (43 taught steps), `cop1888_10b`,
  `cop1888_6ii`, `ont1873a_6` (both methods), `csc1873aug_5b`, `ont1874_6`
  and `cop1889_3b`: 0 mismatches and no faults.
- `csc1874jan_6` (44 taught steps): the budgeted oracle left I.29.ext (23
  sites) and I.28.int (1 site) open. The enumerator decides every site in
  agreement (0 mismatches, 248 s).
- The 37 `c.I11` sites of review 5 S3 were regained exactly.
- No other site changed.

## The productions

- **Changed since review 5, and sound:**
  - `_I39_40` reads its second input.
  - `_meets` has three places on PK and refuses a meet at K.
  - `_want_I12` refuses a foot at either end.
  - `_held_want` refuses an input's place.
  - `SHARE["c.I11"]` follows I.46.
  - The tools' `check` calls the held `WANT`.
- **Sound as registered** (unchanged, checked again with review 5's
  adversarial inputs): the base gestures, the axioms, I.4–I.48 as listed
  in review 5, the `def.*` and `lem.*` productions, and `c.I1`, `c.I3`,
  `c.I3.on`, `c.I9`, `c.I10`, `c.I11`, `c.I12` and `c.I31.line`.
- **Two places a rule is implemented differently:**
  - the place test (M1, M2);
  - the builder's refusals of covered joins and dead produces, which the
    replay lacks (M3).
- **Ports and faults:** no `ContractError` and no fault arose in the oracle
  runs or the reproduction.
- **Base, grants and masks:** unchanged since review 5, and still as
  recorded there.

## Order of fixes

1. **S1** with **S2**: in `quad_bisectors_angle`, recognize where the
   bisectors meet (the at-K case included) before drawing. In
   `bisect_parallelogram_from_point`, recognize where the line meets each
   side relative to E and O. In `isosceles_equal_to_triangle`, lay K and F
   off away from the meet. Make `line_through` require a recognition.
2. **M1–M3**: use one tolerance for "the same place"; give the search the
   builder's place test; have the replay hold the covered-join and
   dead-produce refusals; refuse coincident givens.
3. **M4**: strike the old degeneracy sentence in `productions.py` and
   `decisions.md`.
4. **O1**: amend note 59 on what "named" means and which D2 clause governs,
   then restate the two families' constraints.
5. Rerun `solve.py`, add the coincidence loci to the edge grids, and review
   again before Split.

## Response (2026-11-26)

| Finding | What was done |
|---|---|
| S1 | `isosceles_equal_to_triangle` lays K and F off the way whose point is not where DK meets AF, as `parallel_meet` does. `quad_bisectors_angle` recognizes where the bisectors meet with `rec.meets`, which now offers "at" either end of each line; where they meet at K or L, that point is the meeting point, named once, and the family's check finds O by its declared place (`_constructed_names`). The review's 16 grid failures and 6 locus draws all pass; `grid.py` gives 0 failures in 2,500 draws for each family. |
| S2 | Both families recognize the meeting before drawing: `quad_bisectors_angle` with `rec.meets` on AK and BL, `bisect_parallelogram_from_point` with `rec.meets` on EO and each side (which also covers E on a side, "at E"; the old side recognition is gone). Each trace's `case` names the recognitions. `line_meet` is the only caller of `line_through` that chooses between a join and a produce after a recognition; `quad_bisectors_angle` and `bisect_parallelogram_from_point` no longer call it directly. |
| M1 | One test, `same_place` (EPS), in the productions, the builder, `figure_findings` and `_covered` (a length, not a squared length). A meeting at an end is read from that end lying on the other line, which holds at small crossing angles. |
| M2 | Settled the other way under note 60: a tool's point at a drawn place is accepted by the builder under that place's name (`named_once`), so the search, the builder and the replay accept the same bindings. Test `test_builder_names_a_drawn_point_once`. |
| M3 | `figure_findings` now reports a join of a drawn line and a dead produce (`dead_produces`, which the builder calls too); `Trace.__init__` refuses given points at one place. Test `test_replay_holds_the_builders_refusals`. |
| M4 | The docstring sentence is replaced by a pointer to notes 59 and 60; the sentence is struck in `decisions.md` (and the review-5 sentence on refusing an input's place). |
| O1 | Research note 60: degenerate only where the statement no longer describes a figure (E1); letters falling together are a case of the item, named once and met by each method (E2); the margin follows the collapse (E3). `bisect_parallelogram_from_point` keeps E at a vertex (`one_name`: the place is E; case "E a vertex"). `isosceles_perpendiculars_sum` drops the 44°–46° band; at 45° the new recognition `rec.foot` sees the foot at C, the perpendicular is AC, the parallel through D meets AC at E (named once), and DE = AE by I.6. |
| Rerun | 34 problems, 44 traces, 860 picks, every menu complete, no faults. 19 menu tests and 70 procedure tests pass; `check.py` fails only on Split and Anchor. Edge grids: iso 15,120 (45° included), bp 8,748 (vertices included), rect 3,773, ends 1,520, all pass; constrained sweeps pass except one draw outside the box (an angle of 0.2°), which fails at the reviewed commit too. |
