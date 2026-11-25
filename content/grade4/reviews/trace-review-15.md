# Trace review 15 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 14](trace-review-14.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet

Every answer recomputed is right.

### Severe

- **S-1.** MCAS-2024-12c offers "choose a side and divide" but no trace
  takes it since the instance was redrawn; `rect.meth_divide` and
  `fac.pick_side` left the units.

### Medium

- **M-1.** MCAS-2024-12c's width choice has no recall trace.
- **M-2.** `pv.div10`, `div.one`, `div.self` scales skip the
  divide-or-recall choice.
- **M-3.** "N hundreds" in tens × tens partial products uses
  `pv.times_pow10`.
- **M-4.** Repeated addition for a whole number times a fraction is
  neither traced nor refused (judgment).

### Low

- **L-1.** A false "nothing else in the ones" when a row is doubled.
- **L-2.** Template anchor reason for `pv.place_ratio`.
- **L-3.** Duplicate trace names in MCAS-2024-40.
- **L-4.** Agreement errors in two reasons.
- **L-5.** The factor search's partner is only recalled (judgment).

### Recheck of review 14's dispositions

M-2, M-4, L-1, L-2, L-3 hold; M-1 and M-3 hold partly (M-1, M-2, M-3
above).

## Dispositions

| # | Disposition |
|---|---|
| S-1 | Fixed (LOG 74): the divide route is traced at every instance. |
| M-1 | Fixed (LOG 74): every route runs through every method choice. |
| M-2 | Fixed for ÷ 10; ÷ 1 and ÷ itself kept with the reason (LOG 74). |
| M-3 | Fixed (LOG 74). |
| M-4 | Refused with the reason (LOG 74). |
| L-1 | Fixed (LOG 74). |
| L-2 | Fixed (LOG 74). |
| L-3 | Fixed (LOG 74). |
| L-4 | Fixed (LOG 74). |
| L-5 | Kept, with item 73's scope restated (LOG 74). |
