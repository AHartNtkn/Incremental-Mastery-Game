# 110. Bounding every act at a commit site: undo and the test's cap

**Status:** research (Claude, 2026-11-30); round 5, in review. §3
derives a finite budget, the submissions, the finished guide, and the
cap's form: no commit at kept = budget in every mode (F1). §4 derives
that lessons and tests take one undo option and the guide its own, and
that the guide takes no undo (U3). Undo in lessons and tests is open: it
ties on note 42 Q2 step 1's class through the lesson. U0 and U4 are
excluded. Governs: interfaces/src/engine/session.ts (offers at a bound, undo,
test commits, submissions); items.json cap.kept_at_commit,
cap.done_after_act, cap.undo (cap.tries_per_site only if U1 is taken
for tests). Update this line and the index row when it becomes a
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
B B4); the lesson's evidence is restated as an extension, and the 1998
claim is dropped (A B3).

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
  `budget` (A B1, B B1, A B3, B B4).
- The test is evaluated inside the class (channel, observations, time),
  and the guide's walks are too (A B2, B B2).
- U1 joins the lesson's tie (B B3).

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
   - **The cap.** F1 (no commit offered at kept = budget, 3a) is a rule on
     the acts offered, so it holds alike in lessons and tests. F2 (what a
     commit past the cap does) is what follows an act, so the sentence
     alone would let it differ. 3c settles the form.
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

**3c. The cap is enforced at commit, in every mode.** 68 §1 item 3 asks
that a test's cap be "enforced at commit time". Either F1 (no commit at
kept = `budget`) or F2 (the first commit past `budget` is kept, logged
and ends the item, failed) does that, and both close L2 and L3 in a test,
and L4's repeats once 3d sets the budget. Under either form, kept commits
are at most `budget` + 1. **The form, per mode.** Three assignments keep
2.1:
- **F2 in a test, F1 in a lesson.** Excluded by 2.5. At kept = budget on
  a hand-written item, the test would offer the answer move and the lesson
  would not, so the acts offered differ. The module still offers the move
  after a commit (round 4, reader A B1, measured on all 15 hand-written
  items).
- **F2 in both.** In a lesson of a hand-written item (budget 1), a second
  right commit is past the cap and ends the lesson, failed, after a right
  act. The decision 2026-11-23 "Assessment is honest, not gentle (and not
  harsh)" says lessons "are scored on what the player actually
  demonstrates". So F2 is excluded in a lesson, and then in a test by the
  first point.
- **F1 in both.** Kept commits are at most `budget`. Nothing is failed on a
  right act. Under F1 a test's slip that uses the last slot leaves the
  remaining units unobserved by `blame.ts` rather than marked. That is no
  score at all, not a false one, so the 2026-11-23 decision is kept.

So **F1 holds in lessons and tests** (A4's second exit). In a guided walk
every commit is the directed one, and the walk offers nothing once done
(3f), so the cap never binds there. **It changes no lesson of a compiled
item.** A lesson keeps only right commits. Each narrows `alive` to the
methods that contain it (`compile.ts` `apply`), so every kept commit is a
step of every alive method. `budget` is the longest method's length. So
at kept = budget, every alive method has all its steps done, and
`enabled` already offers nothing (round 2, reader A B1; round 3, reader B
measured 0 of 1,532 lesson states).

**3d. A finite budget.** The session refuses to start an item whose
`budget` is not finite. Without that, 3c bounds nothing (L4: the
hand-written items declare `Infinity`). The game's stub and fallback items
make one commit each, so their budget is 1. Under 3c no second commit is
offered after it, in every mode, which closes L4.

**3e. The submissions.** A failed submission in a lesson names the unmet
requirement and leaves the item open (2.5's submission row).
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

- Kept commits are at most `budget` in every mode (3c).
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

**4a. (Settled in round 5.)** The cap's form is F1 in lessons and tests
(3c), so the comparison of F1 with F2 that round 4 left open is no longer
needed.

**4b. The framing.** Lessons and tests take one undo option between
them, and the guide its own (2.5).

**4c. The undo options.**
- **U0, status quo:** undo is free and unbounded. Excluded by 2.1.
- **U1, round 1:** every commit is a try, and an undo gives none back.
- **U2:** an undo does not touch the tries at its site, and a site takes
  at most u undos (u ≥ 1; per directed step in a guided walk).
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
  practice record". It is read here as giving the example's encoding no
  dependence on the walk's own record. So in the class no law makes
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
    through it, so undo acts on a test only through scoring, the
    observations, and time. The scoring channel is note 42 Q2 step 2's
    g and s, declared at most 0.10, and the 0.028 certificate holds
    uniformly over that range. The range does not depend on the undo
    option, so each option's worst case on the channel is the same. On the
    observations, marks come from the log (2.7), so a withdrawn wrong
    commit still marks its unit wrong, and `blame.ts` reads the same
    failure under every option. On time, U3 is cheapest. So the test
    alone would select U3 (A4's second exit for that leg).
  - *Together.* The options' worst case over both legs is the lesson's,
    "never held" for every option. Maximin and minimax regret tie every
    option, and the test's time difference is never reached by the
    objective. This is A4's first exit (infinite or tie), as in 68 §4.

**4e. What is missing**, as 68 §4 named for N: a narrower declared range
with a stated source for one learner quantity, how the practice item's
encoding depends on whether the player may withdraw a right commit and
switch method. With it, the lesson leg may stop tying, and then the
test's time difference can decide. It is a learner quantity, so it is
research Claude does (CLAUDE.md rule 9), not an ask. Until then undo in
lessons and tests stays as it is (U0), and `durations.py` refuses every
item, which is the right state under 2.1 (note 67 §4).

## 5. The rule so far (§3)

1. No act is offered and then declined (F3 is excluded). A bound with
   no act to end takes F1: it shows the reason and logs nothing.
2. (Dropped in round 3: was one standing commit per site.)
3. In every mode, at kept = budget no commit is offered (F1), so kept
   commits are at most budget (`cap.kept_at_commit = true`, meaning that
   bound).
4. The session refuses an item whose budget is not finite. The game's
   stub and fallback items declare budget 1.
5. A guided walk that is done offers no commit.
6. In a lesson, Done is offered only when a kept commit or an undo has
   been made since the last failed submission. In a guide that has not
   ended, Done is offered only once the walk is done. A passing submission
   ends the item in every mode (`cap.done_after_act = true`). An item the
   session has ended is outside this rule.
7. A guided walk offers no undo (U3, 4d): `cap.undo.guide = 0`.

`cap.undo` for lessons and tests is not published until §4 is settled. `cap.tries_per_site`
exists only if U1 is taken for tests. Round 1's rule ("every commit is a
try") is no longer live elsewhere: the durations builder retired it from
their decision, note 67 §4 and `durations.py` (`2bd350ba`).

**What would change it.** 3c rests on 2.5 (equal offers in lessons and
tests) and on the 2026-11-23 decision. 3e rests on `grade` being a
function of the state. The guide's U3 rests on reading note 42's class as
giving the example's encoding no dependence on its own record.
