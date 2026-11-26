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
