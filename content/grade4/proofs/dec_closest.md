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
- **`dist.decide_from_candidate`** on ">" and **`dist.decide_from_number`**
  on "<". The candidates differ from x, so "=" does not occur. The key
  agrees with the production's run.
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
