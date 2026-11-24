# Simulation: comparing schedulers on capped component-FSRS

First empirical comparison, 2026-11-24, following the recommendation in
[`09`](09-status-after-three-rounds.md). Code: [`sim/mastery_sim.py`](../../sim/mastery_sim.py).
Raw output: [`sim/results/`](../../sim/results/).

## Model

- **Graph.** A hand-written 22-topic 4th-grade graph (place value through
  word problems, fractions, decimals), plus layered synthetic graphs with 120
  and 200 topics as stand-ins for a full course. Each topic adds one
  component; its task exercises its own component plus the components of
  the topics it encompasses (01 §2).
- **Memory.** FSRS-4.5 default weights per component, difficulty 5, lapse
  cap min(H, 1), stability capped at 10 years (09). Per-component outcomes
  are observed.
- **Lessons.** A frontier topic succeeds with probability
  0.9 × ∏ (recall of its encompassed components), a strictly positive gate
  (08's tractable side). A lesson also exercises those components.
- **Time.** Review costs 1.5 + 0.5·|K| minutes, lesson 8 + 0.5·|K|; a daily
  budget of 15 or 20 minutes.
- **Score.** Each day, Σ over learned topics of ∏ recall of the topic's
  components: the expected number of topics the learner could do that day.
  Reported as the average over 180 days, for 12 simulated learners.

## Policies

- **ma**: Math Academy-style rules as published: review every component
  whose recall would fall below 0.9 tomorrow, covering due components greedily
  with the task that covers most per minute (repetition compression); spend
  what's left on frontier lessons, remediating the weakest prerequisite when a
  lesson's success chance is under 0.45. **ma95** is the same with target 0.95.
  This is our reconstruction, not Math Academy's code.
- **lp**: the band-limited LP of 08 (stationary task review rates, re-solved
  daily from current stabilities) with its randomized daily rounding, after
  reserving time for one lesson; same lesson rule as ma.
- **rollout**: a receding-horizon planner. Each day it considers 7 candidate
  plans (ma variants, lp, reviews only, lessons first, a prerequisite-prep
  bundle), simulates each 10 days ahead 8 times with ma as the continuation
  policy and common random numbers, adds a 30-day decay estimate of what is
  known at the end, and picks the best.

## Results (mean ± standard error, 12 learners, 180 days)

| Setting | Policy | Avg daily score | Topics learned | Final retention |
|---|---|---|---|---|
| Toy 22, 15 min | ma | 18.39 ± 0.11 | 21.8 | 0.85 |
| | ma95 | 16.39 ± 0.98 | 18.4 | 0.97 |
| | lp | **20.09 ± 0.04** | 22.0 | 0.995 |
| | rollout | 19.98 ± 0.03 | 22.0 | 0.995 |
| Synthetic 120, 20 min | ma | 76.27 ± 0.66 | 120 | 0.93 |
| | lp | 80.77 ± 0.50 | 120 | 0.98 |
| | rollout | **83.87 ± 0.36** | 120 | 0.98 |
| Synthetic 200, 15 min | ma | 56.47 ± 1.82 | 101 ± 5.5 | 0.94 |
| | ma95 | 28.61 ± 2.40 | 39 ± 5.0 | 0.98 |
| | lp | **66.31 ± 0.54** | 155 ± 1.5 | 0.81 |
| | rollout | 65.28 ± 0.62 | 128 ± 1.1 | 0.96 |

(The 120-topic run predates ma95. A first toy run at 10 min/day was
invalid because the largest lessons cost more than the budget.)

## What it suggests

1. **The published-style rules are the weakest and the most fragile.**
   "Do every due review first" starves lessons when time is tight: with a
   0.95 target on 200 topics the learner stalls at ~39 topics, and even
   at 0.9 the outcome varies widely between learners (101 ± 5.5 topics),
   the signature of review-debt spirals. The result depends on our
   reconstruction, but the rule that due reviews never wait is published.
2. **The LP policy from 08 is surprisingly strong**, despite ignoring
   ages and reviewing at random rates: best or tied-best everywhere, and it
   learns the most. It trades retention for pace (0.81 on 200 topics).
3. **The rollout planner is the most balanced**: best on 120 topics,
   within noise of lp on the toy graph, slightly behind lp on 200 topics,
   with the highest retention throughout. Its continuation policy is the
   weak ma rule; rolling out with a better base is the obvious improvement.
4. All policies already avoid the failure modes the theory warned about
   (hard prerequisite thresholds, per-topic marginals in planning) by
   construction.

## Caveats

- FSRS weights are fitted to Anki flashcards, not math procedures; the
  graph and costs are invented. Treat the numbers as a comparison of policy
  structure, not predictions about real learners.
- The score is also what the rollout planner optimizes, which favours it.
- One learner type; no slow learners, no model error (the scheduler knows
  the true model). Model misspecification is the next thing to test, since
  it is where planners usually lose to robust rules.
- One synthetic graph per size.

## Next experiments

1. Rollout with a better continuation policy (lp, or a cheap age-aware
   version of it).
2. Model mismatch: simulate learners from perturbed parameters (slower
   learners, weaker implicit practice η < 1) while the scheduler uses the
   default model.
3. Hybrid: lp-style rates for reviews with the planner deciding only the
   lesson/review split.
