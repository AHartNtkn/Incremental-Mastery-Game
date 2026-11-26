# 85. Puzzle bonuses as one multiplier, and the coin numbers from the balance objective

**Status:** research (Claude, 2026-11-26); awaiting independent review
before it is carried into `docs/decisions.md`. Supersedes, once adopted,
note 82's R1 (the town-wide price index), R2 and θ, R4, and §4's
"playtest parameters", and note 84's I′, R5 and R6 (which refine the
town-wide design this note replaces); note 84's Prop. 1 stands and is
used in §2. Note 82's Props. 1–5, R3's gap scale and §5a stand,
with R3's coin rate replaced by a factor (§1). Governs: the puzzle bonus
form, the coin price schedule, the knowledge thresholds of coin items,
and the session gaps the coin economy serves.

**The question.** Three inputs, all 2026-11-26.

1. Anthony (project chat, 22:10): each puzzle gives a bonus set by its
   solution quality; the bonuses "can all add together and then multiply
   the coin income", a fixed multiplier over the coin economy, because
   puzzles should have "an outsized effect … the best upgrades possible".
   He also objected that the numbers note 82 left to playtesting "ought to
   [have] an objective answer".
2. Anthony (22:20): when a new building is bought in a well-built town,
   "I should be able to immediately buy several of its upgrades", so the
   upgrade penalty "appl[ies] more to buildings that are already upgraded"
   and is "outpaced somewhat by … an implicit discount … for new
   buildings". And "around the time that the player finishes mastering all
   of the skills and has decent scores on all of the problems, then it
   shouldn't take that long to finish buying all of the upgrades … exactly
   at the point that you're finished with all of the content … the
   implicit discount should cancel out the exponential growth", so there
   is no "busy work to do when the game is essentially over".
3. The game's first coin build (`game/README.md` choice 14, ff5e812) filled
   three gaps by choice (one town-wide workshop ladder, a free first
   opening, lessons never changing coin prices), and game review 15 found
   two failures in it: a dead zone where open goals have no investment
   beside them, and openings that lengthen the wait.

**Inputs.** Note 76 (D1–D5; Props. 5–9; §3 the index L; §4); note 82
(§1 property I, Props. 1–5, R3, §5a); note 84 (Prop. 1, the investment
ceiling); note 11 §1.1 (the environment class
and its calibration) and §1.4 (blocking and abundance); Anthony's
2026-11-24 15:59 statement of the balance target
(`docs/vision/anthony-in-his-own-words.md`, "Meaningful choices, no
artificial waiting"); `docs/reviews/tools/game-review-15.md`.

## 1. Puzzle bonuses: one factor per puzzle, multiplied

Let X = Σ_i x_i be the town's base production (bought production times
memory, note 76 Prop. 7) and F the puzzle factor, so income is Y = X · F.

**Proposition 1 (the puzzle factor must stay out of every price).** If
any price rose with F, improving a puzzle could lengthen a wait. *Proof.*
Let an improvement multiply F by f > 1 and a goal's price G by f^β (β > 0),
with stock M. Then W' < W iff f^β G − M < f(G − M), that is iff
M < G(f − f^β)/(f − 1). For larger stocks, which every goal passes through
on its way to being bought, the improvement lengthens the wait. That
contradicts note 76 Prop. 8 (strict for every non-dominated solution). ∎

**Proposition 2 (with F outside prices, a puzzle improvement always pays,
in every state).** An improvement spends no coins and moves no price, so
every positive wait becomes W/f. This holds wherever a coin investment
fails, including the last stretch of a goal, where spending delays it
(note 82 case (c)). It needs X > 0, which the free first opening of §3
gives from the first tap. ∎

**Proposition 3 (sum or product).** Under the sum Y = X(1 + Σ_p B_p), an
improvement ΔB on puzzle p gives W'/W = (1 + Σ)/(1 + Σ + ΔB). That depends
on the other puzzles' progress and tends to 1 as they are solved. A puzzle
of full bonus B̄ beats a coin purchase of factor f only while
1 + Σ < B̄/(f − 1). So with a fixed scale per puzzle, puzzles stop being
the best upgrade once a few are solved, against Anthony's stated aim. The
requirement that a puzzle's effect on every wait not depend on the other
puzzles' state is that F(…, x_p', …)/F(…, x_p, …) be independent of every
x_q, q ≠ p. Then log F is additively separable, F = Π_p φ_p(x_p). So the
product is the one form that keeps each puzzle the best upgrade whatever
else is solved. It stays bounded: there are finitely many puzzles, each
factor is bounded, and they open by learning (D3). ∎

Anthony allowed the sum ("we don't necessarily need them to all multiply
together") but asked for the best-upgrade property, which only the product
delivers. So the product is adopted.

**The factor (R3 carried over).** R3's premise, "each halving of the gap
pays the same", now applies to the factor: log φ_p obeys the same Cauchy
equation, so

  φ_p(g) = ((1 + ε)/(g + ε))^(a_p),  0 < ε ≤ g_best where g_best > 0,

with g the hypervolume gap of all the player's solutions to the puzzle.
Then φ_p(1) = 1 at the reference point, φ_p is strict for every new
non-dominated solution and bounded by ((1 + ε)/ε)^(a_p), and each halving
of the gap well above ε shortens every wait by the factor 2^(−a_p). Note
76 Prop. 8 condition 5 (learning raises its return) now holds through X,
which every review of an opened building raises. The puzzle's own m̄ is
dropped, so the puzzle is not tied to particular topics (note 76 Prop. 5).

**Its scale.** "Best upgrade" fixes a_p from below. The largest effect a
single coin purchase can have is the level factor k of §2 (one building
in a one-building town). A puzzle solved to the curated best must at least
match it: φ_p(g_best) ≥ k, so
a_p = log k / log((1 + ε)/(g_best + ε)), the smallest such value. With
that scale, a player who beats the curation has the strictly best upgrade
in the game. A larger a_p only widens the spread between puzzlers and
non-puzzlers, which §2's schedule must then absorb, so the smallest
qualifying scale is taken. The scale is computed from the puzzle's
curated g_best, never typed (rule 12).

## 2. Per-building lines, and the schedule the balance objective fixes

**The line (Anthony, 22:20).** Each building i has its own line of levels
ℓ_i = 0, 1, …, ℓ_max. Level 1 opens the building's workshop. Each level is
a visible improvement to that building (its flourish for that level, note
76 Prop. 9's equal room). It also multiplies the building's base
production by k: x_i = u · k^(ℓ_i − 1) · m_i. Level ℓ costs p(ℓ) coins,
the same for every building, and needs the town's knowledge L ≥ τ(ℓ).
There is no town-wide index: a price depends on the level bought and
nothing else. This replaces note 82 R1 and the game's town-wide workshop.
Monuments remain the only coin goals that are not also investments.

**Proposition 4 (penalty against discount).** A building's own line
saturates iff p(ℓ + 1)/p(ℓ) > k, because the wait for its next level
changes by the factor (p(ℓ + 1)/p(ℓ))/k per level. That is Anthony's
penalty on upgraded buildings. In a town of n buildings at level ℓ, a new
building's levels 1…j together cost about p(j)·g/(g − 1), with g the price
ratio. That is less than one more level on an established building
whenever j is a level or two below ℓ, and each early level costs a
vanishing share of the town's income. That is his discount on new
buildings: a new building can be bought up most of the way at once, but
not all the way. ∎

**The objective.** Anthony stated the balance target on 2026-11-24: "ride
that edge of forcing players to have to make meaningful choices … so that
they're not waiting artificially while at the same time they don't have so
much money to spend that it's meaningless. This seems like an optimization
problem that should have an objectively correct answer". Note 11 §1.4 made
that target precise for inspiration as blocking and abundance over a class
of environments. For coins, which accrue in real time, at a return after a
gap δ:

- **O1 (no artificial waiting).** Some open coin item is affordable.
- **O2 (money that matters).** Not every open coin item is affordable. If
  every one is, the return is at the ceiling and nothing is a choice.

Both are required robustly, for every player of the class, at every
return gap in [δ₋, δ₊]. The class and the gaps are note 11 §1.1's
calibration: δ₋ = 1 day (the scheduler releases work daily), δ₊ = 7 days
(a week away), the pace spread of daily budgets and ability, and here also
puzzle skill, from none to the curated best. Returns more often than
daily are served by puzzles (Prop. 2) and by new buildings' cheap levels,
so purchases need only guarantee the daily return. Anthony's 22:20 aim
adds:

- **O3 (alignment).** When the content is complete, at time t_c (every
  unit learned and held, every puzzle at the curated best, the reference
  for "decent scores"), the remaining levels take little time, and the
  discount cancels the growth there.

**Rule S (the price schedule is computed from the reference path).** Let
the reference town be the class's lower envelope: at each time, the least
coin income per built building that any class member following the
planner and buying as it can afford has. That member is the one O1 binds
for. Let t_ℓ be the time that town's frontier reaches level ℓ, and Y(t)
its coin income. Then

  p(ℓ) = δ₋ · Y(t_ℓ),  τ(ℓ) = L_ref(t_ℓ − δ₊·ρ),  ℓ_max = the frontier at t_c,

where ρ is the class's ratio of the greatest to the least income at the
same knowledge, and the first opening is free (§3). Each level costs one
day of the reference town's income at the time it is due: O1 at its edge,
as Anthony's "ride that edge" asks. Its gate
opens δ₊·ρ earlier, so the richest member still has a week's purchases
open (O2) when it arrives. All of these come from one function over the
planner simulator's runs of the class (rule 12). None is typed.

**Proposition 5 (Rule S meets O1–O3 and Anthony's penalty and discount).**

- *O1.* On the reference path, a frontier level costs δ₋ of income, so
  one is affordable at every daily return. A round, one level on each of
  n buildings, takes n·δ₋. New buildings' early levels, priced at earlier
  and smaller incomes, add purchases between. Richer members afford more.
- *O2.* Gates run δ₊·ρ ahead of the reference frontier, so the richest
  member has a week of purchases open on arrival.
- *Penalty and discount.* p(ℓ + 1)/p(ℓ) = Y(t_{ℓ+1})/Y(t_ℓ). On the
  reference path Y = n · F · u · k^(ℓ−1) · m̄, so the price ratio is k times
  the growth of n · Ψ between the two levels, with Ψ = m̄ · F the amplifier.
  While the town is still growing and mastery and puzzle scores are still
  rising, n · Ψ grows, the ratio exceeds k (Prop. 4) and every line
  saturates. New buildings' early levels were priced at an earlier,
  smaller income, so they are the discount.
- *O3, exactly as Anthony put it.* At t_c, n and Ψ stop growing (every
  building built, every unit held, every puzzle at its reference score),
  so the price ratio falls to k: the penalty and the discount cancel at
  completion, by construction. The levels left are those inside the gate
  lead, so finishing takes about δ₊·ρ for the class's poorest member and
  δ₊, a week, for its richest. ∎

The end is not zero, and cannot be, for a reason O2 gives: a player who
returns after a week must find something left to choose. At note 11's
pace spread (ρ near 3) that is up to about three weeks for the slowest
player, against a course of 200 topics that runs well over a year: a few
percent of it.

**What the schedule implies.** A frontier round takes n·δ₋, so the
frontier climbs dℓ/dt = 1/(n δ₋). With n ≈ λt during acquisition (λ
lessons a day), ℓ_max ≈ ln(t_c/t₁)/(λ δ₋): about a dozen at note 11's
calibration (λ = 0.5 a day, a course of about 400 days), not hundreds. A
dozen visible improvements per building is enough content, and the price
ratio between levels is the measured growth of n · Ψ times k.

**Proposition 6 (the dead zone of game review 15 is the investment
ceiling, and Rule S keeps it rare).** Note 84 Prop. 1 shows that under D3,
whatever the gating, a wait-minimising player reaches a state where every
open investment is bought and a goal remains far off. No gating removes
it: that is D3 doing its job. What can be removed is the goal that is not an investment. Under
the line above, every level is both the building's flourish and an
investment, so an open flourish always has an investment: itself. Only
monuments remain pure goals. A player saving for a monument with every
open level bought is at the **investment ceiling**: learning reopens it,
and any open puzzle below its ideal point pays meanwhile (Prop. 2).
Because gates run δ₊·ρ ahead of the reference frontier, a player following
the planner reaches that ceiling only after a week without learning. The
first build gated one workshop level per step against a flourish on every
building, which put it there after every step (review 15, finding 1). ∎

**Property I, restated.** In every reachable state, one of:

1. below the investment ceiling: the cheapest open goal is a level,
   which is also an investment, and for every class member it is
   affordable now or by the next daily return (O1 under Rule S). Every
   purchase the player makes builds up.
2. at the investment ceiling (every open level bought) or at the ceiling
   (every open item bought): learning reopens it (D3), and every open
   puzzle below its ideal point pays (Prop. 2).

Toward a monument, a level on building i of share s shortens the wait iff
p < (k − 1)·s·(G − M). For a frontier level on the reference path that is
(G − M)/Y > n·δ₋/(k − 1): investing pays toward a monument still more than
that many days away, and saving is the play inside it. That is note 82's
case (c), now stated in days. Note 82's θ, η and R2 are replaced by this
form, which is Anthony's actual requirement ("always some incentive"). θ
was a strengthening that per-building lines of small share cannot meet
and that no objective asked for.

**What k does, and why it is a presentation choice.** k is the production
factor of one level. Every requirement above holds for every k > 1:

- Rule S prices levels in income units, so the cadence of O1, O2 and O3
  does not depend on k.
- I holds through O1, whatever k is. Only the monument threshold
  n·δ₋/(k − 1) moves with k.
- The puzzle scale follows k (§1).
- D1–D5 do not involve it (§4).

k = 1 is excluded: levels would then produce nothing, and Anthony asked
for upgrades that reward (21:42). Within k > 1, k sets two things only:
how large one level's step in production looks, and how large the numbers
grow, about k^(ℓ_max) per building. No stated objective weighs either.
Each is the kind of choice principle 13 governs, the legibility of what
the player sees, not a balance parameter. k = 2 ("each level doubles this
building's output") is the most legible, and gives numbers near 2^12 per
building at the end. So k is recorded as a presentation choice, not a
playtest stopgap. Nothing else is left open.

## 3. The game builder's three choices

- **One town-wide workshop ladder.** Note 82 Prop. 4 supported it: a
  global line meets R2 exactly. Anthony's per-building lines replace it,
  and the strict form of I above does not need global lines. Superseded
  by §2.
- **A free first opening.** Derived. With nothing opened, X = 0, so every
  positive price is an infinite wait, and only a zero price or a grant
  leaves that state. Under Rule S the price of level 1 is δ₋ · Y(t₁), and
  Y(t₁) = 0, since the reference frontier is at level 1 when the town has
  no income yet. So every opening is free by the rule itself: a building
  produces from the tap that opens it, which keeps note 76 Prop. 7's
  "no upgrades, no production" with a zero price. The first build's index had a further defect that the new
  schedule removes: with nothing opened, Î = 0 made every unlocked
  flourish free, not just the opening.
- **Lessons never change coin prices.** Derived, from D2, not from note 82
  Prop. 3. If a learning action raised a coin price, it could lengthen a
  side wait, and learning first would no longer weakly dominate side play
  first. Under Rule S, a price depends only on the level bought, so no
  action of any kind changes it.
- **Openings that lengthen the wait (review 15, finding 2).** They came
  from the town-wide index: an opening raised Î, and so every price, while
  adding production at a shrinking share. With no index and a zero price,
  an opening adds production and moves no price, so it always shortens
  the wait. (Note 84's R6 had already repriced openings within the
  town-wide design, which Rule S replaces.)

## 4. Learning still dominates

- **D1.** Nothing in §§1–2 touches inspiration, the planner, memory or the
  tasks.
- **D2.** Prices depend only on levels, puzzle factors on the best result,
  and nothing is timed. Learning first never loses a side opportunity.
  Through new buildings' cheap levels it now gains one, since a lesson
  opens the next building's line.
- **D3.** Every level has its gate τ(ℓ) on L. Monuments keep theirs.
  Puzzles open by the units their moves use. Side progress below any L is
  finite.
- **D4 and D5.** L and its properties are unchanged (note 76 §3).
- **Topic ties (note 76 Prop. 5).** Every building has the same line and
  prices, so the new-building discount adds the same side value to every
  offered lesson and sways no choice among them. Dropping the puzzle's own
  m̄ (§1) removes the one remaining per-topic tie in the factor.
- **Compounding (note 76 Prop. 6).** Levels produce, so compounding is
  present. Its distortion lives only where a ceiling binds, and Rule S
  keeps ceilings a week of no learning away for the class. Its size stays
  the simulator measurement note 76 §5 names.
- **Production ordering on a short day (note 76 §5).** It is smaller
  than under the town-wide ladder. Buildings sit near one frontier, and new
  ones catch up at once, so their production differs mainly by memory.

## 5. What this cannot enforce

- The class is note 11's calibration. A player outside it (a fortnight
  away, a budget beyond the calibrated range) can reach the ceiling or
  wait longer than a day. That is the same limit note 11 accepts.
- Rule S needs the planner simulator to run the class, with puzzle skill
  modelled as none or the curated best. Until that exists, the game's
  values are stand-ins, and they must be labelled as such, not tuned.
- That players value flourishes and monuments (note 82 §6) is a premise of
  any sink.
- No research ask is needed. The objective is Anthony's own, made precise
  as note 11 did. Every number is a value of Rule S or of §1's scale, and
  k is a presentation choice with no effect on any requirement. The draft
  `docs/ask-drafts/coin-incentive-strength.json`, which stopped at A2 for
  want of this objective, is withdrawn.
