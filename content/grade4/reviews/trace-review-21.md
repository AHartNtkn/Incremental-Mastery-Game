# Trace review 21 (P step 2)

Independent reviewer, 2026-11-26, reading the bank after the rework for
[review 20](trace-review-20.md). Findings as reported, condensed;
dispositions follow.

## Verdict: the bank passes

No Severe or Medium finding. Every final answer was recomputed and is
right; every family was checked against its sampled item; every decision
has a rival.

### Low

- **L-1.** One recognition under two keys (§7.15 items 9, 10):
  `dec.in_units` reads number-line labels already written in hundredths
  (MCAS-2024-29 s2/s3, MCAS-2026-36 s2/s3), the recognition `dec.read`
  covers; the key differs only for a rescaling, which the bank never uses.
- **L-2.** A chart read after a regroup changed it (MCAS-2024-28c s30–s32,
  NYSTP-2026-19 s40 on): the values are right, but the shared chart would
  show crossed-out digits.
- **L-3.** A whole term (MCAS-2025-3c, 4/4 + 2/4) with no wholes-first
  route and no recorded refusal (§7.16 rule 11).
- **L-4.** "the first shape" and "shape 2" in one trace (MCAS-2024-6).

Judgment calls not raised as findings: MCAS-2025-30's second method (item
unreleased, one-line description), and items already settled in LOG 71,
76–78.

### Recheck of review 20's dispositions

S-1, L-1, L-2, L-3 and L-4 hold. L-5 (kept) holds as a judgment call.

## Dispositions

| # | Disposition |
|---|---|
| L-1 | Fixed (LOG 80): a label written in the number's unit is read with `dec.read`; `dec.in_units` is bounded to a real rescaling. |
| L-2 | Fixed (LOG 80): a chart a subtraction regrouped is written afresh at its next use. |
| L-3 | Fixed (LOG 80): the wholes-first route is refused in `frac_sum_test`, with its reason. |
| L-4 | Fixed: the shapes are labelled "shape 1", "shape 2", … throughout. |
