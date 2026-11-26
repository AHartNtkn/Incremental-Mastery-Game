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
