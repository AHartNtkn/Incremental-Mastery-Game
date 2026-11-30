# Theory review 2 of note 103: why a theory note takes so many review rounds (round 1, reader A)

**Verdict: fail (F1, F2, F3; F4 is minor).** §1's numbers reproduce from
M13, and so does the model table of §2. But the branching estimate's
"match" on notes 98 and 101 is an algebraic identity, not a test. The
residual g that §3 assigns to A1 (0.38) is the wrong quantity: it counts
findings by the class of the finding a fix made, while R1 and R2 act on the
class of the finding a fix answered. On M13's own judgments, fixes of
defects make most of the side and citation findings. So R1 and R2 move the
growth rate little, and the rest of the claimed fall rests on R3, whose
effect the record does not measure and which falls under note 94's C9, left
not separated for theory. The model's "3 to 4 rounds" and "P correct 0.82"
for A1 therefore do not follow, and neither does the A4 second exit.

- **Reviewer:** thread "Review note 103 round 1 (reviewer A)", one of the
  two independent readers of round 1 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean", decision 2026-11-26 "Review findings are measured defects"
  (workflow-correction.md W1) and decision 2026-11-26 "A review answers
  its declared question" (its four sections).
- **Not read:** review 1, the other reader's review of this round. It
  was on main when I took this number, so I have seen only its file name
  and the start of its commit subject.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `836610dd`, with `92-measurements/m13.py`, `m13-findings.csv`,
  `m13-computed.csv` and `rounds.py` at the same commit (unchanged since
  `47be15c5`), note 92 §§2.1 and 2.3 (I1, I3) and row C10, note 94 §1
  (C9), and the review files of notes 98 and 101.
- **Method:**
  - I ran `m13.py` at `836610dd` (full history) and checked every number
    of §1 against its output.
  - I reran `rounds.py`'s `run()` for the table of §2 and at each note's
    own g.
  - I wrote
    [`103-rounds-per-note-review-2-measure.py`](103-rounds-per-note-review-2-measure.py)
    (run from the repo root). From `m13-computed.csv`, it groups findings
    into distinct ones as `m13.py` does (pairs and repeats), recomputes
    X₀, g and X₀/(1 − g), and splits each fix's new findings by the class
    of the items that round's fix answered.

## Question

Do the note's claims follow from measurement M13 and the I3 model? That
covers the branching estimate X₀/(1 − g) against the review histories of
notes 98 and 101, the model table, and whether A1 is at least as good as
A0 on both terms of I1.

## Verdict

Not accepted: F1, F2 and F3 below are on the question.

## Checked (holds)

- **§1 reproduces.** `m13.py` at `836610dd`: 70 reviews, 118 findings
  (69 defect, 31 side, 18 citation; no off or nondefect). Chapman D₀ is 2
  (98), 2 (101), 4 (99) and 9 with 7 found (100). Fix-made of distinct is
  30 of 33 (98) and 20 of 23 (101). g is 0.91 and 0.87, pooled 57/72 =
  0.79, of which defects 27/72 = 0.38. The fix diff median is 56 lines and
  the resubmit median 1.5 minutes.
- **The model table reproduces.** `run(d=0.6, lam=0, iota=g, D0=X₀)` gives
  7.0, 4.5, 3.2 and 2.7 rounds at X₀ = 3, and 9.5, 5.6, 3.9 and 3.1 at
  X₀ = 5, with P correct 0.55 at g = 0.79 and 0.82 at g = 0.38 (X₀ = 3).
- **d = 0.6** matches the pairs' overlap. Both readers report 24 of 55
  distinct findings on notes 98 and 101, and d/(2 − d) = 0.44 gives
  d ≈ 0.61.
- **"This understates the observed rounds because it uses the pooled g."**
  At each note's own g the model gives 12.6 rounds (98, g 0.91) and 9.8
  (101, g 0.87), against 18 and 12 reviewed rounds. In the same model,
  26% and 35% of runs last at least that long (the script, part 4). So the
  record is inside the model's spread, and the sentence holds.
- **The direction of R1 and R2.** In I3 the expected number of rounds and
  defects accepted both rise with ι. An answer that adds no text makes no
  new finding. So R1 and R2 cannot do worse than A0 on either term, as
  long as the claim deleted is really one the rule does not rest on.

## Findings on the question

**F1. The branching estimate's agreement with notes 98 and 101 holds by
algebra, so it does not test the model (§2, §5).**
- g is computed as fix-made findings over items fixed. X₀ is the distinct
  findings that were not fix-made. In both notes every distinct finding
  was answered, so items fixed equals the distinct total N: 33 in 98 and
  23 in 101 (the script, part 1).
- Then X₀/(1 − g) = (N − F)/(1 − F/N) = N exactly, for any record. The
  script prints 33.00 and 23.00.
- So "33 were found" and "23 were found" in §2, and "Two notes match it"
  in §5, are not evidence for the mean-field branching model. The testable
  part is the comparison of rounds, which "Checked" above finds inside the
  model's spread.
- Needed: drop the match as support, or replace it with a comparison the
  inputs do not fix, such as the rounds or the per-round counts.

**F2. The g that §3 assigns to A1 counts children by their own class,
while R1 and R2 act on the class of the parent (§3, "A1 removes the
side-claim and citation part of g").**
- The 0.41 that §3 removes is the side and citation findings made by any
  fix. R1 and R2 change only fixes whose item was a side claim or a
  citation slip. They remove the children of those items, of every class.
  They do not remove side or citation findings made by fixing a defect.
- On M13's judgments, fixes of defects make most side and citation
  findings (the script, part 2; children are attributed to the round
  whose fix made them):
  - Notes 98 and 101: rounds that answered only defects fixed 8 items and
    made 15 findings, 8 of them side or citation. Rounds that answered
    only side or citation items fixed 9 items and made 7.
  - A least-squares split over all rounds of 98 and 101 gives, per defect
    item fixed, 0.78 defect and 0.64 side or citation children. Per side
    or citation item fixed, it gives 0.03 and 0.16. Pooled over 97, 98,
    100 and 101, the rates are 0.53 and 0.42 per defect item, and 0.05
    and 0.22 per side or citation item.
- With side and citation items made sterile (R1, R2), the growth rate of
  this two-type process moves from 0.81 to 0.78 on 98 and 101, and from
  0.59 to 0.53 pooled. That is small, not "0.79 → 0.38".
- Even if R3 also removed every side and citation child of a defect fix,
  the surviving process is defects made per defect fixed: 0.53 pooled,
  0.78 on 98 and 101. 0.38 is defects made per item of any class, and
  under A1 the side and citation items no longer reproduce, so they do
  not dilute it.
- In `rounds.py` at d = 0.6 and X₀ = 3, ι = 0.53 gives 4.0 rounds and
  P correct 0.76, and ι = 0.78 gives 6.8 rounds and P correct 0.57. That is
  against §3's 3 to 4 rounds and 0.82, and against A0's 7.0 and 0.55. So
  "the model gives 3 to 4 rounds", "1.6 X₀ findings" and "P correct
  0.55 → 0.82" do not follow from M13 and I3.
- The attribution is by round, so items in mixed rounds share their
  round's children. The pure rounds above do not depend on it.

**F3. "A1 is at least as good as A0 on both terms of I1" is not shown for
R3, and R3 carries most of the effect claimed (§3, R3).**
- By F2, almost all of the claimed fall in g must come from R3: a defect
  fix that "adds only what that defect needs".
- §3 supports R3 only by its definition ("adds only the claims it
  needs"). It gives no derivation or measurement that such a fix makes
  fewer findings than A0's fix, or that it does not leave the defect
  partly unfixed.
- How a fix is made is note 92's decision C9. Note 94 §1 found theory
  "not separated after M7b and M9 exhausted the record, so F0 (the status
  quo) stands". Note 103 §3 itself lists "whether a defect fix can be made
  with g below 0.38" as C9's open question.
- R3 changes F0 for theory without addressing note 94's no-decision. So
  the dominance claim, and the A4 second exit that rests on it, do not
  follow for R3. R1 and R2 alone may still be decided by dominance
  ("Checked"), at the small effect F2 measures.

## Handed on

- **F4 (minor, citation).** Two symbols mean two things:
  - §2's "X₀ is 2 to 9" quotes §1's Chapman count of defects, while the
    estimate uses X₀ = 3, the distinct findings of all classes not made by
    a fix.
  - §2's "λ of non-defects is 0" uses λ for off and nondefect findings
    only. `m13.py` prints λ = 0.70 for the same series, because it counts
    side and citation findings.
  
  A reader checking the note against `m13.py`'s output meets both.
- **Residual (W9), not a finding.** "It cannot make the rule wrong. By
  definition, the rule does not rest on a side claim" holds only when the
  author classes the claim the way M13's single judge would. M13's
  classes are one judge's (§5). The record has no case where a claim
  judged side was one the rule rested on, so I show no defect here.
