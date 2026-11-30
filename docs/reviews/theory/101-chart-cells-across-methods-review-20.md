# Theory review 20 of note 101: chart cells across an instance's methods (round 12, reader A)

**Verdict: fail (R1 and R2, both minor).** Round 12 answers review 17 EE1
and my review 18 Q1. `theta.py` reproduces its count exactly: 402
`closest_left` replays, all with two methods, valid for the per-trace
rule at 129 and invalid at 273, under either keying. All 402 solve, so the
script's `except` drops none. So the ground has items to protect in every
grade 4 family where it is used, and §5's counts are now correct. Two
sentences remain wrong:
- the new general condition has the status quo run in a case where it is
  dominated;
- "What runs" still cites the per-item reading that round 11 replaced.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 12 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Read:** reviews 1 to 18. I have not opened review 17 (reader B's round
  11) beyond its commit subject. I restored it unchanged in `4a5db4f`.
- **Not read:** the other reader's review of round 12 (review 19). It was
  pushed while I pushed this one, so this one is review 20. I saw only its
  commit subject, after this review was written, and I have not opened
  the file.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `67d25148`, and
  [`101-measurements/theta.py`](../../theory/101-measurements/theta.py).
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule? That covers `closest_left` over Θ,
  the general condition, and §5's counts.
- **Method:**
  - I read the round 11 to round 12 diff and `theta.py`.
  - I ran `theta.py closest_left`.
  - I separately counted the replays that `cls.solve_all` fails on, to
    check the script's silent `except`.
  - I read `prove.py`'s replay loop (`representatives` with
    `CE.run_instance`).

## Checked (holds)

- **`closest_left` over Θ.** `theta.py` gives 402 instances, 402 of them
  with more than one method, 129 valid and 273 invalid, under trace keys
  and under instance keys. Its replays are `prove.representatives` over
  `PROOFS['closest_left']['cells']()`. Those are instances of Θ, so this
  shows that Θ has items the per-trace rule runs on. That is what review
  17 EE1 asked for.
  - The proof's replay loop also replays the bank problems and its own
    witnesses. `theta.py` takes only the representatives, but those are
    enough to show existence.
- **No instance is dropped silently.** All 402 representatives solve. The
  `except Exception: pass` in `theta.py` drops nothing here.
- **§5's counts (review 18 Q1).** Rows change in all 7 instance-keyed
  families (2, 2, 2, 1, 8, 15 and 4 occurrences). Counts change in 4,
  which §5 now names.
- **The condition's first half.** The ground needs an instance of Θ where
  the per-trace rule is valid. A single-method instance is always valid,
  so a family lacks one only if every instance has several methods and
  none is valid. `equiv_test` and `estimate_total` have valid bank
  problems, and `closest_left` has valid replays, so no grade 4 family is
  in that case.

## Findings on the question

**R1 (minor). In the general condition's empty case, the status quo it
runs is dominated.**

- §7: "In a family with none, nothing runs to be protected, so O2′ and the
  least colouring are both undominated. The status quo then refuses the
  family's multi-method instances (A6), and the family would be recorded
  as open."
- §7, "What runs", says "O1 is infeasible for four problems and dominated
  by C″". That dominance holds at any instance O1 refuses. There, both O2′
  and the least colouring build the instance and tie in minutes, and
  refusal builds nothing.
- So in the empty case, refusal is dominated by both undominated options.
  Running it is the result reviews 7 Y2 and 8 I2 found against round 4:
  note 37 Q3, as the note quotes it, reports "the undominated feasible
  choices", and A6's map to the status quo does not apply to a dominated
  status quo.
- No grade 4 family is in this case, but the sentence is stated as a rule.
- **For a pass:** in the empty case, record O2′ and the least colouring
  as tied undominated choices. Say what runs (one of them, with its
  ground) or that the family stays open. Do not run the refusal.

**R2 (minor). "What runs" still cites the per-item reading that round 11
replaced.**

- "O2′ ties with C″ in minutes and does not run, by A1 read per item
  (above)."
- The paragraph above now reads A1 "at the level of that rule" (review 15
  CC1). It says that in the 7 instance-keyed families "no item's display
  is kept as it is".
- **For a pass:** cite the rule-level reading there.
