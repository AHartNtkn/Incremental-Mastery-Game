# Build log: judgment calls

The calls made in building the current skill bag that no document settled by itself, each with what
settles it now. The log of the build retired on 2026-11-26 is in git history.

1. **Every composite family is a problem of D, not a skill.** Each traced family added no unit over
   the skills it calls, so none is a node (the project lead's ruling of 12-07 00:18; note 147 C2).
2. **A statement with separable cases is one skill per case.** The angle-side-angle and
   angle-angle-side cases of one proposition are two productions; a step names the statement and the
   case its inputs satisfy is applied (`productions.CASES`, `tools/trace.py`).
3. **A pick is tested both ways.** Each pick unit's definition (skills.json) states both outcomes and
   its rivals, the step library's cards that can conclude the kind it is picked for (P §7.15 item 13;
   `tools/definitions_hook.py`); the problems
   the problem side writes for it hold sites of both outcomes, the negative committed by `pick.not`
   (note 149). Its written anchor isolates the atom for the split (P step 4) and is the item `dag.py`
   reads the atom's edges from; it shows the positive outcome only, and like every problem examined
   to find skills it is never posed (design A5): what a player meets is the problem side's set.
4. **Where a step is applied is a skill.** Every base gesture and every proposition, taught
   construction or lemma whose result a later one reaches carries `aux: {for, at}` (`tools/purposes.py`),
   keyed `aux:<step>`: one rule, whose argument is the step it is for, makes every such choice (note 151
   §4), so what it is for goes into the reason, the anchor and the definition's list of targets, not the
   key. A join that only draws a taught construction's own line is not a choice. Each such skill is
   posed by the occurrence whose slice holds the fewest other skills, and comes after only its own
   operation where that is not base; the rest of that slice is the anchor's own prerequisites
   (`beyond`), not edges (note 147 §4, Edges).
5. **Supposing the contrary is posed with its argument** (checker `suppose`), by the supposition
   holding the fewest other skills; it has no edges, as in item 4.

6. **A property of a notion that a solution needs is proved on the trace, unless it is a statement of
   Book I** (design A6). The productions are Euclid's statements: I.32's corollaries were added in
   Simson's edition from Proclus (Heath on I.32), so the four-angle sum is proved where it is used
   (`tools/solve.py` `quad_angle_sum`), and I.5's second conclusion is a production (`I.5.under`). That
   the greater straight line has the greater square, and the converse, is proved on every trace that
   needs it (`greater_square`, and `greater_line` by supposing the contrary). The rectangle contained by
   two lines is read as Euclid reads it in II.3 ("for it is contained by AB, BE, and BE is equal to BC"):
   `def.II.1` takes the equalities that carry one side to another, so no separate lemma stands. Arcs are
   compared by `ax.coincide.arc`, Common Notions 4 and 5 applied by superposition as I.4's proof applies
   them.

7. **A meeting of two straight lines beyond both drawn lines is Postulate 5's.** The figure shows a
   meeting only where it falls on one of the two finite straight lines; beyond both, the order of the
   drawn points does not imply it, so it is proved by `post.5` as Euclid proves it in I.44 (note 157).
   Π holds Postulate 5 and Definition 23. `ax.whole_part_seg` is applied by no trace or sketch, so it
   is not a skill (`dag.json` `unused_productions`). Definition 23 closes ten of the screen's sketches,
   and the sampled family `perpendicular_off_the_middle` traces it, so it is a skill; its pick stays open
   until a trace shows it among rivals. It reads the point on each parallel
   as every incidence is read, and takes no stated line, since a supposition's steps read positions and
   never take them as inputs (note 157 R4).

8. **A step on a denied denial is posed after the supposition that brings it** (anchor family `after`):
   no statement of the domain states a double denial, so every use of `ax.not_not` follows the
   supposition of a denial, and its anchor is that supposition taken whole and then the step. Supposing
   is its prerequisite, as it is for a step posed inside the supposition it closes (item 5).

9. **A construction's given straight lines are drawn before it** (`productions.GIVEN_LINES`, read by the
   figure check and the step builder's replay): Euclid's enunciations speak of a given finite straight
   line, given straight lines, a given angle and a given figure, so the construction speaks of them and
   they are on the figure (§7.16 rule 1). The route search found its first candidate here (`c.I10` on
   two points with no line between them); no stored trace breaks the rule.

10. **The route search runs on Book I** (note 158; `tools/routes_hook.py`): its `apply` applies a
    production as the step builder does, reading with no margin, so its results include every result the
    builder gives (it reproduces each of the bank's top-level stored steps). Each of the 276 gates'
    searches reaches the limit of 20,000 moves with no shortcut, so every node stays provisional
    (`procedure/routes.json`). A finished search would still certify nothing while a gate's mask allows a
    step that takes a place from a continuum (`FREE`) or the traces open suppositions, which the search
    does not.

11. **What job 2 solves, and how far** (settled 12-09 from DOMAIN's trace test and P step 2). (a) Every item
   in `procedure/domain/collect/solve_these.json` is in D: the trace test admitted it, and for an item whose
   known solutions cite later books the model test (note 141) shows a solution from Book I alone exists. So
   every item gets one, from Book I alone. A result of a later book that it needs is proved inside it from
   Book I, as a lemma in `procedure/tools/lemmas/` written once and used as one step with its own solution
   beneath (P step 2). Length is no reason to leave an item unwritten. An item for which no Book I route is
   found is written up as a precise problem (CLAUDE.md, "State the problem first"), never skipped. (b) An
   item whose statement itself asserts a ratio, a proportion or similarity, asks to compute a number, or
   asks only to define or state something is out of D (DOMAIN, "An item is out"). Its presence is a
   collection error: job 2 lists its id and the DOMAIN clause in `procedure/solutions/to_collection.json`
   and writes no solution for it. (c) A solution reaches
   everything the item asks, under every hypothesis it states and in every configuration its figure can
   take: where the steps differ with the configuration (an angle acute, right or obtuse, a point within or
   without), each configuration is its own trace, on its own figure, opening with the step that recognises
   it, since a step left out is a skill that may never be found (P step 2). A trace under another of the
   item's hypotheses (alternatives, a converse, a locus's other direction, each case of a classification) carries its own givens and goal (`t.goal`;
   `tools/build.py` records them). A boundary configuration (a right angle between acute and obtuse, a
   point falling on a line or circle) is one of these when the item allows it and its steps differ: a figure
   is read exactly only from stated data, so its trace states the boundary as a given. A configuration the
   item's data rule out, one a letter swap of a written trace gives, or one whose steps are a written
   trace's with some left out (it needs no step, choice or order of steps that no written trace has) needs
   no trace; where the item asks
   when its construction is possible, the limit is proved, not stated.

Open: the keys the domain screen bounds that are neither units nor shown absent, which the dag stage
writes into dag.json (`open_keys`, with `complete` false while any remain): the five picks note 134 C10
discusses; `ax.not_not`'s pick, open until a trace concludes through a double denial a kind with a rival;
Definition 23's pick (item 7); and two where-steps, I.25 and I.43, whose every traced use has only the one binding where it
is made, so no trace yet shows the choice (note 147 §4; I.43's witness to trace is the sampled statement
note 134 C7 names). The 67 parts the model test admits have no bound on their pick and where-to-apply
keys until each has a written solution (note 134 C9; `dag.json` `unscreened_parts`). Whether a supposition and
the steps that close it can be ordered as the uses rule says is open (note 156 §3). Ten solvers fail on
some figures near their boxes' edges (`tools/sweep.py`, n = 20; `sweep.json`): equilateral_parallelogram_greatest,
isosceles_equal_to_triangle, parallelogram_inner_triangle_less, parallelogram_rectangle_base_altitude,
quad_bisectors_angle, rectangle_point_squares, rectangle_point_squares_oblong,
rhombus_greatest_given_diagonals, squares_sum_constant_circle and two_triangles_half_parallelogram. In
most, a point the method must construct falls within the margin of another point or line in figures
the box keeps (most are near-flat parallelograms), and the method has no free choice that moves it;
in quad_bisectors_angle the two bisectors meet beyond both drawn lines where no parallel is held, and
the proof that the half-angles fall short of two right angles is not written. Note 64 J6 then asks for a
case of the method or another method; triangles_parallel_through_diagonal, parallelograms_on_two_sides
and square_equal_to_figure were fixed that way (methods through the halves of parallelograms, which
construct no meeting point near another, and the choice of side).

For the problem side, when it starts on this bag: (1) `procedure/faces.json` came in with the problem
side's port (7b3d682a) and no tool or stage reads or writes it; declare it in a stage or delete it.
(2) A pick's definition in `skills.json` carries `rivals`, the step library's cards that can conclude
the needed kind, in place of the sample's union `menu`, and a where-step's definition no longer lists
`for` (its range is every step its product can serve); a tool that read the old fields reads these.
