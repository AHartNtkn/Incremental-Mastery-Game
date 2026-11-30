# closest_left: which option is closest to what is left

**Θ.** The draw takes:

- a goal g from 300 to 999;
- d1 and d2 from 50 to g // 2, keeping the instance only when
  x = g − d1 − d2 ≥ 100, so x ∈ [100, 899] and d1 + d2 ≤ 899;
- near = x rounded to the nearest 50, which lies in [100, 900];
- start = max(0, near − 50·j) for j from 0 to 3, and the four options
  start, start + 50, start + 100, start + 150, which lie in [0, 1050].

It keeps the instance only when one option is strictly nearest. The
story is told from these numbers (`tell`). **Cell**: one, Θ itself.

**Solver.**

1. It reads the clause as a missing part (`rel.missing_part`, whose
   quantities are [g, d1, d2]). A missing part with three quantities has
   one method (`_methods`), so no method step is written.
2. It finds what is left by `missing_part_of`, which has two taught
   methods and so writes two traces.
3. It finds the nearest option by `closest_of`.

## Totality and correctness

- **The relation.** Its check holds: the clause's ask is the result [g,
  d1, d2], and there are no extra inputs.
- **Taking each away in turn.** `meth.subtract_each` gets three whole
  numbers. `sub_many` first does `column_sub(g, d1)`: d1 ≥ 50, so the
  pair is not a fact, and g > d1. Then it does `column_sub` of that
  chart and d2: g − d1 > d2 because x ≥ 100. Both are L3. Then
  `as_number` (L4) composes x ≥ 100.
- **Adding the known parts first.** `meth.add_known_first`. Then
  `add_many([d1, d2])`:
  - if they are disjoint it writes `pv.combine`, which is in bounds
    (disjoint, sum ≤ 899);
  - otherwise `add_any`, which is not a fact (both ≥ 50), so column
    addition (L1) and `as_number`.

  Then `missing_part_fact(g, s)`: `_missing_add(s, g)` fails because
  s ≥ 100 is no fact (`_missing_add` needs the fact's numbers at most 18). So it calls `sub_any(g, s)`, which is column
  subtraction (L3, g > s), then `as_number`.
- **The nearest option** (`closest_of(x, options)`). For each option c:
  - When c and x are at most 1000, it writes `cmp.whole` (bound 0..1000).
    Otherwise c = 1050, and `compare_big` (L5; 1050 ≠ x) counts four
    places against three.
  - It writes `dist.decide_from_candidate` (one production, note 77).
    On ">" it then writes `sub_any(c, x)`; on "<" or "=", `sub_any(x, c)`.
    The production accepts "=", and its result is its run's option.
  - `sub_any(a, b)` with a ≥ b ≥ 0:
    - equal numbers give `sub.self`, since x ≥ 100 ≥ 1;
    - b and a − b are never a fact, because a ≥ 100 makes a − b or b
      exceed 18;
    - otherwise it does column subtraction (L3, including b = 0) and
      `as_number`.

    The distance is |c − x| ≤ 950.
  - From the second option on, it writes `cmp.whole` on two distances
    ≤ 950, then `cmp.decide_take` on "<" and `cmp.decide_keep` otherwise.
- It keeps an option only when it is strictly nearer, so it ends on the
  unique nearest option. That is a given, stated with `ans.state`. The
  checker `closest_left` accepts it.

## Observations

- Every decision has m = 2. `cmp.whole` has m = 3. `rel.missing_part`:
  relation-field. `ans.state`: answer-field.
- **Whole-number results:**
  - `add.fact` ≤ 19;
  - `pv.ones` ≤ 9;
  - `pv.tens` 1;
  - `pv.bring_down` ≤ 9;
  - `pv.all_zero` 0;
  - `sub.fact` ≤ 9;
  - `sub.self` 0;
  - `sub.lend` ≤ 9;
  - `pv.add_ten` ≤ 19;
  - `copy` ≤ 9;
  - `pv.count_places` ≤ 4;
  - `pv.combine` ≤ 899;
  - `pv.compose` ≤ 999 (g − d1 ≤ 949, s ≤ 899, x ≤ 899, a distance
    ≤ 950);
  - `ans.state` ≤ 1050.
- **`copy`**: slot-fill. The givens show g, d1, d2 and the story's text,
  so m ≥ 2. **Bound** ≥ 0.5.
- **`pv.split`**: chart-field, m = 10^(the number's digits). A distance
  can have one digit, so m ≥ 10. **Bound** ≥ 0.9, attained by a one-digit
  distance.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `add.fact`: 2 to 19. Why: a column sum of two nonzero digits, or a sum and its carry (L1); a column with a zero digit is `pv.bring_down` or `pv.all_zero` instead, so the least is 1 + 1.
- `ans.state`: the multiples of 50 from 0 to 1,050. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `copy`: 0 to 9. Why: a digit or a carry moved unchanged.
- `pv.add_ten`: 10 to 18. Why: a digit below the one taken from it, plus ten (it is at most 8, so at most 18).
- `pv.all_zero`: {0}. Why: a column of zeros.
- `pv.bring_down`: 1 to 9. Why: a nonzero digit brought down.
- `pv.combine`: 0 to 899. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.compose`: 0 to 999. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.count_places`: 1 to 4. Why: the places of the numbers the draw makes.
- `pv.ones`: 0 to 9. Why: the ones digit of a column sum.
- `pv.tens`: {1}. Why: the carry of a column sum.
- `sub.fact`: 1 to 9. Why: a difference of the column's digits, after any regroup.
- `sub.lend`: 0 to 9. Why: a digit less the one lent.
- `sub.self`: {0}. Why: a digit less itself.

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 9 numbers are written in, over 4 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

| Column | Cells per row |
|---|---|
| 0 | answer 5, regroup 6, working 6 |
| 1 | answer 5, carry 1, regroup 12, working 7 |
| 2 | answer 3, carry 1, regroup 7, working 6 |
| 3 | regroup 2 |

## Ranking of the copy step

Note 78 rule 4 ranks a drag template by e under the law uniform over its responses in R_T, the copy
step's certified results over every family (0 to 9). Copy's slot-fill responses are the values shown at
the step, so at one step e = 1 − 1/|W|, where W is the shown values that lie in R_T. The proof states the
least over Θ as e = 2/3 (|W| = 3), in `PROOFS["closest_left"]["rank"]`; `tools/rank.py` replays every cell and
refuses the family if a replay goes lower or none reaches it. Witness: goal 300, done 50 and 50, candidates 200, 250, 300, 350 (the carried 1 shows 0, 1 and 5 in R_T among nine values).

*Not yet argued.* That no instance shows fewer than 3 values in R_T at a copy step is the least the
replays show; this proof does not derive it from the chart's shape. The translation review is asked to
check it.

