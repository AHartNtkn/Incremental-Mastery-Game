# Theory review 6 of note 107: review overhead and materiality (round 3, reader B)

**Verdict: pass. I have no findings, either on the question or as side
items.** Round 3 fixes the two side items from round 2, and the fixes
introduce no new defect.

- **Reviewer:** reader B of round 3 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)", decision
  2026-11-26 "Review findings are measured defects" (W1, note 87 R1), and
  decision 2026-11-26 "A review answers its declared question".
- **Read:** reviews 3 (reader A) and 4 (mine) of round 2. I also read the
  round 3 diff `271af5d4`, which touches the note, `m16.py` and the index
  row.
- **Not read:** reader A's round 3 review.
- **Reviewed:** [note 107](../../theory/107-review-overhead-and-materiality-resolution.md)
  at `271af5d4`.
- **Declared question:** are the round 2 side items resolved, and did the
  fixes introduce a new defect?

## Checked (holds)

- **S1 (reviews 3 and 4): resolved.** `reviews_per_note()` now reads
  `git ls-tree --name-only <rev> docs/reviews/theory/`, and `last()` runs
  `git log <rev> -1`. Run at HEAD after `271af5d4`,
  `python3 docs/theory/92-measurements/m16.py 595b6a6c` prints every
  figure in §1:
  - 291 of 402 commits and 9 since 2026-11-29;
  - 469 and 70 of 1,102 since 2026-11-23;
  - the review files per note, with notes 104 and 105 at 8 each and no
    row for note 107;
  - the 2026-11-26 dates for `dag.py`, `durations.py` and the three tool
    reviews.

  The docstring now says that every figure is read at rev.
- **S2 (review 3): resolved.** §2 now gives the seed range of the cut as
  2.4 to 3.2 t_r. My runs for round 1 give these per-seed maxima of c* at
  t_p 3:

  | Seed | Max c* (t_r) |
  |---|---|
  | 1 | 2.41 |
  | 2 | 3.07 |
  | 3 | 2.58 |
  | 4 | 2.69 |
  | 5 | 3.17 |

  The range matches. R1's cut, K ≤ 6.2 and so t_p below about 5.2 t_r,
  uses the upper end and is unchanged.
- **Nothing else changed.** The other edits are the status line and the
  index row, which now say round 3. No figure or rule changed, so the
  round 2 checks of R1 and of D2 being not taken still stand.
