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
