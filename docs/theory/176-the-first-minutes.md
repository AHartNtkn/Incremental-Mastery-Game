# 176. The first minutes

**Status:** applied in `game/src/core/economy.ts`, `cards.ts`, `game.ts` and `game/src/ui/Tutorial.tsx` (Claude, 2027-01-02).
Replaces the start and the first-lesson end of the scale in note 175. Its pricing rule stands.

**Now:** note 177 replaces the prices of §§3, 4.

**What governs.** The project lead, 2027-01-02: "a short tutorial (the game isn't that complicated, so only explain the minimum
that's needed to know) and after this short tutorial, the player gets one gold." Then, on a first version whose coin bought a
flash card: "Minimal doesn't mean extremely dense, we can unpack this to be more accessible"; "I was assuming there were already
things to memorize at the beginning? If not, then we can make the first purchase a skill instead. But, conceptually, it makes
sense for flash cards to be very cheap and rapid to buy early on." Still in force: being unable to do anything after a few simple
tasks is not tolerable (2027-01-01).

**§1 The order.** Nothing needs memorizing at the start of grade 4: its sums are facts that a skill works out, and a card for
one opens once that skill is learned. So the coin buys a skill. To "get the
ball rolling quicker" (the project lead, 2027-01-02), a new player is offered only skills that open flash cards by themselves
and build on nothing (`starters` in `economy.ts`). Grade 4 has two: "Count on" and "Put the larger number first". Each works the
same 36 sums out, so either opens all their cards. In a subject with no such skill, every skill that builds on nothing is offered.

The other skills open when the first building stands, minutes later: by then there are cards to buy, and the building earns. A
player who fails a first lesson gets the coin back for another of these skills, and for any open skill once they have all
been failed that day. No card is offered before the first building.

In a subject whose flash cards a beginner can start with, the first purchase is a card (the project lead, 2027-01-02: "for dags
with flash cards, those should be where the player starts"). No subject has any yet, so the code only starts with a skill. Grade 4's
five cards that wait for no skill name four-sided shapes in terms of parallel sides, which a beginner may not know.

**§2 The tutorial.** It is read when it is needed. Before the first lesson, three pages: a book is a lesson; a lesson becomes a
building, which earns coins; here is a coin. Once the first building stands, two: what to buy for it, and flash cards. Once the
first review is due, one. Each page explains one thing next to its picture.

**§3 The first coins.** The first skill costs 1 coin and the first building makes 60 a minute, one a second. Later prices follow
note 175, with a floor that keeps any card from costing less than 1 coin. The second skill costs 904 coins and a card about 20,
so a card takes 20 seconds of earning without upgrades and under 2 with them.

**§4 What the prices count.** The simulated player of note 175 learns the cards too, before the skills since they are cheaper, and
reviews them.

Grade 4, simulated: the typical player waits 0.1 minutes in the whole course. After the first skill they learn the 41 open cards and
take the second skill at 16.1 minutes; one who leaves the cards alone takes it at 6.2, and doesn't wait either. Skills and
upgrades keep equal shares all through (10:10, 25:25, 50:50, 90:90). Twice as fast: 41 minutes of waiting over the course, 8
at most at a time. No upgrades: 1,816.
