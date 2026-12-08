# 85. Puzzle bonuses as one multiplier, and the coin numbers from the balance objective

**Now:** Superseded by note 161 (2026-12-08 index correction): every number here was computed on the reference player, which is removed. Only §1's form of B_p(g) is still used (`game/src/core/puzzles.ts`). The status below is the note's history.

**Status:** resolution (Claude, 2026-11-26). Reviews 1–4 failed and review 5
passed (`docs/reviews/theory/85-coin-parameters-review-1.md` to
`…-review-5.md`); every finding is applied. Adopted in the decisions log (removed 2026-12-08; see git history)
("Coin levels per building, priced on the reference path, and puzzle
bonuses summed"). It supersedes note 82's R1 (the
town-wide price index), R2 and θ, R4, and the "playtest parameters" of
§4, and note 84's I′, R5 and R6, which refine the town-wide design this
note replaces. Note 84's Prop. 1 stands and is used in §2. Note 82's
Props. 1–5, R3's gap scale and §5a stand. R3's scale constant is now
derived (§1). Governs: the puzzle bonus form, the coin price schedule,
the knowledge thresholds of coin items, and the session gaps the coin
economy serves.

> **Amended** by [note 88](88-puzzle-budget-and-monument-sizes.md) (2026-11-26): the budget F_max = κ and the equal-step split (§1) are replaced by Rule B′, the least budget that keeps every puzzle the best upgrade at a given k; k* (§2) no longer fixes k; k and the monument sizes D_j are open research there, not chosen inputs. Every number in this note (κ ≈ 3.3, r ≈ 6%, k* ≈ 1.4, ℓ_max ≈ 5–10) illustrates what a computation outputs. None is an input.

**The question.** Three inputs, all 2026-11-26.

1. The project lead (project chat, 22:10): each puzzle gives a bonus set by its
   solution quality. The bonuses "can all add together and then multiply
   the coin income", a fixed multiplier over the coin economy, because
   puzzles should have "an outsized effect … the best upgrades possible".
   He also objected that the numbers note 82 left to playtesting "ought
   to [have] an objective answer".
2. The project lead (22:20): when a new building is bought in a well-built town,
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
(blocking and abundance) and §2 Prop. 1; the project lead's 2026-11-24 15:59
statement of the balance target (the project lead's words (file removed 2026-12-07; see git history),
"Meaningful choices, no artificial waiting"); `docs/reviews/tools/game-review-15.md`.

## 1. Puzzle bonuses: added, then multiplying income

Let X = Σ_i x_i be the town's base production (bought production times
memory, note 76 Prop. 7). Let F = 1 + Σ_p B_p be the puzzle multiplier,
the project lead's form: each puzzle's bonus B_p, added, multiplies all coin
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
- *Sum.* The spread is 1 + Σ_p B_p, linear in P. Raising puzzle p from
  nothing to B̄_p, with the others where they are, beats a level iff
  B̄_p/(1 + Σ_{q≠p} B_q) > (k − 1)·s_i. Its own bonus is not in the sum
  (review 2, QQ1). ∎

**The budget (a choice; review 3, RR2).** The gates no longer depend on
the puzzle scale, so nothing in Rule S limits it. The project lead asked for an
"outsized" effect. The budget is

  F_max = 1 + Σ_p B̄_p = κ ≈ 3.3,

note 11's pace spread (κ = λ₊/λ₋ = 1/0.3). With it, a strong puzzler at
the fastest pace earns per lesson what the slowest non-puzzler earns. It
is a choice, not a derivation. Review 2's argument that it leaves the
class's sup abundance unmoved fails, because the class contains the
slowest member with every puzzle at the curated best, at about κ² per
lesson. Its cost, from review 3's toy model: that member has nothing to
buy on about 69% of its daily returns, against 53% without puzzles. The
cost saturates, because items run out, not money (§2). No stated aim
fixes the stopping point more finely than "outsized".

**The split (rule B).** Each puzzle gets an equal share of the budget,
measured as the fraction by which it raises income when it opens. In the
order puzzles open on the reference path,

  B̄_p = r · (1 + Σ_{q opened before p} B̄_q),  r = κ^(1/P_total) − 1,

so the full set at the curated best multiplies income by (1 + r)^(P_total)
= κ. This is R3's premise, "each halving pays the same", carried from the
gaps within a puzzle to the puzzles in the set: every puzzle is worth the
same relative step, and late puzzles do not fade. With twenty puzzles,
r ≈ 6%. A late puzzle at the curated best then raises income by about 6%,
for the rest of the course. A level on one of 200 buildings raises it by
about (k − 1)/200. So the puzzle is worth tens of levels (review 2's
common-sense look). Puzzles that open together share one step equally.
B̄_p is computed from the reference path's opening order, κ and the
puzzle count, never typed (rule 12).

**The bonus at any score (R3 kept).** R3's premise, "each halving of the
gap pays the same", applies to B_p, with its constant now fixed by B̄_p:

  B_p(g) = B̄_p · log((1 + ε)/(g + ε)) / log((1 + ε)/(g_best + ε)),
  0 < ε ≤ g_best where g_best > 0.

So B_p(1) = 0 at the reference point and B_p(g_best) = B̄_p. B_p is strict
for every new non-dominated solution and bounded at the ideal point by
B̄_p · log((1 + ε)/ε)/log((1 + ε)/(g_best + ε)), which is 1.41·B̄_p at
ε = g_best = 0.1. Beating the curation pays, and the spread stays
bounded, at most 1 + 1.41·(κ − 1) at every ideal point. Note 76 Prop. 8 condition 5 (learning raises its return) holds
through X, which every review of an opened building raises. The puzzle's
own m̄ is dropped, so no puzzle is tied to particular topics (note 76
Prop. 5).

## 2. Per-building lines, and the schedule the balance objective fixes

**The line (the project lead, 22:20).** Each building i has its own line of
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
close to 1 in a town of many buildings. That is the project lead's penalty on
upgraded buildings, and it bites hard. The discount is unchanged: a new
building's levels 1…j cost about p(j)·g/(g − 1) in all, with g the price
ratio, and each early level costs a vanishing share of a grown town's
income. So a new building can be bought up most of the way at once, but
not all the way. ∎

**The objective.** On 2026-11-24 the project lead stated the balance target:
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

**How O1 and O2 relate to note 11.** Note 11 §1.4 states blocking and
abundance as long-run fractions over a class of players. Here levels meet
O1 and O2 for the reference player below. For richer members O2 can fail
at a full ceiling, which learning reopens (Prop. 8). O2 is weaker than note 11's test ("the slots and one
more"), because coin purchases fill no slots: the coin analogue of money
left over beyond every slot is money left over beyond everything for
sale.

**Proposition 7 (level ceilings are forced for slower members; review 3,
RR1).** L at the same content differs across the class by about κ,
because L counts node-days. So any schedule of level gates on L either
over-opens for the slowest member or blocks the fastest, and D4 rules
out gating on content alone (note 76 §3). The alternatives cost more:

- Gates on a slower member's L block the fastest member, which breaks O1
  for the player with the least coins.
- Lines past ℓ_max leave levels to buy after the content ends, which
  breaks O3.

So with gates on the fastest member's L, slower members reach a level
ceiling, every open level bought, on many returns. This is not money
running short. Note 11 Prop. 1 is about money, and is not the cause. ∎

**The reference player.** The reference is the class
member who has earned the fewest coins by the time each building is
built. Coins accrue with time and production grows with buildings, so
this is the fastest-paced member, without puzzles (F = 1), following the
planner. On its path the amplifier is Ψ = m̄. Every quantity below with
"ref" is on that path, from the planner simulator's runs of note 11's
class, and none is typed (rule 12). Note 11 §2 warns that when income
grows with memory, a faster learner by ability can earn more at the same
content than a slower one, so no single member need be lowest
everywhere (review 2, QQ3). The construction therefore takes the
pointwise lower envelope: at each content state, the least income and
the least cumulative coins over the class. That envelope is the reference
path, a synthetic member who is at or below every real one by
construction, so nothing is refused. Its L is the class minimum of L at
each content state, which is the fastest member's, and its time is the
fastest member's (review 3, SS3).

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
  so below the level ceiling the same holds for them. At the level
  ceiling, see Property I.
- *O2, the reference.* Gates run δ₊ ahead of its frontier, so it has a
  week of purchases open at every return.
- *Level ceilings for everyone else (Prop. 7).* A member richer than the
  reference at the same content reaches the level ceiling more often. The
  slowest member is the largest case. Its gates pass the reference's
  ℓ_max from about 1/√κ of the content onward, the last ~45% of its course
  at κ = 3.3. Reviews 2 and 3 played Rule S's prices and gates in a toy
  model (reference at λ = 1, no reviews or monuments) and counted each
  daily return:

  | Member λ | A purchase | Gate ceiling | Everything bought | Coin wait |
  |---|---|---|---|---|
  | 1.0 (reference) | 100% | 0 | 0 | 0 |
  | 0.5 | 76% | 7% | 15% | 2% |
  | 0.3 (slowest) | 45% | 14% | 39% | 2% |
  | 0.3, every puzzle at the curated best | 30% | 23% | 46% | 0 |

  So no level is buyable on about 53% of the slowest member's daily
  returns, and on 69% for that member as a strong puzzler. O1, read on
  levels, fails on those returns. An open monument covers some of them
  (Rule M). The rest are full ceilings, which learning reopens (Prop. 8).
  The toy is an estimate. The simulator run that Rule S needs
  measures the shares member by member.
- *O3 (review 1, NN2).* The reference buys ℓ_max at t_c, by the
  definition of ℓ_max, and every monument by then (Rule M), and so has
  nothing left when the content is complete. A richer member's existing lines reach ℓ_max earlier. Until
  the content is complete, each lesson builds a new building whose whole
  line is open, with levels that are cheap because they were priced at
  earlier incomes. So a lesson always reopens the coin side, and for the
  slowest member that is often the only thing that does (above). At
  completion every member has at most the newest buildings' catch-up
  left, which is cheap. Nobody has busy work after the content ends.
- *Penalty and discount.* p(ℓ + 1)/p(ℓ) = Y_ref(t_{ℓ+1})/Y_ref(t_ℓ),
  which is k times the growth of n·m̄ between the two levels. The penalty
  exceeds a level's own factor by exactly the town's growth over the
  interval, and that growth is the discount new buildings enjoy. The
  earlier version said the two "cancel at completion". That is dropped:
  no level is priced after t_c, so no price shows it (review 1, NN2). ∎

**What the schedule implies.** A frontier round takes n·δ₋, so the
frontier climbs at dℓ/dt = 1/(n δ₋). With n ≈ λt during acquisition (λ
lessons a day), ℓ_max ≈ ln(t_c/t₁)/(λ δ₋). For the reference, the
fastest member (λ₊ = 1 a day over about 200 days), that gives about 5,
and review 2's toy, with its discrete early rounds, gives 10. So about 5
to 10 visible improvements per building, not hundreds (review 2, QQ2).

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
2. At the level ceiling (every open level bought), one of three cases
   (review 5, UU2):
   - a monument is open and unbought, so saving and every puzzle
     improvement shorten a real wait no longer than its size (Rule M,
     Prop. 2);
   - a gate ceiling: a level above the member's current gates exists
     below ℓ_max, and the next gate on L opens it. Lessons and reviews
     both move L (D3, D4);
   - everything bought: every level up to ℓ_max on every building, and
     every open monument. Only a lesson ends it, through the building it
     adds or a monument whose units it completes. Reviews reopen nothing
     here (§4, D4).
   The last two happen only to members richer than the reference.
   Puzzle improvements meanwhile raise the rate toward what opens next.

**Rule M (monuments are priced on the reference path; review 4, TT1–TT2).**
Monuments keep note 76's gates: one opens when the units its puzzles use
are learned (note 76 §4 item 6), not on L. Its size D_j, in days of the
reference's income when it opens at t_j, is a chosen input, like a
puzzle (rule 12). Its price G_j = D_j · Y_ref(t_j) is computed. The
reference path saves its income for each open monument, in the order
they open, until it is bought, and buys levels otherwise. Rule
S's t_ℓ and ℓ_max are computed on that path with the monuments bought,
so levels and monuments share the reference's income. The construction
refuses a monument whose purchase on the reference path falls after t_c.
Then:

- *O3, one standard for levels and monuments.* The reference has bought
  every level and every monument by t_c. Every other member has at least
  its cumulative coins at the same content (the lower envelope), faces
  the same prices, and has every gate open no later (more L, same
  units). So every member can have bought everything by its own
  completion, and no member has a post-content tail. Lines past ℓ_max
  are rejected by the same standard (Prop. 7).
- *Monument puzzles count in rule B's P_total.* Their place in the
  opening order is the reference's purchase time. Each member reaches
  one between its unit opening and its purchase. For the reference that
  is D_j days plus any queue of earlier monuments, and less for richer
  members.
  The simulator reports each member's delay beside Prop. 5's table.
- *Distance.* An open monument is at most D_j days of reference income
  away, and less for richer members. Late in the course, coin build-up is
  puzzles and saving toward monuments (review 3, SS2).

**Proposition 8 (a goal at every ceiling and no post-content tail cannot
both hold; review 4, TT1).** Prices are the same for every member (D2,
Prop. 1). With no tail, the reference, the member with the fewest coins
at each content, can afford everything by completion. A member richer
by a margin larger than the last items' prices then has everything open
bought before its completion. That covers the slowest strong puzzler,
up to about κ² the reference's income per lesson. Conversely, keeping an
unaffordable item open at every ceiling of the richest member, through
completion, leaves every poorer member a tail of about the difference in
cumulative coins divided by its income. ∎

**The choice: no tail.** Both options fail two objectives: a full
ceiling fails O1 and O2, a tail O1 and O3, so counting does not decide
(review 5, UU1). Note 76 D3 and O3 do. Before completion a ceiling is
the push to learn: the member waits for something learning will reopen,
at a gate ceiling by a lesson or a review, at everything bought by a
lesson. After completion a tail has nothing to learn and nothing to
reopen. That is the project lead's "busy work to do when the game is essentially
over", which O3 names. Review 3's version of Rule M
(monuments priced above the richest member's surplus) is withdrawn. The
cost kept is Prop. 5's "everything bought" column: about 39% of the
slowest member's daily returns in the toy, 46% as a strong puzzler.
Monuments lower that by an amount only the simulator gives.

Toward a monument, a level on building i of share s shortens the wait iff
p < (k − 1)·s·(G − M). For a frontier level on the reference path that
means (G − M)/Y > n·δ₋/(k − 1). So investing pays toward a monument still
more than that many days away, and saving is the play inside it. That is
note 82's case (c), now stated in days. Note 82's θ, η and R2 are replaced
by this form, which is the project lead's actual requirement ("always some
incentive"). θ was a strengthening that per-building lines of small share
cannot meet, and no objective asked for it.

**What k is (review 2, PP2).** k is the production factor of one level.
O1, O2 and O3 hold for every k > 1, because Rule S prices levels in
income. Rule B's budget and split do not depend on k (§1). What k still
sets is:

- whether each puzzle stays the best upgrade. Prop. 3's condition, with
  B̄ now fixed, bounds k from above;
- a level's payback toward a monument. A frontier level pays only toward
  a monument more than n·δ₋/(k − 1) days off, so a larger k makes levels
  better investments. The project lead asked for coin upgrades that reward
  (21:42), and a larger k serves that;
- compounding (note 76 Prop. 6), which grows with how much levels pay
  where a ceiling binds;
- the size of the numbers, about k^(ℓ_max) per building.

Two stated aims push k up: upgrades that reward, and the monument
payback. One stated aim caps it: puzzles are the best upgrades. Prop.
6's residual would push k down, but note 76 §5 gives it no bound, only a
simulator measurement. So k is the largest value at which every puzzle
at the curated best still beats the best single level, at every moment
it is open on the reference path:

  k* = 1 + min over t and p open at t of
       [B̄_p / (1 + Σ_{q ≠ p, open at t} B̄_q)] / s_max(t).

At k*, a puzzle ties the best level at its tightest moment, and beats it
everywhere else. k* is computed from the same reference path, never
typed. It is conditional on rule B's equal-step split. A split giving
the earliest puzzles larger steps would raise it (review 3, SS1). The
binding moment is the earliest opening, when shares are large. If the
first puzzle opens with about ten buildings, the largest holding about
15% of production, then with r ≈ 6% the bound gives k* ≈ 1.4. If the DAG
opens a puzzle in a town of one or two buildings, k* ≈ 1 + r/s_max comes
out near 1.06 to 1.09, and levels barely produce. Where puzzles open is not free: it follows from the units their moves
use (note 76 Prop. 8) and the DAG, which is fixed from content (rule 7).
The free input is rule B's split. Within the budget κ, the construction
can give the earliest puzzles a larger step, which raises k* (review 4,
TT4). Without that change, the construction reports the low k*. Late in the course a frontier level then pays
toward a monument only more than about 2.5·n days off. So, as review 2
put it, late levels are flourishes that also produce, not investments
toward monuments. Property I does not need them to be: below the
investment ceiling the cheapest goal is itself a level.

The one input that could change k* is a bound on note 76 Prop. 6's
compounding residual. None is stated. If one is adopted, it caps k
below k*, and a research ask can then be built around it. Without it,
k* is derived, not a stopgap.

## 3. The game builder's three choices

- **One town-wide workshop ladder.** Note 82 Prop. 4 supported it: a
  global line meets R2 exactly. The project lead's per-building lines replace it,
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
- **D3.** Every level has its gate τ(ℓ) on L. Monuments open by the units
  their puzzles use (note 76 §4 item 6), so there are finitely many below
  any content.
  Puzzles open by the units their moves use. Levels whose gate is 0 (due
  in the reference's first week) are finitely many on each building, and
  buildings come only from lessons, which is note 76 Prop. 9's
  foundations ceiling. Side progress below any L is finite.
- **D4 and D5.** L and its properties are unchanged (note 76 §3). One
  weakening must be stated. Gates are set on the reference, the
  fastest-paced member, so a slower member has more knowledge at the same
  content. For the slowest member its gates pass the reference's ℓ_max
  from about 1/√κ of its content onward, the last ~45% of its course
  (Prop. 5). From then on its coin ceiling is the buildings that lessons
  add: note 76 Prop. 9's foundations ceiling, which on its own fails D4
  because reviews reopen nothing there. Reviews still pay on the coin
  side through the amplifier m_i (note 76 Prop. 7), which an overdue
  review sags. The simulator measures the share for every member.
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
- k* is derived (§2), given that note 76 Prop. 6's compounding residual
  has no stated bound. A bound, if one is adopted, is the input that would
  change it. The draft `docs/ask-drafts/coin-incentive-strength.json` is
  withdrawn: Rule S answers its question (β and the threshold spacing).
- Level ceilings for slower members are forced (Prop. 7). With no
  post-content tail (Prop. 8), a member richer than the reference can
  meet a full ceiling before completion. Learning ends it. Monument sizes
  D_j are chosen inputs, and the simulator measures how much they shorten
  these ceilings.
