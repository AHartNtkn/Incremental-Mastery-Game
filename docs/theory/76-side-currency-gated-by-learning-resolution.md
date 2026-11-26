# 76. Interactions besides learning, and a second currency that learning gates

**Status:** rule (Claude, 2026-11-26), carried into `docs/decisions.md`
("A second currency for interactions besides learning, gated by knowledge
held"). Governs: any outer-loop mechanism other than lessons and reviews:
what it may buy, what funds it, and the knowledge index that gates it.

**The question.** Lessons and reviews are the only ways to touch the
economy, so the game has long stretches with nothing to do. Anthony
(2026-11-26, project chat) asks for other interactions, available more
often, that give the player something to think about and to spend on, as
the upgrades do in the racing game of [principle 4](../principles.md). His
constraint: "actually learning material and reviewing material, when those
options are available, they should dominate the other options." His
candidate direction, the same day: a secondary currency for non-learning
upgrades where every upgrade line "bottom[s] out at some point, requiring
learning or reviewing in order to get past that threshold."

This note makes "dominate" a definition (§1), derives what any such
mechanism may and may not do against the adopted economy (§2), picks the
index that gates it (§3), and states the mechanism (§4) and what it cannot
enforce (§5). No research ask is needed: everything that decides the design
is derived here, and what is left is a playtest parameter or a simulator
measurement (§5).

**Governing inputs.** Principles 3, 4, 7, 8, 9, 13; decisions of
2026-11-23 (topics are purchased) and 2026-11-24 (capped harvest funded by
study, rate g(I) = log(1 + I), freed resources, failed lessons earn no
credit, no daily goal); 2026-11-25 (gain then bias; the lesson offer is
ℓ + 1); notes 12 Q3, 13 (Q4, Q5(a)), 14, 46; brainstorm 03 B1/B2; the game's
economy as implemented (`game/src/core/economy.ts`, `game.ts`, `memory.ts`,
`value.ts`).

## 1. What "learning dominates" means

The outer-loop state is the coin purse (store, ripe, fields), the posted
price P, the memory, the built set, and whatever the new mechanism adds
(its state Σ). At any moment the player has learning tasks A_L (the
planner's reviews and offered lessons) and side actions A_S. A player
policy chooses, each day, which tasks to do, how hard to try, in what order,
which offered lesson to build, and which side actions to take.

A mechanism **keeps learning dominant** if it has all five properties:

- **D1. Money separation.** No side action changes the coin purse, the
  posted price, the harvest credit, the memory, the planner's inputs, or
  which tasks exist and what they contain. Then every payoff a learning
  task already has is untouched, along every path.
- **D2. Time separation.** No side opportunity expires, decays, or pays
  more for being taken at a particular time (no timed boosts, no limited
  offers, no streaks). Doing a learning task first never loses a side
  opportunity, so the two never compete for the player's time.
- **D3. Learning-only ceiling.** Side progress Ψ(t) is bounded by a
  function Φ(L(t)) of a learning index L, every side line reaches its
  ceiling with finitely much side currency, and only learning tasks move
  L. Past any finite amount of side play, the only action that raises Ψ is
  a learning task. (This is Anthony's "bottoming out".)
- **D4. The index ranks policies as the learning objective does.** L never
  decreases, and for every player policy L(T) equals the scheduler's
  objective accumulated to T, up to a bounded tail. Then a player who is at
  a ceiling and chooses learning actions to raise L is choosing them to
  raise the learning objective: skipping, failing on purpose, or picking a
  lower-value lesson can only lower it.
- **D5. Nothing breaks.** No outcome (a failed task, an absence) lowers L
  or takes back side progress ([principle 9](../principles.md)).

D1–D2 make learning and side play complements: the player never gives up
one for the other. D3 makes learning the only way forward once side play
is exhausted. D4–D5 make that pressure point toward the right learning, not
merely toward more activity.

## 2. What the adopted economy rules out

**Proposition 1 (coins cannot fund side purchases).** Spending coins on
anything but buildings weakly increases, on every path, the set of offered
lessons that cannot be paid for, and strictly increases it on some path.

*Proof.* `ripen` holds store + ripe at min(cap, store + ripe + F), where F
is what the fields could release in the elapsed time; with a pause instead
of a discard, F does not shrink when there is more room. Spending x first
gives min(cap, store − x + ripe + F) ≤ min(cap, store + ripe + F), so the
coins at every later moment are weakly lower, and purchase feasibility is
monotone in coins. Strictness: the burst construction adopted on
2026-11-24 (note 13, "One currency attains the literal target") clears a
two-lesson day only from an arrival wallet of at least 2P − e = 1.92P,
which is the cap itself. Any side spending that is not refilled before a
two-lesson day leaves the arrival wallet below the cap and blocks the
second lesson. ∎

So the second currency is not redundant here: it is required. Note 13
found extra currencies unnecessary *for pacing* (one currency with a cap
and a refund attains the target), and brainstorm 03 B1 rejected an idle
"gold" because it could buy nothing that matters. Neither applies: this
currency exists because coins have no room for a second sink (Prop. 1), and
the ceiling of D3 is what keeps it from becoming money that does not
matter.

**Proposition 2 (coin multipliers are void or break pacing).** The price
is posted as one mean lesson's minutes × the rate (`priceAt`). An upgrade
that multiplies coin income by m either also multiplies the posted price,
and then changes nothing a coin can buy, or it does not, and then each
study minute buys m times as much building, which breaks the
non-abundance half of the 2026-11-23 balance target (the player can
afford every offered lesson and more). ∎

**Proposition 3 (uncapped side income is decoupled).** If side progress is
not bounded by a learning index, a player who stops learning keeps
progressing on the side forever (with idle income) or for as long as the
side currency lasts. Side progress then says nothing about learning, which
is exactly the desynchronisation Anthony warned about. This is why D3 is a
requirement and not a balancing choice. ∎

**Proposition 4 (separation preserves every guarantee).** If the side
currency satisfies D1, then for any fixed sequence of learning actions and
outcomes, the coin purse, prices, memory, planner days and offers are the
same with or without the mechanism. Every result already established for
the economy and the scheduler (the pacing construction of notes 12–13, the
planner certificates of notes 48–49) holds unchanged. *Proof:* those
quantities are functions of the learning history and the clock only, and
D1 says Σ enters none of them. ∎

**Proposition 5 (per-topic thresholds distort the lesson choice).** If an
upgrade line's thresholds count only part of the town (one district, say),
then among offered lessons the side currency adds value to those in that
part beyond their learning value. Note 13's tie example (two lessons with
identical costs and earnings, learning weights 1 and v) then has a
side-optimal choice with learning fraction v, for any v < 1. So every line
must be gated by the same whole-town index. ∎

**Proposition 6 (compounding is a time preference).** If side upgrades
raise the side income itself, a unit of side progress is worth more the
earlier it comes, so where a ceiling binds the player weights earlier
increases of L more than later ones. That is a discount, which note 46
excludes from the learning objective. Because every level is gated by L
(D3), the side income is at most a function of L, so the distortion lives
only where the ceiling binds and vanishes from the long-run average (a
bounded multiplier leaves the gain unchanged). It can still reweight the
bias. This is the one residual of §5.

## 3. The learning index

D3–D5 need an index L that is moved only by learning tasks, never falls,
moves for reviews as well as lessons ("requiring learning or reviewing"),
and ranks policies like the scheduler's objective (gain, then bias: total
undiscounted node-days of knowledge, decision 2026-11-25). Five candidates,
evaluated against those requirements:

| Candidate L | Fails | Counterexample |
|---|---|---|
| Buildings built | D4, and "or reviewing" | Reviews never move it; at a ceiling, skipping every review costs nothing on the side. |
| Credited standard minutes | D4 | A deliberately failed review on a day the planner leaves unfilled (the rest days below the hold budget, note 49) buys several relearning reviews, each credited; failing on purpose raises L. |
| Current coin rate Σ log(1 + S) | D5 | A failed review lowers S (`observe`, `sLapse`), so a passed threshold would be lost. |
| Record rate (high-water mark of each unit's S) | D4 | A maintenance review at the stability cap S_MAX never sets a record, so at a ceiling it is worth nothing, although the scheduler's objective values it. |
| **Collected node-days** (below) | none | — |

**Collected node-days.** For each learned node i let f_i(t) be the
scheduler's own node recall: the product of its units' recalls, exactly as
`nodeInt` in `game/src/core/value.ts` integrates it, undiscounted. Node i's
node-days accrue continuously and are **collected** at the day stamp of any
day on which a task practised one of its units (a review of it, a review or
lesson of a node containing it, its own lesson). L(t) is the total
collected so far. It must be computed by that one function, never by a
second implementation (rule 12).

It meets each requirement:

- *Only learning moves it:* collection happens only on a practice; a day
  with no task collects nothing.
- *Never falls (D5):* it is a running total of nonnegative amounts. What
  has accrued but not yet been collected is kept, not lost.
- *Reviews and lessons both move it:* every task collects the nodes it
  practises; a lesson also starts a new node accruing.
- *Ranks policies as the objective (D4):* collected node-days to T equal
  the objective's undiscounted node-days to T minus, for each node, what
  accrued after its last practice before T. That tail is at most one
  inter-practice gap's worth per node, so it is bounded for any player who
  keeps the course, and vanishes from the long-run average. Hence
  L(T)/T → the gain and L(T) − gain·T orders policies by bias, the
  scheduler's own criterion. Failing on purpose lowers the modelled recall
  and so every later accrual; skipping a review leaves recall decaying;
  choosing a lower-value offered lesson accrues less. None can raise L.
- *Order does not matter:* practice is stamped on the day lattice
  (game/README choice 13), so a day's collection depends on which tasks
  were done, not their order, and uncollected node-days wait for the next
  practice, so stopping early forfeits nothing.

It also closes a gap the coin rate leaves open. With g(I) = log(1 + I) over
stability, skipping a review never lowers the coin rate while a failed one
does, and at the cap a review's expected rate change is negative (note 13
Q5(a)); the only coin reward for a maintenance review is its credit, which
waits in the fields while the storehouse is full. Under collected
node-days, the maintenance review the scheduler plans is worth what it
contributes to the objective. That coin-side gap is unchanged by this note.

## 4. The mechanism

1. **A second currency**, separate from coins, never convertible to or from
   coins, and with no effect on prices, harvest, storehouse, planner,
   research timers, task content, hints or walkthroughs (D1; Props. 1, 2, 4).
2. **Earned often.** It is produced by the town over time into its own
   capped store; while the store is full production pauses and nothing is
   lost (as the granary does), and the player collects it by tapping. This
   is what gives something to do between tasks. Its production rate is
   itself an upgrade line.
3. **Spent on upgrade lines** that are not learning: its own production and
   storage, town projects and decoration, and per-building "materials"
   upgrades (Anthony, 2026-11-23: "upgrade its materials or whatever to
   make it more profitable"), whose effect is on the side currency or the
   town's look, never on coins.
4. **Every level of every line has a threshold on L**, the town's collected
   node-days (§3), the same index for all lines (Prop. 5). Each line has
   finitely many levels below any threshold, so every line bottoms out
   (D3). Thresholds never move back (D5).
5. **Nothing timed.** No boosts that run for a period, no offers that
   expire, no streaks, nothing that decays (D2).
6. **What the player sees** follows [principle 13](../principles.md): a
   locked level shows how much knowledge it still needs, and each task's
   bubble shows how much it will collect, so the player can predict what a
   review or lesson unlocks. The wording and art are governed by the
   vision documents and brainstorm 09, not by this note.

## 5. What this cannot enforce, and what is left

- **Time preference at a binding ceiling (Prop. 6).** Where a ceiling
  binds, compounding side growth weights earlier node-days more. It cannot
  change the gain, and below the hold budget the planner itself still runs
  with the provisional δ = 1/180, which weights the same direction
  (decision 2026-11-26, "Problem 49 answered"). Its size on the bias is a
  simulator measurement (the side-optimal and the planner's choices on the
  same days), to be run when the mechanism is implemented, not a research
  question.
- **Cadence and prices.** How often side purchases come up, the threshold
  spacing, production rates and costs are player-experience parameters the
  learning objective does not determine. They are prototype stopgaps
  (game/README "choices made here"), tuned by playtest. By Prop. 4, no
  value of them can touch the coin economy or the scheduler.
- **Honesty of the model.** L rises only through modelled recall, which
  rises only by passing tasks. Help from outside the game is outside every
  economic guarantee, as it already is for coins.
- **Engagement is not dominance.** Side play may bring a player back more
  often; that is intended. It cannot make them do a task the scheduler did
  not offer (principle 8), and D1 forbids it from offering one.
