# 132. A family's parameter ranges from its sampled problems

**Status:** research (Claude, 2026-12-02); open. Governs: each family's
declared ranges and generator (content/grade4/procedure/tools/catalog.py
`@family`, domain/families.json). Update this line and the index row
when it becomes a rule (CLAUDE.md, "How to settle an open question"
step 4).

**The question.** Anthony, 2026-12-02 14:10: "What is a family?" and
"What do they draw?" A family is one kind of exam problem with its
numbers left as parameters (note 39 S4): its givens, its requested
result, "its parameters, their declared ranges and the constraints a
generator must respect". Its generator draws the parameters within those
ranges, and every problem a skill poses beyond the exam problem itself is
such a draw, stored ahead in its pool (note 129). Nothing
says how the ranges are obtained from the sampled problems. In grade 4
they were written by hand: `div_word` draws a divisor from 2 to 9 and a
three- or four-digit dividend because its two sampled problems (MCAS 2019
#28, 2026 #30) had a three- and a four-digit dividend. Of grade 4's 125
drawn families, 53 rest on one sampled problem, 22 on two, 50 on three or
more.

## 1. Why it matters

P §7.2 defines the domain as a distribution D over problems, estimated
from samples ("a generator can extend them"). A family's generator is
that estimate for its kind of problem. Its ranges set:

- what the player is taught and tested on beyond the exam's own problems
  (every practice problem, scored item and review past the bank problem);
- the copy rate c and the group size (note 131 §2);
- R_T, the results a template must show, and so the drag layouts
  (P §7.18 rule 12).

A range too narrow leaves exam problems the player was never posed; one
too wide poses problems the exam does not ask. Neither is checked now.

## 2. The options, worked out as far as they go

1. **The sampled values only** (no generalization). Then a family with
   one sampled problem has a pool of one, and every posing repeats it
   (within days, so recalled well above the guess bound, note 129 §3). This contradicts P §7.2's "a generator can extend them".
2. **The publisher's own statement of the range.** Note 39 S1–S2 take the
   publishers' instruments as the statement of the target; where a
   publisher states a parameter's range for the items aligned to a tag
   (an item specification or test blueprint: "dividends up to four
   digits, divisors one digit"), that is the target's support for that
   parameter, from the same authority the sample comes from. It is
   sourced, not chosen. What remains is whether the stated range is the
   support of D or only an upper bound on it (publishers may state
   ranges wider than they ever use), and how to weight values within it.
3. **A statistical estimate from the samples.** With k sampled values of
   a parameter, the support's bounds can be estimated (for a uniform
   integer range, the minimum-variance unbiased estimate of the top is
   m + m/k − 1, m the largest sample). With k = 1 or 2, as for 75 of the
   125 families, any such estimate has a spread wider than the range
   itself, so it cannot settle a range alone.
4. **By hand** (now). Not a procedure; it is the kind of choice CLAUDE.md
   rules out ("Never guess and check").

Option 2 is the only one that is both sourced and usable with one or two
samples. Whether the grade 4 publishers (MCAS, NYSTP) state such ranges
for their items is a fact to look up, not a choice; that is the next
step here. Where they do, each family's ranges are checked against them
and replaced; where they do not, the question stays open, and is the
candidate ask: from k samples of a family and a stated superset, which
estimator of D's support and weights minimizes the expected loss of a
range too narrow (exam problems never posed) against one too wide
(problems the exam does not ask), with both losses stated.
