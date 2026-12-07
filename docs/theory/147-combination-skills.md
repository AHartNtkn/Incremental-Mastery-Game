# 147. When a combination is a skill

**Status:** rule (Claude, 2026-12-07), carried into P §7.13 item 1 and §7.15 item 1 and built in `procedure/dag.py` (C2). The project lead, asked what "doing several skills together" meant, chose "Only combinations needing something new" (12-07 00:18 UTC; design.md "Words used in this file", Skill). Governs: which composite nodes a bag teaches; what a composite skill's definition is. §4 (the key of a construction choice) is worked out in Book I's `tools/purposes.py`.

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

- **Book I's integrative steps are not on its traces.** P §7.15 item 6: "Choosing where to apply an
  operation is a separate step"; the base productions' own declarations say the same of joining,
  producing, describing a circle and taking a point. On the 100 sampled traces (3,413 steps), 384
  base constructions are made, and none records why that line or point and not another. The only
  choices recorded are which rule to cite (picks), how the figure falls (recognitions) and 14
  suppositions. Choosing the auxiliary construction is the planning step of a rider: the step §7.1's
  "decompose" case describes. Recording it is a trace rewrite under §7.16 rules 1 and 10, and its key
  is worked out in §4.
- **Grade 4** applies C1 and C2 the same way; whether any of its composites carries an integrative
  step is read from its traces.

## 4. Open: the key of a construction choice

A construction choice is a `decision` whose result is the construction made. §7.9 rule 3 types a
decision by (role `choose`, its goal, its feature schema). Its goal is what the construction is for:
the first inference whose binding uses the new object. Its feature is what that inference lacks in
the figure as given (a side, a triangle, a point of a line, a parallel). The options are the
placements the palette allows at that point. To be worked out here before the traces change: (i) the
goal read from the figure, since constructions are referred to by the figure's names and not by step
inputs (233 of the 384 constructions have no step input that cites them); (ii) whether the key is the
consumer production, or its premise pattern that the construction completes; (iii) the skill-free
rate of posing the choice (note 136), since the options are many.
