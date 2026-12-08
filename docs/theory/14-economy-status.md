# Where the economy theory stands (after 11–13)

Summary written 2026-11-24 for whoever picks this up next, in the style of
[09](09-status-after-three-rounds.md). [11](archive/11-economy-pacing-ask.md)
is the question; the researchers' answers are
[12](archive/12-economy-pacing-answer.md) (Q1–Q3) and
[13](archive/13-performance-currencies-harvest-answer.md) (expanded Q1, Q4, Q5). This note
says what they settled, what we checked, and what it means for the game.

## The headline

**The question as posed had loopholes, and the answers expose them.** Our
metrics were long-run frequencies of bad sessions, an abundance test on the
money a player *arrives* with, and nominal income shares. Each can be met by
designs that are useless in a game:

- rare waits that grow without bound (they have frequency zero);
- a first topic priced at exactly the player's whole wallet, with every later
  topic in the session refunded by the lesson before it (arrival money never
  covers "one more", so abundance is zero by definition);
- income rates that collapse between stages.

So the "ideal corner" of Q1 and Q2 (no blocking, no abundance, pure idle
income) is **attainable on paper and not informative**. The informative
results are the obstructions and the specific constructions below.

## Settled

| Question | Answer | Where |
|---|---|---|
| Can any economy with **no payments at purchase or lesson time** handle a scheduler that, after the same gap, offers either one lesson or two? | **No.** Blocking B and abundance A satisfy B ≥ (1 − A)/(2 − A). In our calibration the best possible worst case is max(B, A) = (3 − √5)/2 ≈ **38%** of sessions. This holds for static and adaptive designs, and for any number of currencies. A savings cap attains it. | 12 Thm 2, 13 |
| What fixes it? | A **small refund when a topic is bought (or its lesson completed)**, paid in the same session. Example: every topic costs 1, savings are capped just under 2, and each purchase refunds a small e. A player arrives with less than 2 (can't buy two outright: not abundant) but the refund lets a second slot clear (not blocked). Refunds can be a vanishing share of income. | 13 "One currency attains the literal target", 12 Thm 4 |
| Cost of that cap on calendar-time income | On the calibrated worst path, 25/31 ≈ 81% of potential time income is never collected. Moot under the study-funded harvest (the decisions log (removed 2026-12-08; see git history)), where calendar time doesn't earn anyway. | 13 |
| Steep prices for matched fast/slow players (single slot, pointwise) | Minimum per-topic growth is **exactly κ**, and the slow player then always holds a share 1 − 1/κ of income unspent. Confirms our Corollary 1 sharply. | 12, 13 |
| Several currencies (the project lead's idea) | **Not needed for pacing**: one currency with cap + refund already hits the target. **Can't beat the burst bound** without refunds. Fresh currencies can replace steep growth only in the narrow pointwise sense, needing ⌈N/k(h, κ)⌉ currencies. Pricing topics in their prerequisites' currencies has no uniform guarantee and doesn't make review pay track learning value. | 13 |
| Our proposed log-potential income r = a·exp(c·knowledge) | **Fails completely**: income is bounded, so quitting earns the same long-run growth as learning. | 12 Q3 |
| Is any design aligned (money-optimal ⇒ learning-optimal)? | **Adaptive, yes**, if the economy sees the scheduler's modeled recall: post the first price as k·exp(c·∫recall dt) with small refunds; log-wealth growth then equals c × the learning objective for every policy. **Static, no** for discounted learning (delay-and-replay argument); for average learning it depends on the memory law. | 12 Q3 |
| Study-funded harvest (current decision) with rate g(review interval): is any g aligned under log-growth? | **No, for every g**: harvest wealth grows subexponentially, so "earn one harvest and quit" is money-optimal. Alignment has to be judged with a different monetary objective (total harvest); for a given finite problem there is an exact LP test. | 13 Q5(a) |
| Can g make earnings per topic equal across ability? | **No exact equalizer exists.** Best on the simulator traces: a threshold at the first interval (≈ a constant rate per learned topic), worst ability spread 1.35–1.76 depending on panel and failed-lesson credit. Steeper g is worse: at 40 topics the spreads for g = 1, log(1+I), √I, I are 1.87, 2.04, 2.26, 2.93 across ability and 2.19, 3.98, 5.36, 15.3 across budgets. | 13 |
| Which g best rewards the right review in a small exact test? | log(1+I) (0.07% learning loss), then √I (0.9%), I (2.7%), constant (6.0%). | 13 |

## What we checked

- The closed forms: (3 − √5)/2 is the fixed point of A = (1 − A)/(2 − A);
  19/15 = 0.95/0.75; 525/421 = (1 + .25 + .25²)/(1 + .05 + .05²).
- The researchers caught an error of ours: our toy's "idle share 0.61"
  mixed price units. Recomputed in a common currency it is 0.0696, exactly
  their figure. `archive/sim/economy_pacing.py` is fixed and the table in 11 is
  corrected.
- `archive/sim/interval_harvest.py` reruns to the published output (8 lines differ
  in the last digit).
- We did **not** check the long proofs (Theorem 3's converse, the drift
  mistake-count table, the currency-count formula, the 25/31 lower bound)
  line by line.

## What it means for the design

1. **Add a small same-session refund on lesson purchase.** Without one, about
   38% of sessions will either leave the player money to spare or block a
   lesson whenever the scheduler sometimes gives two lessons after a gap.
   In the town framing it's natural: finishing construction returns some
   materials, enough to start the next site the same day. This is a
   per-action payment, but a small one.
2. **The harvest cap already does the rest.** Price topics around one
   harvest's worth, cap the harvest just below two topics' worth, and refund
   the difference on the first purchase. That's the 13 construction.
3. **Multiple currencies are a flavor choice, not a pacing fix.** Use them
   (one per district) if they make the town richer to play, not because the
   maths needs them.
4. **"Money-optimal = learning-optimal" can't be a theorem for the
   harvest economy** under long-run growth. It can be checked numerically
   on our simulator for a concrete objective (total harvest), and the
   adaptive design of 12 shows what full alignment would require (prices
   tied to modeled recall).
5. **The interval rate g is a genuine trade-off, not a derivation.** Flatter
   g is fairer across ability and especially across daily budgets; log(1+I)
   rewards the right reviews best in the small test. log(1+I) is the
   compromise: it keeps the coherence the project lead wanted (longer interval, more
   income) at roughly 2× ability spread and 4× budget spread at 40 topics,
   against about 1.9× and 2.2× for a flat rate. Giving failed lessons no
   study credit reduces the ability spread further.

## Still open

- ~~Which g~~: the project lead chose log(1 + I) (the decisions log (removed 2026-12-08; see git history), 2026-11-24).
- ~~Whether to add the refund~~: adopted, framed as resources freed when a
  construction finishes (the decisions log (removed 2026-12-08; see git history), 2026-11-24).
- ~~How failed lessons are credited~~: no harvest credit for failed lessons;
  resources are still freed on the attempt (the decisions log (removed 2026-12-08; see git history), 2026-11-24).
- A version of the pacing problem whose metrics can't be gamed: bounded
  waits per session instead of frequencies, and a choice-based definition of
  "money that matters" in place of the arrival-wallet test. Worth posing
  only if the refund design turns out not to feel right in play.
