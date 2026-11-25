# Open problem: data-free pricing that ignores content

Research ask, 2026-11-25. Procedure only: no subject content, no learner
data; each answer should be a rule the builder can apply alone. Follows
[note 15 §7.12](15-skill-structure-formulation.md#712-rules-for-pricing-the-dag-decisions-forcing-with-coupled-givens-and-readings)
items 1–2 and [note 31](31-scale-delays-decisions-resolution.md) H2.

## K1. The default truth class decides the DAG on its own

§7.10 item 1 forecasts every gate at 1/2, and §7.11 item 1 prices every
ordered pair. Under the reference play law (§7.12 item 2) with a common
omission price f = f₀/2 and equal block minutes m, a trial with n ≈ 90
atoms gives:

- total order optimal for any f ≥ λm/2 (a few minutes), which covers any
  realistic repair price, and the H2 prefix-then-open design matches it to
  within rounding for f ≥ 0.5 minutes;
- in that regime every linear extension of the anchor-forced precedences
  ties, so the published order is set by the tie rule (atom ids), not by
  anything about the atoms;
- under the other data-free class note 31 names (every acyclic truth order
  admitted), flat wins instead.

So before data the DAG is either a chain in arbitrary order or flat,
depending only on which uncertainty class is declared. The only structure
contributed by the subject is the anchor-forced precedences (about 1% of
ordered pairs in the trial). Note 26 says no trace-only rule identifies a
gate, so the traces cannot raise or lower individual pair priors.

> **K1.** (a) Give the rule that chooses the data-free uncertainty class
> (independent truth bits with a common marginal, all acyclic orders, or
> another class), with the property it optimizes. (b) Is a common marginal
> of 1/2 on *every ordered pair* coherent with acyclic truth, and if not,
> what is the coherent data-free law? (c) If the chosen class makes all
> linear extensions tie, should the builder publish a chain at all, given
> that its order carries no information, and how should the tie-breaking
> rule be chosen so the frontier is not misleading?

## K2. Earlier atoms practiced inside later lessons

The reference play law gives each block a fixed review allowance. But a
later lesson whose anchor or practice items exercise earlier atoms reviews
them for free, and how much of that happens depends on the order and on
which atoms co-occur in items. This is the one data-free quantity that
depends on the subject's traces and on the DAG together. The current price
ignores it, so it cannot make the DAG depend on content.

> **K2.** (a) Extend the reference play law so that practice incidence
> M (§7.9) of later activities on earlier atoms credits their review, and
> give C(G) under it in closed form or by a polynomial recursion. (b) Say
> whether this credit can make a non-trivial DAG optimal before data (one
> that is neither flat, a chain, nor a chain prefix then an antichain),
> and characterize when. (c) Give how the credit interacts with the
> anchor choice: a cheaper anchor that co-requires more earlier atoms also
> reviews them.
