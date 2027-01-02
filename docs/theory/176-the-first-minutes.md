# 176. The first minutes

**Status:** applied in `game/src/core/economy.ts`, `cards.ts`, `game.ts` and `game/src/ui/Tutorial.tsx` (Claude, 2027-01-02).
Replaces the start and the first-lesson end of the scale in note 175. Its pricing rule stands.

**What governs.** The project lead, 2027-01-02: "a short tutorial (the game isn't that complicated, so only explain the minimum
that's needed to know) and after this short tutorial, the player gets one gold. The first flash card/fact unlock could cost
one gold." Still in force: being unable to do anything after a few simple tasks is not tolerable (2027-01-01).

**§1 The order.** A new player has no coins. The tutorial is one page, and ending it pays 1 coin, which buys exactly one
flash card. So cards have to be open to a new player: a card is offered as soon as a skill that uses its fact could be
taught, where before, a fact that a skill works out waited for that skill. Grade 4 opens with 41 cards, the sums first.

**§2 The first coins.** A card costs its fraction of a skill (1/47), so a first card at 1 coin makes the first skill cost 47.
The first card makes 10 coins a minute, one every 6 seconds, so the next card is affordable about as soon as the player looks
for it. This replaces the first building making 1 a minute; a building makes 47 times a card, and the end stays at a billion
a minute.

**§3 What the prices count.** The simulated player of note 175 now learns the cards too, before the skills since they are cheaper,
and reviews them. In a course with no card open at the start, the first skill costs the coin.

Grade 4, simulated: the only wait of the typical player in the whole course is the 6 seconds before the second card. A player who
wants a skill at once can pay for it after about 8 cards, 2 minutes in. One who buys everything in order learns all 41 cards
first and takes the first skill after 15 minutes. Skills and upgrades keep equal shares all through (10:10, 25:25, 50:50,
90:90). Twice as fast: 20 minutes of waiting over the course, 6 at most at a time. No upgrades: 1,416. The facts run ahead
of both, 45% of them by the end of day one, since they are small and most of the sums are open at once.
