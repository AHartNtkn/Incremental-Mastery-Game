# compare_whole_test: whether a < b or a > b holds

**Θ.** The draw takes `digits` from 4 to 6 and `close_pair`: a number a
of that many digits, a place where b first differs from it, a different
digit there (not 0 at the top place), and any digits below. Every pair of
different numbers of that many digits is drawn this way, since two
different numbers first differ at some place. It adds a sign, "<" or
">". **Cells**: three, one for each value of `digits`.

**Solver.** `compare_big` on a and b, then `test.relation` on the sign
found and the sign stated.

## Totality and correctness

a ≠ b, both of 4 to 6 digits, so L5 applies: `compare_big` completes
with inputs in tables L4 and L5 and returns the sign of a against b,
never "=". `test.relation` takes two signs from {<, >}; it is in bounds
and gives whether they agree. The checker accepts that truth value.

## Observations

- **Decisions** (`cmp.decide_same_places`, `cmp.decide_next_place`,
  `cmp.decide_settled`) and `test.relation`: two options, m = 2,
  e = 0.5, fixed.
- **`cmp.whole`, `cmp.digits`**: three signs, m = 3, fixed.
- **`pv.count_places`**: board (m = the board's detents) and field
  (m = 10^7), fixed. Its result is `digits`, at most 6.
- **`pv.split`**: chart-field, m = 10^`digits`, fixed by the cell. Its
  results are digits, which have no board.
- The two numbers have the same number of places, so
  `cmp.decide_more_places` never occurs.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `pv.count_places`: 4 to 6. Why: the places of the numbers the draw makes.

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 2 numbers are written in, over 6 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

No product of this family has a column, so the chart holds only the numbers written in.
