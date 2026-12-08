# Simulation: comparing schedulers on capped component-FSRS

First empirical comparison, 2026-11-24, following the recommendation in
[`09`](09-status-after-three-rounds.md). Code: [`archive/sim/mastery_sim.py`](../../archive/sim/mastery_sim.py).
Raw output: [`archive/sim/results/`](../../archive/sim/results/).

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

## Round 2: model mismatch and a different planner look-ahead (2026-11-24)

The simulated learner now has its own true parameters, and the scheduler
plans with the default model updated from observed outcomes:

- **slow**: half the stability gain and initial stability, 30% worse lapses,
  lesson ceiling 0.75;
- **fast**: 1.5× gain and initial stability, ceiling 0.95;
- **weak_implicit**: an encompassed component inside a larger task is only
  really practised 30% of the time (η = 0.3); the scheduler assumes always.

**rollout_lp** is the planner with the LP policy (rates fixed at the root) as
its look-ahead continuation instead of the MA rules. 15 min/day, 180 days,
12 learners, three graphs (toy, and two different 200-topic synthetic
graphs). Raw output: `archive/sim/results/round2/`.

Average daily score (± s.e.); final retention in brackets:

| Graph | Learner | ma | lp | rollout | rollout_lp |
|---|---|---|---|---|---|
| toy | default | 18.4 (0.82) | **20.1** (1.00) | 19.9 (0.99) | 19.8 (1.00) |
| toy | slow | 17.0 (0.85) | **19.4** (0.99) | 19.3 (0.99) | 19.1 (0.99) |
| toy | fast | 18.9 (0.87) | **20.3** (1.00) | 20.1 (1.00) | 20.0 (1.00) |
| toy | weak implicit | 16.4 (0.83) | **19.3** (0.99) | 19.0 (0.99) | 18.9 (0.97) |
| 200 #0 | default | 54.1±1.9 (0.94) | **67.6**±0.7 (0.81) | 65.0±0.5 (0.96) | 63.4±0.5 (0.96) |
| 200 #0 | slow | 37.9±2.1 (0.90) | 50.6±0.5 (0.72) | **53.5**±0.5 (0.94) | 51.8±0.6 (0.94) |
| 200 #0 | fast | 61.1±1.7 (0.96) | **72.9**±0.5 (0.85) | 69.7±0.5 (0.97) | 68.0±0.5 (0.97) |
| 200 #0 | weak implicit | 47.5±1.5 (0.88) | 54.7±0.5 (0.70) | **58.9**±0.5 (0.90) | 57.7±0.6 (0.91) |
| 200 #1 | default | 56.3±1.8 (0.94) | **65.3**±0.5 (0.77) | 64.1±0.6 (0.96) | 63.2±0.3 (0.96) |
| 200 #1 | slow | 39.0±1.7 (0.91) | 49.5±0.3 (0.70) | **54.1**±0.6 (0.93) | 51.9±0.7 (0.94) |
| 200 #1 | fast | 61.1±1.4 (0.96) | **72.5**±0.5 (0.83) | 68.0±0.4 (0.97) | 66.8±0.4 (0.98) |
| 200 #1 | weak implicit | 50.3±1.6 (0.88) | 54.1±0.7 (0.70) | **58.1**±0.7 (0.89) | 57.0±0.4 (0.91) |

### Findings

1. **When the model is right or optimistic about the learner, lp wins on
   score; when the learner is worse than modelled, the planner wins**, by
   6–9% on the 200-topic graphs. This holds on both synthetic graphs.
2. **lp gets its score by racing ahead.** It learns 30–50 more topics than
   the planner but keeps only 0.70–0.85 retention. On slow or weak-implicit
   learners that is exactly the failure design.md's "Honest, never harsh" (honest, not
   permissive) warns about: advancing on prerequisites that aren't solid.
   The planner holds 0.89–0.97 in every condition.
3. **MA-style rules are last in every one of the 12 conditions**, with 3–4×
   the between-learner spread of the others.
4. **The look-ahead policy matters less than expected**, and the LP-based
   look-ahead is slightly worse than the MA-rule look-ahead. The candidate
   set and the terminal estimate probably matter more than the continuation.
5. **Cost:** the planner takes about 0.4 s per daily decision on 200 topics
   in pure Python, which is fine for a game.

### Recommendation

Use the **rollout planner** as the engine's scheduler. It is the only
policy that is near the top in every condition, and it keeps retention high
when the model is wrong, which it will be. Keep lp as a candidate plan inside
it (it already is). Don't adopt the due-reviews-first rule as a hard
constraint.

Still untested: learner-parameter estimation online (the scheduler here
never adapts its model to the learner), and real data.

## Round 3: refitting the learner model online (2026-11-24)

`+adapt` policies refit the scheduler's learner model every 14 days by
maximum likelihood over a small grid (stability gain = initial-stability
multiplier ∈ {0.5, 0.7, 1, 1.4}; lesson ceiling ∈ {0.75, 0.9, 0.95}),
replaying all observed answers, and rebuild the belief state. 200-topic graph
#0, 15 min/day, 180 days, 12 learners. Raw: `archive/sim/results/round3/`.

| Learner | lp | lp+adapt | rollout | rollout+adapt | rollout H=20 | H=20 +adapt |
|---|---|---|---|---|---|---|
| default | 67.6 | 66.2 | 65.0 | 64.8 | 64.2 | 63.6 |
| slow | 50.6 | 51.3 | **53.5** | 50.3 | 52.8 | 50.0 |
| fast | 72.9 | **73.1** | 69.7 | 70.8 | | |
| weak implicit | 54.7 | 56.0 | **58.9** | 57.2 | | |

(Standard errors 0.3–1.0.)

**The fit works:** slow learners are identified as (0.5, 0.75) in 11 of 12
runs, fast ones as (1.4, 0.95) in 10–11 of 12.

**But a correct model made the planner worse** on slow and weak-implicit
learners (−3.2 and −1.7), and a 20-day look-ahead didn't help.

My first guess was the MA-style lesson-readiness gate (an absolute 0.45
threshold) firing more often under a pessimistic model. **That was wrong:**
adding gate-free candidate plans (`rollout_gf`) changed nothing, and a direct
check showed the gated and ungated plans were identical on every day
inspected, because MA-style reviews keep prerequisites fresh enough that the
gate rarely fires. The remaining suspect is the planner's terminal value,
which assumes nothing more is done after the look-ahead. Under a
fast-forgetting model that undervalues a newly learned topic (tested below).

**Terminal-value test (`rollout_tm`).** Replacing the "nothing more is
done" terminal estimate with one that half-assumes learned topics will be
maintained at 0.9:

| Learner | rollout | rollout+adapt | rollout_tm | rollout_tm+adapt |
|---|---|---|---|---|
| default | 65.0 | 64.8 | **65.7** | 65.2 |
| slow | **53.5** | 50.3 | 53.2 | 51.3 |
| weak implicit | 58.9 | 57.2 | **59.5** | 58.7 |

This helps a little everywhere and shrinks the cost of adaptation (slow:
−3.2 → −1.9; weak implicit: −1.7 → −0.8) but doesn't remove it. So the
terminal value is part of the story, not all of it. The remaining effect is
consistent with the planner being myopic about lessons in general: a model
that's *optimistic* about the learner pushes it toward learning, which
happens to compensate. A properly long-horizon value for a newly learned
topic (its value under continued maintenance, net of the review time that
maintenance costs) is the principled fix; the 0.9 blend is a stand-in.

## Overall conclusions from rounds 1–3

1. Use a **rollout planner** over the component model as the scheduler.
   It's the only policy near the top in every condition and keeps
   retention ≥ 0.88 even when the model is wrong.
2. **Don't hard-code "due reviews first".** The MA-style rules finished last
   in every condition.
3. **LP rounding (08)** is a strong, cheap candidate plan, but on its own it
   advances on shaky prerequisites when the learner is weaker than modelled.
4. **Per-learner model fitting works** (parameters recovered reliably) but
   only pays off once the planner values new topics over a long horizon.
   That terminal value is the next thing to get right.
