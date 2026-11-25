# Trace review 4 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 3](trace-review-3.md) (172 problems, 204 traces, 2,805 steps).
Findings as reported; dispositions follow.

## Findings: the bank does not pass

**Read:** CLAUDE.md; note 15 §7.3, §7.15, §7.16, §7.18 rule 13; note 43
Q1; brainstorm 08 §5; LOG 1–44; reviews 1–3; productions.py, teacher.py;
every trace and anchor. No files edited. Most of the bank would be
accepted; the column work, long division, rounding, place value, factor
search, decimal comparison and the two-method fraction and mixed-number
traces are fine.

### Severe

- **V1.** The `rel.*` keys merge recognitions a teacher keeps apart:
  `rel.product` covers area and equal groups, `rel.sum` join and
  perimeter, `rel.factor` sharing, groups of a size, a rectangle's side
  and a square's side (with an invented "shared equally" reason),
  `rel.part` take-away and missing part (§7.15 items 9–10, §7.17 item 2).

### Medium

- **M-a.** Taught methods neither traced nor refused: the perimeter
  formula 2 × (l + w); comparing by common numerators (NYSTP-2024-24);
  the second mixed-number method in `mixed_missing`.
- **M-b.** `round_cards`: whether a bound still binds has no decision step;
  the largest-first choice is not a step and "any card fits" misleads
  (MCAS-2026-12a, 12b).
- **M-c.** Several numbers are added two at a time with digits copied down
  again (MCAS-2024-8, MCAS-2025-25); LOG 31 contradicts itself.
- **M-d.** NYSTP-2026-26: 46 tenths become 4 6/10 with no step making the
  wholes.

### Low

- **L-a.** A clause's step lacks the earlier clause that holds its numbers
  (MCAS-2024-12a).
- **L-b.** `div.one` in `dec_plot`; `cnt.true` counting failed tests in the
  prime test.
- **L-c.** 1 × 10 by `pv.times_pow10` (NYSTP-2024-23); 100 ÷ 10 by
  `div.fact` (MCAS-2025-21).
- **L-d.** MCAS-2026-34 s5's reason contradicts its result; NYSTP-2025-27
  s1's reason lists the mixed numbers' parts as separate quantities.
- **L-e.** `fac.pick_side` and `cnt.choose` store only picks that succeed.

### Review 3 rechecked

Holds: S2, M1, M4, M6, M7, L2, L4. Partial: S1 (V1), M2 (`mixed_missing`),
M3 (M-b), M5 (M-c, L-b, L-c), L3 ("1 part are"), L5 (narrowly). Does not
hold: L1 (templated anchor reasons remain).

## Dispositions

The rules adopted are LOG items 45–49.

| # | Disposition |
|---|---|
| V1 | Fixed. One recognition per situation, `rel.<situation>`, ten in all, with a square's side and a rectangle's side from its area as their own situations (LOG 45). |
| M-a | Fixed. Perimeter by adding the sides or doubling length plus width; same-numerator comparison by part size; both mixed-number methods in `mixed_missing` (LOG 46). |
| M-b | Fixed. The next card for greatest or least is a step; whether each bound still binds is a decision; the reason no longer says "any card" (LOG 48). |
| M-c | Fixed. Several numbers are stacked once and added column by column (LOG 47); LOG 31's running-total sentence is struck. |
| M-d | Fixed. `pv.tens_count` makes the wholes (LOG 49). |
| L-a | Fixed. Scene-setting clauses are inputs of the clause's step (LOG 45). |
| L-b | Fixed. A tick worth one unit is counted, not divided; primes by the factors written (LOG 49). |
| L-c | Fixed. 1 × 10 is `mul.one`; 100 ÷ 10 is `pv.div10` (LOG 49). |
| L-d | Fixed. Both reasons are rewritten. |
| L-e | Fixed. Chosen numbers are kept or replaced by a decision, and one route chooses one that fails first (LOG 49). |
| L1 | Fixed. Anchor reasons are written per step type from what the anchor shows (LOG 49). |
| L3 | Fixed ("1 part is"). |
| L5 | No change, for the reason in review 3's disposition. |
