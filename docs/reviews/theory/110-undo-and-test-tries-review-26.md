# Theory review 26 of note 110: bounding every act at a commit site, undo and the test's cap (round 13, reader B)

- **Reviewer:** thread "Review notes 112 r3 and 110 r13 (reviewer B)", reader B of round 13 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 26: reader A of a round takes the odd
  number and reader B the even one.
- **Not read:** reader A's review of this round (review 25). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `1dedc12f` (round 13:
  defect commit `e877fd3d`, note 103 R2 method (b); side commit `79a0d516`; confirmed with `git log`),
  its index row, the decision 2026-11-30 "Interim item bounds while note 110 is open" as amended in
  `e877fd3d`, the `UNDO_CAP` comment in `session.ts`, and the line `79a0d516` added to note 109 §1.
- **Checked against:**
  - every finding of reviews [23](110-undo-and-test-tries-review-23.md) (reader A) and
    [24](110-undo-and-test-tries-review-24.md) (reader B), read in full (table at the end);
  - the decisions of 2026-12-01 in `c204fdac`: "Revert the Nov 30 framing changes …", "Process notes:
    open coordination questions go to the outside researchers", "Research asks: any place where
    optimal is unclear …", and "Durations price a scored item at its budget (interim F1)" (`be4ad38b`);
  - note 105 as adopted (§3 item 2, R8 brief 5); `docs/research-asks.md` (A5's banner, A8 item 5);
    note 109 (status line, the question, §1, §2 items 1–5) and note 111 (status line, "What runs",
    cases 3 to 6, its `undo-lessons-tests` entry), both at `1dedc12f`;
  - note 112 at `1dedc12f` (review 6 of it, written in this thread); notes 44 item 4, 46 R3, 75 §2,
    103 R2 and R3; `docs/research-candidates.md` entries 5 and 11; `UNDERSTANDING.md`; CLAUDE.md
    rules 1, 2 and 13 and "How to settle an open question".
- **Method.** Reading, plus two runs: `python3 procedure/ask.py next undo-lessons-tests` reports the
  A2 exit the note states; `python3 procedure/verify.py` reports 0 errors at `1dedc12f`.

## Question

Does round 13 resolve reviews 23 and 24? Is the interim's new footing, "an instance of notes 109 and
111, holding only as far as they rule on it", in the governing texts? Does the side edit to note 109
§1 belong to note 110's author?

## Verdict

**Fail.** One blocking finding and two editorial ones; the note 109 edit does not belong to the author
(S1).

- **B1.** The interim now waits on a ruling from notes 109 and 111 that the governing texts say will
  not come. The decision 2026-12-01 "Process notes …", committed before this round, stops their
  in-house review series and keeps in force "the rules these notes already gave, through the decisions
  that adopted them", which includes note 105 R8 brief 5: the excluded status quo runs. And neither
  note's scope covers a draft stopped at A2's exit, as 4e itself says ("case 3 is not shown", "that case
  is not shown either"). So round 13 states correctly that no adopted text licenses the interim, and
  then keeps it running on a condition that cannot be met. That is review 24 B1's defect, now stated
  in the note rather than removed.

Review 24's E1 to E3 and review 23's editorial findings are resolved, apart from E2 here (table at the
end). Review 24 B1's second route ("Rest the interim on note 109 §2 item 5 and note 111 by name, as an
instance they cover or must cover … so that their review rules on it") was written before the
decision of 2026-12-01 stopped that review. It is no longer available, and I withdraw it below.

## Blocking findings

### B1. The interim rests on a ruling that the texts in force rule out

**Where.** 4e, *What runs*: "So **the interim is an instance of notes 109 and 111, and it holds only as
far as they are adopted and rule on it** … It is listed in note 109 §1 as a stored instance, so that
their review rules on it"; "What 109 and 111 say for a draft stopped at A2's exit with its status quo
excluded is the ruling the interim waits on"; "If note 109 or 111 rules that an excluded status quo
keeps running …, the interim is withdrawn". The status line ("holding only as far as they rule on
it"), the index row, the decision entry's amended reasons ("It is their instance, listed in note 109
§1, and it holds only as far as they are adopted and rule on it"), and the `UNDO_CAP` comment.

**The defect.**
- **The review that would rule is stopped.** Decision 2026-12-01 "Process notes: open coordination
  questions go to the outside researchers": "The in-house review series of the process notes that were
  stopped on 2026-11-30 (notes 109, 111 and 113 among them) are not restarted. The coordination
  questions they hold go to the outside researchers through note 92's programme … The rules these
  notes already gave, through the decisions that adopted them, stay in force until an answer lands."
  The decision 2026-12-01 "Research asks: …" says the same of note 111: its series "is not restarted …
  so it would never have lifted". So "so that their review rules on it" names a review that will not
  run, and "holds only as far as they are adopted" names an adoption that cannot happen in-house.
- **The rule in force is the one 4e quotes.** Among "the rules these notes already gave, through the
  decisions that adopted them" is note 105 R8 brief 5, which 4e quotes: "Meanwhile the status quo
  runs, dominated or excluded, until note 111 lands a replacement or note 109 settles one". 4e then
  says "No adopted text replaces an excluded status quo with an unsourced member". Both are right, and
  together they say that U0 runs.
- **Neither note's scope reaches this draft.** Note 109's question: "A tied candidate class with S out
  is landed by its case 3 … Where S is out with one candidate, note 111's case 3 lands it before any
  ask, so this note does not apply"; only case 6 with traded-off candidates or an unbounded part, and
  case 5's held rows, "come here". Note 111 sorts options at A4, and its own entry for this draft says
  "it stops at A2's exit and has no A4"; its line 30 makes two readings of a source A2's exit, not a
  reading it compares. 4e's "Which of their cases" bullet finds the same: case 3 is not shown under R2,
  and 109 §2 item 5's removal is not shown. So the instance is not one either note covers, and the
  "ruling the interim waits on" is one neither was scoped to give.
- **What the round adds is a request, not a source.** "The decision … nevertheless places U3 … at the
  coordinator's request". A request is not one of the sources rule 1 admits, and the decision entry's
  own **Who** line gives the request as its only authority ("the coordinator asked for a lawful
  interim").
- **So** the interim's lawfulness still turns on what review 24 B1 found: a step from "excluded" to "a
  feasible option runs in its place" that no adopted text takes. Round 13 now says so, which is an
  improvement in honesty, but a held condition that cannot be met leaves U3 running without end
  against the text in force, which is what B1 asked to remove.

**Live instance.** Yes, unchanged from review 24: `session.ts` runs `UNDO_CAP` 0 in lessons and tests,
enforces the budget at commit and re-enables Done only after an act, and `durations.py` prices items
from those caps (since `be4ad38b`, at the budget under the interim's F1).

**For a pass.** Make 4e, the status line, the index row, the decision entry and the `UNDO_CAP` comment
agree on one of these:
- Derive the placement from text in force. For example, a conflict between the interim decision and
  note 105 R8 brief 5, settled "from the results themselves, not by recency" and recorded where the
  conflict lives (CLAUDE.md, "How to settle an open question", step 2), with the decision entry that
  does it. Or show that the leaf is U3 under both readings (review 24 B1's first route, still open).
- Restore U0, as note 105 R8 brief 5 says, with the row it fails named and the cost stated
  (`durations.py` refuses every item), until an answer lands.
- If the question "what runs at a draft stopped at A2's exit whose status quo is excluded" is to be
  answered, take it where the decision of 2026-12-01 sends the process notes' questions: an ask under
  note 92's programme (`research-candidates.md` entry 11), with what runs meanwhile set by the rule in
  force.

Review 24's second route (resting on 109 and 111's review) is withdrawn, for the reason above.

## Side edit to note 109 §1

### S1. The line added to note 109 §1 does not belong to note 110's author

`79a0d516` adds to note 109 §1 a stored instance, `undo-lessons-tests`, "added 2026-12-01 by note 110's
author, at review 24 of note 110, B1".
- **Whose note.** Note 109 is the 109/111 author's: its rounds and side commits are that thread's (`git log`; the other commits to it are the Nov 30 framing change and its revert).
  Its in-house review is stopped by the decision of 2026-12-01, so the line does not do what it says
  ("so that their review rules on it"). An edit to another author's stopped note, made to support
  110's interim, is a change to 109's content, not a side item of 110 under note 103 R3. Committed in
  110's side commit, it also enters M14 and M15's counts for 110 as a side fix.
- **It contradicts 109.** By 109's own question, a tied class with S out (the line's "Under R1 … note
  111 case 3") is "landed by its case 3", where "this note does not apply"; a draft at A2's exit is
  outside 111's A4 and so outside 109. 109's status line still names one stored instance
  (`pick-star-ports`), and §1 now lists a second it does not cover.
- **Where it belongs.** If a link is wanted, in 110 4e and in `research-candidates.md` (entry 5 already
  names the interim), not in 109.

**For a pass.** Revert the line in a commit of its own, or have it made by 109's author with 109's
status line and question changed to cover it; the first is open to 110's author now.

## Editorial findings

- **E1. 4e's "Handed on" durations bullet is stale at the reviewed commit.** "`durations.py` … prices a
  test at budget + 1 (restored by the revert of 2026-12-01) … the durations builder re-lands it with
  the interim as its cause." `be4ad38b` (03:02, before `e877fd3d`) re-landed the price at the budget
  under the decision 2026-12-01 "Durations price a scored item at its budget (interim F1)", and
  `durations.py` line 250 cites the interim. Say that it prices under F1 at the budget, with that
  decision named; its footing then follows whatever B1 lands.
- **E2. `research-candidates.md` entry 5 states the reason 110's class is unranked differently.** "The
  game's memory law makes one update per unit per lesson; nothing within an item changes what is
  learned … That is why 110's class has no ranking." 110 4d ties at one node because note 42's class
  lets encoding depend on the first practice record (L+, L−, Lc, Li), which is a change within an item
  to what is learned. Not this round's text, so not counted against it; handed on to the entry's
  author so the candidate's question starts from 4d's reason.

## Earlier rounds' findings

| Finding | Status at `1dedc12f` |
|---|---|
| Review 24 B1 (the interim's route is not in the texts) | Not resolved: the note now says no adopted text licenses it, and rests it on 109 and 111's ruling, which the decision of 2026-12-01 rules out (B1 here). |
| Review 24 E1 (the test leg's bias at equal gain) | Resolved: 4d's equal-gain bullet and the test leg's last sentence. |
| Review 24 E2, review 23 E2 (the cost leaves out the kept-record laws) | Resolved in 4e and the decision entry. |
| Review 24 E3, review 23 E4 (`session.ts` cites note 109) | Resolved as worded; the comment follows B1's fix. |
| Review 23 E1 (4e item 2 scoped "Under R1") | Resolved: item 2 says a per-state range settles under either reading. Note 112 §5 now says the opposite (review 6 of 112, B1). |
| Review 23 E3 (decisions assuming undo) | Resolved: idle in every mode while the interim runs. |
| Review 23 E5 (a side item in round 12's defect commit) | Recorded in the round entry for M14. |
