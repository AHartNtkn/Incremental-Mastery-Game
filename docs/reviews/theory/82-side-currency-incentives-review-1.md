# Theory review: note 82, keeping coin investments worth making in every state (review 1)

**Verdict: fail, four findings and three corrections.** The structure is
right, and so are most of the propositions:

- R1 prices on a high-water index of base production with β < 1;
- leaving memory out of the index (Prop. 3);
- the β = 1 result of Prop. 2;
- the ceiling trade-off of Prop. 5;
- the reading of the idle-game fixes against D1–D5.

But four things fail:

- the ladder condition of R2 comes from Prop. 2's formula at a stock
  where that formula does not apply, and it admits investments that
  lengthen the wait (KK1);
- the incentive property I(θ) as stated fails whenever a goal is nearly
  affordable (KK2);
- absolute waits do shrink with depth and grow with neglect, against
  what §3 and R4 say (KK3);
- R3's g₀ makes a puzzle pay more for a worse first attempt (KK4).

The sources say what they are cited for, except Cookie Clicker's 1.15
(LL2). The ask's stop at A2 is the right exit, but it leaves no trail
(LL3). Reviewer: the thread that reviewed notes 77 to 81, not note 82
(CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at `3512164`
([note 82](../../theory/82-side-currency-incentives-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§1–4 against note 76 (D1–D5; Prop. 7, production U_i·m_i; Prop. 8,
  puzzle rates bounded and dependent on the best result; §3, the index
  L of collected node-days, which reviews and lessons both move),
  principles 3, 4, 9 and 13, notes 11–14 (note 14: the pacing question
  "unposed until a playtest"), and `docs/research-asks.md` A2.
- Every formula recomputed by hand, with a numerical check at β = 0.5,
  k = 2, θ = 0.9.
- The sources, read at their pages:
  - Pecorella, "The Math of Idle Games", Part I (13 October 2016) and
    Part II (14 December 2016), Game Developer, reposted from
    Kongregate's blog;
  - Alharthi, Alsaedi, Toups, Tanenbaum and Hammer, "Playing to Wait: A
    Taxonomy of Idle Games", CHI 2018 (NSF PAR copy).

## What holds

- **Prop. 2's formula, where the investment is affordable now
  (M̃ ≥ b_c).** It holds. After the purchase, M' = M − c,
  G' = b_G(kÎ)^β and Y' = kY. Puzzle rates scale with Î under R3, so Y
  scales by k exactly for a global line. That gives
  W'/W = (k^β·b_G − M̃ + b_c)/(k(b_G − M̃)). At β = 1 it is
  1 + (b_c + (k − 1)M̃)/(k(b_G − M̃)) > 1. With β < 1 and b_c → 0 it
  tends to k^(β−1).
- **Prop. 4, for ratios.** The ratio contains neither Î nor Y, so a
  global line's worth does not depend on depth or on the memory
  multipliers, given the relative stock M̃. Neglect divides W and W' by
  the same factor. The per-building caveat (shares s and s_b) is right.
  Depth still enters through M̃ and through absolute waits (KK2, KK3).
- **Prop. 3.** A high-water mark cannot be lowered, and leaving m_i out
  removes the lever of neglecting reviews to buy cheaply (D1, D4).
- **The logarithmic step, as mathematics.** If f(λg) − f(g) = φ(λ) for
  all g and λ, then h(t) = f(e^t) satisfies Cauchy's equation, so a
  monotone f is −a·log g + const. Whether the requirement should be
  stated that way is LL1.
- **Prop. 5.** With finitely many open goods of total price P ∝ Î^β and
  income ∝ Î·m̄, the time to buy everything is ∝ Î^(β−1)/m̄. That falls as
  income rises exactly when β < 1, the condition Prop. 2 needs. L moves
  only by learning, so a fixed study rate gives a higher-income player
  more time at the ceiling. Right.

## Findings

**KK1 (R2's condition uses Prop. 2 where it does not apply). Must fix.**
R2 sets M̃ = 0 in Prop. 2. But Prop. 2's W' charges the price c against
the post-purchase income kY, as if the investment were bought on credit.
At M̃ = 0 it is not affordable: the player earns c at the old income Y,
then the goal at kY. For any M̃ < b_c,

  W'/W = [(b_c − M̃) + k^(β−1)·b_G] / (b_G − M̃),

and at M̃ = 0 the condition is

  b_c/b_G ≤ θ − k^(β−1),

k times stricter than the note's θk − k^β. The requirement
k^(1−β) > 1/θ is the same.

A counterexample at β = 0.5, k = 2, θ = 0.9: the note allows
b_c/b_G = 0.3 (its bound is 0.386), but the true ratio is
0.3 + 0.707 = 1.007 > 1, so that investment lengthens the wait. R2 must
use the corrected condition. Prop. 2 should state its domain (M̃ ≥ b_c)
and give the M̃ < b_c case.

**KK2 (I(θ) fails as a goal becomes affordable). Must fix.** For an
affordable investment, the ratio tends to infinity as M̃ → b_G. Its
numerator tends to (k^β − 1)·b_G + b_c > 0 while its denominator tends
to 0. It is at most θ only for

  M̃ ≤ (θk·b_G − k^β·b_G − b_c)/(θk − 1).

At β = 0.5, k = 2, θ = 0.9 and b_c = 0.1·b_G, that is M̃ ≤ 0.357·b_G.
At M̃ = 0.5·b_G the ratio is already 1.01. So in every state where the
cheapest goal is more than about a third paid for, and is not yet
affordable, no investment meets θ, and part 1 of I fails. Playing, this
is sensible: you wait the short time left. But the property claims every
state below the ceiling, and "checked once for all incomes" (Prop. 4)
inherits the error. Restate I so it holds. For example, add a case: the
remaining wait W is at most a fraction of the wait just after the last
purchase. Or state I only on the states right after each purchase, where
M̃ is smallest. Then show R2 meets the restated property.

**KK3 (absolute waits shrink with depth and grow with neglect). Must
fix.** Y = Σ U_i·m_i ≈ Î·m̄, and a price is b·Î^β. So the wait for the
cheapest goal is (b_G − M̃)·Î^(β−1)/m̄ in units of 1/U. Two claims in
the note are false:

- §3, "Deep": "prices grew as Î^β, so W does not collapse to zero
  (Prop. 1 avoided)". With β < 1, W → 0 as Î grows, slower than with
  fixed prices but still toward the one-tap state of Prop. 1. Only β = 1
  holds waits level, and Prop. 2 shows β = 1 voids investment. This is
  Prop. 5's trade-off, and §3 should say so instead of contradicting it.
  The ceilings bound Î, so the collapse is partial and β sets how far it
  goes.
- R4: "With R1 that bound is again independent of Î." The bound of h
  hours is decreasing in Î and increasing in 1/m̄. So it is checked at
  the start, where Î is smallest, and a neglected town (low m̄) breaks it
  by the factor 1/m̄. State R4 at the start with full memory, and say
  that neglect lengthens the cheap rung's wait by 1/m̄, which a review
  restores.

**KK4 (g₀ makes the rate depend on the first attempt). Must fix.** R3
pays a·Î·m̄·log(g₀/g), with g₀ "the gap of the first solution counted".
If g₀ is the player's own first solution, two players with the same
best gap are paid differently: the one whose first attempt was worse
earns more. Submitting a deliberately bad first solution then raises the
puzzle's rate for good. That breaks note 76 D2 and Prop. 8 condition 4
("its rate depends on the best result"). Make g₀ a per-puzzle constant.
The natural one is g₀ = 1, the reference point, where H = 0. The rate
is then a·Î·m̄·log(1/g), capped at log(1/g_best), and zero before any
solution dominates the reference point.

## Corrections

**LL1 (equal pay per halving is a choice).** Anthony's requirement, that
improving is always worth something, is met by any strictly decreasing
f of the gap. Note 76 already gives that through the hypervolume:
f = a(1 − g) is bounded and strictly monotone. Scale invariance, the
same pay per halving at every level, is an extra premise. It is a good
one (improvements near the front get harder, so each halving is rewarded
equally), but it is declared, not derived from Anthony's words. Say so,
give its reason, and say that the cap g_best is what keeps the log
bounded.

**LL2 (sources).**
- Pecorella Part I supports the seesaw: "idle games are a seesaw between
  production rates and costs", with costs growing "exponentially while
  production grows at a linear or polynomial rate", until the wait for
  the next generator "gets prohibitively long".
- Part I also defines prestige ("a reset … gaining … persistent
  multipliers to accelerate the next time through") and places it "once
  things really start to slow down". That supports §5's reading.
- Cookie Clicker's 1.15 is not in Parts I or II. Part I's example is
  AdVenture Capitalist's 1.07, and Part II mentions only "the Cookie
  Clicker model". Cite a source for 1.15 or drop the number.
- Alharthi et al. define idle games as "games that can progress without
  player interaction for some period of time", say "waiting is playing",
  and list "waiting for the right time to act" among the core mechanics.
  That supports §5's one-line reading. As far as was read, the paper does
  not discuss offline-earnings caps. The note does not attribute that to
  it, so this is fine.

**LL3 (the ask's A2 stop).** The exit is the right one. No decision,
note or principle weighs incentive strength against time at the
ceiling: note 76 D3 makes the ceiling the push to learn, while
Anthony's new request asks for incentive in every state, and nothing
ranks the two. But A2's exit also says the unsourced row "is itself a
pending decision", to be settled first. Two things are missing:

- **A trail.** `docs/ask-drafts/` has no draft for this ask. Keep one, as
  `carrier-per-act` was kept (note 80 review 3 II1).
- **An owner for the pending decision.** The precedent is the economy
  row of CLAUDE.md, whose pacing question is "unposed until a playtest"
  (note 14). Point β and the threshold spacing there, labelled as
  stopgaps like note 76's cadence and prices. Then "a playtest setting"
  is a recorded state, not a parked question.

## Common-sense look

- **Early.** Prices are small and the cheap rung is within h, so a new
  player buys something every few minutes. Good. This is also where
  waits are longest (KK3), so R4's h should be set here.
- **Saving for a goal.** Under R1, buying an upgrade raises every goal's
  price by k^β. A player watching a goal's price jump each time they
  upgrade will read it as a penalty unless the screen says why and for
  how long. Principle 13 asks that the player can predict what happens.
  The buy button should show the wait to the goal before and after the
  purchase, W and W', so the jump comes with the shorter wait it buys.
  Without that, this is the one part of the economy that would feel bad.
- **Capped.** Everything open is bought, and coins pile up. Only learning
  reopens the side, which is D3 and is intended. Prop. 5 means a player
  who reviews diligently, and so has full memory multipliers, reaches the
  ceiling soonest. That is acceptable only because reviews also move L
  (note 76 §3), so the diligent player's reviews do reopen it. The
  ceiling should say which learning reopens what (principle 13).
- **Neglected.** Income sags, prices hold, and every wait lengthens by
  1/m̄. Investments stay worth making (Prop. 4), and a review restores
  income without touching prices. Nothing is taken away (principle 9).
  It feels slower, not punished. Fine, once R4 states the 1/m̄ factor.
- **Late.** Waits shrink as Î^(β−1) (KK3), so deep in a tier, goods get
  cheap relative to income, and buying a burst of them at once becomes
  normal. The ceilings stop it from collapsing completely. Whether it
  feels flat is β's playtest setting, and the note should say this is
  where to look.

## What a passing version needs

Correct R2's condition and give Prop. 2's domain (KK1). Restate I so it
holds near affordability (KK2). Replace §3's "Deep" and R4's
independence claim with the Î^(β−1)/m̄ scaling (KK3). Fix g₀ per puzzle
(KK4). Declare the log invariance (LL1). Fix the 1.15 citation (LL2).
Keep the ask's trail and point the pending decision at the economy
row's playtest-unposed status (LL3). The W-before-and-after indicator
from the common-sense look belongs in the mechanism.
