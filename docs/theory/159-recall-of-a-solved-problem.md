# 159. How long the answer to a solved problem stays remembered

**Status:** open (Claude, 2026-12-07). Governs: how many problems each
skill needs (`POOL_PROBLEMS`, note 129 §3).

**The question.** A skill's problems are posed in rotation, so a problem
comes back after the others have been used. P's "Memory can't stand in
for skill" requires that when a problem comes back, the player is
unlikely to remember its answer. The project lead set the standard
(2026-12-07): the chance of remembering it is below one half at every
return within ten years. How many problems does a skill need for that
to hold?

## 1. What note 129 assumed

Note 129 §3 models the player's memory of one problem's answer as an
FSRS-6 card rated Easy once and never studied again: stability
S = w₃ = 8.2956 days, recall R(t) = (1 + F·t/S)^(−w₂₀) with
w₂₀ = 0.1542 and F = 0.9^(−1/w₂₀) − 1 ≈ 0.98035. It counts the posings
of the densest schedule a player who never fails can have (the longest
lesson, 7 posings on day 0, then every review rated Hard at target
recall 0.9, at least a day apart) inside the window where R(t) stays
above the bound. With N problems in rotation, a problem returns at least
N posings later, so N is that count.

## 2. What it gives

Under that model recall falls below 1/2 after 750 days, well inside ten
years. The densest schedule is the all-Hard path, and FSRS-6 raises a
skill's difficulty at every Hard rating (note 162), which slows its
stability's growth: it makes 32 posings in those 750 days. So
`POOL_PROBLEMS` = 32 (`game/tools/constants.py`, from `REMEMBER_BOUND`
and `POOL_HORIZON_DAYS`). The 16 computed before held every skill at a
fixed difficulty of 5, which FSRS-6 does not do.

## 3. Why the model is in doubt

FSRS-6's weights were fitted to flashcards that learners chose to study
and graded themselves. A problem's answer is not studied: the player
works toward an end state, and what is remembered afterwards is that
end state, met once. Nothing shown so far says the flashcard curve
applies to it, and an upper bound is what the count needs (CLAUDE.md,
"Published isn't proof").

## 4. The problem to settle

Give a function B(t), with a stated justification that it applies to
this game, such that for a player who has solved a problem once and not
seen it since, the chance of reproducing its end state from memory
after t days is at most B(t). Then N is the number of posings the
densest never-failing schedule makes before the first t with
B(t) < 1/2, or within ten years if B stays above it that long.

Until this is settled, the count stays 32 on the FSRS-6 card model.
