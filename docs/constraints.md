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

## Lessons, grading and reviews

**L10. Constraint. When a stored problem is posed again, the model's
recall of that problem's answer is below 1/2** (`REMEMBER_BOUND`), which
on FSRS-6 gives `POOL_PROBLEMS` = 16 (note 129 §3). *Agreed* (the locked
"a skill's problems" section of procedure P, plain wording approved
12-07): "The set is large enough that when a problem comes back, the
player is unlikely to remember its answer"; "unlikely" read as less
likely than not.

## Coins

Two quantities the coin items use: **T_end**, the day a player's last
skill is first mastered (its first review rated medium or easy, the
locked mastery section); and **E(t)**, the coins the player has earned by
day t. **C** is the total price of every upgrade and monument.

**C9. Constraint. The coin rules hold through an absence of up to 7
days; a player who plays only once a week is not a design case.** "A
player that plays only once a week should not seriously be considered"
(12-07 03:00). *Agreed.* "if you can guarantee at least 7 days, that's better
than I would actually ask for" (11-27 00:12).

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
