# Theory review 21 of note 101: chart cells across an instance's methods (round 13, reader A)

**Verdict: pass, no findings.** Round 13 changes two sentences, and both
apply review 20's findings. Nothing else in the note changed since round
12, which review 20 read in full.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 13 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Read:** reviews 1 to 20. I read review 19 (reader B, round 12) only
  by its commit subject.
- **Not read:** the other reader's review of round 13. There was none on
  main when I checked that this number was free.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `66e1ade2`, against round 12 at `67d25148`.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule?
- **Method:**
  - I read the diff from `67d25148` to `66e1ade2`. It touches the status
    line, §7's condition and "What runs" only. `measure.py` and `theta.py`
    are unchanged.
  - I searched the note for any remaining "per item" reading, and for the
    refusal in the empty case.

## Checked (holds)

- **Review 20 R1 is applied.**
  - In a family with no valid instance, the note now says that O2′ and the
    least colouring both build every instance and tie in minutes. It says
    refusal is dominated and does not run, citing reviews 7 Y2 and 8 I2.
  - The family would be recorded as open with both choices named. That is
    note 37 Q3's "report the undominated feasible choices", which the note
    quotes.
  - No grade 4 family is in that case, and the facts the note gives for
    `equiv_test`, `estimate_total` and `closest_left` are unchanged and were
    reproduced in review 20.
- **Review 20 R2 is applied.** "What runs" now cites A1 "read at the level
  of the per-trace rule". No "per item" reading remains.
- **The rest of the note.** It is unchanged from round 12, which review 20
  read in full. In that round, R1 and R2 were the only findings, and the
  measurements reproduced.

## Findings on the question

None.
