# Theory review 19 of note 101: chart cells across an instance's methods (round 12, reader B)

**Verdict: pass. No findings.** Round 12 answers my review 17's EE1.
`closest_left`'s Θ has instances where the per-trace rule is valid, which
`theta.py` measures over the proof's replays. The note now states the
general condition under which the least colouring is grounded, and the
case where it is not. §5's counts are corrected, and I reproduced them.
I found no claim in the changed text that its inputs do not give.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 12 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG.
- **Read:** reviews 1 to 18, as the brief asks. I read reviews 16 and 18
  (reader A, rounds 10 and 11) now.
- **Not read:** the other reader's round 12 review. None was on main when
  I took this number.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md),
  [`101-measurements/theta.py`](../../theory/101-measurements/theta.py)
  and `measure.py`, at `67d25148`.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule?
- **Method:**
  - I read the round 12 diff against round 11 in full, and all of
    `theta.py`.
  - I ran `theta.py closest_left`.
  - `theta.py` drops any instance whose solve raises an exception. So I
    checked separately, with `prove.PROOFS['closest_left']['cells']()`
    and `prove.representatives`, how many replays there are, how many
    fail to solve, and how many methods each has.
  - I recomputed §5's row changes per family with `measure.py`'s
    `keyed`, using rows by `Tally`'s rule over the bank under each
    keying.

## Checked (holds)

- **`closest_left` over Θ.**
  - `theta.py` gives 402 instances, all with more than one method. The
    per-trace rule is valid at 129 and invalid at 273, under trace keys
    and under instance keys alike.
  - My separate check gives 402 replays, all distinct, 0 failing to
    solve, and each with exactly two methods. So the silent `except`
    drops nothing here.
  - The replays are `prove.representatives` draws from the proof's
    cells, so they are instances of the family's Θ. The family therefore
    has items that run the per-trace rule, and the least colouring at the
    273 invalid instances adds the fewest cells to what those items draw.
    That is the ground of §7 (reviews 14 N1, 15 CC1, 17 EE1).
- **The condition.**
  - The least colouring is grounded exactly where the family's Θ has an
    instance at which the per-trace rule is valid.
  - In a family with no such instance, O2′ and the least colouring are
    both undominated. The status quo (A6) then refuses, and the family
    is recorded as open. This is the general statement review 17 asked
    for.
  - It is consistent, since a one-method instance is always valid. A
    family with no valid instance holds only multi-method instances.
  - No grade 4 family is in that case. `equiv_test` and `estimate_total`
    have valid bank problems (`measure.py`, round 11), and `closest_left`
    has valid replays (above).
- **§5's counts.** Rows change at 2, 2, 2, 1, 8, 15 and 4 occurrences, in
  this order: `angle_missing`, `equiv_test`, `larger_perimeter`,
  `sum_times`, `closest_left`, `estimate_total`, `rect_perimeter_units`.
  Counts change in `angle_missing`, `closest_left`, `estimate_total` and
  `rect_perimeter_units`, which matches my round 10 check.
- **The rest of §7 as passed in earlier rounds.**
  - The locate term is settled by the adopted notes 80 and 81.
  - Rule K is per play on copies, in 7 families.
  - `mul_then_add` keeps trace keys.
  - A1 is read at the level of the per-trace rule.
  - The least colouring adds the fewest cells per (column, row).

  The round 12 diff changes none of these.

## Note (not a finding)

- §5 lists the row-change counts without naming the families. Their order
  is §7's order of the 7 instance-keyed families. Naming them beside the
  numbers would make the line readable on its own.
