# Theory review: note 77, a two-way test on one feature is one unit (review 3)

**Verdict: fail, one finding.** Review 2's N2 to N5 are resolved, and the
syntactic construction of §5 is right. Rule 3 states the property a
decision unit's anchor needs but not a construction that gives it: the
anchor construction picks sampled problems by their stored instance, and
the sampled families it picks mostly neither give every outcome nor
isolate the unit across their parameter set (O1). Reviewer: the thread
that wrote reviews 1 and 2, not note 77 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `2210496`
([note 77](../../theory/77-two-way-decisions-are-one-unit-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- Rules 3 and 4 and §5 against note 15 §7.3 step 4 (anchors; sampled
  problems first), §7.16 rule 5, §7.17 item 4, §7.18 rule 12 (a
  restricted Θ is a different declared scope); note 38 C4;
  `procedure/construct.py` (`anchor_order`, `split`); the decision of
  2026-11-26 on written anchors.
- By script on `2210496`: the proposed key simulated as in review 2
  (27 merged units; order and anchors from `construct.anchor_order`
  unchanged). For the 10 units anchored on a sampled problem whose trace
  shows one outcome, each anchor's family generator
  (`tools/catalog.py`, drawn over `certify.grid`, seeded, about 1,500 to
  3,000 draws each) was solved, recording which outcomes of the unit occur
  and whether the first method's trace contains atoms placed after the
  unit.

## Review 2's findings

| Finding | Status | Where |
|---|---|---|
| N1 the key alone does not give separating anchors | Partly | §2 now claims only what the key gives; rule 3 states the anchor property; its construction is incomplete (O1) |
| N2 rule 3 stripped decisions from anchors | Resolved | Rule 4: the step stays and is committed; a one-outcome item is not evidence for the unit and cannot be its gate |
| N3 refusal not computable | Resolved | §5: a `choose` production with a `run` declares no `picks`; `construct` refuses one with both. Syntactic, total, and every grade 4 decision production passes once its `picks` is dropped |
| N4 26 groups | Resolved | |
| N5 what the scope cannot enforce | Resolved | §5 residual |

## Finding

**O1 (rule 3 has no construction for sampled anchors). Must fix.**
Rule 3: the anchor of a rule-1 unit "is a family over the decision's
inputs whose certified support gives every option that its `run` returns
on the bank", and "where `anchor_order` writes an anchor" it writes that
family. But `anchor_order` places a unit on the first sampled
(problem, method) row that isolates it, judged on the stored instance,
and writes an anchor only when no sampled row does. Rule 3 does not say
what happens when the sampled anchor's family fails the property, and it
fails often. Measured on the 10 sampled one-outcome anchors:

- 4 families never give a second outcome, or never contain the unit at
  most parameters: `th_expr` (only `scale one fraction` in 3,000 draws),
  `dec_between` (only `keep it`), `whole_times_test` (no carry decision
  in 2,322 of 3,000 draws, never "carry" in the rest), `closest_left` (the
  unit in none of 2,611 draws; its bank problem was found by `extend.py`'s
  long search).
- Where the family does give both outcomes, it often does not isolate
  the unit away from the stored instance: in `mixed_sum_test` 1,421 of
  1,500 draws have atoms placed after the unit (`div.qdigit`, `sub.fact`,
  `frac.as_whole`), in `mixed_sub` 816 of 1,293, in `factors` 28 of
  1,500. Only `sub_then_div`, `dec_closest` and `estimate_total` both
  give every outcome and isolate the unit in every draw.

An anchor must hold only the unit and earlier atoms (§7.3 step 4) at every
parameter it is certified over, so a family anchor is in general the
sampled family restricted to a Θ′, which §7.18 rule 12 treats as a
different declared scope with its lost cases recorded. Rule 3 needs to
name the construction, for example:

1. a sampled row is an anchor of a rule-1 unit only if its family's
   certified support, restricted to the parameters where the trace's
   atoms are the unit plus earlier ones, still gives every outcome the
   unit's `run` returns on the bank; `anchor_order` checks this for such
   units and otherwise moves on to the next row;
2. where none qualifies, it writes the family `step:<production>` whose
   Θ is the set of input tuples the decision takes on the bank's traces
   (finite, computed from the stored traces, and by definition giving
   every outcome on the bank), not one instance.

Both are computable on what is stored (the first needs the family's
certificate or its enumerated Θ, which rule 12 already requires), so the
property becomes a construction (note 56), and `anchor_order` is the
kernel file the procedure-p change licenses. Without this, rule 3 is a
requirement no tool meets, and today's construction would still anchor
4 of the 10 units on a family that never shows the other outcome.

## The rule after the fix

Rules 1, 2, 4 and 5 and §5 can be adopted as written. With rule 3's
construction named, the decision unit's anchor separates by construction
and the note's derivation from C4 is complete.
