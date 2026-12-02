# 132. A family's parameter ranges from its sampled problems

**Status:** resolution in part (Claude, 2026-12-02): §3's support rule
is built; the weights within the support (§4) are open. Governs: each
family's declared ranges and generator
(content/grade4/procedure/tools/catalog.py `@family`, `DENOMINATORS`,
domain/families.json).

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
samples.

## 3. The support: the specification's statement, widened to the sample (built)

**What the publishers state.** The grade 4 standards both publishers
align their items to bound several parameters (NYSED's grade 4 crosswalk,
https://www.nysed.gov/sites/default/files/programs/curriculum-instruction/nys-math-standards-grade-4-crosswalk.pdf,
quoting each standard in its CCSS and NY wording; the Massachusetts 2017
framework did not load and is not quoted):

- 4.NBT: "Grade 4 expectations in this domain are limited to whole
  numbers less than or equal to 1,000,000."
- 4.NBT.B.5: "Multiply a whole number of up to four digits by a one-digit
  whole number, and multiply two two-digit numbers."
- 4.NBT.B.6: "quotients and remainders with up to four-digit dividends
  and one-digit divisors."
- 4.OA.B.4: factor pairs, multiples, primes "in the range 1–100".
- 4.NF (every standard): "limited to fractions with denominators 2, 3, 4,
  5, 6, 8, 10, 12, and 100"; mixed numbers with like denominators;
  decimals to hundredths.
- 4.MD.A.1, 4.MD.C.6: the units listed; angles in whole degrees.

**The rule.** Note 39 S1 takes the specification as "the publisher's own
statement of D", and the sampled forms as draws from it. So a parameter's
support is the range the specification states for the family's tags. A
released sampled problem is in D by definition, and two exceed the
statement (NYSTP 2026 #25 multiplies a five-digit number, NYSTP 2024 #24
has the denominator 20); those values enter through the sample's own θ,
which every pool already poses (P §7.18 rule 12), and the generator's
range covers them where they are a range's end (`mul_1digit` keeps five
digits). The generator draws nothing else outside the statement. Where
the specification states no bound (the numbers in a story, most
measurements), the written range stands, unsourced; that is §4's case.

**Measured and fixed.** Of grade 4's 125 drawn families, 19 posed values
the statement excludes: 17 fraction families drew denominators 7, 9 or 11
(`randint(2, 12)` and the like), and `div_1digit` and `div_exact` drew
five-digit dividends though no sampled problem has one. The generator now
draws denominators from `DENOMINATORS` and dividends of at most four
digits. Every bank problem the generator writes was drawn again from the
corrected generator: 35 released items whose numbers are described, not
shown (note 39 S2), and three stated-method realizations. After the
rebuild no stored problem of a tagged family is outside the statement
other than the two sampled ones, and the gates stand where they stood
(G10 568 of 573). One redrawn instance, an order of three fractions with
one exactly one half, exposed a trace that placed that fraction against
one half twice; the step builder now places a fraction against one half,
or one whole, once per trace and reuses it.

## 4. Open: the weights within the support

The specification bounds the support and says nothing of the weights; one
or two samples cannot estimate them (§2 option 3). The generators' own
weights (a digit count uniform in its range, then a value uniform among
those of that many digits) are written by hand. The candidate ask stands:
from k samples of a family and a stated support, which estimator of D's
weights minimizes the expected loss of posing too rarely what the exam
asks against posing what it rarely asks, with both losses stated.
