# digit_ratio: how many times the value of a digit in b is its value in a

**Θ.** The draw takes `digits` (4 or 5), a digit d from 1 to 9 and a
place i from 0 to digits − 2. It writes two numbers of `digits` digits.
Every place holds a digit other than d, except that a has d at place i
and b has d at place i + 1. It keeps them only when the leading digit is
not 0. **Cells**: digits = 4 and digits = 5.

**Solver.** `digit_ratio`: `digit_value` of d in a, then in b, then
`pv.place_ratio`. One method.

## Totality and correctness

1. In a, d occurs exactly once (at place i), and in b exactly once (at
   place i + 1).
2. Both numbers have 4 or 5 digits.
3. By L8, the two values are d·10^i and d·10^(i+1). `pv.place_ratio` on
   them is in bounds and gives 10.
4. That step is the last, so `ans` writes nothing.
5. The checker `digit_ratio` accepts 10 (`_ratio`).

## Observations

- **`pv.split`**: chart-field, m = 10^digits, fixed by the cell.
- **`pv.place_of`**: place-drop, m = the chart's length = digits, fixed
  by the cell. Its word-field has m = 7. Its result, the place, is at
  most 4.
- **`pv.term_*`**: number-field (written forms), m = 10^7. A term in
  place k is at most 9·10^k: 90, 900, 9,000 and 90,000.
- **`pv.place_ratio`**: board and field. Its result is 10.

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
