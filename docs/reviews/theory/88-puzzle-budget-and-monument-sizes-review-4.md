# Theory review: note 88 §4, Anthony's three rules (review 4)

**Verdict: pass, with one wording note.** YY1 to YY3 are resolved.
Prop. 4 is now a stated calculation on the pair (k, F). Its inner
iteration checks its own convergence. Its outer step brackets and
bisects, reports the gap where ℓ_max jumps, and claims neither
uniqueness nor existence. Every outcome is a returned value or a refusal
with its reason, which is what Anthony's 23:08 rule asks of a
calculation.

Reviewer: the thread that wrote reviews 1 to 3 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `fbbd34a`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## Review 3's findings

| Finding | Status | Where |
|---|---|---|
| YY1 ℓ_max depends on k and F | Resolved | Prop. 4 takes ℓ_max(k, F) and I_p(k, F) from Rule S on the reference path, with the round length n·δ₋·ln k/(k − 1) and the toy's 8 to 14 cited. The inner step iterates F = Φ(k, F) from 1, checking that the iterates increase and settle, and refuses otherwise. The outer step brackets E(k) on a grid, bisects to the least k with E ≥ 0, and reports the log-share gap when E jumps across 0 |
| YY2 the puzzle set | Resolved | Refuses outright when Σa_p ≥ 1, listing puzzles latest first with each a_p, and excludes none on its own |
| YY3 h | Resolved | "The weakest reading the sources support", with the statement that any longer reading raises the budget |

## What holds

- **E(1) < 0.** At k = 1, (ℓ_max − 1)·log k = 0, and F*(1) > 1 whenever a
  puzzle is open, so E(1) = −log F*(1) < 0. Upward stepping starts below
  zero.
- **The least root gives the least budget.** I_p falls as k rises,
  through X ∝ k^(ℓ − 1), so Σa_p and F*(k) rise with k. Taking the least
  k with E ≥ 0 is therefore taking the least budget, which is what
  Prop. 1 prefers.
- **The jump.** ℓ_max is an integer, so E(k) jumps up by log k wherever
  ℓ_max steps. Bisection on such a bracket converges to the jump point,
  and the note reports the log-share gap left there instead of claiming
  (c) exactly.
- **The inner monotonicity condition.** A larger F speeds the frontier,
  which raises X's growth and lowers every I_p. So Φ is increasing in F
  under the stated condition, and the iteration verifies the condition
  instead of assuming it.

## Wording note

The outer grid needs a stated top. §1 already gives one: Rule B′'s
ceiling on k, 1 + min_t 1/(s_max(t)·(P(t) − 1)). Say that the grid stops
there, and that the calculation refuses if E is still below 0. The least
k found is the least on the grid's brackets. If E crosses zero twice
between two grid points, the lower root is missed. "The least solution
it brackets" already says this.

One edge case is worth a line. A course with no open puzzles has
F*(1) = 1 and E(1) = 0, so the calculation returns k = 1 and levels add
nothing. Under (c) that is right, because the levels balance an empty
puzzle side. But it should be a reported outcome, not a silent one.

## Common-sense look

- **A strong puzzler.** It is the reference: a level a day, and
  everything bought as the content ends.
- **A player who skips puzzles.** It buys levels every F_ref/F_member
  days and finishes late, with a puzzle as the remedy. That is Anthony's
  stated trade.
- **A capstone puzzle.** The calculation refuses with the list, latest
  first, until Anthony answers §4's question. Nothing is guessed.
- **The numbers.** k and F come from one calculation that either returns
  them or says why it cannot. Nothing is typed.

## The rule

§4 (the readings of (a), (b) and (c), the guarantee table, Prop. 4's
calculation and the refusal for late puzzles) can be carried into
`docs/decisions.md`, with the wording note. The open items stay as the
note lists them: §4's question to Anthony and the monument share (§2).
