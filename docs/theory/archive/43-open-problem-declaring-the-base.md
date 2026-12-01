# Open problem 43: declaring the base without learner data

**Resolved.** The common base consists of direct primitive operations.
The adjacent note gives the minimax regret comparison, a placement procedure
on whole gates, and the conditions for ordinary reviews to repair a mistaken
frontier. [Research note and proofs](43-declaring-the-base-resolution.md)

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data or experiments. Raised by the audit of research against the
workflow: [note 20](20-construction-ambiguity-resolution.md) R4 says to choose
the base by expected cost over the population, and the decision of
2026-11-25 ("The DAG is fixed up front from content analysis") forbids
estimating anything from learners. So no rule currently decides what is
base.

What we're asking for: a content-only rule that fixes the base, or a proof
that a minimal base with per-player placement is at least as good, under
declared costs.

## 0. The problem in one paragraph

Units are atoms of the step types that worked solutions use, *minus the
base*: the step types learners are assumed to execute reliably. The base is
the one input to the construction that describes learners rather than the
domain, and moving one step type in or out of it can change many units,
gates and edges. The research says to choose it by expected cost, which
needs the fraction of learners who already know each step type. We may not
estimate that. We need a rule that fixes the base from content and
declared conventions, and that bounds the loss against the unknown
population.

## 1. Setting

- **Traces.** A finite stored domain of problems; for each, one worked
  solution per admitted method, as a sequence of steps. Each step applies
  one registered production (a step type in Σ) to givens or earlier
  results.
- **Base and units.** The base B ⊆ Σ is declared. Step types outside B are
  partitioned into atoms (units) by separating problems; a unit's node is
  reached from B by containment (a → b iff a is executed on every admitted
  route of b's gate item). Units and edges are a function of the traces and
  B only (note 15, Theorem 1).
- **Base means "not taught", never "not shown".** A base step stays in the
  trace and the player still performs it as a commit; it adds no unit, no
  lesson and no edge (note 15 §7.16 rule 3). Operations the player performs
  directly with the interface's gestures must be declared base (§7.15
  item 6).
- **One fixed DAG for everyone; players differ only in their frontier**
  (decision 2026-11-24). A player who already knows a unit can be placed
  past it.
- **Costs** (declared, not estimated): a lesson on node v costs ℓ_v
  minutes; a placement probe on v costs a_v minutes; a player who lacks a
  base step fails every item whose traces use it, at a declared cost f per
  failed lesson or review.

## 2. What is known

Note 20 R4: one step moved out of the base changes only problems that use
it, but can change quadratically many inclusion covers and linearly many
accessibility violations; placing d candidate steps simultaneously costs
order d log(d/δ) individually scored probes at error δ; for a mixed
population, a step belongs in the common base exactly when the expected
cost of omitting it for those who know it is less than the expected cost
of teaching it to those who don't. The last clause is the one that needs
population data.

## 3. Questions, most valuable first

**Q1. A content-only criterion.** Give a criterion, computed from the
traces, the interface and the registry alone, that decides for each step
type whether it may be base, and prove what it guarantees. Candidates to
evaluate: (a) only the interface's direct gestures and declared free
readings are base, and every other step type is a unit; (b) a step type is
base if no admitted route can commit it unsoundly (it cannot be got wrong
in the interface), so it carries no gradeable evidence; (c) a step type is
base if every problem that uses it also uses, earlier on every route, a
unit that contains it. For each, say whether the units and edges it
produces depend on anything but content.

**Q2. Minimal base with placement versus a declared base.** Compare two
designs under the declared costs, with p_i ∈ [0, 1] the unknown fraction
of players who already execute step type i reliably: (D) declare i base;
(P) make i a unit with its own node and place each player past it with
probes. Give the minimax-regret choice over p_i ∈ [0, 1] (or over a
declared interval) per step type, accounting for the change to other units
and edges that Q1's sensitivity result describes. Is (P) for every
non-gesture step type ever worse than the minimax choice by more than a
bounded factor?

**Q3. Placement on a containment DAG.** With design (P), give a placement
procedure that, for a new player and the fixed DAG with whole, unsupplied
gate items, decides which nodes they already hold with error at most δ per
node, and its cost in items as a function of the DAG's shape (depth, width,
number of calls per node). Use that a pass on a node is evidence for every
unit it calls. State how a placement error is detected and repaired later
by ordinary reviews, and what that repair costs, so the placement error
bound can be traded against probe count.

## 4. What the answer must be

A rule Claude applies alone, before release, to fix B for any subject:
what to compute from the stored traces and interface, which step types it
admits as base, and (if design P is chosen) the placement procedure and its
cost. No learner data; any learner-describing quantity enters as a declared
interval or a minimax over one.
