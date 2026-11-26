# digit_ratio_test: whether the digit's value in b is `ratio` times its value in a

**Θ.** The digit_ratio draw (see [digit_ratio.md](digit_ratio.md)), with
ratio chosen from 10 and 100. **Cells**: digits = 4 and digits = 5.

**Solver.** `digit_ratio` as in digit_ratio, then `test.equal` on (10,
ratio).

## Totality and correctness

The digit_ratio proof gives the ratio 10 step-checked. `test.equal` takes
two whole numbers (table L8). It is the last step, so `ans` writes
nothing. The checker `digit_ratio_test` accepts (10 = ratio).

## Observations

As for digit_ratio, plus `test.equal`, which is option-drop and
word-field with m = 2 (yes, no), so e = 0.5.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `pv.place_of`: 0 to 4. Why: a place of a number of at most five digits.
- `pv.place_ratio`: {10}. Why: the ratio of a digit's value to the same digit one place to the right.
- `pv.term_hundreds`: the multiples of 100 from 100 to 900. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.term_ten_thousands`: the multiples of 10,000 from 10,000 to 90,000. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.term_tens`: the multiples of 10 from 10 to 90. Why: the values its step can give in this family's cells.
- `pv.term_thousands`: the multiples of 1,000 from 1,000 to 9,000. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 2 numbers are written in, over 5 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

No product of this family has a column, so the chart holds only the numbers written in.
