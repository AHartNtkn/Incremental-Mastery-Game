# Open problem: candidate gates, generators, and ties between routes

Resolved in [Choosing gates and tools, generating items, and certifying routes](28-gates-generators-ties-resolution.md).

Research ask, 2026-11-24. Procedure only: no subject content and no learner
data, and each answer should be a rule the builder can apply alone. It
follows [note 15 §7.9–7.10](../15-skill-structure-formulation.md#79-rules-from-the-first-trial-run)
and the answers in notes [22](22-euclid-book-one-resolution.md) and
[26](26-procedure-inputs-resolution.md). As before: the strongest complete
result first, partial results as fallbacks; tight negative results count.

## 1. Setting

- **Registry and traces.** A published registry gives each production a
  stable id and a typed template: role (execute, infer, recognize, choose,
  scope), typed inputs, typed output. A choose step's output is the id of
  the production it selects; a recognize step's is an answer kind. A trace
  is an ordered list of production ids; a problem may have several routes.
  Keys are canonical serializations of templates (§7.10 item 3).
- **Common DAG.** One DAG on the atoms, the same for every player; players
  differ only in their frontier. A design is the DAG plus one anchor per
  atom. With d_e the cost of publishing a non-gate edge and f_e the cost of
  omitting a real gate, an isolated edge is included iff d_e ≤ f_e (note
  26, Q1); whole-graph gains are B(G) = Σ w_e − [C(G) − C(∅)] (Q2). The
  frontier width is the largest antichain of the remaining order.
- **Generators.** A typed constructor grammar over (configuration, goal)
  sorts; each constructor emits a fixed list of keyed local events and
  includes its children's traces (note 26, Q5). Its instances may be
  abstract derivation trees.
- **Search default.** Breadth-first over simple paths in a declared move
  order; cost = paths inspected + moves executed (note 26, Q6).
- **Legality.** In a deductive subject, a proof of a result may not use that
  result or anything whose justification needs it.

## 2. Questions, most valuable first

### G1. Which pairs are candidate gates, and how to break cycles

The decision rules price each candidate gate but do not say which pairs are
candidates. The natural trace-derived set, "a produces a type that b
consumes", has cycles whenever productions both consume and produce a type
(equality reasoning does). In a trial, 147 data-flow candidates on 51 step
types included 53 pairs on cycles.

> **G1.** (a) Give a rule that defines the candidate gate set from the
> registry and traces, with a justification in terms of the gate model
> (for example: candidates are the pairs whose gate would change some
> anchor's success probability). (b) Give a rule for choosing an acyclic
> subset when the candidates have cycles, and its loss against the best
> acyclic choice under the costs of note 26 Q1–Q2. (c) Say whether the
> answer to (b) depends on the anchors chosen.

Partial results: (b) for a single cycle; (a) alone.

### G2. The cost of a spurious edge depends on the design

A spurious edge costs the delay it causes. When the frontier is wide, a
spurious edge rarely delays anything the player wants, so d_e ≈ 0, and the
isolated-edge rule includes every candidate. But d_e is small only because
the design is wide, and including every candidate narrows it.

> **G2.** Give the joint optimization (or fixed point) that replaces the
> isolated-edge rule when d_e is a function of the design's frontier width
> and delays, and characterize its solutions. Say whether "include every
> acyclic candidate" is ever optimal, and give the condition under which
> it is.

Partial results: a two-edge example with explicit costs; the case where d_e
depends only on width.

### G3. Choices of a rule and one of its conclusions, and plans

A result can have several conclusions, each a separate production. A choice
may select the result, then a conclusion, or both at once. A plan is a fixed
sequence of productions selected by one decision. Neither has a canonical
key under the current signature.

> **G3.** Extend the signature so that (a) a choice selecting a rule family
> and then a member has a canonical key, with a criterion for whether it is
> one decision or two, and (b) a plan, as an output of a choice, is
> registered as a production with a canonical template, stable under bank
> growth. Show that two writers with the same registry and traces get the
> same keys.

### G4. Tool unlocks and the DAG depend on each other

Note 26 Q4 gives the unlock date for a derived move given the schedule of
later opportunities. But the schedule depends on the DAG, and the DAG
depends on which tools are unlocked (tools change traces, so candidate
gates and widths).

> **G4.** Give a joint procedure for unlock dates and the common DAG. Say
> whether alternating the two optimizations converges, to what, and its
> loss against the joint optimum.

### G5. Instantiating an abstract derivation as an item

A generator's instance may be a derivation tree. A concrete item realizing
it can admit a shorter route the tree did not intend, and then the item's
trace is not the tree's.

> **G5.** Give a procedure that, for a derivation tree, constructs a
> concrete item whose forced route under the search default and a stated
> budget is exactly the tree's trace, or certifies that none exists. Give
> its complexity, and a sufficient condition on the grammar under which
> every tree has such an item.

Partial results: trees of height one; a condition that rules out shortcuts
through shared elements.

### G6. Deriving a generator from the registry

A hand-written constructor grammar is the target distribution for new
problems, so its constructor list is the most consequential choice in a
build and nothing checks it.

> **G6.** Give a rule that derives a constructor grammar from the registry
> (for example, a composition constructor wherever a child sort's goal is
> an input type of the parent's finishing production), prove its decision
> vocabulary is finite, and compare it with any hand-written grammar on the
> same registry: which keys each can emit, and whether one's target
> contains the other's.

### G7. Legality in a generator

A generated proof problem may use the result it proves, or something
justified by it.

> **G7.** State the legality constraint as a property of a constructor
> grammar (given a justification graph over results), give a check for it
> and its cost, and a transformation that removes illegal derivations
> while keeping every legal one.

### G8. Ties between routes

An item whose shortest routes tie between two rules does not test either
one alone. Ties arise from a single extra given, and some configurations
force a tie on every instance (an object matched with itself supplies a
shared element for free, which makes a second rule always applicable).

> **G8.** (a) Give the rule for what a tied item may gate: drop it, treat
> it as a disjunctive gate (note 20 R3), or add a budget that separates the
> routes, as a function of the costs already in §7.9–7.10. (b) Give a
> check that decides, for a sort of the generator, whether some instance
> breaks the tie, or that every instance ties. (c) Say whether scope steps
> (assume the negation, discharge) and contradiction steps key on the sort
> of the goal, which makes "derive a contradiction" one skill per sort.

### G9. Which trace an item with many valid answers has

For items whose checker accepts any valid answer (a construction replayed
on fresh givens, a proof), the item's atoms depend on the method the
learner uses. A checker certified, in a trial, a valid but unusual method
alongside the usual one.

> **G9.** Before any learner data, give the default for which trace
> defines such an item's atoms (the shortest, all routes as a disjunction,
> or a route forced by a budget), with its loss against knowing which
> method each learner uses, under the costs of §7.9–7.10.

## 3. What the answers would decide

- G1–G2 decide the shipped DAG's edges, the last part of the build still
  set by judgment.
- G3 and G8(c) finish the step-typing rule.
- G4 decides when derived moves become one-move tools.
- G5–G7 make generated problems usable as items.
- G8–G9 decide what each item can certify when routes tie or vary.
