# Trace review 18 (P step 2)

Independent reviewer, 2026-11-26, reading the bank after the rework for
[review 17](trace-review-17.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet (narrowly)

No Severe findings. Every answer matches its key or description.

### Medium

- **M-1.** `th_missing` writes hundredths as tenths without item 76's
  choice or the scale.
- **M-2.** The reason kept for review 17's L-4 contradicts the bank: one
  rule is needed for missing parts, as for missing factors.

### Low

- **L-1.** The refusal of place-by-place decimal comparison has a
  circular reason (judgment).
- **L-2.** A smaller common denominator neither traced nor refused
  (judgment).
- **L-3.** Adding up a mixed missing addend not traced (judgment).
- **L-4.** A 0 left over is not an input of the next place.
- **L-5.** `test.relation` against `test.is_*` (judgment).

### Recheck of review 17's dispositions

M-2, L-1, L-2, L-3 hold; M-1 partly (M-1 above); L-4 does not hold as
reasoned (M-2 above); L-5 holds in part (L-2 above).

## Dispositions

| # | Disposition |
|---|---|
| M-1 | Fixed (LOG 77). |
| M-2 | Fixed (LOG 77): the choice is posed wherever a missing part is found. |
| L-1 | Reason replaced (LOG 77). |
| L-2 | Kept (LOG 76, 77; judgment). |
| L-3 | Fixed by LOG 77. |
| L-4 | Fixed (LOG 77). |
| L-5 | Kept, with the reason (LOG 77). |
