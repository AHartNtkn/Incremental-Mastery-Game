# Build log: judgment calls

The calls made in building the current skill bag that no document settled by itself, each with what
settles it now. The log of the build retired on 2026-11-26 is in git history.

1. **Every composite family is a problem of D, not a skill.** Each traced family added no unit over
   the skills it calls, so none is a node (the project lead's ruling of 12-07 00:18; note 147 C2).
2. **A statement with separable cases is one skill per case.** The angle-side-angle and
   angle-angle-side cases of one proposition are two productions; a step names the statement and the
   case its inputs satisfy is applied (`productions.CASES`, `tools/trace.py`).
3. **A pick is tested both ways.** Each pick unit's definition (skills.json) states both outcomes and
   the union of the menus at which any worked solution makes the pick (P §7.15 item 13); the problems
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

Open: the keys the domain screen bounds that are neither units nor shown absent, which the dag stage
writes into dag.json (`open_keys`, with `complete` false while any remain): five picks note 134 C10
discusses, and two where-steps, I.25 and I.43, whose every traced use has only the one binding where it
is made, so no trace yet shows the choice (note 147 §4; I.43's witness to trace is the sampled statement
note 134 C7 names); and six solvers that fail near their boxes' edges
(`tools/sweep.py`, n = 20): equilateral_parallelogram_greatest, parallelogram_inner_triangle_less,
parallelogram_rectangle_base_altitude, rhombus_greatest_given_diagonals,
squares_sum_constant_circle and two_triangles_half_parallelogram. In each, a point the method must
construct falls within the margin of another point or line in figures the box keeps (most are near-flat
parallelograms), and the method has no free choice that moves it. Note 64 J6 then asks for a case of the
method or another method; triangles_parallel_through_diagonal, parallelograms_on_two_sides and
square_equal_to_figure were fixed that way (methods through the halves of parallelograms, which construct
no meeting point near another, and the choice of side).

For the problem side, when it starts on this bag: (1) `procedure/faces.json` came in with the problem
side's port (7b3d682a) and no tool or stage reads or writes it; declare it in a stage or delete it.
(2) A pick's definition in `skills.json` carries `rivals`, the step library's cards that can conclude
the needed kind, in place of the sample's union `menu`, and a where-step's definition no longer lists
`for` (its range is every step its product can serve); a tool that read the old fields reads these.
