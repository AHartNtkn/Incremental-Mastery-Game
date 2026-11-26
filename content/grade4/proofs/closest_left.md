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
  - On ">" it writes `dist.decide_from_candidate` and `sub_any(c, x)`.
    On "<" or "=" it writes `dist.decide_from_number` and `sub_any(x, c)`.
    The production accepts "=", and the key agrees with its run.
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
  - `pv.count_places` ≤ 4 (only outside Θ′, see below);
  - `pv.combine` ≤ 899;
  - `pv.compose` ≤ 999 (g − d1 ≤ 949, s ≤ 899, x ≤ 899, a distance
    ≤ 950);
  - `ans.state` ≤ 1050.
- **`copy`**: slot-fill. The givens show g, d1, d2 and the story's text,
  so m ≥ 2. **Bound** ≥ 0.5.
- **`pv.split`**: chart-field, m = 10^(the number's digits). A distance
  can have one digit, so m ≥ 10. **Bound** ≥ 0.9, attained by a one-digit
  distance.

## The item support

An instance with an option above 1,000 has the option 1,050, and its
worked solution compares 1,050 with x by `compare_big`, which counts four
places against three and writes `cmp.decide_more_places`. No sampled
problem's worked solution shows that step type, so it has no unit and no
template, and the instance is outside the item support Θ′ (resolution
§6, "Restriction of Θ"; `certify.run_instance`). Conversely, with every
option at most 1,000, every comparison is `cmp.whole`, and the step
types are those listed above, all of which the sampled problems show.
So Θ′ is exactly the instances whose options are all at most 1,000.

The option 1,050 occurs only when near = 900 and j = 0, that is
x ∈ [875, 899]. `prove.py` (`_closest_left_lost_mass`) sums the draw's
probabilities exactly over g, the sum d1 + d2 (counting its pairs) and
j: the lost mass is about 6 × 10⁻⁶. Every replay checks that an
instance is outside Θ′ exactly when an option is above 1,000.
