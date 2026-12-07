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

6. **A step Euclid takes without proof is a production; a step he neither states nor takes is proved
   on the trace that needs it.** That rectangles contained by equal lines are equal is taken tacitly
   throughout Book II (Heath on II Def. 1), as I.48 takes the squares on equal lines, so it is a
   production (`lem.rect_of_equal`). Comparing arcs by applying circle to circle is III Def. 1 applied
   by superposition, Book I's own primitive (I.4), so `def.III.1.arc` is a production. That the
   greater straight line has the greater square, and the converse, Euclid neither states nor takes,
   so every trace that needs them carries the proof (`tools/solve.py` `greater_square`, and
   `greater_line` by supposing the contrary).

Open: picks the sample is known to hold that no trace has yet (note 134 C10, seven keys at the last
count), and solvers that fail near their boxes' edges (`tools/sweep.py` over every family).
