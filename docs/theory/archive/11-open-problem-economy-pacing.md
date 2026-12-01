# Open problem: pacing an incremental economy around a learning schedule it can't move

Fourth research ask, 2026-11-24. The earlier asks (02, 04, 06) were about the
inner loop: which reviews and lessons a learner should do. This one is about
the outer loop: the currency that buys new topics. It is self-contained; no
knowledge of 02–08 is needed.

**Research resolution.** The companion note proves the calibrated static
front for a player who saves, the sharp bound when all lump payments are
zero, and an aligned posted design for observable recall. It also shows
why the unrestricted static front depends on the player's discretionary
spending rule. [Q1–Q3 proofs and assumptions](12-economy-pacing-resolution.md)

The follow-up note resolves performance-indexed income, several currencies,
and the study-funded harvest. It gives the sharp cap cost on a calibrated
path and tests which interval rates equalize earnings across the simulated
learners. [Expanded Q1, Q4 and Q5](13-performance-currencies-harvest.md)

**What it means for the game:** [status after 11–13](../14-economy-status.md).

## Summary

Our game is an incremental ("idle") game in which a player's income comes
from what they have learned, and new topics must be bought with that income.
The timing of learning is not ours to choose: a fixed mastery-learning
scheduler decides when a learner is ready for a new lesson, and that is
usually a day or more apart. The economy has to fit around it. We want two
things that pull against each other:

- **No artificial waiting.** When the scheduler is ready to teach a topic,
  money should almost never be the reason it can't happen.
- **Money that matters.** The player should almost never have so much money
  that spending it involves no choice.

Players differ in pace by a factor κ (we expect about 3), and they come and
go irregularly. Section 2 proves that if each topic's income doesn't
reward the faster player more than the slower one, then keeping the fastest player
unblocked and the slowest player money-bound forces prices to grow by more
than a factor κ − 1 per topic under the pointwise, single-slot assumptions
below, and makes earlier lesson intervals contribute little compared with
recent ones. Numerically, that design then still blocks fast
players whenever they get two lessons in one session. Section 3 asks for
the exact trade-off, the best designs, and whether the escapes from that
result (paying per lesson, capping savings, adapting to the player's pace)
cost us anything else, in particular the alignment between earning money and
learning well. Question 4, added after the first three were sent,
asks whether several currencies, each produced by particular skills, avoid
the steep growth. Question 5 asks how the new study-funded harvest should
pay for longer review intervals.

**What we're asking for.** Earlier rounds taught us that the useful answer is
the strongest complete result on a well-defined problem, not the one most
likely to be easy. Each question below states the full result we want first.
Partial results are listed after it as fallbacks, not as the target. Negative
results (impossibility, lower bounds) are as useful as constructions,
provided they are tight or come with the matching construction.

## 1. Model

### 1.1 What the inner loop looks like from the economy

Time t ≥ 0 is measured in days. An **environment** e describes one player
and fixes:

- **Sessions.** The player is present at times 0 < t₁ < t₂ < …, with gaps
  Δₖ = tₖ − tₖ₋₁ (t₀ = 0). Purchases happen only at sessions.
- **Readiness.** A counter z(t) of lessons the scheduler is ready to give
  grows at rate λ(t) while z < L̄ (L̄ is the most a session will ever hold),
  where λ(t) ∈ [λ₋, λ₊] is measurable. At session k the scheduler offers
  ℓₖ = ⌊z(tₖ)⌋ **lesson slots**, and z drops by ℓₖ.
- **Purchase gate.** Each lesson needs a purchased topic. A slot that can't be
  filled because the player can't afford a topic is **blocked**: the lesson
  is lost (the scheduler spends the time on reviews instead). This is
  assumption **A0 (open loop)**: (Δₖ, ℓₖ) don't depend on the economy. A
  closed-loop treatment, where blocking also changes later readiness, is
  welcome but not required.
- **Reviews** need no money. They happen on the scheduler's clock and may
  raise income (in our current design, a review permanently boosts its
  topic's output).

The **environment class** 𝓔 = 𝓔(λ₋, λ₊, L̄, δ₋, δ₊) is every environment of
this form with Δₖ ∈ [δ₋, δ₊]. Its pace ratio is **κ = λ₊/λ₋**.

**Our calibration:** δ₋ = 1 day (the scheduler releases reviews and lessons
daily), δ₊ = 7 days (a week away), L̄ = 2, and λ ∈ [0.3, 1] lessons per day,
so κ ≈ 3. (In our scheduler simulations at a fixed 15 minutes a day, ability
alone gives κ ≈ 1.25: 107 against 134 topics in 180 days. Daily time budgets
vary between players by several times, and the economy can't assume one, so
κ = 3 is conservative only in the sense of being modest.) A full course is
about N = 200 topics.

> **2026-12-01:** the values λ₊ = 1 and L̄ = 2 in this calibration no
> longer hold, and nothing may rest on them. They were measured from the
> scheduler when a lesson took about 8.5 minutes, so the 15-minute day fit
> one. Lessons are now planned at a careful correct run (decision
> 2026-12-01 "Lessons are priced at a careful correct run"; grade 4's
> median is about 4 minutes), and the student may take as many lessons a
> day as they want (Anthony, 2026-12-01). λ₊ and L̄ are therefore not
> bounded by the game. The results of notes 12–14 are stated for any
> pace bounds and any L̄ ≥ 1, so they stand as stated. Who the coin
> reference is under an unbounded pace is note 90 §1 as amended.

### 1.2 Economy designs

The player's money is M(t) ≥ 0. A **design** D specifies:

1. **Time income.** Between sessions, dM/dt = r(t) while M < C(t), and 0
   once M reaches the **cap** C(t) ∈ (0, ∞]. The income lost to the cap is
   **forfeited**.
2. **Lump payments.** When a lesson (or review) is completed, M increases by
   π ≥ 0. Lumps are action-indexed income, the "XP" that our design
   principles try to avoid, so we measure how much of the income they carry.
3. **Topic prices.** P_{k,j} is the price of the j-th topic bought in session
   k. (Prices may vary within a session; "price indexed by knowledge" makes
   P_{k,2} the price of the next topic after the one just bought, while
   "price posted at session start" makes all topics in a session cost the
   same.)
4. **Sinks** (optional): purchases that don't unlock lessons. *Neutral* sinks
   change nothing but M (cosmetics, our single "wonder"). *Upgrades* raise r.

Two information classes:

- **𝒟_K, knowledge-indexed (static).** r, C, π and P are fixed functions of
  the player's learning history (which lessons and reviews were done, with
  which outcomes) and of what was bought. They don't depend on clock time,
  attendance or the player's identity. This is the design we currently
  intend: income comes from what you know, and prices can be authored.
- **𝒟_H, history-indexed (adaptive).** r, C, π and P may also depend on clock
  time and session times (so, for instance, on an estimate of the player's
  pace), subject to two rules. **Posted:** P_{k,·} is fixed by the end of
  session k − 1. **Wealth-neutral:** nothing depends on M or on purchases
  other than which topics were bought, so saving or spending never moves
  prices.

### 1.3 The player (Questions 1 and 2)

**Topic-first:** at each session the player buys topics for as many slots as
they can afford, in order, and spends nothing else until every slot is
filled. Which frontier topic they pick doesn't affect anything measured here,
since prices are per purchase, not per topic. Question 3 replaces this player
with a strategic one.

### 1.4 What we measure

For a design D, an environment e and the topic-first player, with long-run
quantities taken as lim sup (or lim inf for ι) over sessions:

- **Blocking** β(D, e): the fraction of lesson slots blocked for lack of
  money. This is the "artificial waiting".
- **Abundance** α(D, e): the fraction of sessions with ℓₖ ≥ 1 at which the
  player's money on arrival covers the ℓₖ topics *and one more*. At such a
  session money constrains nothing the player can do with topics. This is
  "so much money that spending is meaningless". If neutral sinks exist,
  money spent on them counts towards abundance too: define αₛ as the
  long-run share of income spent on neutral sinks, and report both.
- **Forfeiture** φ(D, e): the share of time income lost to the cap. Our
  principles forbid punishing absence (nothing breaks, nothing is lost), so
  φ > 0 has a real cost.
- **Idle share** ι(D, e): the share of all income that is time income rather
  than lumps. ι = 1 is a pure idle economy; ι = 0 is pay-per-action.
- **Growth** γ(D, e): lim sup over n of the ratio of time income after the
  (n+1)-th lesson to time income after the n-th. Steep growth makes old
  knowledge worthless as income (see Corollary 2) and the numbers enormous
  (γ^N over a course).

The robust performance of D is m(D) = (sup_e β, sup_e α, sup_e φ,
inf_e ι, sup_e γ), with sup and inf over e ∈ 𝓔. The **achievable region**
ℛ(𝓔, 𝒟) is the set of vectors weakly dominated by some m(D), D ∈ 𝒟, and its
Pareto front is the answer to "what is the ideal balance".

## 2. What we already know

### Proposition 1 (slower players are richer per lesson)

Let D ∈ 𝒟_K have no cap, no lumps and no sinks. Let e and e′ be environments
with the same sequence of lesson sessions and slot counts, where each
interval between consecutive lesson sessions in e′ is at least κ times the
corresponding interval in e. Assume that time income in e′ at any point is at
least the time income in e at the corresponding point (same lessons done).
This holds, for example, if income depends only on lessons done, or if
reviews only add boosts and the slower player has done at least as many.
Write Aₖ, Bₖ for money on arrival at, and on leaving, the k-th lesson
session in e, Sₖ for the amount spent there, and A′ₖ, B′ₖ for e′.

Suppose both players pick the same topics and their corresponding histories
give the same topic prices as long as the preceding purchases agree.
Compare income rates at equal fractions of corresponding inter-lesson
intervals, so that their receipts satisfy R′ₖ ≥ κRₖ. If no slot is blocked
in e, then no slot is blocked in e′, both buy the same topics at the same
prices, and for every k

> A′ₖ ≥ κ Aₖ + (κ − 1) Σ_{i<k} Sᵢ,  B′ₖ ≥ κ Bₖ + (κ − 1) Σ_{i≤k} Sᵢ.

*Proof.* Induction on k. Both start with no money. Up to their next purchase
the players have bought the same topics, so the equal-price hypothesis
applies. Let Rₖ be the money e earns between
its (k−1)-th and k-th lesson sessions (including any sessions without
lessons, where nothing is bought). Income in e′ is at least as high, for at
least κ times as long, so R′ₖ ≥ κRₖ. Then A′ₖ = B′ₖ₋₁ + R′ₖ ≥ κ(Bₖ₋₁ +
Rₖ) + (κ − 1)Σ_{i<k}Sᵢ = κAₖ + (κ − 1)Σ_{i<k}Sᵢ ≥ Aₖ ≥ Sₖ, so e′ is not
blocked, and B′ₖ = A′ₖ − Sₖ ≥ κ(Bₖ + Sₖ) − Sₖ + (κ − 1)Σ_{i<k}Sᵢ, which is
the second inequality. ∎

So the slower player always holds at least κ − 1 times everything ever spent.
Whether that is "too much" depends on how fast prices grow.

**The hypothesis is the important part.** Proposition 1 assumes the slower
player's income is at least the faster player's at the same point. That is
not forced by knowledge-indexed income. If a topic's income rate grows with
how well it is known (its memory stability, or equivalently the time until
its next review), a faster learner, whose stabilities grow faster, earns at a
higher rate. Our design intends exactly this: performing well should visibly
pay. With rates tuned so that income scales with pace, the slow player
earns no more per lesson than the fast one, and Proposition 1 and its
corollaries don't apply. This lever is only as good as the link between
memory state and pace, and pace has two sources:

- **Ability** (how fast stability grows, how often lessons fail). This shows
  up in the memory state, so performance-indexed income can track it.
- **Time budget and attendance** (15 minutes a day against an hour). Two
  players of equal ability but different budgets have similar memory states
  per topic and differ only in how many topics they learn per day. Income
  that depends on the memory state can't tell them apart, so Proposition 1
  applies to them with κ equal to the budget ratio.

In our simulations ability alone gave κ ≈ 1.25 and budget differences are
the larger effect, so this lever helps most where the problem is smallest.
Q1 asks how far it goes.

### Corollary 1 (money-binding needs prices to outgrow the pace ratio)

In the setting of Proposition 1, suppose the slower player is never abundant
at a single-slot lesson session. Then at every such session k,

> P_{k,2} > (κ − 1)(P_{k,1} + Σ_{i<k} Sᵢ).

If prices are indexed by knowledge (P_{k,2} is the next topic's price) and
every lesson session has one slot, the n-th topic price Pₙ satisfies
P_{n+1} > (κ − 1) Σ_{i≤n} Pᵢ. Total spending thus increases by a factor
strictly greater than κ at each step. Its asymptotic exponential base can
equal κ, as the companion note's single-slot construction shows.

*Proof.* Non-abundance means A′ₖ < P_{k,1} + P_{k,2}. Since e isn't blocked,
Aₖ ≥ P_{k,1}, and Proposition 1 gives A′ₖ ≥ κP_{k,1} + (κ − 1)Σ_{i<k}Sᵢ. ∎

### Corollary 2 (earlier lesson intervals produced less income)

Under the assumptions of Corollary 1 with κ ≥ 2, knowledge-indexed prices,
single-slot sessions, and equal intervals between lessons in e, the mean
time-income rate in the interval j lessons ago is less than **2/(κ − 1)ʲ**
of the mean rate in the current interval.

*Proof sketch.* Non-abundance of e′ at session k − 1 gives
B′ₖ₋₁ < P_{k−1,2} = Pₖ, so Bₖ₋₁ < Pₖ/κ by Proposition 1. Since e isn't
blocked at k, Rₖ ≥ Pₖ − Bₖ₋₁ > (1 − 1/κ)Pₖ. Non-abundance of e′ at k gives
κRₖ ≤ A′ₖ < Pₖ + P_{k+1}. So R_{k−j}/Rₖ < (P_{k−j} + P_{k−j+1})/((κ−1)Pₖ)
< 2/(κ − 1)ʲ, because Corollary 1 makes prices increasing (κ ≥ 2) with
Pₖ ≥ (κ − 1)^{j−1} P_{k−j+1}. With equal intervals, Rₖ is proportional to
the interval's mean rate. This is also the post-lesson rate if production
is constant between lessons. ∎

With κ = 3, the interval ten lessons ago produced less than 0.2% of the
current interval's income. The same bound applies to the present contribution
of topics already learned then if their combined mean output has not grown.
A review that boosts an old topic can change that comparison. Question 3
asks whether the money-optimal choice tracks the learning-optimal choice
under the actual reward rule.

**Bursts make it worse.** At a two-day gap the calibrated scheduler can
offer either one or two slots from empty readiness. In a strictly time-funded
economy, an arrival balance that covers two quoted prices is abundant when
one slot is offered. A balance below that threshold blocks a purchase when
two are offered. Both choices reset readiness to zero. The sharp worst-case
trade-off and its matching construction are in the
[burst theorem](12-economy-pacing-resolution.md#the-sharp-obstruction-when-every-lump-is-zero).

### Numerical illustration

`sim/economy_pacing.py` (output in `sim/results/economy_pacing.txt`) runs a
scale-free version: time income and prices both grow by a factor h per
topic, so money measured in next-topic prices is a Markov chain. It uses our
calibration (four paces from 0.3 to 1 lessons per day, four attendance
patterns including a week away every two weeks, L̄ = 2) and reports the worst
case over these 16 environments:

| Design | Blocking | Abundance | Idle share |
|---|---|---|---|
| Pure idle, any h, cap or pricing, tuned for the fastest player | 0 | **1.00** | 1 |
| Pure idle, tuned so the slowest player is money-bound (h = 3, knowledge-indexed prices) | **0.50** | 0 | 1 |
| Best mix found with no blocking and no abundance (h = 2, lump 0.8 of a topic price per lesson) | 0 | 0 | **0.11** |

*Corrected 2026-11-24.* The first version of this table reported idle shares
up to 0.61 (at h = 6) because the script summed payments made at different
price levels as if they were the same currency. The researchers caught this
([12](12-economy-pacing-resolution.md#reading-the-numerical-illustration));
in a common currency that design's idle share is 0.0696, exactly their
figure. Recomputed, the grid's best idle share with no blocking and no
abundance is 0.05 at h ≤ 1.6 and 0.11 at any h from 2 up, with none at
h ≤ 1.3. Steeper growth doesn't help, because lumps paid at higher prices
dominate the total. Caps didn't help either. These are grid searches over a
crude model; the exact answers are in [12](12-economy-pacing-resolution.md)
and [13](13-performance-currencies-harvest.md), summarized in
[14](../14-economy-status.md).

## 3. Questions, most valuable first

### Q1. The exact trade-off for knowledge-indexed economies

> **Q1.** Determine the achievable region ℛ(𝓔, 𝒟_K) exactly, as a function
> of κ, L̄ and δ₋, δ₊, and give designs that attain every point of its
> Pareto front.

The ideal answer is a closed form (or an explicit finite-dimensional
optimization) for the front in (β, α, φ, ι, γ), with a proof that nothing in
𝒟_K does better, and an explicit optimal design family. For example: "the
optimal designs are scale-free with growth h*(κ, L̄), lump share
1 − ι*(κ, L̄), prices posted at session start except …; no cap is ever
optimal", or a proof that the optimal designs have some other structure.

Questions we would like the answer to settle on the way:

- **Performance-indexed income.** Let a topic's time income be a function
  g(s) of its memory state s (for example its stability, as in the note
  after Proposition 1), and model learners as a parametric family (for FSRS:
  a stability-growth multiplier and a lesson-success ceiling, as in our
  simulations in [10](../10-simulation-results.md)), with independent daily
  time budgets. Is there a g that makes per-lesson earnings independent of
  ability across the family? What is the remaining front when budgets vary
  by a factor κ_B and ability by κ_A? And does any such g keep reviews of
  old topics worth doing (Q3)?

- **Is a cap ever Pareto-optimal**, or do caps only trade forfeiture for
  things the other levers do better?
- **How does the front depend on L̄** (bursts) and on δ₊ (absences)? Is
  there a threshold such as κ > 2 or κ > L̄ + 1 beyond which some corner
  becomes unreachable?
- **Is maximal idle share at β = α = 0 strictly less than 1 for every
  κ > 1**, and what is it? Our toy gives about 0.61 at κ = 3.3, L̄ = 2,
  δ₊ = 7, with γ = 6.
- **The growth cost:** the least γ compatible with β = α = 0 at each idle
  share. Corollary 1 says γ > κ − 1 for ι = 1 and single slots.

Acceptable partial results, in decreasing order of value:

1. The front for the two-type case: one fast and one slow environment,
   deterministic and periodic (fixed gaps, fixed pace), with bursts.
2. The front for ι = 1 alone (pure idle economies): a tight lower bound on
   max(β, α), or on β for α = 0, as a function of κ and L̄.
3. The front within the scale-free family (Markov in normalized money),
   with a proof that scale-free designs are optimal or a counterexample.
4. A stochastic version with Poisson readiness and random gaps, with
   blocking and abundance probabilities in place of worst cases, and the
   exact asymptotics as they go to zero.

### Q2. What does adapting to the player buy?

> **Q2.** Determine ℛ(𝓔, 𝒟_H) for adaptive, posted, wealth-neutral designs.
> In particular, is the ideal corner (β = α = φ = 0, ι = 1, γ bounded
> independently of κ) achievable, exactly or in the limit of a long course?
> If pace can drift, give the optimal trade-off as a function of how fast it
> drifts, with matching lower bounds.

An adaptive design can, for instance, make time income proportional to an
estimate of the player's recent pace ("momentum"), so per-lesson earnings
stop depending on pace. The difficulty is that pace is unknown at the
start, changes over the course (hard topics take longer), and only reveals
itself through lessons and sessions, which the estimate then has to lag.
The most useful form of the answer:

- For pace λ(t) of total variation at most V over a course of N lessons,
  the optimal number of blocked or abundant sessions as a function of
  (N, V, κ, L̄, δ₊), up to constants, with an algorithm attaining it. A
  regret-style bound against the design that knows λ(t) is the form we
  expect.
- Whether the attaining design is **incentive-compatible**: a player who
  maximizes money gains nothing by skipping or delaying lessons, skipping
  sessions, or bunching sessions, beyond what Question 3 allows. If not,
  the price of adding that constraint.

Partial results: the stationary case (λ constant but unknown, the
identification cost); the two-type case; achievability of the corner with
bounded γ, even without rates.

### Q3. Can earning money and learning well be the same thing?

The topic-first player is a stand-in. A real player optimizes the game. We
need the economy not to reward bad learning. 01 §2.5 conjectures that paying
each action its marginal learning value makes game-optimal and
learning-optimal choices coincide, in the spirit of potential-based reward
shaping (Ng, Harada & Russell 1999).

**Setting.** The scheduler is the policy of 01 §2.6, with the learning
objective of 01 §2.5 (expected discounted, or long-run average, area under
recall, weighted by topic value). It is fixed and offers tasks. The player
controls:

1. which offered tasks to do in each session (they may skip reviews or
   lessons);
2. which frontier topic to buy, when the scheduler has no preference or the
   player overrides it;
3. how to spend money among topics and sinks;
4. optionally, when to hold sessions within [δ₋, δ₊].

The player maximizes the long-run growth rate of money,
lim inf (1/t) log M(t) (the natural objective in an exponential economy), or
another monetary objective if you think a different one is more realistic.
Call a design **aligned** (to within ε) if every money-optimal player policy
loses at most an ε fraction of the learning objective compared with
following the scheduler.

> **Q3.** Characterize the aligned designs in 𝒟_K and in 𝒟_H. Then give
> the Pareto front of Q1 and Q2 restricted to aligned designs, that is, the
> price of alignment. Or prove that alignment together with β ≤ ε and
> α ≤ ε is impossible for κ above an explicit threshold.

Specific things we'd like to know:

- Does Corollary 2 force misalignment in 𝒟_K? (Our guess: not
  necessarily, since review rewards could be global multipliers rather than
  boosts to the reviewed topic. Under log-growth objectives, a multiplier's
  value doesn't depend on which topic earned it. But we haven't checked the
  lesson-versus-review trade-off that then results.)
- Is the **log-potential design** aligned: time income proportional to
  exp(c·Φ(t)), where Φ is the learning objective's integrand (expected
  value-weighted knowledge held), with prices posted as multiples of it? If
  so, where does it sit relative to the front of Q1?
- Pace-indexed income (Q2) pays for lessons in aggregate, which may tempt a
  player to rush lessons and skip reviews. Is there an adaptive design that
  is both aligned and near the corner?

Partial results: the single-topic-chain case (the DAG is a path, so the
only player choices are skipping and spending); the case where the player
controls only spending (items 3 and 4); a counterexample showing a
natural design is misaligned, with the size of the loss.

### Q4. Several currencies, each made by particular skills

Added 2026-11-24 after the first three were sent, prompted by Anthony.
Idle games usually have several resources (money, wood, iron). In ours each
skill could produce its own mix of currencies, and a topic could be priced in
the currencies its prerequisites produce. That would echo the prerequisite
graph in the economy and, we suspect, weaken Corollaries 1 and 2.

**Model.** As in §1, with these changes:

- There are m currencies, money is a vector M ∈ ℝᵐ≥0, and time income is a
  vector r(t) ∈ ℝᵐ≥0. A learned topic T contributes income at rates
  ρ_T ∈ ℝᵐ≥0, which reviews of T may scale up (permanently).
- Each topic has a price vector P_T ∈ ℝᵐ≥0, and a purchase needs
  M ≥ P_T in every coordinate. Prices are now per topic, so which frontier
  topic the player buys matters. The topic-first player buys, for each
  slot, any affordable frontier topic, and the measures below take the
  worst case over those choices.
- There is no exchange between currencies. (A fixed exchange rate turns
  this back into one currency. Exchange at a loss is a design lever you may
  add, and we'd like to know whether it helps.)
- **Prerequisite pricing** means P_T is supported on the currencies produced
  by T's prerequisites. **Component pricing** is the special case where the
  currencies are the components of [01 §2.1](../01-formulation.md): topic T
  produces its new components, and P_T is supported on the components it
  shares with what it encompasses. Grouping components into one currency
  per cluster of topics (a "district") is the version we would build, since
  hundreds of currencies are too many for a player.

Blocking, abundance (the player could afford the offered slots plus one
more frontier topic), forfeiture and idle share are as in §1.4. Growth γ is
now measured per currency. One new measure:

- **Stranded share** σ: for each currency, the long-run fraction of its
  income that is never spent. Report the maximum over currencies. Several
  currencies can avoid abundance only by leaving money in currencies that
  nothing still needs (wood when everything costs iron). That is the same
  "money that doesn't matter" in another form, and σ counts it.

**What carries over.** Proposition 1's proof works one currency at a time.
So a player κ times slower still holds, in every currency, at least κ times
the faster player's stock plus κ − 1 times everything spent in that
currency. What may change is Corollary 1. Its steep growth came from money
accumulating in a single currency over the whole course. Under prerequisite
pricing, the stock a topic draws on is only as old as its prerequisites, and
a slow player's surplus may sit in currencies the remaining frontier doesn't
use.

> **Q4.** Determine the achievable region for knowledge-indexed
> multi-currency designs, in (β, α, σ, φ, ι, γ), as a function of the
> prerequisite graph and the assignment of currencies, and give designs
> attaining its Pareto front. In particular:
>
> (a) Is there a design with β = α = 0, ι = 1, per-currency growth γ
> bounded independently of N, and σ < 1? If so, what is the least σ, and
> what is the least number of currencies that achieves it, as a function
> of the graph's depth and width? If not, what is the obstruction?
>
> (b) Do prerequisite or component pricing attain the front, or come within
> a constant of it?
>
> (c) Q3 for component pricing. Here a review of a foundational topic raises
> the income of a currency that every topic built on it needs. Is the money
> value of a review then proportional to its learning value (to within a
> constant), and is the design aligned in Q3's sense?

Partial results, in decreasing order of value: (a) for layered graphs
(depth d, width w, each topic's prerequisites in the layer below); a
negative answer to (a) that pins down what forces growth or stranding;
(c) on a path or a tree; the two-type deterministic case of Q1 with two
currencies.

### Q5. How should a topic's income grow with its review interval?

Added 2026-11-24 after the decision recorded in
[`decisions.md`](../../decisions.md) ("capped harvest funded by study"). The
economy now works like this:

- Money is earned only through study: each task (lesson or review) adds its
  **standard duration** τ to a harvest, at the current income rate r. The
  harvest is paid out over about a day. Calendar time spent away earns
  nothing. (In simulation this cut the money-per-topic gap between 15- and
  60-minute daily budgets from about 7× to about 1.5×;
  [`sim/budget_clock.py`](../../../sim/budget_clock.py).)
- The rate is r = Σ over learned topics T of g(I_T), where I_T is the time
  until T's next scheduled review (equivalently, at the scheduler's target
  retention, a fixed multiple of T's stability). g is increasing, so a
  successful review raises r and a failed one lowers it.

> **Q5.** Derive g from the objectives rather than by tuning. Specifically:
>
> (a) **Alignment.** For which g is the money-optimal player policy the
> learning-optimal one (Q3's sense, with the learning objective of 01 §2.5,
> under a daily time budget)? A natural candidate is g proportional to the
> shadow value of the topic's memory state in the scheduler's budgeted
> problem, for example the upkeep time it saves (review cost ÷ interval falls
> as I grows) or its marginal contribution to value-weighted recall. Note
> that at a fixed target retention, average recall barely depends on
> stability, so the value of a long interval is mostly the time it frees.
>
> (b) **Fairness across ability.** Stability grows faster for stronger
> learners, so a steep g pays them much more per topic. Which g makes money
> per topic learned (with the study clock above) nearly independent of
> ability across the learner family of [10](../10-simulation-results.md)? Is it
> compatible with (a)? If not, what is the trade-off between the two?
>
> (c) **Budget residual.** Topics of a low-budget player are older in
> calendar time and so have longer intervals, which a steep g rewards. How
> does the 1.5× budget residual depend on g?

Partial results: (a) on a single topic or a path; a simulation comparing
g(I) = 1, log(1 + I), √I and I on the existing simulator, reporting
alignment loss, the ability ratio and the budget ratio.

### Not asked (yet)

- **Per-topic prices on the prerequisite graph.** Prices here are per
  purchase. Varying them by topic is a tool for making the choice *between*
  frontier topics interesting, and would turn this into a combinatorial
  problem on the DAG. We'd rather know first whether per-purchase pricing
  can pace the game at all. If you find that per-topic pricing changes the
  answers to Q1–Q3, that is a result we want.
- **What makes a choice "meaningful"** beyond money binding (no dominant
  option, stakes that matter, decisions that a simple rule can't make).
  α is a necessary condition, not a definition. A better formalization that
  keeps Q1–Q3 well posed would be welcome.

## 4. What the answers would decide for us

- **If Q1's front is good enough at ι = 1** (pure idle) for our κ, we keep
  the current design: knowledge-indexed income and authored prices, tuned to
  the front.
- **If it forces ι well below 1**, the game must pay a share of income per
  lesson, and Q1 tells us exactly how much and at what growth rate. That is
  a design principle we'd have to revise (income "from what you know"),
  and we'd want the minimum.
- **If Q2's corner is achievable**, we'll use adaptive ("momentum") income
  with posted prices instead, provided Q3 says it doesn't reward rushing.
- **Q3** tells us whether "the game-optimal choice is the learning-optimal
  choice" (one of our founding requirements) is compatible with good
  pacing at all, and if not, which one to give up and by how much.
- **If Q4(a) is positive**, the economy uses several currencies, one per
  district, with topics priced in what their prerequisites produce. That
  would avoid both the steep growth and per-lesson pay, and Q4(c) would tell
  us whether it also makes reviewing old topics pay.

## References

- Ng, A. Y., Harada, D. & Russell, S. (1999). Policy invariance under reward
  transformations: theory and application to reward shaping. *ICML*.
- Zhang, H. & Parkes, D. C. (2008). Value-based policy teaching with active
  indirect elicitation. *AAAI*. (Changing an agent's rewards to induce a
  target policy.)
- Aubin, J.-P. (1991). *Viability Theory*. Birkhäuser. (Keeping a controlled
  system inside a target set under all disturbances, which is Q1's
  worst-case form.)
- Asmussen, S. & Albrecher, H. (2010). *Ruin Probabilities*, 2nd ed. World
  Scientific. (Money as a storage process with random inflows and lumpy
  demands, relevant to Q1's stochastic form.)
- Lattimore, T. & Szepesvári, C. (2020). *Bandit Algorithms*. Cambridge
  University Press. (Regret formulations for Q2.)
- Adams, E. & Dormans, J. (2012). *Game Mechanics: Advanced Game Design*.
  New Riders. (Game economies as resource flows.)
- Alharthi, S. A., Alsaedi, O., Toups, Z. O., Tanenbaum, T. J. & Hammer, J.
  (2018). Playing to wait: a taxonomy of idle games. *CHI*.
- Hunicke, R. (2005). The case for dynamic difficulty adjustment in games.
  *ACE*. (The game-design precedent for Q2.)
- Our earlier notes: [01](../01-formulation.md) (the learning objective and
  scheduler) and [10](../10-simulation-results.md) (the simulated learners
  behind the calibration).
