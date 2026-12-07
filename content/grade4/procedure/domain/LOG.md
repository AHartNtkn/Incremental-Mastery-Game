# Grade 4 sample: log of the sample stage's calls

The sample stage's own judgment calls (`procedure/tasks.md` row 1). They
name sources, forms, items and standards, so they are kept here, in the
folder the skill side never opens (`procedure/tasks.md` §4); the skill
side's log, [`LOG.md`](../../LOG.md), keeps each call's effect on the
traces without them. Numbers are the items of that log.

The item ids below are the sources' own (`items.csv`, `mapping.py`);
`statements.py` gives each sampled problem the id the skill side sees,
from its family and givens.

1. **Sources and scope** are in [`README.md`](README.md) (note 39 S1–S3).
   The item table is `procedure/domain/items.csv`: 214 items, 154 in
   scope (86 Massachusetts, 68 New York). It stores no item text (licences).

4. **Instances.** New York's released items keep their own numbers.
   Massachusetts' released items keep theirs where the release shows them
   legibly; the rest of Massachusetts' items are described, not released,
   and their instances are generated from the family and the description
   (S2), seeded by the item key so the bank is reproducible. Which ones
   were written is recorded here (`mapping.py` gives None for them and
   `transcribed.json` their numbers), not in what the skill side reads. Where a description or key fixes a
   number (a quotient and remainder from the key, a total angle), the draw
   respects it (`params` on the bank problem).
5. **Description bleed.** The Massachusetts item tables wrap descriptions
   across rows. Where an item's description had to be reassembled, the
   family was chosen from the reassembled text. The calls that were not
   clear-cut: MCAS-2024-7d ("critique an estimate based on place value",
   taken as a rounding test); ~~MCAS-2024-34 (addition and subtraction of
   mixed numbers in a word problem, one answer, taken as addition)~~
   MCAS-2024-34 is `mixed_add_sub`, both operations (trace review 1,
   finding 31); MCAS-2024-22 (an equivalent fraction with a given
   denominator).

7. ~~**"Closest to"** in NYSTP-2026-19 is the option format around an exact
   two-step subtraction; the family is the subtraction (S5).~~ Superseded:
   the item's standard (NY-4.OA.3b) is assessing reasonableness by
   ~~estimation, so the family is `estimate_left` (round each amount to the
   nearest ten, then subtract), the estimate the item scores (trace review
   1, finding 34).~~ Superseded by item 59.

37. **NYSTP-2024-44** (review 2, C21). The publisher's scoring guide
    (2024 grade 4 scoring materials, question 44, guide paper 1) credits
    the exact answer, 15, found by computing the total, dividing and
    interpreting the remainder. The family keeps its exact answer. Guide
    paper 2 also credits a drawing with repeated addition; the trace
    follows multiply then divide and that route is refused (§7.16 rule
    11).

## Review 9's check against the sources

Review 9 (reviews/trace-review-9.md) found
one severe and five medium findings. Three New York items were checked
against the released test (nysedregents.org, 2024–2026 grade 4 released
items); only the facts used are recorded here.

88. **The sample pools every administration under the current
    specifications** (note 39 S2). The bank had been drawn from MCAS and
    New York 2024–2026 only. S2 asks for every administration under the
    current specifications, so the forms added are MCAS 2018, 2019 and
    2021–2023 (the 2017 framework; no test in 2020) and New York 2023 (the
    first Next Generation test). Massachusetts no longer posts its 2018
    and 2019 release documents; Rhode Island's RICAS release of each year
    is the same form, and its item table and keys were checked against
    the Massachusetts item numbering (`sources.csv` cites the RICAS
    documents). 228 items, 159 of them in the slice (187 rows with
    constructed-response parts split, LOG item 3), are added; the bank
    holds 405 problems in 126 families (from 218 in 108).
    - *Items mapped to families already built*, with the released numbers
      where legible (LOG item 4). Parts that ask the player to explain,
      critique or name a reason are folded into the part whose answer they
      justify, as before (2018-7c's criteria, 2019-3's shortest trail,
      2021-24 and 2023-4's critiques, 2022-8d). Related-fact items are
      the quotient they ask for (2022-7); a place where two decimals
      differ is their comparison (2018-14: a place-by-place comparison
      step was refused in LOG items 51 and 77); a term asked for its
      definition is the family whose items use the term (2023-36).

## Note 156's screen (2026-12-07)

`screen.py` reads every in-scope problem's kept worked solution and, for each unit, intersects what
its uses read back to the givens (note 156 §4). Transcribed numbers (item 4) can change which branch
of a method runs, so it also intersects over the items whose release shows their numbers and prints
every unit whose answer grows when the transcribed ones are left out. For the choice steps, three
grow (`cmp.decide_keep`, `dist.decide_from_candidate`, `rem.decide_drop`); none changes whether a
choice has a use on givens alone, and the answer recorded in note 156 is the one over all problems,
the smaller. Of the givens-only witnesses, `mix.decide_keep`'s one problem and 2 of
`ang.decide_inner`'s 11 show their numbers in the release; the rest read the givens at the same step
whatever the numbers. The screen takes each item's givens as `mapping.py` records them and does
not re-read the releases: an item whose statement supplies a result its family's method computes
would be a use this screen misses, and would show up only as a mapping error.
