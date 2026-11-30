# Theory review 4 of note 107: review overhead and materiality (round 2, reader B)

**Verdict: fail, S1 only. There are no findings on the question.** Every
finding from round 1 (reviews 1 and 2) is resolved. R1 follows from the
model, and dropping D2 follows from W1. One fix introduced a new defect:
the command §1 gives to reproduce its figures binds only the commit
counts to the revision it names (S1).

- **Reviewer:** reader B of round 2 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)", decision
  2026-11-26 "Review findings are measured defects" (W1, note 87 R1), and
  decision 2026-11-26 "A review answers its declared question".
- **Read:**
  - reviews 1 (reader A) and 2 (mine) of round 1;
  - the round 2 diff `fe429f4b`: the note, `m16.py`,
    `n107-minor-pass.py` and the index row.
- **Not read:** reader A's round 2 review.
- **Reviewed:** [note 107](../../theory/107-review-overhead-and-materiality-resolution.md)
  at `fe429f4b`.
- **Declared question:**
  - Is each round 1 finding resolved?
  - Did the fixes introduce a new defect?
  - Do R1 and D2 still follow, and does every figure reproduce?
- **Method:**
  - I read the diff in full.
  - I ran `m16.py 595b6a6c` as §1 gives it.
  - The §2 model is unchanged apart from its docstring, so its round 1
    outputs and my seed runs stand.
  - I checked c* = K − t_p algebraically from the script's c* formula.
  - I checked note 98 §4 for option 3.

## Round 1 findings

| Finding | Resolution | Holds |
|---|---|---|
| B1 (mine), S2 (A): the minor-only count | The count, its script function and §2's "save little" sentence are removed | Yes |
| B2 (mine), F1 (A): R2 read A4's first exit as a stop, with no I1 derivation | R2 is withdrawn. §3 quotes A4's restart correctly, and D2 is "not taken", to be opened from a measured case and decided on I1 | Yes |
| F2 (A), S5 (mine): note 98 is not a tie | §3 says so and cites note 98 §4. At lines 233 and 241, option 3 would switch the card types, `cnt.choose` and `fac.pick_side` | Yes |
| F3 (A), S3 (mine): R1 named M14/M15 for t_p | R1 now names t_p and M2 (open in note 92), with a cut of about 5.2 t_r, and sets the trigger for re-evaluation | Yes |
| S1 (both): counts off by one | §1 now uses `m16.py 595b6a6c` and counts the note's own commit: 291/402 and 469/1,102 reproduce | Yes for the counts (but see S1 below) |
| S2 (mine): single-seed cut and row count | The seed spread is stated (2.3–3.2 t_r, 4 or 5 rows) | Yes |
| S3 (A): c used for two quantities in the docstring | The docstring now names s and c apart | Yes |
| S4 (mine): "its one review" | Withdrawn with R2 | Yes |

**The new cut is correct.** The script computes c* as
(P_B(t_p + T_A) − P_A(t_p + T_B)) / (P_A − P_B). That equals
(P_B T_A − P_A T_B) / (P_A − P_B) − t_p, so c* = K − t_p exactly.

The largest c* at t_p = 3 over seeds 1 to 5 is 3.17, so K ≤ 6.2. With
M3's c ≥ 1, B can lead only where t_p < K − 1 ≈ 5.2. R1 and the status
line state this.

**D2 follows from W1.** W1 starts a change only on a measured defect,
and the one candidate case is shown not to tie. So "not taken" needs no
A4 step, and §3 no longer claims one.

## Findings on the question

None.

## Side and citation items

**S1. `m16.py 595b6a6c` does not print §1's review-file counts or its
last-commit lines.** The new `rev` argument is passed only to `shares()`:

- `reviews_per_note()` lists the working tree's `docs/reviews/theory`.
- `last()` runs `git log -1` from HEAD.

Run at `fe429f4b` and later, the command prints:
- note 105 with 10 review files, not the 8 that §1 states;
- an added row for note 107;
- `compile.ts` last changed at `dc6b3482`.

§1's figures are correct only on a checkout of `595b6a6c`. So either §1
says the counts were taken on that checkout, or the script binds all
three parts to `rev`. One way is `git ls-tree` for the review files and
`git log -1 rev` for the last-commit lines.

No conclusion depends on these figures, because §1 is background to the
audit.
