# 166. The economy's targets are about the typical player: an audit of exact and every-player requirements

**Status:** answered (Claude, 2026-12-08); §4's skill prices replaced by note 173 (2027-01-01). Two items need the project lead's acceptance of wording (§4); the
coin items are carried by the coin-pricing work (note 161). Numbers: [`166-typical-income.ts`](166-typical-income.ts).

**The question.** The project lead, 2026-12-08 15:57: "At no point did I ever say that anything related to the
economy needs to be exact. All of these can be something like what the median looks like. What happens in
expectation. I do not care if there is a player that plays in such a way that they have some really good
strategy and they perform extremely well in the skills, and as a consequence by the time they end the game they
have tons and tons of built up coins. That's not a problem with me. I never said to prevent that." Which of our
calculations are stuck, overcomplicated or wrong because they demand an economy rule hold exactly, at every
step, or for every player, pace or history, and what does each become when stated for the typical player?

## 1. What the statement changes, and what it does not

**Changes.** Every economy target is a statement about the typical player, in expectation. A rule is met when
the median player meets it. A player far from the median, such as one who plays unusually well or unusually
fast, may finish with coins to spare or buy sooner, and nothing is built to stop that. A requirement that
quantifies over every player, every pace, every history or every stage of the course, where his words name no
such quantifier, is ours, and it is restated.

**Does not change.** Some of his own words do say "always" or "regardless". They stay, read as statements about
the typical player:
- "actually learning material and reviewing material, when those options are available, they should dominate
  the other options" (11-26 18:58): "Learning always comes first".
- "players are properly incentivized to actually interact with these mechanics, regardless of what state they
  might be in" (11-26 21:42): "always some incentive to build up".
- Leave one out (11-27 00:20, 00:31) names a player profile ("a really good score on all but one of the
  puzzles"), not a quantifier over paces.

The learning standard is not economy. The mastery philosophy fixes it "the same for all" learners, and A5's
guess bound ("at most 1 time in 10, whatever they try", his goal of 12-07) is a bound over strategies on purpose.
Notes 131, 136, 137 and 145, which compute it, are untouched.

His own words on skill prices already had this form (11-23 21:00): "it's not actually that hard to balance
things out so that the player is rarely, if ever, actually waiting for something ... But if they have multiple
skills available for purchase, they may not be able to purchase all of them. That is ultimately a number
balancing exercise." And (12-02 00:56): "The intent was just to make sure the typical player doesn't get stuck
when they are ready to learn due to money troubles."

## 2. Findings

| Where | What it requires | Why that is an exactness framing | Restated for the typical player | Action |
|---|---|---|---|---|
| Note 161 §2 (Q) and §4 | (i) finish buying near mastery and (ii) leave-one-out "for every daily study time from 15 minutes to three hours" | "Play time doesn't matter" and "about the same coins" (economy philosophy) ask for rough agreement across paces, not a guarantee at each pace. §4's "Q has no solution" follows from the every-pace quantifier alone. | (i) and (ii) for the typical player; across paces, coins by mastery "about the same". 161 §5's rate scaled by learning pace φ = n/t gives a 1.4-fold spread between 15 minutes and three hours a day, against 10.3-fold unscaled; it was rejected only because leave-one-out at every pace needs a spread below 1/P. Under this reading it is a candidate again. | Done 12-08 by the coin-pricing work: note 161 §3 (expected-player targets), §5 (rate scaled by n/d), `coins.ts` |
| Note 138 §3, §5 and note 142's rule | The puzzle count capped by the fastest player the game serves: P < (T_fast + 30)/23; "every player missing one, whatever it studies a day, meets the wall" | No word of his sets the count by the fastest player. The cap shrank to 1 puzzle at three hours a day only because the fastest pace must meet the wall. | The wall is judged for the typical player. Note 148 §6's wall, relative to the player's own course, already removes the pace term. | Note 142 restated 12-08 by the coin-pricing work; note 138 marked superseded here |
| Note 148 §5 and §6 | A monument costs at most one day's income "for every player in the class"; the wall in days divides by the player's study minutes a day | The quantifier is ours. Study minutes a day is not an input (12-02 00:56). | A monument is affordable within about a session for the typical player. The wall is relative to the player's own time, with no minutes. | Restated here 12-08 (§5 for the typical player; §6 in the player's own time, no minutes a day) |
| Note 161 §8 | The puzzle factor backdated to every coin paid, "so the rule holds for every player" | Built so that no player could gain coins by timing a lesson around a puzzle, a strategy he says is fine to leave alone. | "Learning always comes first" for the typical player. The backdating is not needed for that. (The coin code dropped it on 12-08 with per-lesson payments.) | Gone: note 161 rewritten 12-08 without it |
| Ask 165 and its answer | A purchase after every lesson; the wallet never above one lesson's payment; every monument bought on its opening lesson | Exact rules at every step. "Never holds more than about one lesson's coins" was in the batch he rejected on 12-08. | Spending keeps pace with income for the typical player; a strong player holding coins is fine. The answer is for per-lesson income, which is withdrawn, so it is background only. | None (answered ask, kept as arrived) |
| Note 161 §10 | Every puzzle's boost noticeable "for most players", capping a course at 5 puzzles | A quantile over players' perception, and a count that does not grow with the course. | He rejected the five-puzzle cap on 12-08; the count follows the course, and §10 is being rewritten. | Done 12-08: note 161 §6 sets bonuses from the wall with no fixed count |
| Note 119 | ε chosen so leave-one-out holds "for every player, including one who beats the curated best on all other puzzles" | A player who beats the curation is exactly the strong player he says may end ahead. | Leave-one-out judged at the curated best. ε no longer enters the budget, so its questions 1–2 go; question 3 (R3 on the gaps a solution can reach) remains. | Rewritten here |
| Note 160 §§4–5; design.md A4 "Who prices are set for", "The start" | Skill prices set for the floor player (every skill due the next day): "one day's income always buys the next skill, and not much more", and from the start on "never buys two skills at once" | The floor player is the least typical one who keeps up: its income is the lowest any such player has. Every guarantee is made for it, at every stage. | §3. For a steady player at any pace a day's income buys up to 5 to 8 skills, so money stops limiting choice. Restating it for the typical player needs a choice that changes accepted wording. | Put to the project lead (§4) |
| Notes 84, 85, 88, 90 | Coin numbers on the reference player; note 84's property I "whenever an open goal is unbought" in every reachable state | Their reference player is removed (note 161). | Superseded by note 161; their index rows said "applied" or "rule". | Index rows corrected |

## 3. Skill prices and the floor player

Note 160 sets r and P₁ so that ρ_n, one day's income over the next price, is at least 1 at every stage for the
floor player, whose every interval is 1 day, and the start R = 24 so that its largest ρ stays below 1 + r. Its
income is n·q^(n−1). A player who keeps up has longer intervals and earns more, since a building adds
ln(1 + I).

**A steady player.** It passes L lessons a day and does every review on its due day. Each review succeeds with
FSRS-6's own recall at that age, rated Good, and lapses otherwise. Its income over the floor player's at
n buildings (`166-typical-income.ts`, 20 runs per pace):

| Lessons a day | n = 50 | n = 100 | n = 284 | One day's income, in next prices, n ≥ 24 | Most skills a day buys |
|---|---|---|---|---|---|
| 1 | 4.0 | 4.7 | 5.8 | 3.2 to 9.9 | 8.0 |
| 3 | 2.9 | 3.6 | 4.7 | 2.4 to 7.7 | 6.5 |
| 10 | 2.1 | 2.5 | 3.3 | 1.4 to 5.5 | 4.9 |

So with today's prices no steady player at any of these paces is ever short of a skill. For all of them,
though, a day's income buys several skills for most of the course: "they don't have so much money to spend
that it's meaningless" (11-24 15:59) and "they may not be able to purchase all of them" (11-23 21:00) fail
for the typical player. "The start"'s "never buys two at once" holds only for the floor player. The cause is
the exactness: "always buys", required of the player with the least income, sets prices at a level that does
not bind anyone typical.

**Pricing for steady players instead.** The ratio depends on pace, because a slow player's skills have aged
further by the same lesson count. No single price line P₁·r^n fits every pace. The best one for paces of 1 to
10 lessons a day leaves each pace's day of income between 0.43 and 2.3 next prices with a start of 24, and
between 0.35 and 2.9 with a start of 10. So the fastest steady player sometimes waits a day or two for a skill,
and the slowest sometimes buys two. This uses a range of paces as an input, which "Whose day shouldn't matter"
(12-02 00:56) had kept out, though only as a range, not as one player's study time.

## 4. What needs the project lead

1. **A paragraph stating §1 for the whole economy.** "One current answer": the general rule goes in one place,
   and every other economy paragraph is read under it. Proposed for the economy philosophy, after "Play time
   doesn't matter":

   > **The typical player.** These rules describe what happens for a typical player, on average. A player far
   > from typical, such as one who plays unusually well and ends with coins to spare, doesn't break them, and
   > nothing is built to prevent it.

2. **Skill prices (§3).** Keep the floor player (no one who keeps up ever waits, and money rarely limits a
   steady player's choice), or price for steady players across a range of paces (a fast learner sometimes waits
   a day or two, and money limits choice for the typical player). The second changes A4 "Who prices are set
   for" and "The start", whose wording is brought once the choice is made.

   Settled 2026-12-08 by the project lead's 15:57 statement: price for steady players. The rule this gives,
   computed by `166-typical-income.ts`: one price line P₁·r^n fitted so that the steady players across the
   range of paces stay as close as possible to one next price a day (the least largest log-deviation), and the
   start the smallest for which the middle pace's day never reaches two next prices, ρ < 1 + r. On grade 4,
   with paces of 1 to 10 lessons a day and 3 a day as the middle, that start lies between 10 and 15 skills (the
   floor rule gave 24). Proposed wording, put to the project lead:

   > **Who prices are set for.** Prices are set for a typical player who keeps up with reviews and collects once
   > a day, at any pace from 15 minutes a day to several hours. For that player one day's income usually buys
   > the next skill, and not much more. A player who learns much faster may sometimes wait a day or two for a
   > skill, and one who learns much slower may sometimes buy two at once.

   > **The start.** The first lesson is free, and the player starts with enough inspiration for the first few
   > skills. How many is worked out for each subject: the smallest start for which, from then on, one day's
   > income doesn't buy two skills at once for a typical player. So the choice A4 describes, of which skill to
   > build first, matters.

   Accepted 2026-12-08 16:13 and 16:14 (design.md "The typical player", A4 "Who prices are set for", "The
   start"). Built in `game/src/core/economy.ts` (`skillEconomy`, basis "steady"): paces from PACE_LEAST_MINUTES
   (15) to PACE_MOST_MINUTES (180, "several hours" read as three, as in note 161 §4) a day in seven geometric
   steps, the middle one (52 minutes) the typical pace; each pace's income the mean of logs over 20 seeded runs;
   each skill's lesson and review minutes from the DAG's `minutes`. Lesson failures are not modelled.

   **Grade 4.** The durations stage now writes each node's `minutes` into the DAG (commit 5c0e56c6). 280 of 285
   skills have them; the other 5 (fac.recall_pair, fac.pick_side, aux:rel.square_area, aux:mul.square_fact,
   aux:rel.square_perimeter) have no problem that passes the problems stage, so they have no lesson to time.
   A skill with no lesson cannot be learned, so a steady player cannot finish the course, and no minutes are
   set for them: grade 4 stays on note 160's floor rule (basis "floor") until they have problems. With the
   earlier table's minutes (the missing ones set to the mean), the steady rule gives a start of 20
   skills (floor: 24), r = 1.0683, and one day's income between these many next prices after the start:

   | Minutes a day | 15 | 23 | 34 | 52 | 79 | 119 | 180 |
   |---|---|---|---|---|---|---|---|
   | Least | 0.73 | 0.66 | 0.59 | 0.52 | 0.45 | 0.40 | 0.33 |
   | Most | 3.05 | 2.72 | 2.35 | 2.06 | 1.73 | 1.49 | 1.24 |

   So the typical player's day buys between half a skill and two; the three-hour player at worst waits about
   three days for one, and the 15-minute player at best affords three.

