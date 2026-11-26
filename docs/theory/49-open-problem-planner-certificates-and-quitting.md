# Open problem 49: what the course planner can certify, and whether quitting matters

**Answered under the 2026-11-26 addendum.** The game's three deficit ratios meet the factor-of-ten target, and all three maintenance gain gaps are below one node. From empty, a gain-optimal policy exists with finite bias and the supremum of gain-optimal biases is finite on every finite regime-L course. Q2(b) therefore selects O+. The full-class worst relative quit loss is 100%. [Addendum](#addendum-2026-11-26-the-model-the-game-runs-and-which-part-of-q2b-still-decides-anything) · [Proofs and benchmark results](49-planner-certificates-and-quitting-resolution.md)

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data or experiments. Written to the question standard (decision
2026-11-25; [Q1–Q13](../reviews/research-question-quality.md#the-standard-for-future-open-problems)).
It re-poses the two parts of [problem 48](48-open-problem-bias-terminal-value.md)
that its [resolution](48-bias-terminal-value-resolution.md) left unsettled:

- The multi-node planner has only the trivial certificate, "gain loss of at
  most N nodes", and no bias certificate.
- The quit question (48 Q2) was ill-posed. Its payoff is infinite for
  every policy, so its regret is undefined.

§2 settles what can be settled from existing results, without outside
research. The questions in §5 are what remains.

## 0. The problem in one paragraph

The scheduler maximizes gain, then bias ([note 46](46-the-learning-objective.md)).
Problem 48 showed that no discount rate is safe at every state, and that
the bias can be infinite on part of the state domain. §2 below shows where
the line falls: a budget B_hold computed from the DAG. At or above it, the
whole course can be kept at its ceiling, and the total deficit is the
right quantity to bound. Below it, every policy has infinite deficit, so
note 46's working form ranks nothing. Whether the bias still ranks
policies there is itself open. A real course at a real budget is very
likely below the line. We need (Q1) usable deficit bounds above the line,
(Q2) the gain and the status of the bias below it, and (Q3) a finite
version of the quit question.

## 1. Decision this sets

| Outcome | What the project does |
|---|---|
| Q1 positive: J is finite on regime H, with bounds L ≤ J ≤ U meeting the cost of C5 and U(∅)/L(∅) ≤ 10 on every regime-H benchmark | In regime H, `game/src/core/value.ts` uses (L + U)/2 at rollout leaves, and δ is removed there. The day log reports the summed slack certificate of Q1(c) as the bias-loss bound. |
| Q1 partial: bounds exist but the ratio exceeds 10 on some benchmark | The planner keeps δ = 1/180 provisional in regime H. The day log reports the continuation's certificate instead of "no finite bias bound". |
| Q1(a) refuted | Note 46's deficit form is restricted to the states the answer shows finite; this is recorded in note 46 and `decisions.md`. The planner keeps δ provisional. |
| Q2(a): bounds with ḡ − g_ ≤ 1 node on every regime-L benchmark | In regime L the planner uses the certified maintenance rule as its rollout continuation, and the day log reports gain loss ≤ ḡ − g_ in place of N. |
| Q2(a): gap above 1 node | The day log reports the gap anyway (it replaces N where smaller). The planner is unchanged. |
| Q2(b) positive: the bias is finite and attained from the empty start | Note 46 stands in regime L. A further ask for bias terminal values there follows, posed from the answer. |
| Q2(b) negative: the bias is ±∞ for every gain-optimal policy, all tie, or no gain-optimal policy exists | Note 46's second criterion does not rank daily decisions below B_hold. The objective is reopened for regime L as a research note. Until it is settled, the planner keeps δ provisional and the log reports only the gain bound. |
| Q3: worst relative loss ≤ 1% | Quitting is ignored by the scheduler, now with a measured number behind it. Recorded in `decisions.md`. |
| Q3: loss > 1% | The objective in regime H is amended to the minimax-regret policy of Q3, recorded as a decision with its cost to the continuing player (Q3's guard). |

## 2. What is settled here (Claude's derivation)

Model and notation as in §3 and §4. C = 3650 is the stability cap.

**The hold budget.** Let U be the set of units. Holding a node v at its
ceiling G_v on a day requires every unit of K(v) to be at the cap and
fresh at the start of that day. A unit is refreshed only by practising a
node that contains it (C2). A *maximal* node (one contained in no other
node) has its new unit in its own K only, so every day that keeps the
course at its ceiling reviews every maximal node. The maximal nodes'
K-sets cover U, since every node is contained in some maximal node.
Hence the least daily review time that keeps every unit fresh is

    B_hold = Σ_{v maximal} (1.5 + 0.5|K(v)|).

Let B_lesson = max_v (8 + 0.5|K(v)|). Then:

- **Regime H** is B ≥ max(B_hold, B_lesson).
- **Regime L** is B_lesson ≤ B < B_hold.
- Budgets below B_lesson leave some node unlearnable. Neither regime
  covers them, and this ask does not treat them.

**Regime L has infinite deficit for every policy.** Write c(x) for the
day's deficit Σ_v (G_v − r_v(x)), where r_v is the day integral of node v
and an unlearned node counts G_v. In regime L, no day can refresh every
unit. So on every day after the first, either some node is unlearned
(deficit G_v), or some unit has age at least one day. A unit at age ≥ 1
contributes at least

    ε = min_v [ G_v − ∫₀¹ R(C,t)^{|K(v)|−1} R(C,1+t) dt ] > 0,

because each factor is at most its fresh-cap value. Every policy thus has
deficit ≥ ε per day and infinite total. Note 46 §5's "form the scheduler
uses" is therefore defined only in regime H. Below B_hold the bias must
be taken relative to the optimal gain g*(B) < Σ_v G_v. Whether that bias
is finite is open (Q2b).

**Regime H: the deficit is finite at every state (sketch, to be
confirmed in Q1a).** This is the Q13 check for Q1:

- *Simplest instances.* For a singleton it holds by 48 §2 (B ≥ 2
  learned, B ≥ 8.5 from empty). For two roots at B = 8.5 it holds by
  48 §1 (policy A).
- *General case.* Use blocks:
  1. Review every maximal node once. This costs B_hold ≤ B and resets
     every age.
  2. Learn the unlearned nodes in any order the player picks.
  3. Grow units to the cap in topological order by rule (4) of 48 §2.
     Grow u_v by reviewing v only. Its other units are already at the
     cap, and any success leaves them there.
  4. Review every maximal node on one day.
- *Why it finishes.* Stability floors are protected on every trajectory
  (48 §2). Every age within a block is bounded. So the probability that
  all of a block's attempts succeed is bounded below by a positive
  constant, and a block has bounded length. The hitting time τ of
  "everything fresh at the cap" therefore has finite mean, J(x) ≤ N·E τ,
  and the target is held afterwards at cost B_hold ≤ B.
- *Not a usable bound.* This shows J is finite. It does not give a
  usable U.

**Where the game stands.**
- The stub course (§4, H1) has B_hold = 11.5 and B_lesson = 10. At the
  new-player budget of 15 minutes (`game/src/core/game.ts`,
  `assumedBudget`), it is in regime H.
- Each maximal node costs at least 2 minutes, so regime H at B = 15
  allows at most 7 maximal nodes. A 200-node course (note 11 §1.1) at
  that budget is in regime L unless its DAG has at most 7 maximal nodes.
- So regime L is very likely where the real course runs, and Q2 matters
  most.

## 3. Hard constraints (with sources)

- **C1. Objective.** Gain first, then bias, as in 48 C1 and note 46 §5.
  In regime H the bias-optimal policies are exactly those attaining J(x)
  (note 46 §5, its deficit form; 48 §2 for the singleton). In regime L, see §2 and Q2(b). Unit value is 1 per node
  (note 41 §1).
- **C2. Model.** Exactly 48 C2, the model of
  [note 41](41-open-problem-value-of-a-learned-unit.md) §1:
  - recall R_u(t) = (1 + a_u/(9 S_u))^(−1) at age a_u;
  - FSRS-4.5 default updates;
  - stability capped at C = 3650, and post-lapse stability at min(S, ·);
  - review cost 1.5 + 0.5|K(v)| minutes, lesson cost 8 + 0.5|K(v)|;
  - lesson success ρ ∏_{w∈G(v)} R_w;
  - g = s = 0;
  - the daily clock of the resolution of 41 §1 and of 48 §1.
  - **ρ = 0.9**, the game's value (`game/src/core/memory.ts`, `RHO`).
    State whether a result needs it or holds for all ρ ∈ (0, 1).
  - A result that also holds under the game's curve
    (1 + 19a/(81S))^(−1/2) should say so, as 48's resolution did.
- **C3. Who chooses.** The scheduler chooses reviews, the lesson count ℓ
  and an offer of min(ℓ + 1, |F|) feasible frontier lessons. The player
  picks adversarially among them (note 47; decisions 2026-11-24
  "Prototype scope" and 2026-11-25 "The lesson offer is one more than the
  lessons planned"). Every value below is the scheduler's minimum (or
  maximum) against the worst player.
- **C4. No learner data** (decision 2026-11-25). B is an input. The game
  sets it from the player's own study record (note 44), and nothing is
  estimated from other learners. The quit hazard enters only as the
  declared range of Q3.
- **C5. Planner shape.** At most 7 candidate plans, 10 days ahead, 8
  rollouts each (note 10; `game/src/core/planner.ts`).
  - A leaf value costs time linear in Σ_v |K(v)| times a factor the
    answer states.
  - A one-time precomputation per (DAG, B) is allowed if its cost is
    stated and polynomial in Σ_v |K(v)|. The budget the game assumes
    changes between days, which triggers it again.
- **C6. Day log** (decision 2026-11-25, "Planner guarantees after
  problem 48"). Each day the log states a gain-loss bound and a bias-loss
  bound, or says that none is finite. Any certificate the answer gives
  must be computable for that log within C5.
- **C7. No pressure, no punishment for absence** (decisions 2026-11-24:
  "No daily goal", and income capped so that absence leaves no pile of
  money). No answer may add a daily target or a penalty for days not
  played. The scheduler only chooses reviews, lesson counts and offers.

## 4. Definitions and benchmarks

- **State x.** The learned flags and the (S, D, age) of every learned
  unit at the start of a day. ∅ is the state with nothing learned.
- **G_v** = ∫₀¹ R(C, t)^{|K(v)|} dt, node v's daily ceiling.
- **r_v(x)** is v's day integral, and **c(x)** = Σ_v (G_v − r_v(x)).
- **J(x)** = inf over scheduler policies, sup over player choices, of
  E_x Σ_{t≥0} c(X_t).
- **g\*(x)** is the greatest long-run average (lim inf) of
  Σ_v r_v(X_t), against the worst player.
- **Bias in regime L.** For a policy with gain g\*(x), the Cesàro
  lim inf of the partial sums Σ_{t<T} E[Σ_v r_v(X_t) − g\*(x)].
- **Slack.** b(x, a) = c(x) + E J(X_a) − J(x), as in 48 (7).
- **Quit time T_q.** Each morning, before acting, the player has stopped
  for good with probability h, so P(T_q ≥ k) = (1 − h)^k for k = 0, 1, ….
  After T_q there are no actions, and recall keeps decaying under C2.
- **K(t)** = Σ_{v learned} ∏_{u∈K(v)} R_u(t), the nodes the learner
  could perform at time t. It lies in [0, N].
- **Hazard-aware payoff.** Q_{h,τ}(π, x) = E_x^π[K(T_q + τ)], the
  knowledge held τ days after stopping. Its optimum is
  Q\*_{h,τ}(x) = sup_π Q_{h,τ}(π, x).

**Benchmarks.** Each node is listed with the nodes it contains directly.
Here |K(v)| is the number of units in v's containment closure, and ρ = 0.9.

| Name | DAG | B (minutes) | Regime | Source of B |
|---|---|---|---|---|
| S1 | one root | 8.5 | H | least budget that learns it (48 §2) |
| H1 | a; b ⊃ a; c; d ⊃ c; e ⊃ c, a; f ⊃ c; g ⊃ f, a | 15 | H (B_hold 11.5, B_lesson 10) | the stub course's shape; new-player budget, `assumedBudget` |
| H2 | path of 20 nodes, each containing the previous | 18 | H (B_hold 11.5, B_lesson 18) | least budget that learns the whole path |
| L1 | 5 independent roots | 8.5 | L (B_hold 10) | the smallest root-only regime-L instance: 2N > B ≥ 8.5 needs N ≥ 5 |
| L2 | 20 independent roots | 15 | L (B_hold 40) | new-player budget |
| L3 | H1's shape | 10 | L (B_hold 11.5, B_lesson 10) | least budget that learns H1 |

## 5. Questions

**Q1. Regime H: deficit bounds the planner can use.**
- (a) Prove or refute: J(x) is finite at every regime-H state and is
  attained by a stationary scheduler policy. §2 gives a sketch.
- (b) Give computable L(x) ≤ J(x) ≤ U(x) on regime H. U must be the
  deficit of a stated gain-optimal continuation, or an upper bound on
  it; rule (4) of 48 is the singleton case. Cost limits are in C5.
  Report U(∅)/L(∅) on S1, H1 and H2. The same formula must apply to
  every DAG: no benchmark-specific constants.
- (c) Give a per-day slack bound b̂(x, a) ≥ b(x, a) for the planner's
  executed action, computable within C5, as 48 (7) does for the
  singleton.
  - State the conditions under which E Σ_t b̂ is finite. By 48 (8),
    that certifies zero gain loss and a bias loss of at most that sum.
  - Give that sum's value, or a bound on it, on S1, H1 and H2 for the
    planner using (L + U)/2 at its leaves.

Fallback, in order: (a) with (b) on H2 and on the class of independent
roots; (a) alone.

**Q2. Regime L: the gain, and whether the bias ranks policies.**
- (a) Give a computable upper bound ḡ(x) ≥ g\*(x). Also give a stated
  scheduler rule, computable within C5, whose certified gain is at least
  g_(x). Report ḡ − g_ at ∅ on L1, L2 and L3.
- (b) Prove or refute the following for every regime-L budget, from ∅:
  a gain-optimal scheduler policy exists, its bias (§4) is finite, and
  the bias is maximized by some gain-optimal policy. If refuted, say
  which part fails, using the simplest instance that shows it.
  - If the bias is +∞ for a gain-optimal policy, say whether all
    gain-optimal policies with infinite bias tie, which would make the
    criterion unable to rank today's decisions (note 46 R4).
  - Note for the researcher: the passive recall integral of a root
    under C2 diverges (48 §4). Learned roots that are never reviewed
    again are therefore a candidate source of +∞ bias at zero cost in
    gain.

Fallback: (a) and (b) on L1; then (b) alone on L1.

**Q3. Whether quitting matters (finite form).**
- Domain: regime H, hazards h ∈ (0, 1/667], delays τ ∈ [0, ∞), and start
  states with Q\*_{h,τ} > 0. That is every regime-H state except ∅ when
  h = 1, which the range excludes.
- Let Π\* be the scheduler policies that attain J(x). If Q1(a) is
  refuted, the domain shrinks to the states where J is finite and
  attained, as the answer to Q1(a) identifies them, and Π\* is taken
  there. This is a restriction of the domain, not a premise: Q3 is
  asked in either case.
- Compute the worst relative loss

      Λ = sup over h, τ, x and π ∈ Π\* of 1 − Q_{h,τ}(π, x) / Q\*_{h,τ}(x),

  and state whether Λ ≤ 1%.
- If Λ > 1%:
  - Give a scheduler policy whose worst relative loss over the same
    range is within 0.1 percentage points of the infimum over all
    policies.
  - Report that policy's gain and its deficit J at ∅ on S1, H1 and H2,
    so the project sees what it costs a player who never stops.
- Also give, as a function of the C2 parameters, the largest h at which
  Λ stays at most 1%. State how the verdict changes if the upper end of
  the range is halved or doubled.

The hazard range is note 11's calibration, as in 48 Q2. N = 200 nodes at
the slowest pace of 0.3 lessons a day needs about 667 days, so the range
covers every hazard whose expected stay is at least one slowest course.

At τ = 0, Q equals h times the discounted sum of morning knowledge at
β = 1 − h. A large Λ there would give a discount rate a source. τ > 0
counts what the learner keeps after stopping, which note 46 §3 requires
(mastery is retained ability). Taking the supremum over every τ means no
horizon has to be chosen.

Fallback: Q3 on S1, then on H2.

## 6. What the answer must be

Formulas, bounds and rules the game computes from C2, the DAG, B and the
current state, with no fitted quantities. Each one states:
- when it is exact, and its error otherwise;
- its cost per evaluation and any precomputation (C5);
- its numeric value on the named benchmarks.

Counterexamples give the instance and a check that can be verified with
rational arithmetic, as 48 §1 did. A result that needs only monotonicity
and the cap should say so.

## 7. Q13 check: every requested quantity is finite on its domain

| Quantity | Finite because | Simplest instance checked |
|---|---|---|
| J(x), regime H | §2 sketch (asked to confirm in Q1a) | S1: 48 §2. Two roots at 8.5: 48 §1 |
| L, U, b̂ | required finite by the ask | S1: 48 (5)–(7) |
| U(∅)/L(∅) | L(∅) ≥ c(∅) = Σ G_v > 0 | S1: L(∅) ≥ G > 0 |
| g\*, ḡ, g_ | in [0, Σ_v G_v] | L1: at most 5 G |
| Regime-L bias | not requested as a number. Q2(b) asks whether it is finite (a truth value). Values are asked only after a positive answer, in a new ask. | L1 |
| E Σ b̂ | may be infinite. Q1(c) asks for the conditions under which it is finite and treats infinite as "no certificate". | S1: 48 §3 |
| Q_{h,τ}, Q\* | K ∈ [0, N] | S1: Q ≤ 1 |
| Λ | each ratio is in [0, 1] where Q\* > 0, and the domain excludes Q\* = 0 | S1 with h = 1/667, τ = 0: Q\* ≥ (1 − h) ρ R > 0 from ∅ |
| Largest h with Λ ≤ 1% | in (0, 1/667], or "none", which the answer says | S1 |

Tails were checked. Regime-H deficits are summed against a target that
can be reached (§2). Q is a value at a single time, not an integral over
the tail, so 48 §4's divergence cannot recur.

## 8. Latitude check

- **Q1.** One researcher might give tight bounds for root-only DAGs and
  loose ones for deep DAGs; another, uniform loose bounds. Both comply.
  The decision depends only on the reported U(∅)/L(∅) on the three fixed
  benchmarks against the threshold 10. The threshold comes from note 46
  §4: the criterion exists to separate a one-year from a ten-year policy,
  and a certificate looser than ×10 cannot. So the two answers cannot
  pick different rows except by their numbers.
- **Q2.** (a) is a number per benchmark against "1 node", which is
  sourced: the unit value of note 41 §1, against the current certificate
  of N nodes. (b) is a proof or refutation, and §1 maps every outcome,
  including each way it can fail, to a fixed action.
  - Risk: a researcher could prove (b) for L1 only. The fallback order
    states that this decides nothing for L2 or L3, and the planner then
    stays unchanged in regime L.
- **Q3.** The hazard law, its range, the payoff, the τ range, the 1%
  threshold and the policy set Π\* are all fixed. A compliant answer is a
  number and a yes or no, which selects one row.
  - 1% is the one tolerance here, carried over from 48 Q2 as the level
    below which the project treats two policies as equal. The halved and
    doubled range shows whether the verdict depends on the range's
    endpoint.
  - Proxy guard: a minimax-regret policy that bought far-future root
    stability at the continuing player's expense would have to report
    its gain and J. A drop in gain cannot be hidden.
- **Objective.** Fixed (C1). Where it may fail to rank (regime L), Q2(b)
  asks whether it does, instead of assuming it.

## Addendum 2026-11-26: the model the game runs, and which part of Q2(b) still decides anything

This is a correction under step A8 of [`research-asks.md`](../research-asks.md). The text
above is unchanged. This request was written to the Q1–Q13 standard,
before the construction existed. Two of the construction's steps would
have caught the problems below. It is read against the
[research note](49-planner-certificates-and-quitting-resolution.md) at
commit `082a5a6`.

### 1. Where the outcome table is applied (A2, A3)

Step A3 requires the operating point to be the model the game actually
runs. C2 above names the model of note 41 §1, which has variable FSRS
difficulty and the rational recall curve. It asks only whether a result
also holds on the game's curve. The game's model differs on both counts:

| Input | Value where the game runs | Source |
|---|---|---|
| Difficulty | Fixed at D = 5, with no difficulty update | `game/src/core/memory.ts` (header); `sim/mastery_sim.py`; `game/constants.inputs.json` (`DIFF`) |
| Recall curve | (1 + 19a/(81S))^(−1/2) | `game/src/core/memory.ts` (`recall`); [resolution of 41](41-learned-unit-value-resolution.md) §1 |
| ρ, cap, costs, budgets, benchmarks | As in C2 and §4 above | Unchanged |

So the project reads every row of §1 in the game's model:
- A result proved at fixed difficulty on the game's curve decides the
  game's row.
- A result proved only for variable difficulty, or only on the rational
  curve, leaves the game's row undetermined.
- Results under C2 as stated are still welcome and are recorded. They
  decide nothing that the game-model result has not already decided.

No other input has changed with a source:
- No course built by procedure P exists yet, because neither the grade 4
  DAG stage nor the Book I DAG stage has run. So no larger instance has a
  source. The earlier grade 4 DAG was deleted on 2026-11-25 for skipping
  P, so it does not count as one.
- The durations stage (note 67) will price lessons from compiled items,
  but it has not run for any subject. Until it does, the costs in C2
  stand.

### 2. Q2(b) holds three unknowns, and the third separates nothing (A4, A5)

Step A5 splits "exists, is finite and is attained" into three unknowns,
taken in order. Each is read at the game's model, from ∅, on every
regime-L benchmark:

- **U1.** A gain-optimal scheduler policy exists.
- **U2.** The supremum h\*(∅) of the biases (§4) of gain-optimal
  policies is finite, and some gain-optimal policy has a finite bias.
- **U3.** Some gain-optimal policy attains h\*(∅).

Q2(b) has two options in §1:
- **O+:** note 46 stands in regime L, and a further request for bias
  terminal values there follows.
- **O−:** the objective is reopened for regime L. This is the action for
  the case where the criterion cannot rank today's decisions (note 46 R4).

**A4 for U3.** Suppose U1 and U2 hold. Then three things follow:
1. Every gain-optimal policy has a bias in [−∞, h\*(∅)]. So any two
   policies the scheduler must choose between are ranked by their biases.
   That meets R4.
2. Every finite value below h\*(∅) is the bias of some gain-optimal
   policy. This is the research note's result "Every finite bias below the
   empty-start supremum is attainable". So the scheduler can come within
   any margin of the optimum.
3. At fixed difficulty, the research note's section "What would establish
   attainment of the greatest bias" builds a bounded potential h. It has a
   nonnegative one-step slack d(x, a) for every action, and it gives an
   exact bias formula for every policy of finite total slack. That
   potential is the terminal value that O+'s further request would ask
   for.

None of points 1–3 uses attainment. Both answers to U3 therefore select
O+. By A4's second exit, U3 is not an unknown of this request.

**Corrected rows for Q2(b) (A6),** at the game's model:

| U1 and U2 | Action |
|---|---|
| Both hold | O+ |
| No gain-optimal policy exists, or every gain-optimal policy has bias −∞ | O− |
| h\*(∅) = +∞ | The original negative row applies unchanged, with its sub-question on ties |
| Not determined | Status quo (no decision) |

**Where the research note stands on these rows.** It proves U1 and U2
from ∅ on every finite regime-L course at fixed difficulty, on either
curve. The proofs are in "Bounded positive surplus and existence of a
finite-bias policy (fixed difficulty)" and the existence results before
it. So Q2(b) lands in the O+ row at the game's model. Attainment, at fixed
or variable difficulty, no longer changes any action this request can
take. The researchers do not need to continue that work for this
request.

The other parts are unchanged:
- Q1 and Q2(a) are applied by their own rows in §1.
- Q3 was applied on 2026-11-25.
