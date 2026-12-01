# Theory review 32 of note 110: bounding every act at a commit site, undo and the test's cap (round 16, reader B)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer B)", reader B of round 16 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 32: reader A of a round takes the odd
  number and reader B the even one.
- **Not read:** reader A's review of this round (review 31). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `48180c4e` (round 16,
  note 103 R2 method (a); the latest commit touching the note, confirmed with `git log`), its index
  row, and the decision entry it amends (2026-12-01 "Interim item bounds withdrawn: the status quo
  runs (note 105 R8)").
- **Checked against:**
  - every finding of reviews [29](110-undo-and-test-tries-review-29.md) (reader A, round 15) and
    [30](110-undo-and-test-tries-review-30.md) (reader B, mine), read in full (table at the end);
  - note 42 Q2 steps 1 and 3 and the decision 2026-11-24 adopting its pass rule; note 112 at
    `85c48768` (my review 12 of it); `interfaces/src/engine/session.ts` (`submit`);
    `game/src/content/stub.ts`; `procedure/durations.py` line 215; `interfaces/scripts/compile_items.ts`
    (one `cap` per item).
- **Method.** Reading, plus one run: `python3 procedure/verify.py` reports 0 errors at `85c48768`.

## Question

Does round 16 resolve reviews 29 and 30, and are the patched rules consistent with each other?

## Verdict

**Fail.** No blocking finding; two editorial findings (E1, E2).

**What holds.**
- **Review 30 B1 is resolved.** 4e item 2 now says the lesson switch sets no lesson verdict (note 42
  Q2 step 3; the adopting decision), reaches it only through encoding, which the range bounds, and is
  otherwise time. The retake condition is gone, here and in note 112.
- **Review 30 B2 and review 29 B1 are resolved.** Rule 8's stub clause, 3c's *hand-written items* and
  3d are scoped as rule 3 is, and say what the status quo does before the undo draft lands (the second
  commit is kept and the submission fails on the count; `session.ts` `submit` reads `kept > budget`).
  4e no longer implies that rule 4 alone bounds a stub run in lessons and tests.
- **Review 30 E1 and review 29 E1 are resolved** in the status line, the round entry and the decision
  entry: F1 "lands with the count", and the count is the draft's component.

## Editorial findings

- **E1. `cap.kept_at_commit` is made per mode in one place only.** §5's closing paragraph and the
  Governs line now say it is "published per mode, keyed as `cap.undo` is (`cap.kept_at_commit.guide =
  true` with this note)". Rule 3 still writes it as one value ("`cap.kept_at_commit = true`, meaning
  that bound"), the index row's Governs cell still reads "items.json cap.kept_at_commit", and the
  shape change is not handed on: `durations.py` line 215 refuses unless `cap.get("kept_at_commit") is
  True`, so a per-mode object would be refused even once every mode holds the bound. Write rule 3 and
  the index row in the per-mode form, and hand the key's shape to the durations builder (and to the
  compiler, which publishes one `cap` per item) under *Handed on*. (Review 30 E2, partly resolved.)
- **E2. Rule 8's first sentence is still stated for every mode.** "An act at a step already done is
  wrong." Its new stub clause says that in lessons and tests, before the undo draft lands, such an act
  on a stub "is offered and kept", and only the submission fails, on the count. In a lesson, "wrong"
  means refused (2.4; 68 §5), so on those items the rule's first sentence and its clause describe
  different outcomes for the same act. Scope the first sentence for stub and fallback items as the
  clause is ("where rule 3 applies"), or say that until then nothing judges the act and the count at
  submission is what fails the run.

## Earlier rounds' findings

| Finding | Status at `48180c4e` |
|---|---|
| Review 30 B1 (the lesson switch put through the lesson's verdict; the retake condition) | Resolved. |
| Review 30 B2, review 29 B1 (rule 8's stub clause rests on rule 3) | Resolved; the first sentence of rule 8 is E2 here. |
| Review 30 E1, review 29 E1 (F1 called a component) | Resolved. |
| Review 30 E2, review 29 E2 (`cap.kept_at_commit` has no per-mode form) | Partly: the closing paragraph and Governs line give one; rule 3, the index row and the hand-off do not (E1). |
| Reviews 28 to 30 handed on (`research-candidates.md` entry 5's *Where*) | Still quotes the superseded interim entry; that entry's author's. |

## Live instances

None. E1 is a published key whose reader is not told its shape changes; E2 is text in a rule.
