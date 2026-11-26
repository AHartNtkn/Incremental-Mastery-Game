# Theory review: note 82, keeping coin investments worth making in every state (review 3)

**Verdict: pass, with one wording note.** MM1 to MM3 are resolved. The
ε-shifted logarithm meets all three of note 76 Prop. 8's conditions,
and it pays for beating the curated best. Reviewer: the thread that
wrote reviews 1 and 2, not note 82 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `3f4ad89`
([note 82](../../theory/82-side-currency-incentives-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## Review 2's findings

| Finding | Status | Where |
|---|---|---|
| MM1 what case (c) covers | Resolved | §1 (c) and R2. η = (k^β − 1 + b_c/b_G)/(θk − 1), which is 1 − M̃*/b_G expanded; 0.643 in the example. The floor (k^β − 1)/(θk − 1) is 0.518, and the point 0.486·b_G where an investment stops shortening the wait at all checks. The text no longer says "mostly covered" |
| MM2 the g_best cap | Resolved | R3: rate = a·Î·m̄·log((1 + ε)/(g + ε)), 0 < ε ≤ g_best |
| MM3 §5a's waits | Resolved | Both waits are shown at the current income, and the button is said not to forecast memory changes |

## The ε-form, checked

- **Monotone and strict.** d/dg of log((1 + ε)/(g + ε)) is −1/(g + ε),
  which is negative on [0, 1]. Every new non-dominated solution raises
  H, lowers g, and so strictly raises the rate. That includes every
  solution past the curated g_best. Note 76 Prop. 8's strictness holds.
- **Bounded by the ideal point.** At g = 0 the rate is
  a·Î·m̄·log((1 + ε)/ε), which is finite. That is the bound Prop. 8 asks
  for. No known solution is used as a cap.
- **Zero at the reference point.** At g = 1 the rate is log 1 = 0, and
  it turns positive with the first solution that dominates the
  reference point. g₀ is fixed per puzzle, so D2 holds: the rate is a
  function of the best set only.
- **Nearly scale-free.** A halving pays
  log(2(g + ε)/(g + 2ε)) = log 2 + log((1 + ε/g)/(1 + 2ε/g)), within
  about ε/g of log 2. With ε ≤ g_best, every halving inside the curated
  range pays nearly the same. Beyond it the pay per halving falls
  smoothly, never to zero. That is the declared premise of LL1, kept
  wherever it can hold.

## Wording note

"0 < ε ≤ g_best" presumes g_best > 0. If the curation reaches the ideal
point (g_best = 0), there is nothing to beat, and any small ε > 0 does.
Say "ε ≤ g_best where g_best > 0". It changes no result.

## Common-sense look

Unchanged from reviews 1 and 2, with the last gap closed. A player who
beats the designers' best solution is paid for it, a little less per
halving the closer they get to perfect, which is how such records feel
in any game. Early, neglected, capped and late states play as review 1
described. The two screen fixes are in §5a: the wait before and after
on each buy button, and what reopens a ceiling.

## The rule

R1 to R4, Props. 1 to 5, the property I(θ, η) and §5a can be carried
into `docs/decisions.md`. β and the threshold spacing stay as playtest
stopgaps, as the CLAUDE.md economy row records.
