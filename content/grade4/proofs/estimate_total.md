# estimate_total: the total of two or three numbers, each rounded to the hundred

**Θ.** The draw makes `terms` numbers (2 or 3), each a whole number from
100 to 999, with the unit 100. The story is told from them (`tell`), and
its relation's quantities are the rounded numbers q_i =
(n_i + 50) // 100 × 100. **Cells**: terms = 2 and terms = 3.

**Solver.** Each number is rounded (`round_to`) by one of two taught
methods. `_run_all` writes one trace per combination of methods, so 2^terms
traces. Then the story's clause is read (`setup`) and the rounded numbers
are added (`add_many`).

## Totality and correctness

1. **Rounding.** By L6, each `round_to` completes by either method with
   inputs in tables L1, L4 and L6, and gives q_i. The unit's chart is
   written once (`pv.split` on 100) and reused.
2. **Reading the clause.** `setup` writes `rel.join` on [the clause, the
   rounded cells]. Its check (`productions.py`, `_relation`) asks two
   things: that the clause's ask matches the result q, which is the
   clause's own quantities, and that every rounded value is in q. Both
   hold because the story's q is built from the same rounding (`tell`),
   and L6 gives the same values. Joining has one method (`_methods`), so
   no method step is written. The operands are the relation's cells
   "step:sN#k", with values q_k. These references are new, so they have
   no charts yet.
3. **Adding** (`add_many` on q_1..q_terms, each a multiple of 100 from
   100 to 1000).
   - *Disjoint values*, with no two forming a fact (no q is ≤ 18): it
     writes `pv.combine`. The values are disjoint and the sum is at most
     3000 (L6 table rows are the halfway pairs. `pv.combine`'s bound is
     disjointness and size, which hold here.)
   - *Two values, not disjoint*: `add_any` is not a fact, so it does
     column addition (L1) and `as_number` (L4).
   - *Three values, not disjoint*: none is ≤ 9, so it does
     `column_add_many` of three (L2) and `as_number`.
   - Each new operand is charted once (`pv.split`, L4).
4. **Answer.** The last step is the `pv.combine` or the `pv.compose`, so
   `ans` writes nothing. The value is Σ q_i, which the checker
   `estimate_total` accepts (it rounds with `_round`, the same formula).

## Observations

- **Decisions.** Every decision (the rounding methods, up/down, the
  halfway decisions, carry/no carry) has m = 2 options, so e = 0.5.
  `cmp.whole` has m = 3.
- **`rel.join`**: relation-field, m fixed.
- **Whole-number types and their largest results:**
  - `add.fact` ≤ 19 (L1, L2);
  - `add.digit_on` ≤ 27;
  - `pv.ones` ≤ 9;
  - `pv.tens` ≤ 2;
  - `pv.bring_down` ≤ 9;
  - `pv.all_zero` 0;
  - `pv.digit_up` ≤ 10;
  - `pv.zero_out` 0;
  - `pv.half_unit` 50;
  - `pv.combine` ≤ 3000. The halfway number is ≤ 950. A sum is ≤ 3000.
    `pv.combine` is a written form, so it has no board;
  - `pv.compose` ≤ 3000.

  The board-eligible types are all below 435.
- **`pv.split`**: chart-field. Its least m is 10^3 in every instance,
  from the three-digit n_i.
- **`copy`**: slot-fill. The givens alone show the unit 100 and the
  story's text, so m ≥ 2. **Bound** ≥ 0.5. It copies a hundreds digit
  or a carry, so its result is at most 9.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `add.digit_on`: 20 to 27. Why: a digit added onto a sum of two digits.
- `add.fact`: 2 to 19. Why: a column sum of two nonzero digits, or a sum and its carry (L1); a column with a zero digit is `pv.bring_down` or `pv.all_zero` instead, so the least is 1 + 1.
- `copy`: 0 to 9. Why: a digit or a carry moved unchanged.
- `pv.all_zero`: {0}. Why: a column of zeros.
- `pv.bring_down`: 1 to 9. Why: a nonzero digit brought down.
- `pv.combine`: the multiples of 50 from 100 to 3,000. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.compose`: the multiples of 100 from 100 to 3,000. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.digit_up`: 1 to 10. Why: a digit raised by one when rounding up.
- `pv.half_unit`: {50}. Why: half of the unit rounded to.
- `pv.ones`: 0 to 9. Why: the ones digit of a column sum.
- `pv.tens`: 1 to 2. Why: the carry of a column sum.
- `pv.zero_out`: {0}. Why: a place zeroed by rounding.

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 7 numbers are written in, over 4 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

| Column | Cells per row |
|---|---|
| 0 | answer 7 |
| 1 | answer 7 |
| 2 | answer 7, working 5 |
| 3 | answer 4, carry 3, working 1 |

## Ranking of the copy step

Note 78 rule 4 ranks a drag template by e under the law uniform over its responses in R_T, the copy
step's certified results over every family (0 to 9). Copy's slot-fill responses are the values shown at
the step, so at one step e = 1 − 1/|W|, where W is the shown values that lie in R_T. The proof states the
least over Θ as e = 0.5 (|W| = 2), in `PROOFS["estimate_total"]["rank"]`; `tools/rank.py` replays every cell and
refuses the family if a replay goes lower or none reaches it. Witness: nums = [100, 100], unit 100 (the hundreds digit kept shows 0, 1 and 100, of which 0 and 1 are in R_T).

*Not yet argued.* That no instance shows fewer than 2 values in R_T at a copy step is the least the
replays show; this proof does not derive it from the chart's shape. The translation review is asked to
check it.

