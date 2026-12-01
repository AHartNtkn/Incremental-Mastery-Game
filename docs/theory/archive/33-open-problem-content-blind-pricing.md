# Open problem: what containment in execution leaves open

Research ask, 2026-11-25 (revised twice the same day). Procedure only: no
subject content, no learner data; each answer should be a rule the builder
can apply alone. Follows
[note 15 §7.13](../15-skill-structure-formulation.md#713-edges-are-containment-in-execution).

**Constraints.** The DAG is fixed before release from content analysis and
is never formed or revised from learner data
([decision](../../decisions.md#2026-11-25-the-dag-is-fixed-up-front-from-content-analysis)).
Its edges are containment in execution: a → b iff a is executed on every
admitted route of b's whole gate problem
([decision](../../decisions.md#2026-11-25-edges-are-containment-in-execution)).

**Resolution.** Note 35 answers L1–L3, including the limits of gate selection from an abstract grammar, frontier semantics for alternative methods, and the test for a sound host merge. [Research note and proofs](35-containment-gate-resolution.md)

## Background

An earlier version of this note asked for a content-derived edge rule,
because pricing every ordered pair with a uniform gate prior made the
published order arbitrary. The cause was a format declaration: with
supplied work allowed in gates, every step can be practised alone and the
requirement order is empty. With whole-problem gates, containment fixes
the edges. A trial gives 24 nodes, 24 covering edges, longest chain 4 and
width 13. Three choices inside the containment rule still change the
edges.

The lesson availability test and the price of embedded review apply once
the whole gates are chosen. [Note 34](34-content-blind-pricing-resolution.md)

## L1. The DAG depends on which gate problems were written

Nodes are gate problem classes, and a step with no whole problem of its own
joins the smallest problem that executes it. So adding or removing one
problem from the bank can create a node, move a step to a different host,
and add or remove edges. The DAG is then a function of the author's bank,
not of the registry.

> **L1.** (a) Give a rule that fixes the set of gate problems from the
> registry and its constructor grammar alone (for example, one gate per
> production or per registered plan: the least derivation rooted at it
> under a declared size order), so that the DAG is a function of the
> registry. (b) Say whether the resulting DAG is invariant to adding
> further problems to the bank for practice, and if not, which additions
> can change it. (c) Give the cost of computing it.

## L2. Alternative routes remove edges

An edge needs the sub-skill on every admitted route. A gate problem that
admits two methods sharing little has few incoming edges, though each
method alone has many. A DAG cannot say "a or b first".

> **L2.** (a) When a gate problem admits several routes, give the rule
> that chooses among: forcing one route by realization (§7.11 item 5,
> §7.12 item 6), keeping only the common sub-skills, publishing an
> OR-prerequisite (an AND/OR graph instead of a DAG), or splitting the node
> into one node per method. (b) If OR-prerequisites are allowed, give the
> frontier and mastery semantics so that the player still sees one
> frontier on one fixed graph. (c) When forcing is impossible because the
> givens are coupled (§7.12 item 6), say which option is left.

## L3. A step merged into a host brings the host's content with it

A step with no gate of its own joins its smallest host problem's node.
Another problem that executes the step then gets an edge from the whole
host node, so it inherits every other sub-skill of the host as a
prerequisite, though it executes only the one step.

> **L3.** (a) Give the rule for such steps: merge into the host (current),
> add a dedicated minimal gate problem whose call tree is the step plus
> base and declared context, or treat the step as part of every node that
> executes it. (b) Give the condition under which a minimal gate problem
> for a step exists in a whole-problem-only format, and what to do when it
> does not.
