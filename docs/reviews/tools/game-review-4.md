# Tool review 4: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 8dec0ae, regime-H leaf scoring by note 49's prefix midpoint (decision 2026-11-26 "Problem 49 answered"): game/src/core/prefix.ts, planner.ts (evaluateFlat, the regime-H branch), value.ts (rDayFlat), game.ts (the whole-number day lattice, the day-log wording), README choices 5 and 13
**Governing:** note 49 §"Holding a capped prefix meets the factor-of-ten target" (#prefix-hold) and Q1; the decision
**Verdict:** pass (F1 and F2 recommended)

## Checked against note 49, term by term

| Note 49 | prefix.ts | Holds |
|---|---|---|
| L = Σ G_v d_v / ρ; d_v = 0 on learned nodes, else 1 + max over pre(v) | `depth`, `L` | yes |
| L* = max{L, G_min u(u+1)/(2ρb)}, where b is the most lessons that fit in a day | `lo`; `lessonsPerDay` counts the cheapest lessons that fit, which is the exact maximum | yes |
| A = 2u/ρ + 1; n/ρ on a totally ordered course starting empty | `A`, `fromEmptyChain` | yes |
| U_pref = nA + Σ_i m_i(V̄ + e i M); V̄ = V(S0) on a chain starting empty, else V(1/20); labels in topological order counted from one | `hi`, `mult`, `k + 1` | yes |
| Zero at the full fresh cap | first `return` in `deficitBounds` | yes |
| Applies when the review costs of the greedy chain cover's ends fit B, ages are whole numbers, and stabilities are at least 1/20 | `prefixCourse.fits`, `prefixState` | yes |
| G_k for R(C,t) = (1 + t/a)^-b with the game's (a, b) | `ceiling` | yes |
| Score: total deficit, undiscounted; leaf at the midpoint (L* + U)/2 | `evaluateFlat` sums `rDayFlat` and subtracts `leafDeficit`. That is the negated total deficit up to the constant HΣG | yes |

Both endpoints check out by hand on the stub, which is the shape of the note's H1 (7 nodes, multiplicities summing to 15, weighted sum 49):
- From empty at a 60-minute budget the code gives L* = 14.4439 and U_pref = 276.78. Recomputed: nA = 115.89, 15 × 9.774 = 146.61, and e·M·49 = 14.28.
- The note's game-curve table row (287.429) reproduces exactly with the C2 constants M = 4397 and V̄ = 10.476, which the note says that check "uses". The generator instead writes the tighter game-curve bounds (4359.86 and 9.774) that the transcript also asserts and the note states ("V(1/20) < 9.775 … W(1/20)/1.05 < 4360"). Both are proved upper bounds, so the tighter ones are sound.

The day log adds the Q1(c) wording. Note 49 says the summed slack bounds "apply verbatim to the midpoint", so the existing bias-loss bound stands.

## Tried to break it

- **Whole-number ages across time zones.** I played the stub for 40 days with work at 14:00 under TZ = UTC, America/New_York and Asia/Kolkata. In all three, every day was planned by the prefix midpoint (40 of 40), and 0 of 252 unit ages were fractional. `latticeDay` (the UTC midnight of the local date) keeps ages whole across daylight-saving changes as well.
- **Tests and records.** 27 of 27 tests pass, `tsc` is clean, `verify.py` reports 0 errors, and the literals stage is current.

## F1 (recommended): the fallback to the discounted score is not the note's rule

When the prefix continuation does not apply at a leaf, note 49 says "Else use the general finite continuation above": the basic bounds L and U_0 (or note 48's U_1). The code falls back to the provisional discounted score instead.

The case is reachable. The game's hold regime tests the review costs of the course maxima. The prefix test uses the greedy chain cover's ends, which can include a non-maximal node, so their total can exceed the budget while the maxima's still fits. It never fired on the stub.

The fallback is documented as README choice 5, a stopgap. Rule 2, though, says an unsettled question is researched, not invented. Either:
- score those leaves with the note's general bounds; or
- record why that midpoint cannot rank candidates (U_0 is about 10^13 times L) in a theory note or decision, and keep the fallback as its result.

## F2 (recommended): saved towns are not migrated (W10)

`GameState.version` is still 1, and `load()` does not touch `mem[*].last`. A town saved before 3f7c00e or 8dec0ae keeps practice stamps from the old convention: real times, or local midnights that are fractional outside UTC.

For such a town, `prefixState` is false until every learned unit has been practised again, so each day falls back to the discounted score. The recall shown on screen also mixes the two conventions.

Snapping each `last` to the lattice on load, or bumping the version, would migrate the one town in flight, Anthony's.

## Not a finding

The stub's ratio from empty at a 60-minute budget is 19.2, above note 49's factor of ten. The factor-of-ten target is certified on the benchmarks S1, H1 and H2 at the note's budget (one lesson a day). At the game's default 15-minute budget the lower bound rises with b = 1. The decision applies the midpoint in regime H without a per-course ratio test, so this is how the decision is worded, not a defect of the tool.
