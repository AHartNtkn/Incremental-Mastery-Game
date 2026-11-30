# The copy step's ranking in the families certified by proof

Families: `add_multi`, `sub_multi`, `estimate_total`, `closest_left`, `dec_closest`. Read by
`tools/rank.py` (the rank stage), which states the value below in `STATED` and replays every cell of
each family's proof and each witness here; a replay may only refute it.

**Claim.** At every copy step of these families, at least two whole numbers from 0 to 9 have been
shown, so W, the shown values in R_T, has |W| ≥ 2, and the least ranking e of copy's slot-fill over Θ
is 1 − 1/2 = **1/2**. Each witness below attains |W| = 2, so the least is exactly 1/2.

R_T for copy is 0 to 9 (the union of the certificates' `results`). Copy's slot-fill responses at a step
are the whole numbers shown before it: the givens and every earlier product, with each number written
into the chart (`pv.split`) shown digit by digit (tools/translate.py `contexts_of`). The copied value d
is itself an earlier product or a written digit, and lies in 0 to 9, so d ∈ W. It remains to show a
second value of W. Every copy step of these families is one of four kinds (their reasons name them).

1. **A digit brought down** ("nothing else in the …: bring the d down"), in a column c ≥ 1 where only
   the upper number has a digit. Both numbers in the chart have a ones digit, and the method works the
   ones column first, so its product is shown before the copy. If some written digit differs from d,
   it is a second value of W. Otherwise every written digit is d. The upper number has more places
   than the lower, so its leading digit, d, is not 0. The ones column then holds d and d. Subtraction
   writes d − d = 0 ≠ d. Addition writes 2d, which is not d, and when 2d ≥ 10 its ones digit 2d − 10,
   which is not d either since d < 10.
2. **A lent digit brought down** (d is `sub.lend`'s product, t − 1 for the digit t lent from). The
   digit t is written, so shown, and t ≠ d.
3. **A carry written** (d is a carry, 1 or 2). The column whose sum s ≥ 10 gave it is worked first and
   writes its ones digit s − 10. If s − 10 ≠ d, that is a second value. Otherwise s = 10 + d ≤ 12, and
   the column's digits, which are shown, add to s. Two or three digits of at most d each (two digits
   and a carry of at most d) cannot reach 10 + d when d ≤ 2, so one of them differs from d.
4. **A rounding digit that stays** (`estimate_total`, "the hundreds stay d"). Before it, the method
   writes 0 in every place below the unit (`pv.zero_out`), so 0 is shown. If d ≠ 0 the two are
   different. If d = 0, the number rounded is positive, so one of its written digits is not 0.

**Witnesses** (|W| = 2; `tools/rank.py` `WITNESSES`):

| Family | Instance | W at the copy |
|---|---|---|
| add_multi | a = 100, b = 1000 | {0, 1} |
| sub_multi | a = 9999, b = 999 | {0, 9} |
| estimate_total | 100 and 100, to the nearest hundred | {0, 1} |
| closest_left | 660 in all, 60 and 173 known, candidates 350, 400, 450, 500 | two values (tools review 1, F1) |
| dec_closest | 0.98, candidates 0.09, 0.57, 0.42 | {8, 9} (tools review 1, F1) |

The bound needs only |W| ≥ 2. A replay with |W| = 1 would refute it, and the rank stage then refuses
the family.
