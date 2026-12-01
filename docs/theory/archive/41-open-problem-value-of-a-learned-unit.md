# Open problem 41: the long-run value of a learned unit, and which lessons to offer

**Resolved.** The maintenance value, terminal bounds, player-choice rule and
daily lesson-count test use the declared model and the current practice record.
The loss guarantee distinguishes full look-ahead from the simulator's restricted
search. [Research note and proofs](41-learned-unit-value-resolution.md)

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data or experiments. Raised by
[note 10](../10-simulation-results.md) round 3 ("a properly long-horizon value
for a newly learned topic … is the principled fix; the 0.9 blend is a
stand-in") and by the readiness cutoff of 0.45 that the engine uses with no
derivation. Both are listed as open in
[`decisions.md`](../../decisions.md) ("The scheduler is derived, not copied
from Math Academy").

What we're asking for: a terminal value the scheduler can compute for the
units a learner holds, and a rule, derived from that value, for which new
lessons to offer when the learner, not the scheduler, picks among them.

## 0. The problem in one paragraph

A receding-horizon planner simulates candidate plans for a few days and
scores what is known at the end as if nothing more will ever be done. That
undervalues a newly learned unit, because in fact it will be maintained.
In simulation, giving the planner a *correct* model of a slow learner made
it worse, and a crude fix (half-assume maintenance at 90% recall) only
halved the damage. We want the value of a learned unit under continued
optimal maintenance, net of the review time that maintenance costs, in a
form a planner can evaluate many times a day, and we want the lesson-offer
rule that follows from it.

## 1. Setting

**Units and nodes.** A finite set U of units. A fixed DAG over nodes; each
node v has a unit set K(v) ⊆ U (its own new unit plus the units it calls,
by containment). A node's strict predecessors are learned before it. One
new unit per lesson.

**Memory.** Each learned unit u has its own state m_u = (S_u, D_u, t_u)
(stability, difficulty, last practice time) under FSRS-4.5 with default
weights, and recall R_u(t) = (1 + (t − t_u)/(9 S_u))^(−1). Stability is
capped at S_max = 3650 days, and the post-lapse stability is capped at
min(S, ·) (note 09). Practising a node is a retrieval attempt on every
u ∈ K(v); each receives the FSRS update for a success or failure at its own
current R_u.

**Response laws.** A scored item on node v succeeds with probability
g + (1 − s − g) ∏_{u∈K(v)} R_u (declared conventions g, s; take g = s = 0
if that helps). A lesson on a frontier node v succeeds with probability
ρ ∏_{w∈G(v)} R_w, where G(v) = K(v) minus v's new unit, ρ ∈ (0, 1) a
declared ceiling. A success makes the new unit learned with initial
stability S₀; a failure still exercises G(v).

**Time.** Each day has a budget of B minutes. A review of v costs
c_v = 1.5 + 0.5|K(v)| minutes and a lesson ℓ_v = 8 + 0.5|K(v)| (declared;
[note 44](44-open-problem-standard-durations.md) asks how to set them).

**Objective** (note 01 §2 with unit values): maximize
E ∫₀^∞ e^(−δt) Σ_{v learned} ∏_{u∈K(v)} R_u(t) dt, the discounted expected
number of nodes the learner could perform. The simulations report the
undiscounted 180-day average of the same sum; either is acceptable if the
answer says which.

**Who chooses what.** Each day the scheduler chooses the reviews, how many
lessons, and a *ready set* of frontier nodes. The player picks which ready
nodes to learn (decision 2026-11-24). The model parameters are the declared
defaults; the scheduler sees the player's own practice record and nothing
fitted from other learners.

**The planner today.** Each day it scores 7 candidate plans by simulating
each 10 days ahead 8 times (a coverage-per-minute review rule as the
continuation policy, common random numbers), adds a 30-day decay estimate
of what is known at the end assuming nothing more is done, and runs the
best. A frontier node is ready if its lesson success probability is at
least 0.45.

## 2. What happened

On a 200-node layered graph at 15 min/day for 180 days (12 simulated
learners per cell; standard errors 0.3–1.0):

| Learner | planner, true default model | planner, model refit online |
|---|---|---|
| default | 65.0 | 64.8 |
| slow | 53.5 | 50.3 |
| weak implicit transfer | 58.9 | 57.2 |

The refit recovered the slow learner's parameters in 11 of 12 runs, so the
loss came from acting on a correct, pessimistic model. Extending the
look-ahead to 20 days did not help. Removing the 0.45 cutoff changed
nothing (it rarely binds once reviews keep prerequisites fresh). Replacing
the terminal estimate by one that half-assumes maintenance at 0.9 helped
everywhere (+0.7, −0.3, +0.6) and cut the refit's loss from −3.2 to −1.9
(slow) and −1.7 to −0.8 (weak), but did not remove it. Under an optimistic
model the planner pushes toward lessons, which happens to compensate for
its myopia.

## 3. Questions, most valuable first

**Q1. The value of a learned unit under maintenance.** Let λ ≥ 0 be the
price of a review minute (the budget's multiplier). For a single node v
whose units are learned, define W_λ(m) as the supremum over review
policies of the discounted expected value of ∏_{u∈K(v)} R_u minus λ times
discounted review minutes, from memory state m. Give W_λ, or computable
upper and lower bounds within a stated gap, for the capped FSRS law. Then
extend to the coupled case: nodes share units, so reviewing v also
maintains part of every node that shares units with it, and learning a
later node w that calls u adds implicit practice of u. State when a sum of
per-node or per-unit values (an index decomposition, in the spirit of
Whittle) is exact or within a bounded factor of the coupled value, and how
λ is set from B.

Fallback: W_λ for one isolated unit (|K(v)| = 1) in closed form or as a
one-dimensional fixed point, with the stability cap making the long-run
maintenance cost per day finite.

**Q2. A terminal value that makes a correct model help.** Using Q1, give a
terminal value V(m) for the planner such that, with horizon H and the
model the learner actually follows, the planner's loss against the optimal
policy is bounded by a quantity that does not grow when the model becomes
more pessimistic. Explain the round-3 result: is the planner's myopia about
the value of *future lessons* (not only of learned units) a second cause,
and if so, what term must V also carry (for example, the value of the
frontier that a learned unit opens)? A sufficient condition on V under
which planning with the true model is never worse in expectation than
planning with a misspecified one is the ideal answer.

Fallback: bounds on the true terminal value from above and below that a
planner can use to sandwich candidate plans, with the gap stated in model
parameters.

**Q3. Which lessons to offer when the player picks.** Replace "ready if
lesson success ≥ 0.45" with a rule derived from Q1. The scheduler fixes
the number of lessons today and a ready set; the player then picks any
ready node. Give the ready set that maximizes the objective against
(a) a player who picks adversarially within the set and (b) a player who
picks uniformly, and the loss of each against a scheduler that picks
itself. The rule should be a test the scheduler computes per frontier node
(for example, the expected gain of attempting v now, ρ∏R_w times the value
of learning v plus the practice value of a failed attempt, minus λ ℓ_v,
compared with the best other use of those minutes). Say whether a
threshold on lesson success probability can ever be optimal, and if so
what it depends on.

**Q4. Number of lessons per day.** With Q1's values, when is it optimal to
spend the whole remaining budget on lessons, and when to hold minutes back
for future reviews of what the lessons create? A rule in terms of λ and
the per-unit maintenance cost from Q1 is enough.

## 4. What the answer must be

Rules the scheduler computes from the declared model and the player's own
record, with no fitted parameters from other learners: a formula or a
small fixed-point computation per unit or node, cheap enough to evaluate
inside a rollout, with its exactness or error bound stated. Proofs may
assume the FSRS-4.5 functional forms above; if a result needs only
monotonicity and the cap, say so, so it survives a change of memory law.
