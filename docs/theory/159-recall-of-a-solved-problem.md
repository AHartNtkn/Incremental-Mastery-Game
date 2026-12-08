# 159. How long the answer to a solved problem stays remembered

**Status:** answered (Claude, 2026-12-08). Governs: how many problems each
skill needs (`POOL_PROBLEMS`).

**The question.** A skill's problems are posed in rotation, so a problem
comes back after the others have been used. P's "Memory can't stand in
for skill" requires that when a problem comes back, the player is
unlikely to remember its answer. The project lead set the standard: the
chance of remembering it is below one half at every return within ten
years. How many problems does a skill need?

## 1. The model

Each problem's answer is its own card in FSRS-6, unrelated to every
other, and never reviewed. Its first rating is Again. The player didn't
know the answer when first shown the problem: they worked it out, or
were shown it. That is the same reason design.md's "What a lesson tells
the memory model" records a skill's first sight as forgotten. How fast
or easily the problem was solved rates the skill, not memory of this
answer, so Hard, Good or Easy would describe something the player never
did: recall an answer they already knew. Its stability is FSRS-6's
first-Again stability S = w₀ = 0.212 days, and its recall t days later is
R(t) = (1 + F·t/S)^(−w₂₀), with w₂₀ = 0.1542 and F = 0.9^(−1/w₂₀) − 1 ≈ 0.98035.

The skill's reviews are a separate card. A problem comes back only after
every other problem of the skill has been posed, one per posing, so it
returns soonest on the skill's densest schedule: the longest lesson's 6
posings on day 0 (the worked example, then two wrong practice problems and
a right one and two scored problems, or one wrong practice problem and a
right one and three scored problems: design.md's lesson ends at three
wrong answers in all; `game/tools/constants.py` `lesson_posings`), then every review rated Hard, each at the skill's
target recall but no sooner than the next day, with FSRS-6's own
difficulty (note 162). On that schedule the first problem posed returns
soonest.

## 2. The arithmetic

R(t) = 1/2 at t* = (2^(1/w₂₀) − 1)·S/F = 88.6 × 0.212 / 0.98035 ≈ 19.2
days, inside ten years.

The densest schedule's posings, in days: 0 (×6), 1.0, 2.0, 3.0, 4.2, 6.1,
8.6, 12.1, 16.6, then 22.3. That is 14 posings before day 19.2. With 14
problems, the first one comes back at the 15th posing, on day 22.3, when
its recall is below 1/2. With 13 it would come back on day 16.6, when it
is still above. So `POOL_PROBLEMS` = 14 (`game/tools/constants.py`
`pool_problems`).

## 3. What the model leaves out

The card model is FSRS-6's for a flashcard studied once. A problem's
answer is worked out, not studied, and is met among many problems like
it, so its memory is likely weaker than the card's, never stronger.
That direction makes the count safe: a weaker memory needs fewer
problems, not more.
