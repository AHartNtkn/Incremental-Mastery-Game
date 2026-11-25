# Trace review 10 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 9](trace-review-9.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet

Every answer recomputed is right; most of review 9's fixes hold.

### Severe

- **S-1.** MCAS-2025-39 asks for an equation; no step writes one, and no
  production writes a sum equation.
- **S-2.** For a missing factor the equation's form is tied to the
  solving method (`meth.divide` writes `a ÷ b = n`): `3 × n = 27` solved
  by dividing has no trace; NYSTP-2025-17 has one form only (§7.16 rule
  11; §7.15 items 9–10).
- **S-3.** NYSTP-2024-11 ("which fraction can be added to 4/12 to make 1
  whole", from the released text) is a bare subtraction with no reading
  step and without LOG 28's second route.

### Medium

- **M-1.** NYSTP-2026-19: the rounding decision's feature is known only
  after the exact route; its production checks only the label.
- **M-2.** MCAS-2026-3 and MCAS-2025-28 (`th_sum`) answer with the sum
  where the items ask for an equivalent expression; 2026-3 shows models.
- **M-3.** LOG 60's reason for refusing to add a square's four sides is
  drawn from the interface (§7.16 rules 4, 10).

### Low

- **L-1.** Hundredths counts still compared with `cmp.whole` in
  MCAS-2024-28b, MCAS-2024-28c, MCAS-2025-13.
- **L-2.** MCAS-2024-12c divides 36 by 5 in one `div.qdigit`.
- **L-3.** MCAS-2025-30 reads a model and states its product; the item
  asks which model shows a given product.
- **L-4.** NYSTP-2024-35's wholes route does not separate wholes
  (judgment).
- **L-5.** Picking a card to try in `round_cards` "any" has no step
  (judgment).
- **L-6.** "A different side means a different perimeter" is not traced
  (judgment).

## Dispositions

| # | Disposition |
|---|---|
| S-1 | Fixed (LOG 62): `eq.write_frac_sum`. |
| S-2 | Fixed (LOG 62): `eq.decide_quotient`/`eq.decide_factor` apart from the method. |
| S-3 | Fixed (LOG 62): `to_whole`, `rel.add_to_make`, both routes. |
| M-1 | Fixed (LOG 62): rounding first is refused; one exact route. |
| M-2 | Fixed (LOG 62): `th_expr`, `th_expr_model`. |
| M-3 | Fixed (LOG 63): the refusal's reason is the standards', not the interface's. |
| L-1 | Fixed (LOG 63). |
| L-2 | Kept (review 6 L-5; LOG 63). |
| L-3 | Fixed (LOG 62): `model_product_test`. |
| L-4 | Fixed (LOG 63): `frac.as_whole`. |
| L-5 | Kept (LOG 35, 63). |
| L-6 | Kept (LOG 61, 63). |

Split and the anchors were rerun so the checker runs (199 atoms, 69
anchors); they stay provisional until a review passes.
