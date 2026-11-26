# Tool review 15: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** ff5e8120, files at ff5e8120: `game/src/core/coins.ts`, `game/src/core/coins.test.ts`, the coin hooks in `game/src/core/game.ts`, `nodeDayFlat` in `game/src/core/value.ts`, game/README.md choice 14; the game as rendered by `npx vite` in `game/` (stub content, a played town injected as a save)
**Governing:** note 76 §§3–4; note 82 §1 (property I), R1–R4, §5a; decisions "A second currency for interactions besides learning, gated by knowledge held" and "Coin prices scale with bought production, and puzzles pay on a bounded log gap scale"; decision "Reviews of what a player handles look at it rendered"; CLAUDE.md rules 12 and 15
**Verdict:** fail

## The change

Coins accrue in real time from opened workshops as U · m. U is COIN_BASE_PRODUCTION · k^(ℓ−1) for the town's workshop level ℓ. m is log(1+S) · min(1, R/0.9) of the building's own unit, integrated exactly: the amplifier is held while age ≤ S, and `recallIntegral` takes over after that.

- Prices are b · Î^β, where Î = opened × U.
- One town-wide multiplicative workshop ladder. Openings add to production rather than multiply it.
- Flourishes are the goals.
- Every step is gated on the knowledge L.
- L is collected node-days: `collectKnowledge` sums `nodeDayFlat` from each built node's `from` day to the practice's day stamp, for every built node one of whose units is fresh in the practice.

The builder asked three questions. Here are my answers.

## The builder's three questions

**1. Does L match note 76 §3?** Yes.

- Collection happens only on a practice. The `before` hook sees the fresh units while `mem` is still the memory before the practice.
- Every built node containing a practised unit is collected at the practice's day stamp. That covers a review of the node, a review or lesson of a containing node, and the node's own lesson (`startKnowledge`).
- L is a running sum of nonnegative terms, so it never falls. Test "never falls, and a failed review still collects" covers this.
- Between a node's `from` and the next stamp, none of its units was practised, so the memory used is the memory over the whole span.
- One function computes the daily integral. `nodeDayFlat` is the planner's undiscounted integral, and `rDayFlat` calls it too.
- Note 76 §3 names `nodeInt`, which is the discounted one. Pointing it at `nodeDayFlat` would make the note match. This is not a defect in the code.
- Accrual of coins runs before every memory change (`coinPractice`), so `accrue`'s precondition holds.

**2. Do choice 14's gap-fills follow from notes 76 and 82?**

- *Town-wide multiplicative ladder:* follows. It is note 82 Prop. 4's exact case. At M̃ = 0 the code gives W'/W = 0.807 = k^(β−1) + b_c/b_G, which is within θ = 0.9 (R2).
- *Î = opened × U, first opening free at Î = 0, a lesson changes no price:* follows from R1 and Prop. 3.
- *Thresholds:* do **not** follow. They break property I (finding 1).

**3. Do the buy buttons meet note 82 §5a?** Mostly. An investment's button shows W → W′ at the current income, and a locked item shows the knowledge it still needs. The one gap is that the lock does not say which learning reopens it. That is game-ui's surface, recorded in game-ui review 11.

## What I saw

![A played town: the workshop line is locked behind knowledge while 4,871 coins sit unspent and only a flourish is offered](img/game-review-15-locked.png)

The town was injected as a save after four simulated days, with every review done and every affordable investment bought.

- The counter shows 4,871 🪙 at +157 an hour and 📚 2. The workshop button is greyed: "🏭 Workshops ×2 (level 4)", "🔒 2 more 📚".
- In the panel for Multiplication facts, the only coin action is "🌷 Flowers · 88 🪙". The building shows "+95 🪙 an hour".
- Every remaining goal here is a flourish, and the investment line is locked. In this screenshot the coins already cover the goal, so case (a) holds. Finding 1 is the same state just after a purchase, which is where (a) does not hold.
- No console errors.

## Would I be proud of it?

No. The coin loop reads well, and investments that are open are honest about the wait. But the threshold layout routinely leaves a player with goals to save for and nothing to build up with. That is exactly the dead stretch note 82 was written to prevent.

## Findings

1. **Property I fails in reachable states (note 82 §1, R2).**
   - Workshop level ℓ is step ℓ−1 and flourish level ℓ is step ℓ. So at step s, the town can buy only s workshop levels, while n buildings × s flourish levels are open.
   - Once the workshop levels L allows are bought, every remaining open flourish has no investment beside it. Just after a purchase, (G−M)/G ≈ 1 > η = 0.643. So none of (a), (b) or (c) holds.
   - Probe, using the code's own functions at S = 3, full memory: 3 buildings, all opened, workshop level 2, L = 1.5, flourish 1 bought on one building, M = 0.
     - Goal: flourish 1 on the second building, G = 76.
     - Workshop 3 is locked (needs L ≥ 2).
     - No other investment is open.
   - This is a common state, not an edge case. With k = 2 the workshop is the first thing a player buys at each step, and n·s goals remain after it.
   - Note 82 does not say how the L-gates of investments and goals must interleave so that I holds below the ceiling. The README's gap-fill decided it by fiat, and the result breaks the note's property.
   - What is needed: a gating rule derived so that I holds whenever an open goal is unbought, or, if no gating can do that under D3, a theory note settling the conflict between D3 and I. That is the builder's to do (CLAUDE.md "How to settle an open question"). The test file has no test of I across states, only R2 for one fresh workshop purchase.
2. **Openings, the other investment, can fail θ or lengthen the wait (note 82 R2, "additive effects fail"; §6, share-based lines).**
   - Opening the (n+1)-th building multiplies Î and Y by (n+1)/n.
   - Probes at M = 0:
     - opening a third building with 2 open: W'/W = 0.916 > θ;
     - opening a seventh with 6 open: W'/W = 1.026, so buying it lengthens the wait.
   - The README says openings add, but the check note 82 §6 asks for ("R2 must be checked per line with its actual share") is not done.
   - On its own this would be a note, because the workshop line would carry (b). But it means openings cannot rescue finding 1.
3. **Minor (not a defect).** Note 76 §3 names `nodeInt` as the one function, while the implementation's function is `nodeDayFlat`. The note's pointer should follow, so a reader finds the function.

Checks run: `tsc --noEmit` clean; `vitest run` 8 files, 44 tests pass.

The probes were run with `tsx` on `coins.ts`, with nodes of one unit each at S = 3 and full memory. The three states and their outputs are in finding 1 and finding 2.
