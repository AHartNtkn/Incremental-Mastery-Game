# 110. Bounding every act at a commit site: undo and the test's cap

**Status:** research (Claude, 2026-11-30); round 7, in review. §3
derives a finite budget, the submissions and the finished guide. It
derives that the cap binds no lesson of a conforming item, so the cap's
form is a test's alone, and that a test enforces it at commit by F1 or
F2, jointly with its undo option (68 §1 item 3), either keeping kept ≤
budget + 1. The pair is open (4a): every pair reveals a commit's
correctness before the verdict through the test's offers (L8), and rule
9 (α), derived from note 42 Q2 step 1, closes that once theory 69 §4
compiles. 2.5 derives that lessons and tests take one undo option and
the guide its own, and §4 that the guide takes no undo (U3). Undo in
lessons and tests is open: it ties on note 42 Q2 step 1's class through
the lesson. U0 and U4 are excluded. Governs:
interfaces/src/engine/session.ts (offers at a bound, undo, test commits,
submissions); interfaces/src/engine/compile.ts (a test's offers after a
wrong commit, rule 9); game/src/content/stub.ts and fallback.ts (rules 4
and 8); items.json cap.kept_at_commit, cap.done_after_act, cap.undo
(cap.tries_per_site only if U1 is taken for lessons and tests). Update
this line and the index row when it becomes a rule (CLAUDE.md, "How to
settle an open question" step 4).

**Round 2 is re-derived whole** (note 103 R2, method (b)). Round 1's rule
counted every commit as a try, read as 68 §5's unit. Both round-1 readers
showed that the reading is not in 68 §5's sources ([review
1](../reviews/theory/110-undo-and-test-tries-review-1.md) B2, [review
2](../reviews/theory/110-undo-and-test-tries-review-2.md) B1). They also
showed that the rule's bounds leak in tests and on hand-written items
(A B1, B B3), and that the acts it declined were themselves unbounded
(B B2). Nothing of round 1's rule is kept.

**Round 3 patches the named text** (note 103 R2, method (a)), answering
round 2 ([review 3](../reviews/theory/110-undo-and-test-tries-review-3.md),
reader A; [review 4](../reviews/theory/110-undo-and-test-tries-review-4.md),
reader B): 2.5 is quoted from the decision, and §4 runs per mode (A B1,
B B1); 3b is dropped (B B2); the lesson's submission joins §1 and §3 (B
B3); U4 is read against note 44 and excluded, so no ask is planned (A B2,
B B4); the extension resting on O'Hara and Payne is dropped with the
1998 claim (A B3).

**Round 4 re-derives 2.5, 3a, 3c and §4 whole** (note 103 R2, method
(b)), answering round 3 ([review
5](../reviews/theory/110-undo-and-test-tries-review-5.md), reader A;
[review 6](../reviews/theory/110-undo-and-test-tries-review-6.md), reader
B):
- the decision's "differing only in feedback after a move" is read, and
  undo per mode becomes an open input (B B2);
- 3a lists note 68's end-the-item form, and the cap's form is evaluated
  in 4a (B B1);
- §4's ties use note 42 Q2 step 1's declared class, as 68 §4 does, and
  each mode states its exit (A B1).

**Round 5 patches the named text** (note 103 R2, method (a)), answering
round 4 ([review 7](../reviews/theory/110-undo-and-test-tries-review-7.md),
reader A; [review 8](../reviews/theory/110-undo-and-test-tries-review-8.md),
reader B):
- 2.5 drops brainstorm 07 §5, which no decision adopts, and reads the
  decision alone. Acts offered at a state are the same in lessons and
  tests, and what follows an act may differ. So lessons and tests take
  one undo option, and the guide, which the clause does not name, takes
  its own (B B5).
- The cap's form is derived per mode. The split F1/F2 breaks equal
  offers. F2 in a lesson fails a right act, against the 2026-11-23
  decision. So F1 holds in lessons and tests, and the field means
  `budget` (A B1, B B1, A B3, B B4). (Withdrawn in round 6: 3c.)
- The test is evaluated inside the class (channel, observations, time),
  and the guide's walks are too (A B2, B B2).
- U1 joins the lesson's tie (B B3).

**Round 6 re-derives 3c, 4a and §4's test leg whole** (note 103 R2,
method (b)), answering round 5 ([review
9](../reviews/theory/110-undo-and-test-tries-review-9.md), reader A;
[review 10](../reviews/theory/110-undo-and-test-tries-review-10.md),
reader B):
- 3c lists every form a commit at kept = budget can take. No lesson
  state of a conforming item reaches one, so 2.5 does not bind the form,
  and round 5's three assignments are withdrawn. In a test, F1 and F2
  survive, and the rest are excluded with their sources (A B1, B B1).
- 4a compares F1 and F2 in a test. They give the same verdict on every
  run measured and differ in one unit mark against one commit's time.
  Note 42 Q3 values that trade from inputs not yet computed, so 4a is
  open.
- The test's undo leg is evaluated on what `blame.ts` observes, which
  differs by option. "The test alone would select U3" is withdrawn (A
  B2, B B2).

**Round 7 patches the named text** (note 103 R2, method (a)), answering
round 6 ([review
11](../reviews/theory/110-undo-and-test-tries-review-11.md), reader A;
[review 12](../reviews/theory/110-undo-and-test-tries-review-12.md),
reader B):
- 3c quotes 68 §1 item 3 whole, and 4a takes the test's cap form and
  undo as one setting, six pairs (A B1, B B1).
- 4a reads note 42 Q2 step 1's "corrective reveal" for each pair. F2's
  offer at the cap reveals, F1's reason reveals unless it is shown on
  every state at the cap, and below the cap every pair reveals through
  the step a wrong commit leaves open (L8). Rule 9 (α) closes L8, and
  4a stops at its measurement once 69 §4 compiles.
- 4a's mark-against-commit trade and its Q3 premise are withdrawn. 4d
  reads Q3's unit as a whole item and says what `review.ts` lacks (A B2,
  B B2).

## The question

[Note 68](68-lesson-refusal-bound-resolution.md) §5 bounds the refusals
of a lesson or guided session at three tries per commit site. What else
must the session bound, so that every run in every mode is finite (note
44 items 3–4 and its finiteness paragraph), and how?

## 1. The loops, measured

| | Loop | Mode | Where measured |
|---|---|---|---|
| L1 | commit, undo, the same commit again, without end | every mode | durations review 2 D2 (300 pairs in a test); the durations thread (a lesson) |
| L2 | a wrong commit kept in a test leaves its step offered (`compile.ts` `apply` writes `wrong`, not `done`), so the step takes further commits | test | durations review 2 D2 (500 kept); round 1, reader A B1 |
| L3 | the cap on kept commits is checked only at submit | test | `session.ts` `submit`; 68 §1 item 3 |
| L4 | a hand-written item's step stays offered after an accepted commit, and its budget is `Infinity` | every mode | round 1, reader B B3 (50 accepted commits at one site, in a lesson and in a test) |
| L5 | an act the session declines, made again | every mode | round 1, reader B B2 (round 1's own declines) |
| L6 | a lesson's failed submission, made again: `submit` ends only a test, and logs each press | lesson | round 2, reader B B3 (1,000 presses, the item open) |
| L7 | a guide's submission, made again: `submit` does not end a guide either | guide | round 3, reader A E3 (the game's runner bounds it: Done is enabled only once the walk is done, and its first press hands on) |
| L8 | a wrong commit in a test leaves its step offered and its dependents closed, while a right one closes its step and opens them, so the offers show each commit's correctness before the verdict | test | round 6, readers A B1 and B B1; 4a (m1 item 3; review 10 check 3) |

## 2. What the texts settle

1. **Every charged run is finite**, and the bounds are declared (note 44,
   the finiteness paragraph after item 4: "One must declare what time the model covers, including any
   bounds on those actions"; 68 §1 item 1).
2. **The session never makes a move for the player** (CLAUDE.md rule 8).
3. **A trace step is matched to one commit** (note 15 §7.16 rule 8,
   conformance; the compiler's site is that step, decision 2026-11-26 "A
   lesson item allows three tries at each commit site").
4. **Refusals.** In a lesson or a guided walk, three tries at a site, and
   the third refusal ends the item (68 §5). The unit and the value are
   sourced only for **tries after a refusal with its reason**. 68 §5
   extended them to the guided walk and said so.
5. **Lessons and tests offer the same moves.** The decision 2026-11-24
   "Interfaces never perform a step that is a skill" (Consequences):
   "lessons and tests offer the same moves and compute the same things,
   differing only in feedback after a move". (Round 5: brainstorm 07 §5's
   table is no longer cited. No decision adopts §5, the test round 3
   applied to 2.6. The decision is read alone.)
   - **What the sentence keeps equal.** Its subject is "lessons and
     tests", and it lets them differ "only in feedback after a move". So
     what a player can do at a state, the acts offered, is the same in a
     lesson and a test. What follows an act, its feedback and that
     feedback's consequence, may differ. A refused commit shows its
     reason and play continues in a lesson, while a test keeps the commit.
     A lesson's failed submission names the unmet requirement and play
     continues, while a test's ends the item. Each of these follows an act.
   - **Undo.** Whether undo is offered at a state is an act offered, not
     feedback after a move. So **lessons and tests take one undo
     option.** A4's second exit: the row's text decides the framing.
   - **The guide.** The sentence names lessons and tests, not the guided
     walk, so it does not bind the guide. The guide takes its own option.
   - **The cap.** The sentence compares the acts the two modes offer at
     a state, so it binds only at states both modes reach: at a state one
     mode never reaches there is nothing of the other's to compare. 3c
     finds that no state both modes reach at kept = budget offers a
     commit on a conforming item. So the sentence does not bind the
     cap's form, and a test's form is its own question (3c, 4a).
6. ~~**The guide.** "Stepping backward is free" (brainstorm 07 §8).~~
   (Round 3: no decision adopts this clause, so it is not a settled text;
   see §4e.)
7. **Marks come from the log** (decision 2026-11-26 "The session log
   marks each act on its actual inputs after a wrong commit in a test").
   An act stays in the log with its mark whatever happens to the state
   afterwards.

## 3. What is derived: every bound is a state with no act

**3a. The forms a bound can take.** Three forms keep a bound:
- **(F1) no act at the bound.** The session does not offer the act, and
  shows the reason without one. Nothing is logged.
- **(F2) the act at the bound ends the item.** The act is accepted,
  logged with its mark, and the item ends, failed. This is note 68 §1 item
  2's form for refusals ("the only bounded continuation after N refusals
  is to end the item"), and the session runs it for refusals today.
- **(F3) offer the act, then decline it.** Excluded: the declined act
  can be made again without end (L5).

F1 and F2 are both finite, make no move for the player (2.2), and depend
only on counts, so they show a right commit and a wrong one alike. Where
they differ, the choice between them is a decision (4a), not a
consequence of 2.1. Where only one of them is meaningful, it is used
without a choice: a submission (3e) and a finished guided walk (3f) have
no act to end, so they take F1.

**3b. (Dropped in round 3.)** Round 2 closed each site after a
standing commit in every mode. Its test clause cited texts that do not say
it (round 2, reader B B2). It also removed a correction the session allows
(a slip, then the right commit at the same step, passes within the
budget), and finiteness does not need it, because 3c stops repeated
commits at `budget`. Whether a test may re-commit at a site is part of
the open test question in §4.

**3c. The cap is enforced at commit; its form is a test's question.**
68 §1 item 3: "A test keeps every commit; its length is bounded by its
cap only if the cap is enforced at commit time and undo does not reopen
it". The undo clause joins the cap's form to the test's undo option
(4a). The cap is the item's
`budget`, the move budget of note 15 §7.9 item 4. With it an item's
success is the search and execution succeeding "by the deadline" (its
H_b), and a derived move is "forced exactly when d_m ≤ b < d₀". So a
state with more than `budget` kept commits is not a success, and
`session.ts` `submit` grades it a fail in every mode.

*What a commit at kept = budget can do.* The cases are a partition: the
commit is offered or not; if offered, kept or refused; if kept, play
continues or the item ends (failed, or graded on its state); if refused,
it is counted or not, or the item ends at once. That gives:
- (i) not be offered (F1);
- (ii) be kept, and play continues;
- (iii) be kept, and the item ends failed (F2);
- (iv) be kept, and the item ends graded on its state;
- (v) be refused with its reason and counted at its site under 68 §5;
- (vi) be refused and not counted (F3, excluded in 3a);
- (vii) be refused, and the item ends at once.

Two kept cases fall inside these (review 12 E1). The session withdrawing
an earlier commit to keep the count is a move made for the player,
excluded by 2.2. Kept with no further commit offered is (ii) followed by
F1 at budget + 1, that is (ii) with the cap moved.

*A lesson of a conforming item never reaches one.* A lesson keeps only
right commits. Each narrows `alive` to the methods that contain it
(`compile.ts` `apply`), so every kept commit is a step of every alive
method. `budget` is the longest method's length, so at kept = budget
every alive method has all its steps done. A further commit would be a
graded commit with no trace step, which note 15 §7.16 rule 5 rules out
("a graded commit with no trace step fails the gate"). The compiled
session neither offers nor takes one. 0 of 212 lesson states at kept =
budget offer a commit (review 10 check 2). The last right commit, made
again after the script, raises kept on 0 of 179 compiled items, in a
lesson or a test ([m1](110-measurements/m1-test-cap-forms.ts) item 3). So the six forms do the same thing in a
lesson of a conforming item: nothing, because no run reaches them.

The hand-written items do reach one. Both readers' counts hold, and
were measured again here (review 9's check, item 1). At budget 1, after
the right commit, 4 of the 15 (the rectangle stubs) still offer 144
commits, and all 15 take the same right commit again through
`accepts`. On the rectangle stubs, two of the offered commits are
accepted and lead to a passing state (review 10 check 1). That is an
admitted route with a graded commit that matches no trace step. So
these items fail rule 5, and the rule is not shaped to them. They are to
conform as a compiled item does: a step with a kept right commit takes
no further commit (rule 8, handed on).

*So 2.5 does not bind the form.* Every lesson state at kept = budget is
reached by a test making the same commits, and there the test offers no
commit either: 0 of 212 test states at kept = budget reached by right
commits offer one ([m1](110-measurements/m1-test-cap-forms.ts) item 1). A commit is offered at kept = budget only
in a test, after a wrong commit was kept, which a lesson never keeps
(68). So the states where the forms differ are reached by tests alone
(2.5, "The cap"). Round 5's three assignments, and any pairing of a
lesson form with a test form, compare offers at states a lesson never
reaches. They are withdrawn.

*A test.* Of the six:
- (v), (vi) and (vii) refuse a commit. A test "keeps every commit" (68
  §1 item 3), so they are not test forms.
- (ii) lets kept pass the cap with nothing done at commit, so the cap is
  not "enforced at commit time" (68 §1 item 3). It bounds the run only
  if some later count ends it, and then the same six apply at that
  count, with the cap moved. Excluded.
- (iv) grades a state with `budget` + 1 kept commits. With the cap in
  the grade, as note 15 §7.9 item 4's "by the deadline" puts it, that
  state fails, so (iv) is (iii). Without the cap in the grade, (iv)
  passes runs that did not succeed within `budget`. After one wrong
  commit at the first step, then the right commit and the script, 172
  of 179 compiled items reach `budget` + 1 kept commits on a passing
  state whose state at kept = budget failed ([m1](110-measurements/m1-test-cap-forms.ts) item 2). That is the
  item at budget b + 1, under which a derived move with d₀ = b + 1 is no
  longer forced (note 15 §7.9 item 4; gate G7). It is another item, not
  a form of this one's cap. Excluded.
- (i) F1 and (iii) F2 remain. Both enforce the cap at commit, close L2
  and L3, and keep kept ≤ `budget` + 1 (F1 keeps it ≤ `budget`). Which
  one is 4a.

Round 5 excluded F2 by the 2026-11-23 decision "Assessment is honest,
not gentle (and not harsh)", because on the hand-written items F2 ends
an item failed after a right commit. On a conforming item that case
does not arise in a test either. With any number of wrong commits, 0 of
31,558 test states at kept = budget pass and offer a commit (review 12
check 1, exhaustive; [m1](110-measurements/m1-test-cap-forms.ts) item 1b
found 0 of 452 with at most one, and review 11 check 2 0 of 680 with at
most two). So that exclusion is withdrawn with the items it rested on.

**3d. A finite budget.** The session refuses to start an item whose
`budget` is not finite. Without that, 3c bounds nothing (L4: the
hand-written items declare `Infinity`). The game's stub and fallback items
make one commit each, so their budget is 1. With it, a test takes at
most `budget` + 1 commits under either form (3c), and a lesson takes no
commit past `budget` once the items conform (3c, rule 8), which closes
L4.

**3e. The submissions.** A failed submission in a lesson names the unmet
requirement and leaves the item open: the submission is the act, and
naming the requirement while play continues is its "feedback after a
move" (2.5, first bullet).
`item.grade` is a function of the state, so a submission at a state that
no act has changed since the last failed one gives the same verdict
again. So the session offers Done in a lesson only when a kept commit or
an undo has been made since the last failed submission. A refused commit
leaves the state as it was, so it does not count. That removes no
verdict, and it shows a right state and a wrong one alike, because it
depends only on whether the state changed. Submissions are then at most
the kept commits plus undos plus one (closes L6). An item the session
has ended (a third refusal) is no longer a
submission, and rule 6 does not govern it. Its failed verdict is handed on
by the runner's Done, in a lesson and in a guide alike (session review 1;
`ItemRunner.tsx`, 539ea78). In a guide that has not ended, Done is offered
only once the walk is done, and its first submission ends the item
(closes L7). A test keeps
its one submission. Where a lesson's passing submission ends the item,
the session ends it, as a test's does.

**3f. What 3a to 3e bound, with undo set aside.** Write s for the
distinct commit sites over all of an item's methods, and s_g for a guided
walk's directed steps.

- Kept commits are at most `budget` in a lesson and `budget` + 1 in a
  test (3c; F1 keeps a test to `budget`).
- Refusals in a lesson are at most 2s + 1 (68 §5 as amended).
- A guided walk's moves are at most s_g accepted, plus 2s_g + 1 refused.
  Once the walk is done, it offers no commit (3a; round 1, reader A E1).
- Submissions are at most the kept commits plus undos plus one (3e).

**What 3a to 3e leave open** is undo. Each
undo withdraws a kept commit and lowers kept, so with undo free every
bound above can be run again without end (L1).

## 4. Undo: the guide's derived, lessons' and tests' open

The declared class for every learner quantity below is note 42 Q2 step
1's: "An encoding during the example or during practice and its feedback
initializes the unit at $S_0$. Allow any probability of encoding at
either opportunity, including zero or one and dependence on the first
practice record." Then: "Make any further teaching or corrective reveal
after the verdict. Thus immediately before scoring, the new unit is
either absent or fresh at $S_0$, and both classes persist through the
remaining unaided attempts in this profile." 68 §5 narrowed it for the
practice item by a sourced range (i)–(iii) on tries after a refusal with
its reason, "otherwise free, as in note 42". That range constrains only
refused tries. The laws used below turn on undos, so they stay inside it.
(Note 46 R3: a minimax only over a declared range.)

**4a. The test's cap form and undo, jointly.** 68 §1 item 3 reads, whole:
"A test keeps every commit; its length is bounded by its cap only if the
cap is enforced at commit time and undo does not reopen it". The cap's
form and the test's undo are one setting there. So a test's options are
pairs: F1 or F2, with U1, U2 or U3 (U0 and U4 are excluded, 4c). That
makes six pairs (note 105 R5 (c)).

*The constraint the class carries.* Note 42 Q2 step 1: "Make any further
teaching or corrective reveal after the verdict. Thus immediately before
scoring, the new unit is either absent or fresh at $S_0$, and both
classes persist through the remaining *unaided* attempts in this
profile." The class, and the 0.028 certificate over it, hold for scored
attempts that stay unaided until the verdict. A display before the
verdict that depends on whether a commit was right tells the player that
a commit was wrong. With any act that can follow it, a re-commit or an
undo, the attempt is then aided: that is a corrective reveal before the
verdict. So a pair is inside the class only if nothing the test shows
before the verdict depends on whether a commit was right.

*What the pairs reveal, measured.*
- **F2 at the cap.** At kept = budget, F2 offers a commit on failing
  states and on no passing one. 31,327 of 31,327 failing states at kept
  = budget offer one, and 0 passing states do (review 12 check 1, any
  number of wrong commits). So F2's offer is a reveal there, under every
  undo option. Under U1 or U2 the player can undo instead of committing:
  from 172 of 172 such states, undo and the script pass (review 12 check
  2; review 11 check 1a).
- **F1 at the cap.** Under F1 nothing is offered at kept = budget, on
  either kind of state. Its reason reveals nothing if it is shown on
  every state at kept = budget alike. It reveals what F2's offer does if
  it is shown only where a commit is withheld. That answers whether F1
  with undo is a correction shown before the verdict (reviews 11 B1 and
  12 B1): it is one when its reason is shown on failing states alone, and
  not otherwise. To stay in the class, F1 shows its reason on every state
  at kept = budget.
- **Below the cap, in all six pairs (L8).** A wrong commit is written to
  `wrong`, not `done` (`compile.ts` `apply`). So its step stays offered,
  and the steps that depend on it stay closed, since `enabled` asks every
  dependency to be in `done`. A right commit closes its step and opens
  its dependents. Measured in a test: after a right commit, its step
  takes no further commit on 0 of 179 compiled items (m1 item 3). After a
  wrong commit at the first step, the right commit at that step is taken
  on all 179 (review 10 check 3, U3b). So whether a step closes, and
  whether the next one opens, shows each commit's correctness before the
  verdict. With a re-commit (every pair) or an undo (U1, U2), the slip is
  then corrected.

*So no pair is inside the class as the session runs today*, and the six
cannot be compared on the class until L8 is closed. That fixes what the
test's offers must do. After a commit, whether its step stays offered,
and whether the steps after it open, must not depend on whether the
commit was right. Two ways meet that:
- (α) a step with a kept commit takes no further commit, right or wrong,
  and the steps after a wrong commit open on its value;
- (β) a step stays offered after any commit, right ones included.

(β) takes a second commit at a step whose first commit was right. On a
route that then passes, that is "a graded commit with no trace step"
(note 15 §7.16 rule 5), as rule 8 found at the cap. So (β) is excluded,
and (α) is the test's offer rule (rule 9). Opening the steps after a
wrong commit on its value needs each step's result computed from its
actual inputs. The decision 2026-11-26 "The session log marks each act
on its actual inputs after a wrong commit in a test" records that this
is not yet compiled ("theory 69 §4 not yet compiled").

*What is left of the pairs under (α).* Undo is offered after right and
wrong commits alike, so it reveals nothing. F1, with its reason shown on
every state at kept = budget, reveals nothing. F2's offer at kept =
budget reveals only if, under (α), a commit there is offered on failing
states alone, and that cannot be measured until 69 §4 compiles. Where
(α) leaves no commit offered at kept = budget, the two forms are the
same, and the pairs reduce to the undo option (4d). Where it leaves one,
the forms differ by that commit's mark, and in time by one commit
against one Done: F2 ends the run with the commit, and F1 with the Done
it then needs (review 12 B2). So 4a stops at an open input (A2): the
test's offers under (α), which compiling 69 §4 makes measurable. Round
6's comparison, one mark against one saved commit valued by note 42 Q3,
is withdrawn. It held only under U3, and it missed the Done.

Until then a price may assume only what both forms keep: kept ≤
`budget` + 1, and a Done to end the run under F1.

**4b. The framing.** Lessons and tests take one undo option between
them, and the guide its own (2.5).

**4c. The undo options.**
- **U0, status quo:** undo is free and unbounded. Excluded by 2.1.
- **U1, round 1:** every commit is a try, and an undo gives none back.
- **U2:** an undo does not touch the tries at its site, and a site takes
  at most u undos (u ≥ 1).
- **U3:** no undo.
- **U4:** undo is free, and its time is declared outside note 44's U and
  H. Excluded by note 44's text, as round 3 derived. Item 1: "Expand the
  published task protocol into its possible executions." Item 2: "Use one
  count per kind of commit", so the re-commit after an undo is counted.
  The finiteness paragraph after item 4: "Unrestricted pauses, retries
  within an item, or unbounded reading times cannot support a hard
  wall-clock guarantee." Q3's certificate needs every summand to bound
  its execution. So U4 has U0's runs, and A4's second exit excludes it
  with U0. No ask is built.

**4d. Each option against the declared class.**
- **The guide.** The game runs two walks (`Card.tsx`). One is the worked
  example before the practice item. The other is "Show me how" after a
  failed scored item. "Show me how" is "corrective reveal after the
  verdict", outside both opportunities, so no law in the class makes
  encoding depend on it. In the worked example, the class allows any
  probability of encoding, and it names dependence only on "the first
  practice record". The class names the dependence it allows:
  "including zero or one and dependence on the first practice record".
  The first practice record comes after the example, and no other
  record is named, so a law that makes the example's encoding depend on
  the walk's own record is not one the class declares. So in the class no law makes
  encoding depend on undo in either walk. The options then differ only in
  time, and U3 is cheapest (note 44's U and H). **The guide takes U3**
  (A4's second exit). If a source later gives the example's encoding a
  dependence on its own record, the worked example's leg reopens.
- **Lesson and test together.**
  - *Lesson.* A wrong commit is refused and never kept (68), so an undo
    withdraws a right commit. Its one use is to return and take another
    method after a right commit narrowed `alive`. The class lets encoding
    depend on the practice record. For U2 with each finite u, a law that
    encodes only on a record holding more than u undos at one site never
    holds the node. U3 meets a law that encodes only on a record holding
    at least one undo. U1 meets a law that encodes only on a record that U1
    cannot produce, one with a re-commit after an undo that did not spend
    a try. U1 also yields records that U2 never does, so U2 does not
    dominate U1 in the class (round 4, reader B B3). Every option's worst
    case is "never held".
  - *Test.* In the class, encoding is fixed before scoring and persists
    through it, so undo acts on a test through the verdict, what
    `blame.ts` observes, and time. The options differ in what is
    observed. `outcomeOf` reads the log only on a failed item; on a pass
    it observes success on every component, whatever the log marks. A
    slip the player notices can be withdrawn under U2 and the item
    passed. Under U3 it stays, and under F1 it spends a slot. Measured
    on the 179 compiled items with one wrong commit at the first step:
    U2 then the script passes all 179 and observes every unit right; U3
    with the right commit at the same step passes 7, and on 172 marks a
    unit wrong and leaves components unobserved (review 10 check 3;
    review 9 found the same on the fixture). Round 5's "`blame.ts` reads
    the same failure under every option" is false, and is withdrawn.

    Under (α) (4a) the offers no longer reveal. What is left between the
    undo options is the player's own noticing: a slip the player notices
    can be withdrawn under U1 or U2, and it stays under U3. In note 42 Q2
    step 2's model, an item whose scored bits all read wrong whatever
    the units is the channel's mode s, and one whose bits all read right
    is g. So a slip noticed and withdrawn moves weight out of s. Both are
    declared at most 0.10 "for this interface", and the 0.028
    certificate holds uniformly over that range. Each undo option makes
    a different interface, and no source declares how s or g depends on
    it. The measurement above shows that dependence at work, with L8's
    reveal added, since U2 withdraws slips that U3 records.

    If every option's s and g stay in the declared range, the options'
    worst cases on the verdict are equal. They then differ in the law of
    what a scored item leaves observed, and in time, where U3 is
    cheapest. Note 42 Q3 values "the improvement in the scheduler's next
    decision from seeing the review", and "If one review is already
    assigned, require at least one whole item". Here each undo option
    gives the same whole item a different observation law, so what is
    compared is the value of seeing one whole item under one law against
    another. That is a whole item, Q3's unit (review 12 B2).
    `game/src/core/review.ts` computes Q3's value on the engine's model,
    but it lacks two things for this comparison (review 11 B2). It takes
    each unit's outcome as its recall, with no channel g and s. And it
    values a learned node's maintenance policy (note 41 eq. (3)), while a
    lesson's scored item decides a pass or a fail (note 42 Q2 step 3). So
    the test leg stops at two inputs (A2): s and g as functions of the
    undo option, a learner quantity, and Q3's value for a scored item's
    pass-or-fail decision, a computation on the planner.
  - *Together.* The options' worst case over both legs is the lesson's,
    "never held" for every option. Maximin and minimax regret tie every
    option, whatever the test leg's values, so the test leg is never
    reached by the objective. This is A4's first exit (infinite or tie), as in 68 §4.

**4e. What is missing.** For the lesson leg, as 68 §4 named for N: a
narrower declared range, with a stated source, for one learner quantity,
namely how the practice item's encoding depends on whether the player
may withdraw a right commit and switch method. With it, the lesson leg
may stop tying. The test's pairs then need three inputs:
- the test's offers under (α), measurable once 69 §4 compiles (4a);
- how the channel's s and g depend on the undo option, a learner
  quantity (4d);
- note 42 Q3's value for a scored item's pass-or-fail decision, a
  computation on the planner that `review.ts` does not yet make (4d).

The learner quantities are research Claude does (CLAUDE.md rule 9), not
asks. Until then undo in lessons and tests stays as it is (U0), and
`durations.py` refuses every item, which is the right state under 2.1
(note 67 §4).

## 5. The rule so far (§3)

1. No act is offered and then declined (F3 is excluded). A bound with
   no act to end takes F1: it shows the reason and logs nothing.
2. (Dropped in round 3: was one standing commit per site.)
3. A lesson of a conforming item takes no commit at kept = budget (no
   state reaches one, 3c). In a test the cap is enforced at commit, by F1
   or F2, jointly with the test's undo option (4a, open), so kept commits
   are at most budget + 1. F1 shows its reason on every state at kept =
   budget alike. `cap.kept_at_commit` is published when 4a settles. Until
   then a price may assume kept ≤ budget + 1, and a Done to end the run
   under F1.
4. The session refuses an item whose budget is not finite. The game's
   stub and fallback items declare budget 1.
5. A guided walk that is done offers no commit.
6. In a lesson, Done is offered only when a kept commit or an undo has
   been made since the last failed submission. In a guide that has not
   ended, Done is offered only once the walk is done. A passing submission
   ends the item in every mode (`cap.done_after_act = true`). An item the
   session has ended is outside this rule.
7. A guided walk offers no undo (U3, 4d): `cap.undo.guide = 0`.
8. Every item conforms to note 15 §7.16 rule 5 at the cap: a step with a
   kept right commit takes no further commit. The compiled items do
   (3c). The game's stub and fallback items are to (3c).
9. In a test, a step with a kept commit takes no further commit, right or
   wrong, and the steps after a wrong commit open on its value (α, 4a).
   Whether a step closes or the next opens then shows nothing of a
   commit's correctness before the verdict (note 42 Q2 step 1). It needs
   theory 69 §4 compiled.

`cap.undo` for lessons and tests is not published until §4 is settled. `cap.tries_per_site`
exists only if U1 is taken for lessons and tests. Round 1's rule ("every commit is a
try") is no longer live elsewhere: the durations builder retired it from
their decision, note 67 §4 and `durations.py` (`2bd350ba`).

**What would change it.** 3c rests on 2.5 binding only at states both
modes reach, on 68 §1 item 3 (a test keeps every commit, and its cap is
enforced at commit), on note 15 §7.9 item 4 (the budget is part of the
item's success) and on rule 5 (a commit at a done step has no trace
step). 4a and rule 9 rest on reading note 42 Q2 step 1's "corrective
reveal after the verdict" as forbidding any display before the verdict
that depends on a commit's correctness, and on rule 5 excluding (β). A
conforming item with a passing test state at kept = budget that offers a
commit would reopen 2026-11-23's exclusion of F2 there. 3e rests on `grade` being a
function of the state. The guide's U3 rests on the class naming only the
first practice record as a dependence of encoding.
