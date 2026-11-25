# Trace review 13 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 12](trace-review-12.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet

All 246 traces were read and every answer recomputed: all are right.

### Severe

- **S-1.** Creating common numerators by scaling both fractions is
  neither traced nor refused (4.NF.2 has no multiple condition;
  MCAS-2024-31, NYSTP-2024-33, MCAS-2026-24b, NYSTP-2025-24,
  NYSTP-2026-5, MCAS-2025-36).
- **S-2.** Quantities computed with no step reading the relation behind
  the operation: a part of a full turn (MCAS-2025-9), unit conversions
  (MCAS-2024-18, MCAS-2025-14b/c/d), a tick's worth (MCAS-2024-29,
  MCAS-2026-36, MCAS-2026-6, MCAS-2025-14a).

### Medium

- **M-1.** MCAS-2024-12c chooses the perimeter method twice, and the given
  rectangle is a square worked by adding four sides.
- **M-2.** w wholes written as w × d with no `frac.whole_as`.
- **M-3.** A digit's value under per-place keys and a generic key
  (judgment).
- **M-4.** Rounding by the halfway number neither traced nor refused
  (judgment).

### Low

- **L-1.** "n/n is 1 whole" under `test.equal` and `frac.as_whole`.
- **L-2.** Part of the LOG 66 refusal reason is wrong.
- **L-3.** MCAS-2025-22 might be an equation (judgment).
- **L-4.** NYSTP-2026-17's place-value fact already states the answer.
- **L-5.** Two anchor reasons are template text.

### Recheck of review 12's dispositions

M-1, M-2, L-1, L-2 and L-3 hold. S-1 and M-3 hold partly (S-1 and M-1
above).

## Dispositions

| # | Disposition |
|---|---|
| S-1 | Fixed (LOG 70): `frac.decide_num_scale_both`; the part-size route is offered whenever both numerators are at least 1. |
| S-2 | Fixed (LOG 71): `rel.share_equally`, `rel.how_many_groups` and `rel.equal_groups_total` read from figures and found quantities. |
| M-1 | Fixed (LOG 72): one method step; the given rectangle drawn with sides that differ; a square found as an answer kept on the rectangle methods, with the reason. |
| M-2 | Fixed (LOG 72): `to_improper` always writes `frac.whole_as`. |
| M-3 | Fixed (LOG 70): one key per place everywhere; `pv.digit_value` removed. |
| M-4 | Fixed (LOG 70): the halfway-number method traced. |
| L-1 | Fixed (LOG 72). |
| L-2 | Fixed (LOG 66 struck in part, 72). |
| L-3 | Kept (LOG 72), with the reason. |
| L-4 | Fixed (LOG 71). |
| L-5 | Fixed (LOG 72). |
