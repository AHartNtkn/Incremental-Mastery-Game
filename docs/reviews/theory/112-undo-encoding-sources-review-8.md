# Theory review 8 of note 112: sources on undo and the practice item's encoding (round 4, reader B)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer B)", reader B of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 8: reader B of a round takes the
  second number of the pair.
- **Not read:** reader A's review of this round (review 7). I did not look for it before recording this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `8aa98735`: the
  round 4 defect commit `17c3d7d4` (note 103 R2 method (b), §5 re-derived whole) and the citation
  commit `8aa98735` (the CogSci row), confirmed with `git log` as the latest commits touching the
  note; and its index row.
- **Checked against:**
  - every finding of reviews [5](112-undo-encoding-sources-review-5.md) (reader A) and
    [6](112-undo-encoding-sources-review-6.md) (reader B), read in full (table at the end);
  - note 110 at `a2594e2a` (4c's options, 4d's criterion and its sentence "Each such shortfall is
    (0, b), below (one node, ·) in the lexicographic order", "The test leg", 4e item 2) and my review
    28 of it; note 75 §2; note 46 §5 and R3; note 42 Q2 step 1; note 103 R2, R3; CLAUDE.md rules 1, 2
    and 9; `UNDERSTANDING.md`.
- **Method.** Reading and derivation. No source was re-fetched: round 4 adds none, and the CogSci
  row now says its quotes are review 4's reading. §3's counts were not rerun; nothing they read has
  changed (`git log` on `content/grade4/` and `interfaces/src/engine/compile.ts`).

## Question

Does round 4 resolve reviews 5 and 6? Is §5's separation derived under 110 4d's criterion, and do the
status line, the index row and "What would change it" say what §5 derives?

## Verdict

**Fail.** No blocking finding; one editorial finding (E1).

**What holds.**
- **§5 is right under 110 4d's order** (review 5 B1, review 6 B1). Under its supposed range ("does
  not raise the chance"), U3's gain is at least each M's at every law, so its largest regret is at most
  (0, b), the test leg's bias at equal gain. The range admits laws under which the permission lowers
  encoding (L−, Lc), so each M's largest regret is (one node, ·). 4d ranks (0, b) below it under R1,
  and under R2 the leading term node/(1 − β) decides. §5's closing paragraph states the condition
  exactly: the test leg would decide only "under a narrower range that made every gain equal".
  "What would change it" carries the same condition ("If that range keeps a law where the permission
  lowers encoding").
- **The editorial items are done.** Corbett and Anderson 2001 is classed "No" for the reason Kumar is
  (review 6 E1). §1 says the test leg "does not touch the gain" and enters 4d as a bias term (review 6
  E2). The CogSci report has its citation and both quotes are marked as review 4's reading, as is the
  CHI row's quote that rests on it (review 5 E1), in a commit of its own.

## Editorial finding

- **E1. The status line and the index row drop §5's condition.** Status line: "§5 derives that a
  per-state range would separate the options under 110 4d's order, U3 ahead under either reading of
  the regret, as 110 4e item 2 says." Index row: "a per-state range would separate the options, U3
  ahead under either reading of the regret". §5 derives it for a per-state range that keeps a law
  where the permission lowers encoding, and says a per-state range that makes every gain equal (no
  effect at each state) leaves the test leg to decide. Review 6 B1's For-a-pass asked for that
  condition in both places. Say "a per-state range that keeps a law where the permission lowers
  encoding" in each, as "What would change it" does. 110 4e item 2, which the status line cites as
  agreeing, has the same omission (review 28 of note 110, E2).

## Earlier rounds' findings

| Finding | Status at `8aa98735` |
|---|---|
| Review 6 B1, review 5 B1 (§5 ranked by domination, not 4d's minimax regret) | Resolved in §5 and "What would change it"; the status line and index row state it without its condition (E1). |
| Review 6 E1 (Corbett and Anderson and Kumar classed differently) | Resolved: both "No". |
| Review 6 E2 (§1's "does not touch this quantity") | Resolved: "does not touch the gain". |
| Review 5 E1 (the CogSci row's citation and secondhand quotes) | Resolved in `8aa98735`. |

## Live instances

None. E1 is the note's summary of what would reopen note 110.
