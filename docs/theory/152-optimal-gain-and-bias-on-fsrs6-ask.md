# 152. Optimal gain and bias on FSRS-6

**Status:** ask (Claude, 2026-12-07); **sent to the researchers, then held.** The project lead ruled the same day (12-07 02:26) that the schedule does not bend to a player who reviews less than it asks, so it no longer plans around a daily budget: Q3 and Q4 (budgets below the hold budget, long rotations) are moot, and Q1–Q2 assume time costs nothing, which with no budget makes every skill due every day; a follow-up withdrawing the moot parts goes to the researchers once that rule is settled. Governs: whether the planner's hold rule is gain- and bias-optimal, its bias loss against the best schedule, and the rotation certificate at long periods. Self-contained: everything it uses is stated below. Follows [ask 150](150-planner-certificates-on-fsrs6-ask.md), whose [answer](archive/150-planner-certificates-on-fsrs6-revised-answer.md) proved that against the ceiling H every policy's total deficit is infinite.

## 0. The problem in one paragraph

A study game schedules reviews of skills under a published memory model (FSRS-6). Its objective is long-run average recall (the gain), then, among gain-optimal schedules, the bias. An earlier answer showed that the total shortfall against perfect, permanently capped recall is infinite for every schedule, so that yardstick gives no finite bound. The right yardstick is the best achievable schedule. We ask: when the daily budget allows every skill to be reviewed every day, is "review everything every day" gain-optimal and bias-optimal, and if not, what is, and by how much does the daily rule fall short? We also ask for the existing rotation certificate at longer rotation periods.

## 1. The model

**Units and nodes.** A finite set of units U. A fixed directed acyclic graph over nodes; node v has a unit set K(v) ⊆ U, its own new unit plus every unit it contains, and K(w) ⊆ K(v) whenever w is a predecessor of v. n = number of nodes = |U|; k_v = |K(v)|. A node is learned by one lesson, in topological order (a node is on the frontier when all its predecessors are learned).

**Memory of a unit** (FSRS-6, published default weights, fixed difficulty, capped and floored stability). A learned unit u has stability S_u ∈ [f, C] (days) and the time t_u of its last practice. Its recall at age a = t − t_u ≥ 0 is

  R(S, a) = (1 + F·a/S)^(−c), c = 0.1542, F = 0.9^(−1/c) − 1 ≈ 0.98034649,

so R(S, S) = 0.9. Practising a unit is a retrieval at its current recall R: it succeeds with probability R and then

  S ← min(C, S·(1 + e^{1.8722}·(11 − D)·S^(−0.1666)·(e^{0.796·(1 − R)} − 1))),

and otherwise (a lapse)

  S ← max(f, min(S / e^{0.5425·0.0912}, 1.4835·D^(−0.0614)·((S + 1)^{0.2629} − 1)·e^{1.6483·(1 − R)})),

with D = 5, C = 3650 days and f = 0.001 days. Retrieval outcomes of different units on the same day are independent given the states. A successful lesson sets its new unit to S₀ = 0.28421 days at age 0 (take this value as given).

**Practice and budget.** A review of node v retrieves every u ∈ K(v) and costs c_v = 1.5 + 0.5·k_v minutes. A lesson on a frontier node v costs ℓ_v = 8 + 0.5·k_v minutes, retrieves K(v) minus its new unit, and succeeds with probability 0.9·∏ R_u over those units. Each day has a budget of B minutes. Covering a unit twice in a day is the same as once.

**Clock.** Day d runs from time d to d + 1. Decisions are made at time d. A day's practice is placed at the day's end: each covered unit is retrieved once at time d + 1 with the recall it has then, and t_u ← d + 1. Practice on consecutive days is one day apart, practice j days apart is at age j. Recall is integrated continuously over each day using the state at its start.

**Who chooses.** The scheduler chooses each day's reviews and lessons; when it takes a lesson, it offers frontier nodes and the player picks among them adversarially.

**Objective.** Learned node v earns ∏_{u∈K(v)} R_u(t) per unit time. The gain of a policy π from state x is g^π(x) = liminf_{T→∞} (1/T)·E ∫₀^T Σ_v ∏ R_u dt; g*(x) = sup_π g^π(x). Among policies with g^π = g*, the bias is h^π(x) = limsup_{T→∞} E ∫₀^T (Σ_v ∏ R_u − g*) dt, and h*(x) = sup over those policies. The bias loss of π is h*(x) − h^π(x), defined when g^π = g*.

**Regime H.** B_hold = Σ_{v maximal} c_v (reviewing every maximal node covers every unit). Regime H is B ≥ max(B_hold, max_v ℓ_v): every unit can be reviewed every day, and every lesson fits a day.

**The daily rule π_D.** While some node is unlearned, take one frontier lesson a day (no reviews that day). Once every node is learned, review every maximal node every day.

## 2. What we worked out

- **The yardstick.** Ask 150's answer proved: with H = Σ_v ∫₀¹ R(C, t)^{k_v} dt, every policy from every state of every nonempty course has E Σ_days (H − day's earnings) = +∞, because each unit loses at a positive rate even at the cap (a retrieval fails with probability 1 − R(C, 1) > 0 and a lapse leaves the cap). So any finite bias statement must be against g*, not H, and requires the policy to be gain-optimal: if g^π < g*, the bias loss is infinite.
- **One unit, numerically.** For one node with one unit and no budget limit, relative value iteration on state (S, age), S on an 800-point log grid of [f, C] with linear interpolation in log S, ages 0..29, gives: the optimal policy reviews at age 0 (every day) at every grid stability; gain of daily review 0.9999693 = optimal to grid precision; reviewing every 2 days 0.9999064; every 3 days 0.9999037. This is numerical evidence only: no error bound, one unit, no product reward.
- **The previous hold rule.** The game's earlier rule rested a day whenever every unit had been practised the day before and some unit was below C (from a clock where next-day retrieval was at age 0). On this clock that rest day only lowers recall, and the game now follows π_D.
- **Rotation.** Ask 150's answer certified, for gaps j between retrievals with 2 ≤ j ≤ 43 and D = 5, a potential V(S) = b·log(C/S) with E[deficit over the interval] ≤ α·j + V(S) − E[V(S′)], where the deficit over an interval of j days from a fresh stability S is d_j(S) = j − ∫₀^j R(S, t) dt; α = 1/1000, b = 3.51 for j ≤ 6; α = 1/100, b = 37.2 for j ≤ 43. Beyond 43 only the floor bound R ≥ R(f, P) holds, which is weak (R(f, 42) ≈ 0.194). The game's rotation packs maximal nodes into m baskets that fit B and reviews one basket a day with a rest day between, so gaps lie in [2, P], P = 2m. A real course (327 nodes, k_v ≤ 2, B = 15 minutes) has P = 72, where only the floor bound applies.

## 3. Questions

**Q1 (gain in regime H).** In regime H, is π_D gain-optimal from every state, for every course? If yes, give g* (or a certified interval for it) computable from the closure sizes k_v. If no, give a gain-optimal policy computable each day in time polynomial in Σ_v k_v, and a counterexample on the smallest course where π_D is not gain-optimal.

**Q2 (bias in regime H).** For the gain-optimal policy of Q1, give a computable upper bound on its bias loss h*(x) − h^π(x) from every state x (all ages integer, stabilities in [f, C], any learned set), including the acquisition phase with the adversarial player. If the policy is bias-optimal after acquisition, say so; then the bound concerns acquisition only. If a bias-optimal policy differs from π_D, say how.

**Q3 (optional, below regime H).** For B_lesson ≤ B < B_hold, give a computable upper bound U*(B) on g* tighter than Σ_v ∫₀¹ R(C, t)^{k_v} dt (for example from a relaxation over review rates), so that g* − g^rotation can be bounded.

**Q4 (rotation at long periods).** Extend the rotation certificate to gaps 2 ≤ j ≤ P for P up to at least 200: for each P (or for a few P covering that range), the smallest α(P) you can certify with a common b(P), as exact rationals, so that the rotation's gain satisfies g ≥ n − Σ_v min(1, α(P)·k_v). If no α(P) < 1/k_max exists beyond some P, give that P and why.

## 4. What the answer must be

Bounds the game computes from the model above and the current state, with no fitted quantities, each stating when it is exact and its error otherwise, with a verifier that checks every numeric claim by outward-rounded interval arithmetic over the whole stability range. If a result fails, a counterexample on the smallest course where it fails.

## 5. What each answer changes

| Outcome | What the game does |
|---|---|
| Q1 positive for π_D | The hold rule is kept; the day log reports g* and that π_D attains it. |
| Q1 negative | The hold rule is replaced by the gain-optimal policy. |
| Q2 | The day log reports the bias-loss bound, and regime H's rollouts are scored undiscounted with the bias of the optimal policy at the leaf instead of a discounted value. |
| Q3 | The day log in the rotation regime reports how far the rotation's gain can be from the optimum, not from perfect recall. |
| Q4 | The rotation's gain bound stays meaningful at the budgets real courses have (P in the tens to hundreds). |
| Any negative | The counterexample is recorded and the game keeps its current planning for that regime. |
