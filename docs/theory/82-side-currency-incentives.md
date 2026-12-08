# 82. Keeping coin investments worth making in every state

**Status:** applied (Claude, 2026-11-26). Reviews 1 and 2 failed and
their findings KK1–KK4, LL1–LL3 and MM1–MM3 were applied; review 3 passed
(`docs/reviews/theory/82-side-currency-incentives-review-3.md`). Carried
into the decisions log (removed 2026-12-08; see git history) as "Coin prices scale with bought production, and
puzzles pay on a bounded log gap scale". R1, R2, θ, R4, §4's playtest parameters and R3's coin rate are
superseded by note 85 (decision 2026-11-26 "Coin levels per building,
priced on the reference path, and puzzle bonuses summed"); Props. 1–5,
R3's gap scale and §5a stand. Governs: prices,
returns and unlock cadence of the second currency (coins).

**The question.** The project lead (2026-11-26 21:42, project chat): the rewards
for coin upgrades and puzzle solutions "need to be balanced in such a way
that there's always some incentive to build them up … regardless of what
state they might be in", by a proper design rather than the standard
partial fixes of idle games. This note states that property against note
76's model, derives the rules that give it, shows what cannot hold, and
checks the usual idle-game fixes against note 76's dominance properties
D1–D5.

**Inputs.** Note 76 (§1 D1–D5; §3 the index L; Prop. 7 production is
U_i · m_i with m_i = log(1 + S_i) · min(1, R_i/0.9); Prop. 8 puzzles, rate
from the hypervolume of all solutions, bounded; Prop. 9 flourishes on
learning-built foundations, monuments; §4 the mechanism). Principles 3, 4,
9, 13.

## 1. Model and the property

Coins buy two kinds of thing.

- **Goals**: flourishes and monuments. They are what coins are *for*; they
  return no coins.
- **Investments**: production upgrades (they raise some U_i) and puzzle
  improvements (they raise a puzzle's rate; they cost effort, not coins).

At a state x the player has coins M, income Y = Σ_i U_i m_i + Σ_puzzles
(rates), and an open set of unbought goals and investments, bounded by the
ceilings of note 76 (L thresholds, foundations, learned units). Let G be the
price of the cheapest open unbought goal and W(x) = max(0, G − M)/Y the
wait for it. Buying an investment of price c changes the wait to W',
computed with the income and the goal price after the purchase (under R1
below, prices move with what is bought). The investment is worth making
when W'/W < 1.

**Incentive property I(θ, η).** In every reachable state, one of:

1. **Below the ceiling** (an open goal is unbought), one of:
   (a) the goal is affordable now (buying it is the interaction);
   (b) some open investment gives W'/W ≤ θ, for a fixed θ < 1, so building
   up shortens the wait by a fixed fraction at least;
   (c) at most a fraction η < 1 of the goal's price remains to be earned,
   (G − M)/G ≤ η, and waiting it out is the play. η is derived from the
   ladder (R2) and is not small: it covers at least the last half of
   every goal at the example parameters, so a player partway to a goal
   waits, as in any idle game (review 2 MM1).
   Case (c) is needed: as a goal nears affordability, any purchase that
   raises prices (R1) costs more wait than it saves, so no investment can
   meet θ there (review 1 KK2).
2. **At the ceiling** (every open goal bought): a learning action is what
   reopens the side (note 76 D3), and nothing else does.

Part 2 is not a gap in I; it is D3. The project lead's wish for incentive "regardless
of state" can only mean part 1 everywhere below the ceiling, plus a ceiling
that is reached as rarely as the design can arrange (§4).

The states the property must survive: early (little bought), deep (much
bought, high income), after neglect (memory multipliers sagged), after
absence (coins piled up), and with some puzzles solved past the curated
best.

## 2. What breaks the property, and the rules that prevent it

**Proposition 1 (fixed prices fail at both ends).** If every price is a
fixed number, then as income grows every wait W shrinks like 1/Y while an
investment's payback c/ΔY shrinks only if ΔY grows too. Deep players see
W → 0 (everything affordable at once: interaction collapses into one tap)
and early players see W large with no affordable investment (starvation).
No fixed price list satisfies I across a range of incomes wider than its
authored band. ∎

**Rule R1 (prices on a monotone index, exponent below one).** Every coin
price is posted as b · Î^β, where b is the item's authored base, 0 ≤ β < 1,
and Î is the **high-water mark of base production**, Σ_i U_i over what was
bought, excluding the memory multipliers and the puzzles.

- **Proposition 2 (β = 1 voids investment).** Write prices relative to the
  index, b = price/Î^β, and M̃ = M/Î^β. Take an investment of base cost
  b_c that multiplies all base production by k (a global line): Î and Y
  both scale by k (puzzle rates follow Î under R3) and the goal price by
  k^β. If it is affordable now (M̃ ≥ b_c),

    W'/W = (k^β·b_G − M̃ + b_c) / (k·(b_G − M̃)).

  If it is not (M̃ < b_c), the player first earns the rest of its price at
  the old income, then the goal at the new one:

    W'/W = ((b_c − M̃) + k^(β−1)·b_G) / (b_G − M̃).

  The two agree at M̃ = b_c. With β = 1 the first is
  1 + (b_c + (k − 1)M̃)/(k(b_G − M̃)) > 1 and the second
  1 + (b_c − M̃)/(b_G − M̃) > 1: the purchase always lengthens the wait.
  With β < 1 and b_c small both are about k^(β−1) < 1. ∎
- **Proposition 3 (the index must not fall, and must not see memory).** If
  the index could fall with something the player controls, there is a
  state where lowering it before a purchase pays. If it included m_i, the
  lever would be neglecting reviews to sag m_i and buy cheaply, which
  breaks note 76 D1/D4 (a learning action would cost coins). A high-water
  mark of bought production cannot be lowered, and leaving m_i out means a
  review's full effect on income reaches the player untaxed. ∎

**Proposition 4 (with R1, the incentive is scale-free).** The expression
for W'/W in Prop. 2 contains neither Î (how deep the player is) nor Y, so
neither the memory multipliers m_i (how neglected the town is) nor the
level reached changes whether an investment is worth making: neglect
lowers Y, which lengthens W and W' by the same factor. Only the authored
bases (b_G, b_c), the factor k and the relative stock M̃ enter. So I(θ) is a
property of the authored ladders, checked once for all incomes. For a line
that multiplies one building's production, Y and Î scale by
1 + (k − 1)s and 1 + (k − 1)s_b, where s and s_b are that building's shares
of income and of base production; uneven sag moves s, so per-building lines
must be checked at their actual shares, and global lines are exact. ∎

**Rule R2 (ladders that meet I).** On M̃ < b_c the second formula is
(A − M̃)/(b_G − M̃) with A = b_c + k^(β−1)·b_G, which falls as M̃ grows when
A < b_G; on M̃ ≥ b_c the first rises with M̃. So W'/W is largest at M̃ = 0
on the first stretch, and the line meets (b) from just after a purchase
(M̃ = 0) through M̃ = b_c exactly when

  b_c / b_G ≤ θ − k^(β−1),

which needs k^(1−β) > 1/θ. Past b_c it keeps meeting (b) up to

  M̃* = (θk·b_G − k^β·b_G − b_c) / (θk − 1),

and beyond M̃* the remaining fraction is (b_G − M̃*)/b_G. Setting
η = 1 − M̃*/b_G makes case (c) cover every stock past M̃*, so a ladder that
meets the condition above meets I(θ, η) at every stock. Example (review 1):
β = 0.5, k = 2, θ = 0.9 allow b_c/b_G ≤ 0.193; at b_c = 0.1·b_G,
M̃* = 0.357·b_G and η = 0.643.

What case (c) covers, plainly (review 2 MM1). η = (k^β − 1 + b_c/b_G)/(θk − 1),
whose floor as b_c → 0 is (k^β − 1)/(θk − 1): 0.518 at β = 0.5, k = 2,
θ = 0.9. So (c) always covers at least the last ~52% of every goal's price
at these parameters, and 64% in the example. Case (b) carries the
property's content from a purchase up to M̃*. Between M̃* and
(k − k^β − b_c/b_G)/(k − 1)·b_G (0.486·b_G in the example) an investment
still shortens the wait, by less than the fraction θ; past that point it
lengthens it, which is why (c) says to wait. A larger k or a smaller β
raises M̃* and lowers η. Because R1 already raises every price with
Î, successive levels need not grow their bases: a ladder with constant k
and constant base ratio meets I at every level, and the geometric growth
familiar from idle games (§5) comes from the index instead of being
authored into each item. Additive effects (+ΔU per level) fail: their
factor k = 1 + ΔU/U falls toward 1 as U grows, θ − k^(β−1) turns negative,
and I fails deep in the line. *(Review 1 KK1: the first version used the
affordable formula at M̃ = 0 and gave θk − k^β, which admits investments
that lengthen the wait.)*

**Rule R3 (puzzle rates on a logarithmic gap scale).** Let a puzzle's
hypervolume gap be g = 1 − H/H*, with H* the hypervolume at the ideal point;
g = 1 at the reference point, before any solution counts. The project lead's
requirement, that improving is always worth something, is met by any
strictly decreasing rate in g, which note 76's hypervolume already gives
(review 1 LL1). This rule adds one premise, declared here as a choice:
**each halving of the gap pays the same**, because improvements near the
front get harder and a scale-free reward keeps the last ones as worth
chasing as the first. Stated for every level, f(λg) − f(g) = φ(λ) for all
g, and for monotone f the only solutions are f(g) = −a log g + const
(Cauchy's equation in log g). The constant is fixed per puzzle at the
reference point, g₀ = 1, never at the player's own first attempt, which
would pay more for a worse first solution and break note 76 D2 (review 1
KK4). The pure logarithm is unbounded at the ideal point (g → 0), and
note 76 Prop. 8 needs the rate both bounded by the ideal point and strict
for every new non-dominated solution, so exact scale invariance cannot
hold all the way down. It is kept wherever g is well above a small ε:

  rate = a · Î · m̄ · log((1 + ε)/(g + ε)),  0 < ε ≤ g_best where g_best > 0,

with g_best the best known gap from the curation (note 76 §5). The rate is
zero at the reference point (g = 1) and until a solution dominates it,
strictly increasing as g falls, and bounded by a · Î · m̄ · log((1 + ε)/ε)
at the ideal point. A halving of the gap pays log((g + ε)/(g/2 + ε)), which
is log 2 to within the ratio ε/g, so it is the same per halving across the
range the curation reached and still pays for beating the curated best,
by less per halving as g nears ε. A cap at g_best would pay nothing for
beating the designers, which Prop. 8 excludes (review 2 MM2). Quoting it in units of
Î keeps puzzles the same share of income at every depth (Prop. 4), so they
never fade into irrelevance. m̄ is the puzzle's memory amplifier (note 76
Prop. 8 condition 5). A puzzle's incentive ends only at the ideal point,
which is note 76's bound; the hint of note 76 (real solutions) keeps
telling the player where the known best is.

**Rule R4 (a cheap rung is always open).** Within every goal tier, the open
unbought goals form a geometric ladder from cheap to dear, so that until a
tier is nearly bought out its cheapest open goal costs at most h hours of
income. Absolute waits are not scale-free: with Y ≈ Î·m̄ and prices b·Î^β,
the wait for a rung is (b_G − M̃)·Î^(β−1)/m̄ (in units of 1/U). It is longest
where Î is smallest, so h is set at the start of the game with full memory;
deeper, the same rung is reached faster. Neglect lengthens it by the factor
1/m̄, which a review restores (review 1 KK3). This keeps interaction frequent
between study sessions (note 76's purpose) and removes early starvation.

## 3. The states

- **Early.** Î is small, so prices are small (R1); waits are longest here,
  which is where R4's h is set. I holds by R2 and Prop. 4.
- **Deep.** Î is large. Waits shrink as Î^(β−1): slower than with fixed
  prices, but still toward Prop. 1's one-tap state, and only β = 1 would
  hold them level, which Prop. 2 rules out. This is Prop. 5's trade-off
  seen from below the ceiling; the ceilings bound Î, so the collapse is
  partial and β sets how far it goes. W'/W is unchanged (Prop. 4), so
  investing stays worth it. Whether late tiers feel flat is where β's
  playtest setting should look (review 1 KK3).
- **After neglect.** m_i sagged: income fell and every wait grew by the
  factor 1/m̄, but W'/W is unchanged (Prop. 4), so investment is still
  worth it, and a review restores income without changing any price
  (Prop. 3). It feels slower, not punished.
- **After absence.** Coins piled up, so W = 0 for many goals: buying them is
  the interaction. If the pile exceeds everything open, the player is at
  the ceiling (part 2).
- **Puzzle solved past the curated best.** It still pays, strictly, for
  every further improvement (R3), by less per halving as the gap nears ε;
  it stops only at the ideal point. Others and production remain.

## 4. What cannot be had: the ceiling trade-off

**Proposition 5.** Under note 76 D3 (side progress bounded by a function of
L, which side play cannot move), any rule under which more income shortens
waits makes a higher-income player reach each ceiling sooner, and spend a
larger share of time at it. *Proof:* goods open below a ceiling have a
finite total price; time to buy them all is that total over income, which
falls as income rises whenever prices rise slower than income, which is
exactly the condition (β < 1) for investment to pay (Prop. 2). ∎

So the incentive to build up and the time spent waiting for learning are
the same lever. β moves along it: near 1, little incentive and rare
ceilings; near 0, strong incentive and frequent ceilings. Since authored
goods are finite, no β keeps every possible player off the ceiling for a
whole day between study sessions. The two numbers that set where a
planner-following player sits are β and how much the L thresholds open per
study day; neither is fixed by any objective the project has stated. They
are playtest parameters, labelled as stopgaps like note 76's cadence and
prices, with the constraint 0 ≤ β < 1 and the rules above. No research ask
is built: the ask construction stops at A2, because the objective that
would weigh incentive strength against time at the ceiling is not given.
The trail is the draft `docs/ask-drafts/coin-incentive-strength.json` (A1
stored; `ask.py set … A2` refused with the A2 exit, the objective having
no source). That missing objective is itself the pending decision, and it
belongs with the economy row's open question in CLAUDE.md, the pacing
question note 14 leaves "unposed until a playtest": β and the threshold
spacing are set at that playtest, as recorded stopgaps (review 1 LL3).

## 5. The standard approaches, checked

- **Geometric costs against production** (Pecorella, "The Math of Idle
  Games", Part I, 13 October 2016, and Part II, 14 December 2016, Game
  Developer, from Kongregate's blog). Part I: "idle games are a seesaw
  between production rates and costs", with costs growing exponentially
  while production grows at a linear or polynomial rate, until the wait for
  the next generator "gets prohibitively long"; its example cost growth is
  AdVenture Capitalist's 1.07 per purchase. Whether waits grow or shrink is
  decided by comparing the growth of costs with the growth of production.
  R1 and R2 move that geometric growth into the price index. Taken alone, it keeps
  waits steady only on the designer's intended path, not off it (neglect,
  absence), which Prop. 4 adds.
- **Milestone multipliers** (a large factor at certain levels). They are
  multiplicative investments and fit R2 if their levels are L-gated.
- **Prestige** (Pecorella Part I: "a reset … gaining … persistent
  multipliers to accelerate the next time through", placed "once things
  really start to slow down"). It exists to escape the stagnation of
  unbounded geometric costs. Here ceilings stop
  progress before stagnation, and learning reopens it, so learning plays
  prestige's role. A reset would also have to be voluntary to respect D5,
  and its multiplier would let side progress grow without learning, against
  D3. Not used.
- **Offline earnings caps.** They limit what absence piles up. Optional
  here: a storage line (note 76 §4) can cap coins, which narrows the
  absence case of §3 at the cost of wasting production while away.
  Production pausing when full keeps "nothing is lost" (D5) only if
  pausing, not discarding.
- **Taxonomy** (Alharthi et al., "Playing to Wait: A Taxonomy of Idle
  Games", CHI 2018). Idle games are built around waiting as the
  interaction. Note 76 constrains the waiting so that learning, not idling,
  is what ends the long waits; this note keeps the short waits short.

## 5a. What the player must see

Under R1, buying an upgrade raises every goal's price by k^β. A player who
sees a goal's price jump will read it as a penalty unless the screen says
what it buys (design.md's "The player can always predict what happens next"; review 1, common-sense look). So the buy
button of every investment shows the wait to the goal it is aimed at
before and after the purchase, W and W', both at the current income, so
the numbers are a function of the present state: what happens if nothing
else changes (design.md's "The player can always predict what happens next"; review 2 MM3). Income moves with the memory
multipliers before the goal is reached, and the button does not forecast
that. A ceiling says which learning reopens what.

## 6. What this cannot enforce

- That players value goals. Flourishes and monuments return no coins;
  that a player wants them is the premise of any sink and cannot be
  derived.
- θ, h, β, the ladders' ratios and the threshold spacing are parameters;
  the rules make I hold for any values satisfying R1–R4, but how strong the
  incentive feels is a playtest question.
- Share-based investments (s small for one building among many) can have
  small relative gains; R2 must be checked per line with its actual share,
  and global lines (multiplying all production) avoid the problem.
- Prop. 5's trade-off is real and is not tuned away.
