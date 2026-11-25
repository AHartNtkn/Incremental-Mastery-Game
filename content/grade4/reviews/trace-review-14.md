# Trace review 14 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 13](trace-review-13.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet (narrowly)

No Severe findings. Every answer read is right.

### Medium

- **M-1.** Scale factors and widths within the facts are found only by
  dividing; recalling the fact is neither traced nor refused
  (MCAS-2024-15, MCAS-2024-22, NYSTP-2024-2, NYSTP-2026-31, NYSTP-2025-30,
  MCAS-2024-12c, and the scale-one routes).
- **M-2.** MCAS-2025-17's common-numerator route scales numerators of two
  fractions already in hundredths.
- **M-3.** `pv.times_pow10` for a count of a place's units in
  NYSTP-2025-40, against `pv.term_*` elsewhere.
- **M-4.** Halfway rounding compares numbers below 1,000 place by place.

### Low

- **L-1.** A false anchor reason for `frac.meth_numerators`.
- **L-2.** MCAS-2024-12c's givens and the LOG 72 wording disagree.
- **L-3.** MCAS-2025-22's kept reason does not hold; the item names no
  context.

### Recheck of review 13's dispositions

S-1 holds (side effect M-2), S-2, M-2, L-1, L-2, L-4 hold; M-1, M-3, M-4
partly (L-2, M-3, M-4 above); L-3 does not; L-5 holds for the anchors
named.

## Dispositions

| # | Disposition |
|---|---|
| M-1 | Fixed (LOG 73): the divide-or-recall choice wherever a missing factor is a fact. |
| M-2 | Fixed (LOG 73): the common-numerator route is refused when the denominators are equal. |
| M-3 | Fixed (LOG 73): `from_units` uses the term keys. |
| M-4 | Fixed (LOG 73): `cmp.whole` below 1,000. |
| L-1 | Fixed (LOG 73). |
| L-2 | Fixed (LOG 72, 73): the wording matches the description. |
| L-3 | Fixed (LOG 73): MCAS-2025-22 is an equation. |
