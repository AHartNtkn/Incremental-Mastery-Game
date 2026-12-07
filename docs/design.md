# The game's design

## Philosophy: mastery learning

> **Locked.** Approved by the project lead on 2026-12-03; plain wording approved on 2026-12-07, and when a skill is learned and mastered at 00:30 that day; FSRS's rating names on 2026-12-07. It changes only when the project lead approves the specific change. Propose edits; never make them.

**What it is.** To master a skill, the learner has to do every kind of problem in it correctly and without help. The standard is set in advance. Learners take different amounts of time to reach it, but the standard is the same for all of them. Nothing is taught on top of something not yet mastered. A problem is never posed before the player has learned every skill it needs. A learner's frontier is the skills they haven't learned yet whose prerequisite skills they have all mastered. New lessons come only from there. A skill is learned when its lesson is passed. After the worked example and practice, the player solves two scored problems correctly without help, and a third decides if those two split. Two wrong scored problems, or three wrong answers in all, end the lesson for the day. A skill is mastered once the player solves one of its problems correctly, without help, and rated Good or Easy for time. This counts only in a review on a later day, or in a lesson where they skipped the worked example and practice. A failed review takes mastery away until their next review rated Good or Easy. Each lesson adds exactly one new skill on top of skills already mastered.

**How this game adapts mastery learning:**
- *Speed counts.* An attempt passes or fails on whether the player reaches a correct end. How well it went is rated by how long it took compared with the time the intended solution should take, like FSRS's Easy, Good and Hard. So correct but slow work is recorded as weak.
- *Blame and credit go to the right skill.* A problem is worked with the pieces of several skills, and the game records how long the player spent on each skill's piece and which piece gave a wrong result. A slow or wrong step counts against the skill it belongs to, and a quick, correct one counts for it, even inside a problem for another skill.
- *The game estimates how well the player remembers each skill*, and uses those estimates to choose each day's reviews.
- *Lessons have limits.* A retry gives a new problem, not the same one. After a set number of failed tries the lesson ends, and the player has to wait before taking it again. A failed lesson earns no inspiration.

## Philosophy: the game loop

> **Locked.** Approved by the project lead on 2026-12-03; plain wording approved on 2026-12-07. It changes only when the project lead approves the specific change. Propose edits; never make them.

- *The game is built around the learning.* Buying a skill starts its lesson. Reviews keep the town's income up, and forgetting lowers it. Nothing in the game rewards a choice that is worse for learning.

**Two loops.** The outer loop is simple and satisfying: numbers grow, and the player spends them on things that make them grow faster or open more of the town. The inner loop is learning: lessons just past the frontier, and reviews of what's due. The game is built so the inner loop sets the speed of the outer one, so the best way to grow the town is to learn well.

**Why the outer loop exists.** Learning at the frontier always carries some discomfort, even at the ideal pace, because the player is always doing something they can't yet do easily. The outer loop's job is to make the reward for getting through that discomfort clearly bigger than the discomfort itself. It is never allowed to make learning easier by lowering the standard.

**Doing it well pays.** Income depends on how well the player performs, not just on whether they show up: faster work and well-remembered skills earn more. That gives a reason to come back and do the same skill better, which is exactly the practice mastery needs.

## Philosophy: the economy

> **Locked.** Approved by the project lead on 2026-12-03; plain wording approved on 2026-12-07. It changes only when the project lead approves the specific change. Propose edits; never make them.

**Two currencies, two jobs.** Inspiration comes from learning. The town builds it up from the skills the player has learned, and the player harvests it and spends it on new skills, which are new buildings and new parts of the town. Coins are a steady real-time income spent on upgrades and monuments, things to do between study sessions. Finishing a lesson or review never awards coins, and coins never buy learning content. Instead, how well the player remembers their skills multiplies what coin upgrades produce, and some coin upgrades can't be bought until the player has learned or reviewed more.

**Learning always comes first.** When a lesson or review is available, nothing coins can buy is worth more to the player than doing it.

**Performance pays.** Inspiration builds up at each skill until its next review, so a good review, which pushes the next one further off, produces more, and a failed review produces less. A faster player earns more per minute of study, by a factor worked out from the game's other constraints.

**Waiting is never the best strategy.** Each purchase makes every later purchase more expensive by the same factor, so coins saved up without playing buy little, and a player who stops studying falls behind. Anything can eventually be bought just by waiting, but only after a wait no reasonable player would sit through. How long that is gets worked out by a well-defined method, not picked. That wait is the only barrier: nothing is ever locked outright.

**Everything pays, and it all lands together.** Every skill and every puzzle adds to income, so a player who skips even one can't buy everything without a wait like that. Prices are set so that a player who does everything finishes buying at about the time they have mastered every skill and have decent scores on every puzzle.

**Play time doesn't matter.** These rules hold whether a player studies 15 minutes a day or several hours.

**Numbers are computed.** Every price and rate is worked out from the economy's constraints, these principles among them, not chosen.

## Philosophy: puzzles

> **Locked.** Approved by the project lead on 2026-12-03; the library sentences on 2026-12-06; plain wording on 2026-12-07. It changes only when the project lead approves the specific change. Propose edits; never make them.

**What a puzzle is.** A puzzle is an open-ended problem built from the same components as the skills. Puzzles are designed from a subject's finished component library, once every skill has its component. A puzzle never adds anything that would be a skill, but it may add connective pieces or decoration that no skill uses where a larger puzzle needs them. It has many solutions and several scores that pull against each other, such as fewer moves against fewer pieces. There is no single right answer, only better and worse trade-offs.

**Progress is never undone.** A puzzle pays according to the best results the player has reached across all of their solutions. A new solution that's better on any score adds to that and never cancels an earlier one, so it's always worth coming back to improve.

**Harder than a skill problem, using only what's learned.** A puzzle asks for more involved work than any single skill's problems. It opens only once the player has learned every skill its moves use.

**There's something to find.** The best solutions are rare. Casual fiddling shouldn't reach them; finding them takes real thought.

**A set chosen for quality and variety.** Each puzzle is a genuinely different design, not a variation of another. No two are so alike that keeping both makes the set worse. Designs keep being made until there are as many good, distinct ones as the course needs, and the set kept is the best and most varied of them. How many the course needs follows from its skills.

**Each puzzle has a home.** Every puzzle lives in its own monument, bought with coins, and pays a lasting boost to coin income that grows with how well it's solved.

## Philosophy: the player's screen

> **Locked.** Approved by the project lead on 2026-12-03; plain wording on 2026-12-07. It changes only when the project lead approves the specific change. Propose edits; never make them.

**The town is the screen.** The player looks at a town they are building up. Each skill they learn becomes a building, and the town gets more varied as it grows, so there is always something new to see. The player doesn't place buildings. The layout and the art are ours.

**Tasks come to the player.** When a building has something to do, a bubble appears over it, and doing the task clears the bubble. The task opens in a card over the town and closes when it's done. The player never decides when a review comes up. It comes up when it's due.

**The player can always predict what happens next.** Anything coming up shows when it will arrive and what it will bring. A bar that fills over time also shows a countdown, so the player can see it moving. Before buying something or starting a task, the player can see what they will get for it. Nothing makes the player wait without showing why and for how long. If the player can't predict what something will do, an indicator is missing.

**Only essential text.** Text is short and plain, at most two sentences at a time, and written for people. Nothing on screen is there just because the game has it, such as a log or internal numbers.

**The machinery stays out of sight.** The player never sees the scheduler, the skill graph or their memory estimates. What needs their attention is shown as something to do, not as data about them.
- *Memory:* the player sees it as each building's bar filling up toward its next review, never as a memory number.

**Honest, never harsh.** A failure is shown plainly and never dressed up as success. Nothing on screen breaks, crumbles or decays to stand for forgetting. Nothing is fake either: no made-up rivals or ranks.

---

## Part A. The design

### A3. Where inspiration comes from

**Where inspiration comes from.** Every skill you've learned is a building. Each time you pass its lesson or review it, the game schedules the next review, and until then the building slowly fills with inspiration for you to collect. The better you did, the later the next review and the more the building makes. When the review comes due, the building stops filling until you do the review, so putting it off gains nothing. Failing a review brings the next one sooner, so the building makes less. The exact amount for a given wait is worked out from the economy's rules, not picked by hand.

**Reviews grow income.** The better you know a skill, the more inspiration its building makes per day. Each good review raises that rate, and a failed review lowers it.

### A4. Buying skills

**Buying skills.** A skill can be bought once every skill it builds on is mastered, and buying it starts its lesson. Skills cost inspiration, so when several are on offer you choose which to build first. There's no limit on how many lessons you take in a day. Prices should be set so that, as closely as possible, a player who keeps up with reviews can afford a new skill soon after one becomes available.

**A failed lesson isn't paid for twice.** If you fail a skill's lesson, you retake it later without buying the skill again.

### A5. Reviews

**Which problem comes up.** Each time you're tested on a skill, you get one of its problems you haven't seen yet. Once you've seen them all, you get the one you're least likely to remember.

**When reviews come up.** The game uses FSRS-6, a model of how memory fades (the one Anki uses), to decide when each skill's next review is due, and it adds no scheduling rules of its own. Every review that's due is offered.

**How speed is rated.** Each problem has an expected time, predicted from its intended solution by adding up standard times for each move it takes. A correct answer is rated Easy, Good or Hard by how its time compares with that prediction. The cutoffs are set so that a skilled player who makes no mistakes is rated Easy 90% of the time.

### A8. Coins

**What coins buy.** Each building has its own set of coin upgrades, mostly visual touches like gardens, trees and better roads, and each one raises the town's coin income. You choose which upgrades to buy and in what order. An upgrade's price depends both on how many upgrades you've bought in total and on how many its own building already has. So a building's 11th upgrade can cost more than a new building's first, and late in the game you may be able to buy a new building's early upgrades relatively cheaply.

### A9. Monuments and puzzles

**How puzzles pay.** Each puzzle earns a bonus that grows with how well it's solved. The bonuses from all puzzles are added together, and the total multiplies the town's whole coin income. So a bit of extra bonus is worth the same whichever puzzle it comes from.

**What a monument costs.** Monuments are bought with coins and cost more than ordinary upgrades, so they're something you save up for. Their prices should be set so that a player who keeps playing can buy the last one shortly after mastering the subject's final skill, with roughly the same wait between one monument and the next.

### A10. The town

**Content is data.** The skill graph, the town's layout and the art for every building and upgrade are stored as data, separate from the game's code, with each building and each upgrade in its own files. The game reads them when it loads. So a subject can grow without changing the code, and a saved town holds only the player's progress.

### A11. The demo and the release

**The demo and the release.** The demo is a browser game covering part of fourth-grade math, enough to show how the game plays. Book I of Euclid is for the release game, and it gets its own town, buildings and upgrade art once its skill graph is finished, never fourth grade's. In the long run, the game is meant to be a desktop companion, like Rusty's Retirement: it sits at the edge of the screen while you do other things.

---

## Part D. What no research covers yet

1. **The leftover playtime gap.** The study-funded harvest leaves about
   1.2–1.5× more inspiration per skill for the slower-daily player (real
   extra reviews). The 11-24 proposal soaked it up with extras that raise
   no income; whether that, or anything, should close it is open.
2. **The skill price curve.** Settled 12-02 (Part R, "Skill prices";
   decision 2026-12-02 "Skill prices grow by one multiplier, scaled from
   the first lesson to the end harvest"). Still open within it:
   - q depends on the number of skills, so growing the course changes the
     prices of a town in progress.
3. **Coin prices, gates, the puzzle budget and k from the course
   alone.** Every coin number the game computes (Rule S's prices and
   gates, the spacing d, F_max and each B̄_p, k, monument prices, Rule B′,
   rule II.19's θ and g, and rule (b) and Rule M″ where they bound the
   number of puzzles)
   is read off a simulated reference player (Part B), which gives
   no guarantee for any other player. [Note 138](theory/138-coins-on-the-memory-clock.md)
   derives the replacement as far as it goes. Prices in what has been
   bought fix the total. With the content ending at about the last lesson
   (its skill is mastered at its first review, a day or so later;
   decision 2026-12-07 "When a skill is learned and mastered"), completion and a
   month's leave-one-out wall for one player need the town to earn, from a
   week to a month after its last lesson, less than about 1/(P − 1) of
   everything before. So unless income falls when the lessons end, a
   player whose lessons take T days allows at most (T + 30)/23 puzzles: 3
   at an hour a day, 1 at three hours. The current production, rising
   with stability, allows 1. The ways out are income that falls when the
   lessons end, few puzzles, or coin buying that runs on past the
   lessons (note 138 §5). Reviews are to raise rates permanently (12-06 23:57), which
   rules out the first; the wall's length comes from a defined method,
   not the month he gave as an example (12-07 00:06; note 148). Then open: players who return every 2 to 7 days,
   the mid-course price shape and monument
   prices. Asked, self-contained:
   [ask 126](theory/126-coin-prices-from-the-course-ask.md). The answers
   to [ask 124](theory/archive/124-coin-prices-by-purchases-ask.md) that
   do not use the reference stand: minimax over all purchase policies is
   degenerate, and θ·g^U·b_ℓ meets (P), (Q)'s ordering and (D).

4. **The planner's score where some lesson does not fit a day.** Closed
   12-07: there is no budget and no planner score; reviews follow FSRS-6's
   own schedule (note 153). Note 120's ask is moot.
5. **A puzzle's ε** ([note 119](theory/119-puzzle-bonus-epsilon.md)).
6. **What the pools hold.** Pools are stored, chosen and gated, and
   repeats are priced by each problem's recall (A5). The count is derived
   from the game's own forgetting model applied to each problem, the
   locked criterion that when a problem comes back the player is unlikely
   (less likely than not, `REMEMBER_BOUND` = 1/2) to remember its answer,
   not from "10 or so", which was a suggestion. On FSRS-6 a problem
   solved Easy stays at recall one half or above for 750 days; the
   densest schedule of a player who never fails (the longest lesson's 7
   problems, then every review rated Hard at the target recall) poses 16
   problems in that time, so POOL_PROBLEMS = 16
   ([note 129](theory/129-problems-a-skill-poses.md) §3, built;
   `game/tools/constants.py` `posings_within_recall`). Open: later
   repeats, reviews the planner times early or poses as several items,
   and players who fail, who are covered by grouping scored repeats (A5).
   A pool with fewer
   problems is reported short until problems are written for it (A7).
   Problems with extra prerequisites do not count toward it.
7. **The guess bound.** Settled 12-07: a player without the skill passes
   a scored problem at most 1 in 10, FSRS's own 1 − 0.9 (the project lead
   chose this goal, 02:49; constraints L9; [note 154](theory/154-pass-rule-and-guess-bound-under-fsrs.md)).
   It bounds the best skill-free strategy computed for a posing, with no
   reserve; a passed lesson is then wrong at most 2.8% of the time. The
   lesson's cost ratio and p* were removed (note 154 §2).
8. **What "time until the next review" means for the harvest.** A3's rate
   is g(I) with I each building's time until its next review (constraints
   I2). Since 12-07 that is FSRS-6's interval, round(S) between 1 and
   36,500 days at retention 0.9; the code uses ln(1 + S), which differs
   from it only by the rounding. The code is to follow, with the price
   curve (Part R, "Skill prices") recomputed.

Each is a constraint-satisfaction problem, so each becomes a research note
(`procedure/note.py new`) whose answer is a procedure that calculates the
mechanism or number from the goals; never guess and check, never a
question for the project lead. Where a well-defined question can settle it, the
note goes to the outside researchers.
The question registry ([`questions.md`](questions.md)) records each with
this file's section.
