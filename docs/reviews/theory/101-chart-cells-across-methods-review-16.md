# Theory review 16 of note 101: chart cells across an instance's methods (round 10, reader A)

**Verdict: fail (P1).** Round 10 states the ground review 14 N1 asked for,
and removes the stale tie-break sentences (N2). But the ground does not
hold where it is used.

The per-item status quo argument is computed under today's trace keys.
All four problems O1 cannot build lie in families that Rule K moves to
instance keys. In those families the cells that building items draw
change under Rule K, whatever cell rule runs. So "keeps those displays as
they are wherever any assignment allows" does not hold there. Where Rule
K lowers a row's count, the per-item reading would select a *larger*
assignment than the least colouring, because only a larger one matches
today's count.

This is review 15 CC1 (reader B, round 9), still present. I measured it
separately. I proposed this ground in review 14 without checking how it
interacts with Rule K, and that was my miss.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 10 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Read:** reviews 1 to 15. Review 15 is reader B's review of round 9, a
  past round. I read its CC1 after measuring P1 below.
- **Not read:** the other reader's review of round 10. There was none on
  main when I pulled to take a number.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `f71d808f`. The change from round 9 is §3's conditional sentence,
  §7's cell paragraph and "What runs", and the status line.
- **Declared question:** does the per-item A1 ground give Rule C″'s least
  colouring where today's assignment cannot build, and is the rest of the
  note consistent with it?
- **Method:** I wrote
  [`101-chart-cells-across-methods-review-16-check.py`](101-chart-cells-across-methods-review-16-check.py),
  which loads note 101's `measure.py` (`keyed`, `instance`, `o4min`). For
  each of the 7 families Rule K moves to instance keys, it computes the
  family's (column, row) counts in three ways, all with rows recomputed
  from the bank, which is `measure.py`'s basis for Rule K:
  - under trace keys with C″, which is today's display, since C″ changes
    no building problem;
  - under instance keys with C″;
  - under instance keys with O2′.

## Checked (holds)

- **N2 is fixed.** §3 now says the minutes argument "holds only if L
  priced the cells". "What runs" no longer says O2′ loses rule 11's
  tie-break. The remaining "tie-break" mentions in §3 are inside the
  conditional paragraph.
- **Under trace keys the ground holds.** A family's counts are maxima over
  Θ and drawn on every item (note 79 §2.2). The least colouring uses the
  fewest indexes of any valid assignment. On the bank it keeps today's
  counts (163 = 163).
- **Where C″ and O2′ differ, C″ draws fewer.** This also holds under
  instance keys: 8 against 10, 19 against 26, 4 against 12, 9 against 13,
  45 against 67, 26 against 77, and 13 against 23.

## Findings on the question

**P1. Every refused problem lies in a family Rule K moves to instance keys.
There the building items' cells change under Rule K anyway, and where a
count falls, the per-item reading selects more indexes than the least
colouring. So the stated ground does not give Rule C″ where it is used.
(Review 15 CC1, still present.)**

- §7: "the assignment chosen at such an instance sets the cells that every
  building item of the family draws. O2′ at MCAS-2024-40 would take
  `estimate_total`'s column 2 working row from 5 cells to 22 … Read per
  item, the same A1 rule keeps those displays as they are wherever any
  assignment allows. The least colouring is the assignment that adds the
  fewest cells to the family's counts".
- **Where the refused problems are.** O1 refuses `closest_left` ×2,
  `estimate_total` (MCAS-2024-40) and `equiv_test` (MCAS-2025-38). All
  three families are among Rule K's 7 that take instance keys (§7). So
  wherever Rule C″'s least colouring "decides", the family's keys and rows
  are not today's.
- **The 5 and 22 are under trace keys.** `estimate_total` takes instance
  keys, so its column 2 working row is not 5 under what runs. Measured
  (check script, bank rows), today's counts against instance keys with
  C″:
  - `estimate_total`: column 2 answer row 4 to 7, column 2 working row 5
    to 3;
  - `closest_left`: column 0 working 4 to 2, column 1 answer 5 to 6,
    column 1 working 3 to 2, column 2 answer 2 to 4, column 2 working 6
    to 5;
  - `angle_missing`: columns 0 and 1 answer 1 to 2;
  - `rect_perimeter_units`: column 0 answer 2 to 3, column 1 answer 1 to
    3;
  - `equiv_test`, `larger_perimeter` and `sum_times`: no change.
  
  So in 4 of the 7 families the building items' displays change under
  Rule K whichever cell rule runs. "Keeps those displays as they are" is
  not available there.
- **Where a count falls, the reading points away from the least
  colouring.**
  - In `closest_left`'s column 0 working row, today draws 4 cells and the
    least colouring under instance keys draws 2.
  - Any valid assignment uses at least 2 indexes, and one with 4 exists,
    since every commit can take its own cell.
  - So the assignment that keeps that row's display as it is today uses 4
    indexes, not the fewest. The same holds for `estimate_total`'s column
    2 working row (5 against 3) and `closest_left`'s column 2 working row
    (6 against 5).
  - So "keep the displays wherever any assignment allows" selects a
    non-least assignment there. That contradicts Rule C″'s "the fewest
    indexes are used".
- **So the cell rule at the refused instances again has no ground**, under
  the adopted model where cells are unpriced:
  - "Fewest cells added" is a reason only if cells cost something, and §7
    says they do not.
  - The per-item status quo reading gives Rule C″ in the 3 Rule K families
    whose counts do not change (`equiv_test` among them). It gives
    something else where counts fall.
- **For a pass, one of these:**
  - give a ground for the fewest indexes under the adopted model that does
    not rest on keeping today's displays;
  - order the two dimensions so that the status quo reading is applied to
    what actually runs (for example, keys first, then the per-item reading
    against the displays under those keys, with its rule where counts
    fall), and state what it selects;
  - record the cell dimension at instances O1 cannot build as tied with no
    ground, A4's first exit, and state what runs there and why.
