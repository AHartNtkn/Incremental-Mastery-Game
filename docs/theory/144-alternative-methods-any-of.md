# 144. A skill whose methods share too little

**Status:** resolution (Claude, 2026-12-06), built in `procedure/dag.py`; the game's frontier
does not read it yet (§4). Found by an independent review of the grade 4 skill bag. Governs:
`procedure/dag.py` (`anyOf`), the frontier for a skill with alternative methods. Replaces the
rule that made every step on any route a prerequisite (P §7.14 item 2's "OR-prerequisites need
an AND/OR graph contract").

**The question.** A skill B whose problems have several methods, where no route is doable with
what every route calls plus one new unit. Grade 4 has ten: comparing two fractions (over a
common denominator, or over a common numerator, plus benchmark shortcuts where they settle it),
ordering whole numbers (lining up by place, or inserting one by one), rounding inside an
estimate (by the next digit, or by the halfway number), and others. Each method needs two or
more steps the others never use. What are B's prerequisites, and when may its lesson open?

## 1. What the locked text requires

- "A comes before B when every way of solving B's problems does A. Nothing else adds an edge"
  (P, how skills are found). So a step used by one method only is not an edge into B.
- "Nothing is taught on top of something not yet mastered. Each learner works at their
  frontier, the skills whose parts they have all mastered. Each lesson adds exactly one new
  skill on top of skills already mastered" (design.md, mastery learning).

With alternative methods the two statements describe different things. The edges are the
parts every method has. The lesson is taught along one method, so the parts it needs are that
method's. A graph that opens B once its edges are mastered teaches B on top of a method the
learner may not hold, which the second statement forbids. A graph that adds each method's
parts as edges (what `dag.py` did until now: every step on any route of B became a
prerequisite) states that B needs all its methods, which the first forbids, and makes a
learner master three perimeter methods to use one.

## 2. The rule

B's prerequisites are the calls common to every route (P §7.13, unchanged). In addition B
lists its alternatives: for each route r of its gate, the units r needs beyond what B's
prerequisites already give, A_r = U(r) \ M(B), keeping only the minimal ones. B is on a
learner's frontier when every prerequisite is mastered and, for some r, every unit of A_r is
mastered. Its lesson is taught along such an r, and teaches only the combination (it adds no
unit of its own, P §7.15 item 1).

This is used only where no realization of B has a route doable with M(B) plus one unit: where
one exists, the gate needs one method only and the rule above has nothing to add.

Both locked statements hold. Every edge is a call on every route. Every lesson is on top of
parts the learner has mastered: the parts of the method it teaches. A learner who knows one
method is never sent to learn another before B, and a learner who knows none is not shown B.

## 3. What it changes on grade 4

Ten composite skills ship with `anyOf` (between_test, equiv_test, equiv_test_model,
estimate_total, frac_compare_model, frac_compare_test, mixed_missing_eq, order_fractions,
order_whole, other_rectangle). Before this rule they were either given every method's parts
as prerequisites (the rule this note replaces) or, once that rule was removed, left out of the
DAG, which leaves skills missing.

## 4. Not yet built

- The game reads `prereqs` only (`game/src/content/schema.ts`, `game/src/core/planner.ts`): a
  node with `anyOf` opens on its prerequisites alone. The frontier and the planner's
  availability must also require one alternative mastered, and the lesson's worked example
  must be a stored solution along a mastered alternative.
- The problem side writes each skill's problems; for a node with `anyOf` each problem should
  have a stored solution along every alternative, so the worked example can follow the one the
  learner holds.
