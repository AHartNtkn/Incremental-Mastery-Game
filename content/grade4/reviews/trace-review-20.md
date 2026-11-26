# Trace review 20 (P step 2)

Independent reviewer, 2026-11-26, reading the bank after the rework for
[review 19](trace-review-19.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet (narrowly)

Every answer recomputed is right. No Medium findings.

### Severe

- **S-1.** In MCAS-2024-12c a found square is recognised under
  `geo.side_count`, a key that recalls a named shape's sides.

### Low

- **L-1.** The perimeter method's feature says "for both rectangles".
- **L-2.** `mixed_sum_test` writes a whole as parts twice.
- **L-3.** NYSTP-2026-38's instance is acute; the item is obtuse.
- **L-4.** MCAS-2024-29's instance is not a zoomed line (judgment).
- **L-5.** A number charted again in an insertion (judgment).

### Recheck of review 19's dispositions

S-1, M-1, L-1, L-3 hold; M-2 holds in substance (S-1, L-1 above); L-2 in
part (L-2 above).

## Dispositions

| # | Disposition |
|---|---|
| S-1 | Fixed (LOG 79): `geo.is_square`. |
| L-1 | Fixed (LOG 79). |
| L-2 | Fixed (LOG 79). |
| L-3 | Fixed (LOG 79). |
| L-4 | Fixed (LOG 79). |
| L-5 | Kept (LOG 79). |
