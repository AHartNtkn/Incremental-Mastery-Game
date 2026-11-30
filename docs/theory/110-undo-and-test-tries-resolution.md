# 110. Bounding every act at a commit site: undo and the test's cap

**Status:** research (Claude, 2026-11-30); round 4, in review. §3
derives a finite budget, the lesson's submission, and the finished guide,
and it bounds the test's kept commits at budget + 1 whichever form the cap
takes. §4 leaves three things open: the cap's form (no commit at the cap,
or the first commit past it ends the test), whether undo may differ by
mode, and how undo is bounded. U0, U4, and U1 in a lesson and a guide are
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
   differing only in feedback after a move". [Brainstorm
   07](../brainstorm/07-composing-skill-interfaces.md) §5's table has
   "Moves offered | same | same", and "Submission | names the unmet
   requirement; retry | pass or fail; one submission".
   - **Settled: commits offered are the same in every mode.** A move is
     what a skill module offers (`Session.offers`), and gate G2 compares
     exactly those offers. So a rule on which commits are offered at a
     state holds in every mode.
   - **Not settled: whether undo may differ by mode.** The sentence's
     second clause, "differing only in feedback after a move", restricts
     every difference between the modes, and a per-mode undo is not
     feedback. 07 §5's Submission row has the modes differ in a glue act,
     which can be read two ways. It may show that the clause does not
     reach glue acts such as submit and undo. Or the lesson's "retry" may
     be the consequence of feedback after the submit act, as a refused
     commit's retry is, which leaves undo outside the exception. Neither
     text says which, and nothing else in the repository decides it. So
     "undo per mode" against "one undo option for both modes" is an open
     input to §4 (A2's exit). It is not assumed either way.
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
are at most `budget` + 1. The cap is a rule on which commits are offered
(F1) or what a commit does (F2), so by 2.5's settled part it is the same
in every mode. **It changes no lesson of a compiled item, under either
form.** A lesson keeps only right commits. Each narrows `alive` to the
methods that contain it (`compile.ts` `apply`), so every kept commit is a
step of every alive method. `budget` is the longest method's length. So
at kept = budget, every alive method has all its steps done, and
`enabled` already offers nothing (round 2, reader A B1; round 3, reader B
measured 0 of 1,532 lesson states). Which form the cap takes is open
(4a).

**3d. A finite budget.** The session refuses to start an item whose
`budget` is not finite. Without that, 3c bounds nothing (L4: the
hand-written items declare `Infinity`). The game's stub and fallback items
make one commit each, so their budget is 1. Under either form of 3c, no
second commit stands after it, in every mode, which closes L4.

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
has ended (a third refusal, or the cap under F2) is no longer a
submission. The session hands its failed verdict on, and the runner shows
it (session review 1). In a guide, Done is offered only once the walk is
done, and its first submission ends the item (closes L7). A test keeps
its one submission. Where a lesson's passing submission ends the item,
the session ends it, as a test's does.

**3f. What 3a to 3e bound, with undo set aside.** Write s for the
distinct commit sites over all of an item's methods, and s_g for a guided
walk's directed steps.

- Kept commits are at most `budget` + 1 in every mode (`budget` under
  F1), and at most `budget` in a lesson of a compiled item.
- Refusals in a lesson are at most 2s + 1 (68 §5 as amended).
- A guided walk's moves are at most s_g accepted, plus 2s_g + 1 refused.
  Once the walk is done, it offers no commit (3a; round 1, reader A E1).
- Submissions are at most the kept commits plus undos plus one (3e).

**What 3a to 3e leave open** is the cap's form (F1 or F2) and undo. Each
undo withdraws a kept commit and lowers kept, so with undo free every
bound above can be run again without end (L1).

## 4. Open: the cap's form, undo per mode, and how undo is bounded

The declared class for every learner quantity below is note 42 Q2 step
1's: encoding of the new unit at either opportunity with "any
probability ..., including zero or one and dependence on the first
practice record". That is the class note 68 §4 used (note 46 R3: a minimax
only over a declared range).

**4a. The cap's form (F1 against F2).** Both are finite (2.1).
- **Note 44's H.** F2 allows one more commit per run, at most one commit's
  upper cost added to H. F1 adds nothing.
- **What the game observes.** `game/src/core/blame.ts` (`outcomeOf`) reads
  a failed gate as failure on each unit with a wrong commit and success on
  units whose commits were all right, and "units with no commit are
  unobserved". Under F2 the commit past the cap is logged and marked, so
  that unit is observed on the failed run. Under F1 it is not (round 3,
  reader B B1, measured: one slip on the four-step method leaves
  `write.two` unobserved under F1 and observed under F2).
- **Undo.** With undo, F1's lost act can be made later only if an undo can
  free a slot. Undo withdraws only the last kept commit, so under U2 with
  that commit's undos spent, and under U3, the act is lost for the run.
- **The comparison.** F2 trades one commit's time for one more unit
  observation per failed run. Note 46's objective values the observation
  only through how it changes the schedule's recall, and nothing declared
  gives that value against a commit's time. So A4 does not separate F1 and
  F2. The missing input is the worth of one more observation on a failed
  test in note 46's unit. It is a model quantity of the game's memory
  update, not of learners. It is the next item of this note's research.
  Durations can price either form now: at most `budget` + 1 kept commits.

**4b. Undo per mode or one option (2.5's open input).** If the
decision's last clause reaches undo, a lesson, a guide and a test take one
undo option between them. If it does not, each takes its own. 4c and 4d
run both framings, and show that the result is the same: open in every
mode, with the same exits.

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
- **Lesson and guide.** A wrong commit is refused and never kept (68), so
  an undo withdraws a right commit. Its one use in the session is to
  return and take another method after a right commit narrowed `alive`.
  It changes no reachable verdict.
  - U1 against U2: a right commit undone and a later miss spend a site's
    tries on acts 68 §5's range says nothing about, and can end the item
    one sourced try short. U2 never does that. So U1 is dominated in a
    lesson and a guide (round 1, reader A B2).
  - U2 (any finite u) against U3: the class lets encoding depend on the
    practice record. For each finite u, there is a law in the class that
    encodes only on a record holding more than u undos at one site, so
    under U2 with that u the node is never held. U3 meets a law that
    encodes only on a record holding at least one undo, and under U3 that
    node is never held either. Every option's worst case is "never held",
    so maximin and minimax regret tie every option. This is A4's first
    exit (infinite or tie), as in 68 §4. The time cost that separates U3
    (cheapest) from U2 is never reached by the objective.
- **Test.** An undo withdraws a kept commit, right or wrong, with no
  feedback: an answer change. Without undo, a test can still re-commit at
  a step after a kept wrong commit, within the cap. So U3 removes every
  change to a right commit, since a done step is no longer offered. It
  also removes every correction that needs a freed slot. That covers
  every slip on an item with one method, where the budget is that
  method's length, and that is 109 of the 117 grade 4 items probed in
  round 3. The test's verdict feeds note 42's protocol, whose error
  bounds hold for any encoding probability (68 §1 item 4), so the options
  differ only through the pass rate and the observations they leave. The
  same class gives every option a law under which the node is never held
  (a law that encodes only on a record with a change the option forbids,
  or with none), so the test ties too: A4's first exit. Kruger, Wirtz and
  Miller (2005) report that most answer changes on exams go from
  incorrect to correct. That gives a direction, and it does not narrow
  the class.
- **One option for all modes (4b's other framing).** Each option's worst
  case is the worst over the modes, and each mode's is "never held". So
  the joint comparison ties in the same way.

**4e. What is missing**, as 68 §4 named for N: a narrower declared range
with a stated source, per mode (or one for all modes, if 4b's open input
goes that way). For the lesson and guide, how encoding depends on whether
the player may withdraw a right commit and switch method. For the test,
how a pass depends on the answer changes allowed, against their time.
Each is a learner quantity, so it is research Claude does (CLAUDE.md rule
9), not an ask. Until then undo stays as it is (U0), and `durations.py`
refuses every item, which is the right state under 2.1 (note 67 §4).
Brainstorm 07 §8's "Stepping backward is free" is not adopted by a
decision. A decision that adopts it would rule out U3 in a guide.

## 5. The rule so far (§3)

1. No act is offered and then declined (F3 is excluded). A bound with
   no act to end takes F1: it shows the reason and logs nothing.
2. (Dropped in round 3: was one standing commit per site.)
3. In every mode the cap is enforced at commit, and kept commits are at
   most budget + 1 (`cap.kept_at_commit = true`). Whether at kept =
   budget no commit is offered (F1), or the first commit past it ends the
   item (F2), is open (4a).
4. The session refuses an item whose budget is not finite. The game's
   stub and fallback items declare budget 1.
5. A guided walk that is done offers no commit.
6. In a lesson, Done is offered only when a kept commit or an undo has
   been made since the last failed submission; in a guide, only once the
   walk is done; a passing submission ends the item in every mode
   (`cap.done_after_act = true`).

`cap.undo` is not published until §4 is settled. `cap.tries_per_site`
exists only if U1 is taken for tests. Round 1's rule ("every commit is a
try") is no longer live elsewhere: the durations builder retired it from
their decision, note 67 §4 and `durations.py` (`2bd350ba`).

**What would change it.** 3c rests on 2.5's settled part (commits offered
are the same in every mode) and on submit's failure past the cap. 3e
rests on `grade` being a function of the state. A decision that settles
2.5's open part chooses 4b's framing, and §4's result is the same under
both framings.
