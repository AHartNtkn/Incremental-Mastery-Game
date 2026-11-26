# 75. What the course planner aims for below the hold budget

**Status:** research (Claude, 2026-11-26); the proposed rule awaits an independent review before it is adopted (CLAUDE.md rule 3). The rule is in §6: below the
hold budget, the planner scores its rollouts without a discount, as the
average-reward improvement step on the basket rule, and values each leaf
by that rule's relative value. Governs: game/src/core/value.ts and
planner.ts rollout scoring in regime L; DELTA in regime L. Update this line
and the index row when it becomes a rule (CLAUDE.md, "How to settle an
open question" step 4).

**The question.** Below the hold budget (regime L of
[problem 49](49-open-problem-planner-certificates-and-quitting.md):
B_lesson ≤ B < B_hold), what should the multi-node planner's rollout
scores optimize? The question arose when the follow-up research request
for regime-L terminal values stopped at its A4 step (decision "No research
ask for the planner's leaf value below the hold budget"). That step found
that bias measured against the optimal gain g\* is −∞ for every planner
not shown to be gain-optimal, so it does not rank the options. The
planner now discounts at the provisional δ = 1/180. Note 46 §7 admits a
discount only as an approximation with a stated loss bound, and no such
bound exists.

## 1. What governs, and what is fixed

- **Objective.** Note 46 §5 ([decision of
  2026-11-25](../decisions.md#2026-11-25-the-schedulers-objective-is-gain-first-then-bias)):
  gain first, then bias, read as Blackwell's criterion (Blackwell 1962;
  Veinott 1969; Puterman 1994, ch. 10). Below the hold budget the
  criterion stands. A gain-optimal policy exists, and the supremum of the
  gain-optimal biases is finite (problem 49 Q2(b), row O+).
- **Model.** The game's model: capped FSRS-4.5 per unit with fixed
  difficulty D = 5, the recall curve (1 + 19a/(81S))^(−1/2), independent
  component draws, ρ = 0.9 (`game/src/core/memory.ts`; problem 49's
  addendum).
- **The planner's class.** On the first day and in its rollouts, the
  planner observes the basket rule of problem 49 Q2(a) ([decision of
  2026-11-25](../decisions.md#2026-11-25-course-guarantees-at-and-below-the-hold-budget);
  `game/src/core/course-schedule.ts`):
  - It learns one frontier lesson a day until the course is acquired.
  - It then alternates a basket day with a rest day, cycling through the
    baskets by calendar phase.
  - It may add feasible reviews on basket days only.

  Write Π_B for the policies that observe this rule, and π for the rule
  itself with no extras. π is the continuation the rollouts follow
  (`continuation` in `planner.ts`).
- **What is certified.** Every policy in Π_B has gain at least g\_
  against every player. The gaps to the upper bound N are 0.05, 0.20 and
  0.15 nodes on L1, L2 and L3 (problem 49 Q2(a)).
- **Planner shape.** At most seven candidate first days, H-day rollouts
  with H = 10 and eight samples each (`planner.ts`; game/README choice 5,
  a stopgap).

## 2. The objective ranks the planner's class

A4 of the abandoned request measured bias against g\*. That is note 49
§4's definition, which applies to gain-optimal policies only. Blackwell's
criterion, the one note 46 adopts, does not compare policies that way. It
compares two policies directly: π₁ is preferred to π₂ when its discounted
value is larger for every discount factor β close enough to 1. For
policies whose values have the Laurent expansion

    v_β(π) = g(π)/(1 − β) + h(π) + o(1)    as β → 1

(Puterman 1994, §8.2, for finite models; the general-state form below
follows from the bounded Poisson solution of §3), that comparison is
lexicographic in (g(π), h(π)). Here h(π) is the bias relative to π's own
gain. So the criterion ranks any two policies in Π_B:
- the larger gain first;
- at equal gain, the larger bias relative to that common gain.

It does not need either policy to reach g\*. The −∞ of A4 is what
results from centring both policies on g\* instead. It is not the order
note 46 adopts.

So below the hold budget the planner aims at the same objective. Within
the class it is allowed, it seeks the greatest gain, and then the greatest
bias at that gain. This adds no new criterion and no parameter. It is
note 46's order applied to the policies the planner may run.

## 3. The basket rule has a bounded relative value

Fix a regime-L course and budget. After acquisition, π is open-loop: what
it reviews on a day depends only on the calendar phase. Component draws
are independent, and each unit's update depends only on its own outcome.
So given the schedule, the units' memories are independent Markov chains.
Each unit is reviewed at intervals of 2 to P = 2b days (b baskets), and
its stability stays at or above the protected floor 1/20 (problem 49
Q2(a), "A common floor").

- **An atom.** Clipping at the cap C = 3650 makes "stability exactly C,
  reviewed at a given phase" a single state. From any protected state, a
  fixed number m of successive positive-age Goods resets stability to C
  (problem 49 research note, "No inactive unit…", fixed difficulty). At an
  interval of at most P days each Good has probability at least
  R(1/20, P) > 0.
- **A joint atom.** Over a window of mP·b days, every unit gets m Goods
  with probability at least R(1/20, P)^(m·n) > 0. The whole course then
  sits at one fixed state for that phase. This holds uniformly in the
  start. That is Doeblin's condition, so the chain under π is uniformly
  ergodic (Meyn and Tweedie 2009, Theorem 16.0.2).
- **Acquisition.** Acquisition ends in finite mean time under every player
  (problem 49 Q2(a), "Acquisition"), and from its end the argument above
  applies.

So π has a gain g(π) that does not depend on the start, and the Poisson
equation

    h(x) = E[ r(x) − g(π) + h(X₁) | x, π ]

has a bounded solution h, unique up to an additive constant (Meyn and
Tweedie 2009, ch. 17). Here r(x) is the day's reward Σ_v ∫₀¹ ∏_{u∈K(v)}
R_u. This h is π's relative value.

## 4. The improvement step and what it guarantees

Let π′ choose, on each day, among candidates that include π's own first
day, the candidate a that maximizes

    Q(x, a) = E[ r(x, a) − g(π) + h(X₁) | x, a ],

with the expectation taken against the worst player pick, as the planner
does now (note 47). Then follow π′ from the next state. By the choice of
a, Q(x, π′(x)) ≥ Q(x, π(x)) = h(x) along every path. Sum over t < T and
take expectations:

    E Σ_{t<T} r_t ≥ T·g(π) + h(x) − E h(X_T).

h is bounded, so the long-run average of π′ is at least g(π). If each
day's score is computed only within ε, the same sum gives at least
g(π) − ε. This is Howard's policy-improvement step for the average
criterion (Puterman 1994, §8.6), and the proof above needs only a bounded
h. The player matters in two places:
- the first day's pick is scored against the worst pick;
- the continuation's lesson order is the one π, and the rollouts, assume.

Against a player who picks differently later, g\_ still holds, because
every policy in Π_B keeps that certificate.

A discounted step, scored by v_δ(π) at δ = 1/180, guarantees a larger
discounted value than π. It gives no bound on the gain against g(π),
because a positive discount can trade gain for transient reward (the
resolution of 48, summarized in note 46 §6). So the undiscounted step guarantees gain at least
g(π), and in the exact case bias at equal gain. The discounted step
guarantees neither. By note 46 §7 it is also inadmissible without a loss
bound. This separates the two options that request A4 compared.

**Rollouts estimate Q exactly.** All candidates' rollouts last the same
H days and follow π after the first day. By the Poisson equation,

    E[ Σ_{t<H} (r_t − g(π)) + h(X_H) ] = Q(x, a).

The term H·g(π) is the same for every candidate, so the score

    Σ_{t<H} r_t + h(X_H)

ranks candidates exactly as Q does, and g(π) is not needed. Sampling adds
only noise, as it does now.

## 5. Computing h at a leaf

**Maintenance leaves** (every node learned). The units are independent
under π, so

    h(x) − h(y) = Σ_v Σ_{t≥0} ∫₀¹ [ ∏_{u∈K(v)} m_u(t+s | x) − ∏_{u∈K(v)} m_u(t+s | y) ] ds,

where m_u(τ | x) is unit u's expected recall at time τ from its state in
x, and y is any fixed reference state at the same phase. The planner needs
h only up to a constant, so one fixed y per phase suffices. Each m_u
comes from a one-dimensional chain: stability on [1/20, C], with reviews
at the phase-determined dates. It can be tabulated once per course and
budget on a stability grid, for each phase and start age. The sum
converges because of §3's uniform ergodicity. The truncation point and
the grid set the numerical error.

**Acquisition leaves.** Extend the rollout under π until acquisition
ends, at a time τ with finite mean, and add the maintenance value there:

    h(x) = E[ Σ_{t<τ} (r_t − g(π)) + h(X_τ) ]

(optional stopping, with h bounded and E τ < ∞). τ differs between
rollouts, so g(π) is needed here. It is the phase-average of the per-node
products of the units' periodic stationary mean recalls, read from the
same tables as the limit of m_u.

**What is not yet certified.** The truncation and grid errors have no
proved bound yet, and the Doeblin constant of §3 is far too small to give
a usable one. So the per-day score error ε of §4 is not certified. The
day log keeps reporting the gain bound N − g\_, and reports no bias-loss
bound in regime L, until a certified error for ĥ exists. That is a
computation for the builder, not a question for the objective.

## 6. Rule

Below the hold budget, when every lesson fits (regime L):
1. **Objective.** The planner seeks the greatest gain within Π_B, then
   the greatest bias at that gain (§2). This is note 46's criterion, with
   no added parameter.
2. **Scoring.** Each candidate first day is scored by H-day rollouts under
   the basket rule π, without a discount: the sum of daily rewards plus
   h(X_H), where h is π's relative value, against the worst pick on the
   first day (§4). The candidates always include π's own first day (the
   required basket, or π's lesson during acquisition), since §4's bound
   compares against it. δ is not used in regime L.
3. **Leaf value.** Use §5. At a maintenance leaf, use the per-unit
   independence formula. At an acquisition leaf, extend the rollout under
   π to the end of acquisition, centre on g(π), and then apply the
   maintenance formula.
4. **Guarantee.** With exact scores, the planner's gain is at least g(π).
   Whatever the scoring error, g\_ holds against every player (problem 49
   Q2(a)). The day log changes only once a certified error bound for ĥ
   exists (§5).
5. **Outside both regimes** (budgets below B_lesson), nothing here
   applies, and δ stays provisional there.

## References

- Blackwell, D. (1962). Discrete dynamic programming. *Annals of
  Mathematical Statistics* 33, 719–726.
- Meyn, S. and Tweedie, R. (2009). *Markov Chains and Stochastic
  Stability*, 2nd ed. Cambridge University Press. Ch. 16 (uniform
  ergodicity, Doeblin's condition) and ch. 17 (the Poisson equation).
- Puterman, M. L. (1994). *Markov Decision Processes*. Wiley. §8.2
  (Laurent expansion), §8.6 (average-reward policy iteration), ch. 10
  (sensitive optimality).
- Veinott, A. F. (1969). Discrete dynamic programming with sensitive
  discount optimality criteria. *Annals of Mathematical Statistics* 40,
  1635–1660.
