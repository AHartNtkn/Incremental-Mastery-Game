# Theory review: note 75, the planner's objective below the hold budget (review 2)

**Verdict: pass.** F1 to F7 of
[review 1](75-planner-objective-below-hold-review-1.md) are resolved in the
note, and a fresh reading finds no defect that changes a rule or a
guarantee. Three corrections to the text (N1 to N3) change no rule and
may be made in the adopting commit. F8 stays with the adopting commit,
which must also update the places listed under F8 below. Reviewer: the
"Re-review the below-budget planner rule" thread, which neither wrote
note 75 nor wrote review 1 (CLAUDE.md rule 3, workflow-correction.md W8).
Reviewed at `4dd7af2`
([note 75](../../theory/75-planner-objective-below-hold-resolution.md)).
No tool records reviews of theory notes (`pipeline.py review` binds to a
pipeline's outputs and none produces a note), so this file is the record.

## What was checked against what

- The note against [note 46](../../theory/46-the-learning-objective.md)
  §§5 and 7, problem 49's Q2(a) and Q2(b) and their
  [resolution](../../theory/49-planner-certificates-and-quitting-resolution.md)
  ("Acquisition", "A common floor for maintenance", "No inactive unit in
  a maximizing stationary process at fixed difficulty"), and the decision
  "No research ask for the planner's leaf value below the hold budget".
- The arguments against Puterman (1994) §8.2 (Laurent expansion) and §8.6
  (average-reward policy iteration), and Meyn and Tweedie (2009)
  Theorem 16.0.2 and ch. 17.
- The model against the code the game runs: `game/src/core/memory.ts`,
  `constants.generated.ts` (W, DIFF = 5, FACT = 19/81, DECAY = −0.5,
  S_MAX = 3650, ROTATE_CERTIFIED_PERIOD = 6), `course-schedule.ts`
  (`courseSchedule`, `courseActions`), `planner.ts` (`applyDay`,
  `planDay`, `evaluate`, `evaluateFlat`, `continuation`) and `value.ts`
  (`rDay`, `rDayFlat`).
- Every step of §§3–5 was re-derived here, not taken from the author's
  summary of the changes.

## Review 1's findings

**F1 (acquisition leaves, phase offsets): resolved.** Averaging the
Poisson equation h = r − g + P_π h over μ_φ, with μ_{φ+1} = μ_φ P_π,
gives μ_{φ+1}(h) = μ_φ(h) − (μ_φ(r) − g), so c_φ = −Σ_{k<φ}(μ_k(r) − g)
with c_0 = 0, and the cycle closes because g is the phase average of
μ_φ(r). The maintenance formula h(x) = c_φ + Σ_t [E_x r_t − μ_{φ+t}(r)]
satisfies the Poisson equation: the series part h̃ obeys
h̃(x) = r(x) − μ_φ(r) + E[h̃(X₁) | x], and c_φ − c_{φ+1} = μ_φ(r) − g
turns μ_φ(r) into g. It also has μ_φ(h) = c_φ, since μ_φ(h̃) = 0. The
phase is calendar time mod P (`courseActions`: `Math.floor(st.t) %
period`), so acquisition can end at any phase and the offsets are
needed. With them, h is one function fixed up to one constant, and
acquisition leaves ending at different phases are on one scale.

**F2 (bias claim): resolved by withdrawal.** §4 now claims gain only and
says why (no tie rule, π′'s recurrence not shown). §2 and §6.1 state
greatest bias at that gain as the aim, and §6.1 says only the gain part
is guaranteed. No sentence left claims the bias property.

**F3 (periodicity): resolved.** The argument now runs on the P-skeleton
at a fixed phase. The skeleton is aperiodic: from the atom (every unit at
C, ages fixed by the schedule, phase φ), one skeleton step of all-Good
reviews returns to the same state, with positive probability. A
minorization of the whole skeleton state by κ times a point mass at the
atom, with aperiodicity, gives uniform ergodicity (Meyn and Tweedie,
Theorem 16.0.2). The Laurent expansion then holds in the Abel sense,
checked here: v_β(x) = g/(1 − β) + Σ_t e_t(x) + A_φ + o(1), where e_t(x) =
E_x r_t − μ_{φ+t}(r) decays geometrically and A_φ is the Abel sum of the
periodic sequence μ_{φ+t}(r) − g. A_φ − A_{φ+1} = μ_φ(r) − g = c_φ −
c_{φ+1}, so the constant term is §5's h up to one constant, as §2
needs.

**F4 (the constant): resolved.** The window is mP days, a multiple of P.
Under π reviews fall only on the mP/2 basket days of the window, so with
N units (`courseSchedule` requires units = nodes) there are at most
N·mP/2 reviews in it. Each is at age 1 to P − 1 with S ≥ 1/20, so it
succeeds with probability at least R(1/20, P). The factor b is gone. For
scale, from S = 1/20 at age 1 the game's curve needs 2,578 successive
Goods to reach the cap, and R(1/20, 6) ≈ 0.185, so κ is positive and, as
the note says, useless numerically.

**F5 (acquisition days): resolved.** After acquisition `courseActions`
offers no lessons, so there is no pick and Q(x, π(x)) = h(x). During
acquisition the bound Δ_t ≥ −g(π) − osc(h) follows from r ≥ 0 and does
not depend on the pick. h is bounded on every state reachable from
empty: within one cycle after acquisition every unit has had a
positive-age review, so h at the end of acquisition is at most P·N plus
the bound on the protected set. E τ_acq is finite under π′ and every
player by Q2(a)'s "Acquisition" paragraph, which allows both sides to
change their choices daily. The gain conclusion follows. See N2 for the
form of (1).

**F6 (scope of the order): resolved.** §2 restricts the lexicographic
order to policies with an expansion and reads the first level as the
lower long-run average for the rest, which is the quantity §4 bounds
and the form of note 46 §5's Cesàro definition.

**F7 (status quo and admissibility): resolved.** O0 is now described as
the game runs it: discounted integrals at δ = 1/180 ending in note 41
§3's (L + U)/2 leaf, whose L uses the `maReviews` basket and is not
v_δ(π) (`evaluate` in `planner.ts`; regime "rotate" never reaches
`evaluateFlat`). §4 states why the undiscounted step needs no certified
ε to be admissible: its error is numerical and vanishes with
computation, while note 46 §7's requirement of a stated loss bound is
written for a discounted planner, whose error does not.

## Fresh review

**The objective (note 46 §5, Q2(b)).** The rule keeps note 46's
criterion and adds no parameter. Restricting the aim to Π_B is the class
the decision "Course guarantees at and below the hold budget" fixed, and
§1 cites Q2(b) correctly ("on every finite regime-L course from empty …
the supremum of their biases is finite").

**The model.** All of §3 holds in the model the game runs.
- `applyDay` draws each unit once a day, independently, and a unit's
  update depends only on its own outcome, so given an open-loop schedule
  the units are independent chains.
- The day's reward (`rDayFlat`) is the unweighted sum over learned nodes
  of the day integral of ∏ R_u, computed from the state at the day's
  start. So r is a function of the state alone, and the rollout score
  Σ_{t<H} r_t + h(X_H) shares r(X_0) and H·g(π) across candidates.
- Age-zero reviews (a unit exercised on consecutive days during
  acquisition) have R = 1 and leave S unchanged. So S ≥ S0 > 1/20 at
  learning and the common floor keeps every reachable state at S ≥ 1/20,
  the domain §3 and §5 assume.
- `planDay` in regime "rotate" adds `maintenance` (π's own day) to the
  candidates and adds extras on basket days only, so the rule's
  candidate condition is already met.

**Puterman §8.6.** §4's direct proof is Howard's improvement step with a
bounded h, and with the realized one-step expectation in place of the
worst-pick Q it is correct (N2).

## Findings

**N1 (§3, notation).** κ = R(1/20, P)^(n·mP/2) uses n, which the note
never defines. On affordable courses the units are the nodes, so it is N,
the symbol §§1 and 4 use. Write N.

**N2 (§4, equation (1)).** Δ_t is defined from Q against the worst player
pick, but the telescoping identity (1) needs the one-step expectation
under the pick actually made. With the worst-pick Δ_t, (1) holds as ≥
(the actual pick does at least as well), which is the direction the
argument uses. Either define Δ_t with the realized pick or write (1) as
an inequality. No conclusion changes.

**N3 (§5, the stationary reward).** "μ_φ(r) is a product of these
stationary means within each node" must mean, within the day integral,
μ_φ(r) = Σ_v ∫₀¹ ∏_{u∈K(v)} E_{μ_φ}[R_u(s)] ds, with each unit's
stationary mean recall taken at each time s of the day. A product of
day-averaged means is a different number. State the formula, as the
note already does for E_x r_t, so the builder does not tabulate the
wrong quantity. The tables also need start ages beyond P for leaves
just after acquisition (units unexercised during a long acquisition).
One exact review transition at the unit's first basket date maps those
onto the table.

**F8 (carried from review 1, for the adopting commit).** Banner or amend
note 46 §5's sentence "Below B_hold … the bias must be taken relative to
the optimal gain" and §7's "δ = 1/180 stays provisional for the
multi-node planner" with pointers to note 75. Record the rule with
`procedure/decide.py add`, superseding the clause "delta = 1/180 stays
provisional in regime L until that note decides" of the decision "No
research ask for the planner's leaf value below the hold budget". Update
note 75's status line, its index row, and the scheduler row of
CLAUDE.md, whose open-questions column still describes the regime-L
discount as waiting on an ask.

## Not findings

- κ and the truncation and grid errors give no usable bound on ε. The
  note says so and keeps the day log on g\_ until a certified error for ĥ
  exists. This is the honest state and not a defect.
- Worst-pick scoring during acquisition is not needed for the gain bound,
  which uses only r ≥ 0 on those days. The rule asks for it anyway, which
  is harmless and matches the offer rule.
- History-dependent extras give states whose ages are not the schedule's,
  but every age stays at most P − 1 because π's basket is always done, so
  these states are inside the set where §3's bound holds.
