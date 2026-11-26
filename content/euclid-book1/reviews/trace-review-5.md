# Trace review 5: Book I worked solutions and productions

2026-11-26. This is the fifth independent review of P step 2 (*Trace*) for
Book I. It checks the work against:

- note 15 §7.16 rules 1–3 and 8–13, §7.12 items 3, 4 and 7, §7.15 items 10
  and 13, and §7.17;
- note 40, note 43 (the base), notes 51 and 52 (suppositions), note 54
  (choices at inference sites), note 55 (granted results), note 56
  (construction), note 57 (rivals at inference sites) and note 58 (the goal
  of the last step);
- `procedure/README.md` (the step format) and brainstorm 08 §5 (the
  reviewer brief);
- the decision "Book I's step builder and menu search after trace review 4"
  (`docs/decisions.md`, 2026-11-26) and the Response table of review 4.

The domain comes from `DOMAIN.md` and `procedure/domain/families.json`.

Reviewed at commit 09dbc74 (main):

- `procedure/productions.py`;
- `procedure/tools/solve.py`, `tools/trace.py`, `tools/menus.py`,
  `tools/test_menus.py` and `tools/bank_params.json`;
- the 34 stored problems in `procedure/bank/`, which hold 44 traces
  (1,080 steps, scopes included, and 862 picks).

The repo was not changed apart from this file. All scratch work is in
`/tmp/claude-0/scratch/review5/`.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item?
Subject content appears freely here.

## Verdict

**Not accepted.** No finding blocks on its own, but three serious ones
change the stored traces or the stored menus that Split will read, so they
must be fixed first, as review 4 required of its serious findings.

Read as a teacher reads them, all 44 traces are correct proofs of their
drawn instances, and every family passes the step check, the figure check
and its ✓ over its whole declared box. The 45° hole, the 1° end and the
84.26° bound of review 4 B1 hold at every turn (11,880 edge draws). The new
`inner_square` method is a complete and correct proof. An independent
brute-force menu oracle agrees with every stored menu it could decide.

What stops acceptance:

1. **Steps a learner does not take** (S1). The parallel-and-meet helper
   produces a constructed line beyond its laid-off point before it knows
   where the meet falls. In 5 stored traces the produced part is never used,
   and the reason ("produce DK beyond K, towards AG") is false. Over the
   boxes, the same holds for most draws of 6 families. It also covers a join
   of a line that is already drawn (`isosceles_perpendiculars_sum`, below
   45°) and a produce beyond E when E is on a side
   (`bisect_parallelogram_from_point`).
2. **"One name, one place" is not held where the response says it is**
   (S2). The step builder and the productions compare a new point only with
   the step's own inputs, not with the figure. A point taken with no object
   is never compared. And `bisect_parallelogram_from_point` puts E at a
   vertex, which its own constraints name, so that the given figure has two
   names for one place.
3. **`c.I11` lost every binding at an end of its line** (S3). `SHARE` has
   no entry for it, so `distinct` refuses the point M at an end. The
   production's own construction implements that case, and the replay path
   still accepts it. With the entry added, 37 stored menus regain `c.I11`.

Counts: **0 blocking, 3 serious, 5 minor, 1 open question.**

## What was run

- **Checks.**
  - `python3 procedure/check.py content/euclid-book1` fails only on the
    missing `split.json` and `anchors.json`.
  - `python3 -m unittest discover procedure/tests` passes 70 tests.
  - `tools/test_menus.py` passes 12 tests.
- **Reproduction.** On a copy of `procedure/`, `tools/solve.py` (traces,
  then menus) rewrites all 34 bank files byte for byte (`diff -r`
  reports nothing). That gives 862 picks, none incomplete.
- **Sweep** (`sweep5.py`, `sweep5c.py`). Each draw runs
  `solve.SOLVERS[family]`, `check.py`'s own `steps_ok`,
  `P.figure_findings` and the family's ✓. Two checks are new in this
  review:
  - *one name, one place*: no two point names at one place, givens and
    results, suppositions included;
  - *dead steps*: a produce whose every use is a mark inside the segment it
    produces from, an unused produce that `figure_findings` does not need,
    and a join of a segment the drawn objects already cover.

  Draws are real-valued (half of them with whole degrees).
  - Every family got 60 + 80 box draws.
  - The 10 families with constraints a box draw rarely meets got 150 + 150
    draws from samplers that enforce the constraints.
  - Every failure other than a dead step broke a stated constraint (a
    re-entrant quadrilateral, a kite with AC < AB, gaps outside [1°, 179°]).
    Review 4's polygon sampler accepts polygons that wind twice, and the 4
    `exterior_angles_four_right` failures in 2,000 draws were all of that
    kind (total turning 720°).
- **Edge grids** (`edge5.py`), all at many turns:
  - `isosceles_perpendiculars_sum`: base angles 1°, 1.5°, 2°, 30°,
    43.999°, 44°, 46°, 46.001°, 60°, 84° and 84.26°, crossed with 120
    turns, 3 bases and 3 positions of D (11,880 draws). None fails; 10,440
    have a dead step (S1).
  - `rectangle_point_squares` and the oblong reading: P on every side's
    line, at the centre and in the outer regions, at 7 turns and 4 shapes
    (3,773 draws). None fails; 1,029 have a dead step.
  - `bisect_parallelogram_from_point`: u, v ∈ {−1, −½, 0, ¼, ½, ¾, 1, 1½,
    2}, with 6 angles, 6 turns and 3 side ratios (8,748 draws). 432 fail
    *one name, one place*: E at a vertex (S2). 6,480 have a dead step.
  - The ends of every range in the other 19 families (1,520 draws): none
    fails.
- **Menus.**
  - Independent oracle (`oracle5.py`). It does not use `menus.py`: it has
    its own walk, its own goals (with the last step's goal from the facts
    the ✓ matches, note 58), its own palette, and its own binding search.
    That search is concrete tuples with access logging and backjumping
    (a refusal that read only positions ≤ j holds for every tuple that agrees
    there), and it reads only an AssertionError as a refusal. A planted
    wrong menu was caught. Where its budget ran out, a second enumerator for
    the six transversal propositions (`sem_patch.py`) decides the card by
    trying only bindings whose A, B, E lie on one drawn straight line and
    C, D, F on another (every accepting binding does).
  - Problems compared: `ont1874_6`, `cop1888_10b`, `ont1875_6` (both
    methods), `ont1873b_6`, `cop1889_2`, `ont1873a_6`,
    `cop1888_3b_common_segment`, `ont1875_7`, `cop1889_5b`, `ont1873a_8`,
    `cop1889_7b` and `cop1889_9` (both methods). Results are under *Review
    4's findings* (O1) and in the per-trace table.
  - Probes on scratch copies of `procedure/`, with menus rerun and compared
    site by site (`cmp_menus.py`):
    - `procT/`: tools refuse a point where any accessible point is. No menu
      changes.
    - `procI11/`: `SHARE["c.I11"]` lets M be an end of AB. 37 sites gain
      `c.I11` (S3).
- **Productions.** Adversarial inputs (`prodtests5.py`).
- **Obligations.** Review 4's `oblig.py` gives the same two hits as before:
  I.13 in `supplemental_angles_two_right` (granted) and I.8 in
  `sss_equal_in_every_respect` (one fact of a larger goal).
- Every trace was read step by step (`all.txt`, `nopick.txt`), and the
  other case of `isosceles_perpendiculars_sum` (G beyond C) was generated
  and read.

## Review 4's findings: status

| Finding | Status | Evidence |
|---|---|---|
| B1 `isosceles_perpendiculars_sum` | **Fixed** (but see O1) | The box is [1°, 84.26°] with \|θ − 45°\| ≥ 1°. 11,880 edge draws at every third degree of turn, including 1°, 44°, 46° and 84.26°, pass the step check, the figure check, ✓ and *one name, one place*. `rec.ray` has no "at" option. The 1° end passes under the new rounding bound in `numeric`. |
| O2 one name, one place | **Decided, not held** (S2) | The constructions compare a new point with their inputs only, the step builder does not compare it with the figure, `g.point` with no object compares nothing, and the givens of `bisect_parallelogram_from_point` put E at a vertex. |
| S1 transversal propositions | **Fixed** | `_on_two_lines` requires two different points for each line and for EF. With a point given twice, I.29.alt is refused (`prodtests5.py`, `test_repeated_point_refused`). `ont1875_6` s20 now passes K. The `SHARE` entries for these six ((1,2)×(5), (3,4)×(6): E an end of the line AB, F an end of CD) agree with the enunciations. Where E must differ from the angle's arm point, `ang` refuses. |
| S2 degenerate bindings | **Fixed, one entry missing** (S3) | `distinct` is held for every declared production. The search skips a refused point. `fig.same_angle` with E at A's place under another name is refused. I checked every `SHARE` entry against its proposition (below), and `c.I11` is the one omission. |
| S3 I.35/I.36, I.39/I.40 | **Fixed** (M2 is a residue) | I.38 on one base is refused, and I.40 on one base is refused (`test_same_and_equal_bases_separate`). `_I35_36` requires one base for I.35 and two for I.36. |
| S4 mask I.18, I.19 | **Fixed** | The mask is in place with its reason. Inside a supposition I found no other short route: no axiom mixes a side inequality with an angle equality, and I.24/I.25 are not registered. |
| S5 inner square method | **Fixed** (M1 is a residue) | `inner_square` is stored (160 steps) and is a correct proof. Both traces carry the `plan` decision, but at s1, although the methods share 38 steps first (M1). |
| S6 redundant recognitions | **Fixed** | `line_meet` records the order E–P–G. No `rec.ray` remains in `csc1874jan_6` or the oblong trace. |
| M1 ports | **Fixed** | A pentagon is refused by `fig.area_split` (`test_port_count_held`). I.48 refuses a segment equality. I.26 declares {=:s, =:a}. |
| M2 faults | **Fixed** | `search` raises `Faulted` on any other exception (`test_faulted_is_incomplete`). The oracle met no fault and no contract error on 14 traces. |
| M3 suppositions in menus | **Fixed** | `walk` yields the `suppose` step in its scope after its argument. |
| M4 free pick E | **Fixed** | `cop1888_3b_common_segment` takes E in its class with no recognition after it. (`g.point` with no object never compares places: S2.) |
| M5 reason | **Fixed** | `csc1873aug_6` s1 reads "F is on the straight line DC". |
| O1 last step's goal | **Settled** by note 58, and applied | The oracle takes the last goal from the facts the ✓ matches. On every problem it decided, its goals equal the stored `goal` at every site, and `ont1875_6`'s last steps have the goal `=:s` with the 13-card menu review 4 predicted. |

**SHARE against the enunciations.** I compared each entry with its
proposition:

- **Entries that hold.**
  - I.4, I.8 and I.26: the two triangles may share vertices, and
    self-pairing is refused separately.
  - The six transversal propositions: the line AB may be named through its
    meeting point E, and CD through F.
  - I.38: bases in one straight line may share an end, and the triangles a
    vertex (a median).
  - I.39 and I.40: base ends may be shared, the vertices may not.
  - I.35 and I.36: the parallelograms may share vertices.
  - `c.I3` and `c.I3.on`: the line cut off may be measured on the line it
    is cut from, which is I.3's own figure after I.2.
  - `fig.area_split`: a cut may end at vertices.
- **Entries that are absent and need not be.** Every other production
  names different points with different letters, and its figure needs them
  different: I.13, I.15, I.16, I.17, I.20, I.32, I.33, I.37,
  `fig.seg_sum`, `fig.ang_sum`, `fig.same_angle`, `def.circle`,
  `def.*_from`, `c.I1`, `c.I9`, `c.I10` and `c.I12`.
- **The one omission is `c.I11`** (S3).

## Blocking

None.

## Serious

### S1. The trace builder writes steps a learner does not take

**Where.**

- **`solve.py:161–192` `line_meet`, called by `parallel_meet`.** After the
  recognition "towards K", it always produces PK beyond K. But K is the
  point `c.I31.line` lays off at the distance AB from P, and the meet often
  falls between P and K. The mark then lies on the segment, the produced
  part is never used, and the reason is false. In the bank (`dead.py`,
  `produce_check.py`):

  | Problem | Step | Reason | Where the meet lies on PK |
  |---|---|---|---|
  | `ont1873b_6` | s6 | produce DK beyond K, towards AG | H at 0.20 of DK |
  | `ont1875_6` (`parallel_through_E`) | s5 | produce EK beyond K, towards BC | F at 0.50 |
  | `cop1889_7b` | s6 | produce DK beyond K, towards AF | E at 0.81 |
  | `csc1874jan_6` | s9 | produce PK beyond K, towards DC | G at 0.35 |
  | `csc1874jan_6_oblong` | s9 | produce PK beyond K, towards DC | G at 0.35 |

- **Across the boxes**, with all other checks passing:
  - `parallel_bisects_other_side`: 230 of 230 draws;
  - `isosceles_perpendiculars_sum`: 10,440 of 11,880 edge draws;
  - `bisect_parallelogram_from_point`: 6,480 of 8,748 edge draws;
  - `rectangle_point_squares` and the oblong reading: 1,029 of 3,773;
  - `isosceles_equal_to_triangle`: 89 of 230;
  - `quad_bisectors_angle`: 45 of 150 constrained draws.
- **`isosceles_perpendiculars_sum` below 45°.** When F falls beyond C, the
  given side is BF. `draw_line(t, B, C, …, "sBC")` then joins BC, which BF
  already contains (1,440 of the edge draws). The produce that follows
  should be of BF beyond F.
- **`bisect_parallelogram_from_point`.** The trace produces EO beyond O and
  OE beyond E before the recognition of where E lies. When E is on a side,
  the produce beyond E is unused and draws nothing the figure needs (1,296
  edge draws). When E is outside the figure, the meet falls inside OE and
  the produce is dead (part of the 5,184 above).

**What the governing text says.**

- §7.16 rule 1: the trace lists every step a learner takes, each with its
  reason in the learner's terms. A false reason is not that.
- §7.16 rule 11 and rule 5: the route without the dead step is admitted
  (it is a proper subset of the trace's commits, note 15 §7.15 item 12) and
  matches no stored trace, so conformance fails.
- Review 3 S3 and review 4 S6 classed redundant steps as serious.

**Fix.**

- In `line_meet`, read the meet's place on PK as well as its side. Produce
  only when it falls beyond K (or behind P), and make the recognition's
  options say so ("between P and K", "beyond K", "behind P", crossed with
  the place on CD), so that the decision states what the learner sees.
- In `draw_line`, find a drawn segment that covers the needed part of its
  line (as `P._covered` does), and produce that segment from its own end.
- In `bisect_parallelogram_from_point`, recognize where E lies before
  producing, and produce only toward a side not yet met.
- Add the dead-step test to the solver's guard, so that a dead step is
  refused when the trace is made (note 56: construct, don't check).
- Rerun `solve.py`.

### S2. "One name, one place" is decided but not held

**Where.**

- **The constructions** (`productions.py:1595–1606` `_tool_point`). A new
  point is compared with `coords(v)`, the tool's own inputs. The same holds
  for `_mark_check` (`coords(v[2:])`, the objects' own points) and
  `_point_on_check`, which returns True at once when the point is taken
  with no object.
- **The step builder** (`trace.py`, `Trace.step` and `Trace.tool`) adds no
  comparison with `self.coords`. Reproduced (`prodtests5.py`): with M
  already at the midpoint of AB,
  - `t.tool("c.I10", [A, B], "N", …)` makes N at M's place;
  - `g.mark` of AB and EF makes N at M's place;
  - `g.point` on AB makes N at M's place.

  All three are accepted.
- **The givens.** `bisect_parallelogram_from_point` places E at a vertex
  for (u, v) ∈ {0, 1}², which its constraints name ("at a vertex are all
  included"). The given figure then has E and A, or E and B, C or D, at one
  place: 432 of the 8,748 edge draws. The trace recognizes "E lies on the
  diagonal AC" and joins AC, so the proof stands, but the figure is the
  state O2 ruled out.
- **The docstring and the test.** The module docstring says "the step
  builder refuses it too", and the decision entry says the constructions,
  marks and points taken "refuse to make a point where a point already
  is". `test_new_point_at_old_place_refused` tests only a tool input's
  place.
- No stored trace and no other swept draw reaches the state. The rule is
  held today by the solvers' choices, which is the kind of check note 56
  replaces.

**What the governing text says.**

- The decision of 2026-11-26 after review 4, and review 4 O2: no state
  with two names for one place, refused by construction.
- Note 56 §1: a construction refuses bad inputs, so that no later state can
  violate the property.
- Review 4 B1 was this state, reached by one family through one tool.

**Fix.**

- In `Trace.step`, refuse any point result whose place is within 1e-9 of
  any point in `self.coords` (scope figure included), whatever the rule.
- Make `_tool_point`, `_mark_check` and `_point_on_check` (no-object case
  included) compare with every point the step can see. That is the figure
  at replay, which `check.py` can pass as it passes the accessible values.
- For `bisect_parallelogram_from_point` at a vertex, either name the point
  once (the item's "given point" is the vertex A; the family's figure has no
  E and the trace speaks of A), or exclude the four vertices from the box as
  a restriction with that reason.
- Extend the test to a non-input point.

### S3. `c.I11` refuses a point at an end of its line, so 37 menus lose a rival

**Where.**

- `_want_I11` (`productions.py:1688`) implements the case of M at an end
  ("towards B when M is A"). Euclid applies I.11 at an end in I.46 ("let AC
  be drawn at right angles to the straight line AB from the point A on
  it").
- `SHARE` has no entry for `c.I11`, so `distinct` refuses M = A in the
  builder and in the search. The replay path does not:
  `PRODUCTIONS["c.I11"]["check"]` calls the unwrapped `_want_I11`, so
  `check.py` accepts a stored c.I11 step at an end that the builder could
  not have made (`prodtests5.py`: check True, WANT refused).
- Since review 4, `c.I11` has left 37 menus whose only binding was at an
  end:
  - `cop1888_10b`: 9;
  - `cop1889_6b`: 9;
  - `ont1873a_6`: 7;
  - `cop1888_6ii`: 6;
  - `csc1874jan_4`: 2;
  - `csc1873aug_5b`: 2;
  - `ont1874_6`: 1;
  - `cop1889_3b`: 1.

  With `SHARE["c.I11"] = [{0, 1}, {0, 2}]` on a copy (`procI11/`), exactly
  these 37 sites regain it, and nothing else changes.
- The same split between paths holds for every tool. `check` uses the raw
  `want` and is not held by `distinct`, while the builder and the search
  use the held `WANT`.

**What the governing text says.**

- Note 57 R1 and R3: a rival is any palette card with a binding, and
  ports are the production's declarations, held to what it takes. The
  enunciation lets I.11's point be an end, and the production's own code
  says so.
- §7.15 item 13: a gate realized at a smaller menu than a caller presents
  is provisional.
- Note 56 §1: one rule, one implementation. The replay of a step and its
  construction must not disagree.

**Fix.**

- Add `"c.I11": [{0, 1}, {0, 2}]` to `SHARE`, with the I.46 reason.
- Register the tools' `check` with the held `WANT`, so that `check.py`
  replays the same rule the builder ran.
- Rerun `menus.py`.

## Minor

### M1. The `plan` decision does not stand where the methods part

**Where.**

- **`cop1889_9`.** The two traces are identical from s2 to s39 (38 steps)
  and part at s40 (I.34 against `ax.trans`). The plan is at s1.
- **`cop1889_5b`.** All three methods share s1, s3 and s4, but the plan is
  at s2.
- `csc1873may_5` does it right: the plan comes after the shared c.I10.

**What the governing text says.** Note 54 C4: "When the methods part later,
the decision stands at the first step where they differ, with the same
options."

**Fix.** In `cop1889_9`, move the plan to after s39. In `cop1889_5b`, move
it to after s4.

### M2. I.39 does not read its second input

**Where.** `_I39_40(v, same=True)` never checks `v[1]`, and its port is
`fact:=:t`. I.39 accepts any accessible triangle equality there, an
unrelated one included (`prodtests5.py`). The docstring says to repeat the
first.

**What the governing text says.** Note 57 R3: the ports are the
production's declarations, held to what it reads.

**Fix.** Give I.39 one fact port, or assert `v[1] == v[0]`.

### M3. `ont1873b_6` takes a detour to the angle at G

**Where.**

- s26–s29 show the angle HGF right (via AGF and AGB) so that I.28.int
  (s34) can name the line AG as AH with E = G.
- Naming the line HA instead, with B = A and E = G, needs the angle AGF:
  s27 (AGF = AGB), then `ax.trans` with s1#0. I checked that I.28.int
  accepts it.
- Two steps (s26, s28) are unneeded. The same holds below 45° (s28, s30).

**What the governing text says.** §7.16 rule 1, and rule 11 (the shorter
route is admitted).

**Fix.** Name the line through A and use AGF.

### M4. Two code paths are dead after "one name, one place"

**Where.**

- `_want_I12` still chooses "towards B when the foot is A", but
  `_tool_point` now refuses a foot at A.
- `_want_I11`'s end case is refused by `distinct`. That one is S3.

**What the governing text says.** Note 56 §1: one rule, one
implementation.

**Fix.** Remove the `_want_I12` branch, or say why it stays.

### M5. The menu search counts tool bindings the builder refuses

**Where.**

- `menus.try_rule` runs `P.WANT` only, so a `c.I12` (or `c.I10`, `c.I1`,
  `c.I3`) binding whose point lands on an input's place counts as a
  binding.
- `_tool_point` refuses that same binding when it is built.
- On a copy that refuses such bindings (`procT/`), no menu changes, so the
  stored menus are right. The search and the construction still implement
  the rule differently.

**What the governing text says.** Note 57 R2–R3: a card is on the menu if
the learner can commit it there.

**Fix.** With S2's fix, run the place test inside the held `WANT`, so that
the search and the builder refuse the same bindings.

## Open questions

### O1. Is a construction landing on a drawn point a "degenerate figure"?

**Where.**

- `isosceles_perpendiculars_sum` excludes \|θ − 45°\| < 1° as "a
  degenerate figure with no foot of its own".
- The decision entry generalizes: "A case where a construction would land
  on an existing point is a degenerate figure, kept out of the family's
  box".

**Why it is open.**

- At 45° the triangle is right-angled at C, and the perpendicular from A
  to BC is the side AC itself. Nothing in the figure collapses.
- DOMAIN.md lists the box restrictions as angles 1° short of a degenerate
  figure, ratio bounds, and the placing of "any" points.
- Under the decision, whether a figure counts as degenerate depends on the
  method's construction. A family's box could then shrink to fit its
  solver, which §7.16 rule 7 ("shrink the problem, never the method") and
  §7.2 (the bank estimates the target distribution) speak against.
- Review 4 offered the exclusion as one fix, and the 2° band is small, so
  this is not a finding. But the rule now in `decisions.md` is wider than
  this case.

**Suggestion.** Settle it in `docs/theory/` before Translate certifies
boxes:

- Is a box hole at a non-degenerate configuration a permitted
  restriction?
- Or must the case be traced? Here that is a case decision "G falls at C"
  and a short proof by the right angle at C, with the parallelogram DECF
  and the isosceles right triangle ADE.

## Each trace

"Box" means the stored method passes the step check, the figure check, ✓
and *one name, one place* on the sweeps and edge draws. "Dead" names a step
of the stored instance that a learner does not take.

| Problem | Family | Teacher verdict | Box | Findings |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept | yes | S3 (9 menus) |
| cop1888_3b_about | angles_about_point_four_right | accept | yes | |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept | yes | |
| cop1888_3b_common_segment | no_common_segment | accept | yes | S2 (`g.point` with no object) |
| cop1888_3b_half_difference | half_difference_of_supplements | accept | yes | |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept | yes | |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 granted) | yes | |
| cop1888_6ii | parallels_equal_inclinations | accept | yes | S3 (6) |
| cop1889_2 | equiangular_is_equilateral | accept: I.6's argument four times, I.18/I.19 masked | yes | |
| cop1889_3b | sss_equal_in_every_respect | accept | yes | S3 (1) |
| cop1889_5b | perpendicular_shortest | accept, all three methods | yes | M1 |
| cop1889_6b | square_opposite_sides_parallel | accept, all three methods | yes | S3 (9) |
| cop1889_7b | isosceles_equal_to_triangle | accept, minus s6 | yes; dead produce in 89 of 230 draws | S1 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept | yes | |
| cop1889_9 | square_midpoint_squares | accept both. `four_squares` (107 steps) as before. `inner_square` (160 steps) proves EFGH a square (I.4 three times; the base angles of the isosceles right triangles; I.13 at each midpoint) and EFGH half of ABCD (I.33, I.30 and the parallelograms about O; I.34's diameters), then the squares on its sides four times EFGH. Long, but every step is one a pupil of the period writes. | yes | M1 |
| csc1873aug_5b | rhombus_opposite_angles | accept | yes | S3 (2) |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept | yes | |
| csc1873may_5 | square_on_diagonal | accept, both methods | yes | |
| csc1873may_6 | quad_sides_exceed_diagonals | accept | yes | |
| csc1874jan_4 | quad_bisectors_angle | accept | yes; dead produce in 45 of 150 constrained draws | S1, S3 (2) |
| csc1874jan_6 | rectangle_point_squares | accept, minus s9. The parallels are now drawn and met by recognition, and the right angles at E and G come from I.29 and I.13. | yes (3,773 edge draws) | S1 |
| csc1874jan_6_oblong | rectangle_point_squares_oblong | accept, minus s9 | yes | S1 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | S3 (7) |
| ont1873a_7 | trapezium_midline_halves | accept | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, both methods (the parallels EK and DL are drawn so that I.38's "same parallels" is a stated fact) | yes | |
| ont1873b_6 | isosceles_perpendiculars_sum | accept, minus s6 and with M3's detour. The case below 45° (G beyond C, generated and read) is correct, minus a join of BC inside the given BF and a dead produce. | yes (11,880 edge draws) | S1, M3, O1 |
| ont1873b_7 | bisect_parallelogram_from_point | accept the stored instance. At a vertex E is a second name for A. | place fails at the four vertices (432 draws); dead produce in 6,480 | S1, S2 |
| ont1874_6 | two_isosceles_same_base | accept | yes | S3 (1) |
| ont1874_7 | right_triangle_cut_off | accept | yes | |
| ont1875_5 | exterior_angles_four_right | accept (Cor. 1 masked, I.32 granted) | yes, n = 3–12 | |
| ont1875_6 | parallel_bisects_other_side | accept both. `parallel_through_E` minus s5. `parallel_through_C` s20 now names CF by C and K. | yes; dead produce in every draw of `parallel_through_E` | S1 |
| ont1875_7 | isosceles_least_perimeter | accept, both methods | yes | |

**Menu oracle.** Every site the oracle decided agrees with the stored menu,
and every stored goal equals the oracle's:

- in full: `ont1874_6`, `cop1888_10b`, `ont1875_6` (both methods),
  `cop1889_2`, `ont1873a_6`, `cop1888_3b_common_segment`, `ont1875_7`,
  `cop1889_5b`, `ont1873a_8` and `cop1889_7b`;
- every card except the transversal propositions, at every site of
  `ont1873b_6` and `cop1889_9`.

The transversal propositions at those two problems are decided by the
enumerator over the drawn straight lines (`sem_patch.py`, which
enumerates bindings within the maximal collinear sets). Every one
agrees:

- `ont1873b_6` (parallel_through_foot): 33 taught steps, 0 mismatches
  (237 s);
- `cop1889_9` (four_squares): 103 taught steps, 0 mismatches (363 s);
- `cop1889_9` (inner_square): 156 taught steps, 0 mismatches (1,102 s);
- no faults.

This includes the I.29.ext site at four_squares s27, which the
budgeted run had left undecided. The enumerator agrees with the
stored menu there.

## The productions

These were checked by hand and with adversarial inputs.

- **Sound as registered:**
  - the base gestures;
  - the axioms, including the unequal forms, `ax.absurd` and
    `ax.not_unequal`;
  - I.4, I.5, I.6, I.8, I.13 (with note 52's input), I.15–I.20, I.26 and
    I.27–I.30;
  - I.32 (sum, exterior, Cor. 1), I.33, I.34, I.35/I.36 (now separate),
    I.37, I.38 (refuses one base), I.40 (refuses one base), I.47 and I.48
    (`fact:=:S`);
  - the `def.*` and `lem.*` productions;
  - `c.I1`, `c.I3`, `c.I3.on`, `c.I9`, `c.I10`, `c.I12` and `c.I31.line`.
- **Too narrow:** `c.I11` refuses its point at an end (S3).
- **An unread port:** I.39's second input (M2).
- **Compare a new point with their inputs only:** `_tool_point`,
  `_mark_check` and `_point_on_check` (S2).
- **Two paths for one rule:** the tools' `check` (replay) is not held by
  `distinct`, while `WANT` (build and search) is (S3, M5).
- **Ports and faults:** counts are held (`expand`), typed fact ports
  refuse first, and only an AssertionError is a refusal. No `ContractError`
  and no fault arose in the oracle runs.
- **Base and readers (note 43):** `BASE` is the six gestures and `READERS`
  is empty.
- **Suppositions:** `cop1889_2` (four) and `cop1888_3b_common_segment`
  conform to note 51 N1–N4 and note 52 P1–P4.
- **Grants and masks (note 55, §7.12 items 4 and 7):** recorded with their
  words. `oblig.py` finds no ungranted obligation. The new I.18/I.19 mask
  leaves no short route.
- **Numeric guard** (`trace.py`, `rounding_error`). It allows 100 times
  the bound on rounding error, never less than 1e-6. That is still far
  below the error of a wrongly written rule (a whole angle or length), and
  it passes the 1° end.

## Order of fixes

1. **S2** with **M5**: put the place test in the step builder and in the
   held constructions, and settle E at a vertex in
   `bisect_parallelogram_from_point`.
2. **S3** with **M4**: add `SHARE["c.I11"]` and register the tools' replay
   with the held `WANT`.
3. **S1**: rework `line_meet`, `draw_line` and the order of steps in
   `bisect_parallelogram_from_point`, and guard against dead steps when a
   trace is made.
4. **M1–M3**: move the plans, fix I.39's port, and shorten `ont1873b_6`.
5. **O1**: settle it in `docs/theory/` before Translate certifies the
   boxes.
6. Rerun `solve.py`, then review again before Split.

## Response (2026-11-26)

| Finding | What was done |
|---|---|
| S1 | Lines are drawn only as far as a meeting point needs (`solve.line_through`): a drawn line that reaches the point is reused, a segment is joined when the point lies between its ends, and otherwise the drawn segment of the line nearest the point is produced from its own end. `rec.meets` now recognizes where the meet lies on PK (between P and K, beyond K, beyond P) as well as on CD. `bisect_parallelogram_from_point` and `quad_bisectors_angle` draw their lines the same way. The step builder refuses a join of a line already drawn, and every solver's trace is refused when it produces a line no later step uses beyond its end, whether by a point put there or by a line a later fact speaks of (`Trace.dead_produces`, run at registration in `solve.solver`). |
| S2 | The step builder refuses a new point at the place of any drawn point (`Trace.step`); the replay reports one (`figure_findings`, given points included); every construction refuses its point at an input's place inside the held `WANT`, which the builder, the search and the replay all call. `bisect_parallelogram_from_point` leaves out E at a vertex: the given point and the vertex, both named by the item, would fall at one place ([note 59](../../../docs/theory/59-degenerate-figures-resolution.md) D1–D2). Tests: `test_builder_refuses_a_drawn_place`, `test_builder_refuses_a_drawn_line`. |
| S3 | `SHARE["c.I11"]` lets the point be an end of its line (Euclid in I.46). The tools' `check` calls the held `WANT`, so the replay runs the rule the builder ran. Test: `test_I11_at_an_end`. |
| M1 | The `plan` decision stands where the methods part: in `cop1889_9` after the four parallelograms, in `cop1889_5b` after the right angle at Q. |
| M2 | I.39 asserts that its second input repeats the first. |
| M3 | `ont1873b_6` names the line through A and uses the angle AGF: two steps fewer. |
| M4 | `_want_I12` has no end branch: a foot at an end of the line is refused. |
| M5 | The place test runs inside the held `WANT` (S2), so the search, the builder and the replay refuse the same bindings. |
| O1 | [Note 59](../../../docs/theory/59-degenerate-figures-resolution.md): a box may leave out only configurations where the item's own figure collapses, stopping short by the domain's margins; a method meets its own coincidences. The 45° band of `isosceles_perpendiculars_sum` stands because its conclusion names the foot G, which falls at C; the reason is restated. The wider sentence in `decisions.md` is narrowed. |

After the fixes: 34 problems, 44 traces, 860 picks, every menu complete
and no production fault. `check.py` fails only on the missing Split and
Anchor files; 70 procedure tests and 15 menu tests pass. Every family's box
sweep (60 draws) fails only on draws outside its stated constraints; the
six constrained samplers (900 draws), the box ends (80 draws a family) and
the edge grids (7,560 + 8,316 + 3,234 draws) pass, with the dead-step
guard on. Recorded in `docs/decisions.md` (2026-11-26, "Book I's step
builder after trace review 5").
