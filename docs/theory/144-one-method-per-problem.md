# 144. A problem with several methods

**Status:** resolution (Claude, 2026-12-06), built in `procedure/dag.py` (`choose_methods`) and
`procedure/definitions.py`. Replaces this note's first answer (a skill listing its methods as
alternatives, `anyOf`), which the project lead rejected the same day ("What are we using routes
for? Why are we keeping track of routes?", 12-06 23:42). Governs: which methods a subject's skill
bag teaches. The locked paragraph "Edges come from the same solutions" in P was changed to match, with the
project lead's approval (12-06 23:47).

**The question.** Some sampled problems can be solved by more than one method: two fractions
compared over a common denominator, over a common numerator, or against one half; whole numbers
ordered by lining them up by place or by inserting them one at a time; a number rounded by the
next digit or by the halfway number. What skills do such problems contribute, and what comes
before them?

## 1. What the locked text says

- "A skill is anything a learner can get wrong on its own: an operation, recognising that a move
  applies, choosing between moves, or doing several skills together" (P, "The graph").
- "A step is its own skill when some problem needs it while everything else in that problem is
  already held" (P, how skills are found).
- "An edge from A to B when doing B always involves doing A" (P, "The graph").
- "A comes before B when doing B always involves doing A. A skill is one way of doing something:
  where a problem can be solved in different ways, each way is a separate skill with its own
  edges" (P, how skills are found; approved 12-06 23:47).

## 2. The answer

**A skill is one way of doing something.** Comparing over a common denominator and comparing over
a common numerator are different combinations of steps, each of which a learner can get wrong on
its own: two skills. "Compare two fractions" is a kind of problem, not a skill. So no skill has
alternative routes, and nothing in the graph tracks routes: B's prerequisites are what doing B
(its one method) involves.

**A method is in the bag when some problem needs it.** Where two methods each solve a problem,
a learner who holds one never needs the other on it. So the bag takes the methods that let every
sampled problem be solved by one of them with the fewest units, then the fewest steps over the
bank. Every unit is a lesson and a lifetime of reviews; a longer method costs only the execution of
skills already held, so units come first. A method that some problem can only be solved by is
always kept, because every choice must cover that problem. Sets that tie on both counts cost the learner the same by
every measure the objective has until unit durations are measured (§4), so each is a least bag:
the first by its units' names is taught, and the DAG's notes name the tied sets. (Refusing the tie,
this note's first rule, stopped the build on a choice the objective does not make.) Each problem keeps its shortest method within the chosen set, and a unit
no kept method uses is not a skill: neither its node, its step definition nor its single-step
anchor is published.

**What players may still do.** Items judge the end state and accept every valid derivation
(decision 2026-12-01 "Items are playgrounds, not replays of one stored method"), so a player who
compares by numerators still passes. The lesson teaches the kept method.

## 3. Grade 4

`content/grade4/dag.json` lists in its notes the units that belong only to methods no problem
needs once the others are held (among them comparing fractions by numerators or with a benchmark,
ordering by lining up, rounding by the halfway number, and the ones-digit divisibility tests); no node has
`anyOf`.

## 4. Open

The choice runs over the methods the solver writes. A method nobody wrote cannot be chosen, so
the bag is the fewest units among the written methods, not among all correct ones. Missing a
method never leaves a skill out (every problem keeps a method that solves it); it can only leave
the bag larger than it need be.

The exact objective is the learner's total time to the goal (lessons, reviews and solving), which
the units-then-steps order approximates: it never trades a unit for steps, so a set with one unit
more and enough fewer steps to cost less time would be passed over. Grade 4 has four least sets
(221 units each), and steps pick one of them (5,489 steps over the bank against 5,498 to 5,570), so
no tie is left; no larger set was compared. When durations per unit are measured (design.md Part D), the choice
is recomputed on time, larger sets included.
