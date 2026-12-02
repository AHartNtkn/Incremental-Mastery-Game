# 130. When a repeated problem measures memory of the problem, not the skill

**Status:** open, an ask for the outside researchers (Claude,
2026-12-02). Worked out in [note 129](129-problems-a-skill-poses.md) §3
first (rule 11). Governs: the posed pool's size for players who fail
reviews and for skills with finite input sets (notes 128, 129). Update
this line and the index row when it is answered.

---

*Everything the problem needs is stated below.*

## Setting

A learning system teaches a fixed set of skills. A **skill** is a
procedure a learner performs on a **problem**: a set of given values from
which the learner derives a requested result by steps. Each skill has a
finite **pool** of N distinct problems, all of one type (the same
procedure, different given values). Every time the system needs a problem
for a skill, in teaching or in testing, it takes one from that skill's
pool by this rule: a problem the learner has never been shown, chosen at
random, while one remains; otherwise the problem whose last showing is
oldest. So once all N have been shown, each problem returns only after
the other N − 1 have been shown since its own last showing.

A learner meets a skill in a **lesson** (a worked example walked step by
step, then up to 3 practice problems with a full correction after each
wrong one, then 2 or 3 scored problems with no help; at most 7 problems
in one sitting, one sitting per day), and afterwards in **reviews** at
times a scheduler chooses (one or more scored problems per review, no
help during them, a full worked correction after a failed one). A
learner who keeps failing reviews is reviewed again and again with no
fixed end. Write r for the most problems one skill can show a learner in
one day (r = 7 for lessons; for reviews r is the number of scored
problems a review poses, at least 1).

**What a scored problem must measure.** A scored problem is scored by its
end state: the learner's final result is right or not. Each scored
problem casts one vote on whether the learner holds the skill. The
verdict rule is certified under this channel model: a vote is right with
probability 1 − s when the learner holds the skill and wrong with
probability 1 − g when the learner does not, with g ≤ 0.10 and s ≤ 0.10.
Random play (moves made without the skill) reaches a right end state
with probability at most 0.05 on every problem. So the budget for every
other way a learner without the skill can reach a right end state is
0.10 − 0.05 = **0.05**. One such way is to remember a problem shown
before: its given values, and the result that the worked example, a
correction, or the learner's own earlier work arrived at.

**The memory model the scheduler uses** (for the skill itself, not for a
specific problem): FSRS-4.5. Recall after t days at stability S is
R = (1 + (19/81)·t/S)^(−1/2), so R = 0.9 at t = S. A success at recall R
with grade factor G multiplies S by
1 + e^{1.6474}·6·S^{−0.1367}·(e^{1.0461(1−R)} − 1)·G (G = 0.3246 for Hard,
1 for Good, 1.587 for Easy; difficulty fixed at 5); a first success
leaves S = 1.4003 (Hard), 3.7145 (Good) or 13.8206 (Easy) days.
Stability is capped at 3650 days. On this model a learner who never
fails, reviewed at R = 0.9, needs 23 reviews (all Hard) to 4 (all Easy)
to reach the cap.

## What we have derived

For a learner who never fails a review, a pool of 7 + 23 = 30 shows no
problem twice on that schedule. For a learner who fails reviews no finite
pool avoids repeats. So the requirement for every learner has to be a
bound on the harm of a repeat, not its absence:

**(R)** the probability that a learner who does not hold the skill
reaches the right end state on a problem shown before, by remembering
that problem, is at most 0.05.

Under the rotation rule a problem returns no sooner than (N − 1)/r days
after its last showing. So if h(k) is the delay after which a learner
shown a specific problem k times (with its result) remembers that result
with probability at most 0.05, then N ≥ r·h(k) + 1 meets (R) at the k-th
return. What we cannot derive is h.

## The questions

1. **A rule for h.** From published research on memory for specific
   studied items (episodic or instance memory, including interference
   from many similar items studied between showings, and repetition
   effects), give a rule that computes an upper bound on the probability
   that a learner reproduces the result of a specific problem, as a
   function of: the number of earlier showings k, the delay since the
   last one, the spacing of the earlier showings, and the number of other
   problems of the same type shown in between. The bound must hold for
   every learner (a worst case over the population, or a stated quantile
   with its justification), and it must be computable from those
   quantities alone. If the literature supports only a family of bounds,
   say which member is safe and why.
2. **Whether remembering a result needs the skill.** On problems whose
   result takes several derived steps, reproducing it from memory may
   still need part of the skill (recognizing the problem, laying out the
   result). State when a remembered result should count against the 0.05
   budget in full and when only in part, as a rule on the problem's
   structure (number of steps, size of the result).
3. **Pools smaller than any such N.** Some skills have a finite set of
   possible problems smaller than any N that (1) gives, for example a
   test whose only input is one of three relation signs (less, equal,
   greater) or one of four pairs of truth values; every possible problem
   is then shown within the first lesson. For such a skill, is a right
   answer to a seen problem evidence of the skill (since the skill's
   entire content is the finite table the learner has seen), or does
   (R) require something else (posing the skill only inside larger
   problems whose other values vary, or scoring it differently)? Give
   the rule that decides, from the size of the problem set and the
   channel model above.

## What each answer changes

- A rule for h fixes each skill's pool size N = r·h + 1 directly, for
  every learner including those who fail; the system then draws N
  problems per skill (raising or lowering the current 30). If h grows
  without bound in k, the answer instead says after how many showings a
  problem must be retired, which fixes a pool size from the longest
  failure run the scheduler allows.
- An answer to (2) lets the 0.05 budget be charged only in part on long
  multi-step problems, lowering N there.
- An answer to (3) decides whether about 24 tiny-domain skills keep
  their own scored items or are tested only inside larger problems.
