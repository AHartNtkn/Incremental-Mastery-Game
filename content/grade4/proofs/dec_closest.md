# dec_closest: which of three decimals is closest to x

**Θ.** The draw samples four distinct whole numbers from 1 to 99, an
ordered sample. The first is x and the rest are the candidates, each
written as hundredths ("0.07", "0.42"). It keeps the sample only when
the three distances to x are distinct. **Cell**: one, Θ itself (the draw
has no arguments).

**Solver.** One method:

1. It reads x and each candidate as a count of hundredths (`dec.read`).
2. For each candidate it compares the counts (`frac.cmp_like`) and
   decides which way to subtract (`dist.decide_*`).
3. It finds the distance (`sub_any`).
4. From the second candidate on, it compares the distance with the best
   so far (`frac.cmp_like`) and keeps or takes (`cmp.decide_*`).
5. The answer is the best candidate, a given, stated with `ans.state`.

## Totality and correctness

- **`dec.read`** on "0.dd": one or two digits after the point, and a
  count of at most 999. Each reads as [n, 100] with 1 ≤ n ≤ 99.
- **`frac.cmp_like`** on (c, 100, x, 100) and on (dist, 100, best, 100):
  whole numbers 0 to 1000 with equal denominators. It is in bounds.
- **`dist.decide_from_candidate`** on ">" and on "<" (one production,
  note 77). The candidates differ from x, so "=" does not occur. Its
  result is its run's option.
- **`sub_any(a, b)`** with a > b ≥ 1, both at most 99. When b and a − b
  form a fact, it writes `sub.fact`, whose bound is that same test. Its
  result a − b is then at most 18, since the fact's two numbers sum to at
  most 19 and b ≥ 1.
  Otherwise it does column subtraction (L3) and `as_number` (L4). The
  result is |c − x|, from 1 to 98.
- **`cmp.decide_take`/`cmp.decide_keep`** on "<" or ">". The distances
  are distinct, so "=" does not occur. The key follows the run ("<"
  takes).
- The kept candidate is the one with the least distance. The checker
  `dec_closest` accepts it.

## Observations

- Every decision (`dist.*`, `cmp.decide_*`) has m = 2. `frac.cmp_like`
  is option-drop with m = 3.
- `dec.read`: count-unit-field, m fixed.
- `ans.state`: answer-field, m fixed.
- **Whole-number results:**
  - `sub.fact` ≤ 18;
  - `sub.self` 0;
  - `sub.lend` ≤ 9;
  - `pv.add_ten` ≤ 19;
  - `pv.bring_down` ≤ 9;
  - `pv.all_zero` 0;
  - `pv.compose` ≤ 98;
  - `copy` ≤ 9.

  `pv.split` is chart-field, with m at least 10.
- **`copy`**: slot-fill. Before any copy, the chart of a number has been
  written, so at least two values are shown: the number's digits and the
  strings given. **Bound** ≥ 0.5.
- **`pv.split`**: chart-field, m = 10^(the number's digits). A distance
  can have one digit, so m ≥ 10. **Bound** ≥ 0.9, attained by a one-digit
  distance.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `copy`: 0 to 9. Why: a digit or a carry moved unchanged.
- `pv.add_ten`: 10 to 18. Why: a digit below the one taken from it, plus ten (it is at most 8, so at most 18).
- `pv.all_zero`: {0}. Why: a column of zeros.
- `pv.bring_down`: 1 to 9. Why: a nonzero digit brought down.
- `pv.compose`: 0 to 98. Why: the values its step can give in this family's cells.
- `sub.fact`: 1 to 18. Why: a difference of the column's digits, after any regroup.
- `sub.lend`: 0 to 9. Why: a digit less the one lent.
- `sub.self`: {0}. Why: a digit less itself.

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 6 numbers are written in, over 2 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

| Column | Cells per row |
|---|---|
| 0 | answer 2, regroup 3, working 3 |
| 1 | answer 3, regroup 3, working 3 |

## Ranking of the copy step

Note 78 rule 4 ranks a drag template by e under the law uniform over its responses in R_T, the copy
step's certified results over every family (0 to 9). Copy's slot-fill responses are the values shown at
the step, so at one step e = 1 − 1/|W|, where W is the shown values that lie in R_T. The proof states the
least over Θ as e = 2/3 (|W| = 3), in `PROOFS["dec_closest"]["rank"]`; `tools/rank.py` replays every cell and
refuses the family if a replay goes lower or none reaches it. Witness: x = 0.06, candidates 0.36, 0.17, 0.82 (the tens digit brought down shows 0, 3 and 6 in R_T among five values).

*Not yet argued.* That no instance shows fewer than 3 values in R_T at a copy step is the least the
replays show; this proof does not derive it from the chart's shape. The translation review is asked to
check it.

