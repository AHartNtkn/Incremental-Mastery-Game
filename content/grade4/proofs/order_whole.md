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
