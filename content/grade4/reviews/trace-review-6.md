# Trace review 6 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 5](trace-review-5.md). Findings as reported; dispositions follow.

## Findings: does not pass, narrowly

No severe findings. Most of the bank is what a careful teacher would
accept. Review 5's dispositions hold, except M-1 (partly: the equal case)
and L-2 (partly: `scale_read`).

### Medium

- **M-1.** After creating common numerators, "equal" was concluded by
  comparing numerators equal by construction; the matching denominators
  that decide it had no step (MCAS-2025-38, NYSTP-2026-10).
- **M-2.** `mul_then_add`: adding the prices first, n × (p1 + p2), is
  neither traced nor refused.
- **M-3.** A missing part with two known parts: adding the known parts
  first is neither traced nor refused (MCAS-2024-4, NYSTP-2026-19).

### Low

- **L-1.** `scale_read` multiplies a level count of 1.
- **L-2.** Counting ticks worth one unit does not take the tick as input.
- **L-3.** NYSTP-2026-44's `geo.rect_sides` lacks the clause with the
  known side.
- **L-4.** Small sums inside "turn into parts" routes by columns
  (judgment).
- **L-5.** `divide` switches method at a < 10b (judgment).
- **L-6.** A leading 0 copied (NYSTP-2025-43); answer boxes re-committed
  as a bundle (MCAS-2024-7c, NYSTP-2024-40); MCAS-2026-32 drew equal
  prices.
- **L-7.** Templated anchor reasons for `rect.meth_*`.
- **L-8.** `mul_area_model` does not use the model's parts (judgment).
- **L-9.** The `frac.meth_numerators` feature names only equal numerators.
- **L-10.** A common denominator larger than needed (judgment, no change
  asked).

## Dispositions

The rules adopted are LOG items 52–53.

| # | Disposition |
|---|---|
| M-1 | Fixed. The part-size step decides every case, equal parts included (LOG 52). |
| M-2 | Fixed. Both methods traced, with the method as a decision (LOG 52). |
| M-3 | Fixed. Both methods traced, with the method as a decision (LOG 52). |
| L-1 | Fixed (LOG 53). |
| L-2 | Fixed (LOG 53). |
| L-3 | Fixed: every earlier clause is an input (LOG 53). |
| L-4 | Kept, with reason (LOG 53). |
| L-5 | Kept, with reason (LOG 53). |
| L-6 | Leading 0 fixed; equal prices fixed by the generator; the answer record kept, with reason (LOG 53). |
| L-7 | Fixed: per-option anchor reasons. |
| L-8 | Kept, with reason (LOG 53). |
| L-9 | Fixed: the feature names numerators made the same. |
| L-10 | No change (LOG 53). |
