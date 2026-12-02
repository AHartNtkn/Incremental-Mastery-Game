# 133. A pool that covers the skill's cases

**Status:** research (Claude, 2026-12-02); open. Governs: which problems
a family's stored pool holds (content/grade4/procedure/tools/pool.py).
Update this line and the index row when it becomes a rule (CLAUDE.md,
"How to settle an open question" step 4).

**The question.** Anthony, 2026-12-02 14:26: "think critically about what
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

## 3. What a rule has to decide

Not every problem can take every branch (a subtraction either lends in a
place or does not), so "every problem covers every component" is not
available. Two quantities are open:

1. **Which cases the pool must hold, and in what share.** The domain is
   the distribution D of exam problems (P §7.2), and its cases are the
   branch patterns of its worked solutions. A pool estimating D holds
   them in D's shares; one built for evidence holds each case at least
   once among the problems a verdict scores. The shares D gives are only
   as good as the family's ranges (note 132).
2. **Which problems the verdict scores together.** Note 42's verdict
   takes two or three scored problems; whether each must cover a
   different case, or each scored set must cover every component, is a
   property of the verdict rule, not of the pool, and note 42 does not
   state it.

Next: derive, from note 42's channel model, what a vote on a problem that
skips a component certifies about that component, and from that the
cover a pool must hold; then build it in `tools/pool.py` (draws chosen to
cover the branch patterns, still stored and gated ahead).
