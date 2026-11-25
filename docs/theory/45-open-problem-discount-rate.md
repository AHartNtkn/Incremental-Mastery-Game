# Open problem 45: the discount rate of the scheduler's objective

> **Withdrawn 2026-11-25; superseded by notes 46 and 48. Do not send.**
> [Note 46](46-the-learning-objective.md) settles the objective: gain
> first, then bias (Blackwell optimality). No discount rate is chosen; a
> discount is only a computational device whose loss against that
> criterion must be bounded. Where this note's questions survive, they are
> asked in [open problem 48](48-open-problem-bias-terminal-value.md):
> Q1 (δ from the course) is answered by note 46 (there is no rate to
> choose); Q2 (decisions independent of δ) and Q3 (bounds that survive
> small δ) were asked as 48 Q1. Their answers are in
> [resolution 48](48-bias-terminal-value-resolution.md) §§1–2: there is no
> positive discount threshold that is safe in every state, so no δ₀ formula
> is pending. The game's multi-node δ = 1/180 remains
> provisional by the [resolution of 48](48-bias-terminal-value-resolution.md). The text below is kept as written.

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data or experiments. Raised when the resolution of
[problem 41](41-learned-unit-value-resolution.md) was built: its values,
bounds and lesson scores need a discount δ > 0, and nothing in the
project's research or decisions fixes one. The game uses δ = 1/180 per day
**provisionally**. That value was chosen so that the mean horizon 1/δ matches
the 180-day length of the [note 10](10-simulation-results.md) simulations.
It was not derived.

**Scope.** This note asks for the *value* of δ, given that the objective is
discounted. Whether the objective should be discounted at all, or use the
long-run average or a bias criterion instead, is the subject of note 46
(the form of the objective). If note 46 concludes the objective is not
discounted, Q1 below is moot, and Q2 and Q3 ask the same questions of the
criterion it chooses.

What we're asking for: a rule that fixes δ from the structure of the course
and the declared model, or a proof that the scheduler's decisions do not
depend on δ over a computable range, so that no choice is needed.

## 0. The problem in one paragraph

The scheduler maximizes E ∫ e^(−δt) Σ_T P_T(t) dt: the discounted
expected number of nodes the learner can perform. Note 01 §2.5 calls δ "how
far ahead we care" and lists it as one of two places a human judgement
enters. Under the project's binding rules, a choice like that is a research
question, not a judgement call. δ is not neutral. Notes 03 and 05 show that
indexability and approximation guarantees change with β = e^(−δ). Note 41's
upper bound grows like N/δ, and its rollout loss bound (9) is
β^H D/(1 − β). A small δ favours lessons whose payoff is far off, and a
large δ favours keeping today's recall high. We want δ fixed by something
the project has already committed to, or shown not to matter.

## 1. Setting

The model, actions and budget are those of
[problem 41](41-open-problem-value-of-a-learned-unit.md) §1:

- a fixed containment DAG of N nodes, with one new unit per lesson;
- capped FSRS-4.5 per unit, with default weights and S_max = 3650 days;
- the item and lesson response laws g + (1 − s − g)∏R and ρ∏R;
- a daily budget B, with declared task durations (note 44);
- daily decisions, and a player who picks among the offered lessons.

The project's stated aims, which an answer may use:

- The course is finite. Every node can be learned, and the prototype ends
  when a capstone that needs every node is done (decision 2026-11-24, "No
  daily goal; the wonder is the prototype's end goal"). There is no daily
  goal.
- Mastery means a learner can do every node unaided and reliably
  (decision 2026-11-23, "Assessment is honest").
- Fairness across playtimes is measured per node learned, not per day
  (note 13; brainstorm 03).
- Nothing may be fitted to learner data (decision 2026-11-25). The
  learner's own record may be used at run time, as the scheduler already
  does.

## 2. What is known

- No note derives δ. Note 01 §2.5 offers discounting or the long-run
  average. Note 06 §0 asserts, without proof, that the long-run average is
  the natural objective for long-term learning.
- Note 03: for β ≤ 1/2 a single unit is indexable under both memory
  families, while at β = 0.95 the capped FSRS law permits a price reversal.
  Note 05 §6: the FSRS index exists above an explicit stability for every
  discount.
- Note 41: every bound is stated for δ > 0, and the terminal-value interval
  satisfies U − L ≤ N/δ.
- The simulations (note 10) scored an undiscounted 180-day average. The
  planner's prefix was 10 days, with a 30-day passive tail in rounds 1–3.

## 3. Questions, most valuable first

**Q1. δ from the course.** Suppose the objective is discounted. Give a rule
that fixes δ from quantities the project has already fixed: the DAG's size
and depth, the declared durations, the daily budget, the memory law, and
the course end. For example, δ could be chosen so that the discounted
objective's optimal policy is also optimal, or within a stated factor, for
the criterion the project's aims imply: reach every node and keep it, as
measured at the course end and after it. State what the criterion is and
why it follows from §1. Show that the rule does not depend on the
particular learner.

**Q2. Decisions that do not depend on δ.** For the decisions the game
actually takes, give a computable test that a decision is the same for
every δ in an interval [δ₋, δ₊]. The decisions are the k lesson offers of
note 41 §5, the daily lesson count of §6, and the review tree of note 42
Q3. Where the decision does depend on δ, give the minimax-regret decision
over that interval and its regret. A sensitive-discount (Blackwell-type)
argument that removes the choice altogether would answer this question.

**Q3. Bounds that survive a small δ.** Note 41's terminal interval and
loss bound become vacuous as δ → 0. Give terminal bounds and a rollout loss
bound whose width stays finite as δ → 0 for this model, for example by
normalizing by 1/δ or by separating the transient value of learning from
the stationary value of maintenance. That would let the planner use a δ
small enough to track the course end.

## 4. What the answer must be

A rule Claude applies alone before release: a value or an interval for δ,
computed from declared quantities, or a proof that the game's decisions do
not depend on δ in a stated range. No learner data. If the rule needs an
aim the project has not stated, name the aim exactly, so that it can be
put to the decision log.
