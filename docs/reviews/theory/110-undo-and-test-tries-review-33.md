# Theory review 33 of note 110: bounding every act at a commit site, undo and the test's cap (round 17, reader A)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer A)", reader A of round 17 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 33: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round (review 34). I did not look for it before recording
  this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `037f4f49`: the
  round 17 defect commit `4d33abb2` (labelled note 103 R2 method (a)), the side commits `38dc287c`
  (4e item 2: note 112 adopted) and `037f4f49` (*Handed on*: `durations.py` reads the key per mode,
  `6a58cef2`), and the index row. Confirmed with `git log`.
- **Checked against:** reviews [31](110-undo-and-test-tries-review-31.md) (mine) and
  [32](110-undo-and-test-tries-review-32.md), read in full; note 103 R2, R3; §5 rules 3 and 8, §5's
  closing paragraph, the Governs line; `procedure/durations.py` lines 215 to 218 after `6a58cef2`;
  `interfaces/scripts/compile_items.ts` (one `cap` per item); the decision 2026-12-01 adopting note
  112 (`b52169e7`), only for the citation.
- **Method.** Reading. `python3 procedure/verify.py`: 0 errors, 14 warnings, none on these files.

## Question

Does round 17 resolve reviews 31 and 32?

## Verdict

**Fail.** No blocking finding; one editorial finding (E1), on the round's method only. The note's
text has no finding.

**What holds.**
- **Review 31 E1, review 32 E2 (rule 8's first sentence):** resolved. It now holds "on a compiled item
  in every mode and on a stub or fallback item where rule 3 applies", and the stub clause says that
  before the draft lands "the status quo does not judge the act at the commit", only the count at
  submission.
- **Review 31 E2, review 32 E1 (the per-mode key):** resolved. Rule 3 gives
  `cap.kept_at_commit.<mode> = true`, keyed as `cap.undo` is; the index row's Governs cell reads "(per
  mode, guide true)"; *Handed on* gives the compiler the per-mode key and records that `durations.py`
  already reads it per mode (`6a58cef2`, line 215, the test entry required true), and that it refuses
  every item until lessons and tests are published.
- **The side commits** are separate from the defect commit (note 103 R3), and the citation now says
  note 112 is adopted, finding no range sourced, which is what its adopting decision records.

## Editorial finding

- **E1. Round 17 takes method (a) again; note 103 R2 alternates by round.** Round 16's entry:
  "patches the named text (note 103 R2, method (a))". Round 17's: "patches the named text (note 103
  R2, method (a))". R2: "Defect fixes alternate by round between patching and rederiving the affected
  step, until M14 separates them." Rounds 13 to 16 alternated (b, a, b, a); round 17 should have been
  (b). The fix itself cannot be redone, and the text is right. What matters is M14's count: record in
  the round 17 entry that it was (a) out of turn (and why, if the reason is that its findings were
  editorial), so M14 does not count it as an alternating round, and take the next round's method
  from R2.

## Earlier rounds' findings

| Finding | Status at `037f4f49` |
|---|---|
| Review 31 E1, review 32 E2 (rule 8's first sentence) | Resolved. |
| Review 31 E2, review 32 E1 (`cap.kept_at_commit` per mode in rule 3, the index row, the hand-off) | Resolved. |

## Live instances

None.
