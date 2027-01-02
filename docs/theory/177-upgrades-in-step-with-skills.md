# 177. Upgrades in step with skills

**Status:** applied in `game/src/core/economy.ts` (Claude, 2027-01-02). Replaces §§1, 3 and 4 of note 175 and the prices of note
176 §§3, 4. The income, the scale and the start stand.

**Now:** note 178 replaces the skill prices (§4) and the figures.

**What governs.** The project lead, 2027-01-02, after playing: "upgrades are WAY too cheap. You can afford all of them essentially the
instant you buy a building. I think, generally, the percentage of upgrade you should be able to afford should be proportional to
the percentage of skills you've unlocked. Early on, you should only be able to afford a few upgrades." Note 175 counted upgrades
against all in the game, and only buildings that stand can be upgraded, so equal shares meant every building full at once.

**§1 The target.** With n of N skills, the player has n/N of the 12n upgrades on offer: 12n²/N in all. The J-th is due at
n = √(JN/12), and the first half-way to the second skill, as a part of an upgrade can't be bought.

**§2 The player.** It does every review due, then everything there is to learn, and spends what is left on upgrades, down to nothing.
A player who bought the cheapest thing first would put lessons behind a long row of small upgrades late in the course.

**§3 Upgrade prices.** What the typical player has earned and not spent on learning by the time an upgrade is due has to have paid
for it and those before it. The prices are the slopes of the greatest convex curve under those amounts, as in note 175 §2,
so they never fall. A building's twelfth costs 10 times its first, as before.

**§4 Skill prices.** Half of what the fast player earns between two skills, as before. Then each price that keeps a player waiting is
lowered by itself: 15 seconds for the typical player, 5 minutes for one twice as fast or one who leaves the cards alone. One
scale for the whole course, as in note 175, would let the tightest place late in the course make every skill cheap. All of these
depend on each other and are computed in turn.

Grade 4, simulated:

| Buildings | 1 | 5 | 10 | 20 | 40 | 60 | 80 | 100 | 119 |
|---|---|---|---|---|---|---|---|---|---|
| Share of the skills | 1% | 4% | 8% | 17% | 33% | 50% | 67% | 83% | 99% |
| Upgrades, typical | 1 of 12 | 3 of 60 | 8 of 120 | 40 of 240 | 169 of 480 | 365 of 720 | 618 of 960 | 943 of 1,200 | 1,416 of 1,428 |
| Share of those on offer | 8% | 5% | 7% | 17% | 35% | 51% | 64% | 79% | 99% |

| Player | Play, minutes | Of it waiting | Longest wait |
|---|---|---|---|
| typical | 983 | 2 | 1 |
| twice as fast | 502 | 12 | 3 |
| three times as fast | 362 | 38 | 4 |
| no upgrades | 1,098 | 117 | 27 |
| no reviews | stops at the 19 skills open on day one | | |

A card costs about 3 coins at the start, the second skill 147, and the first upgrade 740, after about 12 minutes.

**§5 What it costs.** With few upgrades early on, a player can't be made to need them early on. One who never buys any waits
11% of the time, where note 175's prices made it over half.
