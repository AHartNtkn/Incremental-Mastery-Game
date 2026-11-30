# Theory review 18 of note 101: chart cells across an instance's methods (round 11, reader A)

**Verdict: fail (Q1 only, minor).** Round 11's ground for Rule C″ now
holds. It reads A1 at the level of the per-trace rule, and measures the
reference under each family's keys, so the comparison is made against
what would run under the keys Rule K selects. The least colouring is then
the assignment that adds the fewest cells to what the valid problems draw.
That fixes my review 16 P1 and review 15 CC1. Its numbers reproduce. One
factual sentence in §5 is wrong for 3 of the 7 families.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 11 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Read:** reviews 1 to 16. My review 16 read round 10. It was committed
  before round 11 landed and pushed just after, and round 11 supersedes
  it.
- **Not read:** the other reader's review of round 11 (review 17). It
  landed just before I wrote this one. My first commit of this review
  (`1016de0`) took number 17 and overwrote it. The next commit restores
  reader B's file unchanged and moves this one to 18. I have seen only
  its commit subject, and I did not open the file.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `c317eb6c`, with `measure.py`'s round 11 section.
- **Declared question:** does A1, applied to the per-trace rule, give Rule
  C″'s least colouring where that rule cannot run, and does `measure.py`
  show it under each family's keys?
- **Method:**
  - I read the round 10 to round 11 diff and §§4, 5 and 7.
  - I ran `measure.py` at `c317eb6c`.
  - I reran my review 16 check script. For the 7 instance-keyed families
    I also counted the occurrences whose row changes between trace and
    instance keys, with bank rows.

## Checked (holds)

- **`measure.py`'s round 11 section reproduces §7.**
  - Under instance keys, the per-trace rule is invalid only at the four
    refused problems: `closest_left` ×2, MCAS-2025-38 and MCAS-2024-40.
  - The least colouring adds 0 cells in `angle_missing`,
    `larger_perimeter`, `rect_perimeter_units` and `sum_times`, 10 in
    `equiv_test`, and 18 in `estimate_total`. In `closest_left`, no bank
    problem is valid. That family adds 45, against an empty reference.
- **The ground holds against review 16 P1.**
  - The reference is now the per-trace rule's counts under the same keys,
    taken over the problems where that rule is valid.
  - An invalid instance's assignment can only raise a family count (a
    maximum) above that reference, never lower it.
  - So "as close to what runs as any assignment allows" is "fewest cells
    added". The least colouring attains that, because each instance's
    count is least.
  - Where a count fell under Rule K in round 10's comparison (for example
    `closest_left` column 0 working, 4 to 2), the fall comes from the
    keys, which Rule K chose on copies. Under those keys, the reference
    and the options are compared like for like.
- **The two dimensions are separable.** Under the adopted model, Rule K
  prices only copies, which do not depend on the cell rule. So choosing
  keys first and cells against the per-trace rule under those keys is not
  circular.
- **A1 per dimension.** O1 is per-trace cells with trace keys. Keys are
  decided on their own dimension (Rule K: trace keys dominated in 7
  families). On cells, the per-trace rule is the status quo, and the
  undetermined comparison maps to it (A6).

## Findings on the question

**Q1 (minor). §5 says "the 7 instance-keyed families change rows and
counts". On the bank, counts do not change in 3 of them.**

- §5: "On the bank, trace-keyed families keep their counts; the 7
  instance-keyed families change rows and counts."
- **Measured** (review 16's check script, bank rows, today's trace keys
  with C″ against instance keys with C″):
  - Every (column, row) count is the same in `equiv_test`,
    `larger_perimeter` and `sum_times`.
  - Counts change in `angle_missing`, `closest_left`, `estimate_total`
    and `rect_perimeter_units`.
  - Rows change in all 7: 2, 2, 2, 1, 8, 15 and 4 occurrences
    respectively.
- **For a pass:** say that rows change in all 7 and counts in 4
  (`angle_missing`, `closest_left`, `estimate_total`,
  `rect_perimeter_units`), or drop "and counts".
