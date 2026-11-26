# Tool review 5: procedure-p

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 627ae5d (note 77) and b50daacf (joint selection), files at 641ecd1c: `procedure/construct.py` (computed_decision, decision_declarations, decision_inputs, decision_units, anchor_order, _feasible, _carriers, _least_carriers, joint_best), `procedure/check.py` (anchors), tests
**Governing:** note 77 §§4–5 and decisions "A computed decision is one unit, keyed by its feature" and "check.py reproduces note 77's decision anchors"; note 78 ("rule 8's feasibility is unchanged"), note 81 rule 7 and decision "Joint selection: feasibility on the declared law, and the fewest carriers last"; note 56; workflow-correction W9, W10
**Verdict:** pass

## Note 77 (computed decisions)

| Rule | Code | Holds |
|---|---|---|
| §5: refuse a choose production with both a run and picks | `decision_declarations` | yes |
| §5 / rule 3: refuse a declared domain that `in_bounds` rejects (a raising bound counts as rejecting) or on which `run` raises; refuse a domain on any other production | `decision_declarations` | yes |
| Rule 3: refuse a domain whose outcomes omit one the bank shows | `decision_units` | yes |
| Rule 3 step 2: written anchor's Θ = bank input tuples (sampled problems only; check.py excludes written ones) plus the domain, no repeats; computed, and a different stored `theta` refused | `decision_inputs`, `anchor_order` | yes |
| Rule 3 step 3: no domain and one bank outcome → constant: not ordered, not anchored, no row waits on it | `anchor_order` | yes |
| Rule 3 step 1: a sampled row only if the restricted support gives every bank outcome | `separates`; with `support=None` it always moves on | as licensed (residual) |
| check.py reproduces 'constant' | compares anchors.json with the constructed list | yes |

On the stored data, grade 4's two declared domains give both outcomes: cnt.decide_keep gives "keep it" and "try another" on 12 tuples, and card.decide_places_free gives "still binds" and "no longer binds" on 3. `check.py content/grade4` passes, anchors.json's `constant` is [] as constructed, and verify reports 0 errors.

## Joint selection (notes 78, 81)

- **Feasibility** is `e_declared` where recorded, else `e`. `e` remains the ranking value, the mode choice and e*, as note 78 says.
- **C** counts distinct non-null carriers. A candidate without the `carrier` key, or with a blank one, is refused, and null counts as no carrier (note 81 §3).
- **`_least_carriers` is exact.** For a fixed S of used shared carriers, a rule that has a null or in-S candidate never does better by taking an exclusive carrier, which would add 1. Its pick within that pool doesn't change C, so the per-rule least code completes S. Skipping an S with an unused carrier loses nothing, because removing an unpicked element leaves each rule's minimum unchanged. It is placed after cert and before the codes, as rule 7 says. The fuzz test against brute force covers 5,400 menus.
- **Tests:** 164 of 164 pass.

## Findings

**F1 (recommended; not reachable on the stored data). A declared domain can still produce a non-separating anchor.** `decision_units` treats any production with a `domain` as non-constant. If the domain's tuples and the bank together give one outcome, the written anchor's Θ gives the decision one outcome, and construct writes it. Probe: a `run` that always returns "keep", a domain of `<` and `>`, and a bank input `=` gives Θ = 3 tuples, outcomes {"keep"}, constant False, and no refusal. Rule 4 says an item whose Θ gives the decision one outcome "is not evidence for it and cannot be its gate", and rule 3's heading promises separation by construction. Step 3's text ("applies only to a production with no domain") lets this through, so the gap is in the note's step text as much as in the code. Suggested: construct refuses a declared domain on which bank ∪ domain gives fewer than two outcomes (a bad input, per rule 12), with a decision that licenses it and a pointer in note 77 rule 3.

**F2 (W10). The residual has no owner listed.** Rule 3 step 1 never fires until "a stored artefact records the restricted support". Note 77 §4 measured 4 of 10 one-outcome anchors that would pass step 1 (sub_then_div, dec_closest, estimate_total, factors), so those units now get written anchors rather than sampled ones. The decision states the residual, but not who builds the restricted-support artefact (certify for enumerated Θ, proof cells otherwise). That should be named.

**F3 (nit).** The `carrier` residual stands as stated in the decision: construct cannot tell when two names denote one carrier.
