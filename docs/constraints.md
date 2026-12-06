# The constraints the design is computed from

**Status: draft for the project lead's sign-off (2026-12-06).** Nothing
here is locked yet. Once he signs it off, the agreed constraints are
locked the way the philosophy sections are, and each proposed one becomes
agreed, is rewritten, or is dropped, as he says.

**What this file is.** Every mechanism and number in the game is either a
constraint the project lead has agreed to, or computed from those
constraints by a result in [`design.md`](design.md) Part R. This file is
the list of those constraints, in one place. The locked philosophy
sections (listed in [`CLAUDE.md`](../CLAUDE.md)) are agreed constraints
too and are not repeated here; this file holds the specific ones beneath
them, the ones values are computed from.

**How to read it.** Each constraint is stated in our words, then sourced
to his own words with the date and time (UTC). *Agreed* means he said it
or picked it. *Proposed* means a value in the game rests on it but he has
never agreed to it; those are collected at the end for his yes or no. A
value that rests on anything else is listed in design.md Part B as
having no derivation, and is marked provisional in the code.

---

## Learning and memory

**K1. Reviews are scheduled by the game, never by the player.** *Agreed.*
"It's very important that the player doesn't have full control over when
reviews are available" (11-23 20:48).

**K2. The scheduler is derived from a mathematical model of memory and
skill overlap, not copied.** *Agreed.* "that objectively correct answer
should be derivable from an appropriate mathematical formulation of the
problem. So we have models of forgetting curves. There ought to be some
way to model the concept of skill overlap" (11-23 21:19); "The
mathematical research has settled the design. I don't believe what math
academy does is actually the correct thing" (11-24 19:44).

## Lessons, grading and reviews

**L1. A lesson or review is graded by its time against the time the
intended solution should take.** Within a small multiple of it is Easy;
medium and hard lie on a scale past that; undo does not give time back.
*Agreed.* "the speed and the efficiency with which a player does a
particular lesson should be used to calculate how well they did, mapping
onto analogs of, easy, medium, and hard Anki ratings ... If they get
within a small multiple of that, or better, it's considered easy ... the
usage of undo ... wouldn't undo the amount of time that's taken" (12-01
19:07).

**L2. Blame and credit go to the sub-skill, including on a failed
lesson.** *Agreed.* "we can distribute blame across the different skill
interfaces, indicating which things the player is actually weak on"
(11-24 23:21); "if you fail a particular lesson, that should act as
negative assignment for sub-skills as well" (12-01 19:02).

**L3. A failing lesson ends after a few tries and waits, as Math Academy
does it.** *Agreed.* "it actually does make sense to end a lesson after
a certain amount of tries ... we can copy what Math Academy does ... a
bad idea to give a player infinite retries" (12-01 19:02).

**L4. A retry poses a new problem.** *Agreed.* "I don't think a retry
should repeat the same problem" (12-02 03:00).

**L5. As many lessons a day as the player wants.** *Agreed.* "The student
should be allowed to do as many lessons as they want per day" (12-01
18:41).

**L6. Buying a skill starts its lesson.** *Agreed.* "I think it makes
sense that buying immediately starts the initial lesson tutorial" (12-02
02:42).

**L7. Overdue reviews are scored honestly.** *Agreed.* "should overdue
reviews be scored honestly or gently? I think the answer is honestly"
(11-23 21:08).

**L8. A player who already knows a skill gets through it quickly.**
*Agreed.* "if the player encounters a skill that they've already
mastered, they can quickly go through the instructions by actually just
solving it very quickly" (11-24 23:18).

**L9. Random input must rarely solve a problem.** *Agreed.* "how likely is
randomized input actually going to solve the problem? And if it has a
very high likelihood ... the interactable ... needs to be redesigned"
(12-01 18:18). How rarely is not stated (P2 below).

## Inspiration (the learning currency)

**I1. Inspiration is built up by the town and harvested; study funds it,
and the player returns to collect it.** *Agreed.* "you would have a grow
and harvest mechanism" (11-26 19:41); "A capped harvest is a very good
compromise. It prevents runaway from just waiting ... Having a cap so
that the player has to return to harvest negates that" (11-24 17:35).

**I2. A building's harvest grows with the time until its next review, at
the rate log(1 + I).** *Agreed.* "the amount you get per harvest should
be explicitly tied to the amount of time until the next review. So that
the longer the time, the more you harvest" (11-24 17:39); log(1 + I) was
his pick on a decision card (11-24 18:37). What I is in the code is P3
below.

**I3. Performing well raises the rate; failing lowers it.** *Agreed.*
"reviews should be treated as kind of upgrades that increase the rate ...
Failed reviews could actually do the opposite" (11-24 17:39); "a fast
player does actually have 3 times the rate as the slow player" (11-24
16:47).

**I4. Harvest ripens over about a day.** *Agreed.* "I'll accept your
recommendation" (11-24 17:39), on one town-wide window of about a day.

**I5. Failed lessons earn nothing.** *Agreed.* "We can accept that as a
design decision" (11-24 19:40).

**I6. Skills are bought, and the player picks which.** At any time at
least one ready skill is affordable, not necessarily all. *Agreed.* "it
is actually important that players have to purchase the topics ... they
should always be able to afford to purchase at least one new skill when
they become available. But if they have multiple skills available for
purchase, they may not be able to purchase all of them" (11-23 21:00);
"Them picking what to build when there are multiple options is natural"
(11-24 19:55).

**I7. Prices grow exponentially with what has been bought; there is no
storage cap.** *Agreed.* "The exponential curve should be what
discourages idle behavior ... idling without buying anything costs a LOT
in terms of opportunity cost" (12-01 20:47).

**I8. The growth stays sane for courses of hundreds or thousands of
skills.** *Agreed.* "there will be hundreds of buildings for full games,
maybe even thousands. 1.5^200 is ALREADY more than 10^35. So this would
simply grow way too fast" (12-02 00:49).

**I9. The scale runs from 1 for the first lesson to about a billion a day
once everything is mastered.** *Agreed.* "What if we set a specific rate
by the time the game ends? Like ~a billion inspiration per day?" (12-02
00:49); "Let's make the first be 1. Let's use the full scale ...
Assuming everything is mastered, what would you harvest the next day?"
(12-02 00:56).

**I10. The first lesson is free, the first five or so each pay for the
next, and from then on one lesson's harvest always pays for the next
skill (option B).** *Agreed.* "allowing the first lesson to be free, and
the first 5 or so reward enough to unlock the next lesson" (12-02 00:49);
"Let's do it B" (12-02 02:04).

**I11. No refund on a first attempt.** *Agreed.* "None. The player should
feel the cost" (12-02 00:49).

**I12. Nothing depends on how long a player plays each day.** *Agreed.*
"I have no clue how you would relate a play time in minutes to the
metrics that actually matter ... asking about daily play time in the
first place was a mistake" (12-02 00:56); "how do we make sure that it
doesn't matter if the person spends 15 minutes or an hour or more each
day?" (12-01 20:18).

## Coins

**C1. Coins arrive in real time with no harvest, and never from lessons
or reviews.** *Agreed.* "it would make sense not to use bubbles and
harvesting for the secondary currency ... You can just have a real-time
game" (11-26 19:26); "The secondary currency has nothing to do with
lessons" (12-01 20:24).

**C2. Learning caps coin growth and amplifies it.** *Agreed.* "ensure
that all upgrades related to this secondary currency always end up
bottoming out at some point, requiring learning or reviewing in order to
get past that threshold" (11-26 19:00); "having it be tied to something
that amplifies upgrades, that makes more sense ... I approve of it"
(11-26 19:49).

**C3. About a dozen upgrades per building, bought in any order.**
*Agreed.* "a dozen minor upgrades per building is reasonable?" (11-27
00:33); "it's the number of upgrades that matter, mechanically" (11-27
00:36).

**C4. One town-wide multiplier makes each upgrade dearer than the last,
with new buildings cheap to catch up.** *Agreed.* "a uniform cost
multiplier for subsequent upgrades based on what's already been
purchased" (11-26 22:07); "when I buy a new building, I should be able
to immediately buy several of its upgrades" (11-26 22:20).

**C5. Everything is bought about when the content ends, and not long
before.** *Agreed.* "around the time that the player finishes mastering
all of the skills ... it shouldn't take that long to finish buying all
of the upgrades" (11-26 22:20); "you generally cannot purchase everything
before them, not without waiting an exceptionally long period of time"
(11-27 00:20).

**C6. Leaving out one puzzle or one skill is not enough for everything,
short of an unreasonable wait; the wall is the wait.** *Agreed.*
"Completing every puzzle but [one] and mastering every skill but one
shouldn't be sufficient for everything (without waiting an unreasonable
amount of time)" (11-27 00:31); "We're not looking for a hard wall.
We're looking for an unreasonable wall" (12-03 01:59).

**C7. In the limit the minor upgrades matter as much as the puzzles; the
last few add little.** *Agreed.* "the minor upgrades are of equal
importance to the puzzles" (11-27 00:20); "The last few can contribute
marginally" (11-27 00:33).

**C8. There is always a reason to build up.** *Agreed.* "there's always
some incentive to build them up ... regardless of what state they might
be in" (11-26 21:42).

**C9. Absences of up to seven days are served.** *Agreed.* "if you can
guarantee at least 7 days, that's better than I would actually ask for"
(11-27 00:12).

**C10. Coin numbers are computed from the course, never from a stand-in
player.** *Agreed.* "the coin economy ... has to be calculated from the
town data model" (11-30 18:03); "there is no reference anywhere. That
completely undermines the entire philosophy here" (12-02 00:25).

## Puzzles and monuments

**Z1. A puzzle pays by the region its solutions dominate, shown as a
radial chart.** *Agreed.* "I'm actually perfectly fine with that. That's
intuitive and fairly easily viewable" (12-01 20:02).

**Z2. Puzzle bonuses add up into one multiplier on all coin income.**
*Agreed.* "the multipliers from all of the different problems add
together, but it's a fixed multiplier over the coin economy ... We want
them to be the best upgrades possible" (11-26 22:10).

**Z3. One puzzle per monument; a monument costs more than an upgrade, and
a player can afford about one per session.** *Agreed.* "'it's puzzles'
should be one per monument" (11-27 00:43); "It should be more expensive
than a basic upgrade ... the player should be able to get one per
gameplay session, if they desire. But it should be a meaningful cost"
(11-27 01:09).

**Z4. Puzzles are generated until there are enough distinct, good ones,
with no cap.** *Agreed.* "It's to generate puzzles until you have enough
distinct and high quality puzzles" (12-03 01:38).

**Z5. The number of puzzles follows from the course.** *Agreed.* "The
number of puzzles should be set by the total number of skills. Like
that's already determined from past constraints" (12-06 23:09).

## How numbers are set

**N1. Numbers are calculated from constraints, never typed or judged.**
*Agreed.* "Those should be calculated, not hard coded" (11-26 23:08); "I
agreed that they should be determined by specific constraints. Their
exact values are not something I should be passing judgement on" (12-01
20:54).

**N2. Where the constraints leave a number free, we characterise the
knob and propose a common-sense constraint.** *Agreed.* "If the
constraints aren't enough, to uniquely determine a number, then you have
to characterize (or ask researchers to characterize) the knobs which can
be used to add new constraints. I would expect you to run common sense
suggestions by me" (12-02 00:30).

---

## Proposed: for the project lead's yes or no

Each of these is behind a value in the game today, and none was agreed.
Until he answers, the values resting on them are provisional (design.md
Part B).

**P1. What the scheduler maximises.** *Proposed.* In the long run, the
player can recall as many skills as possible, every skill counting the
same; among plans that do equally well there, the one that holds the
most knowledge along the way. (Note 46. Every planner choice rests on
it.)

**P2. Lesson pass and guess tolerances come from P1.** *Proposed.* How
sure a lesson must be before it passes, and how often a player without
the skill may pass a problem, are set by what serves P1, not by tolerances
of their own. (Replaces the declared 9 : 1 ratio and the 1-in-20 guess
bound; design.md Part D item 7.)

**P3. What "time until the next review" means in I2's harvest.**
*Proposed reading.* It is the interval the game actually schedules. (The
code uses the memory model's stability instead, which is the same only
for reviews at 90% recall; design.md Part D item 8.)

**P4. Memory numbers are measured, never chosen.** *Proposed.* The
memory model uses published population values until the game has its
own players' data, then values fitted to that data. (Today: FSRS-4.5's
defaults, plus our own assumptions of one difficulty for every skill, a
ten-year cap on memory and a 90% ceiling on a lesson's success.)

**P5. Medium and hard are evenly spaced past Easy.** *Proposed reading of
L1's "a scale".* On log time, Medium's edge is as far past Easy's as
Easy's is past par.

**P6. Approximations never change what the player is offered.**
*Proposed.* Every shortcut in the engine's computation (rollout counts,
look-ahead, grids) is accurate enough that the exact computation would
offer the same tasks.
