# 178. Coins that run low

**Status:** applied in `game/src/core/economy.ts` (Claude, 2027-01-02). Replaces the skill prices of note 177 (§4 and its tables)
and what a find pays in note 175 §5. The upgrade rule of note 177 stands.

**What governs.** The project lead, 2027-01-02, after playing: "I attempted to buy everything, and I was not able to run out of
money, no matter how quickly I bought things. So this does need to be scaled." The lead's guess was that lesson time isn't
counted: "it's not instant, it's a couple minutes". Still in force: having nothing to do after a few tasks is not tolerable.

**§1 The cause.** Lessons were counted, at 1.1 to 5.4 minutes each, and coins do come in during one. But a skill's price was the highest
that never made the typical player wait, even after the shortest lesson, and no price could be above a later one. So the
shortest lessons set the price of every skill before them. Simulated with those prices, a player arrived at the next skill
with 7 times its price (the median over the course), and a skilled one with 3 times. That is what the lead saw.

Two smaller causes. The times were those of a skilled player who makes no mistakes, though reviews were taken as rated Good. And
the 11 things to find paid half a skill each, 5 skills in all, which the simulation left out.

**§2 The player's time.** A problem rated Good takes between `PACE_EASY` and `PACE_GOOD` of its standard time, so the typical player takes
the middle, √(1.50 · 2.20) = 1.82 times the standard (`TYPICAL`). The skilled player takes the standard time.

**§3 Skill prices.** A skill costs half of what the town makes in an average lesson at the standard times (2.9 minutes), at the
income the typical player has when it gets there. The other half, and what reviews bring in, is for the rest. Where the income
dips, neighboring prices share their mean, so prices never fall. Upgrade prices are fitted as in note 177.

**§4 Finds.** Each pays a tenth of the next skill's price, so all 11 come to about one skill.

Grade 4, simulated. "Holds" is what the player has when it gets to the next skill, in that skill's price, the median over the course:

| Player | Holds | Play, minutes | Of it waiting | Longest wait |
|---|---|---|---|---|
| skilled | 1.4 | 1,025 | 45 | 5 |
| typical | 3.0 | 1,784 | 2 | 1 |
| typical, leaves the facts alone | 2.9 | 1,668 | 2 | 1 |
| typical, no upgrades | 3.0 | 2,224 | 443 | 21 |
| no reviews | stops at the 19 skills open on day one | | | |

The typical player holds more because an upgrade costs several skills early on, and it saves up for one. Charging the whole lesson
instead of half brings them to 1.5, but then a skilled player waits 23% of the time and up to 13 minutes.

Share of the upgrades on offer, typical: 8 of 120 with 10 buildings, 41 of 240 with 20, 363 of 720 with 60, 937 of 1,200 with 100.
