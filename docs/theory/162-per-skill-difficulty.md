# 162. Per-skill difficulty in the memory model

**Status:** open (Claude, 2026-12-08). Governs: `DIFF` and `RHO` in `game/constants.inputs.json`, and
`game/src/core/memory.ts`.

**Why it is open.** design.md "When a review is due" has the game use FSRS-6 with its published default
settings. FSRS-6 keeps a difficulty D for every card: the first rating sets D₀(G) = w₄ − e^{w₅(G−1)} + 1,
each later rating moves it by −w₆(G − 3)·(10 − D)/9 and then towards D₀(4) by the weight w₇, and D stays in
[1, 10]. The game's code instead holds every skill at a fixed D = 5 (`DIFF`), a value no accepted text
gives. It also carries `RHO`, a lesson success ceiling of 0.9 that only the planner's test simulation reads.

## 1. What has to change

- The memory keeps a difficulty per unit, set and updated by FSRS-6's own rules above.
- The derivations in `game/tools/constants.py` that take `DIFF` (the mastered stability and the problem
  count of note 159) take the difficulty FSRS-6 gives the card they model: an Easy first rating gives
  D₀(4).
- `RHO` goes, with the planner simulation's lesson model, unless a test needs a lesson success
  probability; then that test states its own.

Nothing here is a design question: the published model settles it. It is open only until the code follows it.
