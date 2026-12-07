# 145. A step no posing certifies

**Status:** resolution (Claude, 2026-12-07), built: §3. Found by an independent review of the grade 4
skill bag. Governs: how a step whose whole input domain is a few symbols is posed so that guessing
passes at most MAX_GUESS (engine/skillfree.ts wholeRate, wholeRepeat; game/src/core/problems.ts
scoredSeeds).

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
(the constraints file (removed 2026-12-07; see git history) K4)? If the answer is finite, the step is certified over its first
reviews instead of at its lesson, and the rule is: pose all of V at the lesson and at each of
the first k reviews, and count the unit mastered only after all of them. If it is not, the
step cannot be certified apart from the gates that use it, and the locked text needs the
project lead's reading of "can get wrong on its own" for such a step.

## 3. Resolution: one problem asks every input, several times

§2 and note 137 §2 rest on one assumption that nothing stated: that a player who picks a whole table
of answers and happens to pick the right one passes *without* the step. On a finite domain that is
not so. A rule that gives the right answer on every input of V is the step (note 135 §2, and §1
above). The question "would this player still have it at the next review" is the scheduler's, which
asks it at every review of every skill alike; it is not a property of one test. A second assumption,
that the player knows how many members have each result (note 136), only mattered because of the
first.

What a test of such a step has to stop is everything else a player can do without the right rule:

- **A wrong rule** (a common wrong method, a sheet, copying the worked example's answers): it is
  wrong on some input of V, so a problem that asks every input of V fails it.
- **Guessing answer by answer.** The worst case is a player who has the rule on every input but
  one, and guesses that one's answers. If each input is asked c times, that player passes with
  g1^c, g1 one answer's guess rate (1/k for a choice of k options).

So one problem asks every input of V, each c = ⌈log MAX_GUESS / log g1⌉ times, shuffled, and is
right only when every answer is right. Its skill-free rate is g1^c ≤ MAX_GUESS. Nothing changes in
how a test is scored or in the step's component: the problem is just made of several answers, as any
problem's writer may make it.

On grade 4 (MAX_GUESS = 0.1): a choice of two options is asked 4 times per input (1/16), a choice of
three 3 times (1/27), a field once. The 18 steps of §2's table become problems of 8 to 36 answers,
and all 18 meet the bound.
