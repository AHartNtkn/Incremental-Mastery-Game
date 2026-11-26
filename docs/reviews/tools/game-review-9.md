# Tool review 9: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 17dcfc05 (on main via f1995e93), files at 47df8416: `game/src/core/relative-value.ts`, `relative-value.test.ts`, `planner.ts`, `course-schedule.ts`, `game.ts`, `value.ts`, `game/README.md` choice 5
**Governing:** note 75 §§3–6; decision 2026-11-26 "The planner scores rollouts without a discount below the hold budget (note 75)"; CLAUDE.md rules 12 and 15
**Verdict:** pass

## Against note 75 §6 and the decision

| Clause | Where | Holds |
|---|---|---|
| Rollouts undiscounted, H days, π after the first day | `evaluateRelative`: `rDayFlat` summed, `continueDay` = `courseActions` in regime L | yes |
| Leaf = h(X_H); acquisition leaf extended under π to the end of acquisition, centred on g(π) | the `while (!acquired)` loop adds r − g, then `maintenanceValue` | yes |
| h fixed up to one constant by c_φ, μ_0(h) = 0 | `c[0] = 0`, `c[φ] = c[φ−1] − (μ_{φ−1}(r) − g)` | yes |
| Stationary reward with the product inside the day integral | `dayReward` multiplies per-cell unit means, then sums cells | yes |
| Start ages beyond P: one exact review transition | units stay exact until their first basket date, then `move` at the exact (s, age) | yes |
| π's own day among candidates and winning ties | `maintenance` = `required` sorted first; strict `>` in the argmax; common random numbers per rollout index | yes |
| First day against the worst pick, k = lessons + 1 | `offerNodes(…, lessons + 1)`, the same call as `lessonChoices`; in regime L every acquisition candidate is a single lesson, so the multi-lesson branch never arises | yes |
| δ not used in regime L | the discounted `evaluate` is reached only outside rotate and hold | yes |
| Day log: gain bound kept, no bias-loss bound in regime L | `game.ts` prints "equal-gain bias loss uncertified" and the note 75 leaf label | yes |
| No save change (rule 15) | none: the table is derived from the content and the budget | yes |

The age convention matches `applyDay`: a review on day t stamps `last = t + 1`, the table resets the day-start age to 0, and the next review k days later is judged at age k − 1, as note 75 §3 states.

## Trying to break it

I checked the tabulated values against the planner's own simulator (`applyDay`'s update, `courseActions`, `rDayFlat`), on the stub at its one regime-L budget (10 minutes, P = 4, 7 units):

- **g(π).** A 400,000-day simulation under π gives 6.99911. The table gives 6.99911.
- **h.** For three leaves (fresh lessons; stabilities 2 and 9 unreviewed for 12 days; mixed stabilities 3.7 to 3650), Monte Carlo of c_φ + Σ_{t<T}(r_t − μ_{φ+t}(r)) over the same T = 128 days, 20,000 paths each, gives −7.6625 ± 0.0074, −10.5001 ± 0.0108 and −3.4684 ± 0.0048. The table gives −7.6846, −10.5387 and −3.4768. The gaps are 0.022, 0.039 and 0.008 node-days, about 3σ, 3.6σ and 1.8σ. That is the grid error, below 0.4% of h. Its difference between two leaves (2.854 by the table against 2.838 ± 0.013 by simulation) is what ranks candidates.
- **Run time.** `planDay` takes 63 ms on a maintenance day and 155 ms on an empty town.
- **Checks.** 34 of 34 tests pass. `tsc --noEmit` is clean.

## Findings

**F1. The Poisson test is not an independent oracle for μ_φ or g.** Its two sides share `muR` and `c`. Because c_{φ+1} − c_φ = −(μ_φ(r) − g), every μ_φ(r) cancels from the identity, so the test passes for any stationary law, a wrong one included. The test is independent of the grid only for the one review step it enumerates. It does confirm `dayReward` against `rDayFlat` and the exact first transition. The commit calls it "an independent oracle" (rule 12 asks that a check's kind be stated truly). A long simulation of π against `relativeTable(...).g`, as above, would be an oracle for the stationary law. It is not needed for this pass, because the simulation above confirms g. Suggested to the builder.

**F2. Measured grid error.** On the stub this is 0.01 to 0.04 node-days per leaf, matching note 75 §5's statement that the grid and truncation errors are uncertified. Candidates whose scores differ by less than that are ranked by the grid, not by Q. π's tie rule makes the default π's day, so this costs nothing against §4's gain bound. It is recorded as a measured, uncertified ε, not as a defect.

No other finding.

## Update: F1 taken (82994b77)

The builder added a 40,000-day simulation of the basket rule to `relative-value.test.ts`. It is written out from the model's rules and shares neither μ_φ(r) nor c_φ. The test asserts that the simulated mean matches `relativeTable(...).g` within 1e-3. The Poisson test's comment now states what that test checks, and the commit corrects 17dcfc0's label. The new test passes, with 6 of 6 in the file. As the builder notes, g sits near the ceiling on the stub, so this oracle catches stationary-law errors only above about 1e-3. The tool's recorded files are unchanged, so the pass stands.
