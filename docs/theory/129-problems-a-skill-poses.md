# 129. How many distinct problems a skill poses over its life

**Status:** resolution (Claude, 2026-12-02). §2 is built
(`POOL_PROBLEMS`); §3 derives the rule for every player (Anthony, 13:01:
"What is the objective, well-defined mathematical problem whose solution
would tell you the result"); its open-family case, drawing problems as a
pool runs low, is not built yet. Governs: the posed pool's
size: POOL_PROBLEMS (game/tools/constants.py),
content/grade4/procedure/tools/pool.py SEEDS. Update this line and the
index row when it becomes a rule (CLAUDE.md, "How to settle an open
question" step 4).

**The question.** Anthony, 2026-12-02 03:00 and 03:34: "I don't think a
retry should repeat the same problem", and, on reviews drawing from the
same pool after the lesson, "Do we have enough problems for all the
skills?" Every problem a skill poses (worked example, practice, scored
items, every review, on every day) comes from one pool: on all 283 grade 4
nodes the lesson item, gate item and review item are one item. The game
poses an unseen problem while one is left, then the one seen longest ago
(decision 2026-12-02 "No problem is posed twice while an unseen one is
left"). How large must a pool be, for every player?

## 1. What a pool was sized by

P §7.3 and Anthony's 11-24 suggestion ("10 or so per skill") gave each
family ten draws plus its bank problem: 11 problems. That number was
never derived from what a skill poses.

## 2. Every player who never fails a review (built)

A skill's posings are its lesson's and its reviews'. The longest lesson
poses 1 + LESSON_WRONG_ANSWERS + MAX_SCORED = 1 + 3 + 3 = 7 problems
(note 127; note 42 Q2). A player who never fails a review is reviewed
until the unit's stability reaches S_MAX = 3650 days; the slowest such
path rates every success Hard: the lesson leaves the unit at S0_HARD =
w₁ = 1.4003 days, and each review, taken at the target recall 0.9 (where
the interval equals the stability), multiplies the stability by
1 + e^{w₈}(11 − D)S^{−w₉}(e^{w₁₀(1−0.9)} − 1)·FSRS_HARD_PENALTY
(`memory.ts` `sSuccess`). It takes 23 reviews (intervals 1, 2, 4, 7, 11,
17, 26, 39, 57, 83, 119, 167, 232, 318, 431, 577, 766, 1008, 1313, 1698,
2177, 2772, 3504 days). A Good player takes 7, an Easy one 4. So a pool of

  POOL_PROBLEMS = 7 + 23 = 30

poses no player who never fails a review the same problem twice, on the
model's schedule with one problem per review. `game/tools/constants.py`
computes it (`passing_reviews`); `tools/pool.py` draws POOL_PROBLEMS − 1
instances per family (seed 0 is the bank problem).

Two limits of this bound. The planner times reviews by its objective, not
at recall 0.9, and a review may pose more than one item (note 42 Q3's
tree); a review timed earlier than recall 0.9 adds reviews, and a
multi-item review adds posings. Neither has a closed-form count, which is
the reason §3 replaces this bound rather than refining it.

## 3. Every player: when a repeat can pass a player without the skill

A player who fails reviews is reviewed again with no fixed end, so no
finite pool avoids repeats for every player. What a repeat costs is the
reason the rule exists: a scored problem should show whether the player
can do the skill, and a problem seen before can be passed by remembering
its answer. An earlier version of this section asked the outside
researchers for a law of how fast a specific problem's answer is
forgotten. That law is an empirical fact about memory and the rule does
not need it: the worst case decides it.

**The problem.** A family's problems are drawn from a distribution D (its
draws, which estimate the sampled exam problems', P §7.2); the pool P is
a finite set of them. Note 42's verdict rule is certified for a vote that
is right with probability at least 1 − s, s = 0.10, when the player holds
the skill. Take the player with perfect memory who answers right exactly
the problems shown to them with their answers (worked example,
correction, or their own right answer). Any player who forgets passes
fewer repeats, so a bound that holds for this player holds for every
player.

**The solution.** The game poses a problem the player has not been shown
while one is left (decision 2026-12-02 "No problem is posed twice while
an unseen one is left"). Until the pool is used up, every scored problem
is one the player has never seen, a draw from D like any other, and
memory adds nothing to it. Once the pool is used up, the perfect-memory
player passes every repeat. That player's accuracy on a problem drawn
from D is at least D(P) = 1 − m, m the probability mass of D outside the
pool. So:

- if **m ≤ s**, knowing every problem in the pool already meets the
  accuracy the verdict counts as holding the skill, and a repeat cannot
  pass a player who lacks it. Repeats are harmless; the pool needs no
  more problems.
- if **m > s**, a repeat can pass a player who lacks the skill, so the
  pool must not be used up: it needs at least as many problems as the
  player is posed. For a player who keeps failing that has no bound, so
  the pool must grow as it is used, by the same draws that build it
  (P §7.18 rule 12; `tools/pool.py`).

m is measured, not estimated by a constant: the share of fresh draws of
D (2,000 per family, at the pool's θs) whose problem is not in the pool.
At POOL_PROBLEMS = 30, 6 of grade 4's 108 drawn families have m = 0 (their
draws' support is used up, note 131 §1: `equiv_denominator`,
`equiv_numerator_model`, `name_figure`, `order_units`, `regroup_units`,
`turn_degrees`); the other 102 have m from 0.14 to 1. A written anchor
whose step takes a finite symbolic input (note 128 §3: a relation sign, a
truth value, a unit pair) holds its whole domain, so m = 0: for those
skills knowing the table is the skill, and a right answer on a seen
problem is evidence of it.

**What is left to build.** For the 102 families with m > s, a player who
fails reviews eventually exhausts 30 problems (after the lesson's 7 and
23 more posings). Growing their pools as they are used needs new
instances with stored, step-checked worked solutions, which only the
subject's trace builder writes, at build time; the game has no trace
builder at run time. That is engineering, not research: either the
stored pool is made as large as the posings the game can make within a
stated horizon, or the trace builder runs in the game (the subject's
rules already load there through Pyodide).

## 4. Result of the build

The pool, record, check-translate, instances, interfaces and gates stages
rerun at 29 draws per family (about 6 minutes in all). With the sample
widened to every form under the current specifications (grade 4 LOG item
88) and pools drawing only problems not yet in them (note 131 §1), and with
each written anchor's pool taken over every input form its step occurs in
(note 128 §1), 232 of 300 families hold 30 problems. Seven sampled families hold fewer
because their draws' support is smaller: circle_degrees 1 (its givens are
fixed), regroup_units 2, name_figure 5, turn_degrees 14,
equiv_numerator_model 20, order_units 24, equiv_denominator 26. The other
61 short of 30 are written anchors (single steps): the 24 finite-input
steps of note 128 §3, steps whose input is a
digit or a place (10 or so possible inputs), the twelve narrow numeric
steps of note 128 §4, and anchors between 11 and 29 whose further draws
stopped showing new inputs (note 128 §2's stop rule). Gates against the
run before: G10 and G12 four more passes each; G4's copy test, now
replaying 29 seeds instead of 10, finds the worked example's moves also
passing 8 to 10 other seeds on three more items (`GEN-between_test-gate`,
`anchor-div.decide_divide`, `anchor-frac.cmp_like`) and one fewer
(`anchor-test.equal`); those are true properties of those items that ten
seeds missed, not changes to them. The compiled instances grow from 2.0 to
3.7 MB.
