# Theory review 31 of note 110: bounding every act at a commit site, undo and the test's cap (round 16, reader A)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer A)", reader A of round 16 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 31: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round (review 32). I did not look for it before recording
  this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `85c48768`: the
  round 16 defect commit `48180c4e` (note 103 R2 method (a), after round 15's (b)), with the index row
  and the decision entry "Interim item bounds withdrawn: the status quo runs (note 105 R8)" it amends;
  confirmed with `git log` as the latest commits touching them.
- **Checked against:**
  - reviews [29](110-undo-and-test-tries-review-29.md) (mine) and
    [30](110-undo-and-test-tries-review-30.md), read in full (table at the end);
  - note 42 Q2 steps 1 and 3 and the decision 2026-11-24 adopting its pass rule; `game/src/ui/Card.tsx`
    (the practice stage, "Mistakes here don't count", line 87); note 68 §1 (a lesson refuses a wrong
    commit); §1's L4; §3c, 3d; §5 rules 3, 4, 7, 8;
  - `game/src/content/stub.ts` (kinds, budget, site); `interfaces/src/engine/session.ts` `submit`;
    `procedure/durations.py` line 215;
  - note 112 at `85c48768` and my review 11 of it.
- **Method.** Reading. `python3 procedure/verify.py`: 0 errors, 13 warnings, none on these files.

## Question

Does round 16 resolve reviews 29 and 30?

## Verdict

**Fail.** No blocking finding; two editorial (E1, E2).

**What holds.**
- **Review 29 B1 and review 30 B2 are resolved.** Rule 8's stub clause, 3c's paragraph on the
  hand-written items and 3d are scoped as rule 3 is: in the guide with this note, in lessons and tests
  with `undo-lessons-tests`. Rule 8 now says what the status quo does before then (a second right
  commit on a stub is kept and the submission fails on the count, `session.ts` `submit`, kept 2 over
  a budget of 1). 4e says that rule 4's budget bounds a stub run only through rule 3's F1, so those
  items stay unbounded (L4) in lessons and tests until the count lands.
- **Review 30 B1 is resolved, and it corrects my review 27 E3.** The practice item sets no lesson
  verdict: note 42 Q2 step 3 takes the scored items' majority, the adopting decision says the same, and
  `Card.tsx` runs the practice stage as "Mistakes here don't count." The premise of review 27 E3 ("U3's
  lesson can fail where M's passes") was wrong, and so was the retake condition round 15 built on it.
  4e item 2 now places the switch as a time term of b, reaching the verdict only through encoding,
  which the range bounds.
- **Review 29 E1, review 30 E1:** F1 is now said to land with the count, which is the draft's, in the
  status line and the decision entry.
- **Review 29 E2, review 30 E2:** `cap.kept_at_commit` is published per mode, keyed as `cap.undo` is,
  and unpublished for lessons and tests until the draft lands; the Governs line follows.

## Editorial findings

- **E1. Rule 8's first sentence does not hold on stubs in a lesson before the draft lands.** "An act at
  a step already done is wrong." In a lesson a wrong commit is refused (68 §1; the decision on three
  tries). On a stub in a lesson under the status quo, rule 8 now says, the second right commit "is
  offered and kept" and fails only the submission. That is what the session does, and rule 8 now says
  so, but the rule's opening sentence still calls the act wrong in a mode where it is neither refused
  nor marked. Scope the first sentence as the stub clause is ("where rule 3 applies"), or say that
  before the draft lands, on stub items in lessons and tests, the act is not judged at the commit.
- **E2. The per-mode key is not carried through.** Rule 3 still reads "(`cap.kept_at_commit = true`,
  meaning that bound)", where §5's closing paragraph now gives `cap.kept_at_commit.guide = true`. The
  index row's Governs column still reads "items.json cap.kept_at_commit," while the note's Governs
  line says "(per mode, guide true)". And `durations.py` line 215 reads `cap.kept_at_commit` as one
  value (`is not True`), so a per-mode key changes what it reads; add that to *Handed on* for the
  durations builder (it keeps refusing until lessons and tests are published, so nothing is mispriced
  meanwhile).

## Earlier rounds' findings

| Finding | Status at `85c48768` |
|---|---|
| Review 29 B1, review 30 B2 (rule 8's stub clause rests on rule 3) | Resolved; E1 on the rule's first sentence. |
| Review 30 B1 (the switch is no verdict term; retake condition) | Resolved. It also withdraws my review 27 E3's premise. |
| Review 29 E1, review 30 E1 (F1 called a component) | Resolved. |
| Review 29 E2, review 30 E2 (`cap.kept_at_commit` per mode) | Resolved in §5's closing paragraph and the Governs line; E2 on rule 3, the index row and `durations.py`. |

## Live instances

None. Both findings are text.
