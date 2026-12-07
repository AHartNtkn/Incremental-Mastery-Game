# 160. Daily harvests and skill prices

**Status:** settled (Claude, 2026-12-07). Governs: `game/src/core/economy.ts`
(`skillEconomy`, `harvestRate`, the purse). Replaces the calibration of the
2026-12-02 decision "Skill prices grow by one multiplier", which was solved
for income paid per minute studied (the 121 answer's ripening ledger).

**Governing text** (design.md): A3 "Where inspiration comes from", "Reviews
grow income", "How big a harvest is"; A4 "Buying skills"; the economy
philosophy's "Performance pays", "Waiting is never the best strategy",
"Everything pays, and it all lands together", "Play time doesn't matter",
"Prices work at any size", "The start", "The scale", "Numbers are computed";
the mastery philosophy's "A failed lesson earns no inspiration".

## 1. The quantities

- N skills, each a building. n_b: buildings built (lessons passed). n: skills
  bought (paid for).
- A built building j has a review interval I_j: the whole days from its
  skill's last rating to its next due date, FSRS-6's scheduled interval at
  the desired retention (`nextInterval`), so I_j ≥ 1.
- A building's harvest fills over one day at its rate h_j per day, then waits
  until collected (A3).
- The skill bought after n purchases costs π_n; the first is free (n = 0).
  "Each purchase makes every later purchase more expensive by the same
  factor": π_n = P₁ r^n for n ≥ 1.

**Reading of "days until its skill's next review".** The interval I_j, not
the days left until the due date. The days left fall to 0 as a review comes
due and stay there while it is late, so a building would pay nothing until
its review is done. A3 says "You never have to do a review to collect a
harvest", and "Reviews grow income" says the rate depends on how well the
skill is known, which the interval measures and the time left does not. The
interval also changes only at a review, so a harvest's size is known when its
bar starts ("The player can always predict what happens next").

## 2. The form of a building's rate

A3 fixes h_j ∝ ln(1 + I_j). The factor in front can depend on the town but
not on j's own memory. Three forms are possible:

1. **A weight per building**, w_j fixed when j is built. To span 1 to 10⁹
   ("The scale") the weights must grow with build order, so the newest
   building outweighs the first by w_n/w_1, which is about 10⁹ at the end. A
   review of an early skill would then raise income by a negligible amount,
   so income would stop rewarding reviews of most skills. That contradicts
   "Reviews grow income" ("each good review raises that rate") and "Nothing
   in the game rewards a choice that is worse for learning". Rejected.
2. **A town factor divided among buildings**, h_j = g(n_b)·ln(1 + I_j)/n_b.
   Buying a skill multiplies the factor of every building by
   g(n_b + 1)·n_b/(g(n_b)(n_b + 1)). When the town's buildings are well known
   (large I), the new building's ln 2 does not make up for it. With two
   buildings, the first at I = 3, the day's income falls from g(1)·ln 4 to
   g(2)·(ln 4 + ln 2)/2, a drop unless g(2) > 1.33·g(1). That breaks
   "Every skill ... adds to income" for any g that grows less steeply.
   Rejected.
3. **A town factor shared by all buildings**, h_j = s·q^(n_b)·ln(1 + I_j).
   Every building's harvest is weighted equally, so a good review of any
   skill pays the same. A new building adds its own harvest and multiplies
   every other one by q, so each skill adds the same factor to income
   ("every new skill still adds a noticeable amount", all the way to the
   end). Any non-geometric g would give some skills a smaller share.

The form is 3. The factor counts buildings built, not skills bought: a
failed lesson builds nothing and "earns no inspiration", so it must not raise
the factor.

## 3. The scale fixes s and q

"The first lesson earns 1": a town of one building at the interval a taught
lesson leaves, I₀ = nextInterval(S₀) (= 1 day), harvests 1:

    s·q·ln(1 + I₀) = 1.

"One day's harvest once every skill is mastered" is the end point E (10⁹ for
grade 4): every building just mastered, at I_M = nextInterval(S_M) (= 3 days),
S_M the stability of the first Good review after a taught lesson (decision
2026-12-07 "When a skill is learned and mastered"):

    s·q^N·N·ln(1 + I_M) = E,   so   q^(N−1) = E·ln(1 + I₀) / (N·ln(1 + I_M)).

## 4. A4 fixes r and P₁

**The worst player A4 covers.** "A player who keeps up with reviews" does
every review, but may fail them. Every interval is at least a day, so at n_b
buildings the day's harvest is at least

    Y_min(n_b) = s·q^(n_b)·n_b·ln(1 + I₀) = q^(n_b − 1)·n_b,

reached when every building is at a one-day interval (new, or just failed).
For a player with no lesson left to retake, n_b = n.

**The guarantee.** "Can afford a new skill soon after one becomes available":
harvests come daily, so soon means by the next day's harvest. With nothing
saved, a day's harvest buys the next skill when ρ_n = Y_min(n)/π_n ≥ 1.

**Where it is needed.** "The start" gives a fund that buys every skill open
before the first harvest (§5). Let R be their number, counting the free
first. A player at n < R still holds the price of every such skill not yet
bought, at least π_n, so the guarantee is needed for n ≥ R. The last purchase
is at n = N − 1.

**As closely as possible.** A4 asks for affordability "as closely as
possible", and its next sentence ("Skills cost inspiration, so when several
are on offer you choose which to build first") needs the price to be felt.
So the harvest should buy the next skill and not much more: make
max ρ_n over R ≤ n ≤ N − 1 as small as possible subject to min ρ_n ≥ 1.

**Solution.** ρ_n = n·q^(n−1)/(P₁·r^n). Write a = ln(r/q). ln ρ_n is
ln n − a·n plus a constant, concave in n, so its minimum over [R, N − 1] is
at an end, and the spread max/min is smallest when the two ends are equal:

    (q/r)^(N−1−R) = R/(N − 1),   that is   a = ln((N − 1)/R)/(N − 1 − R).

Then ρ_R = 1 fixes P₁ = R·q^(R−1)/r^R. ln ρ_n is largest at n* = 1/a,
which lies between R and N − 1, and there

    ρ_max = (n*/R)·e^(a·R − 1),

which is close to 1 when (N − 1)/R is moderate. If R ≥ N − 1 the range has
at most one stage; then r = q and ρ_(N−1) = 1.

## 5. The start fixes the fund

"The player starts with enough inspiration to keep buying skills until their
first harvests come in." A building's first harvest is ripe one day after its
lesson, so the fund has to cover every skill a player can buy before that.
On the taught path a skill opens only when its prerequisites are mastered,
which takes a review on a later day, so the skills open before any harvest
are the closure, from nothing learned, of the skills with no prerequisites
whose problems' own prerequisites (`opens`) are met by skills learned so far.
Their number is R, and the fund buys all of them after the free first:

    X = Σ_{n=1}^{R−1} π_n = P₁·r·(r^(R−1) − 1)/(r − 1).

How long the player plays that day does not matter ("Play time doesn't
matter"): the fund covers the player who takes every one of them.

**Not covered.** A player who skips a lesson's teaching and rates Good masters
the skill on the spot (the mastery philosophy), so skills built on it open the
same day. The fund does not cover such a chain; that player waits at most
until the first harvest, under a day, after which A4's guarantee holds.

## 6. What it gives

| Subject | N | R | q | r | second price | last price | fund | largest ρ |
|---|---|---|---|---|---|---|---|---|
| grade 4 | 285 | 96 | 1.0519 | 1.0580 | 55.5 | 4.7 × 10⁸ | 2.0 × 10⁵ | 1.16 |

`skillEconomy` computes these when the course loads; the figures are from
`content/grade4/dag.json` at this note's commit.

What this does to play:

- The worst-off player who keeps up can afford one new skill from each day's
  harvest at every stage after the start, and at most 1.16 times that price.
  A player whose skills are better known gets more: a building at a month
  pays ln 32/ln 2 = 5 times one at a day.
- Grade 4 opens 96 skills on the first day, so the fund is large (about 2 ×
  10⁵) and the first harvests (1 for the first building) are small beside it.
  A player taking a few lessons a day lives off the fund until about the 96th
  purchase. That is what "The start" asks for with this course's shape.
- The last skills cost about half a day's end-point harvest.

## 7. Limits

- The guarantee is for a day's full harvest after purchases. A purchase made
  partway through a building's filling day raises its rate only for the rest
  of that day, so that harvest can fall short of the new price by up to a
  factor q·r; the next harvest makes it up.
- A player with a failed lesson to retake has bought one more skill than they
  have built, so their ρ is lower by about q·r·n/(n + 1) until they pass it.
