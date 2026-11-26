# Tool review: `item-compiler` and `gates` (review 2)

**Verdicts: `item-compiler` fail, `gates` fail.** Re-review of
[review 1](item-compiler-and-gates-review-1.md) F1 (the G12 half) and F2,
at the builder's request. Fixes reviewed at `1e0aaf9` (merged in
`b02c570`), under the decision "Compiled items lay out their givens on the
family's carriers and run on one catalog". Reviewer: "Review the item,
gates and graph tools".

Method: a scratch stand-in kit for grade 4's bank. It offers each step's
result and one wrong value, and puts every given and product on the
published carrier `number-card`. The scripts were deleted after use.

## Review 1's findings

- **F2, fixed.** `index.ts` now exports `CATALOG`, built by
  `mergeCatalogs`, which the game loader reads.
  - Each move dispatches to the item named by `CState.item`.
  - Static fields that differ between items are refused.
  - On all 173 problems that compile, the route search over the merged
    catalog gives the same routes and the same exhaustion as over each
    item's own catalog.
- **F1, G12 half: the layout is fixed.** `compileItem` puts each given,
  and each component a step reads, on the carrier the kit assigns under
  the family's `layout_id`. It refuses an unpublished carrier or a missing
  `layout_id` (§7.18 rules 6, 10). Two new findings follow.

## New findings

**R2-1 (gates). G12 pairs a commit with the wrong trace step when two
methods use the same rule with the same result on different givens.**

- Measured: 6 of 167 exhausted items fail G12, for example MCAS-2025-36,
  MCAS-2026-18 and NYSTP-2024-33. The finding is "operands carry
  given:hi#1, given:hi#2, the step's inputs are given:mid#1, given:mid#2".
  The same items fail on their own catalogs, so the merge is not the
  cause.
- Cause: `presentation.ts:55` takes the first trace whose `matchRoute`
  succeeds. `matchRoute` (`conformance.ts`) matches on rule, result and
  consumed commits, never on which givens a step reads. So it can choose a
  trace whose step reads other givens, and G12 then reports a binding
  error the item does not have.
- The same gap means G10 would accept a route that applies a step to the
  wrong givens with the right result. §7.16 rule 5 says each commit must
  be "matched to one step"; §7.18 rule 3 asks for binding identity.
  Compiled items cannot produce such a route, but a hand-written or
  legacy interface could, and G10 would pass it.
- The builder measured "24 of 24" on the first 60 problems, which
  missed these items.

**R2-2 (item-compiler, input, not a tool defect).** On the whole bank,
89 of 262 problems now refuse: 80 families have no `layout_id` in
`translation.json`, most of them the `step:*` families added by
`extend.py`. The refusal is right: the layout is a chosen input that the
grade 4 thread records. But until it is recorded, the interfaces stage
refuses grade 4 as a whole. The builder's account should name that.

## Still open

- **F1, G2 half (gates).** The narrowing of G2 waits on Anthony's approval
  of the `gates.ts` edit. Until then G2 fails on every compiled item, so
  the gates stage cannot become current.
- **F3** (offers restricted to trace steps, versus 38 §3 test 2 and §7.18
  rule 7(c)): the research note is not written.
- **F4** (worked-example direction text built from internal ids; the
  answer in `args[0]`).
- **F5** (W3: the stages have never run through `pipeline.py`).

## For a pass

- Gates: G2 narrowed, and R2-1 fixed. G10 and G12 should match a commit
  to a step by the givens it reads as well as by rule, result and
  consumed commits.
- Item compiler: F3, F4 and F5.

## Addendum: R2-1 re-checked at `7e2f49a`

**Fixed.** `enumerate.ts` now records the givens each commit acts on, read
from the origins of its operand carriers. `matchRoute` refuses a step
whose givens differ. G12 matches with givens first and falls back to a
blind match, so a commit on the wrong givens is still reported as a
binding failure. I re-ran the whole bank with the stand-in kit, with
families lacking a layout defaulted to one:

- 253 problems compile;
- 247 route searches are exhausted;
- 247 items pass G10, and 247 pass G12.

**Residual.** The givens check applies only where the item declares a
display and the move declares its operands. G12 reports a move without
operands, so the gap is visible, not silent.

The gates verdict stays **fail** until G2 is narrowed (review 1, F1).
