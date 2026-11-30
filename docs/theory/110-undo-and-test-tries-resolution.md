# 110. Bounding every act at a commit site: undo and the test's cap

**Status:** research (Claude, 2026-11-30); round 3, in review. §3 is
derived: how every bound is built, the cap at commit in every mode, a
finite budget, and the lesson's submission. §4 excludes U0, U1 (in a
lesson) and U4, and leaves undo open per mode on a learner quantity. Governs: interfaces/src/engine/session.ts (offers at a bound,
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

**Round 3 patches the named text** (note 103 R2, method (a)), answering
round 2 ([review 3](../reviews/theory/110-undo-and-test-tries-review-3.md),
reader A; [review 4](../reviews/theory/110-undo-and-test-tries-review-4.md),
reader B): 2.5 is quoted from the decision, and §4 runs per mode (A B1,
B B1); 3b is dropped (B B2); the lesson's submission joins §1 and §3 (B
B3); U4 is read against note 44 and excluded, so no ask is planned (A B2,
B B4); the lesson's evidence is restated as an extension, and the 1998
claim is dropped (A B3).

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
   requirement; retry | pass or fail; one submission". **What "moves"
   covers.** A move is what a skill module offers (`Session.offers`, the
   catalog's specs), and gate G2 compares exactly those offers. Submit and
   undo are not offered moves: the session logs both as `unit: "glue"`.
   §5's own table makes submission differ by mode. So the decision binds
   which commits are offered at a state, in every mode, and it does not
   bind undo or submit. Undo may differ by mode, as submission does.
6. ~~**The guide.** "Stepping backward is free" (brainstorm 07 §8).~~
   (Round 3: no decision adopts this clause, so it is not a settled text;
   see §4c.)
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

**3b. (Dropped in round 3.)** Round 2 closed each site after a
standing commit in every mode. Its test clause cited texts that do not say
it (round 2, reader B B2). It also removed a correction the session allows
(a slip, then the right commit at the same step, passes within the
budget), and finiteness does not need it, because 3c stops repeated
commits at `budget`. Whether a test may re-commit at a site is part of
the open test question in §4.

**3c. The cap at commit, in every mode.** At kept = `budget`, the
session offers no commit, in every mode (closes L2 and L3 in a test, and
L4's repeats once 3d sets the budget). It is a rule on which commits are
offered, so by 2.5 it is the same in every mode. **It changes no lesson
of a compiled item.** A lesson keeps only right commits. Each narrows
`alive` to the methods that contain it (`compile.ts` `apply`), so every
kept commit is a step of every alive method. `budget` is the longest
method's length. So at kept = budget, every alive method has that length
and has all its steps done, and `enabled` already offers nothing (round 2,
reader A B1). `submit` already fails `kept > budget` in every mode. **What
it removes.** Every verdict the player could reach stays reachable
without the act. A commit past the cap could only be followed by a
failing submit, or by an undo that returns kept to the cap. The act's
mark would stay in the log (2.7). Under an option with no undo, no such
mark exists. Under one with undo, the same commit can be made after an
undo frees a slot, so no act becomes unmarkable; only the order of acts
changes. This is `cap.kept_at_commit = true`.

**3d. A finite budget.** The session refuses to start an item whose
`budget` is not finite. Without that, 3c bounds nothing (L4: the
hand-written items declare `Infinity`). The game's stub and fallback items
make one commit each, so their budget is 1. 3c then offers nothing after
it, in every mode, which closes L4.

**3f. The lesson's submission.** A failed submission in a lesson names
the unmet requirement and leaves the item open (2.5's submission row).
`item.grade` is a function of the state, so a submission at a state with
no act since the last failed one gives the same verdict again. So the
session offers Done in a lesson only when an act (a commit or an undo) has
been made since the last failed submission. That removes no verdict, and
it shows a right state and a wrong one alike, because it depends only on
whether an act was made. Submissions are then at most the acts plus one
(closes L6). A test keeps its one submission.

**3e. What 3a to 3d bound, with undo set aside.** Write s for the
distinct commit sites over all of an item's methods, and s_g for a guided
walk's directed steps.

- Kept commits are at most `budget`, in every mode.
- Refusals in a lesson are at most 2s + 1 (68 §5 as amended).
- A guided walk's moves are at most s_g accepted, plus 2s_g + 1 refused.
  Once the walk is done, it offers no commit (3a; round 1, reader A E1).
- Submissions are at most the acts plus one (3f).

**What 3a to 3f leave open is undo.** Each undo withdraws a kept commit
and lowers kept, so with undo free every bound above can be run again
without end (L1).

## 4. Open: how undo is bounded

**4a. The options, per mode.** Undo is not an offered move (2.5), so
each mode takes its own option. Note 67 §4 already asks for an undo bound
per mode (`cap.undo`), and that agrees.

- **U0, status quo:** undo is free and unbounded. Excluded by 2.1.
- **U1, round 1:** every commit is a try, and an undo gives none back.
  In a lesson or a guide it is dominated by U2 on 68 §5's range: a right
  commit undone and a later miss spend a site's tries on acts the range
  says nothing about, and can end the item one sourced try short (round
  1, reader A B2), while U2 never does. In a test, 68 §5's range does not
  apply (no feedback), and U1 is one more candidate per-site bound on
  answer changes, evaluated with U2 and U3 in the test's open question.
- **U2:** an undo does not touch the tries at its site, and a site takes
  at most u undos (u ≥ 1, per mode; per directed step in a guided walk).
- **U3:** no undo in that mode.
- **U4:** undo is free, and the time of an undo, with the act that
  re-makes what it withdrew, is declared outside the time note 44's U and
  H cover.

**4b. Evaluating them.**

- **In a lesson**, a wrong commit is refused and never kept (68), so an
  undo can only withdraw a right commit. Refusals with reasons already
  give try-and-see at a site. The withdrawal has one use in the session:
  a right commit narrows `alive` (`compile.ts` `apply`), and an undo lets
  the player return and take another method (round 1, reader B B1). It
  changes no reachable verdict, because every alive method can still be
  completed without it. What it is worth for learning has no source here.
  68 §5's range counts tries after a refusal with its reason, and says
  nothing about withdrawing a right commit. O'Hara and Payne (1999),
  "Planning and the user interface: the effects of lockout time and error
  recovery cost", *International Journal of Human-Computer Studies*
  50(1), 41–59 (doi:10.1006/ijhc.1998.0234), put a cost on the undo operator alone (Exp. 1,
  slide-jump puzzle). That cost gave "more planning and shorter solution
  lengths". It measured no learning, and its undo recovered from a move
  that went badly in a task that refuses nothing. Applying it to
  withdrawing a right commit in a refusing lesson would be an extension
  in two steps, and it would still give planning, not learning. So it is
  not used. On note 44, U3 < U2 in U and H. On note 42 they are equal.
  On learning, nothing is declared.
- **In a test**, an undo withdraws a kept commit, right or wrong, with no
  feedback. This is answer changing. Kruger, Wirtz and Miller (2005),
  "Counterfactual thinking and the first instinct fallacy", *Journal of
  Personality and Social Psychology* 88(5), 725–735
  (doi:10.1037/0022-3514.88.5.725), found that answer
  changes on exams go from wrong to right about twice as often as from
  right to wrong. Without 3b, a test can already re-commit at a step after
  a kept wrong commit, within the budget, so U3 removes only the changes
  that need a slot freed: a slip on a method's longest route. U2 with
  u = 1 keeps one change per site, the case that study counts. U1 keeps
  up to two. U2's cost is at most s more commits and s undos per run.
- **U4 against note 44.** Item 1: "Expand the published task protocol into
  its possible executions." Item 2: "Use one count per kind of commit".
  The commit that re-makes a withdrawn step is a commit, so item 2 counts
  it. The finiteness paragraph after item 4: "Unrestricted pauses,
  retries within an item, or unbounded reading times cannot support a
  hard wall-clock guarantee. ... One must declare what time the model
  covers, including any bounds on those actions." An undo followed by the
  same commit is a retry within an item. Q3's hard certificate is
  $\sum_i n_i H_i\le B$, and "each summand bounds its corresponding
  execution". So a declaration that leaves the re-commits out leaves
  executions that no H bounds, and Q3's certificate fails for them. That
  is 2.1 read as note 44 reads it: it is about runs, not only about priced
  time, as 68 §2 read the same paragraph for refusals. So U4 is excluded
  with U0, by A4's second exit, and no ask is built. U4 also has U0's runs
  (round 2, reader B B4).

**4c. What this leaves open, per mode.** U0 and U4 are excluded in every
mode. U1 is excluded in a lesson and a guide.

- **Lesson.** U3 is cheaper than U2 and equal on note 42. Under note 46
  R3, the learning value of withdrawing a right commit (switching methods)
  enters only as a sourced convention or as a minimax over a declared
  range, and none is declared. Over an undeclared class, some law values
  the switch and some does not, so minimax ties U2 and U3. This is A4's
  first exit, as in 68 §4. The cost side alone may not decide it, by the
  same reasoning 68 §2 gave.
- **Test.** U2 (u = 1), U1 and U3 differ in which answer changes survive.
  Kruger et al. give the direction of a change, not what it is worth in
  note 46's unit (recall, through note 42's pass rate) against its time.
- **Guide.** The same as the lesson, since its moves are refused when
  undirected (68 §5). Brainstorm 07 §8's "Stepping backward is free" is
  not adopted by a decision (the 2026-11-24 decision adopts §8's marking
  details). If a later decision adopts it, it rules out U3 in the guide.

Each gap is a learner quantity, so it is research Claude does, as 68 §4
was: a declared range with its source for each mode. It is not a question
for the researchers (CLAUDE.md rule 9).

**4d. Until 4 is settled**, undo stays as it is (U0). `durations.py`
refuses every item, which is the right state under 2.1 (note 67 §4). §3
can land now. It removes L2 to L6, and leaves L1 as the one named open
loop.

## 5. The rule so far (§3)

1. At a bound the session offers no act. It shows the reason and logs
   nothing.
2. (Dropped in round 3: was one standing commit per site.)
3. In every mode, at kept = budget no commit is offered
   (`cap.kept_at_commit = true`).
4. The session refuses an item whose budget is not finite. The game's
   stub and fallback items declare budget 1.
5. A guided walk that is done offers no commit.
6. In a lesson, Done is offered only when an act has been made since the
   last failed submission.

`cap.undo` and `cap.tries_per_site` are not published until §4 is
settled.

**What would change it.** 3c rests on 2.5's reading that commits
offered are the same in every mode, and on submit's failure past the cap.
3f rests on `grade` being a function of the state. A decision that makes
undo a move offered would put §4 back into one option for both modes.
