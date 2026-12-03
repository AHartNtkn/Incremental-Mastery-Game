# 133. A pool that covers the skill's cases

**Status:** resolution (Claude, 2026-12-02), built (§4). Governs: which
problems a family's stored pool holds (content/grade4/procedure/tools/pool.py),
what a passed scored problem observes (game/src/core/blame.ts).
Update this line and the index row when it becomes a rule (CLAUDE.md,
"How to settle an open question" step 4).

**The question.** The project lead, 2026-12-02 14:26: "think critically about what
problems randomly generating problems can cause, and importantly, whether
it is necessary that those problems can arise." A family's pool is now
its bank problem and 29 independent draws of its generator (note 129;
P §7.18 rule 12). Nothing makes those 30 problems exercise the skill's
cases: the branches its worked solutions take (a lend or none, a zero in
a place or none, one method or another). Which problems should a pool
hold?

## 1. Why the cases matter

A composite node's unit is the whole procedure over its components
(`dag.json` `components`; P §7.13). A scored problem whose solution never
takes a component's step casts no evidence on that component: the vote
counts it with the item's verdict (`lesson.ts` `voteOf`), so a player can
pass without ever doing that case. Random draws hit a case in proportion
to its share of the generator's draws, not in proportion to its share of
the skill.

## 2. Measured (grade 4, pools at 30)

Over grade 4's 114 composite node-families (3,270 stored problems, every
method of each problem's traces counted):

- 42 have every pool problem using every component;
- 2,265 of 3,270 problems use every component of their node;
- 5 have a component that no problem in the pool uses at all, so it is
  never posed past the bank problem: `add_multi` and
  `angle_equation_solve` (`pv.all_zero`), `equiv_numerator` (`div.one`),
  `factor_test` (`test.ends_0_or_5`), `mul_then_add`
  (`pv.times_pow10`).

A lesson's two or three scored problems, drawn from such a pool, can all
miss a case; for the five, every review past the bank problem misses one.

## 3. What a scored problem that skips a case certifies

Note 42's channel: an item's pass probability is the AND of its owners'
calls, ∏ q_u over the units its derivation executes (one commit per
owner), with the new unit among them. A unit the derivation does not
execute is not an owner, so the pass probability does not depend on its
recall: the vote is the same whatever that unit's state. Hence:

- **The lesson's verdict is unaffected.** It decides whether the node's
  own unit is released (note 42 Q1). That unit is the composition, which
  every problem of the family executes; a problem that skips a case is
  as valid a vote on it as one that takes it.
- **The memory update was wrong.** `blame.ts` credited every unit of
  K(node) on a pass, "by containment every one of them was executed".
  Containment holds for the gate problem, from which K(node) is read,
  not for a draw that skips a case: 1,005 of grade 4's 3,270 composite
  pool problems skip some component, so a pass raised the stability of
  units the player never used. A pass observes the units its standing
  right acts executed, and the node's own unit.
- **The node's own unit was never credited on a review.** For the 113
  composite nodes the node's unit is not in `components`, so a passed
  review left it unchanged while the planner (`planner.ts`, K = unit ∪
  components) counts it as practised.
- **Pools need not cover every case for the verdict.** A skipped
  component gets its evidence from its own node's reviews and from the
  problems that do take it. Which cases a pool holds is then a matter
  of choosing its problems to be as different as possible (P §7.3
  step 1), not of the verdict.

## 4. Built

`blame.ts` `outcomeOf`: a pass credits the node's unit and the units (and
compact holes) of its standing right acts; with no standing commits (a
stub) it credits K(node). `blame.test.ts` covers the three cases. The
planner still plans a review as practising all of K(node), the expected
case being unknown when it plans; its error is the share of draws that
skip a component, measured above.
