# Trace review 4: Book I worked solutions and productions

2026-11-26. This is the fourth independent review of P step 2 (*Trace*) for
Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.12 items 3, 4 and 7, §7.15 items 10
  and 13, and §7.17;
- note 40, note 43 (the base), notes 51 and 52 (suppositions), note 54
  (choices at inference sites), note 55 (granted results), note 56
  (construction) and note 57 (rivals at inference sites);
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief).

The domain comes from `DOMAIN.md`, `procedure/domain/families.json`,
`items.csv`, `forms.json` and `domain/search/*.tsv`.

Reviewed at commit 88599c0 (main):

- `procedure/productions.py`;
- `procedure/tools/solve.py`, `tools/trace.py`, `tools/menus.py`,
  `tools/test_menus.py` and `tools/bank_params.json`;
- the 34 stored problems in `procedure/bank/`, which hold 43 traces.

The repo was not changed. All scratch work is in
`/tmp/claude-0/scratch/review4/`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** Read as a teacher reads them, all 43 stored traces are
correct and complete for their drawn instances. The menu search now does
what note 57 asks of it: an independent brute-force search over every
binding agrees with every stored menu I tested. Most findings of review 3
are fixed (table below). One thing blocks:

1. **`isosceles_perpendiculars_sum` still fails on part of its box** (B1).
   At a base angle of 45°, 368 of 1,080 draws fail the figure check. The
   draws vary the turn, the base and AD. The foot G is a second point at
   C's place, and rounding decides whether the line GB counts as drawn.
   The response to review 3 B2 tested 45° at one turn only. The box ends
   1° and 89° also fail on 48 of 2,160 draws, and at 89° the box breaks
   DOMAIN.md's ratio rule.

Several serious findings must also be fixed before Split, because each one
changes the stored menus or the set of admitted methods:

- productions that accept a repeated point and then state a false fact
  (S1);
- 90 menu sites whose rival exists only through such a degenerate binding
  (S2);
- I.35/I.36 and I.39/I.40, which each accept the other's hypothesis (S3);
- a shorter admitted route in `equiangular_is_equilateral` (S4);
- an admitted method that is still not stored (S5);
- four redundant recognitions (S6).

Counts: **1 blocking, 6 serious, 5 minor, 2 open questions.**

## What was run

- `python3 procedure/check.py content/euclid-book1` fails only on the
  missing `split.json` and `anchors.json`.
  `python3 -m unittest discover procedure/tests` passes all 70 tests, and
  `tools/test_menus.py` passes all 5.
- **Reproduction.** Run on a copy of `procedure/`, `solve.py` (traces and
  menus) and `menus.py` alone each rewrite all 34 bank files byte for
  byte. That gives 715 picks, none of them incomplete.
- **Sweep** (`sweep.py`, `sweep2.py`). Each family got 60 draws from its
  declared box. Each draw ran `solve.SOLVERS[family]`, then
  `procedure/check.py`'s own `steps_ok`, then `P.figure_findings`, then
  the family's ✓. Every failure was either outside the stated
  constraints, or is B1. Six families have constraints that a box draw
  rarely meets (convexity, ordered angles about a point, the kite's
  ratio, `|hC − hD| ≥ AB/5`). For those, a sampler that enforces the
  constraints drew 150 more each, and all 900 pass.
- **Edge draws** (`edge_bp.py`, `edge_rect.py`, `edge_iso.py`,
  `edge_ends.py`):
  - `bisect_parallelogram_from_point`: u, v ∈ {−1, −½, 0, ¼, ½, ¾, 1,
    1½, 2}, crossed with six angles, six turns and three side ratios
    (8,748 draws). This covers E on both diagonals, at the centre, at the
    vertices and on the sides. All pass.
  - `rectangle_point_squares` and the oblong reading: P on every side's
    line, at the centre and in the outer regions, at six turns and four
    shapes (3,234 draws). All pass.
  - `isosceles_perpendiculars_sum`: base angles 1°, 44°, 44.9°, 45°,
    45.1°, 46° and 89°, crossed with 120 turns, 3 bases and 3 positions
    of D (7,560 draws). 416 fail (B1).
  - `angles_about_point_four_right` with the produced line falling on
    another line: 64 draws for k from 3 to 22. All pass.
  - The ends of every range in the other 21 families: 80 draws each. The
    only failures broke a stated constraint.
- **Menus.**
  - Oracle (`oracle.py`). For 9 problems (`ont1874_7`, `cop1888_10b`,
    `cop1889_5b`, `csc1873aug_6`, `ont1873a_6`,
    `cop1888_3b_common_segment`, `ont1875_7`, `cop1889_2`, `ont1874_6`),
    I enumerated every binding of every palette card at every site,
    without the lazy search, up to 150,000 tuples per signature. Every
    stored menu equals the oracle's: no rival is missing and none is
    extra. The lazy search is exact relative to the productions.
  - Productions patched on scratch copies (`proc3/`, `proc4/`) to refuse
    a repeated point and to separate I.35 from I.36 and I.40 from I.39.
    Menus rerun and compared (S2, S3).
  - Menus checked by hand at `cop1888_10b` s1–s9.
- **Productions.** Adversarial inputs were run in `prodtests*.py`.
- **Obligations** (`oblig.py`). Every palette card was tried on the
  givens alone. There are two hits, the same as review 3: I.13 in
  `supplemental_angles_two_right` (granted, note 55 G1), and I.8 in
  `sss_equal_in_every_respect` (one fact of a larger goal).
- Every trace was read step by step (`show.py`, dumps `all.txt` and
  `nopick.txt`).

## Review 3's findings: status

| Finding | Status | Evidence |
|---|---|---|
| B1 menus | **Fixed** in the search (but see S2, S3, M2 and O1) | `DECL` ports and kinds exist and are held at run time. Listed results are searched, and uses are keyed by scope. Fail-closed through `Unsearchable` and a missing `ports`. The oracle agrees with the stored menus on 9 problems. |
| B2 `bisect_parallelogram_from_point` | **Fixed** | 8,748 edge draws pass. |
| B2 `isosceles_perpendiculars_sum` at 45° | **Not fixed** | 368 of 1,080 draws at 45° fail, depending on the turn (B1). |
| S1 `c.I31.line` | **Fixed** | `_want_I31_line` asserts that P is off AB. |
| S2 self-pairing | **Fixed** | I.26 is masked, and `with_triangles` and `_I26` refuse a triangle paired with itself. But see S4: I.18 opens another short route. |
| S3 redundant recognitions | **Partly fixed** | Four remain (S6). |
| M1 produce | **Fixed** | `_produce` requires the drawn segment, and `Trace.produce` joins first. |
| M2 reasons | **Mostly fixed** | One residue (M5). |
| M3 free picks | **Fixed** | `free` on the produced line, the fan's first diagonal and the side of AC. |
| M4 rectangle | **Fixed** | No `rect` kind and no `def.rectangle`. |
| M5 ratio boxes | **Fixed for the two named** | `isosceles_perpendiculars_sum` breaks the same rule at 89° (B1). |
| M6 triangles in `figure_findings` | **Fixed** | `productions.py` reads `triangles=` inputs. |
| M7 `perpendicular_shortest` | **Fixed** | `rec.ray` on R's side, with `case` recorded. |
| O1 role of rivals | **Settled** by note 57 | Applied. Recognitions (`rec.*`) are excluded because their results are case labels, not statements (R1). |
| O2 self-pairing in editions | **Settled** | `search/self_pairing.tsv`: 39 editions, no hit. |
| O3 methods | **Mostly settled** | Five methods stored, and two refusals argued soundly (below). `square_midpoint_squares` by EFGH is admitted but not stored (S5). |

On the two refusals in the O3 response, both arguments hold:

- `two_isosceles_same_base` by bisecting AB needs two straight lines at
  right angles to AB at one point and on one side to coincide. Book I
  assumes this and never states it, and no production states it.
- `parallel_bisects_other_side` by I.38–I.40 needs the converse of I.38,
  which Book I does not have.

## Blocking

### B1. `isosceles_perpendiculars_sum` fails on part of its declared box

**Where.**

- **45°.** `solve.py:933–992` (`isosceles_perps`).
  - `c.I12` makes a new point G at the foot even when the foot is C:
    `_tool_point` refuses only an existing *name*, not an existing place.
  - The trace then recognizes "G falls at C" (`rec.ray` → "at") and goes
    on with G and C as two names for one point. s7 "join AG" redraws the
    given AC.
  - Whether the line GB lies within the drawn BC then depends on the last
    digit of G's rounded coordinates. 368 of 1,080 draws at 45° fail
    `figure_findings`:
    - "step s10 (I.29.ext) uses s1, which speaks of the straight line GB,
      which is not drawn" (320);
    - "... GF, which is not drawn" (48).
  - Example: base 0.403, AD/AB 0.347, turn 143°. At turn 0, which is the
    case the response tested, the draw passes.
- **The ends of the box.**
  - At 1°, 24 of 1,080 draws fail: `trace.py`'s numeric guard rejects a
    true step, for example "step s16 (ax.trans) states …, false in the
    figure".
  - At 89°, 24 of 1,080 draws fail the same way.
  - At 89°, CA/AB = 1/(2 cos 89°) ≈ 28.6. DOMAIN.md bounds ratios of
    lengths to [1/5, 5], and the family's constraints name only
    AD/AB.
- The 'at' recognition also leaves every later step the same as 'same'.
  Its only effect is a second name for C.

**What the governing text says.**

- §7.16 rules 1 and 2: each bank problem stores a trace whose every step
  passes the check.
- The declared box is what Translate certifies (`procedure/README.md`,
  `support` `certified`).
- DOMAIN.md: "ratios of lengths are bounded by the length boxes".
- Review 1 B3 and review 3 B2: a method that covers only part of its box
  blocks.

**Fix.**

1. At 45°, either:
   - write the case with C as the foot: recognize the right angle at C
     (I.32 with I.5, or `c.I12` refusing a foot on an existing point and
     the trace naming C), so that no point has two names; or
   - exclude 45° in the constraints with its reason and record it as
     `restricted`.

   Make every tool (`_tool_point`) refuse a new point at the place of an
   existing one, so that no other family can reach this state.
2. Bound `base_angle_deg` so that CA/AB ≤ 5 (about 84°), with the
   ratio rule as the reason.
3. Make the 1° end pass: scale the guard's tolerance as `numeric` already
   does for short lines. Otherwise raise the floor and record it.
4. Rerun the edge grid at every turn, not at turn 0, and do the same for
   every measure-zero case a family's constraints name.

## Serious

### S1. The transversal propositions accept a repeated point and then state a false fact

**Where.**

- `productions.py:1006` `_alt_config` (I.27, I.29.alt), `_I29_int`,
  `_I28_int`, `_I29_ext` and `_I28_ext`. Each checks
  `collinear(c, d, f)` and `collinear(a, b, e)`, and neither check
  requires c ≠ d or a ≠ b. With a point given twice, the check is empty,
  so F (or E) need not be on the line at all. `lines_match` then checks
  only that C is on the parallel.
- Reproduced (`prodtests.py`, `prodtests3.py`):
  - **I.29.alt.** With AB ∥ CX, the inputs (A, B, C, C, E, F), and F off
    CX, I.29.alt returns `AEF = EFC`. In the figure the two angles are
    36.87° and 90°.
  - **I.29.int.** With the same pattern, it returns `BEF + EFC = 2R`,
    which is false by 110°.
  - **I.27 and I.28.int.** They return `["par", "AB", "CC"]`, a parallel
    to no line.
- `check.py` has no numeric guard, so a stored step like these would pass.
  `menus.py` runs the same functions, so such bindings count as rivals
  (S2).
- The bank already relies on the gap. `ont1875_6` (method
  `parallel_through_C`) s20 passes C for both points of the line CF.
  - Its inputs are I.29.alt [s8, A, B, C, C, D, F].
  - Its conclusion is true here only because F happens to be a letter of
    the parallel.

**What the governing text says.**

- §7.16 rule 12: the step check "fails on inputs outside its ports or
  bounds".
- The module docstring: facts are never assumed from the drawing.
- Review 3 S1 classed the same defect in `c.I31.line` as serious.

**Fix.**

- Require a ≠ b, c ≠ d and e ≠ f, by name and by place, in all six
  productions.
- In `ont1875_6` s20, pass a second point of CF (K).
- Add a planted test with a point given twice.

### S2. 90 menu sites carry a rival whose only binding is degenerate

**Where.**

- `fig.same_angle` (`productions.py:398`) accepts E = A. It then
  "concludes" `ABC = ABC`, because `on_ray(A, B, A)` holds.
- In `cop1888_10b`, no three of A, B, C, D, E are in one straight line.
  Yet `fig.same_angle` is on every one of its 9 menus, through that
  binding alone.
- I patched a scratch copy so that E ≠ A in `fig.same_angle` and a ≠ b,
  c ≠ d in the transversal propositions (`proc3/`). With menus rerun,
  90 sites change:
  - `I.29.ext` leaves 49 menus;
  - `fig.same_angle` leaves 37;
  - `I.28.int` leaves 4.
- No pick disappears. But each of these cards is on a shelf where the
  learner has no non-degenerate way to commit it.

**What the governing text says.**

- §7.15 item 13: "Every card on the shelf must have a binding".
- Note 57 R1: a rival is a card "that has a binding on what is
  accessible". A binding that names one point in two roles states nothing
  about the figure. The rule's examples (identities, restatements) are
  conclusions of real bindings, not of repeated inputs.
- The choice gate presents the union of these menus, so spurious cards
  enlarge every gate that Split will key.

**Fix.**

- Every production whose hypothesis names distinct points refuses a
  repeated point, by name and by place. That covers `fig.same_angle`,
  `fig.seg_sum`, `fig.ang_sum`, `fig.area_split*`, I.13, I.15, I.16,
  I.32.ext, the transversal propositions and the tools.
- Add a test.
- Rerun `menus.py`.

### S3. I.35/I.36 and I.39/I.40 each accept the other's hypothesis

**Where.**

- `productions.py:1789–1790` registers one function, `_I35_36`, as both
  I.35 (same base) and I.36 (equal bases).
  - I.35 on the inputs of `cop1889_9` s51 (bases AE and EB) returns
    `AEOH = BEOF`.
  - So at s51, s52 and s53 (I.36), the rival I.35 has the very same
    binding and conclusion. The pick `pick:=:q:I.36` is graded against a
    card that is equally correct there.
- `I.40` (`_I39_40`, ports `fact:=:t|=:s`) accepts the same base when the
  triangles' equality is given twice. It then concludes I.39's statement.
- Patched on a scratch copy (`proc4/`), I.35 leaves 12 menus and I.36
  leaves 9.

**What the governing text says.**

- Note 57 R3: ports and conclusions are the production's declarations,
  and they must be faithful to it.
- §7.16 rule 12: one registered production per step.
- Euclid's I.35 and I.36 (and I.39 and I.40) have different hypotheses.
  A card named by one proposition must refuse the other's case, or the
  choice between them grades nothing.

**Fix.**

- I.35 and I.39 require the same base. I.36 and I.40 require distinct
  bases in one straight line.
- Then rerun `menus.py`.

### S4. `equiangular_is_equilateral` admits a two-step indirect route that skips I.6's argument

**Where.** The family masks I.6 and I.26 only. Inside the supposition
"AB greater than AC":

- I.18 on (arg:0, A, B, C) gives `ACB > ABC`;
- `ax.absurd` with h1 (`ABC = ACB`) gives the absurd.

I ran both steps (`productions.py` I.18 and `ax.absurd`), and both are
accepted.

So each of the four suppositions needs two steps where the stored trace
uses nine (`c.I3.on`, join, I.4, the whole and its part). The I.18 route
also "supposes two sides unequal and reaches an absurdity", which is the
wording of `requested`. But it is I.19's manner, not I.6's. I.18 is the
proposition about the greater side.

**What the governing text says.**

- §7.16 rule 11: every admitted route matches a stored trace.
- Note 55 G2 and §7.12 item 7: what the statement withholds, the mask
  withholds.
- The item: "After the manner of Euclid's sixth proposition".

**Fix.** Do one of these:

- mask I.18 and I.19, with the reason that the item asks for I.6's
  construction argument;
- or admit the route, store it as a second method with a `plan` decision
  (note 54 C4), and say why a teacher of the period would accept it as
  "the manner of I.6".

The first is the faithful reading.

### S5. An admitted method is still not stored

**Where.** The response to review 3 O3 says: "Not yet stored:
`square_midpoint_squares` by EFGH as a square". It names the method as
admitted and leaves its trace to G10.

**What the governing text says.**

- §7.16 rule 11: one trace per admitted method.
- Note 54 C4: every trace of a problem with several methods begins with
  the `plan` decision. Its presence changes the step types Split reads
  (`cop1889_9` would gain a `plan` step).
- Review 3 O3 asked for this to be decided before Split.

**Fix.** Do one of these:

- store the method with a `plan` decision on both traces;
- or record why the palette refuses the route, as was done for the two
  refused methods.

### S6. Four recognitions still decide what earlier recognitions decided

**Where.**

- `csc1874jan_6` s22 and s33, and `csc1874jan_6_oblong` s21 and s32: each
  is a `rec.ray` on whether P lies on the ray EG (or GE).
- s3 ("away from K") and s8 ("towards K") already put E and G on opposite
  sides of P, so P lies between them.
- `line_meet` (`solve.py:161–185`) records only the ray from P through K
  (`seen_ray(Pn, Kn, name, …)`). It never derives the order E–P–G that
  two such records imply, so `ray_side` asks again.

**What the governing text says.**

- §7.16 rule 1: the steps a learner takes.
- §7.16 rule 7: the method is not inflated.
- Review 3 S3.

**Fix.** When two meets on one line through P fall on opposite rays from
P, record `seen_order(E, P, G)`. When they fall on the same ray, keep the
recognition, because the order of E and G is then new information.

## Minor

- **M1. Ports are not held for point counts, and some declarations are
  not faithful** (note 57 R3).
  - `_held` checks only typed fact ports, because `zip` truncates. So
    `fig.area_split` (ports `pt{3,4}`, PT, PT) runs on a pentagon and
    returns `q:ABCDE = q:ACDE + t:ABC` without a contract error.
  - `I.26` declares `=:t`, but it never concludes an equality of
    triangles: its kinds are {=:s, =:a}.
  - `I.48` takes `[F]`. On `BC = AB + AC` as *segments* it returns
    `BAC = R`. It should take `fact:=:S`.
  - Fix: hold the count of every port against the run, and declare
    exactly what each production accepts and concludes.
- **M2. `search` reads every `Exception` as "no binding"**
  (`menus.py:217`). A production bug (a `KeyError` or `TypeError` from
  the code, not a refusal) then silently removes a card, which note 57 R2
  forbids.
  - Fix: productions refuse by `AssertionError` (or a dedicated refusal
    class) only.
  - `search` then treats any other exception as `complete: false`.
- **M3. Supposition results and carried inputs are invisible to the
  menus.** `walk` does not yield the `suppose` step, so:
  - its result (`["not", …]`) never enters the outer scope's accessible
    facts;
  - an outer step used only as a carried input gets the goal "every kind"
    (`menus.py:244–251`).

  No bank menu changes today. Fix: yield the `suppose` step's inputs to
  `used`, and add its result to the accessible facts.
- **M4. A free pick fixes the outcome of the recognition after it.** In
  `cop1888_3b_common_segment`:
  - s1 takes "a point E", free in the class "any point E for which BD
    lies inside the angle EBC";
  - s3 then recognizes, among three options, that BD lies inside EBC.

  Either the pick ranges over all E and the other two cases need
  traces, or E is chosen in the class and s3 decides nothing.
- **M5. One reason still says more than its step.** `csc1873aug_6` s1
  (`rec.on_line` → "DC") says "F is on DC produced". The production
  states only that F is on the line DC. That it lies beyond C is read
  later by I.16. Fix: state "F is on the straight line DC".

## Open questions

- **O1. What is the goal of the last step?**
  - `menus.py` takes the goal of a non-final step from what later steps
    read, but the goal of the last step from every kind its result has.
  - In `ont1875_6`, both last steps are I.26 with the goal `=:a+=:s`, and
    their menu is {I.26, I.34, I.4}. The item consumes only AE = CE
    (`=:s`). With that goal, the menu is 13 cards: I.26, I.33, I.34, I.4,
    `ax.add`, `ax.common`, `ax.doubles`, `ax.subst`, `ax.trans`, `c.I1`,
    `c.I10`, `c.I3` and `fig.seg_sum`.
  - Note 54 C1 ("the kind of statement the step concludes") supports
    either reading.
  - The consistent rule is "what the consumer reads", and for the last
    step the consumer is the family's ✓. Settle it in `docs/theory/` as
    a clarification of C1 before Split, because it changes the menus.
- **O2. Are coincident points ever a legitimate state of a figure?** B1
  and S2 both come from two names for one place. Before Split, decide
  whether such a state may be accepted anywhere:
  - a foot at a vertex;
  - a point "on the ray" at the ray's own end.

  Either a construction refuses it (my recommendation), or it is
  recognized and then named once. Write the rule beside the productions
  so that no later family reaches the state.

## Each trace

"Box" means the stored method passes `steps_ok`, `figure_findings` and ✓
on the sweep and on the edge draws.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | S2 |
| cop1888_3b_about | angles_about_point_four_right | accept | yes, including the produced line falling on a line | |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | |
| cop1888_3b_common_segment | no_common_segment | accept | yes | M4 |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes | |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | |
| cop1888_6ii | parallels_equal_inclinations | accept | yes | |
| cop1889_2 | equiangular_is_equilateral | accept (I.6's argument four times) | yes | S4 |
| cop1889_3b | sss_equal_in_every_respect | accept | yes | |
| cop1889_5b | perpendicular_shortest | accept, all three methods | yes | |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept | yes | |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes | |
| cop1889_9 | square_midpoint_squares | accept (106 steps) | yes | S3 (s51–s53), S5 |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes | M5 |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes | |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes | |
| csc1874jan_4 | quad_bisectors_angle | accept | yes | |
| csc1874jan_6 | rectangle_point_squares | accept, minus s22 and s33 | yes | S6 |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept, minus s21 and s32 | yes | S6 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | |
| ont1873a_7 | trapezium_midline_halves | accept | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, both methods | yes | |
| ont1873b_6 | isosceles_perpendiculars_sum | accept the stored instance; at 45° G and C are two names for one point | **no: fails at 45° on a third of the turns, and at 1° and 89°** | B1 |
| ont1873b_7 | bisect_parallelogram_from_point | accept | yes (8,748 edge draws) | |
| ont1874_6 | two_isosceles_same_base | accept | yes | |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept (Cor. 1 masked, I.32 granted) | yes, n = 3–12 | |
| ont1875_6 | parallel_bisects_other_side | accept, both methods | yes | S1 (s20 of `parallel_through_C`), O1 |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes | |

## The productions

These were checked by hand and with adversarial inputs.

- **Sound as registered:**
  - the base gestures;
  - the axioms, including the unequal forms, `ax.cancel` on ">",
    `ax.whole_part_sum`, `ax.absurd` and `ax.not_unequal`;
  - I.4, I.5, I.6, I.8, I.13 (with note 52's input), I.15, I.16, I.17,
    I.18, I.19, I.20, I.26, I.30, I.32.sum, I.32.ext, I.32.cor1, I.33,
    I.34, I.37, I.38 and I.47;
  - the `def.*` productions;
  - `c.I1`, `c.I3`, `c.I3.on`, `c.I9`, `c.I10`, `c.I11` and `c.I31.line`.
- **Accept a repeated point and then state a false fact:** I.27, I.28.int,
  I.28.ext, I.29.alt, I.29.int and I.29.ext (S1).
- **Accept a repeated point and state an identity:** `fig.same_angle`
  (S2).
- **Accept another proposition's hypothesis:** I.35 and I.36, and I.40
  (S3).
- **Too wide a port:** I.48 (M1).
- **Make a point at an existing point's place:** `c.I12` through
  `_tool_point` (B1).
- **Base and readers (note 43):** `BASE` is exactly the six gesture
  productions, and `READERS` is empty.
- **Suppositions:** `cop1889_2` (four) and `cop1888_3b_common_segment`
  conform to note 51 N1–N4 and note 52 P1–P4.
- **Grants and masks (note 55, §7.12 items 4 and 7):** they are recorded
  with their words. `oblig.py` finds no ungranted obligation. S4 is the
  one mask that is too narrow.

## Order of fixes

1. **B1** together with **O2.** Settle the coincident-point rule, make the
   tools refuse a point at an existing place, then rewrite or restrict
   the 45° case and the box ends. Rerun the edge grid at every turn.
2. **S1, S2 and S3** in one pass of `productions.py`: distinct points in
   every hypothesis that names them, I.35/I.36 and I.39/I.40 separated,
   and M1's ports held. Add planted tests, then rerun `menus.py`.
3. **O1** in `docs/theory/`, then rerun the menus once more. It changes
   the final-step menus.
4. **S4 and S5**: decide the mask, or store the methods with their `plan`
   decisions. **S6**: fix in `line_meet`.
5. **M2–M5.**
6. Rerun `solve.py`, then review again before Split.

## Response (2026-11-26)

| Finding | What was done |
|---|---|
| B1 | The tools, marks and points taken refuse to make a point at the place of an existing one, and every production refuses one point given in two roles unless its enunciation lets those letters fall together (`productions.py`: the "one name, one place" paragraph of the module docstring, `distinct`, `SHARE`). `rec.ray` has no "at" option and refuses X at V. The family's box is `base_angle_deg` in [1, 84.26] with \|θ − 45\| ≥ 1: 84.26° keeps CA/AB ≤ 5, and 45° is a degenerate figure (the foot falls at C), so the box stops 1° short of it, both by DOMAIN.md's rules. The 1° end failed the numeric guard on true steps: the guard now bounds the error rounding puts into each term (`trace.py`, `rounding_error`), with a margin for constructed points. The edge grid at every third degree of turn (1°, 2°, 43°, 44°, 46°, 47°, 84.26°; 7,560 draws) passes. |
| O2 | Settled as recommended: no state with two names for one place. Written beside the productions (module docstring) and enforced by the constructions and `distinct`. A construction's own auxiliary point is laid off on the side where it does not meet a later point (`parallel_meet`), so the step builder never reaches the refused state in a declared box (the rectangle edge grid of 3,234 draws passes). |
| S1 | The six transversal propositions require both lines and the transversal to be given by two different points (`_on_two_lines`, read fail-first), and `distinct` refuses a repeated point. `ont1875_6` (`parallel_through_C`) passes the line's second point K. Planted test: `test_repeated_point_refused`. |
| S2 | `distinct` holds for every production; `SHARE` lists, production by production, the roles whose letters the enunciation lets coincide (two triangles' vertices, a line named through its meeting point, bases with a common end, a cut's end at a vertex, I.3's measured line). The search skips a point that `distinct` would refuse. Planted test: `test_one_point_two_roles_refused`. |
| S3 | I.35 and I.39 require one base, I.36 and I.40 two. I.35/I.36 read the bases' equality first and each parallelogram's vertices one by one in order, so that the search refutes the case without a binding within its bound. Planted test: `test_same_and_equal_bases_separate`. |
| S4 | I.18 and I.19 are masked in `equiangular_is_equilateral`, with the reason that they reach the absurdity by their own manner, not I.6's. |
| S5 | Stored: `square_midpoint_squares` by EFGH as a square (`inner_square`, 160 steps), and both traces begin with the `plan` decision. |
| S6 | `line_meet` records the order E–P–G when two meets on one line through P fall on opposite rays. The four recognitions are gone. |
| M1 | Ports are held whole: the count of every port (`expand`) and the kind of every point port, after the run so that the search binds only what a run reads. Triangle propositions declare their vertices. I.26 concludes {=:s, =:a}; I.48 takes `fact:=:S`. Planted test: `test_port_count_held`. |
| M2 | `search` reads only an AssertionError as a refusal; any other exception makes the menu incomplete (`Faulted`). The faults this exposed were fixed as refusals (`eq_sides_of`, `letters`, I.18, I.19, I.27, I.28.ext, I.48, `ax.cancel`, the halving axioms). Planted test: `test_faulted_is_incomplete`. |
| M3 | `walk` yields the `suppose` step in its own scope after its argument, so its carried inputs count as uses and its result is accessible. |
| M4 | The redundant `rec.between` is removed: E is chosen in its class. |
| M5 | The reason reads "F is on the straight line DC". |
| O1 | [Note 58](../../../docs/theory/58-goal-of-the-last-step-resolution.md): the last step's goal is the kinds of the facts the family's ✓ reads (`productions.read_by_check`). Test: `test_last_goal_is_what_the_check_reads`. |

After the fixes: 34 problems, 44 traces, 862 picks, every menu complete
and no production fault. `check.py` fails only on the missing Split and
Anchor files; 70 procedure tests and 12 menu tests pass. Every family's box
sweep (60 draws) fails only on draws outside its stated constraints; the
six constrained samplers (900 draws), the box ends (80 draws a family) and
the edge grids (7,560 + 8,748 + 3,234 draws) pass.

The rules changed in the step builder and the search are recorded in
`docs/decisions.md` (2026-11-26, "Book I's step builder and menu search
after trace review 4").
