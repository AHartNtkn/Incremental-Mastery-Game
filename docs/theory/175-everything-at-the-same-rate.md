# 175. Everything bought at the same rate

**Now (2027-01-02):** note 176 changes the start and the scale, and the simulated player learns flash cards too, so the
figures of §4 are superseded there.

**Status:** applied in `game/src/core/economy.ts` (Claude, 2027-01-01). Replaces the prices of note 174 (§§3, 4); its
income, things to find and rule for idle time stand. The wording of design.md that says otherwise is put to the project
lead one paragraph at a time.

**What governs.** The project lead, 2027-01-01: prices "would come from how long we want the player to take". For a player
who "buys everything as soon as they can afford it, everything should be purchased at roughly the same rate": when they
have about 90% of the skills they have about 90% of the upgrades and about 90% of the puzzles, and that holds "over the
course of the game".

**§1 The player.** It does every review due, then every lesson open, and buys whatever is affordable at once, the cheapest
first. When it can't pay for a skill, it waits.

**§2 The pace.** The play between one skill and the next is fixed by the lessons and reviews themselves, 905 minutes over
grade 4 at standard times. What the town earns in that play is the budget for the next skill and its share of everything
else. So prices follow the town's earnings, not one growth factor: income rises about 27% a skill early in grade 4 and 12%
to 16% later, which no single factor can follow. A budget must never fall and never add up to more than what was earned by
then; the highest such budgets are the slopes of the greatest convex curve under the earnings. What is earned depends on the
prices, so the two are computed in turn until they agree, which takes about six rounds.

**§3 The split.** Half of each budget is the skill's price and half pays for twelve upgrades, one building's worth. An
upgrade's price rises with every purchase, and its building's twelfth costs 10 times its first. No upgrade costs less
than 1. With monuments the split is in thirds, upgrades weighing as much as puzzles (design.md A8), and with M monuments the
k-th is priced at the budgets around skill N·k/M. Each puzzle opens with the skills it uses, so their shares can only keep
step if the puzzles are spread over the course. Grade 4 has no monuments, so this part is not built.

**§4 The level.** The budgets are scaled to the highest that never leave the typical player waiting, and never leave one
twice as fast waiting more than 5 minutes. The second decides.

Grade 4, simulated:

| Player | Play, minutes | Of it waiting | Longest wait |
|---|---|---|---|
| typical, or three times slower | 905; 2,715 | 0 | 0 |
| twice as fast | 458 | 6 | 4 |
| three times as fast | 342 | 44 | 7 |
| a quarter or half of the upgrades | 905 | 0 | 0 |
| no upgrades | 1,735 | 830 | 54 |
| no reviews | stops at the 19 skills open on day one | | |

Share of upgrades when a share of skills is bought, buying everything at once: 10:10, 25:25, 50:50, 75:75, 90:90. With note
174's prices it was 10:3, 16:10, 25:18, 38:35, and equal from half way on.

**§5 What it can't do.** The upgrades keep step mostly because each building brings twelve of them. A player who keeps up at
the standard pace has coins to spare from about day three, because the level is held down for the fast player.
