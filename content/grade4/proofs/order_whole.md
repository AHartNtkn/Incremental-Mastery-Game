# order_whole: four six-digit numbers from least to greatest

**Θ.** The draw takes a six-digit base and the set {base,
base + i·1000, base + j·10, base − k·10000} for i, j, k from 1 to 9. It
keeps the set only when it has four members, all of six digits, and
gives them in a sampled order. **Cell**: one, Θ itself.

**Solver.** Two taught methods (`OrderWhole.solve_all`): lining up and
inserting. Each trace begins with the method step (`ord.meth_line_up` or
`ord.meth_insert`) on four whole numbers. That is in bounds: at least
two inputs, all whole numbers.

## Totality and correctness

By L7, both methods complete with inputs in tables L4, L5 and L7 and
return the four numbers in ascending order. The four numbers are
distinct and six-digit, which are L7's hypotheses. `ans` writes
`ans.state` on the four cells, and the checker `ascending` accepts the
sorted list.

## Observations

- **Decisions** (`cmp.*` decisions, `ord.decide_*`, `ins.decide_*`, the
  methods): m = 2, e = 0.5. `cmp.whole` and `cmp.digits` have m = 3.
- **`pv.count_places`**: board and field. Its result is 6.
- **`pv.split`**: chart-field, m = 10^6.
- **`ord.by_places`**: number-field, m = 10^4 (four ranks).
- **`ord.by_digit`**: number-field, m = 10^(group size). The group size
  is 2 to 4, so m ≥ 100. **Bound** ≥ 0.99. A replay attains it whenever
  a group of two occurs.
- **`ord.next`**: card-drop, m = 4 − (the numbers already taken). The
  line-up trace takes the first three numbers in turn, so m is 4, 3 and
  2 in every instance. The least is 0.5 and fixed.
- **`ord.place`**: gap-drop, m = L + 1 for a row of L. The insertion
  trace places the second, third and fourth numbers into rows of 1, 2
  and 3 in every instance. The least is 0.5 and fixed. Its result is the
  gap, at most 3.
- **`ans.state`**: answer-field, fixed.
- **Largest results.** `ord.next` gives one of the numbers, at most
  999,999; its drag is the card-drop. `ord.place` gives a gap, at most 3.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `ord.next`: 100,000 to 999,999. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `ord.place`: 0 to 3. Why: a gap of a row of at most three.
- `pv.count_places`: {6}. Why: the places of the numbers the draw makes.

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 4 numbers are written in, over 6 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

No product of this family has a column, so the chart holds only the numbers written in.
