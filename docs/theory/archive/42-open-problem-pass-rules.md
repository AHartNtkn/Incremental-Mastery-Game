# Open problem 42: when a lesson is passed and how many items a review needs

The [resolution and proofs](42-pass-rules-resolution.md) give a first-use
target, capped lesson rules with uniform error bounds, and the optimal
review stopping tree for a declared scheduling decision. They also show
when a bank cannot certify its target and why commit counts alone cannot
determine review length.

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data or experiments. Raised by
[brainstorm 04](../../brainstorm/04-problems-and-topics.md) §5 ("that rule is
unwritten; it should come from the response model … not from a fixed
'8 of 10'") and by the audit finding that the researchers' answer on
sequential tests ([note 17](17-skill-structure-resolution.md)
Q3) was never applied, because the target and conventions it needs were
never fixed.

What we're asking for: a stopping rule for a lesson's practice and a size
and stopping rule for a review, fixed before release from declared
conventions, using the per-commit record each item produces.

## 0. The problem in one paragraph

A lesson teaches one new unit: a worked example, then whole practice items
until a pass rule says the unit is learned. A review poses some items on a
node. Note 17 Q3 showed that once the *target* (what "learned" means), the
model class and the interventions are fixed, optimal sequential tests have
exact characterizations. None of those three is fixed here, and the only
model inputs allowed are declared conventions, never parameters fitted to
learners. We need the target and a rule that stays honest (neither gentle
nor harsh) across the declared range of conventions, with a finite maximum
number of items.

## 1. Setting

**Items.** An item on node v is a whole task with no supplied work. The
player commits moves; each commit is owned by one production (a unit, or a
base operation that is not taught). The item's record is the sequence of
commits, each marked sound or unsound, with its owning unit, and the item's
pass or fail as judged by its checker. The units exercised are K(v), the
node's own unit and every unit it calls.

**Memory and response.** Each unit u has recall R_u(t) under a declared
memory law (capped FSRS in the engine). A whole item passes with
probability g + (1 − s − g) ∏_{u∈K(v)} R_u. Per commit: a commit owned by
u is sound with probability g_c + (1 − s_c − g_c) R_u, independently given
the recalls (declared conventions; a better per-commit law is welcome).
Blame is attributed per unit through the call tree (decision 2026-11-24),
so a failed item can be evidence about one unit and not the others.

**Practice changes memory.** Every item is also practice: each exercised
unit receives the memory update for its outcome. So a test both measures
and moves R. A lesson's new unit starts unlearned, and the worked example
and early items are where it is learned.

**Honesty** (decision 2026-11-23): scored on what is demonstrated, with no
softening. A false pass sends the player to nodes whose prerequisite they
lack; a false fail costs their time and an extra lesson.

**What is fixed and what may be chosen.** The memory law and its default
weights are fixed. g, s, g_c, s_c are declared conventions: the rule may
choose them, or must hold uniformly over declared ranges (for example
s ∈ [0, 0.1]). No quantity may be estimated from learner data.

## 2. What is known

Note 17 Q3: the initial learned flag, current recall crossing a threshold,
and the outcome of one future retrieval are three different targets; a
one-step information index is not asymptotically optimal when tests change
memory; for a fixed target and model class, a posterior recursion and a
minimax linear program give the optimal sequential test, and passing a
whole chain can take one final-stage item. Brainstorm 04 proposed reviews
of 3 to 5 items combined by likelihood; the engine poses one item per
review, so this is open too.

## 3. Questions, most valuable first

**Q1. The target of a lesson.** Which target should a lesson certify for
its new unit u: (a) R_u at the end of the lesson is at least r*, (b) the
next spaced retrieval of u, at the scheduler's first interval, succeeds
with probability at least p*, or (c) a learned flag in a two-state model?
Give the choice that best serves the decision the pass triggers (u becomes
a prerequisite of later lessons and enters the review schedule), with the
constants r* or p* derived from the costs of a false pass and a false fail
stated as declared ratios, not from data.

**Q2. The lesson's stopping rule.** For the target from Q1 and per-commit
records, give a sequential rule (pass, fail and stop, or continue) with a
hard cap on items, whose false-pass and false-fail probabilities are at
most declared bounds uniformly over the declared ranges of g, s, g_c, s_c
and over the unknown initial state. Report its expected and maximum number
of items. Account for practice changing memory during the lesson: the
rule tests a moving target. Say what a failed lesson should end with (stop
and reschedule, or remediate a prerequisite whose commits failed).

Fallback: a rule valid for whole-item outcomes only, with the per-commit
case as a stated extension.

**Q3. Reviews.** A review of node v serves the scheduler: it updates every
unit in K(v). Give the number of items, and when to stop early, that
maximizes the value of the review's information to the scheduler per
minute, given that a single item already yields one observation per
commit. In particular: when does one whole item suffice, and when are
3–5 items worth their time? A rule depending only on |K(v)|, the number
of commits per item, and the declared conventions is the target.

**Q4. Per-commit evidence.** Under what conditions is the per-commit law
above (independent commits given recalls) consistent with the whole-item
law, and if it is not, which should the posterior use? Give the likelihood
of one item's record under per-unit blame through the call tree, so that
Q2 and Q3 can be computed exactly, and state the error when a commit's
outcome depends on an earlier unsound commit in the same item.

## 4. What the answer must be

Rules computed before release from declared conventions and the stored
structure of each node (its units, its items' commits): a target, a
stopping rule with a cap, and a review size, each with its error bounds
over the declared ranges. No learner data, no calibration step.
