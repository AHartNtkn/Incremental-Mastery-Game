# 147. When a combination is a skill

**Status:** rule (Claude, 2026-12-07), carried into P §7.13 item 1 and §7.15 item 1 and built in `procedure/dag.py` (C2). The project lead, asked what "doing several skills together" meant, chose "Only combinations needing something new" (12-07 00:18 UTC; design.md "Words used in this file", Skill). Governs: which composite nodes a bag teaches; what a composite skill's definition is. §4 (the key of a choice of where to apply a step) is built in Book I's `tools/purposes.py`.

**The question.** `procedure/dag.py` makes one node per traced family (its clause C2) and gives
it as components every unit on its route (C6). A family whose route adds no unit over the nodes it
calls is still a node: §7.15 item 1 allows "a node with no new unit ... when its gate's scored
claim is that combination". On Book I (2026-12-07, 218a2bb4) every one of the 98 composite nodes
adds no unit, each is exactly one traced sampled problem, and an independent review found three
failures that follow from that:

- **Leaps.** For 97 of the 98, the largest atom set of any node below it is 2 to 66 atoms short of
  its own (median about 10). P §7.3 step 5 (fill gaps) was never run.
- **The definition is the sampled problem.** skills.json carries the family's declaration as the
  skill's definition; its problems are "the family's figure in its declared parameters", which for
  a proof is the sampled problem with its points moved. Locked: "Problems examined to find skills
  are never posed."
- **The bag is a function of the sample.** Tracing one more in-scope problem adds a node even when
  it adds no unit; Book I has 6,454 in-scope parts untraced against 100 traced.

Which combinations does a bag teach, and what defines one?

## 1. What the texts fix

- Locked, how skills are found: "Every skill a learner must master ..., each one something a
  learner can fail on its own"; "A step is its own skill when some problem needs it while everything
  else in that problem is already held."
- Locked, the graph: "A skill is anything a learner can get wrong on its own: an operation,
  recognising that a move applies, choosing between moves, or doing several skills together." "It is
  a fact about the subject ... the same for everyone." Reproducible: "Given the same problems and
  solutions, anyone following the procedure gets the same skills and the same graph."
- P §7.3 step 6: "A stage is a set of bank problems with the same atom set. Every DAG node is one
  skill with one new unit." Proposition 9(c): a problem with I(q) = ∅ carries no content of its own.
- P Theorem 4: under (T) faithful traces, (Bs) and (H) identical elements, a learner with recall r
  on every atom answers q with probability at least g_q + (1 − s_q − g_q) r^|A(q)|; "there is no
  problem in D that a learner who has mastered every node fails for want of a skill".
- P §7.1 and §7.4's table: the composition effect ("can do the parts, can't do the whole") is
  explained by an integrative atom, "a step in the composite's trace that is in none of its parts'
  traces", which the bank's traces must record; a missing one is a violation of (T).
- design.md A6, the project lead (11-25 00:54): "the apparent usage of other kinds of edges points to
  a trace deficiency". §7.13 item 5 applies the same reasoning to edges.

## 2. Result

**C1. A combination is a skill exactly when it needs a step beyond its parts.** Let a problem q's
atoms be held. If the learner can still fail q for want of skill, then under (T) q's trace contains
a step in none of its parts' traces, its integrative atom, and that atom is the skill (Theorem 4;
the composition effect row of §7.4). If no such step exists, a learner holding every part fails q
only by slip or forgetting, so by the locked definition the combination is not something they "can
fail on its own". "Doing several skills together" is therefore a skill through its integrative step,
which P already makes a unit (§7.3 step 6: "Every integrative atom is taught by the stage whose
problems first contain it"). A combination that seems to need more than its parts, with no
integrative step on its trace, is a trace deficiency, found and recorded as §7.13 item 5 does for
edges.

**C2. A family with no new unit is a problem of D, not a node.** It still counts in D (Theorem 4's
completeness is over D), and its atoms are each taught. §7.15 item 1's sentence allowing a node
"with no new unit" is replaced by C1.

**C3. The graph stays a function of (𝒬, τ, B).** Atoms are (Theorem 1). With C2, tracing another
problem changes the graph only by the atoms it adds, which is what note 134 C3 already assumed
("Items that add no key ... change no skill").

**C4. Step 5 for what is taught.** The taught atom sets are the anchors' sets {a} ∪ P(a), every
atom of P(a) earlier (§7.3 step 4). A learner who has mastered every earlier stage faces exactly one
unlearned atom at each, which is Theorem 3's conclusion. Where an integrative atom's anchor is a
whole combination, its minimal pair is the same problem with that one step supplied (the §7.1
"decompose" case: the worksheet that supplies the subgoal), which is how step 5 is run for it.

**C5. Nothing sampled crosses.** A node is an atom; its definition is its step's definition as
`procedure/definitions.py` writes it for a step posed alone. No family declaration is a skill's
definition, so no sampled problem's statement crosses to the problem side.

## 3. What this leaves for each subject

- **Book I's integrative steps are on its traces.** P §7.15 item 6: "Choosing where to apply an
  operation is a separate step"; the base productions' own declarations say the same of joining,
  producing, describing a circle and taking a point. `tools/purposes.py` records each one on the
  stored solutions as `aux`, keyed as §4 works out.
- **Grade 4** applies C1 and C2 the same way; whether any of its composites carries an integrative
  step is read from its traces.

## 4. The key of a choice of where to apply a step

A construction choice is the step "make this object here, for that". §7.9 rule 3 types a decision
by (role `choose`, its goal, its feature schema). Its goal is what the construction is for. Its
feature is what that step lacks in the figure as it stands.

**What it is for.** Take the first later step that the construction's objects reach and that is a
proposition, a taught construction or a lemma.

- A step is *reached* when it takes as an input the construction's product, or the product of a step
  already reached.
- A straight line that has been joined is also reached by any step that takes both of its ends.
- The search passes through base steps (marking a meeting) and through restatements: definitions,
  axioms, readings of the figure and recognitions. These only say what the construction already made,
  so nobody makes a construction for one of them alone.
- A step inside a supposition is reached through what the supposition takes in, so a construction
  made for the proposition a reductio applies is for that proposition.
- A construction that reaches no proposition-level step is for the first non-base step it reaches.
- One that reaches nothing is not a choice.
- A join that draws a straight line the taught construction making one of its ends states (the
  perpendicular it drops, the parallel it draws, a side of the square it describes) carries that
  construction out. It is not a choice either.

**Which steps choose.** A base gesture chooses its place: which points it joins, which line it
produces, where it describes a circle, which point it takes, which meeting it marks (the base
declarations say "which ... is a separate step"). A proposition, taught construction or lemma
chooses its binding: which triangles, which angle, which line it is applied to, and so which instance
of its statement it brings about. A step chooses only where it has a choice: where it is made, the
step has a binding other than the one taken that brings about something else (on what the figure and
the statements in hand offer it there). A step whose binding is the only one there chooses nothing,
whatever it is for; nor does one whose every binding concludes the same statement (I.7, whose every
application concludes the impossible, never chooses). A gesture's bindings are read off the figure where it is made: a mark's are the places where two drawn objects meet that no named point holds, so a mark chooses where the figure offers two such meetings or more. A point taken on a drawn object has as its bindings the other drawn objects and the plane off every object, not other places on its object: a method that takes any point of the object chooses the object, not the place, and a place it restricts is a part of the figure the trace draws or names (a straight line produced, an arc). (`tools/menus.py` `GESTURE_BINDINGS`.) A proposition's pick unit (note 149) tests that it is the card for a statement
already known to be needed; it does not test choosing, before that statement is in hand, the instance
a later step will need, and that is the step a learner holding every rule and every pick still lacks
in a rider (the "deciding how they fit" of the project lead's card). So it is a where-to-apply unit too,
keyed as the key paragraph below says. A proposition-level step has none only where its instance is
the goal's: its result is the goal, or the goal restates that result alone (every later step that
reads it reads nothing else but where points lie). One whose result reaches the goal only by being
combined with other statements, concluded or given (the middle magnitude of a transitivity, which a
hypothesis fixes as much as a concluded step does), or that refutes a supposition
(the instance that contradicts it), chooses an instance the goal does not name, and is for the goal
of its scope: the trace's last step, or the supposition. A restatement (definition, axiom, reading, recognition) chooses nothing of its own: its
instance is fixed by the statement it is wanted for, and its pick tests that.

Nothing here is particular to geometry. The operation is any step that chooses where to apply
itself: which objects it takes, or where its product goes (§7.15 item 6: "Choosing where to apply an
operation is a separate step"). A choice that a method determines is still a choice for the learner:
atoms are posed with their inputs given, so what fixes the inputs (the next column, the digit pair, the
place the product is written) is exactly what a learner holding every atom still lacks, and it is where
the familiar errors are made with every fact right. Its feature is the method's rule. A subject's trace
records the choice wherever it is made, and its unit is keyed as the key paragraph below says; what counts as base and as proposition-level is each subject's own declaration of its
productions (Book I: `productions.PURPOSEFUL`).

This is computed, never typed. Book I's `tools/purposes.py` runs as each worked solution is written,
stores `aux: {for, at}` on the step and puts the purpose into the step's reason (§7.16 rule 1: "what
the step is for").

**The key** is [note 151](151-binding-skills.md) §4's: two choices are one skill when one rule makes both. A construction or application that no taught method fixes completes what the step it is for needs, one rule whose argument is that step, so its key is the operation alone, `aux:<step's rule>`; the purpose found above goes into the reason and the anchor, not the key. (Keying by the purpose made one key per pair of choosing step and target, which never saturates; note 151 §4, Q4.)

**Its anchor.** A choice cannot be posed apart from what it is for, so its written anchor is the slice
of a source from the step to what it is for. Between the two, occurrences differ, and the unit comes
after only what doing it always involves (P, locked), so the source is the clean occurrence whose slice
holds the fewest other skills. The slice holds the step, each reached step that the purpose reads, the
drawing on what the slice makes, and the purpose step, taken whole with its scope when it lies inside a
supposition. Every other input is given, with the straight lines it speaks of drawn; anything drawn
through a point the slice makes is left out, so the figure never gives that point away. Its goal is
the purpose step's statement, which can name a point the player has yet to make; the problem side poses
such a point by what it is, never by a letter that is not yet on the figure. Its other atoms are earlier
ones, so `construct.anchor_order` places it once they are placed. `dag.py` takes a written anchor as
the gate of its atom (P §7.3 step 4): the item its edges are read from, never a problem posed to a
player (design A5).

**Edges.** A choice comes after what every use of it involves (P §7.13 item 2): the operation it is
made on where every use makes it on one form, and the units of the steps whose products it reads,
followed back to the givens, wherever every use in the subject's solutions reads them (note 156 §5). Since the key no longer names what the choice is for (note 151 §4), the rule's
argument is the step it serves, which ranges over the subject: what one use holds beyond the
operation varies with the step it serves, so it is no edge unless every use on the domain's problems
holds it too, and the bank's uses can only remove such an edge, never add one the subject lacks. What the posed slice holds beyond the operation
(the step it is for, readings only that use makes) is that problem's own prerequisite set, posed once
the player has it (design A5), never an edge: `tools/anchors.py` records it on the written anchor as
`beyond`, and `dag.py` leaves it out of the node's edges and counts it as held when it checks the gate
is doable. A supposition is closed by whatever contradiction its argument reaches, so it fixes nothing
beyond itself. Choosing where to join two points thus has no prerequisite, and its lesson opens once
the player holds a step one of its problems serves.

**Guessing.** Any pair of points can be joined, and any line produced, so the options are far more than
twenty. Random play is held well within 0.05 (note 136), and the problem side measures this on each
posing.
