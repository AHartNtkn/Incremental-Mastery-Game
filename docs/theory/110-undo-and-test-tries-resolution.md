# 110. Bounding every act at a commit site: undo and the test's cap

**Status:** research (Claude, 2026-11-30); round 10, in review. §3
derives a finite budget, the submissions and the finished guide, and,
under theory 69 §4's offers, the cap's form: no commit at kept = budget
in every mode (F1), with its reason shown on every state there, so kept
≤ budget. F2 is excluded by note 15 §7.9 item 4 (an item's success is
its H_b event, read on the last state at or under the cap). 4a derives
that with F1 the test's (form, undo) pairs reduce to the undo option.
Under 69 §4, given the acts made, nothing a test shows before the
verdict depends on the checker's verdict. The ports' sorts still close a
consuming step after a wrong value of another sort, on 18 to 31 items
(m3). That is legitimate under 69 §1, and the note records what it does
if that reading fails. §4 derives **no undo in any mode (U3)**. In the
guide the options differ only in time (`ask.py` draft `undo-guide`, A4
separated). In lessons and tests (draft `undo-lessons-tests`, A4
separated), a budget that an undo gives back fails §7.9 item 4's
deadline, which excludes U1 and U2. U0 is infinite. Among the options
whose budget counts commits made, U3 is at least as good under the
worst-case value and under minimax regret, and strictly better in bias.
Governs: interfaces/src/engine/session.ts (offers at a bound, undo,
test commits, submissions); game/src/content/stub.ts and fallback.ts
(rule 4); items.json cap.kept_at_commit, cap.done_after_act, cap.undo
(0 in every mode). Update this line and the index row when it becomes a
rule (CLAUDE.md, "How to settle an open question" step 4).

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

**Round 8 re-derives 3c, 4a and rules 3, 8 and 9 whole** (note 103 R2,
method (b)), answering round 7 ([review
13](../reviews/theory/110-undo-and-test-tries-review-13.md), reader A;
[review 14](../reviews/theory/110-undo-and-test-tries-review-14.md),
reader B):
- 3c derives under theory 69 §4, the decided offer rule, quoted. Under
  it, acts are offered at a passing state at kept = budget on 169 of 172
  items (m2), so F2 fails a success within the budget and is excluded
  by the 2026-11-23 decision. A test takes F1, and by 2.5 a lesson does
  too (A B2, B B1).
- 4a: with F2 out, the pairs are F1 with each undo option. 69 §4 items
  1 and 3 close every channel through the offers, including the `alive`
  channel review 13 found. Rule 9, (α) and (β) are withdrawn (A B1, B
  B1, B B2).

**Round 9 patches the named text** (note 103 R2, method (a)), answering
round 8 ([review 15](../reviews/theory/110-undo-and-test-tries-review-15.md),
reader A; [review 16](../reviews/theory/110-undo-and-test-tries-review-16.md),
reader B):
- The undo decisions are built with `procedure/ask.py`, and the tool
  records their exits: `docs/ask-drafts/undo-lessons-tests.json` (A1–A4,
  first exit, a tie) and `docs/ask-drafts/undo-guide.json` (A1–A4,
  separated, U3). 2.5's framing is a reading of a decided text, not a
  construction exit, and the test leg takes no A2 stop (B B1).
- 3c derives F2's exclusion from note 15 §7.9 item 4, as (iv)'s, and
  states that under F1 no act is made at the cap, so 69 §4 item 3's
  open question does not arise there (A B1, B E4).
- 4a words the class's condition on the checker's verdict and records
  the sort channel, measured on all items (m3), with what it does to the
  undo comparison if its reading fails (A B2, B E2).
- F1 is shown to meet both halves of 69 §1, with the budget as a
  published parameter of the task (A E1, B E3). Rule 8's stub clause is
  dropped (A E2, B E6). (iv)'s witness is stated under 69 §4 (B E7).
  Theory 69 §4 item 1 keeps only a pointer to this note (A E1, B E5).

**Round 10 patches the named text** (note 103 R2, method (a)), answering
round 9 ([review 17](../reviews/theory/110-undo-and-test-tries-review-17.md),
reader A; [review 18](../reviews/theory/110-undo-and-test-tries-review-18.md),
reader B):
- The draft `undo-lessons-tests` is rebuilt with `ask.py` and now stops
  at A4's second exit. A2 adds note 15 §7.9 item 4 (`deadline`), note 75
  §2 (bias at each policy's own gain) and note 68 §5 (bias counts attempt
  time). A1 splits the decision into what undo allows and what the
  budget counts, adding the options review 18 found missing, and U2 is
  declared a family (B E2). A4 derives three results. A budget that an
  undo gives back fails the deadline, so U1 and U2 are out (B B1). The
  bias level decides among the rest (A B1). U3 is at least as good under
  the worst-case value and under minimax regret, and strictly better in
  bias. 4c, 4d, 4e and §5 follow.
- 3c reads H_b on the last state at or under the cap, and its undo
  clause now cites 4d (A E1, B E1). m3 probes whole numbers, which every
  producing field takes, and counts the parts it binds: the channel is
  on 18 to 31 items (A E2, B E3). The R5 citation is moved (B E4).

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
| L8 | today's test offers show each commit's correctness: a wrong commit leaves its step offered and its dependents closed, and a right one closes its step, opens its dependents and narrows `alive`, which removes the other methods' steps | test | round 6, readers A B1 and B B1; round 7, reader A B1 (the `alive` channel); 4a (reviews 13 and 14). The step and `alive` channels close by compiling theory 69 §4. The dependents' channel survives it through the ports' sorts on 31 items (m3; review 15 B2), legitimate under 69 §1 (4a) |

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
     option.** This is read from the decision's text, as the other
     bullets are. It is not an exit of the ask construction, and no
     construction runs for it.
   - **The guide.** The sentence names lessons and tests, not the guided
     walk, so it does not bind the guide. The guide takes its own option.
   - **The cap.** The sentence compares the acts the two modes offer at
     a state, so it binds at states both modes reach: at a state one mode
     never reaches there is nothing of the other's to compare. Under
     theory 69 §4 a lesson's state at kept = budget offers acts and is
     reached by a test too, so the sentence makes the lesson's form
     follow the test's (3c).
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
commits at `budget`. (Round 8: under theory 69 §4, whether a place
takes another act is its template's pick and drop law, set by the
translate stage (69 §5), and it reads the display, where a right and a
wrong product both sit (69 §4 item 3). So no rule here closes a site,
and round 7's rule 9, which did, is withdrawn; 4a.)

**3c. The cap's form, under the decided offer rule.** 68 §1 item 3: "A
test keeps every commit; its length is bounded by its cap only if the
cap is enforced at commit time and undo does not reopen it". The cap is
the item's `budget`, the move budget of note 15 §7.9 item 4. With it an
item's success is the search and execution succeeding "by the deadline"
(its H_b), and a derived move is "forced exactly when d_m ≤ b < d₀". So
a state with more than `budget` kept commits is not a success, and
`session.ts` `submit` grades it a fail in every mode. The undo clause
("undo does not reopen it") is met only by an undo that does not give
the cap back. With undo, the deadline counts the commits a run makes,
not those still kept (4d). §4 takes U3, under which no undo is made, so
kept commits and commits made are the same.

*The offer rule.* Theory 69 §4 is the rule for compiled items (decision
2026-11-26 "Compiled items take their offers from the display; until
then the gate report says so"), "in every session mode". Item 1:
"Offers are computed from the display. At each state, for each step type
on the item's palette, the item offers every legal binding of visible
carriers to the type's input ports. A binding is legal when the
template's pick and drop law and the ports' declared sorts allow it. …
No offer depends on the traces or on which method is alive." Item 2: "An
act is correct exactly when its binding and response equal an enabled
step of a method still alive. Every other act is wrong." Item 3: "A wrong
act sets the product it expresses … In a test it stays: later acts may
bind it … In a lesson or guided walk the product is shown, then the
registered treatment applies." This section derives under that rule.
Today's compiler offers the enabled trace steps of alive methods
instead (69 §2), which the gate report states; what carries over to it is
said where it matters.

*What a commit at kept = budget can do.* The cases are a partition: the
commit is offered or not; if offered, kept or refused; if kept, play
continues or the item ends (failed, or graded on its state); if refused,
it is counted or not, or the item ends at once. That gives seven:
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

*Acts are offered at kept = budget, on passing states.* Under 69 §4 item
1 an act's binding is offered while its carriers are visible and its
template's law allows it. Grade 4's laws are stored as data
(`translation.json` `conventions.laws`). Twelve templates pick the
ports in any state and drop on no place that must be empty (the option
chips, the number board and the fields). A script step of such a
template keeps its own binding legal to the end, since its inputs are
givens or committed products, which stay visible (a right one by `display`, a wrong one by item 3), and they fit
its ports. 172 of 179 compiled items have a script as long as their
budget, so the script's end is a passing state at kept = budget. On 169
of those 172, a script step's template is of that kind, so 69 §4 offers
an act at a passing state at kept = budget ([m2](110-measurements/m2-display-offers-at-cap.ts)).
169 is a lower bound: m2 counts only templates that pick the ports, and
place-drop's binding also stays legal (review 15 E3). The rule's forms are
therefore not idle in either mode.

*A test.* Of the seven:
- (v), (vi) and (vii) refuse a commit. A test "keeps every commit" (68
  §1 item 3), so they are not test forms.
- (ii) lets kept pass the cap with nothing done at commit, so the cap is
  not "enforced at commit time" (68 §1 item 3). It bounds the run only
  if some later count ends it, and then the same seven apply at that
  count, with the cap moved. Excluded.
- (iv) grades a state with `budget` + 1 kept commits. With the cap in
  the grade, as note 15 §7.9 item 4's "by the deadline" puts it, that
  state fails, so (iv) is (iii). Without the cap in the grade, (iv)
  passes runs that did not succeed within `budget`. After one wrong
  commit at the first step, then the right commit and the script, 172 of
  179 compiled items reach `budget` + 1 kept commits on a passing state
  whose state at kept = budget failed ([m1](110-measurements/m1-test-cap-forms.ts) item 2, today's offers). That
  is the item at budget b + 1, under which a derived move with d₀ = b + 1
  is no longer forced (note 15 §7.9 item 4; gate G7). It is another item,
  not a form of this one's cap. Under 69 §4 the same run is offered
  wherever the first step's template is open: its binding stays legal
  after the wrong act, and the right response is another act at it.
  Whether its end state passes then turns on what the grade reads beside
  a wrong product, which 69 §4 item 3 leaves to the compiler; wherever it
  passes, the exclusion reads as above (review 16 E7). Excluded.
- (iii), F2, ends failed every run that acts at kept = budget. Note 15
  §7.9 item 4 defines an item's success with its budget: "H_b the chance
  the search and execution succeed by the deadline". So whether a run
  succeeded is settled by the grade of its last state at or under the
  cap (kept ≤ `budget`), and nothing after the deadline enters it. (Read
  instead as "a passing state was reached by the deadline", a run that
  passes below the cap and then breaks its state would pass. That reading
  changes what the grade reads, under every form alike. It does not
  separate F1 from F2, since F2 still fails the runs that pass at the cap
  and then act; reviews 17 E1 and 18 E1.) That is how (iv) is
  excluded below: grading the state after `budget` + 1 kept commits
  scores another item's event. F2 scores "H_b, and no act at kept =
  budget". On the 169 items of m2 a run can pass at kept = budget and
  then act, and there F2 fails a run whose H_b has occurred. So F2
  scores another event than the item's success, and it is excluded as
  (iv) is. Two texts agree. A test "is graded at submit" on its state (69
  §4 item 3), and `grade` is a function of the state (3e). On the 7 items
  whose script is shorter than the budget, a test can pass below the cap
  and act after it, and its verdict is then the grade of its state, while
  under F2 the same act at the cap is decided by the count alone (review
  16 E4). (Round 8 sourced this exclusion to the decision 2026-11-23
  "Assessment is honest, not gentle (and not harsh)". Its text does not
  say whether an act after the success is part of what is demonstrated,
  review 15 B1, so it is not the source.) What the act at the cap would
  set does not enter the exclusion: under F1 no act is made at kept =
  budget, so 69 §4 item 3's open question there (does a second product
  on a finished step's carrier replace the first or sit beside it?) does
  not arise at the cap. Below the cap it arises under every form alike,
  and the compiler's account of 69 settles it.
- (i), F1, remains. Under F1 the run's verdict is the grade of its last
  state at or under the cap, which is the item's H_b event. F1 shows its reason
  on every state at kept = budget alike, passing or failing, so the
  reason shows nothing of correctness (4a). F1 withholds every offer at
  kept = budget, which 69 §4 item 1 would otherwise make. 69 §1 states both
  halves of its test: "An offer set is legitimate if it can be computed
  from the public display and the instrument conventions alone. It is a
  guard if computing it needs to know which act is correct." F1 needs the
  count of the player's own kept commits and the budget. `compile.ts` computes the budget from the traces (the
  longest method's length), as it computes the layout from them, once,
  when the item is compiled. In play it enters as a parameter of the task:
  "the stopping rule is part of the task specification" (68 §1 item 1),
  and note 44 item 1 prices "the published task protocol", with "the
  success, failure and continuation branches of the stopping rule". So
  F1's offers read a published number, not the traces, and F1 meets both
  halves. (The game's runner does not show the budget today, review 16
  E3; handed on in §4e.) 69 §4 item 1's offers are an item's offers before
  its stopping rule ends them.

So **a test takes F1**, and kept ≤ `budget` in a test. This carries over
to today's offers: there, a commit at kept = budget is offered only on a
failing test state (31,327 of 31,327 failing, 0 passing; review 13's
rerun of review 12 check 1, which counts both), so F1 removes only those
offers and with them the reveal 4a finds in F2.

*A lesson.* A lesson keeps only right commits, and each narrows `alive`
to the methods that contain it (`compile.ts` `apply`). `budget` is
the longest method's length, so at kept = budget every alive method has
all its steps done. Under 69 §4 item 2 every further act is then wrong,
so a lesson keeps no commit past `budget` under any form. Whether such
an act is offered is where the forms differ: F1 offers none, and (v)
offers it, shows its product, refuses it and counts it. The lesson state
at kept = budget is reached by a test making the same commits, and 69
§4's offers do not depend on the mode ("in every session mode"). So 2.5,
which binds at states both modes reach (2.5, "The cap"), makes the
lesson offer what the test offers there. The test takes F1, so **a lesson
takes F1** too. It fails no lesson on a right act: at kept = budget the
lesson's state passes, and its Done remains (3e). Under today's offers
nothing is offered at a lesson's kept = budget anyway (0 of 212 lesson
states, review 10 check 2), so F1 changes no lesson there.

*The hand-written items.* At budget 1, after the right commit, 4 of the
15 (the rectangle stubs) still offer 144 commits, and all 15 take the
same right commit again through `accepts` (review 9 check item 1;
review 10 check 1; both counts hold). F1 offers nothing at kept = 1, and
the session refuses a commit it does not offer (rule 3), so these items
take no commit past their budget either. A second right act at a done
step is judged wrong under 69 §4 item 2 on a compiled item. On a
hand-written item, which 69 does not govern, the case cannot arise:
its budget is 1 (rule 4) and nothing is offered at kept = 1.

*The guided walk.* Every accepted commit is the directed one, and the
walk offers nothing once done (3f), so the cap does not bind there.

**3d. A finite budget.** The session refuses to start an item whose
`budget` is not finite. Without that, 3c bounds nothing (L4: the
hand-written items declare `Infinity`). The game's stub and fallback items
make one commit each, so their budget is 1. With it, F1 (3c) keeps
every mode to `budget` commits, which closes L4.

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
its one submission: note 42 Q2 steps 2 and 3 score each whole item once
("On each scored item draw a fresh, independent channel mode"; "Score two
whole items"), so a scored item gives one verdict. Where a lesson's passing submission ends the item,
the session ends it, as a test's does.

**3f. What 3a to 3e bound, with undo set aside.** Write s for the
distinct commit sites over all of an item's methods, and s_g for a guided
walk's directed steps.

- Kept commits are at most `budget` in every mode (3c).
- Refusals in a lesson are at most 2s + 1 (68 §5 as amended). Under 69
  §4, s counts the commit sites "that the act's step type and binding
  name" (item 3), which the display's finitely many carriers bound, so s
  stays finite; it is larger than the trace steps' count today's items
  use.
- A guided walk's moves are at most s_g accepted, plus 2s_g + 1 refused.
  Once the walk is done, it offers no commit (3a; round 1, reader A E1).
- Submissions are at most the kept commits plus undos plus one (3e).

**What 3a to 3e leave open** is undo. Each
undo withdraws a kept commit and lowers kept, so with undo free every
bound above can be run again without end (L1).

## 4. Undo: none in any mode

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

**4a. The cap's form and the test's undo, jointly.** 68 §1 item 3 joins
them ("enforced at commit time and undo does not reopen it"), so a
test's options are pairs, each one setting of both (note 105 R5 (a)): a
form with an undo option (4c; 4d excludes all but U3). 3c excludes F2 in a test by note 15 §7.9
item 4, whatever the undo option, since its exclusion turns on runs that
pass at kept = budget and does not use undo. So the pairs are F1 with
each undo option, and they differ only in the undo option. What remains
is whether any pair shows a commit's correctness before the verdict.

*The constraint the class carries.* Note 42 Q2 step 1: "Make any further
teaching or corrective reveal after the verdict. Thus immediately before
scoring, the new unit is either absent or fresh at $S_0$, and both
classes persist through the remaining *unaided* attempts in this
profile." The class, and the 0.028 certificate over it, hold for scored
attempts that stay unaided until the verdict. The verdict is the
checker's: 69 §2 item 1 calls the traces "the checker's private
knowledge", and 69 §4 item 2 makes them decide which act is correct.
Note 42 Q2 step 2 declares the channel's g and s "for this interface", so
what the interface does with the player's acts under its published
conventions is part of the item the certificate covers. A reveal is
what the session adds to that: a display that passes on what the
checker found. So **a pair is inside the class if, given the acts the
player made, nothing the test shows before the verdict depends on the
checker's verdict.** (Round 8 worded it as depending "on whether a commit
was right". Read literally, that fails under 69 §4 too, since the display
shows the wrong product itself; review 16 E2.)

*Under 69 §4 the condition holds.* Item 1 computes the offers from the
display, and "No offer depends on the traces or on which method is
alive". Item 3 has a wrong act set "the product it expresses … as a
correct product would", and in a test "it stays: later acts may bind
it". So the display is a function of the acts made, and the offers are a
function of the display and the laws. 69 §1 says when such an offer set
is legitimate: "An offer set is legitimate if it can be computed from the
public display and the instrument conventions alone. It is a guard if
computing it needs to know which act is correct." The laws are
instrument conventions, "published before candidates" (note 15 §7.18
rule 6: "one-drag templates (pick, drops, snap and rounding, displayed
effects), field templates (language, editor, parse)"), and the ports'
sorts come from a published signature (§7.10 item 3, "Keys come from a
published signature. Give sorts, …"). So given the acts, nothing in the
offers reads the checker's verdict. F1's reason is shown on every state
at kept = budget alike (3c), and undo is offered after right and wrong
commits alike. **Every pair (F1, U) is then inside the class**, and the
joint choice reduces to the undo option, 4d. 69 §1's test and the class's
condition are separate statements (review 15 B2); the first is what
shows the second here, because what the offers read is the display and
the published conventions, and the checker's verdict is in neither.

*The sort channel (review 15 B2).* Legality reads values. Grade 4's
`law_grammar` binds "one visible carrier per input port of the step
type, each holding a value of the port's declared sort (productions.py
PORTS, construct.fits on the values)". So a producing template whose
language holds values of several sorts can leave a consuming step
unoffered after a wrong value of another sort, while the right value
opens it. Measured on all 179 compiled items
([m3](110-measurements/m3-sort-channel.ts)): 183 (consumer, input) pairs,
on 31 items, are fed by an answer-field, relation-field or equation-field
product. On all 183 the right value fits the consumer's port, and a probe
of another sort ("1/2", "apple" or "x=1") does not. Not every probe is
in every producing template's language (review 17 E2). Whole numbers as
typed ("7", "0", "1000000"), which every one of the three fields takes,
close 35 pairs on 18 items (relation-field 31 on 16, answer-field 4 on
2): there a port takes a narrower sort than "a number", such as a
relation word. So this part of L8's second channel survives 69 §4 on at
least 18 and at most 31 items. A product's parts are carriers too, and
their number can depend on the value. Of the 183 pairs, 133 on 29 items
bind a part, and only the answer- and relation-field make products whose
number of parts varies. m3 scans both, so any channel through the parts
lies on the same 31 items (review 18 E3). Under the condition above
neither is a reveal. The
consumer's closure is computed from the player's own value and the
published sorts, and it does not read the checker's verdict: a wrong
value of the port's sort opens the consumer as the right one does.

*If that reading fails.* Suppose "corrective reveal" covers any display
that depends on a commit's correctness through what the player typed,
or the sorts are not shown to the player and so count as private. Then
the sort channel is a reveal on those 31 items, and on them no pair is
inside the class as stated. What it does to the undo comparison:
- under U1 and U2 (which 4d excludes), a player whose next step does
  not open can withdraw the value and enter another;
- under U3 they can enter another at the same binding where the field's
  law allows a further act (the field templates pick their ports in any
  state). Whether that act replaces the wrong product or sits beside it
  is 69 §4 item 3's open question.

So the channel acts under U1 and U2, and under U3 as far as 69 leaves
re-entry open. §4 takes U3. Under it a re-entry is a further commit made,
and on the 172 items whose script is as long as the budget no run with a
further commit passes. The channel does not reach a lesson, where a wrong
commit is refused and no wrong product stays (review 18). 4d's decision
rests on the lesson leg's laws and on time, so the channel does not
change it. On the test leg it is a property of 69 §4's offers with grade
4's sorts, and the compiler's account of 69 carries it (handed on in §4e).

*Today's offers reveal, through three channels (L8).* Until the compiler
follows 69 §4, a test's offers show each commit's correctness:
- a wrong commit is written to `wrong`, not `done` (`compile.ts`
  `apply`), so its step stays offered, while a right one closes its step
  (review 14 check A: after 2,318,382 wrong commits the step is still
  offered after all, after 2,107,191 right commits after none);
- the steps that depend on a wrong commit stay closed, since `enabled`
  asks every dependency to be in `done`, while a right commit opens them
  (a step opens after 0 wrong commits and after 1,240,369 right ones, on
  97 items; same check);
- a right commit narrows `alive` and a wrong one does not, so a right
  commit removes the other methods' steps from the offers (review 13
  check 1 (c): 1,750 pairs on 27 items).

These are the guards 69 §2 items 1, 2 and 4 found ("Withholding other
methods' steps after a commit is a guard"; a wrong response "leaves
nothing visible, so a later step cannot bind it"). The first and third
close by compiling 69 §4, and the second does except for the sort channel
above. None is closed by a rule here. Round 7's rule 9 restated two of
them on trace steps, which 69 §4 item 1 forbids as an offer rule (review
14 B1), and missed the third (review 13 B1). It is withdrawn, with its
(α) and (β) and the exclusion of (β) by rule 5.

*The time side.* F1 ends a run that reaches kept = budget with a Done,
which F2 would not need (review 12 B2). With F2 excluded, that Done is
part of every F1 run, and a price counts it.

**4b. The framing.** Lessons and tests take one undo option between
them, and the guide its own (2.5).

**4c. The undo options.** Each option sets what undo allows and, when
it allows any, what the item's budget counts (the draft
`undo-lessons-tests`, A1). The guide's draft keeps round 3's list (U0 to
U4) and its own component, since the walk has no cap to reopen (3f).
- **U0, status quo:** undo is unbounded, and the budget counts kept
  commits, so an undo gives the cap back. Infinite, excluded by 2.1.
- **U1, round 1:** every commit is a try at its site, and an undo gives
  none back; the budget counts kept commits.
- **U2:** a site takes at most u undos (u ≥ 1, a family); the budget
  counts kept commits.
- **U3:** no undo. Kept commits and commits made are the same.
- **U5, U6, U7 (review 18 B1's missing option):** undo as in U0, U2 or
  U1, with the budget counting the commits made, so an undo does not
  give the cap back. **U5′, U6′, U7′:** the same, with the undos counted
  too.
- **U4:** undo is free, and its time is declared outside note 44's U and
  H. Excluded by note 44's text, as round 3 derived. Item 1: "Expand the
  published task protocol into its possible executions." Item 2: "Use one
  count per kind of commit", so the re-commit after an undo is counted.
  The finiteness paragraph after item 4: "Unrestricted pauses, retries
  within an item, or unbounded reading times cannot support a hard
  wall-clock guarantee." Q3's certificate needs every summand to bound
  its execution. So U4 has U0's runs. The draft `undo-lessons-tests`
  excludes its value at A1 with that source. The draft `undo-guide`
  evaluates it as infinite.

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
  time, and U3 is cheapest (note 44's U and H). **The guide takes U3.**
  The construction's A4 exit "separated" is recorded by `ask.py` in
  [`docs/ask-drafts/undo-guide.json`](../ask-drafts/undo-guide.json)
  (A1–A4); the derivation decides, so no ask is built. If a source later gives the example's encoding a
  dependence on its own record, the worked example's leg reopens.
- **Lesson and test together.** The draft
  [`docs/ask-drafts/undo-lessons-tests.json`](../ask-drafts/undo-lessons-tests.json)
  (A1–A4, rebuilt in round 10) holds the derivation, and `ask.py`
  records its exit: A4's second exit, separated. In outline:
  - *What the budget counts.* Note 15 §7.9 item 4 makes an item's
    success H_b, "the search and execution succeed by the deadline",
    under "a move or time budget b". A deadline bounds the run, its
    search and its execution, and an undone commit was executed: the
    decision 2026-11-24 "Skill tests use declarative dragging by default"
    logs every drop "as a named move with its time". 68 §1 item 3 says
    the same of a test's cap: "its length is bounded by its cap only if
    the cap is enforced at commit time and undo does not reopen it". So
    a budget that an undo gives back is not the deadline. On 172 of 179
    items a test run passes with `budget` + 1 commits made: a wrong
    commit at the first step, its undo, then the script (review 18,
    check 1). So U1 and U2 (every u) are excluded in a test, as F2 and
    (iv) are in 3c, and in a lesson by 2.5. This is the reading 3c's F2
    exclusion uses. `session.ts`'s "the cap counts these; undo is free"
    stated the other one with no source (review 18 B1). Whether the
    deadline also counts the undos themselves is not needed: U3 is ranked
    above both readings' options.
  - *The rest are finite.* With the budget counting commits made, an undo
    withdraws a kept commit, and kept ≤ commits made ≤ budget. So a run
    makes at most `budget` undos.
  - *U3 against each made-cap option M.* The class lets encoding depend
    on the practice record. The player's acts are not a declared
    quantity, so the range covers every sequence of acts the item
    offers, as 68 §4's laws ranged over refusal records. One law (L+)
    encodes only on a record holding an undo: M, with a player who
    undoes, holds the node, and U3 never does. Another (L−) encodes only
    on a record with none: U3 holds the node, and M, with that player,
    never does. An undo is a timed move counted in U and H, and commits
    made are at most `budget` under both, so an attempt under U3 takes no
    longer than under M, and strictly less where M's player undoes.
    - *Worst-case value.* For every option the worst law leaves the node
      never held, so gain is equal (review 17 B1). At equal gain the
      objective compares bias, each policy's relative to its own gain
      (note 75 §2), and bias counts attempt time ("Bias is node-days
      held, less the time spent on attempts", 68 §5). M's worst case
      includes a player who undoes, so U3's worst value is larger in
      bias. Round 9's "the most negative attainable" bias centred both
      on one gain, which note 75 §2 rejects. It is withdrawn.
    - *Minimax regret* (the form the decision 2026-11-26 "A lesson item
      allows three tries at each commit site" applied to this class).
      Each option's largest gain regret is one node, U3's at L+ and M's
      at L−. In the bias term, paired across L+ and L−, M's regret is at
      least U3's: the holding option's attempt is cheaper at L− (no undo),
      and the never-held option's attempts dearer (with undos). So U3's
      largest regret is at most M's, and smaller by the undos' time.
  - *The test leg.* In the class a scored item cannot encode the unit
    (note 42 Q2 step 1), so the worst case and the largest regret, which
    are set at laws where the node is never held, are untouched by it.
    Under a made cap, on the 172 items whose script is as long as the
    budget, an undo leaves fewer than `budget` commits for the script, so
    it never turns a slip into a pass there. The slip stays in the log
    with its mark under every option (2.7). So the test leg's channel
    s and g, and Q3's value, which rounds 6 to 9 named as missing, do not
    enter the decision.
  - **Lessons and tests take U3, no undo** (`cap.undo.lesson =
    cap.undo.test = 0`). Under either reading of note 46 R3's "minimax
    over a declared range" that the project has applied to this class
    (the worst-case value; minimax regret, 68 §5), U3 is at least as good
    as every option that meets the rows, and strictly better in bias.

**4e. What is missing.** Nothing for the undo decision. If a source
later gives the practice item's encoding a declared dependence on undo
(a narrower range than note 42 Q2 step 1's class, as 68 §5 gave for
refusals), the comparison in 4d is rerun on it. Handed on: the
compiler's account of 69 §4 carries the sort channel (4a). The game's
runner (`ItemRunner.tsx`) does not show the budget that F1 reads as a
published parameter (3c). `session.ts` offers undo today in every mode,
so `durations.py` refuses every item until §5's rules are implemented,
which is the right state under 2.1 (note 67 §4).

## 5. The rule (§3 and §4)

1. No act is offered and then declined (F3 is excluded). A bound with
   no act to end takes F1: it shows the reason and logs nothing.
2. (Dropped in round 3: was one standing commit per site.)
3. In every mode, at kept = budget no commit is offered, and the session
   refuses one made there through a typed entry (F1, 3c). F1 shows its
   reason on every state at kept = budget alike. So kept commits are at
   most budget (`cap.kept_at_commit = true`, meaning that bound), and a
   run that reaches it ends with a Done.
4. The session refuses an item whose budget is not finite. The game's
   stub and fallback items declare budget 1.
5. A guided walk that is done offers no commit.
6. In a lesson, Done is offered only when a kept commit or an undo has
   been made since the last failed submission. In a guide that has not
   ended, Done is offered only once the walk is done. A passing submission
   ends the item in every mode (`cap.done_after_act = true`). An item the
   session has ended is outside this rule.
7. No mode offers undo (U3, 4d): `cap.undo` is 0 for the guide, the
   lesson and the test. So kept commits and commits made are the same,
   and the budget of rule 3 counts both.
8. An act at a step already done is wrong. On a compiled item this is
   69 §4 item 2 (it is on no enabled step of an alive method). On the
   game's stub and fallback items, which 69 does not govern, the case
   cannot arise: rules 3 and 4 offer nothing at kept = 1. (Round 9: the
   clause that judged it there by a gate's route search is dropped, since
   no trace or gate exists for those items; reviews 15 E2 and 16 E6.)
9. (Withdrawn in round 8: L8 and the other channels through the offers
   are closed by compiling theory 69 §4, items 1 and 3, not by a rule
   here; 4a.)

`cap.tries_per_site` is not published: U1 is excluded (4d). Round 1's rule ("every commit is a
try") is no longer live elsewhere: the durations builder retired it from
their decision, note 67 §4 and `durations.py` (`2bd350ba`).

**What would change it.** 3c rests on theory 69 §4 as the offer rule
(and on grade 4's stored laws, which make an act legal at a passing
state at kept = budget on at least 169 of 172 items), on 2.5 binding at
states both modes reach, on 68 §1 item 3 (a test keeps every commit, and
its cap is enforced at commit and not reopened by undo), and on note 15
§7.9 item 4 (an item's success is its H_b event, read on the last state
at or under the cap). That excludes F2 and (iv) and, with undo, every
budget an undo gives back (U1, U2). F1 meets 69 §1 because the budget is
a published parameter of the task (68 §1 item 1; note 44 item 1). 4a
rests on reading note 42 Q2 step 1's "corrective reveal after the
verdict" as a display that, given the player's acts, depends on the
checker's verdict. The sort channel (m3, 18 to 31 items) is no reveal
under that reading. If the reading fails, it is one on those items, and
it reaches only the test leg. U3 in lessons and tests rests on the class
leaving encoding free in its dependence on the practice record, on bias
counting attempt time at equal gain (note 75 §2; 68 §5), and on an undo
being a timed move. A declared range under which undo raises encoding
would reopen it. 3e rests on `grade` being a function of the state. The
guide's U3 rests on the class naming only the first practice record as a
dependence of encoding.
