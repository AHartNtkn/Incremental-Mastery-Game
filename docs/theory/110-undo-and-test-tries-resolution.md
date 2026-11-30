# 110. Bounding every act at a commit site: undo and the test's cap

**Status:** research (Claude, 2026-11-30); round 2, in review. §3 is
derived and settles how every bound is built and the test's cap. §4
leaves one decision open, how undo is bounded, and names the two inputs it
waits on. Governs: interfaces/src/engine/session.ts (offers at a bound,
undo, test commits); items.json cap.kept_at_commit, cap.undo,
cap.tries_per_site. Update this line and the index row when it becomes a
rule (CLAUDE.md, "How to settle an open question" step 4).

**Round 2 is re-derived whole** (note 103 R2, method (b)). Round 1's rule
counted every commit as a try, read as 68 §5's unit. Both round-1 readers
showed that the reading is not in 68 §5's sources ([review
1](../reviews/theory/110-undo-and-test-tries-review-1.md) B2, [review
2](../reviews/theory/110-undo-and-test-tries-review-2.md) B1). They also
showed that the rule's bounds leak in tests and on hand-written items
(A B1, B B3), and that the acts it declined were themselves unbounded
(B B2). Nothing of round 1's rule is kept.

## The question

[Note 68](68-lesson-refusal-bound-resolution.md) §5 bounds the refusals
of a lesson or guided session at three tries per commit site. What else
must the session bound, so that every run in every mode is finite (note
44 item 4), and how?

## 1. The loops, measured

| | Loop | Mode | Where measured |
|---|---|---|---|
| L1 | commit, undo, the same commit again, without end | every mode | durations review 2 D2 (300 pairs in a test); the durations thread (a lesson) |
| L2 | a wrong commit kept in a test leaves its step offered (`compile.ts` `apply` writes `wrong`, not `done`), so the step takes further commits | test | durations review 2 D2 (500 kept); round 1, reader A B1 |
| L3 | the cap on kept commits is checked only at submit | test | `session.ts` `submit`; 68 §1 item 3 |
| L4 | a hand-written item's step stays offered after an accepted commit, and its budget is `Infinity` | every mode | round 1, reader B B3 (50 accepted commits at one site, in a lesson and in a test) |
| L5 | an act the session declines, made again | every mode | round 1, reader B B2 (round 1's own declines) |

## 2. What the texts settle

1. **Every charged run is finite**, and the bounds are declared (note 44
   item 4: "One must declare what time the model covers, including any
   bounds on those actions"; 68 §1 item 1).
2. **The session never makes a move for the player** (CLAUDE.md rule 8).
3. **A trace step is matched to one commit** (note 15 §7.16 rule 8,
   conformance; the compiler's site is that step, decision 2026-11-26 "A
   lesson item allows three tries at each commit site").
4. **Refusals.** In a lesson or a guided walk, three tries at a site, and
   the third refusal ends the item (68 §5). The unit and the value are
   sourced only for **tries after a refusal with its reason**. 68 §5
   extended them to the guided walk and said so.
5. **Lessons and tests offer the same moves.** They differ in feedback,
   worked examples and problem choice, and "never differ in which moves
   are offered" ([brainstorm
   07](../brainstorm/07-composing-skill-interfaces.md) §5, adopted by note
   25).
6. **The guide.** "Stepping backward is free" (brainstorm 07 §8).
7. **Marks come from the log** (decision 2026-11-26 "The session log
   marks each act on its actual inputs after a wrong commit in a test").
   An act stays in the log with its mark whatever happens to the state
   afterwards.

## 3. What is derived: every bound is a state with no act

**3a. The form.** At a bound, the session offers no act that the bound
forbids. It does not offer the act and then decline it. A declined act is
itself an act the player can make again (L5). A state with no act has
nothing to repeat. So this is the only form under which 2.1 holds for the
acts at the bound. It needs no choice. It also keeps 2.2 (no move is made
for the player), and it shows a right commit and a wrong one alike,
because what is offered depends only on counts. The session shows the
reason ("All N moves are used", "This step is done") without an act.
Nothing is logged, because nothing is done.

**3b. One standing commit per site, in every mode.** By 2.3, a site holds
at most one commit that stands, meaning kept and not undone. So the
session does not offer a commit at a site that holds a standing commit:

- In a lesson, a standing commit is a right one, and compiled items
  already close the step (`enabled`). Nothing changes for them.
- In a test, a kept wrong commit now stands at its site, so the step is
  not offered again (closes L2). That is what "the commit is kept"
  (brainstorm 07 §5) says. A further commit at the site would be a second
  response to the same step, which is a retry. A test gives no retry.
  The steps that consume the wrong product then wait. Theory 79 §2.2
  means them to run on the wrong product, and the compiled offers cannot
  do that yet (theory 69 §4 is not compiled). That is the compiler's open
  gap, and it is not a reason to reopen the site: until the gap closes, a
  test with a kept wrong commit can still be submitted, and it fails.
- A hand-written item's site closes after its commit, as a compiled
  item's does (closes L4's commits). The session builds this from
  `item.site`, so it holds for every item and is not left to `enabled`
  (session review 1 S1; note 56).

**3c. The test's cap at commit.** In a test at kept = `budget`, the
session offers no commit (closes L3). A commit past the cap could only
fail at submit. Not offering it removes no verdict the player could
reach. It does remove the mark such a commit would leave in the log
(2.7), and that mark would have been a mark on an act past the cap,
which the item cannot score (round 1, reader A E2). This is
`cap.kept_at_commit = true`.

**3d. A finite budget.** The session refuses to start an item whose
`budget` is not finite. Without that, 3c bounds nothing (L4: the
hand-written items declare `Infinity`). The game's stub and fallback items
make one commit each, so their budget is 1.

**3e. What 3a to 3d bound, with undo set aside.** Write s for the
distinct commit sites over all of an item's methods, and s_g for a guided
walk's directed steps.

- Standing commits are at most s.
- Refusals in a lesson are at most 2s + 1 (68 §5 as amended).
- A test's commits are at most min(s, budget).
- A guided walk's moves are at most s_g accepted, plus 2s_g + 1 refused.
  Once the walk is done, it offers no commit (3a; round 1, reader A E1).

**What 3a to 3e leave open is undo, and only undo.** Each undo withdraws
a standing commit and reopens its site, so with undo free every bound in
3e can be run again without end (L1).

## 4. Open: how undo is bounded

**4a. The options.** Each must be the same in a lesson and a test (2.5).

- **U0, status quo:** undo is free and unbounded. Excluded by 2.1.
- **U1, round 1:** every commit is a try, and an undo gives none back.
  Dominated by U2 on 68 §5's range. A right commit undone and a later miss
  spend a site's tries on acts the range says nothing about, and can end
  the item one sourced try short (round 1, reader A B2). U2 never does
  this.
- **U2:** an undo does not touch the tries at its site, and a site takes
  at most u undos (u ≥ 1, the same u in every mode, and per directed step
  in a guided walk).
- **U3:** no undo of a commit in any mode. The guide's "stepping
  backward" (2.6) shows the earlier steps' goals and directions again,
  without withdrawing a commit.
- **U4:** undo is free, and the time of an undo, with the act that
  re-makes what it withdrew, is declared outside the time note 44's U and
  H cover. Note 44's last sentence of item 4 lets the model declare what
  it covers.

**4b. Evaluating them.**

- **In a lesson**, every standing commit is right (68; 3b), so an undo
  can only withdraw a right commit. Refusals with reasons already give
  try-and-see at a site. No text gives the withdrawal of a right commit a
  use. One source bears on it. O'Hara and Payne (1999), "Planning and the
  user interface: the effects of lockout time and error recovery cost",
  *International Journal of Human-Computer Studies* 50(1), 41–59
  (doi:10.1006/ijhc.1998.0234), put an implementation cost on the undo
  operator alone (Exp. 1, slide-jump puzzle). That cost gave "more
  planning and shorter solution lengths". O'Hara and Payne (1998), *Cognitive
  Psychology* 35(1), 34–70 (doi:10.1006/cogp.1997.0676), found that
  practice under a high cost per move improved later performance on the
  low-cost interface in the same domain (Exp. 3). Within that range,
  cheap undo does not add learning. So in a lesson, U3 ≥ U2 on learning,
  and U3 < U2 on U and H. This extends the range from a costly undo to no
  undo, and it is stated as such.
- **In a test**, an undo withdraws a kept commit, right or wrong, with no
  feedback. This is answer changing. Kruger, Wirtz and Miller (2005),
  "Counterfactual thinking and the first instinct fallacy", *Journal of
  Personality and Social Psychology* 88(5), 725–735, found that answer
  changes on exams go from wrong to right about twice as often as from
  right to wrong. Under 3b, U3 removes answer changes from tests, so a
  player who would have corrected a slip fails the item instead. U2 with
  u = 1 keeps one change per site, the case those studies count. U2's
  cost is at most s more commits and s undos per run.
- **U4** costs nothing in learning in either mode, and nothing in tries.
  Whether note 44's guarantee survives such a declaration is a question
  about the time model, not about learners.

**4c. Why this does not decide.** Because of 2.5, a lesson and a test take
one option between them. U3 is best in a lesson and loses in a test
(answer changes). U2 keeps the test's changes, at a cost in a lesson.
Neither source puts the test's gain and the lesson's loss in one unit,
and note 46's objective needs them in its unit (recall, through the pass
rate of note 42's protocol) to compare. So A4 leaves U2 against U3
unseparated, on a learner quantity. As in 68 §4, that is research Claude
does: a sourced range for how often a test answer change turns a fail
into a pass, against the time it adds. It is not a question for the
researchers (CLAUDE.md rule 9). U4 against both is separated by one
procedure question: may note 44's U and H leave out a player's own acts
that return the run to a state it has already been in, as they leave out
time the player does not spend on the task? That question is well
defined and procedural, so it goes to the researchers through
`procedure/ask.py` (decision 2026-11-30 "A question a well-defined
question can settle goes to the researchers").

**4d. Until 4 is settled**, undo stays as it is (U0). `durations.py`
refuses every item, which is the right state under 2.1 (note 67 §4). §3
can land now. It removes L2 to L5, and leaves L1 as the one named open
loop.

## 5. The rule so far (§3)

1. At a bound the session offers no act. It shows the reason and logs
   nothing.
2. In every mode, a site holding a standing commit offers no further
   commit there.
3. In a test at kept = budget, no commit is offered
   (`cap.kept_at_commit = true`).
4. The session refuses an item whose budget is not finite. The game's
   stub and fallback items declare budget 1.
5. A guided walk that is done offers no commit.

`cap.undo` and `cap.tries_per_site` are not published until §4 is
settled.

**What would change it.** 3b rests on 2.3 (one commit per trace step) and
on brainstorm 07 §5's "the commit is kept". A text that gives a test a
retry at a step would reopen it. 3c rests on submit's failure past the
cap.
