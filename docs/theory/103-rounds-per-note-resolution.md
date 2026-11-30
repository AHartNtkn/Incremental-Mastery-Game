# 103. Why a theory note takes so many review rounds (note 92 C10)

**Status:** research (Claude, 2026-11-30). The cause is measured: findings breed findings through fixes. The rule for findings on side claims is decided by derivation, so no ask is sent. Pending paired review. Governs: how an author answers review findings on a theory note; docs/workflow-correction.md W5.

2026-11-30. Claude's research. Procedure only. From Anthony's question
of 2026-11-30 13:30 UTC: "Why so many rounds? I would not expect that
many to be needed generally. The suggest each individual round is likely
very inefficient."

## 1. The measurement (M13)

`python3 docs/theory/92-measurements/m13.py` at 47be15c5 covers 70
paired reviews and 118 findings on notes 97 to 101, the notes reviewed
since two readers became the rule (judgments in `m13-findings.csv`).

- **Few defects at the start.** Defects present at round 1, estimated
  from both readers by Chapman: note 98 has 2, note 101 has 2, note 99
  has 4, note 100 has 7 to 9.
- **Almost every later finding was made by a fix.** Note 98 had 30 of 33
  distinct findings made by a fix. Note 101 had 20 of 23.
- **The rate g of new findings per item fixed is near one:** 0.91 in
  note 98, 0.87 in note 101, 0.79 pooled. That splits into 0.38 per item
  fixed for defects on the question, and the rest for side claims and
  citation or label slips.
- **No finding was off-question or a non-defect under W1.** The load
  besides defects is 31 side claims the rule does not rest on, and 18
  citation, label or stale-text slips.
- **Fixes are large and fast.** The median fix diff is 56 lines, and
  the author resubmits a median 1.5 minutes after a failure.

## 2. Why that makes many rounds (A4)

Treat each fixed item as making a new finding with probability g. The
findings then form a branching process. A note that starts with X₀
findable items yields about X₀ / (1 − g) distinct findings over its
whole review:
- note 98: 3 / (1 − 0.91) ≈ 33, and 33 were found;
- note 101: 3 / (1 − 0.87) ≈ 23, and 23 were found.

The number of rounds grows with that total, and it explodes as g nears
1. So the rounds are not long because the drafts were bad (X₀ is 2 to
9), nor because reviewers are noisy (λ of non-defects is 0). They are
long because each answer to a finding writes new text, and the next
pair finds something in that text. The I3 model with these inputs
(`92-measurements/rounds.py`, run() at d = 0.6 per reader, from the
pairs' overlap (d)) gives:

| X₀ | g = 0.79 (now) | 0.60 | 0.38 | 0.20 |
|---|---|---|---|---|
| 3 | 7.0 rounds | 4.5 | 3.2 | 2.7 |
| 5 | 9.5 rounds | 5.6 | 3.9 | 3.1 |

This understates the observed 13 to 19 rounds, because it uses the
pooled g. Notes 98 and 101 ran at 0.87 to 0.91, where the series is
close to never ending.

## 3. The options and the derivation

The decision is how an author answers a finding. The options:
- **A0 (status quo).** The author writes whatever fix they judge best
  and resubmits.
- **A1.** A finding on a side claim (a claim the note's rule does not
  rest on) is answered by deleting or trimming that claim. A citation,
  label or stale-text finding is corrected in place. A fix to a defect
  on the question changes only what the defect needs, and adds no claim
  the finding does not require.

**A1 is at least as good as A0 on both terms of I1, and better whenever
side claims occur.**
- *Deleting a side claim cannot add text.* It removes the finding, and
  the next pair has nothing new to read there. So that fix contributes
  about nothing to g, where an added justification contributes its own
  claims and citations.
- *It cannot make the rule wrong.* By definition, the rule does not rest
  on a side claim.
- *Correcting a label in place adds no claim.*
- *A defect fix limited to what the finding requires adds only the
  claims it needs.*

A1 removes the side-claim and citation part of g (0.79 − 0.38 = 0.41
pooled), or most of it. That brings g toward the defect part, 0.38.
Then a note yields about X₀ / 0.62 ≈ 1.6 X₀ findings instead of about
5 X₀ (pooled) or 11 X₀ (note 98), and the model gives 3 to 4 rounds.
Correctness rises with it (P correct 0.55 → 0.82 at X₀ = 3). The
derivation separates the options, so no ask is sent (A4, second exit).

**What is not decided here.**
- Whether a defect fix can be made with g below 0.38 (for example by
  rederiving the step rather than patching it) is note 94 C9's open
  question. Its record is exhausted.
- Whether resubmitting more slowly lowers g is not measured. M13 shows
  only that resubmits are fast (1.5 minutes). The rounds after A1 would
  measure it.

## 4. Rule

**R1.** A finding on a side claim is answered by deleting or trimming
the claim. Add support to it only if the rule rests on it, and then it
was not a side claim.

**R2.** A citation, label or stale-text finding is corrected in place,
with no new claim.

**R3.** A fix to a defect on the declared question adds only what that
defect needs. The fix's diff is the place the next pair reads first.

**R4 (measurement).** `m13.py`, rerun on the notes reviewed after R1 to
R3, gives g. R1 to R3 are reopened if g does not fall below its current
0.79.

## 5. Residual

- The side-claim and citation classes are one judge's (W9).
- The branching estimate is a mean-field one. Two notes match it, and
  note 100 (X₀ 7 to 9, two rounds then parked) is too short to test it.
