# Trace review 19 (P step 2)

Independent reviewer, 2026-11-26, reading the bank after the rework for
[review 18](trace-review-18.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet (narrowly)

Every answer recomputed is right.

### Severe

- **S-1.** `pv.div10` covers both reverse routes of hundredths as tenths,
  while the forward routes have two keys.

### Medium

- **M-1.** `_missing_add` keeps k = total, so a recall choice is posed
  before `sub.self` (NYSTP-2025-27 s10).
- **M-2.** A square found in MCAS-2024-12c is added as four sides,
  against item 63.

### Low

- **L-1.** A number-line gap with no subtract-or-recall choice
  (judgment).
- **L-2.** A whole written as parts twice.
- **L-3.** A one-digit difference used as its ones digit.

### Recheck of review 18's dispositions

M-1, L-1, L-2, L-3, L-4, L-5 hold; M-2 in part (M-1, L-1 above).

## Dispositions

| # | Disposition |
|---|---|
| S-1 | Fixed (LOG 78): `pv.tenths_of`. |
| M-1 | Fixed (LOG 78). |
| M-2 | Fixed (LOG 78): 4 × side for a square answer; item 72 struck. |
| L-1 | Kept, with the reason (LOG 78). |
| L-2 | Fixed (LOG 78). |
| L-3 | Kept, with the reason (LOG 78). |
