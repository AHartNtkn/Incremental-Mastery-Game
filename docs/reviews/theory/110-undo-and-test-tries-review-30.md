# Theory review 30 of note 110: bounding every act at a commit site, undo and the test's cap (round 15, reader B)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer B)", reader B of round 15 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 30: reader A of a round takes the odd
  number and reader B the even one.
- **Not read:** reader A's review of this round (review 29). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `fdc52dc0` (round 15,
  note 103 R2 method (b): 4e's *What runs* and rules 3 and 7 re-derived; the latest commit touching the
  note, confirmed with `git log`), its index row, the decision entry it amends (2026-12-01 "Interim
  item bounds withdrawn: the status quo runs (note 105 R8)"), and the side commit `f98e95b1`
  (`research-candidates.md` entry 11).
- **Checked against:**
  - every finding of reviews [27](110-undo-and-test-tries-review-27.md) (reader A, round 14) and
    [28](110-undo-and-test-tries-review-28.md) (reader B, mine), read in full (table at the end);
  - the draft `undo-lessons-tests` (A1's three components: "undo offered", "what the budget counts",
    "undo time"); note 105 R5 (a) and R8 brief 5;
  - note 42 Q2 steps 1 and 3 and the decision 2026-11-24 that adopts its pass rule ("two scored whole
    items, a third only if they disagree, majority of the new unit's votes"); `game/src/ui/Card.tsx`
    (the practice stage: "Your turn. Mistakes here don't count."; its `onDone` goes to the scored
    stage whatever the verdict; the practice item is `node.lessonItems[0]`);
  - note 112 at `3f473af7` (my review 10 of it); `interfaces/scripts/compile_items.ts` (the `cap`
    object, one per item); `procedure/durations.py` lines 204–217; `docs/research-candidates.md`
    entry 11; CLAUDE.md rules 1 and 2 and "Never leave two live versions".
- **Method.** Reading, plus one run: `python3 procedure/verify.py` reports 0 errors at `3f473af7`.

## Question

Does round 15 resolve reviews 27 and 28? Do 4e, §5, the status line, the index row and the decision
entry now say one thing about what runs before and after the note passes? Is item 2's new lesson
switch term right?

## Verdict

**Fail.** Two blocking findings (B1, B2) and two editorial (E1, E2).

**What holds.**
- **Reviews 27 B1 and 28 B1 are resolved.** The count is named as an A1 component of
  `undo-lessons-tests`; rules 3 and 7 say the count and F1 apply in lessons and tests only when that
  draft lands, and U0 runs there whole until then, after the note passes too. The decision entry's end
  date is now the landing of the undo decision for lessons and tests, which is what `durations.py`
  needs (`cap.undo` per mode, line 211).
- **Review 28 E1 is resolved:** each of the four status quos has its loop of §1 and its row, and the
  submission check's failure is no longer tied to undo.
- **Review 28 E2 and review 27 E1 are resolved:** item 2 states its condition (a per-state range that
  keeps a law where the permission lowers encoding), and the end condition is given once.
- **Review 27 E2 is resolved** by `f98e95b1`, a side commit of its own: entry 11 names the question.

## Blocking findings

### B1. The lesson switch is not a verdict term: a failed practice item does not fail the lesson

**Where.** 4e item 2: "b has two terms in M's favour: the test leg … and the lesson switch (on 12
items a switch after an undone commit finishes under M, while a U3 player who neither finishes the
first method nor switches submits short and fails). The switch is a term of b, not a node, only if a
retaken lesson can draw another item of the family … No adopted text yet says how a retake draws its
item, so the separation holds on that condition." The round entry ("counts the lesson switch as a
term of b on the condition that a retake can draw another item of the family").

**The defect.**
- **The practice item has no verdict in the lesson.** Note 42 Q2 step 3: "Score two whole items. If
  the two votes agree, stop with their verdict. Otherwise score a third and take the majority. Pass
  unlocks the unit … A fail stops the lesson and reschedules it." The decision 2026-11-24 that adopts
  it: "one practice item with feedback, two scored whole items, a third only if they disagree,
  majority of the new unit's votes". The practice item is step 1's "one whole practice item with
  feedback"; its record enters through encoding ("dependence on the first practice record") and the
  joint practice update, not through the verdict. The game runs it so: `Card.tsx` shows "Your turn.
  Mistakes here don't count." and moves to the scored items whatever the practice item's verdict.
- **So a U3 player who submits the practice item short does not fail the lesson.** The lesson's
  verdict is the scored items' majority, which depends on whether the unit encoded (note 42 Q2 step
  1: before scoring the unit "is either absent or fresh at S_0"). How the short record bears on
  encoding is the law's (Lc, Li of note 112 §3), and the range in item 2 already bounds that. What is
  left of the switch at equal gain is time, a term of b with no condition.
- **The condition is therefore not needed, and it weakens the result.** Item 2 now says the separation
  holds only "on that condition", and that "if a retake repeated the item, the switch would recur on
  every attempt" (112 §5). It would not change any verdict either way. The condition is also stated
  against the wrong fact: the game as it runs draws `node.lessonItems[0]` every time, so if the
  premise were right the condition would fail today, which the note does not say.
- Round 15 adds this to answer review 27 E3 (and 112's review 7 E1), which set out the same premise
  ("U3's lesson can fail where M's passes"). That premise is what fails here.

**Live instance.** None in what runs. It changes what the note says a sourced per-state range would
settle (only on a retake draw no text sets), and so what the project would look for before the draft
could land.

**For a pass.** Drop the retake condition from item 2 and the round entry. Say that the lesson switch
reaches the verdict only through encoding, which the range bounds, and is otherwise a time term of b
(note 42 Q2 steps 1 and 3; the adopted pass rule). Note 112 §5 carries the same sentence and its
forfeit paragraph the same premise (review 10 of note 112, B1).

### B2. Rule 8's stub clause rests on rule 3 in lessons and tests, where rule 3 no longer applies

**Where.** §5 rule 8: "On the game's stub and fallback items, which 69 does not govern, the case cannot
arise: rules 3 and 4 offer nothing at kept = 1." Rule 3, as round 15 rewrites it: "This rule lands in
the guide with this note, and in lessons and tests only with `undo-lessons-tests`." Rule 7: there "rule
3 does not apply … before then". 3c, *The hand-written items*, makes the same argument ("F1 offers
nothing at kept = 1").

**The defect.** Rule 4 alone gives the stubs budget 1; it is F1 under rule 3 that offers nothing at
kept = 1. After the note passes, in lessons and tests U0 runs with the cap checked at submission, so a
stub still offers its commit at kept = 1, and all 15 take the same right commit again through `accepts`
(3c, review 9 check item 1; review 10 check 1). The case rule 8 says cannot arise does arise there, and
rule 8 gives no judgment for it. Round 14's rule 3 applied "in every mode", so the clause held; round
15's scoping of rule 3 removed its ground without amending rule 8 or 3c's paragraph.

**Live instance.** None today (the note is not adopted). At adoption, rule 8 would be stated for a case
the adopted rules leave open in lessons and tests.

**For a pass.** Scope rule 8's stub clause and 3c's paragraph as rule 3 is: in the guide with this
note, and in lessons and tests when `undo-lessons-tests` lands; until then say what the status quo does
with a second right commit on a stub (it is kept and the submission fails on the count, `session.ts`
`submit`), or that the case is left with the draft.

## Editorial findings

- **E1. F1 is called a component of the draft.** The status line ("What the budget counts and F1 are
  components of that draft in lessons and tests"), the round entry and the decision entry ("in lessons
  and tests the count and F1 are components of that draft"). The draft's A1 has three components, and
  the cap's form is none of them. 4e's *What the draft holds* gives the actual reason, which is right:
  "F1 bounds a run only through a count … So in lessons and tests the count and F1 land only when the
  draft lands". Say that in the three places ("F1 lands with the count, which is the draft's").
- **E2. `cap.kept_at_commit` is one flag per item, not per mode.** The closing paragraph of §5:
  "`cap.undo` for lessons and tests is not published, nor `cap.kept_at_commit` for them". `cap.undo`
  is per mode (rule 7's `cap.undo.guide = 0`), but `compile_items.ts` publishes one `cap` per item, and
  `durations.py` reads `cap.kept_at_commit` as one value for every mode (line 215). Once the note lands
  in the guide only, "kept at commit" holds in one mode and not the others. Say how it is published
  then (per mode, as `cap.undo`, or unpublished until the draft lands), since the Governs line names
  that field.

## Earlier rounds' findings

| Finding | Status at `fdc52dc0` |
|---|---|
| Review 28 B1, review 27 B1 (rule 3's count is the stopped draft's component) | Resolved in 4e, rules 3 and 7, the status line, the index row and the decision entry. Rule 8 still rests on the old scope (B2). |
| Review 28 E1 (the four status quos and their rows) | Resolved. |
| Review 28 E2, review 27 E1 (item 2's condition; the end condition) | Resolved. |
| Review 27 E2 (the question has no home) | Resolved: `research-candidates.md` entry 11 (`f98e95b1`). |
| Review 27 E3 (b names only the test leg) | Answered with a lesson switch term on a retake condition; its premise, that the practice item's failure fails the lesson, does not hold (B1). |
| Review 28 handed-on (entry 5's *Where*; the durations bullet) | The durations bullet records `2034d1fa`. Entry 5's *Where* still quotes the withdrawn interim; it is that entry's author's. |

## Live instances

None in what runs today. B1 changes what the note says a sourced range would settle. B2 is a rule that
would be adopted false for lessons and tests. E1 and E2 are text.
