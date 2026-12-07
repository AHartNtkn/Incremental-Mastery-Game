# 159. How long the answer to a solved problem stays remembered

**Status:** open (Claude, 2026-12-07). Governs: how many problems each
skill needs (`POOL_PROBLEMS`, note 129 §3).

**The question.** A skill's problems are posed in rotation, so a problem
comes back after the others have been used. The design requires that a
returning problem can't be passed by remembering its answer any more
often than a player without the skill may pass at all: at most 1 time
in 10 (design.md A5, "How rarely guessing can pass"). How many problems
does a skill need for that to hold?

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

| Bound on recall at return | Window | Problems needed |
|---|---|---|
| 1/2 | 750 days | 16 |
| 1/10 | about 2.6 × 10⁷ days (70,000 years) | 50 |

R(t) for this card is 0.56 at one year, 0.39 at ten years and 0.28 at a
hundred. The power-law tail means a bound of 1/10 is reached only far
beyond any player's life, so the 50 counts posings over 70,000 years.
Read literally, the model says the 1-in-10 bound can hold only if no
problem ever repeats.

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
B(t) ≤ 1/10, or, if B never falls that far within the time a player
plays, the number made within that time, with that time stated and
justified.

## 5. Meanwhile

Bounded at FSRS-6's longest interval, 36,500 days, the densest schedule
makes 24 posings; within ten years, 19. Neither bound is justified yet,
so `POOL_PROBLEMS` stays 16 under the old bound of 1/2 until §4 is
settled.
