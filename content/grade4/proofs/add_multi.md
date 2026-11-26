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
