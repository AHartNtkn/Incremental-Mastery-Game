# add_multi: the sum a + b

**Θ.** The draw makes a = `ndig(a_digits)` and b = `ndig(b_digits)`, each
taking every whole number of its digit count, for a_digits and b_digits
from 3 to 6. **Cells**: the 16 pairs (a_digits, b_digits). The digit
counts of a and b determine the cell, so the cells are disjoint and
their union is Θ.

**Solver.** `as_number(column_add(a, b))`, then `ans`. One method, one
trace.

## Totality and correctness

1. `chart` writes `pv.split` on a and on b. Both are in 100..999,999,
   inside L4's bounds.
2. By L1, the column addition completes with inputs in table L1 and
   returns a chart of a + b with its top digit not 0. That chart has 3 to
   7 cells.
3. `as_number` writes `pv.compose` on it (L4). With three or more cells
   there is always a step, and its result is a + b.
4. The last step is that `pv.compose`, so `ans` writes nothing
   (`teacher.py`, `ans`).
5. The checker `sum` accepts a + b.

## Observations

Every type here is listed with its templates (`tools/translate.py`,
`candidates`):

- **Decisions** `add.decide_carry` and `add.decide_no_carry`: option-drop
  and word-field with m = 2, so e = 0.5 on every commit.
- **`add.fact`, `pv.ones`, `pv.tens`, `pv.bring_down`, `pv.all_zero`**:
  whole-number results, number-board (m = 435) and number-field
  (m = 10^7), with a = 1. By L1 their results are at most 19, 9, 1, 9
  and 0, which are all below 435.
- **`pv.split`**: chart-field, m = 10^(number of digits). This is fixed
  by the cell, and least at the shorter of a and b.
- **`pv.compose`**: number-field, m = 10^7. It is a written form, so it
  has no board (TRANSLATE.md §2). Its result is at most
  999,999 + 999,999 = 1,999,998.
- **`copy`**: slot-fill, m = the number of distinct values shown before
  the commit. Before any copy, a's chart has been written. Its digits
  are at most 9 and a ≥ 100, so at least two distinct values are shown:
  m ≥ 2 and e ≥ 0.5. **Bound**: copy|slot-fill ≥ 0.5 (see the README for
  why a bound suffices). It copies a digit or the carry, so its result is at
  most 9.

All other response counts are fixed by the rule or by the cell, so a
cell's replays give its exact least e.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `add.fact`: 2 to 19. Why: a column sum of two nonzero digits, or a sum and its carry (L1); a column with a zero digit is `pv.bring_down` or `pv.all_zero` instead, so the least is 1 + 1.
- `copy`: 0 to 9. Why: a digit or a carry moved unchanged.
- `pv.all_zero`: {0}. Why: a column of zeros.
- `pv.bring_down`: 1 to 9. Why: a nonzero digit brought down.
- `pv.compose`: 200 to 1,999,998. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.ones`: 0 to 9. Why: the ones digit of a column sum.
- `pv.tens`: {1}. Why: the carry of a column sum.

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 2 numbers are written in, over 7 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

| Column | Cells per row |
|---|---|
| 0 | answer 1, working 1 |
| 1 | answer 1, carry 1, working 2 |
| 2 | answer 1, carry 1, working 2 |
| 3 | answer 1, carry 1, working 2 |
| 4 | answer 1, carry 1, working 2 |
| 5 | answer 1, carry 1, working 2 |
| 6 | answer 1, carry 1 |

## Ranking of the copy step

Note 78 rule 4 ranks a drag template by e under the law uniform over its responses in R_T, the copy
step's certified results over every family (0 to 9). Copy's slot-fill responses are the values shown at
the step, so at one step e = 1 − 1/|W|, where W is the shown values that lie in R_T. The proof states the
least over Θ as e = 0.5 (|W| = 2), in `PROOFS["add_multi"]["rank"]`; `tools/rank.py` replays every cell and
refuses the family if a replay goes lower or none reaches it. Witness: a = 100, b = 1000 (the copy of the thousands digit shows the values 0, 1, 100 and 1000, of which 0 and 1 are in R_T).

*Not yet argued.* That no instance shows fewer than 2 values in R_T at a copy step is the least the
replays show; this proof does not derive it from the chart's shape. The translation review is asked to
check it.

