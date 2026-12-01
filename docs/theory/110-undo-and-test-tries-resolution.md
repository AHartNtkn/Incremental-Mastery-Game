# 110. Bounding every act at a commit site: undo and the test's cap

> **Partly superseded 2026-12-01** by decision "No limits on tries or undo
> inside a lesson or walkthrough": rule 7 (no undo in the guide) and rule 3's
> bound at commit in the guide are withdrawn, because they existed only to
> make note 44's worst-case minutes finite, which nothing reads now. Rules 4
> and 6 stand.


**Status:** resolution (Claude, 2026-11-30); adopted after round 18 (reviews 35 and 36 passed; decision 2026-12-01 "Note 110 adopted: the guide is bounded at commit with no undo; lessons and tests keep the status quo until the undo draft lands"). In lessons and tests the draft `undo-lessons-tests` stays stopped at A2's exit. §3
derives a finite budget, the submissions and the finished guide, and,
under theory 69 §4's offers, the cap's form: no commit at the cap in
every mode (F1), with its reason shown on every state there. F2 is
excluded by note 15 §7.9 item 4 (an item's success is its H_b event,
read on the last state at or under the cap). With undo offered, a
budget counting kept commits fails the deadline, so it counts accepted
commits (which accepted count is the undo draft's); a commit a lesson
refuses is bounded by 68 §5 instead (4d). 4a derives that with F1 the test's (form, undo)
pairs reduce to the undo option, since under 69 §4, given the acts made,
nothing a test shows before the verdict depends on the checker's
verdict. The ports' sorts still close a consuming step after a wrong
value of another sort, on at most 31 items (m3). That is legitimate
under 69 §1, and the note records what it does if that reading fails.
§4: the guide takes no undo (U3; `ask.py` draft `undo-guide`, A4
separated). In lessons and tests (draft `undo-lessons-tests`), a budget
that an undo gives back fails §7.9 item 4's deadline, which excludes U1,
U2 and U8, and U0 is infinite. U3 and every option whose budget counts
accepted commits tie at the gain level of minimax regret, the form
adopted for this class. Whether the regret's second level is defined at
unequal gain has two readings in the sources (review 21 B1), so the
draft stops at A2's exit. What the budget counts is a component of
that draft, and F1 bounds a run only through a count, so in lessons and
tests both land only with it; the note's passing lands them in the
guide, and rules 4 and 6 in every mode (in lessons and tests rule 4's
budget bounds a stub run only once the count lands). Meanwhile the status quo runs, excluded, as note 105 R8 brief 5
says: free undo (U0), the cap checked at submission, Done retried with
no act between, stubs with no budget, each failing note 44 item 4 by a
loop of §1. `durations.py` refuses every item until the undo decision for
lessons and tests lands (decision 2026-12-01 "Interim item bounds
withdrawn: the status quo runs (note 105 R8)"; 4e).
Governs: interfaces/src/engine/session.ts (offers at a bound, undo,
test commits, submissions); game/src/content/stub.ts and fallback.ts
(rule 4); items.json cap.kept_at_commit (per mode, guide true),
cap.done_after_act, cap.undo (guide 0); the decisions 2026-11-24 "Skill tests use declarative
dragging by default" (its "moves undone") and 2026-11-26 "The session log
marks each act on its actual inputs after a wrong commit in a test" (its
"Undo restores the state …"), which a no-undo rule would leave idle in
the modes it covers (4d); note 68 §4 item 1, whose two halves the
adopting commit strikes (4d, "Note 68 §4"; struck 2026-12-01).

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

**Round 10 is labelled method (a)** (note 103 R2), after round 9's (a),
against R2's alternation (review 20 B3). It patched 3c and 4a and
rewrote 4c, 4d and the draft whole, so its children mix both methods;
M14 should leave it out or count it as labelled. It answered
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

**Round 11 re-derives the budget's count, 4c, 4d, 4e and rules 3 and
7 whole** (note 103 R2, method (b)), answering round 10 ([review
19](../reviews/theory/110-undo-and-test-tries-review-19.md), reader A;
[review 20](../reviews/theory/110-undo-and-test-tries-review-20.md),
reader B):
- What the budget counts is derived for every kind of commit: accepted
  commits, kept or later undone. A lesson's refused commits are not
  counted, by the decision on three tries (A B1).
- Lessons and tests: under minimax regret, the form the project adopted
  for this class, U3 and every accepted-cap option tie. Bias is not
  compared at unequal gain (note 75 §2), so round 10's paired bias terms
  are withdrawn. The draft stops at A4's first exit, as note 68 §4 did,
  and 68 §4's worst-case half is recorded there against note 75 §2 (B
  B1).
- The test leg: on 12 items a slip, its undo and a shorter method pass
  within the budget, and the test leg is shown not to change the
  largest regret (B B2).
- The guide covers the corrective walk (A E4). A1 adds the per-item
  bound (A E1, B E1). m3's lower bound was a probe artefact: at most 31
  items (A E2). The deadline cites "moves undone" and note 25 C4 (c), and
  the durations paragraph is read as the engine's (B E2, E3). Cancelling
  a drag is not undo (B E4). The idle undo clauses read zero only where
  undo is 0 (B E5).

**Round 12 patches the named text** (note 103 R2, method (a)),
answering round 11 ([review
21](../reviews/theory/110-undo-and-test-tries-review-21.md), reader A;
[review 22](../reviews/theory/110-undo-and-test-tries-review-22.md),
reader B):
- 4d: note 75 §2 defines each policy's bias at its own gain, so the
  regret's second level has a reading in which it is defined at unequal
  gain. The two readings are recorded, and the draft stops at A2's exit
  (A B1). 68 §4's two halves both rest on the centring 75 §2 rejects.
- 3c, rule 3 and 4e: the count's choice between accepted commits and
  accepted commits with undos is left to the undo decision. What runs in
  lessons and tests is the interim U3 of the decision 2026-11-30
  "Interim item bounds while note 110 is open", stated as not derived,
  with its cost (B B1).
- 4d adds the player's acts as one state under every option (note 112
  §3), what an accepted-cap undo does in a lesson (A E5), and the units
  of the equal-gain and test-leg sentences (A E3, B E4). 4e names the
  two learner quantities of note 112. L8 and 4a are brought to round
  11's result (A E2, B E1). The drafts' C4 disposals and the durations
  row are restated (A E1, A E4), and `undo-guide` adds the per-item
  bound (B E2). The Governs line names 68 §4 item 1 (A E6, B E3).

**Round 13 re-derives 4e's "What runs" whole** (note 103 R2, method
(b)), answering round 12 ([review
23](../reviews/theory/110-undo-and-test-tries-review-23.md), reader A,
editorial only; [review 24](../reviews/theory/110-undo-and-test-tries-review-24.md),
reader B), after the revert of 2026-12-01 restored both verdicts:
- The interim no longer claims to rest on note 44 item 4 and domination
  alone. The adopted texts say the excluded status quo runs at a stopped
  draft. The interim is placed by the route notes 109 and 111 research,
  it is named as their instance, and it holds only as far as they rule on
  it (B B1).
- 4d's equal-gain and test-leg sentences count the test leg's bias term
  (B E1). The cost names the laws on the kept record (A E2, B E2). 4e
  item 2 says a per-state range would settle either reading (A E1). The
  decisions that assume undo are idle in every mode (A E3). The session's
  comment cites the route (A E4, B E3). Round 12's defect commit carried
  one side item, the decision entry's reasons (A E5), recorded here for
  M14.

**Round 14 patches the named text** (note 103 R2, method (a)), answering
round 13 ([review
25](../reviews/theory/110-undo-and-test-tries-review-25.md), reader A;
[review 26](../reviews/theory/110-undo-and-test-tries-review-26.md),
reader B):
- 4e's *What runs*: the status quo runs, as note 105 R8 brief 5 and A1
  say, with the row each part fails and the cost (A B1, B B1). The
  interim is withdrawn by the decision 2026-12-01 "Interim item bounds
  withdrawn: the status quo runs (note 105 R8)", which supersedes the
  interim's entry and returns the code to its text before `d882a4af`
  (`20cab288`). The claims that the interim is an instance of notes 109
  and 111 are removed; their review is stopped by the decision 2026-12-01
  "Process notes: open coordination questions go to the outside
  researchers", and neither note's scope reaches this draft (B B1).
- The line added to note 109 §1 is reverted in a commit of its own
  (`979f891b`; A S1, B S1).
- 4e item 2 gives the reason a per-state range settles either reading (A
  E2). "The leaf over all readings" is said of both readings only (A
  E3). The durations bullet names `be4ad38b` and its premise (A E1, B
  E1). 4d's *Decisions that assume undo* and rule 7 read the code as it
  now runs. B E2 (`research-candidates.md` entry 5's reason) is that
  entry's author's and is handed to them.

**Round 15 re-derives 4e's *What runs* and rules 3 and 7 whole** (note
103 R2, method (b)), answering round 14 ([review
27](../reviews/theory/110-undo-and-test-tries-review-27.md), reader A;
[review 28](../reviews/theory/110-undo-and-test-tries-review-28.md),
reader B):
- What the budget counts is an A1 component of `undo-lessons-tests`, and
  F1 there needs a count. Both land in lessons and tests only with that
  draft; until then U0 runs there whole, after this note passes too. The
  note's passing lands them in the guide (U3, where the count is the kept
  commits), and rules 4 and 6, which need no count, in every mode. The
  decision entry's end date is corrected to the undo decision for
  lessons and tests (A B1, B B1).
- The status line and *What runs* give each of the four status quos its
  loop of §1 and its row (B E1). The end condition is stated once, with
  no route the texts close (A E1). The question of what runs at such a
  draft is recorded by name in `research-candidates.md` entry 11 (A E2).
- 4e item 2 states its condition, a per-state range that keeps a law
  where the permission lowers encoding (B E2), and counts the lesson
  switch as a term of b on the condition that a retake can draw another
  item of the family (A E3). The durations bullet records `2034d1fa`.

**Round 16 patches the named text** (note 103 R2, method (a)), answering
round 15 ([review
29](../reviews/theory/110-undo-and-test-tries-review-29.md), reader A;
[review 30](../reviews/theory/110-undo-and-test-tries-review-30.md),
reader B):
- Rule 8's stub clause, 3c's *hand-written items* and 3d are scoped as
  rule 3 is: in the guide with this note, in lessons and tests with
  `undo-lessons-tests`. Until then the case arises there on stub items,
  and the status quo's check at submission is what judges it. 4e no
  longer implies that rule 4 alone bounds a stub run (A B1, B B2).
- The lesson switch is not a verdict term: the practice item sets no
  lesson verdict (note 42 Q2 steps 1 and 3; the adopted pass rule), so
  round 15's retake condition is dropped and the switch is a time term
  of b (B B1).
- F1 is said to land with the count, which is the draft's, not to be a
  component (A E1, B E1). `cap.kept_at_commit` is published per mode,
  keyed as `cap.undo` is (A E2, B E2).

**Round 17 patches the named text** (note 103 R2, method (a)), answering
round 16 ([review
31](../reviews/theory/110-undo-and-test-tries-review-31.md), reader A;
[review 32](../reviews/theory/110-undo-and-test-tries-review-32.md),
reader B), both editorial: rule 8's first sentence is scoped as its stub
clause is, and before the draft lands nothing judges that act at the
commit on a stub in lessons and tests (A E1, B E2). Rule 3 and the index
row give `cap.kept_at_commit` per mode, and its shape change is handed
to the durations builder and the compiler (A E2, B E1). **Round 17 used
method (a) out of turn**: round 16 was (a), so R2 called for (b). The
findings were editorial and were patched; M14 does not count round 17
as an alternating round (review 33 E1).

**Round 18** answers round 17 ([review
33](../reviews/theory/110-undo-and-test-tries-review-33.md), reader A, E1
only; [review 34](../reviews/theory/110-undo-and-test-tries-review-34.md),
reader B, pass). Its one change is the record above, a side item (note
103 R3) with no defect fix, so R2's method does not apply to it. The next
round that fixes a defect takes method (b).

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
| L8 | today's test offers show each commit's correctness: a wrong commit leaves its step offered and its dependents closed, and a right one closes its step, opens its dependents and narrows `alive`, which removes the other methods' steps | test | round 6, readers A B1 and B B1; round 7, reader A B1 (the `alive` channel); 4a (reviews 13 and 14). The step and `alive` channels close by compiling theory 69 §4. The dependents' channel survives it through the ports' sorts on at most 31 items (m3; review 15 B2), legitimate under 69 §1 (4a) |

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
the cap back. So the budget counts **accepted commits, kept or later
undone**, and a commit a lesson refuses is not counted, since 68 §5
bounds it (4d). That excludes a count of kept commits alone. Whether
the undos themselves are counted too is not settled here: both counts
meet the clause, so the choice is a component of the undo decision (4c,
4d; review 22 B1). With no undo, the accepted commits are the kept
commits, and the choice does not arise. Below, "kept =
budget" is read with that count.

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
review 10 check 1; both counts hold). Where F1 runs, it offers nothing
at kept = 1, and the session refuses a commit it does not offer (rule
3), so these items take no commit past their budget either. A second
right act at a done step is judged wrong under 69 §4 item 2 on a
compiled item. On a hand-written item, which 69 does not govern, the
case cannot arise where F1 runs: its budget is 1 (rule 4) and nothing is
offered at kept = 1. F1 runs in the guide with this note and in lessons
and tests only with `undo-lessons-tests` (4e); until then, there, the
case arises and the status quo judges it at submission.

*The guided walk.* Every accepted commit is the directed one, and the
walk offers nothing once done (3f), so the cap does not bind there.

**3d. A finite budget.** The session refuses to start an item whose
`budget` is not finite. Without that, 3c bounds nothing (L4: the
hand-written items declare `Infinity`). The game's stub and fallback items
make one commit each, so their budget is 1. With it, F1 (3c) keeps a
run to `budget` commits wherever F1 runs, which closes L4 there: in the
guide with this note, in lessons and tests with `undo-lessons-tests`
(4e).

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

## 4. Undo: none in the guide; lessons and tests held at A2's exit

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
form with an undo option (4c; 4d excludes U0, U1, U2 and U8, and does not rank the rest). 3c excludes F2 in a test by note 15 §7.9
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
in every producing template's language (review 17 E2). So this part of
L8's second channel survives 69 §4 on at most 31 items (relation-field
164 pairs on 29, equation-field 15 on 5, answer-field 4 on 2). Round 10
gave 18 items as a lower bound, which came from probing with whole
numbers as strings. Probed in the form the fields parse them into, whole
numbers close none (review 19 E2), so no lower bound is measured. A product's parts are carriers too, and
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
- under an option with undo, a player whose next step does not open
  can withdraw the value and enter another;
- under U3 they can enter another at the same binding where the field's
  law allows a further act (the field templates pick their ports in any
  state). Whether that act replaces the wrong product or sits beside it
  is 69 §4 item 3's open question.

So the channel acts under the accepted-cap options (U5, U6, U7, U9 and
their primed forms), and under U3 as far as 69 leaves re-entry open. It does not reach a lesson, where a wrong commit is
refused and no wrong product stays (review 18). It acts only on the
test leg, which 4d shows does not set any undo option's largest regret.
It is a property of 69 §4's offers with grade 4's sorts, and the
compiler's account of 69 carries it (handed on in §4e).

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

**4c. The undo options.** "Undo" here is the withdrawal of a kept
commit. Cancelling a drag before its drop (note 25 C4 (c): "undo
restores the committed state, and only the drop commits") withdraws no
commit and is not decided here. For lessons and tests each option sets
what undo allows and, when it allows any, what the budget counts (draft
`undo-lessons-tests`, A1):
- **U0, status quo:** undo is unbounded, and the budget counts kept
  commits, so an undo gives the cap back. Infinite, excluded by 2.1.
- **U1, U2, U8:** a try per site with undo giving none back (round 1),
  at most u undos at a site, or at most n undos in the item (the form
  `cap.undo` takes, review 19 E1); the budget counts kept commits.
- **U3:** no undo. Its runs are the same whatever the budget counts.
- **U5, U6, U7, U9:** undo as in U0, U2, U1 or U8, with the budget
  counting accepted commits, kept or later undone. **U5′, U6′, U7′,
  U9′:** the same, with the undos counted too.
- **U4:** undo is free, and its time is declared outside note 44's U and
  H. Excluded by note 44's text, as round 3 derived. Item 1: "Expand the
  published task protocol into its possible executions." Item 2: "Use one
  count per kind of commit", so the re-commit after an undo is counted.
  The finiteness paragraph after item 4: "Unrestricted pauses, retries
  within an item, or unbounded reading times cannot support a hard
  wall-clock guarantee." So U4 has U0's runs. The draft
  `undo-lessons-tests` excludes its value at A1 with that source, and the
  draft `undo-guide`, which keeps round 3's list U0 to U4 (the walk has no
  cap to reopen, 3f), evaluates it as infinite.

**4d. Each option against the declared class.** The criterion is the
one note 46 R3 allows, "a minimax over a declared range". R3 does not
name the form. The project applied one form to this class: the decision
2026-11-26 "A lesson item allows three tries at each commit site",
over 68 §5's narrowing of it, "separates the options under minimax
regret in bias". So the comparisons below are minimax regret, with the
objective's order as note 75 §2 states it: "lexicographic in (g, h),
with h each policy's bias relative to its own gain. At equal gain this
equals the bias relative to the common gain." Bias is read only at equal
gain.

- **The guide** (draft
  [`docs/ask-drafts/undo-guide.json`](../ask-drafts/undo-guide.json),
  A1–A4, A4's exit "separated"). A guided walk runs at three points: the
  worked example before the practice item; "Show me how" after a failed
  scored item (`Card.tsx` runs both); and the corrective walk that the
  decision on three tries places after the third refusal at a site ("the
  third refusal at one commit site ends the item, failed, and the
  corrective walk follows"; `Card.tsx` does not run it today).
  - "Show me how" is "corrective reveal after the verdict", outside both
    of the class's opportunities, so no law in the class makes encoding
    depend on it.
  - The worked example lies in the first opportunity. The class names
    the dependence it allows, "including zero or one and dependence on
    the first practice record". That record comes after the example, and
    no other record is named. So a law that makes the example's encoding
    depend on the walk's own record is not one the class declares.
  - The corrective walk is the practice item's feedback, inside the
    second opportunity ("during practice and its feedback"). The record
    the class names is "the first practice record", the player's own acts
    in the practice item, which ended at the third refusal. The walk's
    acts are directed: it "is itself a session that refuses undirected
    moves" (68 §1 item 5). So, as with the worked example, a law that
    makes encoding depend on the walk's own record is not declared.

  So at every law in the class, every finite option has the same gain.
  Every accepted commit in a walk is the directed one, so an undo adds
  an undo and a re-commit to U and H, and U3's runs are the shortest.
  Each regret is then a bias regret at equal gain: 0 for U3, and positive
  for every other finite option wherever an undo is made. **The guide
  takes U3.** If a source later gives the example's or the corrective
  walk's encoding a dependence on the walk's own record, that walk's leg
  reopens.

- **Lessons and tests** (draft
  [`docs/ask-drafts/undo-lessons-tests.json`](../ask-drafts/undo-lessons-tests.json),
  A1 and A2, A2's exit: the regret at unequal gain has no defining
  source).
  - *What the budget counts, in a test.* Note 15 §7.9 item 4 makes an
    item's success H_b, "the search and execution succeed by the
    deadline", under "a move or time budget b". A time budget is never
    given back by an undo, and the move budget is its counterpart. The
    decision 2026-11-24 "Skill tests use declarative dragging by default"
    names an undone move as a move: "wasted or unproductive moves
    (illegal moves, moves undone, moves that don't advance toward the
    goal)". Note 25 C4 (c), where the same forcing rule is stated,
    prices routes "in a finite weighted graph with nonnegative costs",
    so no move lowers a route's cost and an undo refunds no commit. 68 §1
    item 3 reads the cap on a test's "length", bounded "only if … undo
    does not reopen it". So a budget that an undo gives back is not the
    deadline. On 172 of 179 items a test run passes with `budget` + 1
    commits made: a wrong commit, its undo, then the script (review 18,
    check 1). U1, U2 and U8 (every u and n; one undo suffices) are
    excluded in a test, as F2 and (iv) are in 3c, and in a lesson by 2.5.
    The decision 2026-11-30 on durations prices "budget kept commits plus
    cap.undo.test undos". It prices the engine "as the engine runs it",
    which is the status quo, and does not define the deadline (review 20
    E2). `session.ts`'s "the cap counts these; undo is free" has no source
    either.
  - *What the budget counts, in a lesson.* A lesson refuses a wrong
    commit after it is made, and "the third refusal at one commit site
    ends the item". So the second and third tries at a site are offered
    after a refusal. On the 172 items whose script is as long as the
    budget, a budget that counted refused commits would leave the script
    unfinishable after one refusal, against that decision (review 19 B1).
    So a lesson's budget does not count refused commits; 68 §5 bounds them.
    A refusal is feedback after a move, where 2.5 lets lessons and tests
    differ, and a test refuses nothing. So **"accepted commits, kept or
    later undone"** is one setting for both modes. Whether the undos
    themselves also count (the primed options) changes nothing below.
  - *The rest are finite.* With that count, an undo withdraws a kept
    commit, and kept ≤ accepted ≤ `budget`. So a run makes at most
    `budget` undos. U3's "none" gives one set of runs whatever the budget
    counts.
  - *U3 against each accepted-cap option M.* A state of the comparison
    fixes the law and the player, the player as a rule from what is
    offered to what they do. A state cannot depend on the option taken,
    so under U3 and under M the player makes the same acts until M offers
    an undo and they take it (note 112 §3). The class lets encoding
    depend on the practice record, and the player's undos in the
    practice item are in it. Two laws follow. L+ encodes at the first
    attempt only on a record holding an undo, so M, with a player who
    undoes, holds the node, and U3 never does. L− encodes only on a
    record with no undo, so U3 holds the node and M, with that player,
    never does. L+ need not read the undo itself (note 112 §3). Under M
    the player can leave one method for another, which under U3 a kept
    commit forbids: 69 §4 item 2 makes an act correct only at "an enabled
    step of a method still alive". So a law that encodes on one method's
    record and not on another's does the same. At L+ U3's gain is lower
    by the node, and at L− M's is. So each option's largest gain regret
    is one node, and the first level ties.
    - In a lesson, M's undo can withdraw only a right commit, since a
      wrong one is refused. Under an accepted cap it spends a commit, and
      on the 167 items with no shorter method the item can then no longer
      pass (review 21 E5). That is M's lesson leg. It does not change the
      first level, since L+ needs only a record with an undo.
    - At laws where the gains are equal (nothing encoded, or everything),
      the options differ in bias only. In a lesson M's runs add undos
      and re-commits. In a test, on the 12 items where a shorter method
      fits, M can recover a slip that U3 keeps ("The test leg"), a term
      in M's favour. So either option can be behind there (review 24
      E1). Each such shortfall is (0, b), below (one node, ·) in the
      lexicographic order, so these set no option's largest regret.
  - *The second level, at L+ and L−.* Note 75 §2 defines each policy's h
    "relative to its own gain", and "Neither policy needs to reach g\*".
    What it restricts to equal gain is the pairwise order: h decides
    between two policies only when g ties. Regret is not that order. It
    compares each option's largest shortfall across laws, and at unequal
    gain the sources give it two readings (review 21 B1):
    - (R1) the shortfall is read at the gain level, and h enters only
      where the gains are equal. Then the options tie, and the time cost
      is never reached.
    - (R2) under Blackwell's criterion, which note 46 §5 adopts,
      v_β(π) = g(π)/(1 − β) + h(π) + o(1). The shortfall of U3 at L+ is
      (g_M − g_U3)/(1 − β) + (h_M − h_U3) + o(1), each h at its own
      gain, and M's at L− is the mirror. The leading terms are one node
      each, so the largest regrets are compared on their constant terms.
      Their values at L± turn on each policy's bias at its own gain on
      the instances the draft names (the one-commit lesson and the grade 4
      course), which this note does not derive.

    The decision on three tries, the source of the form, applied regret
    where the gains were equal (68 §5: "Under gain, every bound that
    eventually encodes ties, so the comparison is in bias"). So it does
    not choose between R1 and R2, and no other source defines the regret
    at unequal gain. `docs/research-asks.md` A5: "If no source defines a
    term, or two readings of the sources give different values, the term
    is a pending input: A2's exit (`ask.py stop`), not a question."
    Round 10 compared constant terms across L+ and L− without deriving
    them, and round 11 called them undefined. Both are withdrawn.
  - *The test leg.* In the class a scored item cannot encode the unit
    (note 42 Q2 step 1). So undo acts on a test only through the verdict,
    what `blame.ts` observes, and time. Round 10 said an undo never turns
    a slip into a pass on the 172 items whose script is as long as the
    budget. That is false (review 20 B2). On 12 items (5 of those 172,
    and the 7 with a shorter script) a method shorter than the budget
    fits, and a wrong commit, its undo and the shortest method pass
    within an accepted cap (review 20, checks 1 and 2). There M can
    recover a slip that U3 keeps. Whether U3's run then passes turns on
    69 §4 item 3's open question, whether a wrong product sits beside the
    right one in the grade (3c). Each scored item draws "a fresh,
    independent channel mode" with s ≤ 0.10 (note 42 Q2 step 2). So a
    slip does not recur on every attempt, and an encoded node is
    eventually held under every option. So the test leg changes no
    option's gain at any law and cannot touch a gain regret. Time and
    observation are terms of h: under R2 they enter the constant terms
    above, and under R1 they are read where the gains are equal (the
    bullet on equal gains), where they do not change the first level.
  - **So the draft stops at A2's exit** (`ask.py stop`): the regret's
    second level at unequal gain, the term the comparison turns on, has
    no defining source. U0 is out: it is infinite, and it fails the
    deadline. It runs meanwhile, excluded (4e).
  - *Note 68 §4.* Its item 1 states the same structure for refusals:
    "Maximin and minimax regret then tie every finite N, and the time
    cost that separates them is never reached". Both halves follow from
    one premise in its draft (`lesson-refusal-cap.json`, A4): "Its
    contribution to gain is 0 and its bias is the most negative
    attainable." That centres the never-held option's bias on one gain,
    which note 75 §2 rejects ("The −∞ of A4 comes from centring both
    policies on g\* instead"; review 21 B1).
    - The maximin half fails under 75 §2. At the common worst law every
      option's gain is equal, and attempt time ranks fewer refusals
      higher.
    - The regret half holds under R1 and is not derived under R2.

    68 §5's range later separated N at equal gain, so the decision on
    three tries rests on neither half. 68 §4 item 1 carries a pointer to
    this paragraph (CLAUDE.md, "How to settle", step 2). The commit that
    adopts 110 strikes or banners both halves there ("Never leave two
    live versions").
  - *Decisions that assume undo.* The decision 2026-11-24 "Skill tests
    use declarative dragging by default" records "moves undone", and the
    decision 2026-11-26 "The session log marks each act on its actual
    inputs after a wrong commit in a test" says "Undo restores the state
    before the wrong commit". Neither requires undo to be offered. The
    first records moves and leaves their use as evidence "an engine
    question", and the second says what an undo does when one is made.
    Where `cap.undo` is 0 they have no object: in the guide once rule 7
    is adopted, and in lessons and tests under U3 if it lands. Today
    the status quo offers undo in every mode, so both are live, and the
    test of the second decision's clause (acts marked by the verdict
    again after an undo past a wrong commit) is back in
    `compile.test.ts` (`20cab288`). The Governs line names both, so that
    the adopting commit points them at the rule.

**4e. What is missing, and what runs.** For lessons and tests:
1. The regret's second level at unequal gain (R1 or R2, 4d). It is a
   pending input of the objective, A2's exit. It is research on note 46
   §5 and note 75 §2, or an ask built from it.
2. A narrower declared range, with a stated source, for how
   the practice item's encoding depends on the kept record that undo
   makes reachable. That is Claude's research (CLAUDE.md rule 9; note 46
   R3), as 68 §5 was for refusals. [Note 112](112-undo-encoding-sources-resolution.md)
   does it, and finds none sourced (adopted 2026-12-01). Its §3 finds that a range on the undo alone does
   not separate the options. A per-state range that keeps a law where
   the permission lowers encoding (L− or Lc) would settle the comparison
   under either reading of item 1 (review 23 E1; note 112 §5); one that
   holds only on average over players would not, and nor would one that
   makes every gain equal. The reason: under such a range U3's gain is at
   least each accepted-cap option's at every law, and at L− or Lc each
   one's largest regret is one node, while U3's is at most (0, b); 4d
   ranks (0, b) below (one node, ·) under R1, and under R2 the leading
   term node/(1 − β) decides. b has two terms in M's favour: the test
   leg (a slip recovered, 4d) and the lesson switch (on 12 items a
   switch after an undone commit finishes under M, while a U3 player
   who neither finishes the first method nor switches submits short).
   The switch sets no lesson verdict: the verdict is the scored items'
   majority (note 42 Q2 step 3; the decision 2026-11-24 that adopts it),
   and the practice record reaches it only through encoding (step 1),
   which the range bounds. What is left of it at equal gain is time, a
   term of b.

With either, the construction restarts at A1.

*What runs.* What runs at a stopped draft is set by note 105 R8 brief 5:
"Meanwhile the status quo runs, dominated or excluded, until note 111
lands a replacement or note 109 settles one, and that note says so"
(`research-asks.md` A1 and A8 item 5 say the same). No adopted text
replaces an excluded status quo with an unsourced member (note 105 §3
item 2), and note 109 §2 keeps both ("Keeping an excluded S breaks a
sourced constraint"; "While no setting is landed, S runs"). The routes
that brief names are closed for this draft: the decision 2026-12-01
"Process notes: open coordination questions go to the outside
researchers" stops 109's and 111's in-house series, and neither reaches
a draft stopped at A2's exit (109 sends a tied class with S out to 111
case 3; 111 sorts options at A4, which this draft does not reach; and
over both readings the leaf is not derived, so case 3 is not shown).
The interim of the decision 2026-11-30 "Interim item bounds while note
110 is open" placed U3 without a source and is withdrawn by the
decision 2026-12-01 "Interim item bounds withdrawn: the status quo runs
(note 105 R8)".

*What the draft holds.* `undo-lessons-tests` decides, at A1, "undo
offered" and "what the budget counts" (kept; accepted; accepted and
undos), and each option U0 to U9′ is one setting of both (note 105 R5
(a)). 3c derives that a budget counting kept commits fails the deadline
with undo, which excludes options; it does not land a count, and which
of the accepted counts holds is left to the draft. F1 bounds a run only
through a count: at kept = budget under free undo an undo lowers kept
and the commit is offered again (L1). So in lessons and tests the count
and F1 land only when the draft lands, and with it `cap.undo` for those
modes. Landing either alone, with free undo kept, would run U5 or U5′, a
member of the tied class placed without the draft, which is the step
the interim was withdrawn for.

So **the status quo runs, excluded**, and this note's passing changes it
only where the change needs no undo decision:
- *In lessons and tests*, U0 runs whole until `undo-lessons-tests`
  lands: undo free, the budget counting kept commits, the cap checked
  at submission. The note's passing does not change this.
- *In the guide*, the note's passing lands U3 (rule 7), the count of
  kept commits (rule 3, with no undo the only count) and F1 there.
- *In every mode*, it lands rules 4 and 6, which need no count. Rule 4
  gives the stub and fallback items budget 1, but that budget bounds a
  run only through rule 3's F1, so in lessons and tests those items stay
  unbounded (L4), as every item does under U0, until the count lands.

*Each status quo, its loop and its row* (note 44 item 4 for all four):
- Free undo (U0): L1, commit and undo without end; infinite (2.1).
- The cap on kept commits checked only at submission: L3. In a test a
  wrong commit is kept and its step stays offered (L2), so commits go on
  with no undo; 68 §1 item 3 bounds a test "only if the cap is enforced
  at commit time". With undo free, the same holds in every mode.
- Done retried with no act between: L6, a lesson's failed submission
  made again without end.
- Stub and fallback items with budget `Infinity`: L4.

*Its cost.* No run is bounded, so `durations.py` refuses every compiled
item. It needs `cap.undo` in each mode and a test cap enforced at
commit, which only the undo decision for lessons and tests supplies. So
the refusal lasts until that decision lands, through an answer to 4e
item 1 or item 2 that restarts this draft at A1 and lands it, or an
answer from the outside researchers on what runs at such a draft; this
note's passing alone does not end it.

*Where the question goes.* What runs at a draft stopped at A2's exit
whose status quo is excluded is a coordination question. It is recorded
by name in `research-candidates.md` entry 11, which sends the
coordination questions to the outside researchers under note 92's
programme.

Handed on:
- The compiler's account of 69 §4 carries the sort channel (4a).
- `durations.py`: `be4ad38b` priced a scored item at its budget under
  the interim's F1. With that premise withdrawn, its builder's decision
  2026-12-01 "Durations price budget + 1 again: the interim F1 is
  withdrawn" (`2034d1fa`) restored budget + 1. It refuses every item
  while the caps are unpublished.
- When this note lands, `session.ts` carries the guide's settings and
  rules 4 and 6; when `undo-lessons-tests` lands, it and the game's
  runner carry the count and F1 in lessons and tests, and the runner
  shows the moves left (3c).
- `cap.kept_at_commit` becomes an object per mode, keyed as
  `cap.undo` is (rule 3). `compile_items.ts` publishes one `cap` per
  item, so the compiler publishes the per-mode key when this note
  lands. `durations.py` already reads it per mode (`6a58cef2`, requiring
  the test entry true), and refuses every item until lessons and tests
  are published, so nothing is mispriced meanwhile.
- The commit that adopts 110 strikes or banners 68 §4 item 1's two
  halves.

## 5. The rule (§3 and §4)

1. No act is offered and then declined (F3 is excluded). A bound with
   no act to end takes F1: it shows the reason and logs nothing.
2. (Dropped in round 3: was one standing commit per site.)
3. Where no undo is offered, the budget counts kept commits; a commit a
   lesson refuses is not counted (68 §5 bounds it; 3c, 4d). Where undo
   is offered, a count of kept commits fails the deadline (3c), and
   which count holds (accepted commits, or accepted commits and undos)
   is a component of the undo decision (4c, 4e). When the count reaches
   the budget no commit is offered, and the session refuses one made
   there through a typed entry (F1, 3c). F1 shows its reason on every
   such state alike. So accepted commits are at most budget
   (`cap.kept_at_commit.<mode> = true`, meaning that bound in that
   mode, keyed as `cap.undo` is), and a run that reaches it ends with a
   Done. This rule lands in the guide with this
   note, and in lessons and tests only with `undo-lessons-tests` (4e).
4. The session refuses an item whose budget is not finite. The game's
   stub and fallback items declare budget 1.
5. A guided walk that is done offers no commit.
6. In a lesson, Done is offered only when a kept commit or an undo has
   been made since the last failed submission. In a guide that has not
   ended, Done is offered only once the walk is done. A passing submission
   ends the item in every mode (`cap.done_after_act = true`). An item the
   session has ended is outside this rule.
7. A guided walk offers no undo (U3, 4d): `cap.undo.guide = 0`. Undo
   here is the withdrawal of a kept commit; cancelling a drag before its
   drop is not undo. In lessons and tests undo is not settled (4d, 4e); there the status
   quo U0 runs whole, with the kept count checked at submission, until
   `undo-lessons-tests` lands, and rule 3 does not apply there before
   then.
   Where an undo can be made, rules 3, 6 and 3f count it; in the guide
   those terms read zero.
8. An act at a step already done is wrong, on a compiled item in every
   mode and on a stub or fallback item where rule 3 applies. On a
   compiled item this is 69 §4 item 2 (it is on no enabled step of an
   alive method). On the
   game's stub and fallback items, which 69 does not govern, the case
   cannot arise where rule 3 applies: rules 3 and 4 offer nothing at
   kept = 1. That is the guide with this note, and lessons and tests
   once `undo-lessons-tests` lands. Before then, in lessons and tests, a
   second right commit on a stub is offered and kept, and the status
   quo does not judge the act at the commit: kept 2 exceeds the budget
   of 1, and the submission fails on the count (`session.ts` `submit`). (Round 9: the
   clause that judged it there by a gate's route search is dropped, since
   no trace or gate exists for those items; reviews 15 E2 and 16 E6.)
9. (Withdrawn in round 8: L8 and the other channels through the offers
   are closed by compiling theory 69 §4, items 1 and 3, not by a rule
   here; 4a.)

`cap.kept_at_commit` is published per mode, keyed as `cap.undo` is
(`cap.kept_at_commit.guide = true` with this note); `cap.undo` and
`cap.kept_at_commit` for lessons and tests are not published until
`undo-lessons-tests` lands (4e). `cap.tries_per_site` is not published: U1 is excluded (4d). Round 1's rule ("every commit is a
try") is no longer live elsewhere: the durations builder retired it from
their decision, note 67 §4 and `durations.py` (`2bd350ba`).

**What would change it.** 3c rests on theory 69 §4 as the offer rule
(and on grade 4's stored laws, which make an act legal at a passing
state at the cap on at least 169 of 172 items), on 2.5 binding at states
both modes reach, on 68 §1 item 3 (a test keeps every commit, and its cap
is enforced at commit and not reopened by undo), and on note 15 §7.9
item 4 (an item's success is its H_b event, read on the last state at or
under the cap). That excludes F2 and (iv) and, with undo, every budget an
undo gives back (U1, U2, U8). That the budget does not count a lesson's
refused commits rests on the decision on three tries. F1 meets 69 §1
because the budget is a published parameter of the task (68 §1 item 1;
note 44 item 1). 4a rests on reading note 42 Q2 step 1's "corrective
reveal after the verdict" as a display that, given the player's acts,
depends on the checker's verdict. The sort channel (m3, at most 31
items) is no reveal under that reading. If the reading fails, it is one
on those items, and it reaches only the test leg. The gain-level tie in
lessons and tests rests on minimax regret being the form for this class
(the decision on three tries). A source that defines the regret at
unequal gain (4e item 1), or a sourced range on how encoding depends on
the kept record (4e item 2; note 112), would reopen it. 3e rests on `grade` being a function of the
state. The guide's U3 rests on the class naming only the first practice
record as a dependence of encoding.
