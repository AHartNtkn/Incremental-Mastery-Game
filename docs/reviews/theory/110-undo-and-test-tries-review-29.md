# Theory review 29 of note 110: bounding every act at a commit site, undo and the test's cap (round 15, reader A)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer A)", reader A of round 15 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 29: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round (review 30). I did not look for it before recording
  this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `3f473af7`: the
  round 15 defect commit `fdc52dc0` (note 103 R2 method (b), after round 14's (a)), which also amends
  the decision 2026-12-01 "Interim item bounds withdrawn: the status quo runs (note 105 R8)" and the
  index row; and the side commit `f98e95b1` (`research-candidates.md` entry 11). Confirmed with
  `git log` as the latest commits touching the note, its row and that entry.
- **Checked against:**
  - reviews [27](110-undo-and-test-tries-review-27.md) (mine) and
    [28](110-undo-and-test-tries-review-28.md), read in full, finding by finding (table at the end);
  - the draft `docs/ask-drafts/undo-lessons-tests.json` (A1's components); note 105 R5 (a), R8 brief
    5, §3 item 2; `research-asks.md` A1, A8; note 103 R2, R3; note 44 item 4; 68 §1 item 3;
  - §1's loops (L1 to L8), §3, §5 rules 1 to 9 as now worded;
  - `game/src/content/stub.ts` (the stub items' kinds, budget and site), `procedure/durations.py`
    (lines 203 to 218), the decision 2026-12-01 "Durations price budget + 1 again: the interim F1 is
    withdrawn" (`2034d1fa`);
  - note 112 at `3f473af7` (my review 9 of it); `UNDERSTANDING.md` §2, §3; CLAUDE.md rules 1, 2, 12.
- **Method.** Reading, plus runs. `python3 procedure/verify.py`: 0 errors, 13 warnings, none on these
  files. `python3 procedure/ask.py next undo-lessons-tests`: A2's exit as the note gives it. The 12
  items of 4e item 2's two terms of b were checked to be one set (review 9 of note 112, its check).

## Question

Does round 15 resolve reviews 27 and 28? With the count and F1 held in lessons and tests until the
undo draft lands, are §5's rules, 4e and the decision entry consistent with each other and with what
the session would run once the note passes?

## Verdict

**Fail.** One blocking finding (B1) and two editorial (E1, E2).

**What holds.**
- **Review 27 B1 and review 28 B1 are resolved in substance.** 4e *What the draft holds* derives,
  from the draft's A1 and note 105 R5 (a), that the count is the stopped decision's, and that F1
  bounds a run only through a count (L1). So in lessons and tests U0 runs whole until the draft
  lands, the note's passing changes nothing there, and landing either alone "would run U5 or U5′, a
  member of the tied class placed without the draft". Rules 3 and 7 say the same. The decision
  entry's end date is corrected: the refusal lasts until the undo decision for lessons and tests
  lands.
- **Review 28 E1:** each of the four status quos now has its loop and its row, and the submission
  check's row no longer rests on undo.
- **Review 27 E1:** the end condition is stated once, with the routes the texts close named as closed.
- **Review 27 E2:** entry 11 now names the question and its instance, in a side commit of its own.
- **Review 27 E3, review 28 E2:** 4e item 2 states its condition (a per-state range that keeps a law
  where the permission lowers encoding), counts the lesson switch as a term of b, and states the
  retake condition that keeps it there. The two terms' "12 items" are one set (checked).
- **The durations bullet** records `2034d1fa`, as review 28 handed on; `durations.py` no longer cites
  the withdrawn entry.

## Blocking finding

### B1. Rule 8's reason on the stub and fallback items rests on rule 3, which no longer applies in the modes those items run in

**Where.** §5 rule 8: "On the game's stub and fallback items, which 69 does not govern, the case cannot
arise: rules 3 and 4 offer nothing at kept = 1." 4e: the note's passing lands "rules 4 and 6, which
need no count", "in every mode"; rule 3 "lands in the guide with this note, and in lessons and tests
only with `undo-lessons-tests`"; rule 7: in lessons and tests "rule 3 does not apply there before
then". The status line ("the note's passing lands them in the guide, with rules 4 and 6 in every
mode").

**The defect.**
- **The stub and fallback items run as lessons and tests.** `stub.ts` lines 117 and 138: `kind:
  it.kind === "lesson" ? "lesson" : "gate"`, one commit site per item; L4: "a hand-written item's step
  stays offered after an accepted commit, and its budget is `Infinity`" (measured "in a lesson and in
  a test").
- **Rule 8 judges an act at a done step on those items only by its absence**, and the absence comes
  from rule 3's F1 at kept = budget = 1 (rule 4). In round 14 rule 3 applied in every mode. Round 15
  confines it to the guide until the undo draft lands. So after the note passes, in a lesson or test
  on a stub item, kept = 1 is reached, the step stays offered (L4), and a second commit at the done
  step can be made. Rule 8's "the case cannot arise" is false there, and the rule gives no other way
  to judge it (round 9 dropped the route-search clause because no trace or gate exists for those
  items).
- **The same goes for 4e's "rules 4 and 6, which need no count".** Rule 4 needs no count to refuse an
  infinite budget, but the stub's budget of 1 bounds a stub run only through rule 3's F1 or the
  status quo's check at submission. Under the status quo, a budget checked at submission ends no run
  (L3, and the row 4e gives it), so in lessons and tests rule 4 alone leaves L4 open. That is
  consistent with 4e's own claim that nothing in lessons and tests becomes finite before the draft
  lands, but rule 8, written for round 14's rule 3, now contradicts it.
- **So** the rules the note would land are not consistent: the adopting commit would carry a rule
  (8) whose stated ground fails in two of the three modes where its object runs.

**Live instance.** Not in what runs today (nothing of §5 is landed). It decides what the adopting
commit does with a second commit at a stub's done step in lessons and tests: rule 8 calls it wrong,
and nothing in the rules, as landed, judges or prevents it.

**For a pass.** Make rule 8 hold in each mode as landed. For example: in the guide, as now; in lessons
and tests, say that until `undo-lessons-tests` lands the case can arise on stub and fallback items
(L4 stays open there, as for every item under U0), and either give the judgement that applies or
state that it is held with the count. Restate 4e's "rules 4 and 6, which need no count" so that it
does not imply that rule 4 bounds a stub run in lessons and tests.

## Editorial findings

- **E1. F1 is called a component of the draft.** The status line ("What the budget counts and F1 are
  components of that draft in lessons and tests"), the round entry ("the count and F1 … land in
  lessons and tests only with that draft") and the decision entry ("the count and F1 are components of
  that draft"). The draft's A1 components are "undo offered", "what the budget counts" and "undo
  time"; F1 is not one. 4e gives the actual reason: "F1 bounds a run only through a count", so it is
  held with the count. Say that in the status line and the decision entry.
- **E2. "`cap.kept_at_commit` … not published for lessons and tests" needs a per-mode form it does not
  have.** §5's closing paragraph says it is not published for lessons and tests, while rule 3 lands
  it in the guide ("`cap.kept_at_commit = true`, meaning that bound"). It is one boolean per item
  (`durations.py` line 215 reads `cap.get("kept_at_commit") is not True`), and every compiled item runs
  in all three modes. Either say it is published per mode (as `cap.undo` is) and with what key, or
  that it is not published until the draft lands, with the guide's bound carried another way. The
  Governs line ("items.json cap.kept_at_commit") follows.

## Not this note's text, handed on

- `research-candidates.md` entry 5's *Where* still quotes the superseded interim entry as what runs
  (review 28 handed this on; `69da09f5` changed only the entry's reason).

## Earlier rounds' findings

| Finding | Status at `3f473af7` |
|---|---|
| Review 27 B1, review 28 B1 (rule 3 lands a component of the stopped draft) | Resolved: the count and F1 held in lessons and tests until the draft lands; decision entry corrected. Its consequence for rule 8 is B1 here. |
| Review 27 E1 (end condition names closed routes) | Resolved. |
| Review 27 E2 (entry 11 does not hold the question) | Resolved in `f98e95b1`, its own commit. |
| Review 27 E3 (the lesson switch as a term of b) | Resolved, with the retake condition. |
| Review 28 E1 (status quos, loops and rows) | Resolved. |
| Review 28 E2 (4e item 2's condition) | Resolved. |
| Review 28 handed on (durations bullet) | Done: the bullet records `2034d1fa`. |

## Live instances

None in what runs today. B1 decides what the adopting commit does on stub and fallback items in
lessons and tests. E1 and E2 are text.
