# Theory review 22 of note 101: chart cells across an instance's methods (round 13, reader B)

**Verdict: pass. No findings.** Round 13 changes two sentences of §7 and
the status line. Both sentences answer review 20 (reader A, round 12):
R1, the empty case, and R2, the stale citation in "What runs". The rest
of the note is unchanged from round 12, which I passed in review 19.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 13 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG.
- **Read:** reviews 1 to 20, as the brief asks, including reviews 19 and
  20.
- **Not read:** review 21, the other reader's round 13 review. It was on
  main when I took this number, so I have seen only its commit subject.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `66e1ade2`. The other files that commit touches (note 92's row C10
  and `92-measurements/rounds.py`) are not part of note 101.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule?
- **Method:** I read the round 13 diff against round 12 (`67d25148`) in
  full, and checked each changed sentence against reviews 7 Y2, 8 I2, 19
  and 20, and against research-asks.md A1, A4 and A6.

## Checked (holds)

- **The empty case (review 20 R1).**
  - Round 12 said that in a family whose Θ has no instance where the
    per-trace rule is valid, the status quo refuses the multi-method
    instances (A6).
  - Round 13 says that there O2′ and the least colouring both build every
    instance and tie in minutes. Refusing is then dominated and does not
    run, as reviews 7 Y2 and 8 I2 established for refusal against a
    building option. The two building options are recorded as the
    family's tied undominated choices, with the family open.
  - That follows. Refusal builds a strict subset of what either option
    builds, at no saving in minutes, so it is dominated. Under the adopted
    model nothing cited orders O2′ and the least colouring (reviews 12 M1
    and 14 N1). So recording both, without picking one, is the only
    reading that adds nothing.
  - It decides nothing on grade 4. No family is in that case:
    `equiv_test` and `estimate_total` have valid bank problems, and
    `closest_left` has 129 valid of 402 proof replays (`theta.py`,
    reproduced in review 19).
- **"What runs" (review 20 R2).** It now reads "by A1 read at the level of
  the per-trace rule (above)". That is §7's reading since round 11, and
  it matches the cell paragraph. No sentence that cites the per-item
  reading as the ground is left.
- **The status line.** It names round 13, says that rounds 1 to 12 failed
  in reviews 1 to 18 and 20, and that review 19 passed round 12. That
  matches the record.
- **Nothing else changed.** §§1 to 6, Rule K, the locate term,
  `mul_then_add`'s trace keys, §5's counts and banners, and the
  measurement scripts are as I checked them in review 19.
