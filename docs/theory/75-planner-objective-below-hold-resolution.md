# 75. What the course planner aims for below the hold budget

**Status:** rule (Claude, 2026-11-26), adopted after independent reviews 1 (fail) and 2 (pass) in `docs/reviews/theory/`; decision "The planner scores rollouts without a discount below the hold budget (note 75)". The rule is in §6. Governs: game/src/core/value.ts and planner.ts rollout scoring in regime L; DELTA in regime L.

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
  against every player, where g\_ is whichever certificate of problem 49
  Q2(a) applies (`course-schedule.ts`):
  - the bound with gaps of 0.05, 0.20 and 0.15 nodes to the upper bound N
    on L1, L2 and L3 when P ≤ 6;
  - the weaker arity-one bound when P > 6.
- **Planner shape.** At most seven candidate first days, H-day rollouts
  with H = 10 and eight samples each (`planner.ts`; game/README choice 5,
  a stopgap).
- **The status quo (O0) as the game runs it.** The rollouts score
  discounted daily integrals at δ = 1/180 and end with note 41 §3's leaf
  (L + U)/2 (`evaluate` in `planner.ts`, `value.ts`).

Review 1 of this note
([docs/reviews/theory/75-planner-objective-below-hold-review-1.md](../reviews/theory/75-planner-objective-below-hold-review-1.md))
found F1–F8. §§2–6 below answer F1–F7. F8 belongs to the adopting commit.

## 2. The objective ranks the policies it can expand

A4 of the abandoned request measured bias against g\*. That is note 49
§4's definition, which applies to gain-optimal policies only. Blackwell's
criterion, the one note 46 adopts, does not compare policies that way. It
compares two policies directly: π₁ is preferred to π₂ when its discounted
value is larger for every discount factor β close enough to 1.

Suppose a policy's values have the Laurent expansion

    v_β(π) = g(π)/(1 − β) + h(π) + o(1)    as β → 1.

This holds in finite models by Puterman 1994 §8.2, and for the basket rule
π it holds in the Abel sense by §3. For two such policies, the comparison
is lexicographic in (g, h), with h each policy's bias relative to its own
gain. At equal gain this equals the bias relative to the common gain.
Neither policy needs to reach g\*. The −∞ of A4 comes from centring both
policies on g\* instead, and that is not the order note 46 adopts.

**Scope (F6).** Π_B also contains history-dependent policies, the sampled
planner among them. Their discounted values need not expand this way, and
their averages need not converge. For those, the criterion's first level
is read as the lower long-run average, liminf (1/T) E Σ_{t<T} r_t, which is
how note 49 Q2(a) states gain certificates. §4 bounds the planner by that
quantity. The bias level is defined only for policies with an expansion.

So below the hold budget the planner aims at the same objective as above
it. It seeks the greatest gain the class allows, then the greatest bias at
that gain where bias is defined. This adds no criterion and no parameter.
§6.1 states it as the aim. §4 proves only the gain part for the rule of
§6.2 (F2).

## 3. The basket rule has a bounded relative value

Fix a regime-L course and budget. After acquisition, π is open-loop: what
it reviews on a day depends only on the calendar phase φ = t mod P, with
P = 2b and b the number of baskets. Component draws are independent
(`applyDay` draws each unit once a day), and each unit's update depends
only on its own outcome. So given the schedule, the units' memories are
independent Markov chains. Every unit is reviewed at intervals of 2 to P
days, and its stability stays at or above the protected floor 1/20
(problem 49 Q2(a), "A common floor"). The day lattice judges a review k
days after the last one at age k − 1, and the bounds below use age ≤ P,
which is conservative.

**The chain is periodic (F3).** The state includes φ, which advances
deterministically mod P. So the chain under π has period P, and the
argument runs on its **P-skeleton** started at a fixed phase.

- **An atom.** Clipping at the cap C = 3650 makes "stability exactly C,
  at a given phase and age" a single state. From any protected state, a
  fixed number m of successive positive-age Goods resets stability to C
  (problem 49 research note, "No inactive unit…", fixed difficulty).
  After that, further Goods keep it at C.
- **Doeblin on the skeleton (F4).** Work on the set of states reached at
  least one full cycle after acquisition, where every age is at most P and
  every stability is at least 1/20. The chain enters this set within P
  days of acquisition's end and never leaves it. Take a window of mP
  days, a multiple of P. Each unit is reviewed at least m times in it, and the course has
  at most N·mP/2 reviews in it (the units are the nodes on an affordable course), since reviews are at least two days apart.
  Every review is at an age of at most P, so it succeeds with probability
  at least R(1/20, P). If every review in the window succeeds, every unit
  ends at C with an age fixed by the schedule. That is one joint state.
  So from every start at phase φ, this state is reached with probability
  at least

      κ = R(1/20, P)^(N·mP/2) > 0.

  Every review must succeed, because a lapse between Goods undoes the
  reset. κ does not depend on the start, so the skeleton satisfies
  Doeblin's condition and **the P-skeleton is uniformly ergodic** (Meyn
  and Tweedie 2009, Theorem 16.0.2, applied to the skeleton, which is
  aperiodic because it has an atom it returns to with positive
  probability in one step).
- **Acquisition.** Acquisition ends in finite mean time under every player
  (problem 49 Q2(a), "Acquisition"), and from its end the argument above
  applies.

**Consequences.**
- Under π there are periodic stationary laws μ_0, …, μ_{P−1}, with
  μ_{φ+1} = μ_φ P_π. Each is a product over units, because the units are
  independent.
- The gain g(π) = (1/P) Σ_φ μ_φ(r) does not depend on the start. Here
  r(x) = Σ_v ∫₀¹ ∏_{u∈K(v)} R_u is the day's reward.
- The Poisson equation

      h(x) = r(x) − g(π) + E[h(X₁) | x, π]

  has a bounded solution on the whole state (phase included), unique up
  to one additive constant. Sum the skeleton's bounded solution over a
  cycle (Meyn and Tweedie 2009, ch. 17). The discounted values then
  expand as in §2 in the Abel sense.

κ is far too small to use numerically, as §5 says. It only shows that h
is bounded.

## 4. The improvement step and what it guarantees

Let π′ choose each day, among candidates that include π's own first day,
the candidate a that maximizes

    Q(x, a) = E[ r(x, a) − g(π) + h(X₁) | x, a ],

against the worst player pick. Then define Δ_t = Q(X_t, A_t) − h(X_t),
where A_t is π′'s choice and X_t is the state under π′ against any player.
The pick actually made does at least as well as the worst pick, so
telescoping the Poisson equation gives

    E Σ_{t<T} r_t ≥ T·g(π) + h(x) − E h(X_T) + E Σ_{t<T} Δ_t.        (1)

(With Δ_t defined from the realized pick, (1) holds with equality.)

The sign of Δ_t depends on the phase of play (F5):

- **After acquisition.** The player has no choice, so Q(x, π(x)) = h(x)
  by the Poisson equation. π′ maximizes Q over a set that contains π's
  day, so Δ_t ≥ 0.
- **During acquisition.** The player picks among the offered lessons, and
  h assumes π's lesson order, so Q(x, π(x)) under the worst pick may fall
  below h(x). Whatever the action and the pick, r ≥ 0 gives

      Δ_t ≥ −g(π) − osc(h) ≥ −(N + osc(h)).

  The number of acquisition days has finite mean E τ_acq under π′ and
  every player (problem 49 Q2(a), whose argument lets the scheduler and
  the player change their choices each day).

So E Σ_{t<T} Δ_t ≥ −(N + osc(h))·E τ_acq. With h bounded, (1) gives

    liminf (1/T) E Σ_{t<T} r_t ≥ g(π).

If each post-acquisition day's choice is within ε of the best Q in
expectation, the bound is g(π) − ε. This is Howard's improvement step for
the average criterion (Puterman 1994, §8.6), proved here directly from a
bounded h.

**No bias claim (F2).** Puterman §8.6 improves the bias only with a tie
rule (keep π's action wherever it attains the maximum) and a single
recurrent class under π′. Here π′'s extras depend on the joint state, so
§3's independence does not carry over to π′, and its recurrence is not
shown. This note therefore claims gain only. Greatest bias at equal gain
remains the aim of §2, not a property of the rule.

**Rollouts estimate Q.** All candidates' rollouts last the same H days and
follow π after the first day (`continuation` = `courseActions`). By the
Poisson equation,

    E[ Σ_{t<H} (r_t − g(π)) + h(X_H) ] = Q(x, a).

The term H·g(π) is common to every candidate, so the score
Σ_{t<H} r_t + h(X_H) ranks candidates exactly as Q does. Sampling adds
noise, which belongs to ε.

**Why the discounted status quo is not admissible, and this step is
(F7).** O0 scores discounted integrals with note 41 §3's (L + U)/2 leaf.
That leaf is not v_δ(π), so O0 does not even guarantee a larger
discounted value than π, and still less a gain against g(π). A positive
discount can trade gain for transient reward (the resolution of 48,
summarized in note 46 §6). Neither option has a certified error today,
but the two errors differ in kind:
- **The undiscounted step's error is numerical.** It comes from the grid,
  the truncation and the samples, and goes to zero with computation, so
  the exact step is the objective's own improvement step and §4's bound
  holds in the limit.
- **The discount's error is structural.** It does not vanish with
  computation, and no stated bound on it exists, which is what note 46 §7
  requires before a discount is admissible.

## 5. Computing h at a leaf

h is fixed up to **one** constant across all phases (F1). Set
μ_0(h) = 0. The Poisson equation, averaged over μ_φ, gives the phase
offsets

    c_φ := μ_φ(h) = − Σ_{k<φ} ( μ_k(r) − g(π) ),    φ = 0, …, P − 1,

which are consistent around the cycle because Σ_{k<P}(μ_k(r) − g(π)) = 0.

**Maintenance leaves** (every node learned, phase φ). Then

    h(x) = c_φ + Σ_{t≥0} [ E_x r_t − μ_{φ+t}(r) ],

where E_x r_t = Σ_v ∫₀¹ ∏_{u∈K(v)} m_u(t+s | x) ds by independence, and
m_u(τ | x) is unit u's expected recall at time τ from its state in x. The
series compares x with the stationary law at the same phase, so it
converges by §3: its terms shrink geometrically on the skeleton.

Each m_u, and each unit's periodic stationary mean recall, comes from a
one-dimensional chain: stability on [1/20, C], with reviews at the
phase-determined dates. It can be tabulated once per course and budget on
a stability grid, for each phase and start age. By independence, the
stationary reward is taken inside the day integral:

    μ_φ(r) = Σ_v ∫₀¹ ∏_{u∈K(v)} E_{μ_φ}[R_u(s)] ds,

with each unit's stationary mean recall taken at each time s of the day.
A product of day-averaged means is a different number. g(π) is the phase
average of μ_φ(r).

Leaves just after acquisition can have start ages beyond P, for units
not exercised during a long acquisition. Apply one exact review
transition at the unit's first basket date, which maps such a state onto
the table.

**Acquisition leaves.** Extend the rollout under π until acquisition ends,
at a time τ with finite mean, and add the maintenance value there at the
phase of X_τ:

    h(x) = E[ Σ_{t<τ} (r_t − g(π)) + h(X_τ) ]

(optional stopping, with h bounded and E τ < ∞). With the offsets c_φ
fixed above, a rollout that ends acquisition at a different phase is
charged on the same scale. Without them, a phase-dependent constant would
bias the ranking.

**What is not yet certified.** The truncation and grid errors have no
proved bound yet, and κ is too small to give a usable one. So the error ε
of §4 is not certified. The day log keeps reporting the gain bound g\_,
and reports no bias-loss bound in regime L, until a certified error for ĥ
exists. That is a computation for the builder, not a question for the
objective.

## 6. Rule

Below the hold budget, when every lesson fits (regime L):
1. **Aim.** The planner seeks the greatest gain within Π_B, then the
   greatest bias at that gain where bias is defined (§2). This is note
   46's criterion, with no added parameter. Only the gain part is
   guaranteed by the rule below.
2. **Scoring.** Each candidate first day is scored by H-day rollouts under
   the basket rule π, without a discount: the sum of daily rewards plus
   h(X_H), where h is π's relative value, against the worst pick on the
   first day (§4). The candidates always include π's own first day (the
   required basket, or π's lesson during acquisition), since §4's bound
   compares against it. δ is not used in regime L.
3. **Leaf value.** Use §5, with h fixed up to one constant through the
   phase offsets c_φ. At a maintenance leaf, use the per-unit independence
   formula. At an acquisition leaf, extend the rollout under π to the end
   of acquisition, centre on g(π), and then apply the maintenance formula.
4. **Guarantee.**
   - With exact post-acquisition scores, the planner's lower long-run
     average is at least g(π) against every player, and at least
     g(π) − ε with per-day error ε.
   - Whatever the scoring error, g\_ holds against every player (problem
     49 Q2(a)).
   - The day log changes only once a certified error bound for ĥ exists
     (§5).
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
