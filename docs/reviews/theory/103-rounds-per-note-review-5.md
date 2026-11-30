# Theory review 5 of note 103: why a theory note takes so many review rounds (round 3, reader A)

**Verdict: fail (H1; H2 is minor).** Round 3 answers reviews 3 and 4. It
runs §2 and §3 at §1's rates, adds I1's later-cost term c, and states c*.
Every cell of the new table reproduces. But A1's decision now rests on one
input that M13 does not fix: the rate s at which fixing a side or
citation item makes a defect on the question.
- At §1's point values (s = 0.03 and 0.05), c* is 86 to 474 t_r, as §3
  says.
- c* falls steeply as s falls. At s = 0 to 0.02, c* is −17 to 87 t_r,
  inside M3's 1 to 42 t_r at t_p 30 and in places at t_p 3 and 10.
- s is measured as 0.03 ± 0.17 and 0.05 ± 0.17, and as 0 of 8 in note
  98's side-only rounds.

So the options are not separated over what the record allows, and the A4
second exit is not reached.

- **Reviewer:** thread "Review note 103 round 1 (reviewer A)", one of the
  two independent readers of round 3 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean", decision 2026-11-26 "Review findings are measured defects"
  (workflow-correction.md W1) and decision 2026-11-26 "A review answers
  its declared question".
- **Read:** reviews 3 (reader B, round 2) and 4 (mine, round 2), as the
  brief asks.
- **Not read:** the other reader's round 3 review. It was not on main when
  I took this number.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `f16c11b6` and `92-measurements/n103-two-kind.py` at the same commit.
  Also `m1.py`'s M3 list, note 92 §2.2, and `m13-computed.csv`.
- **Method:** I read the round 3 diff against `67a86571` in full. I reran
  `n103-two-kind.py`, and checked the c* formula by solving
  P₀/(t_p + T₀ + (1 − P₀)c) = P₁/(t_p + T₁ + (1 − P₁)c) for c. Then I wrote
  [`103-rounds-per-note-review-5-check.py`](103-rounds-per-note-review-5-check.py)
  (run from the repo root). It prints the least-squares split behind §1's
  rates with its standard errors, the defects made by side-only rounds,
  and c* as s varies, with §1's other rates held.

## Question

Do the note's claims follow from measurement M13 and the I3 model? That
covers the branching account against notes 98 and 101's review histories,
the model table, and whether option A1 is at least as good as A0 on I1.

## Verdict

Not accepted: H1 is on the question.

## Checked (holds)

- **Reviews 3 and 4 are answered.**
  - Review 3 C1: §2 and §3 now run at §1's rates. The one-class rates are
    kept as a labelled bound, and the rounds and the effect are restated.
  - Review 3 C2: M14 now plans 50 to 64 rounds per method.
  - Review 4 G1: c is in I1, and c* is stated for every row.
  - Review 4 G2: the script's rates are §1's.
  - Review 4 G3: "more than one" is now "about one".
- **The table reproduces.** `n103-two-kind.py` at `f16c11b6` prints every
  cell, including c*. The c* expression matches the closed form above.
- **M3's range for a theory defect.** The theory rows of `m1.py`'s M3
  list (88 reviews 7 to 11, and 82 to game review 15) were redone in 0.1
  to 0.7 h. The 5.3 h row is a trace review's, which is content. With
  note 92 §2.2's 1 to 7 minutes a round, c is about 1 to 42 t_r, as §3
  says.
- **§2's rounds.** 7.8 to 11.3 at notes 98 and 101's rates, and 4.5 to
  6.0 pooled.
- **A1 at §1's point values.** c* is 86 to 474 t_r, above M3's range.

## Findings on the question

**H1. A1's separation turns on s, the rate at which fixing a side or
citation item makes a defect. M13 does not fix s, and over the values the
record allows, c* falls into M3's range (§3, "At §1's measured rates c* is
86 to 474 t_r … so A1's I1 exceeds A0's at every point").**
- *Why s matters.* Under A0, side items keep the series going
  (e = 0.16 to 0.22 side children each). Each extra round re-reads the
  note and catches defects on the question. If those side fixes also
  make defects (s > 0), the re-reads partly pay for themselves, and A0
  gains little P. If they make none (s = 0), the extra rounds are pure
  re-reading, A0's P is higher, and that is what c rewards.
- *What the record says about s (check, parts 1 and 2):*
  - least squares, notes 98 and 101: 0.03 ± 0.17;
  - least squares, pooled: 0.05 ± 0.17;
  - side-only rounds: 0 defects from 8 items in note 98, and 1 from 11
    pooled.

  So s = 0 is inside every estimate. §1's "0.03 to 0.09" quotes the point
  values only.
- *c* against s* (check, part 3; §1's other rates held). The cells are
  t_p 30 at D₀, N₀ = (2, 1), (4, 1) and (2, 3):

  | s | pooled | notes 98+101 |
  |---|---|---|
  | 0 | −4, −3, 1 | −8, −17, −11 |
  | 0.01 | 6, −5, 32 | 21, 0, 20 |
  | 0.02 | 26, 10, 54 | 60, 36, 57 |
  | 0.03 | 55, 36, 104 | 113, 86, 118 |
  | 0.05 | 133, 99, 447 | 394, 239, 768 |

  - A negative c* means A0's I1 is already higher at c = 0.
  - At s = 0, c* at t_p 3 and 10 is also 3 to 28 t_r, inside M3's range.
  - The cut, where c* crosses M3's top of 42 t_r at t_p 30, lies at
    about s = 0.02 to 0.035. In the pooled (4, 1) cell, c* is still 36 at
    s = 0.03. The measured standard error is 0.17.
- *The bound's label.* §3 says note 98's one-class rates overstate "each
  of §1's rates". Their s is 0, below §1's 0.03 to 0.05. It is the low s,
  not the high a and b, that puts the bound's c* into M3's range.
- *So.* At M13's resolution, A0 against A1 is not separated on I1 over
  the domain the record allows. The unknown is s, with a cut near 0.02
  to 0.035 at t_p 30. By research-asks.md A4 and A5, that is either a
  measurement of s (M14's rounds, or the coming rounds under A0, record
  side fixes and their children too) or the A6 no-decision row (A0
  stands). It is not "decided by the derivation".

## Handed on

- **H2 (minor, side).** M14's "a few weeks of reviews at the current
  rate" is not derived from any figure in the note. The rule does not
  rest on it, so R1 trims it, or it is given from M13's rounds per day.
