# 110. Tries per commit site in every mode: undo and the test's cap

**Status:** research (Claude, 2026-11-30); in review. Governs: interfaces/src/engine/session.ts (undo, test commits); items.json cap.undo, cap.kept_at_commit. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** [Note 68](68-lesson-refusal-bound-resolution.md) §5
bounds the refusals of a lesson or guided session at three tries per
commit site. Two loops are still unbounded, and a third is open:

- **Undo, in every mode.** `Session.undo` is free and does not change
  the count of tries at a site. In any mode a player can commit, undo
  and commit again without end.
- **The test's cap** (68 §1 item 3, §4 item 3). A test keeps every
  commit. Its cap on kept commits (`item.budget`) is checked only at
  submit, and undo reopens it.

Durations review 2 measured both loops:

- in `test` mode, 500 wrong commits were kept and the item stayed open;
- 300 commit-then-undo pairs also left it open (D2);
- the durations thread found the same loop in a lesson, with right
  commits undone and made again.

Note 44 item 4 refuses unrestricted retries ("Unrestricted pauses,
retries within an item ... cannot support a hard wall-clock guarantee").
So `durations.py` refuses every item until the session bounds these loops
and publishes the bounds as `cap.undo` per mode and `cap.kept_at_commit`
(note 67 §4).

What does the session enforce?

## 1. What the governing texts settle

1. **Some bound must exist in every mode**, and be declared (note 44
   items 3 and 4; 68 §1 item 1). A test is charged too: scored items and
   reviews run in `test` mode, and they are priced from the same row
   (durations review 2, D2).
2. **The unit of a try is one response at one commit site** (68 §5). In
   each study 68 §5 cites, a try is one response to one question. A
   commit site is one trace step: `item.site(state, move)`, or the
   directed step `guide:<step>` in a guided walk.
3. **The value is three tries at a site** (68 §5). The studies count
   responses to a question, whatever happened to the earlier response.
4. **The session never commits a step for the player** (CLAUDE.md rule
   8). So a bound is reached either by ending the item or by declining an
   act, never by making a move for the player.
5. **A test gives no feedback on a commit's correctness**
   (brainstorm 07 §5, adopted by note 25: lessons
   and tests differ in feedback): the commit is kept. Nothing the session does at
   the bound may tell the player whether the commit was right.
6. **Marks come from the log** (theory 79 §2.2, decision 2026-11-26 "The
   session log marks each act on its actual inputs after a wrong commit
   in a test"). An undone wrong commit
   stays in the log with its mark. So undo can repair the state that is
   graded, but it never erases a mark.

## 2. Reading the undo loop under 1.2 and 1.3

After an undo, a commit at the same site is a further response to the
same question. Item 1.2 counts it as a try, and item 1.3 does not exempt
a response because an earlier one was withdrawn. So **every commit at a
site is one try there, accepted or refused, and an undo does not give the
try back**. This is 68 §5's own unit, applied to the act that 68 did not
consider. It is not a new choice. 68 counted refusals only because, in a
session without undo, the refusals are all the tries a site can take
beyond the one accepted commit.

Without undo, the reading gives back 68 §5 exactly. A site holds at most
one accepted commit, and after it no further act happens there. So the
tries at a site are its refusals, plus at most one accepted commit that
comes last. The third refusal is the third try, and it ends the item. If
the third try is accepted instead, it is the site's last act.

## 3. How a bound is reached (items 1.4 and 1.5)

At three tries, a site can be in one of two states:

- **Its last try was refused** (lesson or guide only). 68 §5 applies:
  the item ends, failed, and the corrective walk follows.
- **Its last try was accepted.** No further try may happen at that site.
  The only act that would lead to another is an undo of that commit. So
  **the undo is declined**, with a reason that names the bound ("No tries
  left at this step"). It says nothing about whether the commit was
  right. That satisfies 1.5, because the same answer is given for a right
  commit and a wrong one. It also satisfies 1.4, because declining makes
  no move. The other option, ending the item at the undo, would score a
  player who has made no fourth response. Item 1.3 counts responses, not
  requests to withdraw one, so ending is excluded.

The undo of a commit whose site still has tries left is allowed, as now.

**The test's cap on kept commits** (68 §1 item 3). A test fails at
submit when kept > budget (`session.ts` `submit`). A commit that would
make kept exceed the budget can only lead to that failure, unless it is
undone, and undoing it costs a try at its site. Declining that commit,
with a reason that names the cap, removes no outcome that could be
reached at submit, and it gives no feedback on correctness (1.5). So
**the session declines a test commit when kept = budget**. A declined
commit is not a try: the act was not made, and it is not a response.
This is `cap.kept_at_commit = true`.

## 4. The bounds this gives, per run

Write s for the number of distinct commit sites the item can offer, over
all its methods (decision 2026-11-30 "Every lesson and guide is bounded
at each commit site, over all methods"). In a guided walk, s_g is the
number of directed steps, `item.script.length`.

- **Tries** (commits made, accepted or refused): at most 3s; at most 3s_g
  in a guided walk.
- **Undos:** each undo withdraws an accepted commit. That commit's site
  must still have a try left after it, so it was the site's first or
  second try. So a site takes at most 2 undos, and a run at most 2s
  (2s_g in a guided walk). Published as
  `cap.undo = {lesson: 2s, guide: 2s_g, test: 2s}`.
- **Refusals** in a lesson stay at most 2s + 1 (68 §5 as amended).

Every run is finite, and its acts are bounded by these counts, so note
44's U and H are finite for every mode.

## 5. The rule

1. The session counts tries per commit site in every mode. A try is a
   commit, accepted or refused. Undo does not give a try back. Every mode
   needs `item.site` (a guided walk uses the directed step).
2. In a lesson or a guide, a refused try that leaves the site with no
   tries left (the third) ends the item, failed (68 §5).
3. An undo is declined when the commit it would withdraw was the third
   try at its site.
4. In a test, a commit is declined when kept = budget. It is not a try.
5. The compiler publishes `cap.undo = {lesson: 2s, guide: 2s_g, test:
   2s}`, `cap.kept_at_commit = true`, and `cap.tries_per_site = 3`, next
   to `refused_per_site` and `refused_in_lesson`.

**What would change it.** The rule rests on 68 §5's unit and value
(1.2, 1.3). A source that treats a withdrawn response as not a try, or
that shows a different try count fits a test (no feedback), would move
items 1 and 3. That is the same open end as 68 §5's: no study after the
third try.
