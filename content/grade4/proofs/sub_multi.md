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
