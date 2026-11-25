# Trace review 9 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 8](trace-review-8.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet

Every answer recomputed is right; grain is consistent; method decisions
are on every family with two traced methods.

### Severe

- **S-1.** NYSTP-2024-7: the item names a straight angle, but the story
  hands the learner 180; no step recognises that a straight angle is
  180° (§7.16 rules 1, 9). Check NYSTP-2025-43's 90 too.

### Medium

- **M-1.** NYSTP-2026-19: review 8's L-5 does not hold. The answer 340 is
  not an option; LOG 2 makes the options givens for "closest to" items;
  the rounding phrase is not in the item; choosing the nearest option is
  dropped.
- **M-2.** LOG 56's rule for models not applied to MCAS-2024-25,
  MCAS-2026-24, MCAS-2026-34, MCAS-2025-13.
- **M-3.** Trading a whole adds the denominator with no `frac.whole_as`
  (MCAS-2024-34, NYSTP-2024-22, NYSTP-2025-27, NYSTP-2026-26), against
  LOG 51.
- **M-4.** NYSTP-2026-44: 4 × side for a square neither traced nor
  refused; the square's sides under `geo.rect_sides` here and
  `geo.side_count` elsewhere (§7.15 items 9–10). Judgment: 2l + 2w is
  neither traced nor refused.
- **M-5.** Items that ask for equations (MCAS-2025-23, NYSTP-2025-17)
  have no equation step. Judgment: items given as equations are retold
  as stories (NYSTP-2025-27, MCAS-2024-5, MCAS-2026-19).

### Low

- **L-1.** Review 8's reason for decimal comparisons is false: `dec.read`
  writes the unit; the same comparison is `frac.cmp_like` in one place
  and `cmp.whole` in another.
- **L-2.** Card placements leave out the decisions that license them.
- **L-3.** MCAS-2024-12c checks the new side against l only, and not the
  different perimeter (judgment).
- **L-4.** Instances contradict descriptions: MCAS-2025-30 (unit
  fraction), MCAS-2025-38 (greater than 1), MCAS-2025-4 and MCAS-2026-21
  (units).
- **L-5.** `pv.place_ratio` folds counting places (judgment).

## Dispositions

The released New York items were read for NYSTP-2024-7, NYSTP-2025-17,
NYSTP-2025-43 and NYSTP-2026-19.

| # | Disposition |
|---|---|
| S-1 | Fixed (LOG 58). The released NYSTP-2024-7 asks which equation finds the other angle of a straight angle: `angle_equation_straight` with `ang.straight` and the equation. NYSTP-2025-43 prints both measures (135 and 90) and asks to write and solve an equation: `angle_equation_solve`. |
| M-1 | Fixed (LOG 59). Options 250, 300, 350, 400 are givens; exact and rounded methods, nearest option chosen. |
| M-2 | Fixed (LOG 58). |
| M-3 | Fixed (LOG 61). |
| M-4 | Fixed (LOG 60): 4 × side by `geo.side_count` and `rel.square_perimeter`; 2l + 2w traced as a third method. |
| M-5 | Fixed (LOG 58): equation steps per form; items shown as equations are read as equations. |
| L-1 | Fixed (LOG 61). |
| L-2 | Fixed (LOG 61): `card.put`. |
| L-3 | Kept, with the reason in LOG 61. The check already compares the new side with both old sides when they differ. |
| L-4 | Fixed (LOG 58). |
| L-5 | Kept (LOG 61). |

Split and the anchors were rerun so the checker runs (193 atoms, 65
anchors); they stay provisional until a review passes.
