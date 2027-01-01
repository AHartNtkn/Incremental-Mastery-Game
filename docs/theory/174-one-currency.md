# 174. One currency

**Now (2027-01-01):** note 175 replaces the prices of §§3 and 4.

**Status:** applied in `game/src/core/economy.ts`, `coins.ts` and `game.ts` (Claude, 2027-01-01). Replaces note 173
(inspiration), and the upgrade prices, gates and multipliers of note 161. Monument prices and puzzle bonuses stay open
there. The wording of design.md that still describes two currencies is put to the project lead one paragraph at a time.

**What governs.** The project lead, 2027-01-01: reviews "contribute essentially nothing"; "allowing everything to be
unlocked with little to no gating isn't that great. We want a gate that forces some interaction, which is primarily
done with the regular currency"; "abandon inspiration and just have one currency"; "the first time one of the clickable
interactions happens, a small bonus can be given". Still in force from before: no play, no income; no cap on income while
playing; a few skills can be unlocked at the start; being unable to do anything after a few tasks is not tolerable.

**§1 Income.** With b buildings built, building i makes F · (1 + ℓ_i) · s·q^b·ln(1 + I_i) coins a minute of play: I_i its
skill's review interval in days, ℓ_i its upgrades, F the puzzles' factor. It makes nothing while its review is due. So a
day starts with the buildings whose reviews are due stopped, and each review done restarts one at a higher rate. Learned
flash cards do the same at their fraction of a skill. There is nothing to collect. Play is the page on screen and touched in
the last `TUNING.idleMinutes`.

**§2 The scale.** The first building makes 1 a minute. All of them, each just mastered and with every upgrade, make a
billion a minute. These two fix s and q.

**§3 Upgrades.** Each adds what the building makes by itself, so they add up and never compound. The price is
U·g^J·h^ℓ, J the upgrades and monuments bought, ℓ the building's own. A first upgrade pays for itself in 10 minutes and a
building's twelfth in 300, about a third of the course's play: U = 10 and h = 30^(1/11). Shorter paybacks let the typical
player finish every upgrade the day its building is built, and coins then pile up. g = q^(1/12): twelve purchases raise prices
as much as one more building raises what every upgrade adds, so paybacks are the same early and late.

**§4 Skill prices.** The skill after n purchases costs P₁·r^n, the first free. The start buys the R skills a typical
player takes in the first 10 minutes. The typical player does every review due, then every lesson open, and buys the
upgrade that pays back soonest when it can still pay for the next skill, or when that upgrade earns its price back within
a lesson. P₁ and r give the highest price line, in the mean of its logarithm, that never leaves that player short. For a
small r the first day holds the line down, for a large one the last skills do, and the best r is where they meet.

Grade 4: q 1.112, r 1.199, P₁ 4.84, start 43 coins for R = 6 skills, U 10, g 1.0089, h 1.362. Simulated over the course
(905 minutes of play for the typical player):

| Player | Minutes waited |
|---|---|
| typical; three times slower; half the upgrades | 0 |
| twice as fast | 2 |
| a quarter of the upgrades | 70 |
| no upgrades | 1,246 |
| no reviews | stops at the 19 skills open on day one |

When it buys a skill, the typical player holds enough for one or two of the up to 19 open on day one, and about a quarter of
those open on day two. From day four on it can usually buy all that are open, because its income jumps faster than one
geometric line can follow without stopping it at the end of the course.

**§5 Things to find.** Each hidden thing in town pays once, half the next skill's price at that moment. The 11 of them
together pay for about five skills of 120.
