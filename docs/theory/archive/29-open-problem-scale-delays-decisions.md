# Open problem: scale, delays, and where decisions come from

Resolved in [Pricing the common DAG and identifying the decisions a proof tests](31-scale-delays-decisions-resolution.md).

Research ask, 2026-11-25. Procedure only: no subject content, no learner
data; each answer should be a rule the builder can apply alone. Follows
[note 15 §7.11](../15-skill-structure-formulation.md#711-rules-for-gates-generators-and-ties)
and [note 28](28-gates-generators-ties-resolution.md). Notation as in
[note 27](27-open-problem-gates-generators-ties.md) §1.

## H1. Choosing the DAG at realistic size

§7.11 item 1 chooses the common DAG exactly by enumerating designs, or by a
recursion over subsets of atoms when acyclicity is the only coupling. Both
are exponential in the number of atoms; subjects have hundreds.

> **H1.** (a) Give the complexity of choosing the best common DAG under
> §7.11 items 1–2 (with anchors and a width constraint), and of the
> additive-weight special case (maximum-weight acyclic subgraph is
> NP-hard in general; say whether the self-pricing and anchor structure
> changes that). (b) Give a polynomial algorithm with an approximation
> guarantee, or a decomposition (for example into components that share no
> candidate gate with nonzero weight) that is exact. (c) Give an anytime
> procedure that reports a certified bound on its gap to the optimum.

Partial results: (b) for additive weights only; (a) alone.

## H2. A default play law for pricing delays

Before data the worst-case weight for every ordered pair is f − d. When a
false edge rarely delays anything, d ≈ 0 for every pair, every pair is
positive, and the optimum takes every forward pair of some order: a total
order. §7.11 item 2 avoids this only if the delay d_e(x, w) is computed in
the design being priced, which needs a law for how players move through
the frontier and how the scheduler interleaves lessons and reviews. None is
declared.

> **H2.** (a) State a default play law (for example: at each lesson
> opportunity the player chooses uniformly among available atoms, or the
> scheduler picks the available atom with the highest declared value), and
> give d_e(x, w) and the remaining cost C(G) under it in closed form or by a
> polynomial recursion. (b) Characterize the optimal DAG under that law as a
> function of f, the per-lesson minutes and the value of choice, and say
> when it is flat, when a total order, and when neither. (c) Bound how much
> the optimal DAG changes if the true play law differs within a stated
> class.

## H3. Deriving each step's decisions from its context

A grammar derived from the registry emits a choice or recognition only
where the registry attaches one to a production. Whether applying a
production in a derivation needs a learner decision depends on the context:
which other productions could apply to the same goal with the inputs
available at that point.

> **H3.** Give a rule that derives the decision events of each constructor
> from the registry and the derivation context, for example: a choice
> site exists when two or more registered productions can produce the
> required output type from the available inputs, with the menu class set to
> that set; a recognition exists when the production's inputs must be
> located among distractors. Prove the resulting decision vocabulary is
> finite and stable under bank growth, and compare it with attaching
> decisions by hand.

## H4. Which result a generated item proves

Legality (§7.11 item 7) forbids an item from citing the result it proves.
For an authored item the obligation is known. For a generated item it is
not: its root sort is coarser than any registered result's statement, and
an instance may or may not coincide with a registered result.

> **H4.** Give a rule that maps a generated item to the registered results
> whose statements it instantiates (statement subsumption under the
> registry's typed templates), with its complexity, so that legality
> filtering applies to generated items. Say what to do when an item
> instantiates a result only on some realizations.

## H5. Plan identity across tool palettes

A plan is a composite production whose key is its canonical definition
(§7.11 item 3). When a derived move becomes a one-move tool, a plan that
uses it has a different body with the tool than without, so the same
proof idea gets two keys. But choosing tool dates and the DAG together
(§7.11 item 4) needs atom identities that are stable across every palette
a player can reach.

> **H5.** Give an identity rule for plans under tool unlocks: for example,
> key a plan by its body with every tool expanded to its registered
> definition (a normal form), and give conditions under which two bodies
> that differ only by tool expansion are the same decision for the
> learner model's purposes. Show the rule is stable under bank growth and
> unlock schedules, and say what it does to the one-new-unit condition
> when the tool unlocks mid-curriculum.

## What the answers would decide

H1–H2 decide whether the common DAG can be computed at all for a real
subject, and what it looks like before data. H3 decides whether a generator
derived from the registry produces the decisions that items must test. H4
makes generated proof items legal by construction. H5 decides whether a
proof idea keeps its identity when tools unlock.
