# The constraints the design is computed from

**What this file is.** Each item here is a condition the game must meet:
on a quantity the game computes, or on what the game does. Every mechanism
and number in the game is either one of these or is computed from them by
a result in [`design.md`](design.md) Part R. The locked philosophy
sections (listed in [`CLAUDE.md`](../CLAUDE.md)) are agreed too and are not
repeated here.

Rules about how we work are not constraints, because nothing can be
calculated from them. They live with the procedures (the project lead,
12-07 02:51: "' No published number is trusted because it is published'
isn't something we can use to calculate"). What moved out on 12-07:

- the scheduler is derived, not copied (old K2): his words are in
  design.md A6. Since 12-07 the scheduler is FSRS-6's own (K3);
- nothing a deeper principle determines gets its own decision (old K4),
  no published number is trusted for being published (old K5), numbers
  are calculated and never typed (old N1), and a free number gets a
  proposed goal (old N2): the locked "how decisions are made" section and
  CLAUDE.md's rulings 9 and the rulings list;
- how a constraint is put to him: CLAUDE.md, "Repo conventions";
- the table of memory-model numbers: design.md Part B, "Memory-model
  numbers".

**How to read it.** Each item is either a **Constraint** (it binds) or an
**Example** (an illustration he gave; it does not bind). Each is stated
in our words, as a condition on named quantities where it can be, then
sourced to his own words with the date and time (UTC). *Agreed* means he
said it or picked it. A value resting on anything not agreed is listed in
design.md Part B as having no derivation, and is provisional in the code.

---

## Learning and memory

**K1. Constraint. A review can be started only when it is due (K3);
there is no way to review a skill early.** *Agreed*; his reading, 12-07
03:00 ("1. A"). Source: "It's very
important that the player doesn't have full control over when reviews
are available" (11-23 20:48).

**K3. Constraint. A skill's review is due when FSRS-6 predicts its
recall has fallen to 0.9.** A unit last practised on day t₀ with
stability S is due on every day t ≥ t₀ + I(S), where I(S) is FSRS-6's
interval at desired retention 0.9, rounded to whole days, at least 1 and
at most 36,500 (fsrs 6.3.4's defaults). The player does any number of the
due reviews, including none; nothing of ours changes the schedule, and a
player who does fewer bears the cost. *Agreed* with FSRS's published
defaults (12-06 23:28), confirmed 12-07 02:30 and 02:32 ("FSRS already
had a default that I had already approved"); "if a player wants to
handicap themselves by not reviewing everything, I don't see why we need
to fuck up our own design to compensate" (12-07 02:26).

## Lessons, grading and reviews

**L1. Constraint. A lesson or review item is rated by its time t against
par, the time its intended solution should take, computed from the
solution trace by one standard procedure.** Undo does not give time
back. Easy is t ≤ r·par, with one multiple r for every problem; on a log
scale Medium's upper edge is as far past Easy's as Easy's is past par
(t ≤ r²·par); Hard is past that. *Agreed*; one r for every problem and par
by a standard procedure are his reading, 12-07 03:00 ("2. B, though there
should be a standard procedure for calculating par from a specified
solution trace so this is meaningful"). Par is the Keystroke-Level Model's prediction of the
intended solution, and a skilled, error-free run is rated Easy with
probability 0.9 (his choice of goal, 12-07 03:07), which with the KLM's
published variability gives r ≈ 1.50 (note 155). "the speed and the efficiency with which a
player does a particular lesson should be used to calculate how well they
did, mapping onto analogs of, easy, medium, and hard Anki ratings ... If
they get within a small multiple of that, or better, it's considered easy
... the usage of undo ... wouldn't undo the amount of time that's taken"
(12-01 19:07); the log-scale spacing: "yes, I can accept that" (12-06
23:21).

**L2. Constraint. Every scored item credits or blames each skill whose
part it exercises, on a failed lesson too.** *Agreed.* "we can
distribute blame across the different skill interfaces, indicating which
things the player is actually weak on" (11-24 23:21); "if you fail a
particular lesson, that should act as negative assignment for sub-skills
as well" (12-01 19:02).

**L3. Constraint. A failing lesson ends for the day.** It ends at two
wrong scored problems or three wrong answers in all (the locked mastery
section), and can be taken again on a later day. *Agreed.* "it actually
does make sense to end a lesson after a certain amount of tries ... a bad
idea to give a player infinite retries" (12-01 19:02). **Example:** "we
can copy what Math Academy does" (same message): the source of the count,
not a rule to copy Math Academy elsewhere.

**L4. Constraint. A retry poses a different problem from the one it
retries.** *Agreed.* "I don't think a retry should repeat the same
problem" (12-02 03:00).

**L5. Constraint. No limit on lessons per day.** Every lesson whose
prerequisites are mastered is offered, in no order. *Agreed.* "The
student should be allowed to do as many lessons as they want per day"
(12-01 18:41); "They should appear when they are available; we should not
model order" (12-07 02:37).

**L6. Constraint. Buying a skill starts its lesson at once.** *Agreed.*
"I think it makes sense that buying immediately starts the initial lesson
tutorial" (12-02 02:42).

**L7. Constraint. An overdue review is rated like any other.** Its rating
comes from the player's performance alone, and FSRS-6 is updated with the
days actually elapsed; lateness earns no leniency. *Agreed.* "should
overdue reviews be scored honestly or gently? I think the answer is
honestly" (11-23 21:08).

**L8. Constraint. A player may skip a lesson's worked example and
practice and go straight to its scored problems.** Passing that way also
counts as mastery (the locked mastery section). *Agreed.* "if the player
encounters a skill that they've already mastered, they can quickly go
through the instructions by actually just solving it very quickly"
(11-24 23:18).

**L9. Constraint. A player without the skill passes a scored problem with
probability at most 1 − 0.9 = 1/10** (`MAX_GUESS`), whatever strategy
they use: random play, an answer chosen without the skill, or a
remembered answer. A drag that allows more is redesigned. *Agreed.* "how
likely is randomized input actually going to solve the problem? And if it
has a very high likelihood ... the interactable ... needs to be
redesigned" (12-01 18:18); the rate: he chose "1 in 10, matching FSRS's
90%" (12-07 02:49; note 154).

**L10. Constraint. When a stored problem is posed again, the model's
recall of that problem's answer is below 1/2** (`REMEMBER_BOUND`), which
on FSRS-6 gives `POOL_PROBLEMS` = 16 (note 129 §3). *Agreed* (the locked
"a skill's problems" section of procedure P, plain wording approved
12-07): "The set is large enough that when a problem comes back, the
player is unlikely to remember its answer"; "unlikely" read as less
likely than not.

## Inspiration (the learning currency)

**I1. Constraint. Each building accrues inspiration, which the player
must collect by returning; accrual stops at a cap.** Study (lessons and
reviews) sets the rate (I2, I3). *Agreed.* "you would have a grow and
harvest mechanism" (11-26 19:41); "A capped harvest is a very good
compromise. It prevents runaway from just waiting ... Having a cap so
that the player has to return to harvest negates that" (11-24 17:35).

**I2. Constraint. A building's rate is proportional to ln(1 + I),** I the
days until its next review as FSRS-6 schedules it (K3). *Agreed.* "the
amount you get per harvest should be explicitly tied to the amount of
time until the next review. So that the longer the time, the more you
harvest" (11-24 17:39); log(1 + I) was his pick on a decision card (11-24
18:37); I is the interval the game actually schedules: "Yes? I don't know
what the alternative interpretation would be" (12-06 23:21). The code
still uses ln(1 + S) (design.md Part D item 8).

**I3. Constraint. A review rated better raises its building's rate, and a
failed review lowers it.** *Agreed.* "reviews should be treated
as kind of upgrades that increase the rate ... Failed reviews could
actually do the opposite" (11-24 17:39). **Example:** "a fast player does
actually have 3 times the rate as the slow player" (11-24 16:47), an
illustration of the effect, not a ratio to meet.

**I4. Constraint. Inspiration ripens on a timer, not on the player's
visits.** What a lesson or review earns comes in at a steady rate over one
town-wide window W of about a day from the moment it is earned, each on
its own timer, so harvests are not synced; what has come in waits, with
no cap, until the player collects it (the cap is each award's own total,
I1). W = 1 day (`ripenDays`). His correction, 12-07 03:00: "Ripening is
based on a timer, not based on when visits happen. There's no guarantee
harvests will be synced." *Agreed.* "I'll accept your recommendation" (11-24 17:39), on one
town-wide window of about a day.

**I5. Constraint. A failed lesson earns no inspiration.** *Agreed.* "We
can accept that as a design decision" (11-24 19:40).

**I6. Constraint. The player buys skills and chooses which; when several
are available, not all need be affordable.** When one is affordable is
I10's rule, which replaced his 11-23 wording ("This quote has been
superseded by many conversations", 12-07 03:00). *Agreed.* "it is
actually important that players have to purchase the topics" (11-23
21:00); "Them picking what to build when there are multiple options is
natural" (11-24 19:55); "if they idled long enough to harvest enough to
pay for all available lessons, the price on all the other lessons would
jump after the first purchase so they are no longer all affordable"
(12-01 20:47).

**I7. Constraint. After n skills bought, the next costs P₁·qⁿ, one
multiplier q for the whole town; banked inspiration has no cap.**
*Agreed.* "The exponential curve should be what discourages idle behavior
... idling without buying anything costs a LOT in terms of opportunity
cost" (12-01 20:47).

**I8. Constraint. q is computed from the course, so prices span the same
range (I9) whether it has tens or thousands of skills.** *Agreed.* "there
will be hundreds of buildings for full games, maybe even thousands.
1.5^200 is ALREADY more than 10^35. So this would simply grow way too
fast" (12-02 00:49), answered in the same message by I9's fixed range.

**I9. Constraint. The first lesson earns 1, and the day after every skill
is mastered harvests 10⁹** (`END_HARVEST`). "Mastered" is the locked
mastery section's: a problem solved correctly, unaided and rated medium or
easy, on a review on a later day (or in a lesson whose teaching was
skipped), with no review failed since. *Agreed.* "What if we set a
specific rate by the time the game ends? Like ~a billion inspiration per
day?" (12-02 00:49); "Let's make the first be 1. Let's use the full scale
... Assuming everything is mastered, what would you harvest the next
day?" (12-02 00:56); "10 years is an INSANE requirement for mastery"
(12-06 23:30).

**I10. Constraint. The first lesson is free; the starting fund buys the
first several skills back to back; after that, one lesson's harvest pays
for the next skill (option B).** design.md reads "the first 5 or so" as
six skills (`RAMP_SKILLS`). *Agreed.* "allowing the first lesson to be
free, and the first 5 or so reward enough to unlock the next lesson"
(12-02 00:49); "Let's do it B" (12-02 02:04).

**I11. Constraint. A failed first attempt refunds nothing.** *Agreed.*
"None. The player should feel the cost" (12-02 00:49).

**I12. Constraint. No mechanism takes the player's daily playtime as an
input.** Prices, rates, schedules and walls are the same function of what
the player has done whether they play 15 minutes or hours a day.
*Agreed.* "how do we make sure that it doesn't matter if the person
spends 15 minutes or an hour or more each day?" (12-01 20:18); "asking
about daily play time in the first place was a mistake" (12-02 00:56);
"This is entirely player choice, and if a player wants to handicap
themselves by not reviewing everything, I don't see why we need to fuck
up our own design to compensate" (12-07 02:26).

## Coins

Two quantities the coin items use: **T_end**, the day a player's last
skill is first mastered (its first review rated medium or easy, the
locked mastery section); and **E(t)**, the coins the player has earned by
day t. **C** is the total price of every upgrade and monument.

**C1. Constraint. Coins accrue continuously in real time; there is no
harvest, and no lesson or review pays coins directly.** Town income is
F·Σ (each building's coin rate), F from Z2; reviews change a building's
coin rate (C11) without paying coins. *Agreed.* "it would
make sense not to use bubbles and harvesting for the secondary currency
... You can just have a real-time game" (11-26 19:26); "The secondary
currency has nothing to do with lessons" (12-01 20:24).

**C2. Constraint. A building's next upgrade level opens only once its
skill passes a learning threshold, reached by a lesson or a review; and
learning multiplies coin income.** The threshold's form is open (ask
126). *Agreed.* "ensure that all upgrades related to this secondary
currency always end up bottoming out at some point, requiring learning
or reviewing in order to get past that threshold" (11-26 19:00); "having
it be tied to something that amplifies upgrades, that makes more sense
... I approve of it" (11-26 19:49).

**C3. Constraint. 12 upgrade levels per building, bought in any order.**
"About a dozen" read as 12. *Agreed.* "a dozen minor upgrades per
building is reasonable?" (11-27 00:33); "it's the number of upgrades that
matter, mechanically" (11-27 00:36).

**C4. Constraint. The j-th upgrade bought costs θ·g^U, U the number of
upgrades bought town-wide before it, one g for the town** (monuments are
priced by Z3). **Example:** "several" upgrades of a new building
affordable at once is what the town-wide multiplier gives, not a number
to meet (his reading, 12-07 03:00, "6. A"). *Agreed.* "a uniform cost
multiplier for subsequent upgrades based on what's already been
purchased" (11-26 22:07); "when I buy a new building, I should be able
to immediately buy several of its upgrades" (11-26 22:20).

**C5. Constraint. Every player who masters every skill and completes every
puzzle can buy everything soon after T_end, and no player can before T_end
without an unreasonable wait:** C ≤ E(T_end + w), w = 7 days (his reading, 12-07 03:00,
"7. A"), and the second half the C6 kind of wait. *Agreed.* "around the time that the player finishes
mastering all of the skills ... it shouldn't take that long to finish
buying all of the upgrades" (11-26 22:20); "you generally cannot purchase
everything before them, not without waiting an exceptionally long period
of time" (11-27 00:20).

**C6. Constraint. A player who leaves out one puzzle or one skill cannot
buy everything without an unreasonable wait:** (1 − δ_p)·E(T_end + W) < C,
W the unreasonable wait, set by a defined method (note 148). A missing
skill bites through its building's top level (C2). **Example:** a month
(12-07 00:06). *Agreed.* "Completing every puzzle but [one] and mastering
every skill but one shouldn't be sufficient for everything (without
waiting an unreasonable amount of time)" (11-27 00:31); "We're not
looking for a hard wall. We're looking for an unreasonable wall" (12-03
01:59).

**C7. Constraint. In the limit the upgrades multiply income as much as
the puzzles: k¹¹ = F_max, with k the factor per level; the last few
levels add little.** *Agreed.* "the minor upgrades are of equal
importance to the puzzles" (11-27 00:20); "The last few can contribute
marginally" (11-27 00:33).

**C8. Constraint. In every state, some purchase, affordable now or
later, raises coin income.** *Agreed.* "there's always some incentive to
build them up ... regardless of what state they might be in" (11-26
21:42).

**C9. Constraint. The coin rules hold through an absence of up to 7
days; a player who plays only once a week is not a design case.** "A
player that plays only once a week should not seriously be considered"
(12-07 03:00). *Agreed.* "if you can guarantee at least 7 days, that's better
than I would actually ask for" (11-27 00:12).

**C10. Constraint. Every coin number is a function of the course data
alone, never of a stand-in player.** *Agreed.* "the coin economy ... has
to be calculated from the town data model" (11-30 18:03); "there is no
reference anywhere. That completely undermines the entire philosophy
here" (12-02 00:25).

**C11. Constraint. A passed review raises its building's coin rate, and
a poor one lowers it again;** the raise lasts only while reviews keep it.
*Agreed*; the coin rate and "not permanent" are his reading, 12-07 03:00
("5. A, except it's not permanent, it could be undone with poor review
performances"). Source: "it is actually important that reviews earn something. And
what they earn it makes sense that it would be permanent upgrades to the
rate at which a building earns. And at the same time, if you do poorly,
it should punish that rate, right? That is actually an intended
mechanic" (12-06 23:57).

## Puzzles and monuments

**Z1. Constraint. A puzzle's bonus B_p is computed from the region its
solutions dominate, shown as a radial chart.** *Agreed.* "I'm actually
perfectly fine with that. That's intuitive and fairly easily viewable"
(12-01 20:02).

**Z2. Constraint. F = 1 + Σ B_p multiplies all coin income.** Ours, not
his: the equal shares B̄_p = (F_max − 1)/P. *Agreed.* "the multipliers
from all of the different problems add together, but it's a fixed
multiplier over the coin economy ... We want them to be the best
upgrades possible" (11-26 22:10).

**Z3. Constraint. One puzzle per monument; a monument costs more than any
upgrade open when it opens, and at most what one return earns.** A
return is one visit to the game; what one return earns is open (note 148
§5). **Example:** one day's income: he picked it on 12-07 02:49 and then
said "'a days income' was a gut estimate, not a constraint" (02:49).
*Agreed.* "'it's puzzles' should be one per monument" (11-27 00:43); "It
should be more expensive than a basic upgrade ... the player should be
able to get one per gameplay session, if they desire. But it should be a
meaningful cost" (11-27 01:09).

**Z4. Constraint. Puzzles are generated, with no cap on attempts, until
there are P distinct, good ones.** *Agreed.* "It's to generate puzzles
until you have enough distinct and high quality puzzles" (12-03 01:38).

**Z5. Constraint. P is a function of the course.** Ours: P is the most
the leave-one-out wall (C6) allows (note 142). *Agreed.* "The number of
puzzles should be set by the total number of skills. Like that's already
determined from past constraints" (12-06 23:09).

## The engine

**N3. Constraint. Any approximation in computing what the player is
offered gives the same offer as the exact computation.** *Agreed.*
"Correct" (12-06 23:21).
