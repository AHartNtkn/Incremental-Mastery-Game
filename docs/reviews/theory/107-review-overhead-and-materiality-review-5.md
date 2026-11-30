# Theory review 5 of note 107: review overhead and materiality (round 3, reader A)

**Verdict: pass.** Nothing is reported on the question or as a side item.
Both side items of round 2 are resolved, and the fixes introduce nothing
new.

- **Reviewer:** reader A of round 3. Decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)" sets two independent readers per round. The procedure is that
  decision and three others:
  - decision 2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)";
  - decision 2026-11-26 "Review findings are measured defects" (W1, note 87 R1);
  - decision 2026-11-26 "A review answers its declared question".
- **Reviewed:** [note 107](../../theory/107-review-overhead-and-materiality-resolution.md),
  `92-measurements/m16.py` and the index row, at `271af5d4`.
- **Read:** reviews 3 (mine) and 4 (reader B), both from round 2.
- **Not read:** reader B's round-3 review.
- **Method:**
  - I read the diff `271af5d4` in full.
  - I ran `python3 docs/theory/92-measurements/m16.py 595b6a6c` at the
    current main.
  - The §2 model is unchanged, so my round-2 seed runs still apply.

## Round-2 items

- **S1 (reviews 3 and 4): resolved.** `reviews_per_note(rev)` now reads
  `git ls-tree --name-only rev`, and `last(path, rev)` runs `git log rev
  -1`. Run at main, the command prints exactly what §1 states:
  - 291 of 402 and 469 of 1,102 commits;
  - review files per note: 98 36, 101 22, 100 16, 88 and 103 14, 97 and 79
    10, 104 and 105 8, with no row for note 107;
  - `dag.py`, `durations.py` and the three tool reviews dated 2026-11-26.

  The docstring now says that the command reads every figure at rev.
- **S2 (review 3): resolved.** §2 now gives the cut's spread as 2.4 to 3.2
  t_r. At t_p 3, the largest c* at each seed from 1 to 5 is 2.41, 3.07,
  2.58, 2.69 and 3.17. The cut R1 uses, 5.2 t_r, is unchanged.

## Findings on the question

None.

## Side and citation items

None. The status line and the index row now say round 3, which is
correct.
