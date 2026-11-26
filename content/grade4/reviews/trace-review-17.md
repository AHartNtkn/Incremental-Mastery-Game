# Trace review 17 (P step 2)

Independent reviewer, 2026-11-26, reading the bank after the rework for
[review 16](trace-review-16.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet (narrowly)

No Severe findings. Every answer recomputed is right.

### Medium

- **M-1.** The tenths-as-hundredths choice is posed only in
  `equiv_numerator`, not in `th_expr`, `th_expr_model` or `dec_compare`.
- **M-2.** NYSTP-2026-2 reads amounts used up as a missing part, where
  MCAS-2024-34 reads the same situation as take away.

### Low

- **L-1.** MCAS-2024-20 stored false.
- **L-2.** NYSTP-2026-17 lost its relation step.
- **L-3.** "Choose a side and divide" never divides within the facts
  (judgment).
- **L-4.** No subtract-or-recall choice for missing parts outside
  clauses (judgment).
- **L-5.** Product denominators where a smaller one is common
  (judgment).

### Recheck of review 16's dispositions

M-2, M-4, L-2, L-3, L-4 hold; M-1, M-3, L-1 partly (L-2, M-1, L-1 above).

## Dispositions

| # | Disposition |
|---|---|
| M-1 | Fixed (LOG 76). |
| M-2 | Fixed (LOG 76). |
| L-1 | Fixed (LOG 76). |
| L-2 | Fixed (LOG 76). |
| L-3 | Kept, with the reason (LOG 76). |
| L-4 | Kept, with the reason (LOG 76). |
| L-5 | Kept, with the reason (LOG 76). |
