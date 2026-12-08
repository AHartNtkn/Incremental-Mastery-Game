# 160. The town's income and skill prices

**Now (2026-12-08):** §4–§5's prices and start, set for the floor player, are replaced by note 166 §4 (design.md A4 "Who prices are set for" and "The start", accepted 12-08), for any course that gives lesson and review minutes. The floor rule here remains only for a course without them. §§1–3 and the cap stand. The status below is the note's history.

**Status:** settled (Claude, 2026-12-07); its readings in §§2, 4 and 5 were put
to the project lead as paragraphs and accepted 12-07 23:44 (design.md A3, A4
"Who prices are set for", "The start"). Governs: `game/src/core/economy.ts`
(`skillEconomy`, `buildingRate`, the town center). Replaces the calibration of the
2026-12-02 decision "Skill prices grow by one multiplier", which was solved
for income paid per minute studied (the 121 answer's ripening ledger).

**Governing text** (design.md): A3 "Where inspiration comes from", "Reviews
grow income", "How much a building adds"; A4 "Buying skills", "Who prices are
set for"; the economy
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
- Building j adds h_j a day to the town's income Y = Σ h_j, which gathers at
  the town center until collected, up to a cap (A3; §5).
- The skill bought after n purchases costs π_n; the first is free (n = 0).
  "Each purchase makes every later purchase more expensive by the same
  factor": π_n = P₁ r^n for n ≥ 1.

"How much a building adds" uses the interval between the last review and the
next, so a building's share does not shrink as its review comes due, and
"You never have to do a review to collect" holds.

## 2. The form of a building's rate

"How much a building adds" fixes h_j ∝ ln(1 + I_j). The factor in front can depend on the town but
not on j's own memory. Three forms are possible:

1. **A weight per building**, w_j fixed when j is built. To span 1 to 10⁹
   ("The scale") the weights must grow with build order, so the newest
   building outweighs the first by w_n/w_1, which is about 10⁹ at the end. A
   review of an early skill would then raise income by a negligible amount,
   so income would stop rewarding reviews of most skills. That contradicts
   "Reviews grow income" ("Each good review raises that") and "Nothing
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
   Every building's share is weighted equally, so a good review of any
   skill pays the same. A new building adds its own share and multiplies
   every other one by q, so each skill adds the same factor to income
   ("every new skill still adds a noticeable amount", all the way to the
   end). Any non-geometric g would give some skills a smaller share.

The form is 3, as "Reviews grow income" ("every skill counts the same") and
"How much a building adds" ("each new building makes every building add more,
by the same factor") now say. The factor counts buildings built, not skills bought: a
failed lesson builds nothing and "earns no inspiration", so it must not raise
the factor.

## 3. The scale fixes s and q

"The first lesson earns 1": a town of one building at the interval a taught
lesson leaves, I₀ = nextInterval(S₀) (= 1 day), harvests 1:

    s·q·ln(1 + I₀) = 1.

"One day's harvest once every skill is mastered" (one day's income) is the end point E (10⁹ for
grade 4): every building just mastered, at I_M = nextInterval(S_M) (= 3 days),
S_M the stability of the first Good review after a taught lesson (decision
2026-12-07 "When a skill is learned and mastered"):

    s·q^N·N·ln(1 + I_M) = E,   so   q^(N−1) = E·ln(1 + I₀) / (N·ln(1 + I_M)).

## 4. Who prices are set for fixes r and P₁

**The player.** A4: "a player who keeps up with reviews, collects once a day,
and has every skill due again the next day". Every interval is then 1, so at
n_b buildings a day's income is

    Y_min(n_b) = s·q^(n_b)·n_b·ln(1 + I₀) = q^(n_b − 1)·n_b.

For a player with no lesson left to retake, n_b = n.

**The rule.** "One day's income always buys the next skill, and not much
more": ρ_n = Y_min(n)/π_n ≥ 1 at every stage after the start (stages before it
are paid from the starting fund, which holds the price of every start skill
not yet bought), with max ρ_n as small as the start allows.

**Solution.** ρ_n = n·q^(n−1)/(P₁·r^n). Write a = ln(r/q). ln ρ_n is
ln n − a·n plus a constant, concave in n, so over the stages R ≤ n ≤ N − 1
after a start of R skills its minimum is at an end, and the spread max/min is
smallest when the ends are equal:

    a = ln((N − 1)/R)/(N − 1 − R),   P₁ = R·q^(R−1)/r^R   (ρ_R = 1).

ln ρ_n is largest at n* = 1/a; when R < n* < N − 1,

    ρ_max = (n*/R)·e^(a·R − 1),

and otherwise ρ_max = 1. If R ≥ N − 1, r = q.

## 5. The cap and the start

**The cap.** A player who collects once a day, at any time of day, collects
everything only if the town center holds at least a day's income; a smaller
cap C (in days) gives that player C of each day's income while a player who
collects every C days gets all of it, a factor 1/C between two players who
study the same. "Play time doesn't matter" (15 minutes a day, which may be one
visit) rules that out, so C = 1 day. A larger cap would let a player skip days
without loss, which the cap exists to prevent. Accepted as A3's "holds up to
one day's income". The income itself is continuous, so it can be collected
and spent at any time.

**The start.** "One day's income never buys two skills at once, even for a
player whose skills are all newly learned": ρ_max < 1 + r, since a day's
income buys two next skills when it reaches π_n·(1 + r). ρ_max falls as R
grows, so the start is the least R with ρ_max(R) < 1 + r(R). The fund buys
its skills after the free first:

    X = Σ_{n=1}^{R−1} π_n = P₁·r·(r^(R−1) − 1)/(r − 1).

## 6. What it gives

| Subject | N | start R | q | r | second price | last price | fund | ρ_max |
|---|---|---|---|---|---|---|---|---|
| grade 4 | 285 | 24 | 1.0519 | 1.0620 | 19.3 | 4.7 × 10⁸ | 930 | 2.03 |

`skillEconomy` computes these when the course loads; the figures are from
`content/grade4/dag.json` at this note's commit. A smaller start lets a day's
income run further ahead: with R = 3, ρ_max = 7.95, about 6.6 skills a day.

## 7. Limits

- The guarantee is for the player of A4's paragraph. A player whose skills are
  better known gets more: a building reviewed monthly adds ln 31/ln 2 ≈ 5 times
  one reviewed daily. Note 166 §3 measures how much more: a steady player at 1 to
  10 lessons a day earns 2 to 6 times the floor player, so its day buys up to 5 to 8
  skills, and the prices here never limit it. Whether to price for steady players
  instead is with the project lead (note 166 §4).
- A player with a failed lesson to retake has bought one more skill than they
  have built, so their ρ is lower by about q·r·n/(n + 1) until they pass it.
