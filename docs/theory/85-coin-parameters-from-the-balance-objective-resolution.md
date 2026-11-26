# 85. Puzzle bonuses as one multiplier, and the coin numbers from the balance objective

**Status:** research (Claude, 2026-11-26). Review 1 failed
(`docs/reviews/theory/85-coin-parameters-review-1.md`), and its findings
NN1–NN3 and OO1–OO3 are applied. Awaiting review 2, then
`docs/decisions.md`. Once adopted it supersedes note 82's R1 (the
town-wide price index), R2 and θ, R4, and the "playtest parameters" of
§4, and note 84's I′, R5 and R6, which refine the town-wide design this
note replaces. Note 84's Prop. 1 stands and is used in §2. Note 82's
Props. 1–5, R3's gap scale and §5a stand. R3's scale constant is now
derived (§1). Governs: the puzzle bonus form, the coin price schedule,
the knowledge thresholds of coin items, and the session gaps the coin
economy serves.

**The question.** Three inputs, all 2026-11-26.

1. Anthony (project chat, 22:10): each puzzle gives a bonus set by its
   solution quality. The bonuses "can all add together and then multiply
   the coin income", a fixed multiplier over the coin economy, because
   puzzles should have "an outsized effect … the best upgrades possible".
   He also objected that the numbers note 82 left to playtesting "ought
   to [have] an objective answer".
2. Anthony (22:20): when a new building is bought in a well-built town,
   "I should be able to immediately buy several of its upgrades". So the
   upgrade penalty "appl[ies] more to buildings that are already
   upgraded", and it is "outpaced somewhat by … an implicit discount … for
   new buildings". And "around the time that the player finishes
   mastering all of the skills and has decent scores on all of the
   problems, then it shouldn't take that long to finish buying all of the
   upgrades … exactly at the point that you're finished with all of the
   content", so there is no "busy work to do when the game is essentially
   over".
3. The game's first coin build (`game/README.md` choice 14, ff5e812)
   filled three gaps by choice: one town-wide workshop ladder, a free
   first opening, and lessons never changing coin prices. Game review 15
   found two failures in it. In one, open goals have no investment beside
   them (a dead zone). In the other, openings lengthen the wait.

**Inputs.** Note 76 (D1–D5; Props. 5–9; §3 the index L; §4); note 82
(§1 property I, Props. 1–5, R3, §5a); note 84 (Prop. 1, the investment
ceiling); note 11 §1.1 (the environment class and its calibration), §1.4
(blocking and abundance) and §2 Prop. 1; Anthony's 2026-11-24 15:59
statement of the balance target (`docs/vision/anthony-in-his-own-words.md`,
"Meaningful choices, no artificial waiting"); `docs/reviews/tools/game-review-15.md`.

## 1. Puzzle bonuses: added, then multiplying income

Let X = Σ_i x_i be the town's base production (bought production times
memory, note 76 Prop. 7). Let F = 1 + Σ_p B_p be the puzzle multiplier,
Anthony's form: each puzzle's bonus B_p, added, multiplies all coin
income. Income is then Y = X · F.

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

**Proposition 3 (sum, not product).** Two forms meet note 76 Prop. 8. The
measure is the effect on the wait, against the best single coin purchase
available. In a town of n buildings, a level on building i raises income
by the factor 1 + (k − 1)·s_i, where s_i is i's share of base production
(§2). Under the sum, a puzzle at bonus B̄ beats it while
B̄/(1 + Σ) > (k − 1)·s_i.

- *Product* (F = Π_p φ_p). Each puzzle's effect on every wait is
  independent of the others. But at the same knowledge, the income of a
  player whose puzzles are at the curated best is the non-puzzler's
  income times Π_p φ_p(g_best), which grows exponentially in the number
  of open puzzles P. Review 1 (NN1) shows that this spread pushes any
  knowledge threshold set for the non-puzzler far behind a strong
  puzzler, who then buys the town out early. So the product is rejected.
- *Sum.* The spread is 1 + Σ_p B_p, linear in P. A puzzle stays the best
  upgrade against a level while B̄_p > (k − 1)·s_max·(1 + Σ). With
  s_max ≈ 1/n, that holds while the town is wider than (k − 1) times the
  puzzle bonuses earned. Puzzles open only when the units their moves use
  are learned, and they are far fewer than skills (note 76 §4 item 5). ∎

**The scale (rule B).** "The best upgrade" fixes B̄_p, the bonus at the
curated best (g = g_best), from below. On the reference path of §2, at
every time t while p is open:

  B̄_p ≥ (k − 1)·s_max(t)·(1 + Σ_{q open at t} B̄_q),

with s_max(t) the largest single building's share of base production.
Rule B takes the least vector B̄ that meets all of these. It exists iff
(k − 1)·s_max(t)·P(t) < 1 at every t. That holds whenever fewer puzzles
are open than buildings divided by (k − 1). The construction refuses
content where it fails. A larger B̄ would only widen the spread, which §2
must then absorb, so the least is taken. B̄_p is computed from the
reference path and the curated g_best, never typed (rule 12).

**The bonus at any score (R3 kept).** R3's premise, "each halving of the
gap pays the same", applies to B_p, with its constant now fixed by B̄_p:

  B_p(g) = B̄_p · log((1 + ε)/(g + ε)) / log((1 + ε)/(g_best + ε)),
  0 < ε ≤ g_best where g_best > 0.

So B_p(1) = 0 at the reference point and B_p(g_best) = B̄_p. B_p is strict
for every new non-dominated solution and bounded at the ideal point by
B̄_p · log((1 + ε)/ε)/log((1 + ε)/(g_best + ε)), which is 1.41·B̄_p at
ε = g_best = 0.1. Beating the curation pays, and the spread stays
bounded. Note 76 Prop. 8 condition 5 (learning raises its return) holds
through X, which every review of an opened building raises. The puzzle's
own m̄ is dropped, so no puzzle is tied to particular topics (note 76
Prop. 5).

## 2. Per-building lines, and the schedule the balance objective fixes

**The line (Anthony, 22:20).** Each building i has its own line of
levels ℓ_i = 0, 1, …, ℓ_max. Level 1 opens the building's workshop. Each
level is a visible improvement to that building, its flourish for that
level (note 76 Prop. 9's equal room). It also multiplies the building's
base production by k: x_i = u · k^(ℓ_i − 1) · m_i. Level ℓ costs p(ℓ)
coins, the same for every building, and needs the town's knowledge
L ≥ τ(ℓ). There is no town-wide index: a price depends on the level
bought and nothing else. This replaces note 82 R1 and the game's
town-wide workshop. Monuments remain the only coin goals that are not
also investments.

**Proposition 4 (penalty and discount, with the building's share).**
A level on building i multiplies its output by k, and so multiplies town
income by 1 + (k − 1)·s_i, not by k. The wait for i's next level then
changes by the factor (p(ℓ + 1)/p(ℓ))/(1 + (k − 1)·s_i). So i's own line
saturates as soon as the price ratio exceeds 1 + (k − 1)·s_i, which is
close to 1 in a town of many buildings. That is Anthony's penalty on
upgraded buildings, and it bites hard. The discount is unchanged: a new
building's levels 1…j cost about p(j)·g/(g − 1) in all, with g the price
ratio, and each early level costs a vanishing share of a grown town's
income. So a new building can be bought up most of the way at once, but
not all the way. ∎

**The objective.** On 2026-11-24 Anthony stated the balance target:
"ride that edge of forcing players to have to make meaningful choices …
so that they're not waiting artificially while at the same time they
don't have so much money to spend that it's meaningless. This seems like
an optimization problem that should have an objectively correct answer".
For coins, which accrue in real time, at a return after a gap δ:

- **O1 (no artificial waiting).** Some open coin item is affordable.
- **O2 (money that matters).** Not every open coin item is affordable.
  If every one is, the player is at a ceiling and has no choice.
- **O3 (alignment, 22:20).** When the content is complete, no levels
  remain to be bought beyond a short tail. No player meets a stretch
  before then that learning cannot reopen.

The gaps are note 11 §1.1's calibration: δ₋ = 1 day (the scheduler
releases work daily) and δ₊ = 7 days (a week away). Returns more often
than daily are served by puzzles (Prop. 2) and by new buildings' cheap
levels.

**How O1 and O2 relate to note 11 (review 1, OO1).** Note 11 §1.4 states
blocking and abundance as long-run fractions over a class of players.
Its §2 Prop. 1 shows that requiring zero of both, robustly across a
spread of players, forces steep price growth. This note asks for zero of
both, pointwise, for one player only: the reference player below. For
every other class member it asks only O1, and it shows below that O1
holds for them. Members richer than the reference at the same content
have abundance on returns longer than δ₊ divided by their income ratio.
In note 11's terms that is the long-run abundance fraction, and here it
is the investment ceiling: D3 doing its work, and note 82 Prop. 5's
trade-off, which no design removes. That is how Rule S escapes note 11
Prop. 1. It does not ask for robust non-abundance, and it says what that
costs.

O2 is also weaker than note 11's test ("the slots and one more"), because
coin purchases fill no slots. The coin analogue of money left over beyond
every slot is money left over beyond everything for sale, which is the
ceiling.

**The reference player (review 1, OO3).** The reference is the class
member who has earned the fewest coins by the time each building is
built. Coins accrue with time and production grows with buildings, so
this is the fastest-paced member, without puzzles (F = 1), following the
planner. On its path the amplifier is Ψ = m̄. Every quantity below with
"ref" is on that path, from the planner simulator's runs of note 11's
class, and none is typed (rule 12). The construction checks, as a
reproduction, that every other class member has at least the reference's
income and cumulative coins at the same content. It refuses otherwise.

**Rule S (the schedule).** Let t_ℓ be the time the reference town's
frontier reaches level ℓ, Y_ref(t) its coin income, and t_c the time its
content is complete. Then

  p(ℓ) = δ₋ · Y_ref(t_ℓ),  τ(ℓ) = L_ref(t_ℓ − δ₊) (0 when t_ℓ < δ₊),  ℓ_max = the frontier at t_c.

Each level costs one day of the reference town's income at the time it is
due: O1 at its edge, as "ride that edge" asks. Its gate opens a week of
reference time earlier: O2 at its edge.

**Proposition 5 (what Rule S guarantees).**

- *O1, every class member.* On the reference path a frontier level costs
  δ₋ of income, so one is affordable at every daily return. A round, one
  level on each of n buildings, takes n·δ₋. New buildings' early levels,
  priced at earlier and smaller incomes, add purchases between. Every
  other member has at least the reference's income at the same content,
  so the same holds for them.
- *O2, the reference.* Gates run δ₊ ahead of its frontier, so it has a
  week of purchases open at every return. A member whose income at the
  same knowledge is ρ_c times the reference's has a week of purchases
  open only for returns up to δ₊/ρ_c. Beyond that it is at the investment
  ceiling, and learning reopens it. ρ_c is measured on the class, not
  assumed, and the puzzle spread 1 + Σ B̄_p of §1 is its puzzle part.
- *O3 (review 1, NN2).* The reference buys ℓ_max at t_c, by the
  definition of ℓ_max, and so has nothing left when the content is
  complete. A richer member's existing lines can reach ℓ_max earlier. But
  until the content is complete, each lesson builds a new building whose
  whole line is open, and its levels are cheap because they were priced
  at earlier incomes. So a richer member is at an investment ceiling only
  between lessons, which a lesson reopens. At completion it has at most
  the newest buildings' catch-up left, which is cheap. Nobody has busy
  work after the content ends, and nobody meets a stretch before it that
  a lesson cannot reopen.
- *Penalty and discount.* p(ℓ + 1)/p(ℓ) = Y_ref(t_{ℓ+1})/Y_ref(t_ℓ),
  which is k times the growth of n·m̄ between the two levels. The penalty
  exceeds a level's own factor by exactly the town's growth over the
  interval, and that growth is the discount new buildings enjoy. The
  earlier version said the two "cancel at completion". That is dropped:
  no level is priced after t_c, so no price shows it (review 1, NN2). ∎

**What the schedule implies.** A frontier round takes n·δ₋, so the
frontier climbs at dℓ/dt = 1/(n δ₋). With n ≈ λt during acquisition (λ
lessons a day), ℓ_max ≈ ln(t_c/t₁)/(λ δ₋). That is about a dozen at note
11's calibration (λ = 0.5 a day, a course of about 400 days), not
hundreds. A dozen visible improvements per building is enough content.

**Proposition 6 (the dead zone of game review 15 is the investment
ceiling, and Rule S keeps it to the reference's week).** Note 84 Prop. 1
shows that under D3, whatever the gating, a wait-minimising player
reaches a state where every open investment is bought and a goal remains
far off. No gating removes that state: it is D3 doing its job. What can
be removed is the goal that is not an investment. Under the line above,
every level is both the building's flourish and an investment, so an
open flourish always has an investment beside it: itself. Only monuments
remain pure goals. A player saving for a monument with every open level
bought is at the investment ceiling. Learning reopens it, and any open
puzzle below its ideal point pays meanwhile (Prop. 2). The reference
reaches it only after a week without learning. A richer member reaches
it sooner, by Prop. 5. The first build gated one workshop level per step
against a flourish on every building, which put every player there after
every step (review 15, finding 1). ∎

**Property I, restated.** In every reachable state, one of:

1. Below the investment ceiling: the cheapest open goal is a level,
   which is also an investment, and for every class member it is
   affordable now or by the next daily return (Prop. 5, O1). Every
   purchase the player makes builds up.
2. At the investment ceiling (every open level bought) or at the ceiling
   (every open item bought): learning reopens it (D3), and every open
   puzzle below its ideal point pays (Prop. 2).

Toward a monument, a level on building i of share s shortens the wait iff
p < (k − 1)·s·(G − M). For a frontier level on the reference path that
means (G − M)/Y > n·δ₋/(k − 1). So investing pays toward a monument still
more than that many days away, and saving is the play inside it. That is
note 82's case (c), now stated in days. Note 82's θ, η and R2 are replaced
by this form, which is Anthony's actual requirement ("always some
incentive"). θ was a strengthening that per-building lines of small share
cannot meet, and no objective asked for it.

**What k does (review 1, NN3).** k is the production factor of one level.
O1, O2 and O3 hold for every k > 1, because Rule S prices levels in
income. But k is not only presentation. It sets:

- rule B's puzzle scale B̄_p, roughly in proportion to k − 1, and with it
  the puzzle spread 1 + Σ B̄_p, so how often a strong puzzler is at the
  investment ceiling (Prop. 5);
- the monument threshold n·δ₋/(k − 1);
- rule B's existence condition, (k − 1)·s_max·P < 1, which bounds k from
  above by about 1 + min over t of n(t)/P(t) on the reference path;
- the size of the numbers, about k^(ℓ_max) per building.

A larger k makes each level and each puzzle pay more, and makes investing
toward monuments pay over shorter horizons. It also makes a strong
puzzler richer than the reference, and so more often at a ceiling. No
stated objective weighs a level's reward against a strong puzzler's time
at a ceiling. This is note 82 Prop. 5's trade-off in its one remaining
place. k = 2 is recorded as a stopgap, labelled as such, within the bound
above. A research ask cannot be built for it: its A2 would stop for want
of a sourced weight. Everything else in this note is computed.

## 3. The game builder's three choices

- **One town-wide workshop ladder.** Note 82 Prop. 4 supported it: a
  global line meets R2 exactly. Anthony's per-building lines replace it,
  and the form of I above does not need global lines. Superseded
  by §2.
- **A free first opening.** Derived. With nothing opened, X = 0, so every
  positive price is an infinite wait, and only a zero price or a grant
  leaves that state. Under Rule S the price of level 1 is δ₋ · Y(t₁), and
  Y(t₁) = 0, since the reference frontier is at level 1 when the town has
  no income yet. So every opening is free by the rule itself: a building
  produces from the tap that opens it, which keeps note 76 Prop. 7's
  "no upgrades, no production" with a zero price. The first build's index had a further defect, which
  the new schedule removes: with nothing opened, Î = 0 made every unlocked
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

- **D1.** Nothing in §§1–2 touches inspiration, the planner, memory or
  the tasks.
- **D2.** Prices depend only on levels, puzzle bonuses only on the best
  result, and nothing is timed. Learning first never loses a side
  opportunity. Through new buildings' cheap levels it now gains one,
  since a lesson opens the next building's line.
- **D3.** Every level has its gate τ(ℓ) on L, and monuments keep theirs.
  Puzzles open by the units their moves use. Levels whose gate is 0 (due
  in the reference's first week) are finitely many on each building, and
  buildings come only from lessons, which is note 76 Prop. 9's
  foundations ceiling. Side progress below any L is finite.
- **D4 and D5.** L and its properties are unchanged (note 76 §3). One
  weakening must be stated. Gates are set on the reference, the
  fastest-paced member, so a slower member has more knowledge at the same
  content. Late in the course its gates can all pass before its content
  is complete. From then on its coin ceiling is the buildings that
  lessons add: note 76 Prop. 9's foundations ceiling, which on its own
  fails D4 because reviews reopen nothing there. Reviews still pay on the
  coin side through the amplifier m_i (note 76 Prop. 7), which an overdue
  review sags. How much of a slower member's course this covers is a
  simulator measurement over the class.
- **Topic ties (note 76 Prop. 5).** Every building has the same line and
  prices, so the new-building discount adds the same side value to every
  offered lesson and sways no choice among them. Dropping the puzzle's
  own m̄ (§1) removes the last per-topic tie in the bonus.
- **Compounding (note 76 Prop. 6).** Levels produce, so compounding is
  present. Its distortion lives only where a ceiling binds. Its size
  stays the simulator measurement note 76 §5 names.
- **Production ordering on a short day (note 76 §5).** This is smaller
  than under the town-wide ladder. Buildings sit near one frontier and
  new ones catch up at once, so their production differs mainly by
  memory.

## 5. What this cannot enforce

- The class is note 11's calibration. A player outside it, or a
  neglected player whose amplifier has sagged below the reference's, is
  outside O1's guarantee and can wait longer than a day for a level. A
  review restores the amplifier without changing any price.
- Rule S and rule B need the planner simulator to run the class, with
  puzzle skill from none to the curated best. Until then the game's
  values are stand-ins, labelled as such, not tuned.
- That players value flourishes and monuments (note 82 §6) is a premise
  of any sink.
- The one value with no derivation is k (§2), recorded as a stopgap with
  the trade it sets. The draft `docs/ask-drafts/coin-incentive-strength.json`
  is withdrawn: its question (β and the threshold spacing) is answered by
  Rule S, and the trade left in k has no sourced objective for an ask.
