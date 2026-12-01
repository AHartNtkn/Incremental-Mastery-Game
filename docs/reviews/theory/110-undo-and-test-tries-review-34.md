# Theory review 34 of note 110: bounding every act at a commit site, undo and the test's cap (round 17, reader B)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer B)", reader B of round 17 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 34: reader A of a round takes the odd
  number and reader B the even one.
- **Not read:** reader A's review of this round (review 33). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `037f4f49`: the round
  17 defect commit `4d33abb2` (note 103 R2 method (a)) and the side commits `38dc287c` (4e item 2 cites
  note 112 as adopted) and `037f4f49` (the durations hand-off records `6a58cef2`), confirmed with
  `git log` as the latest commits touching the note; its index row.
- **Checked against:**
  - every finding of reviews [31](110-undo-and-test-tries-review-31.md) (reader A, round 16) and
    [32](110-undo-and-test-tries-review-32.md) (reader B, mine), read in full (table at the end);
  - `procedure/durations.py` at `6a58cef2` (line 215 reads `cap.kept_at_commit` per mode, the test
    entry required) and its decision; the decision 2026-12-01 "Note 112 adopted: no range on undo and
    encoding is sourced" (`b52169e7`) and note 112's index row; `interfaces/src/engine/session.ts`
    (`submit`).
- **Method.** Reading, plus one run: `python3 procedure/verify.py` reports 0 errors at `037f4f49`.

## Question

Does round 17 resolve reviews 31 and 32, and do its side commits state what is on main?

## Verdict

**Pass.** No finding.

- **Review 32 E2 and review 31 E1 are resolved.** Rule 8's first sentence is scoped as its stub
  clause is ("on a compiled item in every mode and on a stub or fallback item where rule 3 applies"),
  and the clause says that before `undo-lessons-tests` lands the status quo "does not judge the act at
  the commit" on a stub in lessons and tests, and fails the submission on the count, which is what
  `session.ts` `submit` does.
- **Review 32 E1 and review 31 E2 are resolved.** Rule 3 gives `cap.kept_at_commit.<mode> = true`,
  "keyed as `cap.undo` is"; the closing paragraph, the Governs line and the index row's Governs cell
  ("items.json cap.kept_at_commit (per mode, guide true)") agree. *Handed on* names the compiler's
  per-mode key, and records that `durations.py` already reads it per mode (`6a58cef2`), which I
  checked at line 215.
- **The side commits are citation and hand-off items**, each its own commit, and both match main:
  note 112 is adopted by the decision of `b52169e7` ("finds none sourced"), and the durations change
  is `6a58cef2`.
- Nothing else changed since round 16, which review 32 read in full apart from these two items.

## Earlier rounds' findings

| Finding | Status at `037f4f49` |
|---|---|
| Review 32 E1, review 31 E2 (`cap.kept_at_commit` per mode carried through) | Resolved. |
| Review 32 E2, review 31 E1 (rule 8's first sentence) | Resolved. |
| Handed on in reviews 28 to 32 (`research-candidates.md` entry 5's *Where*) | Done by that entry's author: it now names the status quo and the withdrawal decision. |

## Live instances

None.
