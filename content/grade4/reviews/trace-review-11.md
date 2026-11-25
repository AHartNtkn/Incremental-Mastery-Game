# Trace review 11 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 10](trace-review-10.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet

Every answer recomputed is right; review 10's fixes hold.

### Severe

- **S-1.** The 4.NF.3a/4.NF.4b knowledge (n/d is n parts of 1/d; the parts
  keep their size) is never a step: it lives in reasons and in `ans.state`
  (MCAS-2024-11, NYSTP-2024-15, MCAS-2025-3a, whole_times_test, stories).
- **S-2.** On the common-numerator route, whether to scale has no
  decision (MCAS-2025-1, NYSTP-2024-24, MCAS-2025-38, NYSTP-2026-16).

### Medium

- **M-1.** Adding or subtracting fractions never decides whether the parts
  match; tenths/hundredths conversions have no decision.
- **M-2.** MCAS-2026-24 asks three things and is one row.
- **M-3.** Comparing against 1, and chunked partial quotients, neither
  traced nor refused (judgment).
- **M-4.** The different perimeter in MCAS-2024-12c (judgment).

### Low

- **L-1.** MCAS-2025-21 `pv.div10` does not take the divisor.
- **L-2.** A ones digit's value is a step in some families, free in
  expanded form.
- **L-3.** Three anchor reasons wrong or empty.
- **L-4.** One `div.qdigit` for 36 ÷ 5 (judgment).

## Dispositions

| # | Disposition |
|---|---|
| S-1 | Fixed (LOG 64): `frac.unit_count`, `frac.of_parts`. |
| S-2 | Fixed (LOG 64): `frac.decide_num_same`, `frac.decide_num_scale`. |
| M-1 | Fixed (LOG 64): `frac.decide_same` before working counts; `frac.decide_scale_one` before converting. |
| M-2 | Fixed (LOG 65): two parts. |
| M-3 | Kept, with reasons (LOG 65). |
| M-4 | Kept (LOG 61, 63, 65). |
| L-1 | Fixed (LOG 65). |
| L-2 | Kept (LOG 65). |
| L-3 | Fixed: anchor reasons for `frac.meth_numerators` and `ord.place`; the `cnt.shaded` anchor is now a sampled step. |
| L-4 | Kept (review 6 L-5). |

Split and the anchors were rerun so the checker runs (203 atoms, 73
anchors); they stay provisional until a review passes.
