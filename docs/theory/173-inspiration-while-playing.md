# 173. Inspiration earned only while playing

**Now (2027-01-01):** replaced by note 174: inspiration is gone.

**Status:** applied in `game/src/core/economy.ts` and `game.ts` (Claude, 2027-01-01). Replaces note 160 §§4–5 (the
one-day cap, the floor prices) and note 166 §4 (prices across paces). Note 160 §§1–3 stand, with income counted by
the minute of play instead of the day. The wording of design.md that still says otherwise (A3 "Where inspiration
comes from", A4 "Who prices are set for", "The start", "The scale", "Play time doesn't matter") is put to the
project lead one paragraph at a time.

**What governs.** The project lead's words:
- 2026-12-07: "You could have the harvest come like once every 10 or 15 minutes [...] And the person has to
  explicitly collect it. [...] model it as if you had a continuous harvest. But you stop past the cap when the
  player isn't actively playing." And a new player "should be able to unlock a few", never all.
- 2027-01-01: "if you don't play the game, you don't get any income", and how far someone who plays more gets ahead
  "doesn't matter".
- 2026-11-23: "they should always be able to afford to purchase at least one new skill when they become available.
  But if they have multiple skills available for purchase, they may not be able to purchase all of them."
- 2026-12-02: "make sure the typical player doesn't get stuck when they are ready to learn due to money troubles."

The one-day cap came from reading "Play time doesn't matter" as equal income for all. That reading is wrong.

## 1. Income

The town makes inspiration only while the game is on screen. It gathers at the town center, which is full after 10
minutes of play and then stops until collected. 10 is the end of "10 or 15" with the shorter wait, and it is longer
than any grade 4 lesson at standard speed (7.2 minutes), so a player who collects between lessons loses nothing.
A closed game, a hidden page and a sleeping device are the same thing to the game: a gap between two ticks of more
than 5 seconds (the screen ticks every second), which earns nothing.

## 2. The scale

A building adds s·q^b·ln(1 + I) a minute of play. "The first lesson earns 1" is 1 a minute, which keeps the first
prices whole numbers a player can tell apart. The billion is one full harvest once every skill is mastered.

## 3. Prices and the start

The typical player does every review due and every lesson open, at standard speed, with reviews recalled as often as
FSRS-6 predicts. How many minutes a day it plays is no longer an input. From the mean of 20 such players:
- **The start, R:** the skills it takes while the first harvest fills.
- **The growth, r:** the slope of the line closest to its income at each purchase (note 166 §4's fit).
- **The first price, P₁:** the highest for which it is never short: for every n ≥ R, P₁·(r^R + … + r^n) is at most
  what it has earned when it buys skill n.

**Grade 4:** R = 6, r = 1.157, P₁ = 11.6, a starting fund of 92. The first six skills cost 0, 13, 16, 18, 21 and 24.

## 4. What it does to play

Simulated on the grade 4 skills, one seeded player each:

| Player | Day one: skills taken, and with prices removed | Minutes waited for money, whole course | Days to finish, and with prices removed |
|---|---|---|---|
| Standard speed, an hour a day | 19, 19 | 0 of 870 | 21, 21 |
| Standard speed, 15 minutes a day | 8, 8 | 0 of 1,037 | 63, 63 |
| Three times slower, an hour a day | 9, 9 | 0 of 2,958 | 46, 46 |
| Skips every example, an hour a day | 26, 26 | 0 of 406 | 7, 7 |
| Skips every example, three hours a day | 71, 71 | 58 of 362, 4.3 at most | 2, 2 |
| Skips every example at twice standard speed, an hour a day | 45 | 44 of 237, 2.9 at most | – |

On day one the standard player can afford six skills at the start and then one or two of the 4 to 14 still open.
Later fewer skills are open at once, because each waits for its prerequisites to be mastered, and reviews bring in
income between lessons: over the whole course this player can afford everything open at 78% of its purchases.

**Steeper prices were tried.** With r = 1.17 that falls to 55%, but the player who skips every example then waits 103
of 517 minutes, and at 1.18, 178 of 610. Being stuck is the worse failure, so r follows income.
