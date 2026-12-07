# 161. Coin prices without a reference player

**Status:** open (Claude, 2026-12-07). Governs: the coin schedule (`game/src/core/coin-schedule.ts`,
`coins.ts`). Until it is settled no course has coin prices and the game offers only free workshop openings.

**Why it is open.** The coin numbers were computed by notes 85, 88 and 90 on a reference player: the fastest
member of a class of players, simulated through the course, whose purchase times fixed every price, gate,
level factor and puzzle step. Accepted text has no reference player, so that calculation and the stored
paths it read are removed. This note states what accepted text gives and asks what it determines.

## 1. What accepted text fixes (design.md)

- **Form of a price** (A8 "What coins buy"): an upgrade's price is a function of U, the upgrades bought
  town-wide, and ℓ, the upgrades its own building has. "Waiting is never the best strategy": each purchase
  raises every later price by the same factor, so price(U, ℓ) = g^U·b(ℓ).
- **Count** (A8): twelve upgrades per building.
- **Weight** (A8 "Upgrades weigh as much as puzzles"): with every upgrade bought, the upgrades multiply coin
  income by F_max, the factor all puzzles give when each is solved as well as it can be. The last few of a
  building may add little.
- **Puzzles** (A9): F = 1 + Σ_p B_p multiplies income; B_p grows with the area a puzzle's solutions cover.
- **Monuments** (A9): cost more than ordinary upgrades; "a player who keeps playing can buy the last one
  shortly after mastering the subject's final skill, with roughly the same wait between one monument and
  the next".
- **Income** (economy philosophy, "Two currencies"): coins are a steady real-time income; how well the
  player remembers their skills multiplies what upgrades produce; some upgrades can't be bought until the
  player has learned or reviewed more.
- **Timing** ("Everything pays, and it all lands together"): a player who does everything finishes buying
  at about the time they have mastered every skill and have decent scores on every puzzle; one who skips a
  skill or a puzzle can't buy everything without an unreasonable wait (note 148).
- **Pace** ("Play time doesn't matter"): these rules hold for 15 minutes a day and for several hours.

## 2. The tension a calculation has to resolve

Coins arrive in real time. A 15-minute player takes several times as many days as a three-hour player to
master the course (note 148 §2: about twelvefold). If prices depend only on (U, ℓ):

- **Lands together for the fast player** means the coins the fast player earns by its mastery day just
  cover every price. The slow player earns over many more days and finishes buying long before its
  mastery, unless the knowledge gates hold it back.
- **Gates** ("can't be bought until the player has learned or reviewed more") can hold every player to its
  own learning: if the last upgrades open only at mastery, every player finishes at mastery. But then a
  slow player who skips a puzzle still has coins to spare when the last gate opens, so the leave-one-out
  wall fails for it; the wall works only where income is the binding limit.
- **Income tied to learning** (the amplifier) narrows the gap, since a slow player has fewer buildings and
  lower amplifiers for longer, but does not remove it: its days are still many more.

So the open question is:

**Q.** Find price(U, ℓ) = g^U·b(ℓ), the per-upgrade factors k_ℓ (Π k_ℓ = F_max), the puzzle steps B̄_p, the
gates τ(ℓ) on learning and the monument prices, as functions of the course data alone, such that for every
daily study time from 15 minutes to three hours: (i) a player who does everything finishes buying within a
short time of its mastery day; (ii) one missing any one puzzle, or any one skill, finishes only after an
unreasonable wait, by note 148's measure; (iii) monuments are spaced about evenly to that finish. Or show
that no such choice exists, and which of (i)–(iii) must be weakened, with what each weakening does.

## 3. What would settle it

If (ii) can hold for every pace only when the wall is relative to the player's own time (note 148 §2), then
income has to scale with the player's pace, and the only pace-dependent quantity accepted text lets income
depend on is learning (buildings and memory). A first step is to compute, on the grade 4 course and
FSRS-6, the coins each pace earns by its mastery day under the amplifier income, to see how far apart the
paces are. That is a calculation we can do here; the existence question in Q may need the outside
researchers.
