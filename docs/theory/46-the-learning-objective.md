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
  forbids estimating. *(2026-11-25, after the resolution of 48 §4: that
  alternative objective is itself infinite. Under both the question's
  curve and the game's, a learned unit that is never reviewed again keeps
  a recall whose integral diverges, so E[∫₀^∞ K(t) dt] is infinite for
  every policy that learns anything. The conclusion stands: a hazard does
  not justify a discount. But no hazard-aware objective of this form
  exists to replace it.)*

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

## 5. The scheduler maximizes gain first, then bias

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
2. **It agrees with Blackwell policies where they exist.** In a finite MDP
   such a policy first optimizes gain and then bias. The resolution of 48
   shows why an interval of common discounted optimizers can fail on the
   scheduler’s state space.
3. **It meets R4.** Bias separates the one-year and ten-year policies of
   §4. Each node-day a node is unlearned costs its whole value, so faster
   correct learning is strictly preferred.
4. **It meets R2.** Gain comes first, so no transient speed can be
   bought with permanent knowledge. That is the ordering mastery implies:
   a skill learned and then lost is not mastered.
5. ~~**The cap keeps the engine clear of the known failures.** The
   average-criterion counterexamples of note 08 sit at stabilities of
   25,000 days and 115,000–162,000 days, outside the engine's cap of 3,650.~~
   Withdrawn 2026-11-25: the resolution of 48 §1 gives a counterexample
   inside the cap (two roots, stabilities rounded to {3.7145, 3650}), and
   §2 one on a single continuous unit near the cap.

**The form the scheduler uses** (from the resolution of 48 §2). Let G be
a node's daily gain ceiling, the day integral of recall at a fresh unit
held at the cap. A policy's deficit is the expected total, over days and
nodes, of G minus the node's day integral (an unlearned node counts G).
Finite total deficit implies the greatest gain, so maximizing bias among
gain-optimal policies is minimizing total deficit, and a policy with
infinite deficit has bias −∞. ~~This form is defined on every state, where
a Blackwell policy need not exist and the relative value need not be
finite.~~ *(2026-11-25, [note 49](49-open-problem-planner-certificates-and-quitting.md)
§2.)* The ceiling Σ G is attainable only when the budget reaches
B_hold, the review time of every maximal node. This form is the
objective at those budgets. Below B_hold every policy has infinite deficit, so the form
ranks nothing there. ~~The bias must be taken relative to the optimal
gain.~~ *(2026-11-26, [note 75](75-planner-objective-below-hold-resolution.md) §2: Blackwell's order compares policies by their own gain and then their own bias, so it ranks the planner's basket class without centring on the optimal gain.)* A gain-optimal policy with finite bias exists from empty in regime L. Whether any policy attains the greatest bias at this gain remains open. [Proofs for problem 49](49-planner-certificates-and-quitting-resolution.md)

## 6. Limits of this derivation

- **Existence.** A stability grid still leaves unbounded ages. Two gridded
  roots suffice to rule out a common Blackwell interval. On one continuous
  unit every positive discount can sacrifice gain near the stability cap.
- **Terminal value.** The discounted bounds of 41 §3 grow as δ tends to
  zero. An affordable singleton admits direct bias bounds. The full budget
  and start-state domain includes states with infinite bias.
- **Quitting.** The passive recall integral of a learned root diverges.
  The specified relative regret is undefined throughout the hazard range.
  [Research note and proofs](48-bias-terminal-value-resolution.md)

## 7. Consequences

- **The objective is decided** (`decisions.md`, 2026-11-25, "The
  scheduler's objective is gain first, then bias"). Every future ask uses
  it (question standard Q11).
- **δ is a computational device, not part of the objective.** A
  discounted planner is acceptable only as an approximation of the bias
  criterion, with a stated bound on its loss against it. ~~δ = 1/180 stays
  provisional for the multi-node planner.~~ *(2026-11-26: above the hold budget the planner uses the certified prefix midpoint (decision "Problem 49 answered"), and below it the undiscounted improvement step of [note 75](75-planner-objective-below-hold-resolution.md); δ = 1/180 stays provisional only outside both regimes.)* The resolution of 48 Q1(d)
  rules out a positive all-state safe rate. In regime H the continuing-player rule attains full gain with finite deficit. It also attains the class-wide minimax quit loss of one, a score shared by every delay-blind policy. In regime L the planner has certified gain gaps on all three benchmarks. [Problem 49 results](49-planner-certificates-and-quitting-resolution.md)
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
