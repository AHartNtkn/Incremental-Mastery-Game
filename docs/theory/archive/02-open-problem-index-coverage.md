# Optimal review scheduling when practice exercises overlapping skills

**Resolved.** Assumption M permits both a reversal with age and a reversal with
exercise price, even with exponential forgetting. Fixed stability gives an
increasing index at every discount. Even in that case, no scheduler can
attain the proposed relaxation in general under replication, and the greedy
rule has arbitrarily small value relative to optimum on a two-skill laminar
tree. The research note gives proofs, checks both named memory models,
solves a concrete first decision for the five-skill toy, and derives a
budget-feasible policy with a tight replication benchmark.
[Research note and certificates](03-index-coverage-resolution.md)

The questions below record the model and conjectures posed on 2026-11-23.
Their original motivation and the wider research program are in the
[formulation](../01-formulation.md).

## Why this problem

We are building an adaptive mastery-learning system (a game whose inner loop
is Math Academy-style lessons and spaced reviews, starting with 4th-grade
math). Math problems exercise several skills at once, so reviewing an
advanced topic also reviews the simpler skills it contains ("implicit
repetition"). The scheduler has to decide, each day, which tasks to assign so
that the learner keeps as much as possible in memory.

Spaced-repetition scheduling without overlap has optimality results
(Tabibian et al. 2019; Hunziker et al. 2019; Ye, Su & Cao 2022). Overlap has
been modelled (DAS3H, Choffin et al. 2019) and handled with heuristics
(Choffin, Popineau & Bourda 2021; Math Academy's proprietary "Fractional
Implicit Repetition"), but we found no result that says which policy is
optimal or near-optimal when one task strengthens several decaying skills.

If the conjecture below holds, the entire scheduler is *derived*: fit a
memory model, tabulate one two-dimensional index function, and each day run
a greedy weighted covering. Every function in the engine would follow from
the model and the objective, with nothing hand-tuned. If it fails, a
counterexample tells us what extra structure the correct policy needs, which
is also what we need to know.

## 1. Model

**Components.** A finite set U of components (atomic skills), |U| = N, each
with a value v_u > 0.

**Memory state.** Component u has state x_u = (s_u, e_u): stability s_u > 0
and days since last retrieval e_u ∈ ℕ. Its recall probability is

  R_u = f(e_u / s_u),

with f : [0, ∞) → (0, 1] continuous, strictly decreasing, f(0) = 1.

**Retrieval event.** When u is exercised in state (s, e), with R = f(e/s):

- with probability R it succeeds, and s ← s · G(R, s), e ← 0;
- with probability 1 − R it fails, and s ← s · H(R, s), e ← 0.

If u is not exercised during a day, e ← e + 1 and s is unchanged.

**Assumption M (spacing effect).** G ≥ 1, H ≤ 1; G(R, s) is nonincreasing
in R (retrieving at lower recall gives a larger stability gain) and
nonincreasing in s.

**Tasks.** A finite set 𝒯 of tasks. Task a has a time cost c(a) > 0 and a
component set K(a) ⊆ U. Doing a task is one retrieval event on every
u ∈ K(a). Overlap is the whole point: K(a) ∩ K(b) ≠ ∅ in general, and
c(a) < Σ_{u∈K(a)} c({u}) (one advanced problem is cheaper than separate
reviews of its parts).

**Budget.** Each day the scheduler picks a set of tasks S_t with
Σ_{a∈S_t} c(a) ≤ B. A component covered by several tasks on the same day is
exercised once. This once-per-day rule is a model assumption. M permits a
successful review at recall one to increase stability.

**Observation (Assumption O).** The outcome of every exercised component is
observed. (In math, a worked solution shows which step failed.) So the state
is fully observed. For the joint MDP, specify a joint outcome law with the
stated conditional marginals (for example, independent retrievals given
the current state and action).

**Objective.** Maximize E Σ_{t≥0} β^t Σ_u v_u R_u(t), with β ∈ (0, 1).
Here R_u(t) is the recall at the start of day t. The sum is a discrete,
discounted area under the recall curve.

## 2. The frequency relaxation

**Single-component problem.** Fix the initial state of each component. Let
V_u(ρ) be the largest uncharged, unnormalized discounted reward subject to
the expected discounted exercise frequency
(1 − β) E Σ β^t 1[exercised at t] ≤ ρ. V_u is concave and nondecreasing
(mix policies). For the separate priced problem, charge p per exercise.

**Proposition (relaxation bound).** Let A be the |U| × |𝒯| incidence matrix
(A_{ua} = 1 iff u ∈ K(a)). Then

  OPT ≤ V* := max { Σ_u V_u(ρ_u) : ρ ≤ A y, c·y ≤ B, y ≥ 0, ρ ∈ [0,1]^U }.

*Sketch.* Under any policy, let y_a be the discounted frequency of task a
and ρ_u that of component u. Then ρ_u ≤ (A y)_u and c·y ≤ B. Under
the stated local transition probabilities, the conditional law of exercise
given u's own history yields a randomized single-skill policy with the same
marginal trajectory. Its contribution is at most V_u(ρ_u). ∎

**Proposition (decomposition).** By concave duality,

  V* = min_{π ≥ 0, λ ≥ 0} [ λB + Σ_u max_ρ (V_u(ρ) − π_u ρ) ]
    subject to Σ_{u∈K(a)} π_u ≤ λ c(a) for every task a.

So V* splits into N single-component problems, each with its own exercise
frequency price π_u, equivalent to an ordinary per-exercise charge
p_u = (1 − β)π_u. The task constraints bound the summed frequency prices
by each task’s cost at the time price λ. ∎

Both propositions are proved with these conventions in
[section 3 of the research note](03-index-coverage-resolution.md#3-what-the-frequency-relaxation-proves).

## 3. The conjecture

Let W_u(s, e) be the Whittle index of the single-component problem: the
exercise price at which exercising and resting are equally good in state
(s, e).

**Index-coverage policy.** Each day, compute w_u = W_u(x_u) for every
component. Choose tasks greedily: repeatedly add the task with the largest
ratio Σ_{u∈K(a) not yet covered today} w_u⁺ / c(a), while the budget allows.

### Conjecture A (single component: threshold structure and indexability)

Under Assumption M and mild regularity on f, G, H:

1. At every per-exercise price p, there is an optimal threshold policy in
   elapsed time: exercise iff e ≥ e*(s, p), i.e. iff R ≤ r*(s, p).
2. The problem is indexable: the set of states where resting is optimal
   grows monotonically in p.
3. W(s, e) is nondecreasing in e for fixed s.

Part of the task is finding natural sufficient conditions on (f, G, H) and
checking them on the two concrete families in section 5.

### Conjecture B (overlap: the index-coverage policy is near-optimal)

Under Conjecture A's hypotheses, the index-coverage policy is near-optimal in
at least one of these senses (strongest first):

- **B1 (asymptotic optimality).** Take an instance (U, 𝒯, c, v, B) and
  replicate it n times with budget nB, letting tasks act only within a copy.
  Then the policy's value per copy converges to V* per copy as n → ∞. This is
  the analogue of Weber & Weiss 1990 for overlapping actions. It may need a
  global-attractor condition like theirs, or an LP-priority variant as in
  Verloop 2016.
- **B2 (constant factor).** For every instance, policy value ≥ (1 − 1/e) V*,
  or some explicit α(instance) · V* where α depends only on the overlap
  structure (e.g. max |K(a)|, or the degree of each component in the task
  hypergraph).
- **B3 (structured overlap).** B1 or B2 holds when the task family is
  laminar along a forest (every two K(a) are nested or disjoint), which is
  the "full encompassing trunk" case in Math Academy's terms.

**What would most help us, in order:** a proof of A; a proof of B in any of
its forms; a counterexample to B together with the policy class that fixes
it; or (least, but still useful) a proof of A plus numerical evidence on B.

### The role of the daily budget

Within one day, the sum of the nonnegative weights on covered components is a
monotone submodular function. Equal costs give a cardinality constraint and
the usual greedy coverage guarantee. With the general costs allowed here,
a high-density task can exclude every valuable task for the rest of the day.
Across days the issue also concerns the benchmark itself. Discounted average
frequencies allow a scheduler to concentrate exercises on a day when they
could never all fit, even after pooling many copies.
[Counterexamples and replacement policies](03-index-coverage-resolution.md#4-b1-fails-for-every-policy-in-one-laminar-instance)

## 4. Extensions (not required; listed for whoever wants them)

- **Lessons (arms arriving).** Unlearned components have R = 0. A lesson
  task introduces a new component, and its success probability depends on
  the current R of prerequisite components (a DAG). Does the index structure
  survive, with a lesson's index equal to its expected marginal value?
- **Conjunctive observation.** Drop Assumption O: only "task a succeeded iff
  all u ∈ K(a) were retrieved" is observed (DINA with forgetting). This makes
  the problem a POMDP.
- **Imperfect implicit practice.** Exercising u inside a larger task gives a
  weaker update than reviewing u alone (efficacy η ∈ [0, 1]).
- **Learner uncertainty.** Unknown per-learner parameters (Bayesian, or
  learned online).

## 5. Concrete instances to test on

**(i) Exponential / half-life.** f(x) = 2^(−x), G ≡ g > 1, H ≡ h < 1.
(Settles & Meeder 2016; the memory model in Hunziker et al. 2019.)

**(ii) FSRS-4.5 form, difficulty held fixed.**
f(x) = (1 + (19/81) x)^(−1/2), so f(1) = 0.9;
G(R, s) = 1 + e^(w8) (11 − D) s^(−w9) (e^(w10 (1 − R)) − 1);
H(R, s) = w11 D^(−w12) ((s + 1)^(w13) − 1) e^(w14 (1 − R)) / s.
Use the published FSRS-4.5 defaults and the Good rating for a success. G
satisfies the monotonicities in M. The displayed raw lapse multiplier H can
exceed one. The research note checks this family directly.

**Toy overlap instance.** U = {x, y, z, p, q}. Tasks: {x}, {y}, {z}, {p},
{q}, {x, y} (cost 1.2), {y, z} (cost 1.2), {x, y, z} (cost 1.5),
{p, q} (cost 1.3). All singletons cost 1. B = 2 per day. Small enough for
exact dynamic programming on a truncated state space, so B can be checked
numerically before it's proved.

## References

- Adelman, D. & Mersereau, A. J. (2008). Relaxations of weakly coupled
  stochastic dynamic programs. *Operations Research*.
- Choffin, B., Popineau, F., Bourda, Y. & Vie, J.-J. (2019). DAS3H: Modeling
  student learning and forgetting for optimally scheduling distributed
  practice of skills. *EDM 2019*. arXiv:1905.06873.
- Choffin, B., Popineau, F. & Bourda, Y. (2021). Extending adaptive spacing
  heuristics to multi-skill items. *JEDM* 13(3).
- Hawkins, J. T. (2003). A Lagrangian decomposition approach to weakly
  coupled dynamic optimization problems. PhD thesis, MIT.
- Hunziker, A. et al. (2019). Teaching multiple concepts to a forgetful
  learner. *NeurIPS 2019*. arXiv:1805.08322.
- Nemhauser, G., Wolsey, L. & Fisher, M. (1978). An analysis of
  approximations for maximizing submodular set functions. *Math.
  Programming*.
- Settles, B. & Meeder, B. (2016). A trainable spaced repetition model for
  language learning. *ACL 2016*.
- Skycak, J. Individualized spaced repetition in hierarchical knowledge
  structures. justinmath.com.
- Tabibian, B. et al. (2019). Enhancing human learning via spaced
  repetition optimization. *PNAS* 116(10).
- Verloop, I. M. (2016). Asymptotically optimal priority policies for
  indexable and nonindexable restless bandits. *Annals of Applied
  Probability*.
- Weber, R. R. & Weiss, G. (1990). On an index policy for restless bandits.
  *J. Applied Probability*.
- Whittle, P. (1988). Restless bandits: activity allocation in a changing
  world. *J. Applied Probability*.
- Ye, J., Su, J. & Cao, Y. (2022). A stochastic shortest path algorithm for
  optimizing spaced repetition scheduling. *KDD 2022*.
