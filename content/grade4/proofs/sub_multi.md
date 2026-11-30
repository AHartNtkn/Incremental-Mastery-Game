# sub_multi: the difference a − b

**Θ.** The draw makes x = `ndig(a_digits)` and y = `ndig(b_digits)`, for
a_digits from 4 to 6 and b_digits from 3 to 5. It keeps x ≠ y and sets
a = max, b = min. **Cells**: the 9 argument pairs. Their union is Θ by
definition. Two pairs that give the same instance (for example (4, 5)
and (5, 4)) agree on it, because the solver reads only a and b.

**Solver.** `as_number(column_sub(a, b))`, then `ans`. One method.

## Totality and correctness

1. a > b ≥ 100 and a ≤ 999,999.
2. `chart` writes `pv.split` on a and b (L4).
3. By L3, the subtraction completes with inputs in table L3 and returns
   |A| digit cells reading a − b.
4. `as_number` drops the zero cells at the top and composes the rest
   (L4). It writes a step when two or more cells remain. With one cell
   (a − b ≤ 9), the cell itself is the answer.
5. `ans` writes `ans.state` (no bounds) when that cell is not the last
   step written.
6. The checker `difference` accepts a − b.

## Observations

- **Decisions** `sub.decide_regroup`, `sub.decide_no_regroup`,
  `sub.decide_look_further` and `sub.decide_lend_here`: m = 2, e = 0.5.
- **`sub.fact`, `sub.self`, `sub.lend`, `pv.add_ten`, `pv.bring_down`,
  `pv.all_zero`**: number-board and number-field. By L3 their results
  are at most 9, 0, 9, 19, 9 and 0.
- **`pv.split`**: chart-field, fixed by the cell.
- **`pv.compose`**: number-field. Its result is a − b < 999,999.
- **`ans.state`**: answer-field, m = 10^7.
- **`copy`**: slot-fill. a ≠ b are both shown from the start, so m ≥ 2.
  **Bound** ≥ 0.5. It copies a digit, so its result is at most 9.
- **`ans.state`**: its result is a − b ≤ 999,998.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `ans.state`: 0 to 999,998. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `copy`: 0 to 9. Why: a digit or a carry moved unchanged.
- `pv.add_ten`: 10 to 18. Why: a digit below the one taken from it, plus ten (it is at most 8, so at most 18).
- `pv.all_zero`: {0}. Why: a column of zeros.
- `pv.bring_down`: 1 to 9. Why: a nonzero digit brought down.
- `pv.compose`: 0 to 999,998. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `sub.fact`: 1 to 9. Why: a difference of the column's digits, after any regroup.
- `sub.lend`: 0 to 9. Why: a digit less the one lent.
- `sub.self`: {0}. Why: a digit less itself.

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 2 numbers are written in, over 6 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

| Column | Cells per row |
|---|---|
| 0 | answer 1, regroup 1, working 2 |
| 1 | answer 1, regroup 2, working 1 |
| 2 | answer 1, regroup 2, working 1 |
| 3 | answer 1, regroup 2, working 1 |
| 4 | answer 1, regroup 2, working 1 |
| 5 | answer 1, regroup 1 |

## Ranking of the copy step

Note 78 rule 4 ranks a drag template by e under the law uniform over its responses in R_T, the copy
step's certified results over every family (0 to 9). Copy's slot-fill responses are the values shown at
the step, so at one step e = 1 − 1/|W|, where W is the shown values that lie in R_T. The proof states the
least over Θ as e = 0.5 (|W| = 2), in `PROOFS["sub_multi"]["rank"]`; `tools/rank.py` replays every cell and
refuses the family if a replay goes lower or none reaches it. Witness: a = 9999, b = 999 (the copy of the thousands digit shows 0, 9, 999 and 9999, of which 0 and 9 are in R_T).

*Not yet argued.* That no instance shows fewer than 2 values in R_T at a copy step is the least the
replays show; this proof does not derive it from the chart's shape. The translation review is asked to
check it.

