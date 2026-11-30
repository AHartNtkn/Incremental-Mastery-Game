# Theory review 2 of note 96, with note 94 §1's pooled result

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 96 and note 94 §1's "M7b and the pooled theory result" at 6b94bd8c; `m7.py`/`m9.py --sets m7,m7b`, `c2-parallel.py`, `n94-c9.py --i1`
**Declared question:** are review 1's findings resolved, and do the pooled claims of both sections follow from their inputs?
**Verdict:** fail (note 96); note 94 §1 holds

## F1. The fix deleted half of note 96's construction

Commit 6b94bd8c replaced the text from the end of §1's sampling option to
the start of the reviewers table, not just the inputs. Compared with
e43e9a41, it removed all of the following, and nothing replaced them:

- §1's second option, "Reviewers per round", with its status quo r = 1
  and the round rule. The note now decides between r = 1 to 4 without
  ever stating them as options.
- §2 "Inputs (A2)" in full. The objective I1, the model I3, the
  λ, ι, t_f, d·E[D₀] row and the t_p range no longer appear anywhere in
  the note, and neither does content's d.
- The "## 3. Derivation (A4)" heading. The note now jumps from §1 to §4.
- The "Sampling is separated against" derivation. The status line and R1
  ("No sampling") still say that sampling is separated against, but the
  note no longer contains the argument for it.

The new "Which d" paragraph sits inside §1's option list as a bullet.
`grep '^#'` on the note shows sections 1, 4 and 5 only. Under
research-asks.md, the A2 and A4 parts are the note's record of what was
decided and why. Without them R1 rests on nothing in the note.

**To pass:** restore §1's reviewers option, §2 (with the pooled d), and
§3 with the sampling derivation. Put "Which d" and the reviewers table
under §3.

## What is resolved

- **Review 1 F2 (which row).** The note now states the other-window
  choice and why it can only lower d, and it uses the counted row as the
  upper bound. Pooled `m9.py --sets m7,m7b`, no prior exposure, gives:
  - R1, matches left out: 0.321 [0.199, 0.463];
  - R1, matches counted: 0.345 [0.222, 0.486];
  - R*, matches counted: 0.368 [0.244, 0.507].
  So [0.20, 0.50] is the union of these rows, rounded.
- **The table reproduces.** I reran `c2-parallel.py 0.22 0.35 0.56`.
  Every new row matches the note.
- **r = 1 is separated against.** I compared r = 1 and r = 2 with
  N = 40000, printing two decimals (×10⁻⁴):

  | d | t_p = 3, r = 1 / r = 2 | t_p = 10 | t_p = 30 |
  |---|---|---|---|
  | 0.486 | 80.7 / 87.5 | 61.2 / 78.0 | 36.2 / 59.4 |
  | 0.500 | 90.3 / 92.1 | 68.3 / 82.0 | 40.2 / 62.4 |
  | 0.507 (seed 1) | 94.7 / 94.3 | 71.5 / 83.9 | 42.0 / 63.8 |
  | 0.507 (seed 2) | 93.8 / 94.1 | 70.8 / 83.7 | 41.7 / 63.7 |

  r = 2 wins throughout R1's interval. The only point where it fails to
  win is the top of R*'s counted row, 0.507, at t_p = 3, and there the two
  tie within noise. That is a tie at one end point, like the tie at the
  bottom that review 1 accepted. It is not a crossing. The note should
  say which of R1 and R* it uses, because "[0.20, 0.50]" silently rounds
  R*'s 0.507 down.
- **Review 1 F1 (r = 2 against r = 3).** The note now says this comparison
  is not separated, and M10 measures the unknown. That is an A2 exit,
  since d is this project's own quantity. Two reviewers is still
  proposed. The reason R2 gives, "every option scores near zero" where
  r = 3 wins, is not one of A4's exits, and at d = 0.20, t_p = 30 r = 3 is
  27% above r = 2 (review 1). A derivation that holds is this one:
  - A6 maps "not determined" to the status quo, and here the status quo,
    r = 1, is separated against.
  - r = 2 is the only option that beats r = 1 across the whole interval.
    r = 3 does not: at d = 0.48, t_p = 3, r = 3 scores 40 and r = 1 scores
    77.
  - So r = 2 is the only change from the status quo that the separation
    supports.

  I suggest the note use that reason. It does not count toward the verdict.

## Smaller points (not counted)

- §5 still says "d rests on 40 windows". The pooled d rests on 52.
- Note 92's M9 row still gives theory d 0.26 [0.10, 0.48]. That is right
  as a record of the measurement at dd592143, but it is now the value C2
  does not use. A pointer to the pooled result would avoid misreading it.

## Note 94 §1: the pooled theory result holds

- **The pooled inputs reproduce.** `m7.py --sets m7,m7b`, without prior
  exposure, gives:
  - d_f 17/76 = 0.224 [0.136, 0.334];
  - λ_d 0.25 to 0.35;
  - t_d/t_r median 0.183, IQR [0.083, 0.220] (0.141 with all windows).
  - d is 0.35 [0.22, 0.50], as in note 96.
- **The C9 grid.** I ran `n94-c9.py --i1` at both (λ_d, t_d/t_r) points,
  for d = 0.20, 0.35, 0.50 and 0.56 and t_p = 3 and 30:
  - F0 wins at d_f = 0.14 everywhere.
  - F3 wins at d_f = 0.33 everywhere.
  - So d_f's interval straddles the cut, and C9 is not separated.
  - Mapping that to F0 by A6 is correct.
  - The record has no more windows, so closing it as no-decision follows.
- **One wording slip.** The note says that at d_f = 0.22, F3 wins at the
  corner only for d of 0.35 or less. At d = 0.50, t_p = 30, F3 also wins
  at the corner (0.0042 against F0 0.0040). That does not
  change the result.
