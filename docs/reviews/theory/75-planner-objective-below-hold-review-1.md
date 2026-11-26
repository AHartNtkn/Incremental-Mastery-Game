# Theory review: note 75, the planner's objective below the hold budget (review 1)

**Verdict: fail as written; the three core results hold.** Reviewer: the
"Review the below-budget planner rule" thread, independent of the note's
author (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at
`c9130f9` ([note 75](../../theory/75-planner-objective-below-hold-resolution.md)).
No tool records reviews of theory notes (`pipeline.py review` binds to a
pipeline's outputs and none produces a note), so this file is the record.

The note may be adopted once F1 to F5 are answered in the note and F8 is
done in the adopting commit. F6 and F7 are corrections to the text that
change no rule.

## What was checked against what

- §1 and §§2–4 against [note 46](../../theory/46-the-learning-objective.md)
  §§5–7, the decisions "The scheduler's objective is gain first, then
  bias", "Course guarantees at and below the hold budget", "Problem 49
  answered" and "No research ask for the planner's leaf value below the
  hold budget", problem 49's Q2(a) and Q2(b) and their
  [resolution](../../theory/49-planner-certificates-and-quitting-resolution.md)
  ("A common floor for maintenance", "No inactive unit in a maximizing
  stationary process at fixed difficulty").
- The arguments against Puterman (1994) §8.2 (Laurent expansion) and §8.6
  (unichain policy iteration), and Meyn and Tweedie (2009) Theorem 16.0.2
  and ch. 17 (Poisson equation).
- The model against the code the game runs: `game/src/core/memory.ts`,
  `constants.generated.ts`, `planner.ts` (`applyDay`, `planDay`,
  `evaluate`, `continuation`), `course-schedule.ts`, `game.ts`
  (`practise`, the day lattice), and the A2 table of
  `docs/ask-drafts/regime-l-terminal-value.json`.

## The three points asked about

**1. Blackwell's order ranks policies by their own gain and bias.
Confirmed, for the policies the note can expand (see F6).** For two
policies whose discounted values have v_β = g/(1−β) + h + o(1), comparing
v_β for all β near 1 is lexicographic in (g, h), and at equal gain the
bias relative to one's own gain equals the bias relative to the common
gain. Neither policy needs to reach g\*. A4's −∞ is the artefact of
centring on g\*, as §2 says. This is the order note 46 §5 adopts, read on
a restricted class; it adds no parameter.

**2. Doeblin gives a bounded relative value. Confirmed in substance, with
a wrong citation and a wrong constant (F3, F4).** The floor (49, "A
common floor": positive-age reviews keep S ≥ 1/20 under both curves), the
interval range 2..P after acquisition, and the cap atom reached by m
positive-age Goods (49, "No inactive unit…", fixed difficulty) are all as
cited. Post-acquisition π is open-loop by phase, so units are independent
chains given the schedule (`applyDay` draws each unit once a day,
independently). A uniform minorization holds on the P-step skeleton, so a
bounded Poisson solution exists, unique up to a constant.

**3. Telescoping gives gain ≥ g(π). Confirmed for gain (F5 repairs the
derivation); the bias claim beside it is not proved (F2).** Summing
Q(X_t, π′(X_t)) ≥ h(X_t) over t < T with h bounded gives
E Σ r_t ≥ T·g(π) + h(x) − E h(X_T), hence liminf average ≥ g(π), and
≥ g(π) − ε with per-day error ε in expectation. The rollout identity
E[Σ_{t<H}(r_t − g) + h(X_H)] = Q(x, a) holds because every rollout lasts H
days and follows `continuation` = `courseActions` after day one; the
common H·g(π) drops out of the ranking.

**Model.** Posed in the model the game runs: fixed D = 5 (`DIFF`), recall
(1 + 19a/(81S))^(−1/2) (`FACT` = 19/81, `DECAY` = −0.5), cap 3650,
ρ = 0.9, independent component draws, the basket rule of
`course-schedule.ts` with extras on basket days only and none on rest days
(`planDay`). The day lattice stamps practice at the next day start, so a
review k calendar days after the last one is judged at age k − 1. The
note's bounds use age ≤ P, which is conservative, so nothing changes. The
flaw that hit problem 49 (C2's variable difficulty and rational curve) is
absent.

## Findings

**F1 (§5, acquisition leaves: must fix).** §5 fixes h only up to a
constant *per phase* ("one fixed y per phase suffices"). That is enough
for maintenance leaves, since all candidates' rollouts end on the same
calendar day and so at the same phase. It is not enough for acquisition
leaves: there h(X_τ) is read at the end of acquisition, τ varies between
rollouts, and so does the phase of X_τ. Per-phase references then add a
phase-dependent constant c_φ(X_τ) to the score, which biases the ranking.
The note must fix the offsets between the phase references (for example
from the Poisson equation along one reference cycle, or by a Cesàro
difference across phases, since the plain series of §5 does not converge
between states at different phases).

**F2 (§4, "and in the exact case bias at equal gain": unproved).** With
Δ(x) = Q(x, π′(x)) − h(x) ≥ 0 and g(π′) = g(π), the biases from x differ by
b′(x) − b(x) = μ_π(h) − μ_π′(h) + Σ_t E_π′ Δ(X_t). The first difference
can be negative. Puterman §8.6 gets bias improvement only with the
tie rule (keep π's action wherever it attains the maximum), which makes
π′ agree with π on π′'s recurrent class, together with a single recurrent
class. Note 75 states neither, does not show the chain under π′ has one
recurrent class (π′'s extras depend on the joint state, so §3's
per-unit independence does not carry over), and `planDay` breaks ties
toward the earlier candidate, with `maintenance` added last, which is the
reverse of the tie rule. Either add the tie rule to §6.2 and prove the
recurrence, or drop the claim. Without it, §6.1's "then the greatest bias
at that gain" is the aim, not a property of the rule, and §6.4 (which
claims gain only) is right as it stands.

**F3 (§3, citation: fix the argument's form).** Meyn and Tweedie Theorem
16.0.2 needs an aperiodic chain. The state includes the calendar phase,
which advances deterministically mod P, so the chain under π has period
P and is not uniformly ergodic in that theorem's sense (P^n does not
converge in total variation). The argument holds on the P-step skeleton
started at a fixed phase. The window mP is a multiple of P, so the atom
gives Doeblin there. The bounded Poisson solution and the Laurent
expansion then follow in the Cesàro/Abel sense. State it that way, and
replace "uniformly ergodic" by "its P-skeleton is uniformly ergodic".

**F4 (§3, the minorization constant).** The atom needs *every* review in
the window to succeed, not m per unit: a lapse between Goods undoes the
reset. A unit in several baskets is reviewed more than m times in the
window. The bound is R(1/20, P) raised to the number of reviews in the
window (at most n·w/2 for a window of w days), not R(1/20, P)^(m·n). The
window mP suffices; the extra factor b is unexplained. The conclusion
(a positive uniform constant) stands. The note already says the constant
is too small to use.

**F5 (§4, Q(x, π(x)) = h(x) under the worst pick).** During acquisition
the player chooses among offered lessons (decision "The lesson offer is
one more than the lessons planned"), and h assumes π's lesson order. Then
the worst-pick Q(x, π(x)) can be below h(x), and the chain "Q(x, π′(x)) ≥
Q(x, π(x)) = h(x) along every path" fails on acquisition days. The gain
conclusion survives, because acquisition ends in finite mean time under
every player (Q2(a)) and h is bounded, so the acquisition days cost a
bounded amount. After acquisition the player has no choice and the
identity holds. Split the derivation into these two cases.

**F6 (§2, scope of "ranks any two policies in Π_B").** Π_B contains
non-stationary and history-dependent policies, including the sampled
planner itself. Their values need not have the Laurent expansion, nor
their averages a limit. §2 establishes the lexicographic order only for
policies with a bounded Poisson solution, which §3 shows for π and not
for π′. Restrict the sentence to those policies, or say what partial
order (e.g. the liminf comparison of discounted values) applies to the
rest.

**F7 (§4, the status quo and the admissibility contrast).** The game's
discounted scoring (`evaluate`) uses note 41 §3's (L + U)/2 leaf, not
v_δ(π), so the status quo does not even guarantee a larger discounted
value than π. The conclusion holds a fortiori; describe O0 as the game
runs it. Also, neither option has a certified error, so note 46 §7's
"stated bound on its loss" separates them only in the exact case. State
the reason the undiscounted step is admissible without a certified ε:
its error is numerical (grid, truncation, samples) and goes to zero with
computation, while the discount's error does not. Otherwise §7's
requirement reads as applying to both.

**F8 (on adoption: required by the repo conventions).** Note 46 §5 says
"Below B_hold … the bias must be taken relative to the optimal gain".
§2 replaces that reading for the planner's class. The adopting commit
must banner or amend that sentence with a pointer to note 75 (CLAUDE.md
"How to settle an open question" step 2; "Never leave two live
versions"), and carry the rule into the decision that replaces δ in
regime L.

## Not findings

- §1's "every policy in Π_B has gain at least g\_" drops the P ≤ 6
  condition of the 0.05/0.20/0.15 bound; for P > 6 the weaker certified
  bound in `course-schedule.ts` is the g\_. Both are gain certificates of
  Π_B, so the sentence is right if g\_ names whichever applies.
- Absences: like Q2(a), the note assumes the player plays each planned
  day. Days the player skips are outside the model, as in problem 49.
  This is not a defect of note 75.
- Sampling noise is part of ε (§5 says ε is uncertified). The rollouts
  share random numbers across candidates (`rolloutRng(seed, k)`), which
  helps.
