# Open problem 36: certifying the route set of a long gate item

[Resolution and proofs for Q1–Q4](37-certifying-route-sets-resolution.md)

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data. Raised by the first interface slice built under
[brainstorm 08](../../brainstorm/08-building-teaching-interfaces.md).

## Setting

A gate item is a whole task in an interface. A route is a sequence of
committed moves from the givens to a state the checker accepts. Each move
has one owning unit. The DAG's edges into the item's node are the nodes
called on **every** admitted route (note 15 §7.13 item 2, §7.14 item 2),
and the gate is valid only if no route avoids the claim (§7.12 item 6,
two distances d₊ ≤ b < d₋) and no tie leaves units on some routes but not
all (§7.11 item 8). "Admitted" means: within the item's move cap b, made of
sound commits, and irredundant (no proper subset of the moves is itself a
success).

The interfaces compute this by running the real interface code:
breadth-first over sets of committed moves (reorderings of the same moves
are one node, keyed by label-free canonical keys), expanding only sound
commits, keeping a success only if no smaller success is a subset of it,
and pruning a partial set when its unconsumed commits exceed what the
remaining moves could consume (each move consumes the products of at most
k earlier commits). That search is exact, and it reports when it hits its
state limit instead of reading the cutoff as "no other route".

The workspace is **monotone**: moves only add objects, incidences and
statements; nothing is deleted. Objects have numeric realizations, so a
move can create new objects (crossings) whose number grows with the
objects present. Some moves are **construction** moves (they add objects)
and some are **statement** moves (they add statements and need objects as
premises).

## What happened

Items with caps up to 8 were exhausted in seconds (64,224 states for the
largest). An item with cap 12, which calls a construction node as a tool
and needs 8 construction moves plus 4 statement moves, could not be
exhausted: every route of at most 5 moves was checked at 400,000 states,
and the number of distinct construction sets grows about 13-fold per
construction move (1,084; 12,154; 156,238; 2,270,901 for 3 to 6 moves).
At 8 construction moves that is about 10⁸–10⁹ sets before any statement
moves. So its routes, its edges and its forcing claim cannot be certified,
and they stay provisional.

Long whole-task gates are unavoidable: a construction node's gate is the
whole construction, and a node that calls tools has routes at least as
long as its own body.

## Questions

**Q1. Exact methods that scale.** For a monotone workspace with numeric
realization and sound/unsound commits, give a sound and complete method
for (a) the forced and possible unit sets over admitted routes within a cap
and (b) the two distances for a route predicate, whose cost does not grow
with the number of reachable construction sets. Candidates to evaluate:
regression from the checker's goal (which needs abstract objects whose
realization is fixed only later); relevance analysis on a relaxed
(delete-free) planning graph; symmetry reduction; partial-order reduction
beyond set keys; bidirectional search. For each, state when it is exact,
and give its cost in terms the builder can compute before running it.

**Q2. Composition.** Calls are matched by contract (§7.15 item 4): a
stretch of a route that matches an admitted route of a provider node is a
call of that node. Under what conditions can a caller's route set be
computed from its callees' route sets plus a search over the caller's own
moves with calls as single macro moves, so that the forced and possible
node sets, and the two distances, come out the same as the full search?
Give the condition as a check on the providers (for example, that the
provider's outputs and side products are fixed by its contract and no
caller can use a provider's intermediate object). If the condition fails,
what is the smallest additional search that restores exactness?

**Q3. Certifiable item design.** When neither Q1 nor Q2 applies, which
item-design operators keep the route set certifiable at the least cost to
what the gate certifies: choosing givens so that fewer construction moves
are possible (more points fixed, fewer objects drawn), palette masks,
tighter caps, or splitting the item? Each changes the item's claim
differently (§7.12 item 7: a restricted pass earns credit only in its own
format). Give a rule that picks among them by declared cost, without
learner data.

**Q4. Partial certificates.** If a route set cannot be exhausted, what can
be stated soundly from a search that completed every route up to length
k < b: for example, d₋ > k for every predicate, or that every route of
length ≤ k calls a given node. Is there a procedure that turns such a
partial result into a valid DAG decision (an edge kept as provisional,
the cap lowered to k, the item rejected), and what does each choice cost?

## What the answer must be

Rules a builder can apply alone, stated for any domain with a monotone
workspace and numeric realization. Each rule should say what to compute,
when it is exact, and what to report when it is not.
