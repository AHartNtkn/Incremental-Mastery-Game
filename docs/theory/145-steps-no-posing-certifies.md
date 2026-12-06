# 145. A step no posing certifies

**Status:** research (Claude, 2026-12-06); open. Found by an independent review of the grade 4
skill bag. Governs: what certifies a unit whose whole input domain is guessed above MAX_GUESS
(P §7.3 step 3). Update this line and the index row when it becomes a rule.

**The question.** Note 137 showed that a step whose inputs range over a small declared set V
(a relation sign, a truth value, a side of a picture, a digit) is passed with probability at
least g* = Π_o n_o! / |V|! by a player who knows how many inputs give each result but not which,
whatever problems are posed: a host problem that first makes the input only shows it. Note 137
made such a step local work of the gates that use it when g* > MAX_GUESS. That was withdrawn on
2026-12-03 (`docs/questions.md`, Answers removed, Q-SKILLS) because the locked "how skills are
found" says a skill is "anything a learner can get wrong on its own", and these steps can be got
wrong on their own. So each is a node, and none has a problem set that meets the locked "It
must take the skill to pass": no posing holds a player without the step under the guess bound.

On grade 4 (2026-12-06), 24 nodes have 0.05 < g* ≤ 1/2 (two sides or two outcomes: 1/2; a
sign read three ways: 1/3; a pair of truth values: 1/4; a sign out of three with three results:
1/6; a leftover or a digit with one special value: 1/9 or 1/10). Two more have one result on
their whole domain, which note 135 exempts (remembering it is the skill).

## 1. What is settled

- Both locked statements are about the same steps and cannot both be met by any posing of the
  step alone or in a host: the bound g* is a property of V and the result counts, not of the
  problems (note 137 §2).
- A player who guesses one table and applies it to every member either fails or, from then on,
  does the step correctly on all of V: on a finite domain there is no class "holds the answers
  but not the unit" (note 135 §2). What such a pass gets wrong is not the step's output now but
  whether the player holds it, that is, whether it will still be right at the next review.

## 2. The problem to solve

Let a unit's whole domain V have result counts n_o, and let the player's state be "holds the
table" or "does not". A player who does not hold it answers a posing of all of V with one
table drawn from some distribution over the tables consistent with the counts, drawn again at
each later posing. The scheduler (note 42) certifies a verdict from scored votes whose
skill-free pass rate is at most g. Over the lesson and the first k reviews, what is the least
number of posings, and at which times, such that the probability that a player who does not
hold the table passes every one of them is at most the bound the scheduler's objective requires
(`docs/constraints.md` K4)? If the answer is finite, the step is certified over its first
reviews instead of at its lesson, and the rule is: pose all of V at the lesson and at each of
the first k reviews, and count the unit mastered only after all of them. If it is not, the
step cannot be certified apart from the gates that use it, and the locked text needs the
project lead's reading of "can get wrong on its own" for such a step.

Nothing is built on this yet: the 24 nodes ship as nodes, posed whole (P §7.3 step 3).
