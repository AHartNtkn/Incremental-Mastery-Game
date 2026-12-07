# The game's design

## Philosophy: mastery learning

> **Locked.** Approved by the project lead on 2026-12-03; plain wording approved on 2026-12-07, and when a skill is learned and mastered at 00:30 that day. It changes only when the project lead approves the specific change. Propose edits; never make them.

**What it is.** To master a skill, the learner has to do every kind of problem in it correctly and without help. The standard is set in advance. Learners take different amounts of time to reach it, but the standard is the same for all of them. Nothing is taught on top of something not yet mastered. A problem is never posed before the player has learned every skill it needs. A learner's frontier is the skills they haven't learned yet whose prerequisite skills they have all mastered. New lessons come only from there. A skill is learned when its lesson is passed. After the worked example and practice, the player solves two scored problems correctly without help, and a third decides if those two split. Two wrong scored problems, or three wrong answers in all, end the lesson for the day. A skill is mastered once the player solves one of its problems correctly, without help, and rated medium or easy for time. This counts only in a review on a later day, or in a lesson where they skipped the worked example and practice. A failed review takes mastery away until their next review rated medium or easy. Each lesson adds exactly one new skill on top of skills already mastered.

**How this game adapts mastery learning:**
- *Speed counts.* An attempt passes or fails on whether the player reaches a correct end. How well it went is rated by how long it took compared with the time the intended solution should take, like Anki's easy, medium and hard. So correct but slow work is recorded as weak.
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

**How this file is built.** The locked sections above govern; under them
the design has three layers:

1. **Goals** (Part A): what the project lead wants the game to be and do,
   in his words with the date and time (UTC). They set the constraints.
   [`constraints.md`](constraints.md) lists those constraints one by one,
   each sourced, with what he has not yet agreed to listed at its end.
2. **Research** (Part R): the resolved results that settle the design
   within those goals, our notes and the outside researchers' answers
   (archived in [`theory/archive/`](theory/archive/)). Where a result
   applies, it governs: his words are not a higher authority than a
   derivation from his goals ("the research is a much bigger authority
   than me", 12-01 21:08).
3. **The design**: every mechanism and number is one of his goals or is
   computed from them by a procedure the research gives. Part B lists what
   is in use with neither; a value the constraints leave free stays there
   until he picks an extra goal that fixes it. Part D lists what no
   research covers yet; each becomes a research note
   (`procedure/note.py new`).

Sources for Part A, read in full on 2026-12-01: his project-chat and
thread messages (`understanding/project-lead-project-chat-complete.md`,
`understanding/project-lead-threads-complete.md` in the project folder) and
[`vision/`](vision/). Quotes are exact. A decision, note, registry answer
or piece of code that contradicts this file is fixed to agree with it,
after the locked philosophy sections. Part A
changes by a new statement of his goals; the design changes by a resolved
result.


**Words used in this file.** One word for each thing.
- **Skill**: one node of the DAG of skills the project lead described ("a directed
  acyclic graph of all of the different skills", 11-23). It is what the
  player buys with inspiration, it is one **building** on the map, and it
  has its own memory (its own forgetting curve). A skill is single-step or
  composite (how many of each a subject has is in its `dag.json`); a composite's work calls other
  skills, and its own memory is for doing them together. A combination is a
  skill only when it needs something new: asked what "doing several skills
  together" meant, the project lead chose "Only combinations needing something
  new" (12-07 00:18 UTC), whose card read "A combination is its own skill only
  when it needs a step beyond its parts, such as deciding how they fit; that
  step is found and recorded as the skill." So a problem whose steps are all
  skills already held, with nothing beyond them, is a problem of the subject,
  not a skill ([note 147](theory/147-combination-skills.md)).
  Where his quotes say "topic" or "lesson" for the thing bought, it means
  a skill.
  The project lead, 12-02 01:11: "Composite skills are perfectly legitimate, as
  are skills which are just more complex versions of other skills. This is
  neccessary for proper granularity." So a composite skill, or a harder
  version of another skill, is a skill in its own right, with its own node,
  building, lesson and memory.
  **There is no "topic".** Every DAG node is a skill, and nothing groups
  skills into topics, stages or chapters. The project lead, 12-02 01:06: "The
  original DAG description just had skills. I have no clue what a topic
  is, and I never approved such a thing." Earlier, 11-25 18:55: "Why would
  we want topics? And why would we want to limit the number of things the
  player sees?"
- **Component**: a skill that another skill's work calls (its call tree).
- **Lesson**: the first study of a skill, which is its construction. One
  per skill; paying for a skill starts its lesson, and a failed lesson is
  retaken without paying again.
- **Review** (research, on screen): any later study of a skill.

---

## Part A. Goals, from the project lead's words

### A1. What the game is

- An incremental game whose shallow outer loop is driven by an inner
  mastery-learning loop. The player "can learn a new topic that's just past
  the competency frontier that they're waiting for, or they can review a
  topic that has come up based on the spaced repetition system. And we want
  to make sure that those two options hook in to the outer incremental game
  loop in such a way that they have a strong determinant for the rate at
  which the number goes up" (11-23 20:28).
- The model is the racing game: doing the activity itself well is the best
  way to raise income, which gives "intrinsic encouragement to do the
  activity over and over again" (11-23 20:28).
- The outer loop is a town. "you build up a town. The town gives you
  different resources, and you can use that resource to upgrade stuff in
  the town and then further build on it" (11-23 20:48).
- "There should be an obvious reward to actually performing well" (11-24
  16:47).
- "we don't necessarily want to be harsh. What we want is to be honest"
  (11-23 21:08).
- Why the player keeps going is A12, the motivation principles every
  economy mechanic is checked against.

### A2. Two currencies

There are exactly two, and they are different mechanics on purpose.

| | Inspiration (the learning currency) | Coins (the secondary currency) |
|---|---|---|
| Name | "something like inspiration or ambition. And then once you collect enough of that, then you can expand the town" (11-26 19:52). Not a physical good: "trying to physicalize the unit into something like timber is probably misguided" (same). | "think of coins as being the secondary currency, since you're just purchasing things outright with it. It's just growing steadily over time" (11-26 19:45). |
| Where it comes from | Built up by the town and harvested (A3). Not earned by doing lessons: "inspiration currency doesn't come from lessons either. It's built up and harvested. Like, that was already agreed on" (12-01 20:24). | Real-time production from coin upgrades, multiplied by puzzle bonuses (A8, A9). "The secondary currency has nothing to do with lessons" (12-01 20:24). |
| How it arrives | Grow and harvest (A3). | Continuously, no harvest: "it would make sense not to use bubbles and harvesting for the secondary currency ... You can just have a real-time game, and that gives a cleaner separation in the player's mind between how they interact with the two currencies" (11-26 19:26). |
| What it buys | New skills, that is, new buildings and the town's expansion (A4). "new buildings and essential infrastructure are tied to learning" (11-26 19:29). | Upgrades of buildings (mostly aesthetic flourishes) and monuments (A8, A9). |

The secondary currency must not become the same mechanic as the first:
"It fundamentally just makes the first and the secondary currency like more
closer to the same mechanic. And for the same reason that it doesn't make
sense to harvest the secondary currency, it doesn't make sense to have it
tied to learning that way" (11-26 19:47). Learning still dominates:
"actually learning material and reviewing material, when those options are
available, they should dominate the other options" (11-26 18:58).

### A3. Inspiration: built up and harvested

- **It grows over time and is harvested.** "The way that reviews work, the
  way that we agreed they worked, is that you would have a grow and harvest
  mechanism. If you skipped reviews, the only thing that would lead to is
  something being harvestable for a long period of time. You wouldn't get
  anything from that. In fact, you would be losing in opportunity cost if
  you delayed reviews" (11-26 19:41). Reviews work as a capped grow-and-harvest, sized by the time until
  the next review.
- **Study sets how long the town works; knowledge sets how fast; the
  player returns to harvest it.** The project lead accepted (11-24 17:35) the
  proposal "Study sets how long the town works, and what you know sets how
  fast it earns. That work is then paid out over the next day": "A capped
  harvest is a very good compromise. It prevents runaway from just waiting.
  ... Having a cap so that the player has to return to harvest negates
  that. ... the maximum size of the harvest and the rate at which money
  accumulates can still be visible during gameplay." What bounds it is that
  study funds it: waiting longer never grows it. This is his answer to the
  15-minute and hour-a-day question (11-24 16:51): paid by study time, the
  gap per skill falls from 6–8× (calendar time) to about 1.2–1.5×. It is
  built up and harvested, not a payment for finishing a lesson ("inspiration
  currency doesn't come from lessons either. It's built up and harvested",
  12-01 20:24).
- **No storage cap: exponential prices do that job.** "why would there be a
  cap? The student has to play the game to do the harvest, so they will see
  the available lessons. The exponential curve should be what discourages
  idle behavior; if they idled long enough to harvest enough to pay for all
  available lessons, the price on all the other lessons would jump after
  the first purchase so they are no longer all affordable. ... idling
  without buying anything costs a LOT in terms of opportunity cost" (12-01
  20:47).
- **Its size is tied to each building's time until its next review.** "I
  think the amount you get per harvest should be explicitly tied to the
  amount of time until the next review. So that the longer the time, the
  more you harvest. I think that that link is really necessary for the
  system to be coherent as a whole" (11-24 17:39). The rate is
  **g(I) = log(1 + I)**, I the time until the skill's next review in days
  (the project lead's pick on a decision card, 11-24 18:37).
- **Reviews are its upgrades.** "reviews should be treated as kind of
  upgrades that increase the rate at which you gain things from a harvest.
  Failed reviews could actually do the opposite ... they shorten the time
  until the next review, obviously, but they might also decrease the amount
  you get per harvest" (11-24 17:39). So performing well raises income and
  performing badly lowers it, honestly in both directions: "you can set it
  in such a way that a fast player does actually have 3 times the rate as
  the slow player" (11-24 16:47). The three times was an illustration:
  "We want a multiplier, but the size of that multiplier needs to come
  from outside constraints" (12-07 00:06).
- **Daily play time is not a quantity to design around.** "I have no clue
  how you would relate a play time in minutes to the metrics that actually
  matter, here. I'm starting to think asking about daily play time in the
  first place was a mistake since it's impossible to even know how much a
  player can accomplish in that time" (12-02 00:56).
- **It ripens over about a day.** The project lead accepted one town-wide ripening
  window of about a day (11-24 17:39, "I'll accept your recommendation").
- **A building stops being worth wringing.** "as you get more and more
  boosts ... the research bar fills up slower and slower. And so
  intrinsically, you have to move on to new things in order to get more
  number" (11-23 20:48).
- **Failed lessons earn nothing.** "whether failed lessons earn harvest
  credit ... intuitively, I would expect them not to" (11-24 19:24); "We can
  accept that as a design decision" (19:40). A building whose first lesson
  has not passed is not built, so it grows nothing.

### A4. Buying skills: buildings and lessons

- **Skills are bought.** "it is actually important that players have to
  purchase the topics" (11-23 21:00). A skill becomes buyable once its
  prerequisites are mastered (11-23 20:48).
- **The first lesson is the construction.** "your idea of the initial
  lesson being the construction process, I think that's actually a really
  good idea. I definitely want to do that" (11-23 21:00).
- **Money should matter, and waiting should be rare.** "at any given time,
  they should always be able to afford to purchase at least one new skill
  when they become available. But if they have multiple skills available
  for purchase, they may not be able to purchase all of them" (11-23 21:00).
  He named the cost of paying and accepted it: a player short of money
  "will essentially not be able to do anything except review until enough
  builds up", which balance makes rare (same message). The balance is an
  optimization with "an objectively correct answer, or perhaps, a Pareto
  front" (11-24 15:59).
- **Why pay:** "The player is sacrificing something so that they get it ...
  purchasing something means that they are affirming that what they have
  gotten is valuable before they even have access to it ... we want them to
  feel a sunk cost" and "does it really make sense for proper progress,
  real true progress, to not be bound by the number that progress is
  helping you build up faster?" (11-23 21:00).
- **Prices are exponential in what has been bought.** Each purchase raises
  the price of the next, so a pile saved by waiting buys one ready skill,
  not all of them, and not building costs growth that compounds (12-01
  20:47, above). He assumed it from the start: on 11-24 16:43 he spoke of
  "the issue of the doubling of cost with every layer" as part of the
  economy under discussion, and on 11-26 22:07 "make each subsequent upgrade exponentially
  more expensive based on what's already purchased ... adding an upgrade to
  any part of town will always be more and more expensive over time". No
  statement of his supports a flat price.
- **The player chooses what to build.** "the player has to have some
  control. Them picking what to build when there are multiple options is
  natural" (11-24 19:55). The choice matters "because you can't have
  everything" (11-25 15:00).
- **No cap on lessons.** "The student should be allowed to do as many
  lessons as they want per day" (12-01 18:41). So nothing but the
  prerequisites, what the player can pay for (above), and a failed lesson's
  wait (A6) limits which skills they buy and learn.
- **One skill per lesson.** "lessons can bundle several skills into one
  sitting" "defeats the point of mastery learning" (11-25 01:04). A
  composite skill's lesson teaches that one skill, doing its components
  together; the components are learned in their own lessons first.

### A5. Reviews: research bars at each building

- **The player doesn't control when reviews happen.** "It's very important
  that the player doesn't have full control over when reviews are
  available" (11-23 20:48).
- **A review is a bar that fills at its building.** "a little bar that
  fills up that says, oh, when this fills up, that's when you have a new
  task to do. And we know, as the designers, that task is a review. The
  player doesn't necessarily need to be consciously aware of this" (11-23
  20:48). It belongs to "the same building" as the lesson it reviews, framed
  as researchers working the skill: "it takes a little while for the
  research bar to fill up. And this is just the time till the next review
  bar" (same).
- **Positive framing, no decay metaphor.** "the concept of repair ...
  doesn't actually make sense to try and turn the game state into a
  metaphor for the player forgetting things" (11-23 20:48).
- **Honest scoring, overdue included.** "should overdue reviews be scored
  honestly or gently? I think the answer is honestly" (11-23 21:08).
- **Where review problems come from.** "I suggest 10 or so per skill, with
  the selected one being random? It's also conceivable that some problems
  for a skill can have prerequisites the skill doesn't itself have, and
  these enter the pool of possible problems when its prerequisites are met"
  (11-24 19:55).
- **No repeated problem.** "I don't think a retry should repeat the same
  problem" (12-02 03:00). Each problem posed, on any day, is one the player
  has not been shown while the skill's pool has one left; then the one the
  player is least likely to recall. "repeating a problem is not in and of
  itself a bad thing. It's only a problem to keep repeating problems
  because the solution can be memorized" (12-02 14:27); "We're literally
  modeling forgetting curves" (14:28). Each problem met has its own memory
  under the game's model. A posing is held against the best a player
  without the skill can do, mixing per problem recall, an answer chosen
  without the skill (copying the worked example, the commonest answer) and
  random play, since note 42's bound is on every such player: each member
  is its answer class's least-recalled problem, the class drawn at random,
  and members are added until that player passes with at most MAX_GUESS;
  every member is recorded as met, and the planner prices the group in the
  day's minutes ([note 136](theory/136-skill-free-pass-of-a-group.md)). Pools are stored and
  gated; nothing is generated during play ("Why are you generating
  problems on the fly?", 14:25). A pool's problems are our own, written for the
  skill. A skill's problems need not share one interface, and a problem
  may need prerequisites beyond its skill's own; it is posed only once
  the player has them, and it exercises what the skill adds to that set,
  nothing more: "there's a set of prerequisites for each problem (this
  may be larger than the set for the skill itself), and the skill
  exercises what the skill ads to that set, nothing more" (12-07 00:16).
  Which skills a problem needs follows from its worked solutions, so it
  is computed, never typed (`procedure/prereqs.py`), and stored with the
  problem; every practice try, scored item and review draws only from
  the problems whose prerequisites the player has learned, and the
  planner prices each day's groups on the problems posable as the town
  stands. Ours, with the reason: the worked example and the group it is
  posed in need nothing beyond the skill's own prerequisites, and a
  posing's size at the lesson is held to the guess bound over those
  problems alone, since that is all the lesson can pose.
  It is an option for whoever writes the problems, not a requirement; no problem examined to find skills is ever posed, and no posed
  problem is made or picked by a program (A7). A pool holds POOL_PROBLEMS = 16: the
  posings of the densest never-failing schedule within the time a problem
  solved Easy stays at recall one half or above, which keeps every first
  repeat for a player who never fails a review at a point where the player
  is unlikely to remember its answer. Problems with extra prerequisites
  do not count toward the 16, since a player may never meet them
  ([note 129](theory/129-problems-a-skill-poses.md) §3).

### A6. Mastery, grading and scheduling

- **The skill graph is fixed, the frontier is the player's.** "We are
  building the DAG in advance, and it will not vary from person to person.
  What will is there competency frontier on that DAG" (11-24 22:28). "We
  CANNOT form the DAG in a data driven manner" (11-25 00:27).
- **Prerequisites are containment only.** He agreed: "assume only
  containment edges, and the apparent usage of other kinds of edges points
  to a trace deficiency" (11-25 00:54, "Yes" at 00:54:50).
- **A skill's structure is its own.** The project lead, 12-03 13:18: "Any rule
  which relies on skills having specific structure should not exist. There
  should not be rules dictating anything about the specific structure of
  skills. It is up to the skills to determine what their structure is.
  Always." What problems a skill has, and what form they take, is part of
  that skill's own definition (12-03 13:10). Every rule, gate and tool
  applies the same way to every skill.
- **Sources say what content a skill contains, and nothing else.**
  The project lead, 12-02 16:38: "It goes directly against the philosophy o
  building a mastery learning DAG to even care about specific sources in
  the first place. Sources can inform what content a topic contains.
  That's it. Fixating on a specific source is completely antithetical, and
  the standards for appropriateness must come from the skill judgement
  criteria. If those have a flaw, articulate the flaw. Don't incorporate
  outside standards." (his reply to a 16:30 report that a thread had
  used published grade 4 standards). The same holds
  for order: "We should not recapitulate subject matter based on history
  and how it's historically been taught ... you're turning happenstance
  into a law of nature when the entire point of mathematically
  investigating these things is to explicitly not do that" (11-24 20:39),
  and for names: "the by far most common failure mode is to essentially
  recapitulate existing descriptions from textbooks and using those as
  skill nodes" (11-24 20:43). Nor does a source's tagging decide what is in a
  subject's domain: asked "May grade 4 problems still come from state
  exams, filtered by their standards tags?", the project lead chose "Exams as
  content only" (12-02 16:54): exam problems still say what a skill
  contains, and their standards tags do not filter which items are in. So a subject's scope is the
  subject his goal names, sampled whole by the instruments built for it;
  where an instrument covers more, an item is in when its worked solution
  uses only the target's content (note 39 S3, rewritten 12-02; note 50
  H1). For the grade 4 demo the project lead kept the part
  already built ("Keep the current part", 12-02 16:58): its scope is his
  goal, not the tags that first picked it (`content/grade4/procedure/domain/README.md`).
- **An item is in a subject's domain when the subject alone solves it.**
  Asked "Which later-book exam problems count as Book I problems?",
  the project lead chose "Any solvable with Book I alone" (12-02 18:24 UTC) over
  "Only those in Book I's own terms"; the card said of his choice: "Most
  problems from the next three books come in, since Book I can in
  principle prove them." So an item of a wider instrument is in when it
  has a worked solution every step of which applies the subject's own
  definitions, postulates, axioms and results, or the definition of a
  notion the item's statement uses; any property of such a notion that
  the solution needs is proved inside it from the subject. A notion
  defined only in another part of the text does not by itself put an item
  out; an item is out when no such solution exists (note 134 C4).
- **Where problem sets are few, we write our own.** The project lead, 12-02 19:52:
  "For a lot of domains that I want to add in the future, they aren't like well-established fields. A lot of them are just like niche or obscure or new, or sufficiently cutting edge that there just isn't a lot of problem sets for them. In those cases, what we will end up needing to do is creating our own problem sets with the goal of trying to get full coverage of the subject matter. And then using our own solutions, handwritten solutions, figuring out what the skills are. ... this should be written down as the thing to do when there aren't a large number of problem sets available. And even for subjects where there are some problem sets available, it may be the case that they'll have gaps that we'll need to fill in by creating our own problems with our own work solutions." So a subject without enough problem sets gets an authored set
  aimed at full coverage, with our own worked solutions, and P derives its
  skills from them; a subject with instruments is sampled from them and
  its gaps are filled the same way (note 39 S6). Not needed for grade 4 or
  Book I.
- **Skills come from worked examples.** "the only real way to do it was to
  find an example of the skill being exercised ... diagram out ... all of
  the different steps and try and identify what those skills are" (11-24
  21:10). Skills are finer than textbook names: "most skill nodes are not
  something that have common names" (11-24 20:43).
- **The scheduler is derived, not copied.** "The mathematical research has
  settled the design. I don't believe what math academy does is actually
  the correct thing, and we were able to derive what the correct thing is"
  (11-24 19:44). Success on a skill feeds its prerequisites' schedules
  (11-23 21:13).
- **Grading is by time against par.** "the speed and the efficiency with
  which a player does a particular lesson should be used to calculate how
  well they did, mapping onto analogs of, easy, medium, and hard Anki
  ratings ... relative to the expected amount of time that going through
  the intended solution should take ... If they get within a small multiple
  of that, or better, it's considered easy ... the usage of undo ...
  wouldn't undo the amount of time that's taken" (12-01 19:07).
- **Blame goes to the skill whose part was slow or wrong.** "we can
  distribute blame across the different skill interfaces, indicating which
  things the player is actually weak on" (11-24 23:21). "if you fail a
  particular lesson, that should act as negative assignment for sub-skills
  as well" (12-01 19:02).
- **A failed lesson ends after a few tries and waits.** "it actually does
  make sense to end a lesson after a certain amount of tries. Forcing the
  player to wait for another lesson ... we can copy what Math Academy does
  ... a bad idea to give a player infinite retries" (12-01 19:02). The
  purchase is not lost.
- **A player who already knows a skill moves through quickly.** "if the
  player encounters a skill that they've already mastered, they can quickly
  go through the instructions by actually just solving it very quickly ...
  making sure the player isn't stuck on revisions for stuff that they've
  clearly already mastered" (11-24 23:18).

### A7. Interfaces, lessons, tests and puzzles

Governed by [`vision/interfaces-in-the-project-leads-words.md`](vision/interfaces-in-the-project-leads-words.md),
which is part of this file. In short: one library of declarative-dragging
components for every lesson, test and puzzle; every item a playground where
any valid route counts, wrong moves are kept and cost only time, and undo is
free; no step a skill covers is ever done for the player; components nest;
the intended solution is a guide the player walks with their own hands, at
their own pace; problems are hands-on, not textbook word problems; and the
common-sense test, "Would you be proud of this?" (11-26 20:17).

- **Practice may look back at the worked example.** "For the look back, I
  guess it can be fine. The question is how it would be accessed. I guess
  there could be a button in the problem-solving interface" (12-02 03:01).
  A "See the example" button in a practice problem; none in a scored item,
  which note 42 Q2 scores unaided.

- **Every input is a drag; no text input.** "I'm going to be against text
  input ... in the long run ... what we really want are, like, formula
  builders" (12-01 18:18). No typing does not mean one construction for
  every answer: each answer is built by the dragging method that fits its
  skill (a tree or expression builder, tiles, or another structure),
  chosen per skill, never a default for all.
- **Random play must rarely pass.** "how likely is randomized input
  actually going to solve the problem? And if it has a very high
  likelihood ... the interactable ... needs to be redesigned" (12-01 18:18).
- **Extra pieces, not multiple choice.** "adding additional things to the
  dragging interface, which are themselves interactable, but aren't
  actually useful for solving the problem, that could actually be fine ...
  as long as ... it's kept reasonable", never "distractors in a multiple
  choice quiz" (12-01 18:20).
- **Problem generators are a tool, not a rule.** They suit some problems
  and help explore the space "so that you could select exceptional and
  distinct problems so that the problems feel maximally different", "but it
  doesn't make sense to mandate them" (12-01 18:10). A skill's problems are
  a stored, checked set picked from what was explored, "10 or so per
  skill, with the selected one being random" (11-24 19:55); nothing is
  generated during play: "Why are you generating problems on the fly?"
  (12-02 14:25), and "I would like you to actually think critically about
  what problems randomly generating problems can cause. and importantly,
  whether it is necessary that those problems can arise" (14:26). The rule this sets is ours: each skill has a finite, complete set of
  problems, every one of which we have looked at before release. Nothing
  is posed that nobody has seen. How the set is made is up to us, and any
  tool may help. A set that is too small is reported short. Problems
  examined to find skills, external or written under note 39 S6, are
  never posed: finding skills and making the game's problems are
  unrelated procedures.
- **Copying is skill-free only where what is copied is not the skill.**
  G4 bounds how often a player without a skill passes by copying the
  worked example. Where what is copied is the skill itself, copying is
  holding it ([note 135](theory/135-constant-answer-steps.md), from note
  42), and G4 computes this for every skill from its own problems; every
  other G4 check stays. A decision card of 12-02 19:52 UTC, which he
  answered "Yes", asked this for one case of it.

### A8. Coins: the real-time secondary currency

Everything the project lead said about coins, puzzles and monuments, whole and
dated, with what we added and where it contradicts him, is in
[`vision/coins-in-the-project-leads-words.md`](vision/coins-in-the-project-leads-words.md).
A8 and A9 restate it; where they differ, that file's quotes govern.

- **Why it exists:** downtime. "it would also be good to have some other
  kinds of interaction which are separate from the learning system, but
  also more frequently available" (11-26 18:58).
- **Standard incremental upgrades.** "some of this I think can be sort of
  standard, somewhat shallow, incremental game type stuff, like just buying
  upgrades to buildings that will increase the rate at which the secondary
  currency is gained" (11-26 19:26).
- **Learning sets its ceilings and amplifies it, but never pays it.**
  "ensure that all upgrades related to this secondary currency always end
  up bottoming out at some point, requiring learning or reviewing in order
  to get past that threshold" (11-26 19:00); "the regular shallow upgrades
  are maybe blocked or hindered by the review times being small ... doing
  reviews either unlocks new upgrades or just makes those upgrades more
  effective" (11-26 19:26). After first rejecting any tie to memory, he
  approved a building's coin rate scaling with its review interval as an
  amplifier of what upgrades bought: "having it be tied to something that
  amplifies upgrades, that makes more sense ... I approve of it. But your
  previous description just made it sound like it was working the same way
  that the main currency works" (11-26 19:49). Coins are never paid for a
  lesson or a review.
- **Mostly flourishes on what learning built.** "it may be a good idea to
  have the majority of purchasable things for a town be small aesthetic
  things, gardens, trees, road upgrades ... Whereas like new buildings and
  essential infrastructure are tied to learning ... it's progress, but
  limited by the foundations of the first currency" (11-26 19:29).
- **Upgrades per building, any order, a dozen each.** "a dozen minor
  upgrades per building is reasonable?" (11-27 00:33); "I actually like the
  idea of the player choosing the upgrade order ... it's the number of
  upgrades that matter, mechanically" (11-27 00:36).
- **Prices grow with what is bought; new buildings are cheap to catch up.**
  "make each subsequent upgrade exponentially more expensive based on what's
  already purchased. And in fact, this can also influence upgrades for other
  parts of town ... a uniform cost multiplier for subsequent upgrades based
  on what's already been purchased" (11-26 22:07). "when I buy a new
  building, I should be able to immediately buy several of its upgrades ...
  upgrade penalties apply more to buildings that are already upgraded ...
  outpaced somewhat by a discount or an implicit discount that exists for
  new buildings" (11-26 22:20).
- **Everything is bought about when the content ends.** "around the time
  that the player finishes mastering all of the skills and has decent
  scores on all of the problems, then it shouldn't take that long to finish
  buying all of the upgrades ... the player doesn't feel like they have a
  bunch of busy work to do when the game is essentially over" (11-26
  22:20). "you generally cannot purchase everything before them, not
  without waiting an exceptionally long period of time" (11-27 00:20).
  "Completing every puzzle but [one] and mastering every skill but one
  shouldn't be sufficient for everything (without waiting an unreasonable
  amount of time)" (11-27 00:31). The wall is an unreasonable wait, not a
  hard wall: a player who idles a month and then buys everything has hit
  it, not broken it. "No, that contradicts what I said. Um, Waiting 1 month is exactly having to wait 1 month rather is the exact sort of wall that we're looking for. We're not looking for a hard wall. We're looking for an unreasonable wall. No player is going to wait for a month like that without just quitting the game entirely. Like, the opportunity cost doesn't make any sense. Like, it would be more effort to wait and come back than it would be just to do the next lesson. So that concern doesn't make any sense. Like when we say, oh, you shouldn't be able to get anything, that obviously doesn't prevent a player from waiting an arbitrarily long amount of time. But the fact that they do have to wait for an extreme amount of time is the wall." (12-03 01:59) The month is his example, not the wall's length: "a month was my example of a long time. ... We should use well defined methods, not rely on an example from my gut" (12-07 00:06). The length is open. In the limit, "the minor upgrades are of
  equal importance to the puzzles" (11-27 00:20); "The last few can
  contribute marginally" (11-27 00:33).
- **Always an incentive to build up.** "there's always some incentive to
  build them up ... regardless of what state they might be in" (11-26
  21:42).
- **Seven days away is served.** "if you can guarantee at least 7 days,
  that's better than I would actually ask for" (11-27 00:12).
- **Numbers are calculated, not typed.** "Those should be calculated, not
  hard coded" (11-26 23:08); "the coin economy ... has to be calculated from
  the town data model" (11-30 18:03).

### A9. Monuments and puzzles

- **Puzzles are open-ended optimization problems in a drag slot.** "what we
  actually have is basically a little slot to put in a declarative dragging
  interface. And then the API for that declarative dragging interface is
  basically a puzzle that could be solved in a bunch of different ways. And
  then based on the solution, you get a number out ... the better the
  solution, the higher the rate of return" (11-26 19:26). A puzzle opens
  with the skills it uses: "it's tied to a construction, which is unlocked
  after we have a certain number of lessons" (same).
- **Hand-made and curated as a set, Zachtronics style, after the skill
  graph.** "we do want the puzzles to become handwork per topic" (11-26
  19:32); "complete the full mastery DAG so that we have a complete kit of
  declarative dragging interfaces ... The standards really are the
  collection of puzzles as a whole" (11-26 19:35). Puzzles are generated until there are enough
  distinct, high-quality ones: "make lots and lots, sometimes hundreds of
  different puzzles ... pick the ones which are best, as well as which ones
  are the most unique" (11-26 19:35). Different puzzles are different
  designs, generated broadly from the kit; a generator is never tuned to its
  filter ("It's not actually following the procedure we established before,
  which is to say generating a whole bunch of things and then filtering
  after?", 12-03 01:26). There is no cap and no batch size: "I think having
  a limit on the number of generations is probably the wrong approach. It is
  an observation from Zach-like development that a significant number of
  puzzles end up getting thrown away. But the plan isn't to generate a bunch
  of puzzles and throw them away. It's to generate puzzles until you have
  enough distinct and high quality puzzles" (12-03 01:38).
- **How many: as many as the leave-one-out wall allows.** He expects the count to follow from the course: "The number of puzzles should be set by the total number of skills. Like that's already determined from past constraints" (12-06 23:09), and rejected "as many as can be made distinct and good, fewer than skills" (23:11). Missing one puzzle costs less income the more puzzles there are, so his leave-one-out wall caps the count: a course has the most puzzles for which every player missing one, whatever it studies a day, still waits a month past its own end ([note 142](theory/142-puzzle-count-from-the-walls.md)). With the content ending at the last lesson, that cap is at most (T + 30)/23 for a player whose lessons take T days unless income falls when the lessons end or coin buying runs on past them ([note 138](theory/138-coins-on-the-memory-clock.md) §3 and §5); he wants reviews to raise rates permanently (12-06 23:57), so income does not fall, and the wall's length comes from a defined method rather than his example of a month (12-07 00:06; [note 148](theory/148-unreasonable-wait.md)); grade 4's count waits on it.
- **Several scores, combined so no solution undoes another.** "the income
  from a puzzle be, in some sense, like the convex hull of the different
  solutions ... you can fixate on one particular aspect ... without undoing
  previous progress" (11-26 19:38). On 12-01 20:02 he accepted the area of
  the region the solutions dominate in its place, shown as a radial chart:
  "I'm actually perfectly fine with that. That's intuitive and fairly
  easily viewable". A hint of how much better a solution can get is welcome
  (11-26 19:38).
- **Puzzle bonuses add, then multiply coin income.** "the multipliers from
  all of the different problems add together, but it's a fixed multiplier
  over the coin economy, which gives the problems an outsized effect ... We
  want them to be the best upgrades possible" (11-26 22:10). Every puzzle's
  contribution is "of the same nature", so old puzzles stay worth
  revisiting (11-26 22:07).
- **One puzzle per monument; a monument is its place.** "'it's puzzles'
  should be one per monument. That was my idea. Monuments were just a
  diegetic location for puzzles that's distinct from other kinds of
  buildings" (11-27 00:43).
- **Monuments are bought with coins, saved for, at most about one a
  session.** "Having the monuments with their associated problems
  purchasable only through the secondary currency, I think makes sense"
  (11-26 19:29). "It should be more expensive than a basic upgrade. Saving
  up for sounds right, but the player shouldn't have to save up
  excessively. Specifically, the player should be able to get one per
  gameplay session, if they desire. But it should be a meaningful cost"
  (11-27 01:09).
- **The wonder is replaced by these.** The single capstone project (11-23
  21:08) gave way: "this Zach-like open-ended problem idea, I think it has
  more legs ... I'm less and less enthusiastic" about the project monument
  (11-26 19:26).

### A10. The town and the screen

- **A fixed, authored town; the player chooses what, never where.** "Should
  buildings be part of the gameplay? I'm going to say no ... we can have a
  lot of very fine control over the art" (11-23 21:08). Most buildings are
  skill buildings that look like "standard households, workshops" (11-26
  19:52). New territory to discover suits the town: "the fog of war idea, I
  think, has more potential" (11-23 20:48). Roads showing the graph are
  "aesthetic nice-to-haves which don't need to be in the first prototype"
  (11-25 15:00).
- **The town and the skill graph are data, separate from the game.** "the
  leaning DAG should be disentangled from the game interface itself, with a
  separate component tethering these together" (11-24 19:55); make "the DAG
  and the city itself data-driven" (11-30 17:56). That covers "the art for
  all the buildings, the layout, the city, the art for what the buildings
  are built on top of ..., the upgrades and how that changes the art of the
  buildings" (12-01 17:43).
- **Every building and every upgrade has its own art, in its own files.**
  "every building and every upgrade for every building has unique art
  associated with it"; the town is split so "you can give a thread the task
  of designing one building, and it doesn't need to open a giant file"
  (12-01 17:52, 17:55).
- **Tasks are bubbles over the town; a problem opens in a card.** "These
  bubbles should build up and be on top of the town. The player should have
  an intuitive sensation of cleaning up the bubbles from the town by doing
  the reviews and learning new material" (11-25 15:00). "The problem
  interface itself can appear in a window/card on top of the town interface.
  And it closes when the problem is over" (11-25 15:08). One button to
  build, not two (11-25 16:07).
- **Only essential text; countdowns; rewards known beforehand.** "ALL text
  should be short and sweet. Two sentences at once *at most*" (11-25 15:00),
  restated as "only essential text. If the player can't predict what will
  happen, there's missing indicators" (11-26 16:01). "A countdown is
  essential for communicating that the bar is moving" (same). "The player
  *should* be told beforehand which rewards they will get prior to reviews,
  buildings, harvesting, etc." (11-25 15:01).
- **The memory model is framed, not shown.** "frame it in such a way that
  the player doesn't know their forgetting curves are being modeled.
  Information relevant to player attention should be available to the
  player, but it should be presented diagnostically" (11-25 15:00).
- **Not on the screen:** a visible log ("The fact that there's a log
  visible to the player is insane", 11-25 14:37), fake ranks (11-23 20:28),
  a daily goal ("I'm not sure that's a feature I want", 11-24 19:55), and
  contextual mechanics standing in for dev tools ("There should simply be a
  fast forward button", 11-25 16:09).
- **Platform.** A browser game for the prototype; "In the long run ... a
  desktop companion, a la Rusty's Retirement" (11-24 19:55).

### A11. Saves and scope

- **No backwards compatibility** for mechanic changes; content growth keeps
  progress because the design is data-driven (11-26 19:19, 19:20).
- **First prototype:** 4th-grade math with a dev fast-forward, playtested
  by the project lead, to validate the outer loop; then a subject he doesn't know
  (Euclid Book I) to test real learning (11-24 19:55, 20:38). "the grade 4
  DAG only exists for demo purposes. That's the demo DAG. There isn't
  another demo DAG. And the dev version is supposed to be integrated with
  the grade 4 skills" (12-01 18:08).
- **The grade 4 demo's scope is the part already built.** Asked "Should
  the grade 4 demo cover all of grade 4 math?", he chose "Keep the current
  part" (12-02 16:58), and added: "The grade 4 choice comes from me
  feeling its adequate in size. If this was intended for real release, I
  would have picked the other option." A release would cover all of
  grade 4.
- **Euclid Book I is for release, with every skill.** The project lead, 12-02
  17:04 UTC: "The euclid stuff does actually need to be ready for
  release. If there are skills missing that shouldn't be, that's not
  acceptable. I also don't understand why the number of exam questions
  matters. There should be like an order of magnitude more questions than
  there are skills." So Book I's skill set is complete only by note 134's
  criterion (every admitted item screened, or the vocabulary covered),
  and its problem sets are sized by the skills, not by how many exam
  questions were found.
- **The subjects test the workflow; they are not the point.** The project lead,
  12-03 00:55 UTC: "Neither content DAGs is the point of this repo. They are just the first things being made with the repo's workflow; used to test it, etc." So grade 4 and Book I are the first content the
  workflow makes and the means of testing it; the repo's goal is the game
  and the workflow that builds any subject's content.
- **The demo is grade 4 alone; Book I belongs to the release game.**
  The project lead, 12-03 00:54 UTC: "Euclid is not part of the demo, it's going
  to be part of the release game. The demo just has grade 4 content, and
  can finish before the euclid content is finished. In particular, after
  the euclid content is finished, the town art, along with building and
  upgrade art, will need to be made as we cannot reuse the grade 4 math
  art." So the demo is finished when grade 4 is, whatever Book I's state;
  Book I's town, buildings and upgrades get art of their own, made after
  its content (its DAG) is finished.
- **Not in this version:** placement ("we're not implementing placement for
  this version", 12-01 19:50; on [`wish-list.md`](wish-list.md)).

### A12. Motivation: why the incremental loop works

Every economy mechanic in A2–A9 exists to serve these principles, and is
checked against them. Each is his.

- **M1. The hook is the rate, not the number.** "people have found that to
  be more addicting than numbers just going up. So instead of number go
  up, it's the rate of number go up. So, the derivative of number go up"
  (11-23 20:28). Purchases raise the rate (A3–A4, A8).
- **M2. The shallow loop seeds a hook into the deep one.** "that whole
  outer loop itself has seeded inside of it a hook into a more
  sophisticated mechanic. And that more sophisticated mechanic controls
  partly the number at its core" (11-23 20:28). In the racing game, "One of
  the best things you can do ... is to do the race itself over and over"
  (same). Here learning and reviewing set the inspiration rate (A3).
- **M3. Reward outweighs the discomfort of learning.** Learning just past
  the frontier carries "a slight discomfort even when you're learning at the
  optimal rate", and "the goal of gamification is to try and create an
  intrinsic motivation that overcomes that discomfort ... the feeling of
  reward that you get from overcoming that discomfort is greater than the
  discomfort itself" (11-23 20:28).
- **M4. Learning dominates whenever it is available.** "actually learning
  material and reviewing material, when those options are available, they
  should dominate the other options. But it would also be good to have some
  other kinds of interaction which are separate from the learning system,
  but also more frequently available" (11-26 18:58), without letting them
  "completely desync the money system from the motivation for learning"
  (same). Coins and puzzles fill the downtime (A8–A9), with "a positive
  feedback where doing reviews either unlocks new upgrades or just makes
  those upgrades more effective" (11-26 19:26).
- **M5. Doing well visibly pays; doing badly honestly costs.** "There
  should be an obvious reward to actually performing well" (11-24 16:47);
  reviews are upgrades to a harvest and failed ones lower it (11-24 17:39).
- **M6. Paying affirms value.** "purchasing something means that they are
  affirming that what they have gotten is valuable before they even have
  access to it ... we want them to feel a sunk cost" (11-23 21:00).
- **M7. Money matters: one affordable, not all.** "they should always be
  able to afford to purchase at least one new skill ... they may not be able
  to purchase all of them" (11-23 21:00); "The choice matters because you
  can't have everything" (11-25 15:00).
- **M8. Idling costs, through compounding.** "The exponential curve should
  be what discourages idle behavior ... idling without buying anything costs
  a LOT in terms of opportunity cost. ... that's the main motivation
  mechanism of incremental games" (12-01 20:47). Return beats waiting: the
  harvest "encourages players to return, which is actually kind of the
  opposite of idle games" (11-24 17:35).
- **M9. The town feels like it builds itself up, and ends without
  busywork.** "when I buy a new building, I should be able to immediately
  buy several of its upgrades ... It psychologically feels like as you build
  up the town, you have more resources to build it up faster. And it also
  makes it so that the player doesn't feel like they have a bunch of busy
  work to do when the game is essentially over" (11-26 22:20).
- **M10. Every mechanic always has a reason to be built up.** "there's
  always some incentive to build them up ... regardless of what state they
  might be in" (11-26 21:42); puzzles are "the best upgrades possible"
  (11-26 22:10); old puzzles stay worth revisiting because "the
  contribution of every single problem has to be of the same nature"
  (11-26 22:07).
- **M11. The player can predict the reward.** "The player *should* be told
  beforehand which rewards they will get" (11-25 15:01); "If the player
  can't predict what will happen, there's missing indicators" (11-26 16:01).
  The memory model is framed positively, a research bar filling, never
  decay or repair (11-23 20:48).

**Mechanics checked against M1–M11 (12-01).**

- *Skill prices P₁·q^n* (Part R): meet M7 for one lesson per ripening
  window and M8 (each purchase raises the next price by q).
- *Prices posted at the start of each session* (accepted
  inside the 11-24 harvest proposal): against M8 as he put it on 12-01 ("the
  price on all the other lessons would jump after the first purchase").
  Posting fixes every price for the session, so a pile buys every ready
  skill at its posted price. His later words (12-01 20:47) win: prices rise on each
  purchase.
- *Study-funded harvest*: meets M2 and M5 and bounds what waiting earns. It
  makes waiting earn nothing beyond the last study, so idling's cost is
  only the compounding M8 names.
- *Coin prices by level index (Rule S)*: M9 asks prices to fall for new
  buildings and rise with what is bought, so that the discount cancels the
  growth just as content ends. Rule S's per-level day of income gives new
  buildings cheap levels, but it and rule II.19 are computed on a
  simulated reference player (Part B; Part D, item 3).
- *Failed lessons earn nothing; three wrong answers then a later day*:
  meet M5 and M3 (no "maximum frustration", 12-01 19:02).
- *Puzzle bonuses summed into one multiplier on coins*: meet M10.
- *Coins hidden until a level past the opening exists*: meets M11 only if
  the player is told what opens it; not checked yet.

---

## Part R. The research the design rests on

Each row is a resolved result that settles part of the design within the
goals of Part A. The notes are in [`theory/`](theory/); the researchers'
answers are in [`theory/archive/`](theory/archive/). Where Part A states a
specific mechanism and a result here computes a different one from his
goals, the result governs.
The full list of researched answers per governing question, in force or
not, is [`questions.md` "Research behind each question"](questions.md#research-behind-each-question);
this table is the summary by area and must agree with it.

| Area | Result | What it settles |
|---|---|---|
| Fair progress across playtimes | [Brainstorm 03](brainstorm/03-fair-progress-across-playtimes.md) measurement; notes [12](theory/archive/12-economy-pacing-answer.md), [13](theory/archive/13-performance-currencies-harvest-answer.md), [14](theory/14-economy-status.md) | Paying by study time cuts the per-skill gap from 6–8× to 1.2–1.5×; g(I) = log(1 + I) has the least fairness cost of the increasing rates; failed lessons earn nothing (narrows the ability spread). |
| Scheduler | Notes [01](theory/01-formulation.md), [02–08](theory/archive/), [09](theory/09-status-after-three-rounds.md), [10](theory/10-simulation-results.md) | A rollout planner over capped component FSRS, not Math Academy's rules. |
| Objective and lesson value | Notes [41](theory/archive/41-learned-unit-value-answer.md), [46](theory/46-the-learning-objective.md), [48](theory/archive/48-bias-terminal-value-answer.md), [49](theory/archive/49-planner-certificates-and-quitting-answer.md), [75](theory/75-planner-objective-below-hold.md) | Gain first, then bias; terminal values; planner certificates. The objective is agreed ([`constraints.md`](constraints.md) K3, 12-06 23:21). |
| Pass rules and durations | Notes [42](theory/archive/42-pass-rules-answer.md), [44](theory/archive/44-standard-durations-answer.md) | Lesson pass rule, review sizing, a failed lesson stops and is rescheduled, all given a cost ratio between a false pass and a false fail that no goal fixes (Part B; Part D item 7). Note 44's durations were set aside on 12-01; the planned durations in use are in Part B. |
| Credit assignment | Note [25](theory/archive/25-interface-composition-answer.md) | Per-unit blame through the call tree; joint updates only where compact holes exist. |
| Skills and the DAG | Procedure P ([`procedure/P.md`](../procedure/P.md)) from notes 15–37, 39, 43, 50–65 | Skills from worked solutions; containment edges; one new unit per lesson. |
| Tasks and interfaces | Note [38](theory/archive/38-hands-on-task-answer.md) (P §7.18), notes 56, 69, 78–81, 91, 98, 101, 104 | Hands-on drag tasks, the guess-rate gate, template selection. |
| Coins | Notes [76](theory/76-side-currency-gated-by-learning.md), [82](theory/82-side-currency-incentives.md), [85](theory/85-coin-parameters-from-the-balance-objective.md), [88](theory/88-puzzle-budget-and-monument-sizes.md), [90](theory/90-reference-path-member.md) | Coins gated by knowledge held; the memory amplifier; the puzzle bonus summed into one multiplier. The budget, k, level spacing, gates, monument prices and puzzle bonuses of notes 85, 88 and 90 are computed on one stand-in player that is in no goal, so they are in Part B, not here. |
| Skill prices | Notes [12](theory/archive/12-economy-pacing-answer.md), [13](theory/archive/13-performance-currencies-harvest-answer.md); answers to [118](theory/archive/118-exponential-prices-on-the-study-clock-answer.md), [121](theory/archive/121-ripening-and-exponential-prices-answer.md) (Theorem 1, eqs. 7–9) and [123–124](theory/archive/123-124-consolidated-answer.md); the project lead 12-02 00:49, 00:56, 02:04; decision 2026-12-02 "Skill prices grow by one multiplier, scaled from the first lesson to the end harvest" | After n skills bought, the next costs P₁·q^n and a credited minute earns s·q^n·h, h the mean over learned units of ln(1 + S). The first lesson earns 1 (s·q·m·L₋ = 1); the day after everything is mastered harvests 10⁹. "Mastered" has the meaning the locked mastery philosophy gives it (approved 12-07 00:30): a problem solved correctly, unaided and rated medium or easy, on a review on a later day or in a lesson whose teaching was skipped, and no review failed since; the 10-year stability is not mastery (12-06 23:30: "10 years is an INSANE requirement for mastery"). So that day every unit holds the stability of a skill just mastered from its taught lesson, S_M: S₀ (note 146), then its first review at Good, planned at the target recall but no sooner than the next day, S_M ≈ 2.72 days (`S_MASTERED`). Each is reviewed once per interval, its stability but at least a day since reviews are planned by the day: s·q^N·m_M·Σr_i/max(S_M, 1) = 10⁹ with s·q·m·L₋ = 1, so q^(N−1) = 10⁹·L₋·m·max(S_M, 1)/(m_M·Σr_i), m = ln(1 + S₀), m_M = ln(1 + S_M), L₋ the shortest lesson. A real player's earlier skills have grown by then, so it harvests somewhat less that day; the state with every skill just mastered is the one "everything is mastered" names with nothing added, and the stability cap plays no part ([note 143](theory/143-mastery-in-other-systems.md) surveys how other systems define mastery; Khan Academy and ALEKS also confirm it after a delay). One lesson per ripening window always funds the next skill (option B, a = q): P₁ = 1/q². The starting fund buys the first six skills back to back, P₁·(q⁶ − 1)/(q − 1), at least eq. 9's (q + 1)·P₁. No share is freed on a first attempt. Buying a skill starts its first lesson (the project lead 12-02 02:42), so a player holds at most one paid lesson not yet taken and buys nothing else until it is taken; a paid skill stays paid, and its later attempts are free. Under that rule the chain theorem applies, and a fork's several ready skills never need paying for at once (eq. I.11's batch history cannot happen). A player who outruns their ripe credit waits for it, at most one window. Grade 4 (129 skills in the current bag): q ≈ 1.139, P₁ ≈ 0.77, fund ≈ 8.5 first prices. `game/src/core/economy.ts` `skillEconomy`. q is computed from the planned durations L₋ and Σr_i, which are in Part B, and "the first 5 or so" is read as six skills from the starting fund. |
| Puzzles | Notes [95](theory/95-puzzle-set-objective.md), [116](theory/116-puzzle-procedure-stress-test.md) | The puzzle count (its coin conditions wait on ask 126, Part D item 3); how puzzles are generated, measured (M1 to M5) and chosen, with openings counted in lessons on the DAG. |

---

## Part B. In use with neither a goal nor a derivation

**Constants are derived, never judged** (and where the constraints leave
one free, the knobs go to him as candidate constraints, above). The project lead: "I agreed that they
should be determined by specific constraints. Their exact values are not
something I should be passing judgement on, as that would be meaningless"
(12-01 20:54). The same holds for mechanisms: a mechanism or number is in
the design when it is one of his goals or is computed from them by a
result in Part R, with the derivation cited. What has neither is listed
here; it stays only while it contradicts nothing above, and each gap
becomes a research note.

**Built on a stand-in player that is in no goal.** His coin and pacing
goals are about the player, any player: "around the time that the player
finishes mastering all of the skills ... it shouldn't take that long to
finish buying all of the upgrades" (A8). Note 85 replaced the player with
one simulated "reference player" (note 90 Rule R: returns every day,
passes everything, studies the game's assumed 15 minutes), chosen from
note 11's class of players, whose bounds other than δ₊ = 7 days (A8) were
set by Claude; note 90 itself records that the class's "fastest member"
no longer exists. Note 88's guarantees hold only for players "at least as
rich as the reference". Everything computed on it is in use without a
goal or a derivation, and is to be redone from A8 for every player:
- Every coin level's price and gate, k, the budget F_max, the level
  spacing d, each puzzle's bonus step and each monument's price (notes 85,
  88 §§4–4c; `game/src/core/coin-schedule.ts`, `coins.ts`; the stages
  `game/reference-path` and `game/coin-schedule`, which write
  `reference.json` and `coin-schedule.json`).
- Rule II.19's θ and g: computed from the reference's daily stops, so
  that its purchases replay exactly, which is why the growth is invisible
  (Part D, item 3).
- Note 119 (ε) and note 120 (δ, horizon, rollouts) measure against the
  same player.
- The 15 assumed minutes a day (`TUNING.standardDayMin`). He named 15
  minutes as one kind of player, not a number for the game: "Some players
  may only spend 15 minutes, whereas others may spend an hour" (11-24
  16:51). It is the new player's planning budget, the stand-in's day, and
  the reason the planner is outside notes 49's and 75's certified regimes
  on 169 of grade 4's 172 days.
- The planner's fallback outside those regimes: Math Academy-style recall
  targets 9/10, 4/5 and 19/20 and readiness 9/20 (`MA_TARGET*`,
  `MA_MIN_READINESS`). Nothing derives them, and he rejected Math Academy
  as the model for scheduling ("I don't believe what math academy does is
  actually the correct thing", 11-24 19:44). Because of the 15 minutes, it
  decides most days.

**Values that rest on a choice no goal makes** (found by the trace of
2026-12-06 against [`constraints.md`](constraints.md); each is provisional
in `game/constants.inputs.json` or listed here, and so is everything
computed from it)
- The lesson's cost ratio 9 : 1 between a false pass and a false fail
  (`LESSON_COST_RATIO`), declared by Claude when note 42 was applied. From
  it come the release threshold p* = 0.9, note 42's profile of two
  agreeing scored items and its review trees, and so the count of three
  wrong answers below. Part D item 7.
- The guess bound `MAX_GUESS` = 0.05 (P §7.18 rule 9 says "provisionally";
  no source fixes it). From it come gate G14, G4's copy and group tests,
  each posing's group size (note 136) and the puzzles' M3 threshold. Part D item 7.
- The scheduler's objective (note 46: gain first, then bias, every skill
  worth 1). Agreed by the project lead 12-06 23:21 ([`constraints.md`](constraints.md)
  K3); no longer a gap.
- The memory model's numbers: FSRS-6's published default weights `W`
  (w0–w20, fsrs 6.3.4; decision 2026-12-06 "The memory model is FSRS-6"),
  the fixed difficulty 5, the stability cap 3650 days and the lesson
  success ceiling 0.9 (`sim/mastery_sim.py`). The weights are a population
  fit, not measurements of this game's players; the project lead accepted
  the published defaults (12-06 23:28) and FSRS-6 as their version (23:47).
  The fixed difficulty, the cap and the success ceiling are ours and still
  open ([`constraints.md`](constraints.md) K5).
  A passed lesson leaves, per [note 146](theory/146-first-review-after-a-lesson.md),
  FSRS-6's first rating Again (w0) followed by its scored items as
  same-day reviews; a player who skipped the teaching is rated at first
  sight by the first scored item. A new skill's planned lesson leaves
  S₀ ≈ 0.28 days, so its first review is the next day. A skill is mastered
  by its first review rated Good or Easy (the locked mastery section); after
  a taught lesson that leaves `S_MASTERED` ≈ 2.72 days.
  The cap is not what mastery means (the project lead 12-06 23:30) and no
  longer sets prices. The planner's proofs need some finite cap (note 09;
  note 49's continuation trains every unit to it), but leave its value
  free. It does not affect `POOL_PROBLEMS` (note 129 §3).
- The reference path (`game/reference-path`, note 90) did not finish in
  15 minutes on FSRS-6 (it was stopped), so its stored output and the coin
  schedule computed from it are still FSRS-4.5's. A new skill now comes
  back the next day and stabilities grow from 0.28 days, so the path plans
  many more reviews; a run that long means the procedure is wrong (locked,
  "Output comes first"). The reference player was ruled out on 12-02 and
  ask 126 replaces it, so the stage is not reworked to run faster.
- Note 49's and note 48's certificates (regime H's bounds, the rotation
  bound, the one-skill rule) were proved on FSRS-4.5 and fail on FSRS-6's
  lapse rule. [Ask 150](theory/150-planner-certificates-on-fsrs6-ask.md)'s
  answer ([archive](theory/archive/150-planner-certificates-on-fsrs6-answer.md),
  verified) proves that on the model as asked no such certificate exists:
  every lapse multiplies stability by at most e^(−w17·w18), nothing held it
  above zero, and a review the day after practice is at age 0 on the day
  lattice, so it cannot raise stability; a run of failures then has positive
  probability of never being repaired, and a fixed rotation's long-run gain
  is 0. Two of those premises were our model's errors, not FSRS-6's: the
  published FSRS-6 clamps every stability to at least 0.001 days
  (`STABILITY_MIN`, now in the model), and the lattice counted practice on
  consecutive days as zero days apart; practice is now judged at the end of
  its day, so consecutive days are a day apart (decision 2026-12-07
  "Practice is judged at the end of its day"). Ask 150 was restated on the
  corrected model; its answer ([archive](theory/archive/150-planner-certificates-on-fsrs6-revised-answer.md),
  verified) settles what the planner can certify. Against the cap ceiling
  no finite total deficit exists for any course: every policy loses at a
  positive rate, so regime H is scored with the discounted value and the
  day log says no finite bias bound exists. A rotation's gain loss is
  certified for every finite period P: node v loses at most
  min(1 − R(0.001, P)^k_v, α·k_v) nodes a day, with α = 1/1000 for P ≤ 6 and
  1/100 for P ≤ 43; the hold regime, which now reviews every unit every
  day (its rest days belonged to the old clock and only lowered the gain,
  [note 152](theory/152-optimal-gain-and-bias-on-fsrs6-ask.md) §2), gets the floor term at P = 1. The day
  log reports this sum. The answer's one-skill rule bounds only the time
  until the skill first reaches the cap, which the objective does not use,
  so a one-skill course is planned like any course. A bias bound against
  the best achievable schedule, and whether the daily hold rule attains it,
  was written as [note 152](theory/152-optimal-gain-and-bias-on-fsrs6-ask.md)
  and is held: the project lead ruled on 12-07 (02:26) that the schedule
  does not bend to a player who reviews less than it asks, so it stops
  planning around a daily budget, and the rotation regime and its
  certificate go once the rule for when a review is due replaces the
  budget (decision 2026-12-07 "The schedule does not plan around how long
  a player studies").
- Planned durations: lessons and reviews are planned at a careful correct
  run (decision 2026-12-01, chosen to fit 15 minutes; Q-DURATIONS). They
  set the planner's day and, through the shortest lesson L₋ and the review
  minutes Σr_i, the skill price multiplier q.
- The computational limits: `CELLS`, `LAMBDA_BISECTIONS`, `MAX_LEAVES`,
  `LEAF_GRID_PER_DOUBLING`, `LEAF_CYCLES`, `FIRST_DATES`, `LP_TOLERANCE`.
  No error they allow is measured or bounded; K3's companion N3 (agreed
  12-06) asks that none changes what the player is offered.

**Mechanisms with no goal and no derivation**
- Hiding the coin side until a level past the opening exists.
- Screen and town: every specific icon, label, bar and counter, the town
  hall, and the town's folder layout (`game/TOWN.md`).

**Derivations whose premises no longer hold** (to be redone from the
goals as they stand)
- Note 11's Q1 targets (blocking and abundance per session): posed for
  flat prices and one lesson a day.

**Constants derived from the goals** (valid; the derivation is the
authority; where an entry leans on a reading of his words or on a value
above, it says so)
- g(I) = log(1 + I): his pick among note 13's computed candidates (A3).
  The code applies it to each learned unit's stability S, not to the time
  until the building's next review; the two agree only when reviews fall
  at recall 0.9 (Part D item 8).
- The one-day ripening window: from his accepted rule (A3).
- ℓ_max = 12 levels per building: content, from "a dozen" (11-27 00:33).
- The memory amplifier U × log(1 + S) × min(1, R/0.9): note 76 Prop. 7,
  from A8's "amplified by memory". He approved an amplifier (11-26
  19:49), not this form; it is in use only through the coin schedule,
  which is itself in Part B.
- Par: the sum of per-step times from the Keystroke-Level Model, his "each
  step should take a certain amount of time" (12-01 19:07).
- The pace bands (Easy up to r × par, Good up to r² × par, Hard past it):
  r is the Keystroke-Level Model box's own spread, careful run over
  expert run, the spread of a skilled error-free execution, which is his
  "within a small multiple of that, or better" (12-01 19:07). Time is
  graded on a log scale (note 25 C7a), where log r is the only unit his
  words supply, so "a scale for medium and hard past that" puts medium's
  edge one step further, at r². Decision 2026-12-01 "Lessons and reviews
  are graded by time against par". The Easy edge is his; the r² edge is
  our reading of "a scale", which he accepted (12-06 23:21, constraints.md L1).
- Three wrong answers before a lesson waits: computed from Math
  Academy's published window, a failed lesson when mastery is not shown
  "within 2-5 questions" (A6, "we can copy what Math Academy does"). After
  w wrong answers the earliest pass takes w + 1 + 2 answers (note 42's two
  agreeing scored items), which fits in five only while w ≤ 2. Decision
  2026-12-01 "A lesson ends at its third wrong answer, from Math Academy's
  question window"; `game/tools/constants.py` `lesson_wrong_answers`.
  The "two agreeing scored items" rest on the cost ratio above, so the
  three does too. An answer is a fresh problem answered once, as Math Academy counts it:
  each wrong practice instance is corrected by the guide and followed by
  a fresh one ([note 127](theory/127-practice-tries-are-fresh-problems.md);
  decision 2026-12-02 "A lesson's practice tries are fresh problems").

**Constants with no derivation (gaps)**
- A puzzle's ε (only 0 < ε ≤ g_best is fixed). The constraints pull
  against each other: note 82 R3 wants ε small, the least budget (note 85
  Prop. 1) wants it large, and the leave-one-out rule (A8 (b)) is proved
  only for a player at the curated best. Nothing stated weighs them; the
  ask is [note 119](theory/119-puzzle-bonus-epsilon.md) (Part
  D, item 5).
- The planner's discount δ = 1/180, horizon of 10 days and 8 rollouts.
  The objective (note 46: gain, then bias) is undiscounted, so δ is a
  device, and on grade 4 it scores nearly every day's plan: the planner is
  outside note 49's and note 75's certified regimes on 169 of the
  reference path's 172 days, because those regimes need every lesson to
  fit the day and the longest takes 103 minutes, while the day's budget
  starts at 15. The horizon and rollout count are computational
  limits whose error is measured against that score. The ask is [note
  120](theory/120-planner-discount-horizon-rollouts.md) (Part
  D, item 4).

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

4. **The planner's score where some lesson does not fit a day.** Whether
   gain-optimal policies there have finite bias and a Blackwell-optimal
   one exists, so that δ can be removed as notes 49 and 75 removed it in
   their regimes, and how the horizon and rollout count are then set by
   the error they allow ([note 120](theory/120-planner-discount-horizon-rollouts.md)).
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
7. **The pass rule's tolerance and the guess bound.** One undetermined
   quantity sits under the lesson pass rule, every guess and copy gate and
   each posing's group size: how likely a player without
   the skill may be to pass. Today it is two unrelated numbers, the
   declared cost ratio 9 : 1 (p* = 0.9) and MAX_GUESS = 0.05. The problem:
   on the game's memory model and note 46's objective, a released unit that
   was not learned costs ΔV_P in long-run value (note 41's value of a
   learned unit, lost and relearned), and a held-back unit that was learned
   costs ΔV_F (one more lesson's minutes at the day's marginal value).
   Derive p* = ΔV_P / (ΔV_P + ΔV_F), then the largest per-item pass rate
   g of a player without the skill for which note 42's certificate still
   holds at p*. That g replaces MAX_GUESS everywhere.
   He agreed this is to be derived (constraints.md K3, K4, 12-06 23:21).
8. **What "time until the next review" means for the harvest.** A3's rate
   is g(I) with I each building's time until its next review; the code
   uses the mean over learned units of ln(1 + S), S the stability, which
   equals the interval only for reviews at recall 0.9, while the planner
   times reviews by its own objective. The project lead confirmed I is
   the scheduled interval (12-06 23:21, constraints.md I2), so the rate
   changes with the plan, and the price curve (Part R, "Skill prices")
   must be recomputed with it: the code is to follow.

Each is a constraint-satisfaction problem, so each becomes a research note
(`procedure/note.py new`) whose answer is a procedure that calculates the
mechanism or number from the goals; never guess and check, never a
question for the project lead. Where a well-defined question can settle it, the
note goes to the outside researchers.
The question registry ([`questions.md`](questions.md)) records each with
this file's section.
