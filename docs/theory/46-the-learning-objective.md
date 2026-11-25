# 46. Which learning objective the scheduler serves

Claude's research, 2026-11-25, in the style of notes 39 and 40. Raised by
the [question-quality review](../reviews/research-question-quality.md)
(pattern 7): the asks and the code use three different objectives and no
decision says which one the project optimizes. This note settles the
*form* of the objective. The value of a discount rate, if one were needed,
is note 48 Q1(d) ([note 45](45-open-problem-discount-rate.md) is withdrawn
into it). The parts
that existing results cannot settle are posed in
[note 48](48-open-problem-bias-terminal-value.md).

## 1. The question and what currently governs it

The scheduler chooses each day's reviews, the number of lessons and the
lesson offer. Every rule it uses is derived from an objective over the
expected recall of the nodes a learner holds. The governing texts disagree
on that objective:

| Where | Objective |
|---|---|
| [01 §2.5](01-formulation.md#25-objective-value-choice-literature-standard-form) | E ∫ e^(−δt) Σ v_T P_T(t) dt, "or use long-run average reward instead"; δ and v are called "the only places a human judgement enters" |
| 02, 04, 16, 17, 41 | Discounted (β or δ free, or "either is acceptable if the answer says which") |
| [06 §1 R3](06-open-problem-realistic-laws.md), 08 | Long-run average, called "the natural objective" for long-term learning, without an argument |
| `sim/mastery_sim.py`, note 10 | The undiscounted mean of daily scores over 180 days |
| `game/src/core/value.ts` | Discounted, δ = 1/180 per day, labelled a provisional convention |

Unit values are not in question here: 41 uses v = 1 per node (the
expected number of nodes the learner could perform), which this note
keeps.

## 2. Requirements the objective must meet

From the decisions and principles that touch it:

- **R1. It measures learning only.** Game-optimal must equal
  learning-optimal (principle 7; 01 §2.5). The economy and the game loop
  carry motivation, so the learning objective has no term for the
  player's impatience or enjoyment.
- **R2. Mastery is retained ability.** A skill counts when the learner can
  perform it (`docs/mastery-model.md`), scored honestly (decision
  2026-11-23).
- **R3. Nothing is fitted to learners.** No quantity describing learners
  may be estimated from data (decision 2026-11-25); one may enter only as
  a declared convention with a stated source, or a minimax over a declared
  range (the question standard, Q6).
- **R4. It must rank the daily decisions.** Two policies that the
  scheduler must choose between today should not tie merely because they
  agree in the very long run.

## 3. Discounting at a chosen rate has no admissible source

A discount δ is an exchange rate between knowledge sooner and knowledge
later. The two standard reasons for one do not apply here.

- **Time preference.** Under R1 the learning objective carries no
  impatience. A preference for reward sooner belongs to the game loop,
  which has its own pacing research (notes 11–14).
- **A hazard of stopping.** A constant hazard h of the player quitting
  is sometimes read as δ = h. That reading does not hold in this model.
  Quitting stops *reviews*; it does not erase what the learner knows, which
  keeps decaying under the memory law. With a quit time T, the learning
  objective is E[∫₀^∞ K(t) dt] with no actions after T, not
  E[∫₀^T K(t) dt]. So a hazard produces a different objective, not
  exponential discounting. And the hazard is a learner quantity, which R3
  forbids estimating.

Every result that depends on β or δ therefore depends on a number with no
owner. The research shows the dependence is real: indexability for FSRS
holds for β ≤ 1/2 above one day of stability (note 05 Q3) and fails under
the average criterion at very large stability (note 08); note 41's
terminal bounds scale as N/δ.

## 4. The long-run average alone cannot rank daily decisions

Under capped stability (S ≤ 3650 days) every learned node can be
maintained at a positive recall with a finite review cost per day (notes
09, 41 §1). If the daily budget can maintain the whole course, every policy
that eventually learns all N nodes and then maintains them attains the
same long-run average. A policy that finishes in one year and one that
finishes in ten tie. Any finite stretch of time has zero weight in a
lim inf of averages. So the average criterion is *under-selective*: it
violates R4, and it cannot choose today's lesson.

## 5. The rule: gain first, then bias (Blackwell optimality)

The standard resolution of exactly this tension in Markov decision
processes is Blackwell optimality (Blackwell 1962; Veinott 1969; Puterman
1994, ch. 10). For a finite MDP:

- a **gain-optimal** policy maximizes the long-run average reward g;
- a **bias-optimal** policy is gain-optimal and, among gain-optimal
  policies, maximizes the bias h(x) = Σ_t E[r_t − g] (Cesàro limit when
  periodic);
- a **Blackwell-optimal** policy is discounted-optimal for every β in
  some interval (β₀, 1). One exists, it is stationary and deterministic,
  and it is gain-optimal and bias-optimal.

Read in this model:

- **Gain** is the value-weighted recall the learner holds in the long run:
  how much of the course they keep.
- **Bias** is the total, undiscounted, node-days of knowledge above or
  below that long-run level: how soon they get there and how well they
  hold what they have meanwhile.

So the criterion is lexicographic. First keep as much of the course as
can be kept for good. Then, among the ways of doing that, minimize the
total time spent not knowing it.

Why this is the objective answer:

1. **It has no free parameter.** It needs no δ, so R3 is met without a
   convention.
2. **It is what the discounted family converges to.** 01 §2.5 offered
   discounting "or" the average. Blackwell optimality is the limit of the
   first as δ → 0, and it refines the second. It is the unique member of
   the family the project already uses that requires no exchange rate.
3. **It meets R4.** Bias separates the one-year and ten-year policies of
   §4. Each node-day a node is unlearned costs its whole value, so faster
   correct learning is strictly preferred.
4. **It meets R2.** Gain comes first, so no transient speed can be
   bought with permanent knowledge. That is the ordering mastery implies:
   a skill learned and then lost is not mastered.
5. **The cap keeps the engine clear of the known failures.** The
   average-criterion counterexamples of note 08 sit at stabilities of
   25,000 days and 115,000–162,000 days, outside the engine's cap of 3,650.

## 6. Limits of this derivation

- **Existence beyond finite models.** The theorems above are for finite
  state and action spaces. The engine's memory state is continuous
  (stability, difficulty, age). It is finite only after rounding. Whether a
  Blackwell-optimal policy exists for the capped continuous FSRS model,
  and whether rounding preserves it, is open (note 48 Q1).
- **The planner needs a relative value, not a discounted one.** The
  rollout planner scores a few days ahead and adds a terminal value. Under
  this criterion the terminal value must be the relative value function h.
  41 §3's bounds are for discounted values and become vacuous as δ → 0
  (U ≤ N/δ). Computable bounds on h are open (note 48 Q1).
- **Quitting.** This note assumes the learner keeps playing. Whether a
  declared range of quit hazards would change the optimal policy enough to
  matter is open (note 48 Q2).

## 7. Consequences

- **The objective is decided** (`decisions.md`, 2026-11-25, "The
  scheduler's objective is gain first, then bias"). Every future ask uses
  it (question standard Q11).
- **δ is a computational device, not part of the objective.** A
  discounted planner is acceptable only as an approximation of the bias
  criterion, with a stated bound on its loss against it. δ = 1/180 stays
  provisional until note 48 is answered. How small δ must be for the discounted
  choice to agree with the bias criterion is note 48 Q1(d) (note 45 is
  withdrawn into it).
- **Simulation reports** state the knowledge held at the end of the run
  (a proxy for gain) together with the total node-days of knowledge over
  the run (a proxy for bias), and not only a 180-day mean.

## References

- Blackwell, D. (1962). Discrete dynamic programming. *Annals of
  Mathematical Statistics* 33, 719–726.
- Veinott, A. F. (1969). Discrete dynamic programming with sensitive
  discount optimality criteria. *Annals of Mathematical Statistics* 40,
  1635–1660.
- Puterman, M. L. (1994). *Markov Decision Processes*. Wiley, ch. 8–10.
