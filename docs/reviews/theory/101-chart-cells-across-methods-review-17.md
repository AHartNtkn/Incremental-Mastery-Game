# Theory review 17 of note 101: chart cells across an instance's methods (round 11, reader B)

**Verdict: fail (EE1).** Round 11 reads A1's status quo at the level of
the rule that runs now, "each product's rank in its (column, row) within
its own trace". That answers review 15 CC1, and it answers what my
stopped round 10 review had found: under the new keys, no display is
kept, so the baseline must be the rule. The ground for the least
colouring where the rule is invalid is that it adds the fewest cells to
the counts that the valid instances draw. That holds wherever a family
has a valid instance. It is empty in a family where the per-trace rule is
valid at no instance of Θ. The bank's only such family is `closest_left`.
The note asserts that Θ supplies items there to protect, but does not
show it.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 11 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG.
- **Read:** reviews 1 to 15, as the brief asks.
- **Not read:** review 16, reader A's round 10 review. I have seen only
  its commit subject, when I took this number.
- **Not read:** the other reader's round 11 review. None was on main.
- **Not pushed:** my round 10 review, stopped when round 11 superseded
  round 10. It found that the round 10 ground was measured against
  today's counts while Rule K changes them. Round 11's rule-level reading
  answers it.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  and `measure.py`, both at `c317eb6c`.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule?
- **Method:**
  - I read the round 11 diff against round 10, and `measure.py`'s round 11
    section.
  - I ran `measure.py`.
  - I listed the methods of `closest_left`'s bank problems.

## Checked (holds)

- **`measure.py`'s round 11 section reproduces §7.**
  - Under each family's Rule K keys, the per-trace rule is invalid only
    at the four problems.
  - Where the rule is invalid, the least colouring adds these cells to
    the counts the valid problems draw: 0 in `angle_missing`,
    `larger_perimeter`, `rect_perimeter_units` and `sum_times`, 10 in
    `equiv_test`, and 18 in `estimate_total`.
  - It adds 45 in `closest_left`, where no problem is valid.
- **The rule-level reading.** A1's status quo is "the option that runs
  now". What runs now is the per-trace rule, and Rule K changes keys on
  a separate, decided ground (copies). So the per-trace rule under each
  family's keys is the status quo for the cell dimension. Where it is
  valid it is a least colouring, as shown in round 9.
- **The least colouring adds the fewest cells.** Counts are maxima over
  Θ, so an invalid instance can only add cells to the valid instances'
  counts, never remove them. Each (column, row) is coloured separately,
  and the least colouring takes each one's least count. So in every
  (column, row) it adds no more than any other valid assignment, and
  O2′'s distinct count is never smaller. Taking "closest to what runs" as
  "fewest cells added to the drawn counts" is the natural reading when
  counts can only grow.
- **Consistency.** §5 now says "the 7 instance-keyed families", and the
  status line and "What runs" agree with §7.

## Findings

**EE1. In a family where the per-trace rule is valid at no instance, the
ground for the least colouring is empty. `closest_left` is that family on
the bank, and the note's claim that Θ supplies running items there is
not shown.**

- §7: "In `closest_left` both bank problems are refused, so the bank has
  no running item there. The rule ranges over Θ, whose other instances
  are the items it protects, and the bank is only a proxy for Θ."
- **The ground needs a valid instance.** "The assignment chosen there sets
  the cells drawn by every item where the per-trace rule does run …
  those items gain the fewest cells." If no instance of the family's Θ
  has a valid per-trace assignment, no item runs the status quo rule.
  Then nothing is protected. O2′ and the least colouring are both
  undominated, and A6's status quo is refusal, as in review 15 CC1.
- **On the bank, `closest_left` has no valid instance.** Both of its
  problems are invalid under trace keys and under instance keys
  (`measure.py`, round 11). Both have the same two stored methods:
  "taught" and "taught: the known parts by add the known parts first".
  - The invalidity is a commit the two methods share, which gets two
    cells per trace. That comes from the methods' step structure, not
    from the values.
  - So Θ instances with the same two methods may all be invalid, and the
    bank gives no instance that is not.
  - Whether certify's Θ has a valid `closest_left` instance (one with
    one method, or with a structure where the sharing does not split) is
    not measured. "The bank is only a proxy" does not show that one
    exists.
- **What this decides.** Under the least colouring `closest_left` draws
  45 cells (bank rows, instance keys) against O2′'s 67 (from my round 10
  check, under the same keys and rows). Which runs is the open choice.
- **For a pass, any of:**
  - Show from certify's Θ, or from the family's declared methods, that
    `closest_left` has instances where the per-trace rule is valid.
  - State what decides in a family with no valid instance, from a
    governing text. Or record the cell assignment there as undetermined
    and say what runs. Rule C″'s lexicographic least would then be a
    canonical choice with nothing behind it.
  - State the condition generally: the least colouring is grounded in
    a family exactly when its Θ has an instance where the per-trace rule
    is valid.
