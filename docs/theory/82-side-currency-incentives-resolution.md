# 82. Keeping coin investments worth making in every state

**Status:** research (Claude, 2026-11-26); derived, awaiting independent
review before it is carried into `docs/decisions.md`. Governs: prices,
returns and unlock cadence of the second currency (coins).

**The question.** Anthony (2026-11-26 21:42, project chat): the rewards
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

**Incentive property I(θ).** In every reachable state, one of:

1. **Below the ceiling** (an open goal is unbought): either the goal is
   affordable now (W = 0, so buying it is the interaction), or some open
   investment gives W'/W ≤ θ, for a fixed θ < 1, so building up shortens
   the wait by a fixed fraction at least.
2. **At the ceiling** (every open goal bought): a learning action is what
   reopens the side (note 76 D3), and nothing else does.

Part 2 is not a gap in I; it is D3. Anthony's wish for incentive "regardless
of state" can only mean part 1 everywhere below the ceiling, plus a ceiling
that is reached as rarely as the design can arrange (§4).

The states the property must survive: early (little bought), deep (much
bought, high income), after neglect (memory multipliers sagged), after
absence (coins piled up), and with some puzzles solved to their best.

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
  index, b = price/Î^β, and M̃ = M/Î^β. For an investment of base cost b_c
  that multiplies all base production by k (a global line), Î and Y both
  scale by k and the goal price by k^β, so

    W'/W = (k^β·b_G − M̃ + b_c) / (k·(b_G − M̃)).

  With β = 1 this is 1 + (b_c + (k − 1)M̃)/(k(b_G − M̃)) > 1: the purchase
  always lengthens the wait. With β < 1 and b_c small it is about
  k^(β−1) < 1. ∎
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

**Rule R2 (ladders that meet I).** From Prop. 2 with M̃ = 0, a global line's
next level meets W'/W ≤ θ against the cheapest open goal exactly when

  b_c / b_G ≤ θ·k − k^β,

which needs k^(1−β) > 1/θ. Because R1 already raises every price with Î,
the bases of successive levels need not grow: a ladder with a constant
factor k and constant base ratio meets I at every level, and the geometric
growth familiar from idle games (§5) comes from the index instead of being
authored into each item. Additive effects (+ΔU per level) fail: their
factor k = 1 + ΔU/U falls toward 1 as U grows, so θk − k^β turns negative
and I fails deep in the line.

**Rule R3 (puzzle rates on a logarithmic gap scale).** Let a puzzle's
hypervolume gap be g = 1 − H/H*, with H* the hypervolume at the ideal point.
Anthony's requirement is that improving a solution is always worth
something; stated without reference to how good the player already is, it
says improving the gap by a factor λ adds the same rate at every level:
f(λg) − f(g) = φ(λ) for all g. For monotone f the only solutions are
f(g) = −a log g + const (Cauchy's equation in log g). So each halving of
the gap adds the same rate. Bounded as note 76 Prop. 8 requires, it is
capped at the gap g_best of the best known solution from the curation
(note 76 §5): rate = a · Î · m̄ · min(log(g_0/g), log(g_0/g_best)), with g_0
the gap of the first solution counted. Quoting it in units of Î keeps
puzzles the same share of income at every depth (Prop. 4 again), so they
never fade into irrelevance. m̄ is the puzzle's memory amplifier (note 76
Prop. 8 condition 5). When a puzzle reaches g_best its incentive ends, by
design (bounded rate); the hint of note 76 (real solutions) tells the
player where that is.

**Rule R4 (a cheap rung is always open).** Within every goal tier, the open
unbought goals form a geometric ladder from cheap to dear, so that until a
tier is nearly bought out its cheapest open goal costs at most h hours of
current income. With R1 that bound is again independent of Î. This is
what keeps interaction frequent between study sessions (note 76's purpose)
and removes early starvation.

## 3. The states

- **Early.** Î is small, so prices are small (R1), and the cheap rung of R4
  is affordable within h. I holds by Prop. 4.
- **Deep.** Î is large; prices grew as Î^β, so W does not collapse to zero
  (Prop. 1 avoided), and W'/W is unchanged (Prop. 4).
- **After neglect.** m_i sagged: income fell, every wait grew by the same
  factor, and W'/W is unchanged (Prop. 4), so investment is still worth it, and a review
  restores income without changing any price (Prop. 3).
- **After absence.** Coins piled up, so W = 0 for many goals: buying them is
  the interaction. If the pile exceeds everything open, the player is at
  the ceiling (part 2).
- **Puzzle solved to its best.** That puzzle's incentive ends (bounded, by
  design); others and production remain.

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
would weigh incentive strength against time at the ceiling is not given
(docs/research-asks.md).

## 5. The standard approaches, checked

- **Geometric costs against production** (Pecorella, "The Math of Idle
  Games", parts I–III, Kongregate, 2016; Cookie Clicker's 1.15 cost growth
  per building is the familiar instance). Whether waits grow or shrink is
  decided by comparing the growth of costs with the growth of production.
  R1 and R2 move that geometric growth into the price index. Taken alone, it keeps
  waits steady only on the designer's intended path, not off it (neglect,
  absence), which Prop. 4 adds.
- **Milestone multipliers** (a large factor at certain levels). They are
  multiplicative investments and fit R2 if their levels are L-gated.
- **Prestige** (reset side progress for a permanent multiplier). It exists
  to escape the stagnation of unbounded geometric costs. Here ceilings stop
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
