# Theory review 3 of note 94 (how a fix is made, when to construct)

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 94 at 3c095a7b (review 2 applied)
**Declared question:** as reviews 1 and 2
**Verdict:** pass

## Review 2's findings

**M7 now uses the fix window's whole diff** and the artefact as it stood at the window's end. This was review 1's suggestion, and it is now in the text.

**G1 is fixed.** The intervals are now given and they reproduce my calculation:

- unreproducible: rate 0.048 to 1.45, N* 0.32 to 9.5;
- count: N* 2.8 to 9.9.

The note now reads both kinds as not decided. A pace is no longer used as a remaining count.

**G2 is fixed.**

- The cut is now C_k + u_k × uses ≤ c_k × E[F_k].
- The 2.5-hour rebuild of certify is set against about 10 minutes of expected defect cost.
- The overturned comparable is called a lower bound.

## The conclusion follows from the inputs

No construction is decided, and inspection stands. Two inputs are open: u_k, and a sourced remaining count per class. Under research-asks.md A2, an open input stops the ask until it is measured, so no ask is built yet.

This is consistent with the application's routing. A kind that still straddles the cut once its inputs are measured goes to the researchers.

## A wording note, not a finding

"The stakes of these kinds are small … under 20 minutes … per content artefact" holds for the three kinds discussed: about 10 minutes for unreproducible, 8 for unconstructed and 2 for count. It does not hold for domain-range, a decidable kind at about 25 × 15 ≈ 375 minutes per content artefact.

The note treats domain-range as moot because its construction is already in flight. Naming the three kinds in that sentence would prevent a misreading.

## Addendum: §2's M8b table and its reading (c38e6473)

The author asked for this to be included in this review. The verdict stays **pass**.

**The table reproduces.** `m8b.py` at HEAD prints the split, its bases and the C_k values as quoted. The intervals check against the exact Poisson 95% bounds:

| Kind | Count / content series | Rate interval | N*_k = 1260 min / (c_k × rate) |
|---|---|---|---|
| choice-untraced | 35 / 5 | 4.88 – 9.73 | 6.3 min → 21 – 41 |
| step-omitted | 18 / 5 | 2.13 – 5.69 | 3.1 min → 71 – 190 |

The note gives 188 for step-omitted's upper end, which is a rounding difference only.

**The remaining-work count of 10** matches `pipeline.py status`. Grade 4 has certify, record, check-translate, interfaces, gates, durations and dag still to do, and Book I has translate, interfaces and dag.

**Some of those 10 stages are gates or outputs without traces,** where choice-untraced and step-omitted cannot occur. So 10 overcounts the artefacts at risk. Because the conclusion is "never build", an overcount only makes building look better than it is, and the conclusion is robust to it.

**"Never build" for these two follows the application.** N* is above the remaining count at both ends of the interval, and u_k ≥ 0 only raises N*. The caveat is stated: C_k is procedure-p's 21 hours, and the comparison reopens with a cheaper construction's cost.

**The A2 exits are correct:**

- unsourced and two-versions: their intervals straddle the cut, and u_k is unmeasured;
- step-not-taken and production-unsound: no comparable construction has passed, so there is no C_k.

**Scope note, not a finding.** "Remaining work" is the two current subjects' pipelines. If more subjects are added, E[F_k] grows and the comparison reopens. The note's "on the remaining work" scopes the claim correctly.
