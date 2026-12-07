# 136. What a player without the skill passes on a scored group

**Status:** resolution (Claude, 2026-12-02), built. Found by playing a
lesson in the browser. Governs: the skill-free pass rate of a posing
(`interfaces/src/engine/skillfree.ts`), group size
(interfaces/scripts/compile_items.ts), G4's skill-free and copy tests
(interfaces/src/engine/gates.ts), the game's draws (`scoredSeeds`,
`groupSize` in game/src/core/problems.ts) and the recording of every
problem a posing shows (game/src/ui/Card.tsx). Open: §5.

**The question.** Note 42's verdict is certified for a scored vote that a
player without the skill passes with probability g ≤ CHANNEL_ERROR = 0.10.
Three bounds held pieces of it, each on one skill-free strategy used
alone: random play ≤ MAX_GUESS (G14, P §7.18 rule 9), copying the worked
example's answers ≤ MAX_GUESS (note 131), and recalling a problem shown
before ≤ MAX_GUESS (note 129 §3). A group (`together`) is passed only when
every member is, so a player can use a different strategy on each member.
Which player does g bound, what is the best skill-free strategy's pass rate
on a group, and what must the build and the game hold so it stays within
the bound?

## 1. What was seen

In a carry-or-not lesson (5 problems per group), the second scored group
held 4 of the first scored group's 5 problems: a grouped item posed at seed
k posed the run of stored problems from k (`groupAt`), and `Card.tsx`
recorded only k as met, so the next least-recalled seed's run overlapped.
Separately, copying the worked example on some members and guessing the
rest passed more than MAX_GUESS on 39 of the 86 grouped items; on
`anchor-pv.decide_no_term`, copying members 1, 3, 4, 5 and guessing member
2 passed 0.28 of the posings. Copying alone passed none, which was all G4
checked.

## 2. The player g bounds

Note 42 Q2 certifies the verdict by bounding, on every history, the error
of the designated vote *given the class*: an absent unit passes with
probability g, an encoded one fails with probability s ("The proof only
needs the designated vote's error bound on each history given the class";
"Even for varying conditional error rates bounded by 0.10 ..."). The class
is the state of the unit, not a behaviour: the certificate holds only if
g bounds the pass rate of *every* player whose unit is absent, whatever
they do. A player reaches the scored items after the worked example and
the practice item in the same interface (Q2 step 1), so every such player
knows the interface. Uniform random play (G14) is one thing an absent
player can do; it is a lower bound on g, not g.

So g bounds the best skill-free strategy of an interface-literate player:
on each member of a posing, any of

- recall of that problem's answer from an earlier showing (the game's
  memory model applied to each problem, note 129 §3), the player knowing
  which members they recall;
- an *answer sheet*: an answer chosen without the skill, for instance the
  worked example's (copying), the commonest answer, or any fixed one;
- random play (G14's rate g₁ for one problem);

mixed freely across members. This needs no ruling: it is what note 42's
certificate states.

## 3. The bound

**The draw.** Let a family's stored problems (seed 0 the bank problem,
seeds 1… its pool) each have an *answer class*: its first stored
solution's results on the steps that are not constant (note 135; a
constant step's result is the unit). A problem *accepts* the answers of
each of its stored solutions. A posing draws each member in turn: its class
uniformly among the classes that still have a problem not in the posing,
then that class's least-recalled problem (an unmet one first, at random
among ties).

**One member.** A player who does not recall a problem knows nothing of its
class beyond the draw (in the model, an unrecalled problem's answer is
not remembered). So a sheet's answer is right on member i with probability
at most

  mᵢ = max over answers a of |{c posable : some problem of c accepts a}| / |posable classes|,

and random play passes it with g₁; the member's skill-free rate is
max(mᵢ, g₁). An answer sheet is not a skill-free strategy where every step
is constant (note 135) or the item is a construction (copying a
construction is doing it, G4); there the rate is g₁.

**The group.** Class draws are independent while no class runs out, and
recall of one problem does not recall another (note 129 §3). A player who
recalls the members in R and answers the rest by sheet or random play
passes with Π_{i∉R} max(mᵢ, g₁), so the best mix passes with

  P(pass) ≤ Πᵢ ( rᵢ + (1 − rᵢ)·max(mᵢ, g₁) ),

rᵢ the member's recall now. A member whose class has run out is drawn from
fewer classes, which mᵢ already counts. The game adds members until the
product is at most MAX_GUESS (`scoredSeeds`).

**Which bound.** The certificate needs g ≤ 0.10, and since 12-07 the posing is held to the same number: `MAX_GUESS` = 1 − DESIRED_RETENTION = 1/10, the project lead's goal (note 154). It bounds the best skill-free strategy computed here, with no reserve; a strategy this model misses is a defect in the model (§5).

**The fresh group.** A posing of n problems no player has met passes with
at most `freshWorst(draw, n)`: the product of the members' rates along the
worst sequence of classes (exact by search where the sequences are few,
otherwise the product over j of the worst rate after any j problems are
used, which is never below it). The item's own group, the worked example's
(`together`), takes n = the fewest with freshWorst ≤ MAX_GUESS
(`freshSize`): the bank problem, then one problem of each next class in
turn. A two-answer decision with both classes well stocked takes 5, as
before. Where no n works, random play alone sizes it, and G4 reports it.

## 4. Built

- `interfaces/src/engine/skillfree.ts`: `memberRate`, `freshWorst`,
  `freshSize`, the one implementation the build, G4 and the game use.
- `compile_items.ts` writes each pooled item's `draw` (classes, accepts,
  g₁, sheet) and its group's seeds (`together_seeds`); `groupAt`, which
  changed one member of a group a copy would pass, is removed, and so are
  repeated members: a problem shown twice in one group is answered the
  same way twice, so it adds nothing against a player who mixes.
- `index_source.ts`: a stored problem is posed alone at its seed; a drawn
  posing compiles exactly the problems drawn (`Item.group`); `Item.one(0)`
  is the bank problem alone, for G4's copy replay.
- G4: the fresh group's skill-free rate at most MAX_GUESS; and the copy
  replay on moves, under the game's draw: the worked example's moves,
  replayed on each stored problem alone, pass a share of the classes, and
  that share to the n at most MAX_GUESS. Items with no pool keep the
  replay over seeds.
- The game: every posing of a pooled item (practice, scored items,
  reviews) is drawn by `scoredSeeds`; the worked example is the item's own
  group. Each member is recorded as met by its own seed, and drawing is
  free of side effects (a posing excludes the card's earlier ones; the
  first practice problem is drawn only when practice starts, so "Skip to
  the ones that count" records none). `groupSize` (the day's minutes)
  prices members past the item's own group as that share of an item.
- Two defects found on the way, fixed: a judged attempt on a drawn group
  was judged by the item's seed-0 judge (it threw on a wrong answer); and
  a finished lesson's state replaced the problems the card had just
  recorded (`App.tsx` now applies it to the state as it stands). Recall
  of a problem met moments ago is clamped at elapsed 0.

**Result.** 115 items are posed as groups (102 before): sizes 2 (66), 3
(22), 4 (2), 5 (25). Gates against the run before: G4 548 pass, 26 fail
(574, 0); G14 564, 10 (574, 0); every other gate unchanged. After note
137 (23 finite steps local, 3 posed whole), G4 and G14 each have 551
pass and 0 fail, of 551 items. In the
browser, a carry-or-not lesson posed a 5-problem worked example, practice
groups and scored groups with no problem repeated while its class had an
unmet one, and recorded every member shown (20 problems after one
lesson).

The 26 G4 failures (before note 137) were decisions whose answer classes hold too few stored
problems (§6). A posing can hold each problem once, so once a small class
is used up the rest of the group is certain for a player who knows the
answers' make-up: no group of these problems holds that player under
MAX_GUESS. They passed G4 before only because groups repeated members or
swapped one; the mixing player passed them at 1/2 then too. The 10 G14
failures are among them: their groups were five copies of two problems,
which uniform random play counts as five guesses and the mixing player as
one.

## 5. Open

- **Small classes.** Where the domain itself is small (§6: a step whose
  whole input is a sign, a truth value or a digit made by the step before
  it), note 137 settles it: recall is the skill there, the best posing is
  the whole domain, and a step that posing cannot hold to the bound is no
  unit (one numeric step, `test.zero`, by its domain on D, note 137 §5).
- **A better draw for small classes.** Drawing the whole class vector
  uniformly among those the class sizes allow is optimal for the sheet
  (1 over their number: classes of 4 and 3 give 25 vectors at n = 5,
  0.04), where the sequential draw cannot meet the bound; but recall of one
  member then tells about another's class, and the product bound no longer
  holds. A bound for that draw with recall is not worked out.
- **Strategies the model does not list.** For a composite skill, a player
  holding every component could try likely orders of them; that is not an
  answer sheet, and only G14 bounds it.
  More generally, any route over the step library that a player without the
  skill can take (copying the card in one fixed place, a held step whose
  result is right on some problems) passes a share of the classes; the route
  search finds them on the skill side and reports the one passing the most as
  `partial` (note 158 §3 item 1). Its share of the posable classes belongs in
  mᵢ beside the answer sheet's; `memberRate` does not include it yet.
- **What the group size shows.** When a class runs out, the size of the
  group depends on the classes drawn, and a player who knew the pool's
  make-up could read something from it. The model's player does not know
  an unrecalled problem's class, so it does not count this.
- **Par for a larger group.** A drawn group larger than the item's own is
  graded against the item's par (`pace.ts`), so its time reads slower.

## 6. Which failures were undersized pools (2026-12-03)

Asked of the 29 items failing G4 after §4: is the problem space that
small, or is the stored pool short (the project lead 12-03 00:19)?

- **Pools short, filled (3 items, now pass).** Two regrouping items: the
  family's draw produced three distinct problems where the domain holds
  hundreds; it now draws a unit pair and a count (note 39 S6), and the
  pool holds 30. One recall step: its harvest stopped after two
  problems, because the Good–Turing stop read a tuple seen in every draw
  as "nothing unseen" (note 128 §2 now counts a tuple once per drawn
  problem and stops on it only after SEEDS + 1 draws); it holds 8.
- **Digit inputs, partly filled (2 items, still fail).** Two tests whose
  whole input is one digit (a remainder, a last digit): the domain is at
  most ten problems and one class holds one or two of them.
- **Finite by the cut (24 items, still fail).** Every other item is a
  decision step whose whole input is a symbol the step before it made: a
  comparison sign (three values), a truth value or pair of them (two or
  four), or one digit (ten). Example: the step after comparing two
  numbers that decides, from the sign alone, whether to keep the one held
  or take the new one: "<" or ">" in, one of two moves out. Its domain is
  two problems, not because it is memorization but because procedure P
  cut it off from the comparison that feeds it. Every such step is a rule
  over a small alphabet whose cases the player must all know, so a player
  who knows the cases' make-up passes at 1/2 per member while the cases
  last. That the skill has two problems is evidence the cut is wrong:
  note 137 makes 23 of these 26 local work of the gates that use them
  and poses 3 as their whole domain.
