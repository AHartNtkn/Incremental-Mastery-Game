# 118. Note 12's exponential prices on the study clock: κ and failed reviews

**Status:** research (Claude, 2026-12-01); gap 2 derived (§3), gap 1 reduced
to the ask in §4. Governs: design Part D item 2, applying note 12/13's
construction P_n = κ^(n−1) under the study-funded harvest. Update this line
and the index row when it becomes a rule (CLAUDE.md, "How to settle an open
question" step 4).

**Governing text.** Design A3, A4, A12 (M1, M5, M7, M8); note 12 (archive),
"Single-slot pointwise threshold"; note 13 (archive) Q4(a), "One currency
attains both bounds"; note 14; brainstorm 03 (the study clock, adopted in
Anthony's 11-24 17:35 acceptance of the harvest).

## 1. What is already settled

Two of Anthony's requirements govern here:

- **R1** (A4, 11-23 21:00): "always be able to afford to purchase at least one
  new skill when they become available".
- **R2** (A3 and A12 M8, 12-01 20:47): "the price on all the other lessons
  would jump after the first purchase so they are no longer all affordable".

Note 12's single-slot pointwise threshold, confirmed by note 13 Q4(a),
applies to two players whose cumulative receipts through each purchase
differ by a factor κ. For the faster player to always clear and the slower
never to hold an extra topic's price, prices must grow at least as κ^(n−1).
Income per topic must grow by the same factor. κ is exactly the least
factor that works, and the construction P_n = κ^(n−1) with production
P_n/a attains it.

The summed rate Σ log(1 + I) grows about linearly in topics, so it cannot
meet this. The sum is Part B, not Anthony's words. His g(I) = log(1 + I) is
per building (11-24 17:39) and is unaffected.

R1 asks for one topic, not every ready one ("they may not be able to
purchase all of them", same message). So note 12's Theorem 2 obstruction,
which counts a blocked *second* slot, does not bind R1. The freed share is
not needed for R1.

## 2. Gap 1: which κ, on the study clock

Under the study-funded harvest, receipts are study minutes × rate, so note
12's clock is the study clock, not the calendar. Brainstorm 03 gives the
range Anthony stated: 15 minutes a day against an hour or more (11-24 16:51,
12-01 20:18).

- **The faster end is bounded below by construction.** A player with more
  daily time does fewer reviews per topic, never fewer than none. So at
  equal topic counts, the least cumulative receipts any all-pass player can
  have is the lesson minutes alone, Σ lessonMin × rate. That needs only the
  DAG. A budget above an hour therefore cannot make κ worse than this floor
  does.
- **The slower end is the 15-minute player.** Its receipts per topic
  exceed the floor by the reviews it sits while its topics age in calendar
  time.

So κ = sup over n, and over all-pass plan followers with budgets of 15
minutes a day or more, of

    (cumulative receipts through purchase n) ÷ (the lesson-only floor through n).

Brainstorm 03 measured the study-minute ratio between the 15- and
60-minute players at 1.2–1.5×, and 1.4–1.6× with the rate. That is a
measurement on one simulator and not this sup, so it is not used as κ.

**Is R2 attainable for this range?** Yes, if the sup is finite. Note 12's
construction then applies with that κ. The sup is finite only if a
15-minute player's review minutes per topic are bounded. They are when the
memory model caps stability (S_MAX = 3650 days) and the planner gives a
lesson some share of each day's budget. Whether the game's planner (note
46, note 75) guarantees that share is not established here. That, and the
value of the sup, is the ask in §4.

## 3. Gap 2: R1 need not survive failed reviews (derived)

1. **A4 names the short-of-money state and accepts it.** A player short of
   money "will essentially not be able to do anything except review until
   enough builds up", and balance makes that rare (11-23 21:00). Reviewing
   is study, and study funds income (A3), so that state ends by playing.
2. **A3 and M5 require failure to cost.** "Failed reviews could actually do
   the opposite ... decrease the amount you get per harvest" (11-24 17:39);
   "doing badly honestly costs". If R1 held whatever the reviews' outcomes,
   a failed review would never delay a purchase. It would then cost nothing
   in the one thing income buys, against M5.
3. **Failed lessons already earn nothing** (A3, 11-24 19:24). The game
   already lets failure slow purchasing.

**So R1 is a guarantee for the player who passes every task.** This is the
same class the coin guarantees use (note 90 Rule R: "every task passed on
its first attempt"). A failed review may delay the next purchase, and
reviewing refills the purse. The construction may therefore assume the
rate never falls between purchases for the guaranteed class, since all-pass
reviews only lengthen intervals and so raise g. That removes the condition
"no intermediate rate changes" from note 12's theorem for this class.

**How g(I) enters.** On the guaranteed class g only rises, which only helps
R1. It widens κ, because the slower player's older topics have larger I.
So g enters as a factor whose spread across players at equal n is part of
κ's sup (§2). Any form that keeps each building's harvest tied to its
interval (A3) and multiplies the town's income by κ per topic meets both.
The least such form is R_n = s · κ^n · ḡ_n, with ḡ_n the mean of g(I_u)
over built topics. ḡ's spread is bounded by g(S_MAX)/g(S0) and enters the
sup as a factor.

## 4. The ask (for the researchers)

**Setting.**
- A fixed DAG of N topics, with per-topic lesson and review standard
  minutes.
- The game's memory model (FSRS-4.5, stability capped at S_MAX).
- The game's planner (note 46's objective, note 75 below the hold budget,
  prefix continuation above).
- All-pass players with daily study budgets B ≥ 15 minutes.
- Income per study minute after n purchases is s · κ^n · ḡ_n.

**Question.** Is

    κ* = sup over n ≤ N and B ≥ 15 of (cumulative receipts through purchase n) ÷ (Σ_{i≤n} lessonMin_i · s·κ^(i−1)·g(S0))

finite? If it is, give it, or a bound on it computable from the DAG's
minutes and the memory constants alone. Here κ* must solve its own fixed
point, since the receipts depend on κ. If it is not finite, find the least
planner property, such as a lesson share of each day's budget, that makes
it finite, and give κ* under that property.

**What each answer changes.**
- A finite bound computable from the DAG: the game-constants stage writes
  κ = that bound, and `economy.ts` prices topic n at P₁ · κ^(n−1) with the
  rate above.
- Finite only under a planner property: that property becomes a planner
  rule first.
- No finite κ even then: R1 and R2 cannot both hold pointwise for this
  range, and the question goes back as the choice between them that note
  12 Theorem 2 describes.
