# Trace review 8 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 7](trace-review-7.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet

No severe findings. Every answer checked is right; `check.py` passed (172
problems, 57 anchors).

### Medium

- **M-1.** Word-problem and picture items stored as bare computations:
  MCAS-2025-11, MCAS-2026-20, NYSTP-2026-42 (`whole_times_mixed`),
  NYSTP-2024-15 (`whole_times`), MCAS-2026-38 (`mixed_sub`), NYSTP-2026-2
  (`frac_from_whole`), MCAS-2025-39 (`frac_add_like`) start at the
  arithmetic with no `rel.*` step; MCAS-2024-6, NYSTP-2025-30 and
  NYSTP-2026-10 give plain numbers where the item shows models (§7.16
  rules 1 and 9; LOG 15, 45).
- **M-2.** In `sum_times`, the multiply-each route never reads the days
  clause (NYSTP-2025-44 trace 2; LOG 45, 53).

### Low

- **L-1.** LOG 55 applied only to the three named cases: "only digit other
  than 0" copies take only the digit; the common denominator is written
  but `cmp.whole` compares only numerators; line-up placement copies take
  none of the ordering steps.
- **L-2.** Decisions where the rival is impossible: `card.decide_fits_*`
  against 0 or 9, `sub.decide_no_regroup` on a top digit of 9
  (judgment).
- **L-3.** Ones × tens partial-product reasons name the wrong factor's
  place ("7 tens × 3" where 3 is the tens digit).
- **L-4.** The shown "1 × 1" term in MCAS-2025-7a has no `mul.one`.
- **L-5.** Verify against the item: NYSTP-2026-44 (B is a square given by
  its area); NYSTP-2026-19 (key 350, stored 340).

Review 7's dispositions: all hold, with L-1 and L-3 extended above.

## Dispositions

| # | Disposition |
|---|---|
| M-1 | Fixed (LOG 56). The seven items are story families with the instance's numbers and their recognitions; the three picture items give models that are counted. |
| M-2 | Fixed (LOG 56). The times-each route reads the days clause for each amount; the method decision takes the clause. |
| L-1 | Fixed (LOG 57): `pv.bring_down`, `frac.cmp_like`, `ord.place`. Decimal counts (`dec_rel`) still use `cmp.whole`: no denominator is written there. |
| L-2 | Kept, with the reason in LOG 57. |
| L-3 | Fixed: the reason names the factor that holds the place. |
| L-4 | Fixed: `mul.one`. |
| L-5 | NYSTP-2026-44 fixed (square from its area, LOG 56). NYSTP-2026-19 kept, reason in LOG 57. |

Split and the anchors were rerun so the checker runs (176 atoms, 59
anchors); they stay provisional until a review passes.
