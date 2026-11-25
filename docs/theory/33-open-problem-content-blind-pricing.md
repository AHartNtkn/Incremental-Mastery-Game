# Open problem: fixing every edge from content alone

Research ask, 2026-11-25 (revised the same day). Procedure only: no
subject content, no learner data; each answer should be a rule the builder
can apply alone. Follows
[note 15 §7.12](15-skill-structure-formulation.md#712-rules-for-pricing-the-dag-decisions-forcing-with-coupled-givens-and-readings)
items 1–2 and [note 31](31-scale-delays-decisions-resolution.md) H2.

**Hard constraint
([decision 2026-11-25](../decisions.md#2026-11-25-the-dag-is-fixed-up-front-from-content-analysis)).**
The DAG is fixed before release by analysis of the content and is never
formed, revised or evolved from learner data. There is no "before data"
phase followed by updates. Any learner quantity the procedure needs must
be a fixed declared convention.

## The problem

Under the current rules, the only per-pair inputs to the edge decision are
gate probabilities, and [note 26](26-procedure-inputs-resolution.md) shows
no trace-only rule identifies a gate, so §7.10 item 1 puts 1/2 on every
ordered pair. In a trial with about 90 atoms, the reference play law
(§7.12 item 2) with that uniform prior and equal block minutes gives:

- a total order for any omission price above a few minutes (and the H2
  prefix-then-open design within one pair of it from half a minute up);
- every linear extension of the anchor-forced precedences tied, so the
  order published is set by the tie rule (atom ids), not by the content;
- under the other uncertainty class note 31 names (every acyclic truth
  order admitted), no edges at all.

The content contributes only the precedences that anchors force (each
lesson's test item must come after the atoms it co-requires): about 1% of
ordered pairs. So with a uniform prior, the procedure cannot fix the
remaining edges from content. Since data will never fix them either, the
edge decision needs a content-derived criterion.

## K1. What an edge means when it must be fixed from content

> **K1.** (a) Give a definition of a DAG edge whose truth is decidable from
> the declared content (traces, registry, anchors, formats, palette) and
> fixed conventions alone, and the objective it serves for the player,
> stated as a property of the shipped graph (for example: every lesson's
> anchor and practice items are doable with mastered atoms plus the new
> one; or expected minutes under a declared, never-fitted learner law).
> (b) Say which content relations can serve as edge evidence under that
> definition (anchor co-requirement, data flow from one production's
> output to another's input, practice incidence, shared sub-steps), and
> which cannot, in view of note 26's result that learning gates are not in
> the traces. (c) Give the procedure that fixes every ordered pair, with
> its complexity, and the tie rule when the criterion leaves pairs
> undecided, chosen so the frontier a player sees carries no order that
> the content does not support.

## K2. Earlier atoms practiced inside later lessons

The reference play law gives each block a fixed review allowance. But a
later lesson whose anchor or practice items exercise earlier atoms reviews
them as a side effect, and how much of that happens depends on the order
and on which atoms co-occur in items. That quantity is computable from
content (practice incidence M of §7.9) and the DAG together. The current
price ignores it.

> **K2.** (a) Extend the reference play law so that practice incidence of
> later activities on earlier atoms credits their review, with all learner
> parameters fixed declared conventions, and give C(G) under it in closed
> form or by a polynomial recursion. (b) Say when this credit makes a
> nontrivial DAG optimal (one that is neither flat, a chain, nor a chain
> prefix then an antichain), and whether it decides the order among the
> linear extensions that tie today. (c) Give how the credit interacts with
> the anchor choice: an anchor that co-requires more earlier atoms also
> reviews them.

## K3. Declared learner conventions that are never fitted

> **K3.** The procedure prices edges with learner quantities (omission
> repair minutes, blocked-access price λ, lesson minutes, review allowance,
> transfer between contexts). With no data ever used to set them, give a
> rule that fixes each from content and the interface alone, or show which
> DAG decisions are invariant to them over a declared range, so that the
> shipped graph does not depend on an arbitrary number.
