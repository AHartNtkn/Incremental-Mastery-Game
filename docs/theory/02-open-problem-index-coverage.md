# Open problem: optimal review scheduling when practice exercises overlapping skills

A self-contained problem statement for an external researcher. Written
2026-11-23. Background and literature are in
[`01-formulation.md`](01-formulation.md), but this note is meant to be
readable on its own.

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
exercised once. (Same-day repeats give near-zero gain under Assumption M, so
this is a simplification, not a change.)

**Observation (Assumption O).** The outcome of every exercised component is
observed. (In math, a worked solution shows which step failed.) So the state
is fully observed and the problem is an MDP.

**Objective.** Maximize E Σ_{t≥0} β^t Σ_u v_u R_u(t), with β ∈ (0, 1).
This is the discounted "area under the recall curve" objective of Tabibian
et al. 2019 and Hunziker et al. 2019.

## 2. What is already established (with proof sketches)

**Single-component problem.** For one component, with action "exercise" or
"rest" each day and a charge π for each exercise, let V_u(ρ) be the best
value achievable with discounted exercise frequency
(1 − β) Σ β^t 1[exercised at t] ≤ ρ. V_u is concave and nondecreasing
(mix policies).

**Proposition (relaxation bound).** Let A be the |U| × |𝒯| incidence matrix
(A_{ua} = 1 iff u ∈ K(a)). Then

  OPT ≤ V* := max { Σ_u V_u(ρ_u) : ρ ≤ A y, c·y ≤ B, y ≥ 0, ρ ∈ [0,1]^U }.

*Sketch.* Under any policy, let y_a be the discounted frequency of task a
and ρ_u that of component u. Then ρ_u ≤ (A y)_u and c·y ≤ B. Under
Assumption O, u's trajectory depends on the rest of the system only through
its exercise times, so the rest acts as external randomness, and u's
contribution is at most V_u(ρ_u). ∎

**Proposition (decomposition).** By concave duality,

  V* = min_{π ≥ 0, λ ≥ 0} [ λB + Σ_u max_ρ (V_u(ρ) − π_u ρ) ]
    subject to Σ_{u∈K(a)} π_u ≤ λ c(a) for every task a.

So V* splits into N single-component problems, each with its own exercise
price π_u (Whittle's subsidy problem for that component), linked only through
a covering LP. Time is priced at λ; component u's exercise is priced at π_u;
and no task can be "profitable" at those prices. ∎

(These two propositions are my derivations and should be checked, but they
are standard Lagrangian-relaxation arguments for weakly coupled MDPs; see
Adelman & Mersereau 2008, Hawkins 2003.)

## 3. The conjecture

Let W_u(s, e) be the Whittle index of the single-component problem: the
exercise price at which exercising and resting are equally good in state
(s, e).

**Index-coverage policy.** Each day, compute w_u = W_u(x_u) for every
component. Choose tasks greedily: repeatedly add the task with the largest
ratio Σ_{u∈K(a) not yet covered today} w_u⁺ / c(a), while the budget allows.

### Conjecture A (single component: threshold structure and indexability)

Under Assumption M and mild regularity on f, G, H:

1. For every price π, the optimal single-component policy is a threshold in
   elapsed time: exercise iff e ≥ e*(s, π), i.e. iff R ≤ r*(s, π).
2. The problem is indexable: the set of states where resting is optimal
   grows monotonically in π.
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

### Why B is plausible but not obvious

Within one day, Σ_{u covered} w_u⁺ is a weighted coverage function, which
is monotone submodular, so greedy is (1 − 1/e)-optimal *for that day's
index weight* (Nemhauser, Wolsey & Fisher 1978). The hard part is across
days. Whittle indices price a component's exercise as if it could be bought
alone. With overlap it can't: exercising u forces exercising the other
components of the chosen task, possibly before they are due. Under
Assumption M those forced early exercises are low-value but not harmful for
this objective, which is the intuition for B. But the dual prices π_u in the
decomposition need not equal the dynamic indices W_u(x_u), and that gap is
exactly what B asks about.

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
Use the published default weights. (Check the exact form against the FSRS
documentation, open-spaced-repetition/fsrs4anki wiki; the shape matters more
than the version.) G here satisfies Assumption M.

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
