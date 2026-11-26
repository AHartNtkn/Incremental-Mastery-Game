# words_compare_test: whether the number named in words is < or > b

**Θ.** The draw takes `close_pair` with 5 digits: n and b, two different
five-digit numbers, every such pair possible (as in
[compare_whole_test](compare_whole_test.md)). It writes n's name with
`P._words` and adds a sign, "<" or ">". **Cell**: one, Θ itself.

**Solver.** `from_words` on the name, `compare_big` on n and b, then
`test.relation`.

## Totality and correctness

1. **`from_words`.** It depends only on n. The family `from_words` is
   certified by enumeration over every n of 4 and 5 digits
   (`certificates/from_words.json`): for each such n, `from_words`
   completes step-checked and gives n. So it completes here and gives n.
2. **`compare_big`.** n ≠ b, both of five digits: L5 gives the sign of n
   against b, never "=".
3. **`test.relation`**, as in compare_whole_test.

## Observations

- **Decisions, `test.relation`, `cmp.whole`, `cmp.digits`,
  `pv.count_places`**: as in compare_whole_test, with `digits` = 5.
  `pv.count_places` gives 5.
- **`pv.split`**: chart-field, m = 10^5, fixed.
- **`name.periods`, gap-drop**: m = the gaps between the name's words,
  one fewer than its words. "ten thousand" has two words, m = 1 and e = 0.
  No name has fewer than two words. So the least over Θ is **0**,
  attained (witness: "ten thousand"). Rule 8 then discards the gap-drop
  for `name.periods`. Its word-field's language is the name's words
  (type the word the thousands period ends on), m = the words, at least
  2: the least is **0.5**, attained by "ten thousand".
- **`name.read`, `pv.term_thousands`, `pv.combine`**: number-field,
  m = 10^7, fixed. Largest results: `name.read` reads a period, at most
  999; `pv.term_thousands` is at most 99 × 1,000 = 99,000; `pv.combine`
  gives n, at most 99,999. `pv.combine` does not occur when the rest is
  0; the witness "ten thousand" shows that case.

## Results and chart

**Results** (note 78 §7.1; `tools/prove.py` `results`). The replays refuse any result outside these sets.

- `name.read`: 1 to 999. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.combine`: 10,000 to 99,999. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).
- `pv.count_places`: {5}. Why: the places of the numbers the draw makes.
- `pv.term_thousands`: the multiples of 1,000 from 10,000 to 99,000. Why: a declared superset: every value is at most the bound shown under Observations, and the type's results exceed the board's 0 to 199, so only its count enters the ranking (note 78 rule 4).

**Chart** (note 79 §2.2; `tools/prove.py` `chart`; columns and keys by `tools/chart.py`). Up to 2 numbers are written in, over 5 columns. A key's row follows note 79's order. A key is in the answer row when `pv.compose` reads it at every occurrence. That holds for the column's last product (`pv.ones`, `pv.bring_down`, `pv.all_zero`, `copy`, and a difference with no later regroup). `pv.tens` goes to the carry row, and `pv.add_ten` and `sub.lend` go to the regroup row. Every other key goes to the working row (a sum that a carry may follow). A replay refuses a product under an unstated key, an answer-row key that `pv.compose` does not read, and a column holding more products in a row than stated.

*Not yet argued.* The cell counts per column and row below are the most the cells' replays show. This proof does not derive them from the trace's shape column by column. The translation review is asked to check them.

No product of this family has a column, so the chart holds only the numbers written in.
