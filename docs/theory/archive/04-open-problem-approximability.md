# How well can an efficient scheduler do when practice overlaps?

**Resolved for the stated models.** The best uniform polynomial-time constant for
review gain is zero under the usual complexity assumptions. Even singleton tasks
can encode Maximum Independent Set. For the named forgetting curves, fixing
the discount gives a positive factor that depends on that discount. With
fixed stability and equal costs the sharp uniform factor is 1 − 1/e. Lessons can make approximation hard even with
deterministic acquisition. Exact finite-horizon planning is PSPACE-complete for
explicit rational local tables. For capped FSRS-4.5, the single-skill threshold and
index exist above an explicit stability bound for every discount. One day
suffices through β = 1/2.

The proofs, the gap in the per-date LP, the lesson benchmark and the ranges of
the FSRS bounds are in the [research note](05-approximability-resolution.md).

These questions were posed on 2026-11-23 following the
[index-coverage resolution](03-index-coverage-resolution.md).

## Why a second ask, and why this one

The first ask guessed a policy (Whittle indices plus greedy covering) and
asked for a proof. It was false, and the counterexample told us what doesn't
work but not what does. This ask doesn't guess. It asks for the **best
achievable guarantee** for one learner, posed so that either outcome decides
how our engine must be built:

- a polynomial-time policy with a constant-factor guarantee against the true
  optimum gives us the engine, with a certificate of quality; or
- a hardness result tells us that no efficient engine is near-optimal in the
  worst case, so we should build a planner (receding horizon) and accept
  heuristics, and stop looking for a theorem.

## 1. Model

As in [`02`](02-open-problem-index-coverage.md) with the corrections in
[`03`](03-index-coverage-resolution.md) §1:

- Components u ∈ U (|U| = N), values v_u > 0, state x_u = (s_u, e_u),
  recall R_u = f(e_u / s_u) collected at the start of each day.
- Exercising u at recall R: success with probability R, s ← s·G(R, s);
  failure, s ← s·H(R, s); e ← 0. Otherwise e ← e + 1. Outcomes observed,
  conditionally independent given the state and action.
- Tasks a ∈ 𝒯 with cost c(a) and component set K(a); each day choose
  S_t ⊆ 𝒯 with c(S_t) ≤ B; each component in ∪K(a) is exercised once.
- Objective J(π) = E Σ_t β^t Σ_u v_u R_u(t). Approximation is measured
  on the **gain over doing nothing**, Γ(π) = J(π) − J(rest forever), since
  the baseline recall every policy gets would otherwise make any ratio
  trivially close to 1. OPT = sup_π Γ(π).

The input size is N, |𝒯|, and a finite description of the memory law. To
make "polynomial time" meaningful, take either a finite horizon T given in
unary, or stability restricted to a finite grid with given transition
tables. (Whichever makes the cleanest theorem; say which.)

## 2. The main question

> **Q1.** What is the best ratio α such that a polynomial-time policy π
> achieves Γ(π) ≥ α · OPT on every instance?

The original starting points were as follows.

- **α ≤ 1 − 1/e unless P = NP**, I believe, because a one-day instance
  with all components at equal recall should embed budgeted maximum
  coverage (Feige 1998): with fast forgetting and small β, the gain is
  essentially β Σ_{covered u} v_u (1 − R_u). Please check this; it is my
  claim, not established.
- Exact OPT is likely PSPACE-hard (restless bandits are; Papadimitriou &
  Tsitsiklis 1999), so approximation is the right question.
- Without overlap, Hunziker et al. 2019 give a data-dependent guarantee for
  greedy under half-life forgetting. Guha, Munagala & Shi 2010 (*J. ACM*)
  give constant-factor approximations for classes of restless bandits where
  Whittle's index is not optimal, by rounding an LP relaxation. That is the
  closest existing technique.
- The natural benchmark is a **per-date, per-component LP**. For each
  component, take a (truncated) occupation measure over its own states and
  actions. Couple components only through: for each date t, the expected
  exercise of u at t is at most Σ_{a∋u} y_{a,t}, and Σ_a c(a) y_{a,t} ≤ B.
  For explicit finite local state spaces this is polynomial-size. Subtracting
  the rest baseline gives an upper bound on OPT by the same
  projection argument as 03 §3. It avoids the flaw in my first benchmark
  (03 §4), which let time be shifted between days.

The ask, in decreasing order of value:

1. **Constant factor.** A polynomial-time policy with α a constant,
   ideally 1 − 1/e, the hardness bound, or a proof that some smaller
   constant is optimal. A natural route is rounding the per-date LP.
2. **Integrality gap.** Whether OPT ≥ α · LP for a constant α. A gap
   bound alone tells us the LP is the right object to compute.
3. **Hardness.** If no constant is possible, an inapproximability result,
   and the structural feature responsible (e.g. lapses that make extra
   exercise harmful, see 03 §5 end).
4. **Parameterized results.** Constants that depend on the overlap
   structure (max |K(a)|, component degree, laminar families) or on the
   memory law (e.g. under the assumption below), with a matching example
   showing the dependence is needed.

**Optional assumption (retrieval never hurts).** 03 §5 shows an extra
retrieval can lower future expected recall when lapses are severe. If a
clean result needs it, assume: for every state, exercising a component and
then following an optimal policy is worth at least resting and then
following an optimal policy, minus the time it consumes. Say whether the
result holds without it.

## 3. Second question (the frontier)

> **Q2.** Extend Q1 to lessons. Unlearned components contribute 0. A lesson
> task introduces a component, and succeeds with a probability that depends
> on the current recall of its prerequisite components (a DAG). Does the
> approximation ratio from Q1 survive, and what is the right benchmark?

This is the actual game loop: each day the learner either advances the
frontier or maintains what they know.

## 4. Third question (narrow, likely easy)

> **Q3.** For a single component under the FSRS-4.5 memory law with the
> lapse cap min(H, 1), and difficulty fixed, prove that the optimal policy
> is a recall threshold and the problem is indexable on the region
> s ≥ s_0 for an explicit s_0 (numerically s_0 is about 1 day at β ≤ 0.95 and about 3 days at β = 0.99), for
> β in a stated range.

Our numerical value iteration (log-spaced grid, D ∈ {1, 5},
β ∈ {0.49, 0.9, 0.95}) finds no threshold or indexability violation at
s ≥ 1 day. At β = 0.99 (D = 5) it finds threshold violations up to s ≈ 2.7 days
and indexability violations up to s ≈ 1.25 days, at high prices only, on
a 480-point grid. So s_0 grows with β. These are
uncertified grid computations. They do reproduce the signs of 03's
certified violations at s ≈ 0.3 and s ≈ 0.011. This would justify using an index *within* each component,
even though Q1 shows combining components is the hard part. Q3 is lower
priority than Q1 and Q2.

## References

See [`02`](02-open-problem-index-coverage.md) and
[`03`](03-index-coverage-resolution.md), plus:

- Feige, U. (1998). A threshold of ln n for approximating set cover.
  *J. ACM*.
- Guha, S., Munagala, K. & Shi, P. (2010). Approximation algorithms for
  restless bandit problems. *J. ACM*.
- Khuller, S., Moss, A. & Naor, J. (1999). The budgeted maximum coverage
  problem. *Information Processing Letters*.
- Papadimitriou, C. & Tsitsiklis, J. (1999). The complexity of optimal
  queuing network control. *Mathematics of Operations Research*.
