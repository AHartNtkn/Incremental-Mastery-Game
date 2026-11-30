# Theory review 3 of note 107: review overhead and materiality (round 2, reader A)

**Verdict: fail. There are no findings on the question.** Every round-1
finding is resolved, and R1 still follows from the model. Two side items
remain, and under "Reviews run until clean" any reported item fails the
round:
- **S1:** two of §1's figures do not reproduce from the command §1 gives.
- **S2:** the lower end of the seed range is misstated.

- **Reviewer:** reader A of round 2. Decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)" makes two readers per round. The procedure followed is that
  decision and these:
  - decision 2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)";
  - decision 2026-11-26 "Review findings are measured defects" (W1, note 87 R1);
  - decision 2026-11-26 "A review answers its declared question".
- **Reviewed:** [note 107](../../theory/107-review-overhead-and-materiality-resolution.md),
  `92-measurements/m16.py`, `92-measurements/n107-minor-pass.py` and the
  index row, at `fe429f4b`.
- **Read:**
  - review 1 (mine) and review 2 (reader B, round 1);
  - research-asks A4 and A6;
  - note 92's table rows M2 and M3;
  - note 98 §4.
- **Not read:** reader B's round-2 review.
- **Method:**
  - I ran `m16.py 595b6a6c` at `fe429f4b`.
  - I ran the model at seeds 1 to 5 for all 18 rows, at t_p = 3.

## Round-1 findings

- **Review 1 F1 and F2, and review 2 B2 and S4/S5: resolved.** Old R2 is
  withdrawn, and §3 now concludes "D2 is not taken". The reasons given are
  these:
  - D2 is a workflow change.
  - W1 opens a change only on a measured case.
  - Note 98's options do not tie, because its §4 says option 3 switches
    the card types and two fields on grade 4's record.
  - A4's first exit restarts at A1; it does not stop the work.

  Each of these matches the cited text. The question "Its one review" and
  the claim on note 98's tie no longer arise.
- **Review 1 F3 and review 2 S3: resolved.**
  - R1 now names M2 for t_p, and note 92's table lists M2 as open.
  - It drops M14 and M15.
  - It states a re-evaluation cut on t_p.
  - The cut is derived correctly. c* = K − t_p, and K is at most
    3.17 + 3 ≈ 6.2 over seeds 1 to 5, with M3's lower bound c ≥ 1. So B
    can be higher only at t_p < 5.2 t_r.
- **Review 1 S1 and review 2 S1: resolved for the commit counts.**
  `m16.py 595b6a6c` prints 291 of 402 and 469 of 1,102, as §1 now says.
  (See S1 below for the other §1 figures.)
- **Review 1 S2 and review 2 B1: resolved.** The minor-only count, its
  regex and §2's "would also save little" are removed.
- **Review 1 S3: resolved.** The docstring now names s as run()'s c, and
  says that c* is a later cost, not run()'s c.
- **Review 2 S2: mostly resolved.** The seed spread is stated. The count
  of 4 or 5 rows reproduces:
  - seeds 1 and 3 give 5 rows;
  - seed 2 gives 4, because the notes 98+101 d 0.32 (2, 1) row is −0.53.

  The stated lower end is off; see S2 below.

## Side items

**S1. The `rev` argument fixes only the commit counts.** §1 says
`python3 docs/theory/92-measurements/m16.py 595b6a6c` "prints" all of §1.
But `reviews_per_note()` lists the working tree, and `last()` runs
`git log -1` at HEAD. Neither reads `rev`.

At `fe429f4b` the command prints different figures from §1:
- note 105 has 10 review files, where §1 says 8;
- note 107 appears with 2 review files;
- `compile.ts` was last changed at `dc6b3482`.

The 2026-11-26 dates that §1 relies on still hold. But "notes 104 and 105
8 each" does not reproduce from the command given.

The script should read both at `rev`, for example with
`git ls-tree --name-only <rev> docs/reviews/theory/` and
`git log -1 <rev> -- <path>`. Otherwise §1 should say these two figures
are read at HEAD as of `595b6a6c`.

**S2. The lower end of the cut's seed range should read 2.4, not 2.3.**
§2 says that over seeds 1 to 5, "that cut runs from 2.3 to 3.2 t_r". The
cut is the largest c* at t_p 3 over the rows, because above it A0 is
higher in every row. Per seed, that is 2.41, 3.07, 2.58, 2.69 and 3.17,
so the range is 2.4 to 3.2. The 2.3 is one row's minimum (pooled, d 0.6,
(2, 1), seed 3: 2.34), not the cut at any seed. R1's cut of 5.2 t_r uses
the upper end, so the rule does not move.
