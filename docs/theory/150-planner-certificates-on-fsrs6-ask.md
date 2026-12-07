# 150. The planner's certificates on FSRS-6

**Status:** ask (Claude, 2026-12-07), restated the same day after the first answer ([archive](archive/150-planner-certificates-on-fsrs6-answer.md)) showed the model as first stated admits no certificate; answered for the restated model ([archive](archive/150-planner-certificates-on-fsrs6-revised-answer.md)): no finite total deficit relative to H exists for any course (Q1, Q3); rotation is certified for every finite period (Q2). Governs: the certified bounds of the planner's high-budget, rotation and single-unit rules under FSRS-6. Self-contained: everything it uses is stated below.

## 0. The problem in one paragraph

A study game schedules lessons and reviews over a fixed graph of skills, using a published memory model for each skill. Its planner used three proved results: a policy for budgets that hold every skill fresh daily, with a computable bound on its total loss; a rotation rule for smaller budgets, with a certified per-review loss; and a rule for a course of one skill, with a bound. All three were proved for an older version of the memory model (FSRS-4.5, square-root forgetting curve). The game now uses FSRS-6, whose curve is much flatter and whose lapse rule lowers a very small stability instead of keeping it. Some steps of the old proofs fail on the new model (§3). We ask for the same three results on the model stated in §1, with numbers the game can compute, and a verifier. An earlier statement of this problem left out two parts of the model, and was answered negatively for that reason (§3a); §1 now includes them.

## 1. The model

**Skills and units.** A finite set of units U. A fixed directed acyclic graph over nodes; node v has a unit set K(v) ⊆ U, its own new unit plus every unit it contains, and K(w) ⊆ K(v) whenever w is a predecessor of v. A node is learned by one lesson, in topological order: a node is on the frontier when all its predecessors are learned. n = number of nodes = |U|; k = max_v |K(v)|.

**Memory of a unit** (FSRS-6 with its published default weights, fixed difficulty, capped stability). A learned unit u has stability S_u > 0 (days) and the time t_u of its last practice. Its recall at time t is

  R(S, a) = (1 + F·a/S)^(−c), a = t − t_u ≥ 0 its age, c = 0.1542, F = 0.9^(−1/c) − 1 ≈ 0.98034649,

so R(S, S) = 0.9 exactly. Practising a unit is a retrieval: it succeeds with probability R(S_u, a_u) and then

  S ← min(C, S·(1 + e^{1.8722}·(11 − D)·S^(−0.1666)·(e^{0.796·(1 − R)} − 1))),

and otherwise (a lapse)

  S ← max( S_min, min( S / e^{0.5425·0.0912},  1.4835·D^(−0.0614)·((S + 1)^{0.2629} − 1)·e^{1.6483·(1 − R)} ) ),

with D = 5 for every unit, C = 3650 days, S_min = 0.001 days (FSRS-6's published floor: no stability ever falls below it), and R the recall at the moment of the retrieval. (e^{0.5425·0.0912} ≈ 1.05072. In FSRS-4.5 the lapse was min(S, long-term term); the first term is FSRS-6's.) A lesson that succeeds sets its new unit to stability S₀ ≈ 0.28421 days at age 0. (This is FSRS-6's first-rating-Again stability 0.212 followed by two same-day reviews rated Good, each multiplying S by max(1, e^{0.5425·(0 + 0.0912)}·S^{−0.0658}); the exact value may be taken as given.)

**Practice.** A review of node v is a retrieval of every u ∈ K(v), each updated at its own recall; it costs c_v = 1.5 + 0.5|K(v)| minutes. A lesson on frontier node v costs ℓ_v = 8 + 0.5|K(v)| minutes, retrieves every u ∈ K(v) minus its new unit, and succeeds with probability ρ·∏ R_u over those units, ρ = 0.9; a failed lesson still updates those units.

**Clock.** Day d runs from time d to d + 1. Decisions are made each morning (time d) on a daily budget of B minutes. A day's practice is placed at the day's end: a day's batch retrieves each covered unit once, at time d + 1, with the recall it has then (age d + 1 − t_u), and sets t_u = d + 1, so the next morning starts at age 0. A lesson on day d likewise succeeds with probability ρ·∏ R_u at time d + 1 and sets its new unit's t_u = d + 1. So practice on consecutive days is exactly one day apart, and practice d days apart is at age d. Recall is integrated continuously over each day using the state at its morning.

**Who chooses.** Each morning the scheduler chooses the reviews and how many lessons, and offers frontier nodes for them; the player picks among the offered nodes adversarially.

**Objective.** Node v earns ∏_{u∈K(v)} R_u(t) per unit time while learned. G_v = ∫₀¹ R(C, t)^{|K(v)|} dt is its ceiling, the most a node can earn in a day. H = Σ_v G_v. The objective is gain first, g = liminf (1/T)·E ∫₀^T Σ_v ∏ R_u dt, then, among gain-optimal policies, the bias. The total deficit of a policy from state x is E Σ_days (H − the day's earnings).

**Regimes.** B_hold = Σ_{v maximal} c_v (reviewing every maximal node covers every unit, since containment closes the unit sets). B_lesson = max_v ℓ_v. Regime H is B ≥ max(B_hold, B_lesson). Regime L is B_lesson ≤ B < B_hold.

## 2. The results the game used on FSRS-4.5, in this model's terms

These were proved on the earlier clock of §3a, where a retrieval the morning after a practice was at age 0 and "wait a day" made the next retrieval age one; on §1's clock every retrieval on a later day is at age one or more.

1. **Regime H, a finite continuation with a computable bound.** Acquire the course one frontier lesson a day. Then train: from a fresh morning, alternately wait a day and review all maximal nodes (age-one retrievals), until every unit is at C and fresh; then review all maximal nodes daily. With a protected stability floor d (the minimum of 10⁻³, S₀ and every learned stability), stages s₀ = d, s_{i+1} = min(2s_i, C), b_i = e^{w8}·s_{i+1}^{−w9}·(e^{w10(1−R(s_{i+1},1))} − 1), j_i = ⌈log(s_{i+1}/s_i)/log(1 + b_i)⌉, F = Σ j_i and q = ∏ R(s_i, 1)^{j_i}, its total expected deficit is at most U₀(x) = H·(A + 1 + 2F/qⁿ), A the acquisition bound (n + 1)u/p with p = ρ·R(d, n)^{k−1} and u the unlearned count (A = u/ρ when k = 1). The proof used that a failed training block "ends on a fresh morning with the same protected floor". A tighter "prefix" continuation (lock the longest topological prefix already at the cap; two-day frames) had certified constants: a per-capped-frame cost, a mean frame count, and initial potentials from the floor and from a lesson.
2. **Regime L, rotation.** Pack the maximal nodes greedily into baskets that fit B; review one basket a day with a rest day between baskets, so every unit's review interval is between 2 and P = 2·(number of baskets) days. For P ≤ 6, an interval certificate bounded each unit's expected deficit per review interval, by a log-drift argument on stability over cells of [1/20, C] (a success multiplies S by at least A, a lapse by at least D₋ ≤ 1, and the log increments telescope to at most log(C/(1/20))), giving a gain at least N − (1/100)·Σ_v min(100, |K(v)|).
3. **One node with one unit.** Review only when a success would at least double S (or reach C) and a lapse would keep at least min(S, 1). Its bound on expected time to a fresh cap used: at age 18S the recall is below 0.438, the success increment is then more than S, and the lapse keeps at least min(S, 1).

## 3a. The earlier statement and its answer

The earlier statement had no floor S_min (a lapse could take S to any positive value) and judged each day's batch at the morning recalls, with updates at the next morning, so a retrieval the morning after a practice was at age 0. Its answer proved, for that model: a retrieval at age 0 has R = 1 and leaves S unchanged; every lapse multiplies S by at most e^{−0.5425·0.0912}; so the success probabilities along a run of lapses form a summable sequence, an infinite run of lapses has positive probability, no policy has finite expected time to a fresh cap from a learned S < C, the total expected deficit is infinite, and every fixed finite rotation has long-run gain exactly 0, uniformly over D ∈ [1, 10]. Both premises are gone from §1: the floor keeps S ≥ 0.001, and any two practices on different days are at least one day apart.

## 3. What we worked out, and where it stops

- **The growth stage still holds.** The success rule has the same form in FSRS-6, and for S ≤ s_{i+1} every factor of the increment is at least its value at s_{i+1}, so b_i above is a valid lower bound with the FSRS-6 weights. Below the floor 10⁻³ one success multiplies S by at least 85 (it is decreasing in S, and ≈ 85.3 at 10⁻³). At floor f·2^{−j} the age-one success probability is at least R(f, 1)·2^{−cj}.
- **The floor S_min survives every lapse; larger floors do not.** A lapse gives at most S/1.05072, so any protected floor above S_min drops at every lapse of a stability near it, and "a failed block ends with the same floor" holds only for the floor S_min = 0.001 itself. For S ≥ about 0.01 the long-term lapse term is smaller anyway (lapse/S ≈ 0.64 at S = 0.05, 0.32 at 1, 0.12 at 10). With S_min, every retrieval at age a ≥ 1 succeeds with probability at least R(0.001, a) (≈ 0.3457 at a = 1, 0.3107 at 2, 0.2623 at 6), and a success at 0.001 multiplies S by about 85.28, so we expect the restart arguments of §2 to go through with floor S_min; the floor 1/20 in result 2 is not maintained.
- **Result 3's rule never reviews a small stability.** Its test "a lapse keeps at least min(S, 1)" is false for every S ≤ 1 under FSRS-6 (lapse < S), so the rule leaves a learned single unit below 1 day unreviewed forever. It is not a usable rule on this model. We expect a drift argument to rescue it: for small S a success multiplies S by far more than a lapse divides it (at S = 10⁻³: success probability ≈ 0.35 with factor ≈ 85, lapse factor ≤ 1/1.05), so log S has positive drift. We have not made that into a certified bound.
- **Result 2's fallback for P > 6** used R(1/20, P) ≥ 1/(1 + 3P); with the floor S_min the corresponding bound is R(0.001, P) (≈ 0.2424 at P = 10), which is part of what is asked.

## 4. Questions

**Q1 (regime H).** Give a continuation policy for regime H whose total expected deficit from every state x with all ages integer or in (0, 1) is finite, with a computable upper bound U(x) in time linear in Σ_v|K(v)| times a factor you state, and a lower bound L(x) for every policy and player (the FSRS-4.5 one, L = Σ_v G_v d_v/ρ with d_v the longest unlearned chain ending at v, carries over unchanged and may be used). Give the analogue of the day-log bound: an explicit, reproducible upper bound on log₂ of the total bias loss from empty for the two test courses H1 (7 nodes; closure sizes 1, 2, 1, 2, 3, 2, 4; depths 1, 2, 1, 2, 2, 2, 3; B = 15) and H2 (a path of 20 nodes, node i containing nodes 0..i; B = 18). If the prefix continuation's tighter bounds carry over, give its four constants (per-capped-frame cost, mean frames, initial potentials from the floor and from a lesson); if not, say which step fails.

**Q2 (regime L).** For the rotation rule of §2.2 on this model, give an upper bound on each unit's expected deficit per review interval for intervals j = 2, 3, …, P, outward-rounded, for the largest P you can certify (at least 6), and the resulting gain bound. State the stability floor the argument maintains and why it is maintained under the lapse rule above.

**Q3 (one unit).** Give a review rule for one node with one unit, with a certified upper bound on the expected time to a fresh cap from any learned stability S > 0 and from empty, and on the total bias loss. A rule that differs from §2.3 is fine.

**Q4 (optional).** FSRS-6 gives each unit its own difficulty: D₀(G) = w4 − e^{w5(G−1)} + 1 for first rating G ∈ {1, 2, 3, 4}; after each rating, D ← w7·D₀(4) + (1 − w7)·(D + (10 − D)·(−w6·(G − 3))/9), clamped to [1, 10]; w4 = 6.4133, w5 = 0.8334, w6 = 3.0194, w7 = 0.001; Again = 1, Hard = 2, Good = 3, Easy = 4. Do Q1–Q3's results hold uniformly for every D ∈ [1, 10], and if so with what constants? (FSRS-4.5's results were stated "for every allowed difficulty" in places.)

## 5. What the answer must be

Bounds the game computes from the model above and the current state, with no fitted quantities, each stating when it is exact and its error otherwise, with a verifier that checks the numeric claims by outward-rounded interval arithmetic. If a result fails on this model, a counterexample on the smallest course where it fails.

## 6. What each answer changes

| Outcome | What the game does |
|---|---|
| Q1 positive | Regime H leaves are scored undiscounted by the midpoint of [L, U], and the day log reports the bias-loss bound. Until then regime H is scored with a discounted value and the log reports no bound. |
| Q2 positive | The rotation regime reports the certified gain bound. Until then it reports the trivial bound n. |
| Q3 positive | A one-skill course follows the certified rule. Until then it is planned like any course, with no bound. |
| Q4 positive | The fixed difficulty 5 can be replaced by FSRS-6's per-unit difficulty without losing Q1–Q3. |
| Any negative | The counterexample is recorded and the game keeps the uncertified planning above for that regime. |
