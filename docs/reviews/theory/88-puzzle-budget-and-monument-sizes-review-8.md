# Theory review: note 88 §4d, the calculation amended (review 8)

**Verdict: pass, with three corrections that change no rule.** §4d
fixes the problem game review 17 handed on. Both steps now ask for the
least v ≥ 1 with v ≥ T(v). That is what Prop. 1's least budget needs,
and the answer no longer depends on which way T moves. Prop. 6's
falling case is proved, and the computation's refusals cover the cases
it does not prove. The corrections:

- say how any slack in the budget is split among the puzzles;
- say that the cited k = 1.0486 is review 17's probe input, not an
  outer result;
- the rising case needs continuity, not only Tarski, for the iteration
  to reach the answer.

Reviewer: the thread that wrote reviews 1 to 7 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `cfd296a`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §4d against game review 17's "Handed on" item 1
  (`docs/reviews/tools/game-review-17.md`), §4 Prop. 4, §4b's outer
  step, Prop. 1 (§1), and the amended "The calculation" bullet in
  `docs/decisions.md`.
- Prop. 6 and the cited numbers, by hand.

## What holds

- **The requirement.** Inner: F ≥ Φ(F) is Σ a_p ≤ 1 − 1/F on F's own
  path, so (b) can be met within a budget of F. Outer: k ≥ F*(k)^(1/11)
  says the levels' log share is at least the puzzles', with equality at
  a continuous crossing. Prop. 1 asks for the least such value. Right.
- **D(1) ≤ 0.** Φ(1) = 1/(1 − Σ a_p) ≥ 1, and F*(1)^(1/11) ≥ 1. Right.
- **Falling T.** D(v) = v − T(v) is strictly increasing. D(T(1)) =
  T(1) − T(T(1)) ≥ 0 because T(1) ≥ 1 and T does not rise. So there is
  one sign change in [1, T(1)], and bisection there converges to the
  least sufficient value. This needs no continuity: on a step function,
  the bisection's upper end is still the least v where the rule holds,
  and the note reports the jump. Right.
- **Review 17's numbers.** F₁ = Φ(1) = 1.734511 and F₂ = Φ(F₁) =
  1.729180 = Φ(F₂), so F₂ is a fixed point inside [1, F₁]. The
  computation stops at v₁ with D ≥ 0 and bisects to F₂. That agrees with
  the trace.
- **The refusals.** Iterates that stall, Σ a ≥ 1, Rule B′'s ceiling, and
  evaluations inconsistent with one sign change. Each is a returned
  reason, and the last is labelled a check, not a proof. That is the
  standard of reviews 4 and 5.
- **decisions.md.** The old bullet is struck in place and the new one
  points at §4d. That is one live version. It also clears review 17's
  handed-on item 2.

## Corrections

**AD1 (the slack in the budget).** The inner requirement is an
inequality: "Σ a_p ≤ 1 − 1/F, so B̄_p ≥ a_p·F can be met with
Σ B̄_p = F − 1". At a continuous crossing the slack F − 1 − F·Σ a_p is
zero, and each B̄_p = a_p·F. At a jump the note returns the upper end
with D > 0. Then the slack is positive, and "can be met" does not say
which puzzles get it. Splitting it by hand would be a picked value, so
state the rule. For example, scale every B̄_p by the same factor, which
keeps each puzzle's leave-one-out margin in proportion. Also say that
Rule B′'s floor is applied before the split.

**AD2 (k = 1.0486 is an input).** "On review 17's paths it returns
F* ≈ 1.72918 at k = 1.0486, the crossing." In review 17, k = 1.0486 is
the k at which the inner step was traced, not an outer result. At ℓ_max
= 12 the outer step needs k^11 ≥ F*(k). But 1.0486^11 = 1.685 < 1.729,
so k = 1.0486 does not meet it. If F* changes little with k, the outer
answer is near 1.72918^(1/11) ≈ 1.0510. Say that the figure is the
inner crossing at review 17's probe k, and either leave the outer step
unquoted or run it. As written, it reads as the joint answer (F*, k),
and the coordinator's summary has already read it that way.

**AD3 (the rising case needs continuity to be reached).** "The least
fixed point (Tarski), which the upward iteration of Prop. 4 reaches."
Tarski gives the least fixed point as the least v with T(v) ≤ v. The
iteration from 1 reaches it only if T is continuous from below (Kleene).
The prices fall on returns (§4b), so T can step. If T steps up at the
iterates' limit v*, the iterates rise toward v* without passing it. In
doubles they can then stop just below v* with D = 0, where the rule
technically holds. Say that the iteration reaches the least fixed point
when T is continuous from below. Say also that on step-function paths
the returned value is the least evaluated v that meets the rule, as the
falling case already says. No rule changes.

## Common-sense look

- **What the player gets.** On review 17's probe course, puzzles carry
  a budget of about 1.73 and levels add about 5% each. Every course with
  puzzles now gets a schedule instead of a refusal. That was the point
  of the fix.
- **Does the answer make sense?** A larger puzzle bonus speeds the
  reference's purchases. That raises each I_p and lowers the bonus
  needed. So a self-consistent budget sits below the first estimate,
  which is what falling T says. The rule takes the least budget that
  still meets (b) on its own path. That is the plain reading of
  Anthony's rules.
- **Nothing typed.** Every number is still the output of one stated
  computation, or a refusal with its reason.

## The rule

§4d can stand as the amended calculation in `docs/decisions.md`, with
AD1 to AD3 written in. Still open: the tail's length if content makes
the rules infeasible (§4a).
