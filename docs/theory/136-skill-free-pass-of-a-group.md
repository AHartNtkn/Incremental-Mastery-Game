# 136. What a player without the skill passes on a scored group

**Status:** research (Claude, 2026-12-02); in progress. Found by playing a
lesson in the browser (decision-step anchors posed as groups). Governs: the
skill-free pass rate of a scored posing (G4, G14, group size in
interfaces/scripts/compile_items.ts, `scoredSeeds` and the per-problem
memory in game/src/core/problems.ts and game/src/ui/Card.tsx). Update this
line and the index row when it becomes a rule (CLAUDE.md, "How to settle an
open question" step 4).

**The question.** Note 42's verdict is certified for a scored vote that a
player without the skill passes with probability g ≤ CHANNEL_ERROR = 0.10.
Three bounds hold pieces of g, each on one skill-free strategy used alone:
random play ≤ MAX_GUESS (G14, P §7.18 rule 9), copying the worked example's
answers ≤ MAX_GUESS (note 131), and recalling a problem shown before ≤
MAX_GUESS (note 129 §3). A group (`together`) is passed only when every
member is, so a player can use a different strategy on each member. What is
the pass rate of the best skill-free strategy on a group, and what must the
build and the game's draws hold so it stays within g?

## 1. What was seen

In a carry-or-not lesson (5 problems per group), the second scored group
held 4 of the first scored group's 5 problems. Two causes:

- **Members are not remembered.** A grouped item posed at seed k poses the
  run of stored problems from k (`groupAt`). `Card.tsx` records only k as
  met, so the other members are fresh as far as the next draw knows, and
  the next least-recalled seed's run overlaps. Note 129 §3 models each
  problem shown as a memory of its own; recording the posing, not its
  problems, departs from it.
- **Strategies mix per member.** A player who recalls 4 members and
  guesses the fifth (a two-way decision) passes with probability 1/2.

The second holds without any repeat. Copying the example on some members
and guessing the rest, over the stored posings of the 86 grouped items
(members guessed at 1/max(2, distinct answers)), passes more than
MAX_GUESS on 39 of them; on `anchor-pv.decide_no_term` (5 members) copying
members 1, 3, 4, 5 and guessing member 2 passes 0.28 of the posings,
because `groupAt` makes a group differ from the example's in one member,
usually the last ones. Copying alone passes none, which is all G4 checks.

## 2. Open

- The per-member guess rate an informed player faces: G14 counts uniform
  random moves, under which choosing the operand is part of the guess
  (`anchor-fac.decide_stop` counts 8 responses per member); a player who
  knows the interface but not the skill picks the member's own given and
  guesses only the decision (1/2). Which adversary note 42's g bounds
  decides the per-member rate.
- The bound on a mixed strategy: each member is passed by recall, by copy
  or by a guess, the player knowing which members they recall but not
  which the copy gets right. Candidate: the pass rate of the best
  answer-blind sheet, max over S of the mean over posings of
  Π_{i∈S}[copy right on i]·Π_{i∉S} g_i, with recalled members passing,
  held to g.
- The draw: members recorded as met one by one, and a scored posing built
  from the least-recalled problems (note 129 §3) rather than a run from one
  seed, with the group's members chosen so the bound above holds.
