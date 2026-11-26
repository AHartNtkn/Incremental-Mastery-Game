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
