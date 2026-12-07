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
   (note 149). Its written anchor isolates the atom for the split (P step 4) and shows the positive
   outcome only; it is not the gate a player meets.
4. **Where a step is applied, and what for, is a skill.** Every base gesture and every proposition,
   taught construction or lemma whose result a later one reaches carries `aux: {for, at}`
   (`tools/purposes.py`), keyed `aux:<step>:<what it is for>` (note 147 §4). A join that only draws a
   taught construction's own line is not a choice. Each such skill is posed by the occurrence whose
   slice holds the fewest other skills.
5. **Supposing the contrary is posed with its argument** (checker `suppose`), by the supposition
   holding the fewest other skills.

Open: completeness of the sample under note 134 is not established for the where-to-apply keys,
which no screen yet reads; the lemma that the greater straight line has the greater square is a step
Book I neither states nor uses, and its proof is not yet on the traces.
