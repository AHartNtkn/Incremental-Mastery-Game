# Trace review 2: Book I worked solutions and productions

2026-11-26. This is the second independent review of P step 2 (*Trace*) for
Book I. It checks the work against note 15 §7.16 rules 1–3 and 8–13,
§7.12 items 3, 4 and 7, §7.15 items 10 and 13, note 40, note 43 (the base),
notes 51 and 52 (suppositions), `procedure/README.md` (the step format)
and brainstorm 08 §5 (the reviewer brief). The domain comes from
`DOMAIN.md`, `procedure/domain/families.json` and `items.csv`.

Reviewed: `procedure/productions.py`, `procedure/tools/solve.py`,
`tools/trace.py`, `tools/bank_params.json` and the 33 stored problems in
`procedure/bank/`, at commit c2505a5. The working tree also holds an
uncommitted `_anchor_check` and `tools/anchors.py` from another thread.
They do not touch any production or trace reviewed here.

Each trace gets §7.16 rule 2's question: would a careful teacher of the
period accept it as a complete, correct worked solution of its item? Subject
content appears freely here.

## Verdict

**Not accepted yet. The traces themselves are now nearly all sound.** Read
as a teacher reads them, all 34 stored traces (33 problems, `ont1873a_6`
with two methods) are correct for their drawn instance. Two need a small
repair before a teacher would sign them: `ont1873b_7` never draws the
diagonal it bisects and argues from (S2), and one reason in `ont1875_6` is
false (S4). Every family's method now covers its declared box (sweeps
below). Every blocking finding of review 1 is fixed.

What blocks is the decision record that §7.16 rule 10 requires before
Split:

1. The "Palette and decisions" paragraph in `solve.py` leaves out two kinds
   of decision that the rules it cites require: picks at inference sites
   where the picked rule has a rival (§7.12 item 3, §7.15 items 10 and 13),
   and the selection of a method or plan (§7.11 item 3, §7.12 item 3). The
   palette it applies them to is declared only in prose.
2. The paragraph's own rule, that a figure which settles which argument
   applies gives a recognition step, is applied in 4 solvers. At least 7
   other solvers branch on the figure with no step on the trace.

Counts: **2 blocking, 6 should fix, 10 minor, 5 open questions.**

## What was run

- `python3 content/euclid-book1/procedure/tools/solve.py` in a scratch copy
  of `procedure/` (`/tmp/claude-0/review2/copy`) printed "wrote 33 bank
  problems". The 33 files are byte-identical to the repo's
  `procedure/bank/` (`diff -r` clean). The repo's bank was not regenerated
  or changed.
- `python3 procedure/check.py content/euclid-book1` fails only on the
  missing `split.json` and `anchors.json`, as expected at this stage.
- Parameter sweeps, scratch only (`/tmp/claude-0/review2/sweep.py`). Each
  solver ran on 200 random draws from its family's declared box, filtered
  to the declared constraints, and the family ✓ was applied to every trace.
  The nine families that branch or sit near a degenerate figure got 1,500
  more draws each. All 33 families passed every draw except
  `isosceles_perpendiculars_sum` (1 of 1,500; M10).
- Hand-picked boundary draws (`edge.py`):
  - `rectangle_point_squares`: P on each side, on a side's line produced,
    outside at every corner region, at the centre and at two corners (the
    corners fail, as the constraint excludes them).
  - `bisect_parallelogram_from_point`: E at the centre, on each diagonal
    and on it produced, at all four vertices, on each side, and outside in
    each direction.
  - `angles_about_point_four_right`: the produced line falling on a line.
  - The extreme ends of every ratio and angle range.
  All passed except where noted under S5.
- A lint over the bank (`lint.py`) looked for duplicate steps, results no
  later step uses, and lines produced only to mark a point that lies
  inside the unproduced segment.
- Every trace in the bank was read step by step (`show.py`), and every
  production used by the bank was read against Book I.

## Review 1's findings: status

| Finding | Status | Evidence |
|---|---|---|
| B1 square, rhombus, rectangle as parallelograms by definition | **Fixed** for square and rhombus | `_def_parallelogram_check` and `_I34` accept only `pg`, `rect`. `cop1889_9` s21–s27 now prove both pairs of sides parallel by I.28 (inline). The rectangle half of the finding is reopened in S1. |
| B2 `csc1874jan_4` assumes bisectors and O | **Fixed** | `c.I9` twice, produce, `g.mark` O (s1–s5). The meeting is recorded as presupposed (`requested_note`). ✓ requires O at the meeting of the bisectors (`construct: bisectors_meet`). |
| B3 three families traced on part of their box | **Fixed** | `rectangle_point_squares`: P off the lines of the sides, and P on a side's line (decision `rec.on_line`), with corners excluded and the reason recorded. `bisect_parallelogram_from_point`: E on a diagonal (the centre and the vertices included) or off both. `quad_bisectors_angle`: restricted to convex, with the reason recorded. All three pass the sweep and the edge draws. The corner exclusion is not yet in DOMAIN.md (S5). |
| B4 ✓ written by the trace author | **Fixed** | `_family_check` reads `hyp`, `goal`, `construct` and `forbid_rules` from families.json. It refuses givens that hold a `goal`, and it requires the given facts to equal `hyp` exactly. `main()` pops the solver's `goal`. |
| S1 `c.I3.on` reads "the greater" off coordinates | **Fixed** | `_want_I3_on` takes the fact. `cop1889_2` passes `arg:0` to it in each supposition. |
| S2 triangle propositions do not take vertices | **Fixed** | `with_triangles` for I.4, I.5, I.6, I.8, I.18, I.19, I.47 and I.48. |
| S3 instances off their declared parameters | **Fixed** | `csc1873aug_6` has and honours `mirror`. `cop1889_5b` draws R at QR, scaled with the figure. |
| S4 `supplements_of_same_angle_equal` range | **Superseded** | The family left the domain when COP 1888 3b was re-read. |
| S5 tools fold in a reading or a mark | **Partly fixed** | `c.I31` is split into `c.I31.line`, produce and mark, and `c.I3` takes its ray. `c.I11` still marks the meeting with another line, and new duplicate or misdescribed produce steps appear (S3). |
| S6 decisions not computed | **Partly fixed** | Recognition decisions exist in 4 families. See B1 and B2. |
| S7 cases stored as methods | **Fixed** | `case` field; `method` names the method. |
| M1 `ax.halves` on unequals | **Fixed** | `ax.halves_unequal`. |
| M2 `g.state` not in the stated base | **Fixed** | The docstring lists "state". |
| M3 `def.circle` from coordinates | **Fixed** | It requires `on`. |
| M4 `c.I12` point off the line | **Fixed** | |
| M5 `csc1873may_5` re-proves I.11 | **Open** | Still inline, although `c.I11` is now registered (M3 here). |
| M6 `def.rectangle` grants four right angles | **Recorded, but see S1** | |
| M7 numeric guard near the box edge | **Mostly fixed** | Relative tolerance. 1 of 1,500 draws still fails (M10). |
| M8 instructed constructions as givens | **Fixed for the two items named** | `ont1874_7` s1–s2, `cop1888_10b` s1. Other items of the same form still differ (M7). |
| M9 perpendicular as a right angle | **Fixed** | Both adjacent angles are hypotheses, with `hyp_note`. |

## Blocking

### B1. Decisions are computed under a rule narrower than the rules it cites

**Where.** `solve.py` module docstring, paragraph "Palette and decisions".
Its consequence shows in every trace: the only `decision` steps in the
bank are the 4 recognitions `rec.on_line` (×2), `rec.sector` and
`rec.between`.

**What the governing text says.**
- §7.16 rule 10: decisions are computed when the trace is written, "by
  §7.12 item 3 and §7.15 items 10 and 13 applied to the item's declared
  palette (and declared mask)".
- §7.12 item 3: "At each action site compute the menu: in-palette
  productions whose output matches the goal, with type-correct accessible
  bindings … Emit a choice when at least two options remain and the
  learner selects … Emit a recognition where the learner must locate or
  classify among display candidates; a forced or free pick among
  equivalent witnesses is none. Keep one trace per admitted method."
- §7.15 item 13: a pick is graded where it has a rival, meaning another
  card on the same menu that has a binding at that point and concludes a
  statement of the same kind. "Where the commit is the selected inference
  itself", the choice is still its own unit.
- §7.11 item 3: choosing a plan "is one decision".

**What is wrong.** The paragraph handles the recognition and
free-witness clauses of §7.12 item 3 correctly. It leaves out the rest:

- **(a) Inference sites are never given a menu.** The palette is
  declared full ("nothing is withheld"). Under it, almost every inference
  step has a rival.
  - At `ont1873a_6` (isosceles) s2, `I.5` on h1 concludes an equality of
    angles. `ax.trans` on h2 and h3, bindable at the same point, also
    concludes an equality of angles.
  - At `cop1889_5b` s7, `I.19` has rivals among the other rules that
    conclude an inequality.
  
  The paragraph neither computes these menus nor argues that no rival
  exists. Under §7.15 item 13 each such site is a choice, and Split will
  need it as a step to label.
- **(b) Method selection is not recorded.** The paragraph says "A choice
  between different arguments is a choice of method: each admitted method
  has its own trace." §7.12 item 3 asks for both in one item: emit the
  choice, and keep one trace per method.
  - `ont1873a_6` stores two methods (join BD, then I.5/I.6; join AC, then
    I.47). Neither trace records the choice between them, though the
    learner selects one at the first action.
  - The same holds wherever an admitted alternative exists (see
    "Methods"). Example: `ont1875_7`, where producing AB or producing CB
    both work on every instance.
- **(c) The palette is not declared per item.** §7.12 item 7 requires a
  mask to be "declared … enforced in the checker". Only
  `equiangular_is_equilateral` declares one (`forbid_rules: ["I.6"]`).
  Every other item's palette exists only as a sentence in a docstring, so
  the menus of (a) cannot be recomputed or checked.

**Fix.**
1. Declare each family's palette (full, or full minus a mask) in
   families.json next to `forbid_rules`.
2. At each inference step, compute the menu of §7.12 item 3 from the
   palette and the accessible bindings. Where the picked production has a
   rival in the sense of §7.15 item 13, record the choice with its options
   and the feature that settles it.
3. Where an item admits two methods, record the selection as a decision
   at the site where the methods part. The decision's options are the
   first moves of each method.
4. Restate the docstring paragraph with all three clauses.

If the step format of `procedure/README.md` cannot hold a choice whose
commit is the inference itself, write that up as a research question
(open question O4). A `decision` requires its result to be one of its
options, and an inference's result is a fact. Do not drop the choices.

### B2. Figure-settled branches with no recognition on the trace

**Where.** The docstring's own rule: "Where the figure itself settles which
argument applies … that is a recognition, stored as a `decision` step with
its options and the deciding feature." The following solvers choose
between different step sequences from the coordinates and record nothing:

| Solver | Branch taken from the figure, unrecorded |
|---|---|
| `two_isosceles_same_base` (`ont1874_6`) | U, V = which of C, D is farther from AB, so which of CD and DC is produced (`hc > hd`) |
| `isosceles_least_perimeter` (`ont1875_7`) | which side is produced, from the sign of `D_offset` |
| `square_secant_exceeds_diagonal` (`csc1873aug_6`) | whether the line cuts BC or DC (`mirror`), so whether I.16 is taken at D or at B |
| `parallels_equal_inclinations` (`cop1888_6ii`) | `first`: whether to argue from A's lines or C's lines, chosen before `rec.between` |
| `rectangle_point_squares` (`csc1874jan_6`), `_right_transfer` | `fig.same_angle` against I.13 with `ax.cancel`, from whether E is on the ray (P inside, or beyond a side) |
| `parallel_meet` (5 families) | whether CD is produced, from where the meeting falls |
| `bisect_parallelogram_from_point` (`ont1873b_7`) | whether EO cuts AB/CD or AD/BC (`P2, P4`) |

This breaks §7.16 rule 10 and §7.12 item 3: the learner must classify the
figure to know which steps follow. The stored instance is right in each
case, but another instance of the same family runs a different trace with
nothing on it saying why.

**Fix.** Give each branch a recognition step, as `rec.on_line` and
`rec.between` already do, with its options and its deciding feature, and
record the configuration in `case`. Where both branches are valid
arguments, as in `ont1875_7`, it is a choice of method (B1 (b)), not a
recognition.

## Should fix

### S1. The rectangle is granted the union of two definitions

**Where.** `_def_parallelogram_check` grants `rect` its parallel sides
under Simson's Book II Def. 1 ("a right-angled parallelogram").
`_def_rect_check` grants all four right angles under Book I Def. 30's
oblong ("all its angles right angles"), which does not make it a
parallelogram. It is used in `csc1874jan_6` s9–s12, and in the
on-the-line case's `def.rectangle` ×2 and `I.34` on `rect`.

**What is wrong.** Neither definition gives both. The module's own
principle is: "a figure kind carries only what its own definition says"
(review 1 B1). Under Book II Def. 1, the parallels and one right angle
are definitional, and each further right angle is one I.29 step and one
`ax.cancel`. Under Def. 30, the parallels are a theorem (as for the
square). The docstring's justification ("a teacher of the period reads the
definition as granting all four") cites the oblong, which is the
definition that does not grant the parallels.

**Fix.**
1. Name the edition whose definition the CSC-FA item is read in (DOMAIN.md
   lists the admissible ones), and grant exactly what that definition
   says.
2. If it is Book II Def. 1, let `def.rectangle` grant one right angle,
   and put the angle at D (s12) on the trace by I.29.int on AB ∥ DC.
3. If it is the oblong, let `def.parallelogram` refuse `rect`.

### S2. Lines a rule speaks of need not be drawn, and some are not

**Where.**
- Joins (`g.join`) are never inputs of later steps (`lint.py`: every
  `g.join` result is unused). No figure production checks that the lines
  it names are drawn objects.
- `ont1873b_7` never joins AC. Yet s2 bisects AC, s8 has "AC falls on the
  parallels AB and CD", s13 has "XY and AC cut at O", and s17 and s21
  split the triangles ABC and CDA along it.
- `cop1889_7b` never draws the parallel AF. `c.I31.line` gives only the
  point F, and `c.I11` (s3) meets the line "AF produced as needed" without
  drawing it. s12 then uses "between the same parallels BC and AF".
- The givens of several families omit lines the item names:
  - `csc1873may_5`: "a given straight line" AC (only A and C are given).
  - `ont1873a_6` (kite): the four sides of "a quadrilateral figure"
    ABCD, although s3 and s4 speak of the angles ABC and ADC.
  - `ont1873a_8` and `ont1875_6`: the sides of "a triangle" ABC, and in
    `ont1875_6` the line DE that the item draws.

**What is wrong.** §7.16 rules 1 and 3 put every base step on the trace.
A teacher does not accept "AC falls on the parallels" before AC is drawn.
Because no production reads the drawn objects, `check.py` cannot see a
missing join. That is how `ont1873b_7` passed.

**Fix.**
1. Add `g.join` A C to `ont1873b_7` and draw AF in `cop1889_7b`.
2. Put the lines each item names into its givens.
3. Then do one of two things:
   - Give the line-reading productions (I.15, I.27–I.29, I.37–I.39,
     `fig.area_split`, the triangle propositions) the drawn objects they
     read as inputs.
   - Or add a check that every segment a step's figure reading names is a
     given segment or the result of an earlier join, produce, tool or
     mark.

### S3. Folded, duplicated and misdescribed drawing steps

**Where.**
- `c.I11` (`_want_I11_meet`), used in `cop1889_7b` s3 ("from D draw DE at
  right angles to BC, meeting AF at E"). It still does the construction
  and the base step `g.mark` in one step, which is what review 1 S5 asked
  to split. `c.I31` (the meeting form) is still registered but unused.
- `parallel_meet` produces the second line whenever it is not a given
  segment, even when the meeting lies inside the segment:
  - `ont1873a_8` s5 and s10: "produce BC", twice, the same ray
    `{"ray": ["B", "C"]}` drawn by two commits. F and G both lie between
    B and C.
  - `ont1875_6` s3: "produce BC" (F lies between B and C).
  - `ont1873b_6` s4: "produce AG" (H lies between A and G).
  
  Each reason describes an act the learner does not need. Where the line
  was never drawn (S2), the step is really the drawing of the line.
- `ont1873a_8` s4–s7 and s9–s12 mark F and G on BC and restate the
  parallels through them. I.38 as registered accepts the parallel EK from
  s3 directly (`_I37_38` needs only two points of each line), so these 8
  steps serve nothing in the proof.

**What is wrong.** §7.16 rule 12 and rule 8's last paragraph require each
result to come from its own step. Rule 1 requires each reason to be the
step's purpose. Every superfluous step on the trace becomes a graded
commit at G10, so §7.16 rule 7 also applies: the gate must not demand
more than the method.

**Fix.**
1. Split `c.I11` into the perpendicular and `g.mark`, and remove `c.I31`.
2. In `parallel_meet`, join an undrawn line instead of producing it, and
   produce only when the meeting is beyond an end.
3. Draw each line once.
4. Drop the F/G marks from `ont1873a_8`, unless the auxiliary-parallel
   question of O5 is settled in favour of drawing them.

### S4. A false reason in `ont1875_6`

**Where.** `ont1875_6` s19 (I.26). Its reason says "AD equal to EF, the
sides opposite equal angles".

**What is wrong.** The equal angles are at A and D (DAE = CEF) and at D
and F (ADE = CFE). AD joins A and D, so it is the side *between* the
equal angles: I.26's first case, not its second. The production accepts
either case, so the check passes, but the reason teaches the wrong case.
§7.16 rule 1 requires a reason in the learner's terms. The guide will show
this reason (rule 6).

**Fix.** "… and the sides AD, EF, between the equal angles, equal: so AE
equals EC". Compare `ont1873b_7` s14, which states its case correctly.

### S5. Declared boxes that break DOMAIN.md's box rules

DOMAIN.md: "angles stop 1° short of a degenerate figure; ratios of lengths
are bounded by the length boxes; points the item calls 'any' or 'given' …
including its sides and vertices". These boxes do not follow it:

| Family | Box | What happens |
|---|---|---|
| `square_secant_exceeds_diagonal` | `BE_over_side` in (0, 1) | CF = side × (1/k − 1) is unbounded as k → 0, and tends to 0 as k → 1. A ratio of [1/5, 5] needs k in about [1/6, 5/6]. |
| `isosceles_perpendiculars_sum` | `AD_over_AB` in (0, 1) | AD/AB is unbounded below. The draws (1°, 0.001) and (89°, 0.999) fail the figure checks of I.29.ext and I.13 (points within EPS). |
| `perpendicular_shortest` | QR in [−0.8, 0.8] minus 0 | QR/PQ → 0 |
| `isosceles_least_perimeter` | `D_offset` ≠ 0 | BD → 0 |
| `kite_right_angles` | AC > AB | BC → 0 as AB/AC → 1 |
| `parallels_equal_inclinations` | C anywhere off the lines AB and AP | AC → 0, or C → line AB |
| `quad_sides_exceed_diagonals`, `quad_bisectors_angle`, `midpoints_line_parallel`, `parallel_bisects_other_side`, `isosceles_equal_to_triangle` | `simple_quadrilateral`, `convex`, `triangle`, `scalene` | No angle bound is stated, though the rule asks for 1°. |

`rectangle_point_squares` excludes the corners, with a sound reason (Post.
1). DOMAIN.md still says the box includes the vertices.

**Fix.** Bound each ratio by the length boxes, state the 1° angle bound in
each constraint, and record the corner exclusion in DOMAIN.md. Every bound
is then recorded as `restricted` at Translate, as DOMAIN.md already says
for the others.

### S6. Branch-free alternatives a solver could take are hidden by its choice of letters

**Where.** `bisect_parallelogram_from_point` always bisects AC (never BD).
`rectangle_point_squares` always draws the parallel to AD (never to AB).
`isosceles_equal_to_triangle` always builds on BC.
`isosceles_perpendiculars_sum` always drops the perpendicular from A
(never from B, which the item allows: "either extremity").

**What is wrong.** These are free picks among equivalent witnesses, which
§7.12 item 3 says are no decision, and that is right. But the trace does
not say that a pick was made. Its reasons read as if the letter were
forced, for example "bisect the diagonal AC at O". G10 will meet routes
that pick the other witness. Under rule 11 they match this trace only if
the trace says which letters are free.

**Fix.** Mark the free picks on the trace, for example by recording the
witness class in the step ("either diagonal"), so that conformance can
match the symmetric routes to this trace and does not count them as
untraced methods.

## Minor

- **M1. `I.32.quad` and `I.32.cor1` register one result twice.** Both are
  I.32 Cor. 1. `csc1874jan_4` s22 uses the first; `ont1875_5` s20 uses the
  second at n = 5. Split keys on production ids, so the same result
  becomes two step types. Use `I.32.cor1` at n = 4.
- **M2. `csc1874jan_4` s15–s17 and s19–s21 take three steps where one
  does.** Each is `ax.common`, then `ax.add`, then `ax.trans`. `ax.subst`
  on s14 with s9 gives "DAB is twice OAB" in one step. This is not wrong,
  but it adds graded commits.
- **M3. `csc1873may_5` still proves I.11 inline** (s2–s7: I.1, I.8, Def.
  10), although `c.I11` is now registered and other traces cite the
  constructions as tools. It runs to 80 steps; `cop1889_9` runs to 106.
  Both are correct. The grain is left to Split (note 40 F5, §7.17 item 2).
- **M4. Recognition options include impossible cases.**
  `angles_about_point_four_right`'s `rec.sector` lists "X_k B X_1"
  (`GBA`, `HBA`). X1 produced can never fall there, because each gap is
  under 179°. Either list it as a declared foil or drop it.
- **M5. Fixed scope figures.** `no_common_segment`'s supposition figure is
  hand-placed (angle CBD about 20.6°) whatever the instance (40° in the
  bank, 1°–179° in the box). Note 51 N1 allows this, but the interface
  must show this figure (note 51, "What this changes"). Deriving it from
  the instance where the supposition allows would keep the two figures
  alike. `cop1889_2`'s figures must differ from the instance, because the
  supposition contradicts its shape.
- **M6. Results that do not say what their reasons claim.**
  - `ont1873b_7`'s on-a-diagonal case (in sweeps) has a `fig.seg_sum`
    step ("E lies on the straight line AC, so the diagonal AC is a straight
    line through E") whose result is AE + EC = AC. Nothing uses it, and
    the fact that the line passes through E is checked only by ✓ on the
    coordinates.
  - `cop1888_3b_reentrant` s7 and `cop1888_3b_half_difference` s5 end
    with "so AE bisects the re-entrant angle" and "so EBA is half the
    difference". Neither is a fact on the trace (see O3).
- **M7. Instructions of the same form are treated three ways.**
  - "AD be joined" (`cop1888_10b`) is a trace step.
  - "If any point P be joined to A, B, C, D" (`csc1874jan_6`) and "the
    middle points … are joined" (`cop1889_9`) are givens.
  - "perpendiculars DE and DF be let fall" (`ont1873b_6`) are givens with
    hypotheses.

  Nothing governs the reading of a hypothetical instruction (review 1 M8
  tied it to Translate). State one rule in DOMAIN.md and apply it.
- **M8. Two names for one point.** In `bisect_parallelogram_from_point`
  with E on a side (v = 0 or 1, u = 0 or 1, inside the box), s5 marks X
  where EO meets AB, and X coincides with E. A teacher writes "X is E".
  Recognise the case (`rec.on_line` on the sides) and use E.
- **M9. The docstring's count.** "One bank problem per sampled item part"
  is not accurate: there are 25 parts and 33 problems, one per family. The
  Lowres readings of `angles_on_one_side_two_right` and
  `angles_about_point_four_right` share their problems with the Law
  readings. Say "one per family".
- **M10. The numeric guard still fails 1 draw in 1,500.** In
  `isosceles_perpendiculars_sum` at base angle 88.6° and AD/AB 0.91,
  s27 (I.13) is reported false in the figure. The proof is unaffected.
  Tighten the tolerance, or bound the box as in S5.

## Open questions (nothing governing settles them)

- **O1. §7.12 item 4 against `cop1888_3b_supplemental`.** The item's
  requested result (Casey's Cor. 1, "the sum of two supplemental angles is
  two right angles", read as two angles whose outer arms make one straight
  line) matches I.13's conclusion and premises. Read literally, item 4
  makes I.13 an obligation and forbids citing it. That would forbid the
  trace's only step. The item says "having proved this proposition, prove
  also its corollaries", which points the other way. Item 4 speaks of a
  *generated* item, and this one is sampled. Nothing says whether part
  (a)'s proof lifts the obligation. Research it before Split. If I.13 is
  forbidden here, the reading's family needs a trace that reproves it.
- **O2. What "Assuming Proposition XXXII" admits (`ont1875_5`).** The
  trace cites I.32 Cor. 1 as one production (s20). That is Simson's own
  proof of Cor. 2 ("by the foregoing corollary"). But the item assumes
  only the proposition. Whether Cor. 1 is inside the assumption depends
  on the admissible editions, Lowres among them, the edition that made the
  part non-reproducing. It is a domain question (H4 (d)), not a trace
  one. If Cor. 1 is outside, it must be deduced on the trace from I.32 and
  I.15 or I.13.
- **O3. Re-entrant angles and differences in the Casey readings.**
  `bisector_bisects_reentrant`'s goal is BAE = CAE. The reading says AE
  bisects the re-entrant angle, which also needs that angle to be made up
  of BAE and EAC. Book I's magnitudes in `productions.py` have no angle of
  two right angles or more, so that fact cannot be stated. Likewise
  `half_difference_of_supplements` states the sum form. Decide, from
  Casey's 1885 definitions, whether the reading needs a re-entrant-angle
  magnitude. Until then, record the weakening in families.json.
- **O4. A choice that is its own inference.** §7.15 item 13 has the pick
  committed as the inference itself. `procedure/README.md` has `decision`
  steps whose result is one of their options, which an inference's result
  (a fact) is not. B1 (a) needs a format for this. It is a procedure
  question for `docs/theory/` and must not be settled by convention.
- **O5. I.38 with a common vertex.** `ont1873a_8` draws two auxiliary
  parallels so that I.38's "between the same parallels" holds literally.
  Many period texts (riders after Todhunter) cite I.38 for triangles on
  equal bases with a common vertex without drawing the parallel. Whether
  the production should require the drawn parallel, which costs 2 or 4
  commits per use, is a content question for the editions. In either case
  the marks F and G are not needed (S3).

## Each trace

"Box" is whether the stored method, as `solve.py` writes it, passes ✓ on
the whole declared box (sweeps and edge draws above).

| Problem | Family | Teacher verdict on the drawn instance | Box covered | Notes |
|---|---|---|---|---|
| cop1888_10b | square_on_hypotenuse_angles | accept (join AD; I.32 twice) | yes | |
| cop1888_3b_about | angles_about_point_four_right | accept (produce one line; I.13 on each side) | yes, including the "on a line" case | M4 |
| cop1888_3b_bisectors | bisectors_of_supplements_right | accept (I.13, halves) | yes | |
| cop1888_3b_common_segment | no_common_segment | accept (Casey's argument; note 52 supposition) | yes | M5 |
| cop1888_3b_half_difference | half_difference_of_supplements | accept (sum form) | yes | M6, O3 |
| cop1888_3b_intersecting | intersecting_lines_four_right | accept (I.13 twice) | yes | |
| cop1888_3b_one_side | angles_on_one_side_two_right | accept (I.13, then the angle split in turn) | yes | |
| cop1888_3b_reentrant | bisector_bisects_reentrant | accept for BAE = CAE | yes | M6, O3 |
| cop1888_3b_supplemental | supplemental_angles_two_right | accept (I.13 restated, 1 step) | yes | O1 |
| cop1888_6ii | parallels_equal_inclinations | accept (I.29, I.28; joining line beyond) | yes (3 cases) | B2 (`first`), S5 |
| cop1889_2 | equiangular_is_equilateral | accept (I.6's argument twice, without I.6) | yes | M5 |
| cop1889_3b | sss_equal_in_every_respect | accept (I.8, then I.4) | yes, mirror included | |
| cop1889_5b | perpendicular_shortest | accept (I.17, then I.19 "from this") | yes | S5 |
| cop1889_6b | square_opposite_sides_parallel | accept (I.28 twice) | yes | |
| cop1889_7b | isosceles_equal_to_triangle | accept once AF is drawn | yes | S2, S3 (`c.I11`), S6 |
| cop1889_8 | bisecting_diagonals_parallelogram | accept (I.15, I.4, I.27 twice) | yes | |
| cop1889_9 | square_midpoint_squares | accept (review 1 B1 fixed: I.28 inline; I.33, I.36, I.47; twice the square) | yes | M3 (106 steps), Methods |
| csc1873aug_5b | rhombus_opposite_angles | accept (I.8 on each diagonal) | yes | |
| csc1873aug_6 | square_secant_exceeds_diagonal | accept (I.16, I.17, I.19) | yes, both sides | B2 (`mirror` unrecorded), S5 |
| csc1873may_5 | square_on_diagonal | accept | yes | S2 (AC not given), M3 |
| csc1873may_6 | quad_sides_exceed_diagonals | accept (I.20 four times, halves) | yes, re-entrant included | S5 |
| csc1874jan_4 | quad_bisectors_angle | accept (review 1 B2 fixed) | yes (convex, recorded) | M1, M2, S5 |
| csc1874jan_6 | rectangle_point_squares | accept, subject to the definition (S1) | yes (corners excluded, with reason) | S1, B2, M7, S6 |
| ont1873a_6 | kite_right_angles | accept, both methods | yes | B1 (b), S2 (no sides), S5 |
| ont1873a_7 | trapezium_midline_halves | accept (I.38 twice, area split) | yes | |
| ont1873a_8 | midpoints_line_parallel | accept, with superfluous steps | yes | S2, S3, O5 |
| ont1873b_6 | isosceles_perpendiculars_sum | accept (parallel through D; I.26, I.34) | yes, except ratio extremes (S5) and 1/1,500 numeric (M10) | S3, S6, M7 |
| ont1873b_7 | bisect_parallelogram_from_point | **accept once AC is joined** | yes (centre, diagonals, vertices, sides, outside) | S2, B2, M6, M8, S6 |
| ont1874_6 | two_isosceles_same_base | accept (I.8, I.4, Def. 10) | yes (both heights) | B2 (U/V) |
| ont1874_7 | right_triangle_cut_off | accept (cut-off and join on the trace; I.5, I.32) | yes | |
| ont1875_5 | exterior_angles_four_right | accept (Simson's proof via Cor. 1) | yes (n = 3–12, convex) | M1, O2 |
| ont1875_6 | parallel_bisects_other_side | **accept once the s19 reason is corrected** | yes | S2, S3, S4 |
| ont1875_7 | isosceles_least_perimeter | accept (reflect C in BD's line; I.29, I.4, I.20) | yes (both sides of B) | B1 (b), B2, S5 |

On checking:
- Every step's result follows from its inputs by its production: `check.py`
  confirms this mechanically.
- I re-read by hand the productions the bank uses: I.4, I.8 and I.26 with
  their correspondences, the I.27–I.29 configurations, I.33, I.36, I.37 and
  I.38 with their bases and parallels, the area splits, `ax.subst` and
  `ax.cancel` on sums, and the note 51/52 supposition steps.
- Every last step states the family's goal. ✓ reads that goal from
  families.json.
- Every reason I read is true of its figure except `ont1875_6` s19 (S4)
  and the produce reasons of S3.
- The suppositions (`cop1889_2` ×4, `cop1888_3b_common_segment`) conform
  to note 51 N1–N4 and note 52 P1–P4. `arg:0` is used in each (`c.I3.on`,
  I.13 with the positional fact), each ends in `ax.absurd`, and each
  result is `["not", supposed]`.

## The productions

They were checked against Book I (Simson's text and its period readings)
and against the module docstring's promise that a rule which needs where
points lie gets the points and checks them.

- **Sound as registered:**
  - the triangle propositions, now with their vertices (I.4, I.5, I.6,
    I.8, I.18, I.19, I.47, I.48);
  - I.13 (including note 52's positional input), I.15, I.16, I.17, I.20,
    I.26, I.27, I.28.int, I.28.ext, I.29.alt, I.29.int, I.29.ext, I.30,
    I.32.ext, I.32.sum, I.33 ("towards the same parts" checked), I.34
    (`pg`, `rect` only), I.35/I.36, I.37/I.38, I.39/I.40 ("on the same
    side" checked);
  - `def.right`, `def.circle` (`on` required), `def.square`,
    `def.square_from` and `def.parallelogram_from` (convexity checked),
    `def.rhombus` (`rh` and `sq`, both equilateral by Defs. 30 and 32);
  - the axioms, with `ax.halves_unequal` now separate;
  - `ax.absurd` (registered as a contradiction) and `ax.not_unequal`;
  - the tools `c.I1`, `c.I3`, `c.I3.on` (fact required), `c.I9`, `c.I10`,
    `c.I12` (point off the line) and `c.I31.line`.
- **Stronger than one definition:** `def.rectangle` together with
  `def.parallelogram` on `rect` (S1).
- **Folds a base step:** `c.I11` (S3). `c.I31` is unused and should go.
- **Does not see drawn objects:** every line-reading rule (S2).
- **Duplicate key:** `I.32.quad` / `I.32.cor1` (M1).
- `lem.equal_squares` (equal squares stand on equal lines) is used by
  Euclid in I.48 without proof, and the period accepted it. `ax.common`
  and `ax.whole_part_sum` read Axiom 9 on an equality of sums, which is
  acceptable.
- Base (note 43): `BASE` is exactly the six productions with a gesture
  (join, circle, produce, mark, point, state), and `READERS` is empty.
  This is consistent with the docstring.

## Methods (§7.16 rule 11)

Only `kite_right_angles` stores two methods. Rule 11 binds admitted
routes at G10, not this step. But the methods a teacher of the period
would accept, and that a route search will find, are:

- `isosceles_least_perimeter`: produce CB instead of AB (valid on every
  instance; see B1 (b) and B2).
- `midpoints_line_parallel`: produce DE to F with EF = DE, then I.4, I.27
  and I.33 (review 1). Or I.38 without the drawn parallels (O5).
- `square_opposite_sides_parallel`: I.28 in its exterior-angle form (the
  form part (a) of the same question sets), or the diagonal with I.8 and
  I.27.
- `two_isosceles_same_base`: bisect AB at E, then I.8 in both pairs
  (review 1).
- `perpendicular_shortest`: I.16 or I.32 in place of I.17, both still
  ending in I.19.
- `square_midpoint_squares`: show EFGH is a square, then that each square
  on its sides equals EFGH and that EFGH is half ABCD (the corner
  triangles). This is much shorter than 106 steps.
- `square_on_diagonal`: the perpendicular at O by `c.I11` instead of I.1
  and I.8 inline (M3).
- `parallel_bisects_other_side`: through C draw the parallel to AB meeting
  DE produced, then I.29, I.26 and I.34. Or the area argument by I.38,
  I.39 and I.40.
- Symmetric witnesses that should match the stored trace rather than
  count as methods (S6): the other diagonal (`bisect_parallelogram`), the
  parallel to AB (`rectangle_point_squares`), the other base
  (`isosceles_equal_to_triangle`) and the other extremity
  (`isosceles_perpendiculars_sum`).

## Order of fixes

1. **B1 first.** It changes what a trace is (the choice steps and the
   palette declaration) and may need the research note O4. Every trace is
   then rewritten with its menus.
2. **B2 and S6** in the same pass of `solve.py`.
3. **S2 and S3.** Draw what each item names and what each rule reads; make
   the productions or `check.py` see the drawn objects.
4. **S1, S4, S5.** S5 changes the domain, so record it in DOMAIN.md.
5. Rerun `solve.py` and review again before Split.
6. Settle O1–O3 from the editions, alongside the work above. O1 and O2
   can change a trace.

## Response (2026-11-26)

Every finding was addressed in one pass of `solve.py`, `productions.py`,
`families.json`, `forms.json` and the shared `procedure/check.py`.

| Finding | What was done |
|---|---|
| B1 (a) | [Note 54](../../../docs/theory/54-choices-at-inference-sites-resolution.md): a pick is a field `pick: {goal, menu}` of the inference step, keyed `pick:<goal>:<rule>`. `tools/menus.py` computes every menu from the family's palette and what is accessible at the step, and `solve.py` runs it. The search binds inputs lazily (a production run on a partial tuple fails or names the input it reads next), which is exact; every menu in the bank is complete. `check.py` checks the form and fails on an incomplete menu. Productions whose rivals were costly to exclude read their inputs in the order that fails first (I.26, I.27, I.28, I.29, I.33, I.36, I.38, I.39), and I.30 and I.36 now take the points their parallels are written with in the order written, each once. |
| B1 (b) | Note 54 C4: a `plan` production (role `choose`). `kite_right_angles` and `isosceles_least_perimeter` (now two methods, producing AB or CB) begin each trace with the same plan decision. |
| B1 (c) | Every family declares `palette` (`full`, `mask`). `forbid_rules` is gone; the checker refuses a masked rule, inside suppositions too. |
| B2 | Recognitions on every branch: `rec.between` (which of C, D is nearer AB), `rec.on_line` (F on DC or BC produced), `rec.inside` (C inside BAP, in the opposite angle, or neither; the argument is read from C's lines only in the second case), `rec.ray` (each `_right_transfer`), `rec.meets` (where a drawn line meets another: which way, and between the ends or beyond one), `rec.sector` and `rec.on_line` (which sides EO cuts; E itself on a side, M8). `least_perimeter`'s side is a method choice; inside each method `rec.side` settles the angle argument. |
| S1 | The editions define "rectangle" two ways (`search/rectangle.tsv`), so the item has two readings at ½ weight each: `rectangle_point_squares` (a parallelogram with one right angle; the others by I.29) and `rectangle_point_squares_oblong` (four right angles; the parallels by I.28). `def.rectangle` and the `rect` kind are no longer used. |
| S2 | `productions.figure_findings`, called by `check.py`: every straight line a fact speaks of is drawn (a given segment, a join, or a line produced) by the time the fact is used. Constructions give a point and a fact; the line through it is drawn by a base step. Kite, triangle and diagonal sides are given where the item names them; AC is joined in `ont1873b_7`; the parallels and the triangle sides are drawn where used. |
| S3 | `c.I11` gives the perpendicular's point only; meeting another line is `rec.meets`, a drawing and `g.mark`. `c.I31` is removed. Lines are joined, or produced only beyond an end, and drawn once. `ont1873a_8` draws its two parallels and marks nothing more (O5). |
| S4 | Reason corrected ("between the equal angles"). |
| S5 | Ratios bounded by the length boxes and the 1° bound stated in each family named; the corner exclusion is in DOMAIN.md. |
| S6 | A step that commits a free pick names its class in `free` (README step format; `check.py` checks it is named). |
| M1, M2 | `I.32.quad` removed; `I.32.cor1` at n = 4 with `ax.cancel`. Each "twice" is one `ax.subst`. |
| M3 | Left to Split (§7.17 item 2), as the review says. |
| M4 | The impossible option is dropped. |
| M5 | Kept: note 51 N1 allows a fixed scope figure, and the interface shows it. |
| M6 | The unused `fig.seg_sum` is gone; the two reasons say only what the step states (and O3). |
| M7 | One rule in DOMAIN.md: a construction the hypothesis states is given; one the item tells the learner to make is on the trace. `cop1888_10b`'s "AD be joined" is now given. |
| M8 | Done with B2. |
| M9 | Docstring: one problem per family. |
| M10 | The perpendiculars box is bounded (S5); the sweep result is below. |
| O1, O2 | [Note 55](../../../docs/theory/55-granted-results-and-obligations-resolution.md): a result the item grants by name is a premise, not a §7.12 item 4 obligation, and a grant covers only what it names. The I.13 corollary families record `granted: I.13`. `exterior_angles_four_right` grants I.32 only, masks I.32 Cor. 1 and finds the interior angles by I.32 in the triangles on the diagonals from one corner. |
| O3 | Casey (1885) Def. X defines the re-entrant angle as the larger angle of the legs. The two families record in `goal_reading` how their requested results are stated (equal parts; the sum form). |
| O4 | Note 54. |
| O5 | The parallels are drawn; F and G are not marked. |

**Sweeps after the fixes.** 19 families were drawn uniformly from their
boxes (300 draws each; 200 for the three angle-sum families), and every
draw's trace was required to pass the family checker and the figure check
(§7.16 rule 1). The first sweep found two families that fail on part of
their box:

- `isosceles_perpendiculars_sum` failed 136 of 300. The feet of the
  perpendiculars, and the foot from the vertex, can fall on a side produced
  beyond C. The given figure now draws the side produced when the
  hypothesis's foot lies there, and the trace recognizes (`rec.ray`) where
  the constructed foot falls and produces the side when it must. The box
  is unchanged.
- `two_isosceles_same_base` failed 1 of 300, with the two vertices
  0.001 apart. The constraint is now the box rule's ratio bound (CD at
  least a fifth of AB).

On the rerun, both pass 300 of 300 and the other 17 are unchanged (all
draws pass).
