# 162. Per-skill difficulty in the memory model

**Status:** applied (Claude, 2026-12-08). Governs: each unit's difficulty in `game/src/core/memory.ts`,
`D_LESSON` and the difficulty in the derivations of `game/tools/constants.py`.

**Why it is open.** design.md "When a review is due" has the game use FSRS-6 with its published default
settings. FSRS-6 keeps a difficulty D for every card: the first rating sets D₀(G) = w₄ − e^{w₅(G−1)} + 1,
each later rating moves it by −w₆(G − 3)·(10 − D)/9 and then towards D₀(4) by the weight w₇, and D stays in
[1, 10]. The game's code instead holds every skill at a fixed D = 5 (`DIFF`), a value no accepted text
gives. It also carries `RHO`, a lesson success ceiling of 0.9 that only the planner's test simulation reads.

## 1. What changed

- The memory keeps a difficulty per unit, set and updated by FSRS-6's own rules above.
- The derivations in `game/tools/constants.py` that take `DIFF` (the mastered stability and the problem
  count of note 159) take the difficulty FSRS-6 gives the card they model: an Easy first rating gives
  D₀(4).
- `RHO` and `DIFF` are gone. `RHO` was read only by the planner's day simulation, which nothing used, and
  that is removed too.

## 2. What it changed

A taught lesson now leaves difficulty 6.39 (`D_LESSON`: D₀(Again) = w₄, then two same-day Good ratings), so
a skill grows more slowly than at the old 5: the stability at mastery falls from 2.72 to 2.15 days. On the
all-Hard path difficulty climbs towards 10, so the densest schedule poses a skill more often; note 159
counts its problems on that schedule.
