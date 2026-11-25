# Trace review 12 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 11](trace-review-11.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet

All 246 traces were read and every final answer recomputed: all are right.

### Severe

- **S-1.** Comparing fractions by their distance from 1 is admitted but
  not traced; the LOG 65 reason ("adds no unit") is false: the method
  choice is a unit, and reversing the order of the missing pieces is an
  inference no production performs. Benchmark 1 is never offered as a
  comparison method (MCAS-2026-24b, NYSTP-2024-33, MCAS-2024-31,
  NYSTP-2024-24).

### Medium

- **M-1.** LOG 64 is applied only to like-fraction families: mixed-number
  parts worked as bare counts; six sixths summed with no
  `frac.decide_same` (NYSTP-2024-35); counts named only inside mixed
  answers; model and turn answers assembled in `ans.state`
  (NYSTP-2026-24, NYSTP-2026-37, MCAS-2025-40, NYSTP-2026-18);
  hundredths subtracted with no same-unit decision (`th_missing`).
- **M-2.** Two word problems stored as bare numbers: MCAS-2024-34
  (`mixed_add_sub`) and MCAS-2024-30 (`factors`).
- **M-3.** The different perimeter in MCAS-2024-12c is not traced
  (judgment); the kept reason rests on a theorem no learner has.

### Low

- **L-1.** Same-size parts recognised under two keys: `test.equal` in the
  model families, `frac.decide_same` elsewhere (judgment).
- **L-2.** The reason kept for the ones digit's value does not describe
  the bank.
- **L-3.** A method choice made before the operands are read
  (MCAS-2025-29a, MCAS-2026-32, NYSTP-2024-32; judgment).

### Recheck of review 11's dispositions

S-2, M-2, L-1, L-3 and L-4 hold. S-1 and M-1 hold only partly (M-1
above). M-3 does not hold (S-1 above), nor M-4 (M-3 above). L-2's reason
is inaccurate (L-2 above).

## Dispositions

| # | Disposition |
|---|---|
| S-1 | Fixed (LOG 66): benchmark 1 (`frac.meth_one`) and what each is short of a whole (`frac.meth_gap`, `frac.via_gap`) are traced where they settle the comparison; the gap route with unequal gaps is refused with its reason. |
| M-1 | Fixed (LOG 68): `frac.unit_count` in the mixed families and `mixed_sum_test`; `frac.of_parts` for every mixed answer's fraction, the model answers and the turn; `frac.decide_same` in `th_missing`. |
| M-2 | Fixed (LOG 68): `mixed_add_sub` is a story with a join clause and a take-away clause; MCAS-2024-30 is `factors_story`, read by `rel.arrays`. |
| M-3 | Fixed (LOG 67): both perimeters found by each taught method and compared. |
| L-1 | Fixed (LOG 68): `same_parts` decides by `frac.decide_same`. |
| L-2 | Fixed (LOG 69): the reason restated to match the bank. |
| L-3 | Kept (LOG 69): the clauses are displayed and carry the deciding feature (§7.16 rule 9). |
