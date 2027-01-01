# The game's design

## Mastery learning

**What it is.** To master a skill, the learner has to do every kind of problem in it correctly and without help. The standard is set in advance. Learners take different amounts of time to reach it, but the standard is the same for all of them. Nothing is taught on top of something not yet mastered. A problem is never posed before the player has learned every skill it needs. A learner's frontier is the skills they haven't learned yet whose prerequisite skills they have all mastered. New lessons come only from there. A skill is learned when its lesson is passed. In a lesson, the worked example is followed by three problems: an easy one, a medium one and a hard one. Getting any of them wrong doesn't fail the lesson. If all three are right, the lesson is passed. If any is wrong, two more hard problems follow, without help. Both must be right to pass, and a wrong answer to either ends the lesson for the day. A skill is mastered once the player solves one of its hard problems correctly, without help, and rated Good or Easy for time. This counts only in a review on a later day, or in a lesson where they skipped the worked example. A failed review takes mastery away until their next review rated Good or Easy. Each lesson adds exactly one new skill on top of skills already mastered.

**How this game adapts mastery learning:**
- *Speed counts.* An attempt passes or fails on whether the player reaches a correct end. How well it went is rated by how long it took compared with the time the intended solution should take, like FSRS's Easy, Good and Hard. So correct but slow work is recorded as weak.
- *Blame and credit go to the right skill.* A problem is worked with the pieces of several skills, and the game records how long the player spent on each skill's piece. Outside a walkthrough, intermediate steps are never judged right or wrong, because the game can't tell which steps the player is taking; only the final submission passes or fails. On a solved problem, quick work on a skill's piece counts for it and slow work counts against it, even inside a problem for another skill.
- *The game estimates how well the player remembers each skill*, and uses those estimates to choose each day's reviews.
- *Lessons have limits.* A retry gives a new problem, not the same one. Once a lesson is failed, the player has to wait until a later day before taking it again. A failed lesson earns no inspiration.

**Walkthroughs.** A walkthrough leads the player through a problem's intended solution, one step at a time. Each step tells the player which move to make, and the player makes it. Nothing plays by itself. Walkthroughs appear in two places: as the worked example that opens a lesson, and after a wrong submitted answer, whether in a lesson or a review. Inside a walkthrough the game knows which step the player is on, so it reacts to a wrong step and waits for the right one, but only a wrong submitted answer counts as a miss.

**How often a skill's lesson is met.** The player takes a skill's lesson until they pass it, and never again after that. If they fail it, they can retake it on a later day. A retake is experienced the same as the first time: the whole lesson runs again from the worked example, with new hard problems. Once it's passed, the skill comes back only in reviews, apart from its use in other skills' problems and in puzzles. A review is one problem, with no worked example before it. A failed review leads to another review, never back to the lesson.

## The game loop

- *The game is built around the learning.* Buying a skill starts its lesson. Reviews keep the town's income up, and forgetting lowers it. Nothing in the game rewards a choice that is worse for learning.

**Two loops.** The outer loop is simple and satisfying: numbers grow, and the player spends them on things that make them grow faster or open more of the town. The inner loop is learning: lessons just past the frontier, and reviews of what's due. The game is built so the inner loop sets the speed of the outer one, so the best way to grow the town is to learn well.

**Why the outer loop exists.** Learning at the frontier always carries some discomfort, even at the ideal pace, because the player is always doing something they can't yet do easily. The outer loop's job is to make the reward for getting through that discomfort clearly bigger than the discomfort itself. It is never allowed to make learning easier by lowering the standard.

**Doing it well pays.** Income depends on how well the player performs, not just on whether they show up: faster work and well-remembered skills earn more. That gives a reason to come back and do the same skill better, which is exactly the practice mastery needs.

## The economy

**Two currencies, two jobs.** Inspiration comes from learning. The town builds it up from the skills the player has learned, and the player harvests it and spends it on new skills, which are new buildings and new parts of the town. Coins are a steady real-time income spent on upgrades and monuments, things to do between study sessions. Their rate grows with how fast the player is learning, so a player who studies 15 minutes a day and one who studies for hours have about the same coins by the time they master the subject. Finishing a lesson or review never awards coins, and coins never buy learning content. Instead, how well the player remembers their skills multiplies what coin upgrades produce, and a building's upgrades become available as soon as its skill is learned.

**Learning always comes first.** When a lesson or review is available, nothing coins can buy is worth more to the player than doing it.

**Performance pays.** The town's income grows with how well all its skills are known. A good review, which pushes the next review further off, raises income from then on, and a failed review lowers it. A faster player earns better ratings, so the town earns more, by a factor worked out from the game's other constraints.

**Waiting is never the best strategy.** Each purchase makes every later purchase more expensive by the same factor, so coins saved up without playing buy little, and a player who stops studying falls behind. Anything can eventually be bought just by waiting, but only after a wait no reasonable player would sit through. How long that is gets worked out by a well-defined method, not picked. Aside from needing a building's skill before buying its upgrades and a monument's skills before buying that monument, that wait is the only barrier: no other progress locks are added.

**Everything pays, and it all lands together.** Every skill and every puzzle adds to income, so a player who skips even one can't buy everything without a wait like that. Prices are set so that a player who does everything finishes buying at about the time they have mastered every skill and have decent scores on every puzzle.

**Play time doesn't matter.** A player who plays more gets further ahead, by any amount, and nothing in the game is designed to even that out.

**The typical player.** These rules describe what happens for a typical player, on average. A player far from typical, such as one who plays unusually well and ends with coins to spare, doesn't break them, and nothing is built to prevent it.

**Prices work at any size.** A subject may have hundreds or thousands of skills. The way prices grow is worked out with the subject's size in mind, so prices and income stay numbers the game can show and the player can make sense of, all the way to the end. A price rule that only works for a small subject is wrong.

**The start.** The first lesson is free, and the player starts with enough inspiration for the first few skills. How many is worked out for each subject: as many as a typical player learns while the first harvest fills. So the starting inspiration runs out at about the time the first harvest is ready, and it never buys every skill on offer.

**The scale.** Each subject has an end point: a round, easy-to-read number for one full harvest once every skill is mastered. It's chosen for that subject with its number of skills in mind, so that every new skill still adds a noticeable amount and the numbers never grow absurdly large. For grade 4 and Book I it's a billion. The first lesson earns 1 a minute, and every price and rate in between is worked out to fit that range. The end point is a judgment call, and it can be adjusted subject by subject.

**Numbers are computed.** Every price and rate is worked out from the economy's constraints, these principles among them, not chosen.

## Puzzles

**What a puzzle is.** A puzzle is an open-ended problem built from the same components as the skills. A puzzle can be designed as soon as the skills it uses have components, even if those components are still being revised. A puzzle never adds anything that would be a skill, but it may add connective pieces or decoration that no skill uses where a larger puzzle needs them. It has many solutions and several scores that pull against each other, such as fewer moves against fewer pieces. There is no single right answer, only better and worse trade-offs.

**Progress is never undone.** A puzzle pays according to the best results the player has reached across all of their solutions. A new solution that's better on any score adds to that and never cancels an earlier one, so it's always worth coming back to improve.

**Harder than a skill problem, using only what's learned.** A puzzle asks for more involved work than any single skill's problems. It opens only once the player has learned every skill its moves use.

**There's something to find.** The best solutions are rare. Casual fiddling shouldn't reach them; finding them takes real thought.

**A set chosen for quality and variety.** Each puzzle is a genuinely different design, not a variation of another. No two are so alike that keeping both makes the set worse. Designs keep being made until there are as many good, distinct ones as the course needs, and the set kept is the best and most varied of them. How many the course needs follows from its skills.

**Each puzzle has a home.** Every puzzle lives in its own monument, bought with coins, and pays a lasting boost to coin income that grows with how well it's solved.

## The player's screen

**The town is the screen.** The player looks at a town they are building up. Each skill they learn becomes a building, and the town gets more varied as it grows, so there is always something new to see. The player doesn't place buildings. The layout and the art are ours.

**The interface sits on the town.** The game is shown over the town: a small counter of what the player has, plus the bars, their small text, the cards, and arrows at the screen's edge toward what can be done out of view, with no task list, menu bar or side panel. The screen doesn't have to show the whole town at once. The player may see only part of it at a time.

**Tasks come to the player.** When a building has something to do, it glows and the bar under it turns gold, and doing the task ends the glow. A skill that can be started shows as a book on its plot. The task opens in a card over the town and closes when it's done. The player never decides when a review comes up. It comes up when it's due.

**One tap.** The small text by a building or book is the whole offer: it shows what the task costs and what it brings, and one tap on the building or book starts it, with no confirming step.

**No system words.** Words like "lesson", "review", "mastery" or "scheduler" never appear on screen. The player sees buildings, books and bars, not the machinery's names for them.

**The town grows outward.** An empty plot appears only once its skill can be built. So the town grows as the player learns, and each new building is a surprise.

**The player can always predict what happens next.** Anything coming up shows when it will arrive and what it will bring. A bar that fills over time also shows a countdown, so the player can see it moving. Before buying something or starting a task, the player can see what they will get for it. Nothing makes the player wait without showing why and for how long. If the player can't predict what something will do, an indicator is missing.

**Only essential text.** Text is short and plain, at most two sentences at a time, and written for people. Nothing on screen is there just because the game has it, such as a log or internal numbers.

**The machinery stays out of sight.** The player never sees the scheduler, the skill graph or their memory estimates. What needs their attention is shown as something to do, not as data about them.
- *Memory:* the player sees it as each building's bar filling up toward its next review, never as a memory number.

**Honest, never harsh.** A failure is shown plainly and never dressed up as success. Nothing on screen breaks, crumbles or decays to stand for forgetting. Nothing is fake either: no made-up rivals or ranks.

---

## Part A. The design

### A3. Where inspiration comes from

**Where inspiration comes from.** Every skill you've learned is a building, and every building adds to the town's income while you play. Nothing comes in while the game is closed. The income gathers at the town center until you collect it. The town center fills in about 10 minutes of play, and stops filling when full until you collect. You never have to do a review to collect. The exact amounts are worked out from the economy's rules, not picked by hand.

**Reviews grow income.** The better you know a skill, the more its building adds to the town's income. Each good review raises that, and a failed review lowers it. Every skill counts the same, so reviewing an old skill pays as much as reviewing a new one.

**How much a building adds.** A building adds in proportion to ln(1 + the number of days between its skill's last review and its next). So it keeps growing as a skill is known better, but ever more slowly. A skill reviewed monthly adds about five times as much as one reviewed daily. Each new building makes every building add more, by the same factor.

### A4. Buying skills

**Buying skills.** A skill can be bought once every skill it builds on is mastered, and buying it starts its lesson. Skills cost inspiration, so when several are on offer you choose which to build first. There's no limit on how many lessons you take in a day. Prices should be set so that, as closely as possible, a player who keeps up with reviews can afford a new skill soon after one becomes available.

**What a card is worth.** A flash card counts as a fraction of a skill: one divided by the length of an average skill. A skill's length is the number of steps the subject's program takes on one of its hard problems. A fact that has a card is one step, even where the program can also work it out. Steps that are there only because the program has to spell everything out, such as copying a line, aren't counted. The fraction applies everywhere the economy counts a skill: what the card costs, what it earns, how much it raises later prices, and how much it raises the rest of the town's income. So a set of cards whose fractions add up to one costs and earns the same as one skill.

**Who prices are set for.** Prices are set for a typical player who keeps up with reviews and collects while playing. They are as high as they can be while that player can still always afford the next skill. So when several skills are on offer, the player often can't afford them all. A player who learns much faster may sometimes wait a few minutes for a skill, and one who learns much slower may have inspiration to spare.

**A failed lesson isn't paid for twice.** If you fail a skill's lesson, you retake it later without buying the skill again.

### A5. Reviews

**Which problem comes up.** Each time you're tested on a skill, you get one of its problems you haven't seen yet. Once you've seen them all, you get the one you're least likely to remember.

**When reviews come up.** The game uses FSRS-6, a model of how memory fades (the one Anki uses), to decide when each skill's next review is due, and it adds no scheduling rules of its own. Every review that's due is offered.

**When a review is due.** A skill's review comes due when FSRS-6, using its published default settings, predicts the player's chance of remembering it has dropped to 90%. The player can do as many of the due reviews as they like, or none. Nothing changes the schedule to make up for reviews left undone.

**Late reviews are rated honestly.** A review done after its due day is rated exactly like any other, with no allowance for lateness. The memory model is told how much time really passed.

**What a lesson tells the memory model.** When a lesson teaches a skill, the player didn't know the skill when they first saw it, so the memory model records that first sight as forgotten. The hard problems that follow count as reviews on the same day. When the player skips the worked example, their first hard problem is the skill's first rating.

**How speed is rated.** Each problem has an expected time, predicted from its intended solution by adding up standard times for each move it takes. A correct answer is rated Easy, Good or Hard by how its time compares with that prediction. The cutoffs are set so that a skilled player who makes no mistakes is rated Easy 90% of the time.

**Where Good ends.** The line between Good and Hard is set so that a skilled player who makes no mistakes is rated Hard at most 1 time in 100. Undoing a move never gives time back.

**How rarely guessing can pass.** A player who doesn't have a skill should get one of its hard problems right at most 1 time in 10, whatever they try: guessing, random moves, copying the worked example, or a common wrong method.

### A8. Coins

**What coins buy.** Each building has its own set of coin upgrades, mostly visual touches like gardens, trees and better roads, and each one raises the town's coin income. You choose which upgrades to buy and in what order. An upgrade's price depends both on how many things you've bought in total, counting each monument bought as one purchase, and on how many upgrades its own building already has. Puzzle scores never affect prices. So a building's 11th upgrade can cost more than a new building's first, and late in the game you may be able to buy a new building's early upgrades relatively cheaply.

**Twelve upgrades per building.** Each building has twelve coin upgrades.

**Upgrades weigh as much as puzzles.** When every upgrade is bought, the upgrades together multiply the town's coin income by as much as all the puzzles do when every one is solved as well as it can be. The last few upgrades of a building may add only a little.

**How coins come in.** Every building produces coins all the time, whether or not you play. Its upgrades multiply what it produces, and so does how well you know its skill: the longer until its next review, the more it makes, and it makes less once a review is overdue. The town's total is multiplied by how fast you're learning, which is the skills you've learned divided by the days since you started, and by the puzzle bonuses.

### A9. Monuments and puzzles

**How puzzles pay.** Each puzzle earns a bonus that grows with how well it's solved. The bonuses from all puzzles are added together, and the total multiplies the town's whole coin income. So a bit of extra bonus is worth the same whichever puzzle it comes from.

**How big puzzle bonuses are.** Each puzzle's best bonus is just big enough that a player who leaves it unsolved has to wait clearly longer to buy everything than solving it would take. A puzzle whose skills come late has less time left to pay, so its bonus is bigger. The same rule sets how many puzzles a subject can have, and that number grows with how long the subject takes to learn.

**How a puzzle is scored.** Each puzzle shows the player's solutions on a chart, as an easy way to see them: a radial chart with one spoke per score, or bars when there are only two. The bonus is measured on the scores themselves, not on the drawing. Each solution covers every result that is no better than it on any score, and the bonus grows with the total that all the solutions cover together, so it never depends on how the chart is drawn.

**What a monument costs.** Monuments are bought with coins and cost more than ordinary upgrades, so they're something you save up for. Their prices should be set so that a player who keeps playing can buy the last one shortly after mastering the subject's final skill, with roughly the same wait between one monument and the next.

**When a monument can be bought.** A monument becomes available to buy once the player has learned every skill its puzzle uses. Its price comes from the rules on what a monument costs.

### A10. The town

**Content is data.** The skill graph, the town's layout and the art for every building and upgrade are stored as data, separate from the game's code, with each building and each upgrade in its own files. The game reads them when it loads. So a subject can grow without changing the code, and a saved town holds only the player's progress.

### A11. The demo and the release

**The demo and the release.** The demo is a browser game covering part of fourth-grade math, enough to show how the game plays. Book I of Euclid is for the release game, and it gets its own town, buildings and upgrade art once its skill graph is finished, never fourth grade's. It is finished only when every one of its skills has its lesson in the game. In the long run, the game is meant to be a desktop companion, like Rusty's Retirement: it sits at the edge of the screen while you do other things.
