# Open problem 48: planning for the bias criterion, and whether quitting changes it

**Answered.** Stability rounding admits a two-root counterexample at every discount. An affordable singleton has a certified gain-optimal continuation. The quit objective diverges on a learned root throughout the proposed hazard range. [Research note and proofs](48-bias-terminal-value-resolution.md)

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data or experiments. Written to the question standard
(decision 2026-11-25; [Q1–Q12](../reviews/research-question-quality.md#the-standard-for-future-open-problems)).
Raised by [note 46](46-the-learning-objective.md), which fixes the
scheduler's objective as gain first, then bias (Blackwell optimality), and
lists what existing results cannot settle.

## 0. The problem in one paragraph

The scheduler is a receding-horizon planner. It scores candidate plans a
few days ahead and adds a terminal value for the state they reach. Note 41
gave computable lower and upper terminal values for a *discounted*
objective. Their gap grows like N/δ, so they say nothing as δ → 0. The
project's objective is now the bias criterion, which needs no δ. We need
(Q1) a terminal value the planner can compute under that criterion, with a
loss bound, and (Q2) to know whether the possibility that a player stops
playing changes which policy is optimal enough to matter.

## 1. Decision this sets

| Outcome | What the project does |
|---|---|
| Q1 positive: computable bounds L_h ≤ h ≤ U_h with a loss bound | `game/src/core/value.ts` uses them; δ is removed from the planner |
| Q1 positive only for discounted values with an explicit δ₀(model) below which the discounted optimum is bias-optimal | The planner keeps a discount, set to that δ₀ by formula (not by choice). Withdrawn note 45 maps here |
| Q1 negative (no finite-state Blackwell policy, or no computable bound) | The planner keeps δ = 1/180 marked provisional, and the shipped rule is the best certified approximation the answer gives, with its loss stated in the day log |
| Q2: the bias-optimal policy loses at most 1% of the hazard-aware optimum for every hazard in the declared range | Quitting is ignored by the scheduler |
| Q2: it loses more | The objective is amended to the hazard-aware form with the minimax-regret policy over the declared range, recorded as a decision |

## 2. Hard constraints (with sources)

- **C1. Objective.** Maximize gain g = lim inf (1/T) E ∫₀^T Σ_{v learned}
  ∏_{u∈K(v)} R_u(t) dt, then, among gain-optimal policies, the bias
  (note 46 §5). Unit value v = 1 per node (note 41 §1).
- **C2. Model.** Exactly the model of [note 41](41-open-problem-value-of-a-learned-unit.md)
  §1: units and nodes on a fixed containment DAG; per-unit FSRS-4.5 with
  default weights, stability capped at 3650 days and post-lapse stability
  capped at min(S, ·); a review of v costs 1.5 + 0.5|K(v)| minutes and a
  lesson 8 + 0.5|K(v)| minutes; lesson success ρ ∏_{w∈G(v)} R_w with
  ρ ∈ (0, 1); daily budget B minutes; g = s = 0 for item scoring. The
  daily decision clock and update timing of 41's resolution §1 apply.
- **C3. Who chooses.** The scheduler chooses reviews, lesson count ℓ and
  an offer of min(ℓ + 1, |F|) feasible frontier lessons; the player picks
  adversarially among them ([note 47](47-lesson-menu-size.md); decision
  2026-11-24, the player chooses what to build).
- **C4. No learner data.** No quantity is estimated from learners
  (decision 2026-11-25). The quit hazard in Q2 enters only as the declared
  range below.
- **C5. Planner shape.** The planner evaluates at most 7 candidate plans
  10 days ahead with 8 rollouts each (note 10; `game/src/core/planner.ts`).
  A terminal value must be computable inside one rollout leaf in time
  linear in Σ_v |K(v)| times a factor stated in the answer.

## 3. Definitions

- **State x:** the learned flags and the (S, D, age) of every learned
  unit at the start of a day.
- **Relative value h(x):** the bias of an optimal (Blackwell) policy from
  x, normalized so that h(x_ref) = 0 at the state x_ref in which no unit is
  learned.
- **Planner loss:** V(policy) measured by C1: first the difference in
  gain; if the gains are equal, the difference in bias from the start
  state.
- **Quit hazard h_q:** a constant daily probability that the player stops
  for good. After stopping there are no actions; recall keeps decaying under
  C2 and still counts in the objective (note 46 §3).

## 4. Questions

**Q1. A terminal value for the bias criterion.** (a) Prove or refute that
the model of C2 with stabilities rounded to a stated finite grid has a
Blackwell-optimal stationary policy, and that its relative value h on the
grid differs from the continuous model's by a stated amount. (b) Give
computable functions L_h ≤ h ≤ U_h in the form of 41 §3 (a pass over
node–unit incidences for a fixed continuation), whose gap does not grow
without bound as the course grows at fixed depth and per-node unit count.
(c) Give the analogue of 41 §4's loss bound (9) for a planner using
(L_h + U_h)/2 at the leaves under C1. (d) If (a) holds but (b) does not,
give δ₀ as an explicit function of the C2 parameters, N and B such that
every discounted-optimal policy with δ < δ₀ is bias-optimal, or prove that
no such function exists.

Fallback, in order: (b) and (c) for one node with one unit; (d) alone.

**Q2. Whether quitting matters.** Under the hazard-aware objective
E ∫₀^∞ K(t) dt with quit time distributed geometrically with daily hazard
h_q ∈ [0, 1/667], compute the worst relative loss, over h_q in that range
and over start states, of the bias-optimal policy against the hazard-aware
optimum. State whether it is at most 1%. If it is larger, give the
minimax-regret policy over the range. Also give, as a function of the C2
parameters, the largest h_q at which the loss stays at most 1%.

The range is a declared convention, and this is its source. The economy's
calibration puts a full course at N = 200 nodes and the slowest pace at
λ₋ = 0.3 lessons per day (note 11 §1.1), so the slowest player needs about
200 / 0.3 ≈ 667 days. The range is every hazard whose expected stay is at
least that long: the players for whom the whole course is designed. The
answer must state how its verdict changes if the upper end is doubled or
halved.

Fallback: Q2 on a path graph of 20 nodes.

## 5. What the answer must be

Formulas and bounds the game computes from the model of C2 and the
current state, with no fitted quantities. Each states when it is exact,
its error otherwise, and its cost per evaluation. Proofs may use the
FSRS-4.5 forms; a result needing only monotonicity and the cap should say
so.

## 6. Latitude check

Two answers a researcher could give, and whether they would lead to
different decisions:

- **Q1.** A researcher could answer (b) with bounds that are tight only
  for small graphs, or answer only (d) with a δ₀ that is far smaller than
  any useful discount. Both comply. The table in §1 maps each to a fixed
  action (use the bounds; set δ to the formula; or keep δ provisional with
  the loss logged), and (b) is required to stay bounded as the course grows
  at fixed depth. So they do not leave the decision open.
- **Q2.** A researcher could pick another hazard law, or another loss
  measure. Neither is allowed: the law is geometric, the range is fixed
  with its source, the threshold is 1%, and the loss is relative to the
  hazard-aware optimum. A compliant answer is a number and a yes or no,
  which selects one row of §1. The 1% threshold is the one free number
  here; it is the tolerance below which the project treats two policies as
  equal, and the doubled/halved sensitivity shows whether the verdict
  hangs on it.
- **Objective.** The researcher does not choose it (C1).
