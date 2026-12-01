# Open problem: realizing composites when givens are coupled, and readable facts

Research ask, 2026-11-25. Procedure only: no subject content, no learner
data; each answer should be a rule the builder can apply alone. Follows
[note 15 §7.11](../15-skill-structure-formulation.md#711-rules-for-gates-generators-and-ties)
items 5 and 8, and [note 29](29-open-problem-scale-delays-decisions.md).

[Resolution of J1 and J2, with proofs](32-rigid-realization-resolution.md)

## J1. When every realization admits a shorter route

§7.11 item 5 forces a route with path-shaped gadgets that carry private
state. That needs a domain where the givens of an item can be chosen
independently. When givens are coupled (consistency, conservation or
incidence constraints, in any subject), they have consequences of their
own: fixing the givens a child step needs can fix the rest of the
configuration, and the configuration then admits other rules. A
breadth-first replay on every admissible configuration can then show that
no realization of a composite derivation (child result feeding a parent
step) has the composite as its unique shortest route: every realization
either ties it with a route that does not combine the two steps, or has a
strictly shorter one.

Then no item in the declared formats can gate the combination atom. Three
ways out are available, and none is priced by the current rules:

- drop the atom, or merge it into a coarser one that some item does force;
- restrict the palette inside the item (disable the competing rules), which
  forces the route but changes the format, so the evidence may not
  transfer to play with the full palette;
- keep the tied item and certify only the disjunction (§7.11 item 8).

> **J1.** (a) For a domain whose replay test is a finite closure (forward
> chaining to a fixed point), give a procedure that decides whether *some*
> realization forces a given derivation, or certifies that none does, and
> its cost. (b) When none does, give the rule that chooses among dropping
> or merging the atom, palette restriction and a disjunctive certificate,
> with each option priced in the same units as §7.11 items 1–2. (c) For
> palette restriction, give how a pass on a restricted item discounts as
> evidence for the same atom under the full palette (the transfer kernel
> between the two formats), and whether a restricted format counts as a
> format operator under §7.9.

## J2. Which features of the display count as given

A presented item shows more than its declared givens. Some relations can
be read off the display without a rule (an order implied by layout, an
incidence or adjacency the rendering shows), and whether a relation counts as
readable changes which routes exist. In one trial the same configuration,
displayed identically, forced the intended route when a visible relation
was not treated as a given, and tied it with a shortcut when it was.

> **J2.** (a) Give a rule that decides which unmarked relations of a
> displayed configuration count as given facts in the base interface (for
> example: a relation counts iff it is invariant over all configurations
> the replay test admits for the item, or iff a reading probe shows players
> read it reliably at the declared error rate). (b) Say whether the answer
> is part of the base declaration (fixed for the DAG) or per item, and how
> a change to it is propagated to the traces, ties and forcing tests
> already computed.
