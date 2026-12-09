# 170. How a skill's problems are posed on its component

**Status:** answered (Claude, 2026-12-09). Governs: the `interfaces` stage (`interfaces/scripts/package_library.ts`,
`items.json` schema skill-items/2) and what the `durations` stage counts (`procedure/durations.py`).

**Why it was asked.** Note 169 makes each skill's interface one component of the library, built on its own by one
maker, which starts from a problem's givens and records every drop as an own-step or call record. The problems
stage gives each skill its problems with their worked solutions (`solved/`), step by step in the step library's
rules. Three things the game needs are not yet tied to those two: the worked example the game walks a player
through, how often a player without the skill passes a posing (engine/skillfree.ts, note 136, MAX_GUESS), and
how long each run takes (note 44). Each has to be computed from the component and the worked solutions, with
nothing written by hand.

## 1. The constraints

- **(C1)** A worked solution is a list of steps, each a rule applied to inputs (givens, earlier steps' results or
  parts of them, places) with a result; its answer names a step's result or a given.
- **(C2)** A component is a start state on the givens, a set of drops from each state (`moves`), each adding
  records, and a result read off the end state (note 169 §3). A drop into a contained skill's component may need
  the call that starts it first (note 169, "A contained skill is called, not copied").
- **(C3)** One step is one drag (note 169). Whether a step is the player's or the base's is decided step by step
  from its values (P, "Where the graph starts"), and the worked solution tags each base step with its base entry:
  the same rule can be base on small values and the player's on larger ones. A player's step is one where the
  player supplies the result, and a component that works one out itself fails note 163 test 2. A base step is
  carried out by the component on the pieces the player picks, with no result offered to choose; a component may
  carry one out without any drop at all.
- **(C4)** A skill passes a posing when every player's step is right, judged by its rule on the values the player gave
  it, and the end state's answer is the checker's (P, "It must take the skill to pass").
- **(C5)** The skill-free bound is engine/skillfree.ts's `posingRate` over a `Draw`: per problem an answer class
  and a random-play rate g, per class the answers it accepts, and whether an answer sheet is a strategy (note 136).

## 2. What they settle

**The worked example is the worked solution replayed.** From the component's start on a problem's givens, each
step of the first worked solution is the drop that adds exactly one own record with that step's rule, the step's
input values and its result (C1, C2). Where no drop from the current state does that, a drop that adds only a
call record and then a drop inside it may (C2). A base step with no such drop is one the component carries out
itself (C3) and takes no drop. The answer is then stated by the drop that records `ans.state` on the answer,
unless a step already left it stated. The drops taken, one entry per step plus the stating drop, are the
problem's script. A problem whose replay finds no drop for some step, or ends on another answer than the worked
one, cannot be done on its component as the solution does it, and is listed, not posed. Search over the
component's drops replaces any hand-written script, so a change to the component or to the problems changes the
script with it.

**Random play's rate is the product over player's steps of one over the step's options.** At a player's step the player
without the skill picks the inputs and supplies a result. Under C4 the step is judged by its rule on the inputs
the player picked, so only the result can be wrong. The step's options are the distinct results among the drops
from that state that apply the same rule to the same values. Every player's step must be right, and random play picks
each uniformly, so a problem passes at random with probability g = Π 1/options over its player's steps (C5's g). A
player's step with one option is one the component works out itself (C3), and is listed as a note 163 test 2
failure. Base steps contribute nothing: the component carries them out, so they cannot be wrong; a base step with
more than one option is one the component wrongly leaves to the player, and is listed.

**The answer classes are the player's steps' results.** Two problems a single remembered answer passes alike are
those whose player's steps have the same results, since those are all the player supplies (C4). So a problem's class
is the list of its player's steps' results, and each class accepts itself. An answer sheet is always a strategy
(C5): everything a player supplies is a player's step's result, so a remembered list of them passes every problem of
its class, and a skill whose problems all fall in one class is passed by it every time. With the problems' own prerequisites
(`needs`) the `Draw` is complete and `posingRate` gives the bound, at the lesson and over every posable problem;
a skill above MAX_GUESS is listed.

**A problem whose every step is base is not the skill's.** Anything in the base is never taught or checked (P,
"Where the graph starts"), and a problem exercises what the skill adds to its prerequisites ("Made for this
skill"). A worked solution all of whose steps are base on its values (product(a, b)#1 on 5 × 80: 5 × 8 and 4 tens)
adds nothing, and a player with only the base passes it, so the problems stage refuses it, and an occurrence of the
skill among the collected problems that is all base is no case a problem must show.

**A run's drags are its script's drops.** Every drop is one drag (C3), so the commits note 44 prices on a run are
the drops of the problem's script, a call's drop included and a base step without a drop excluded. Each worked
step's reason is still the walk's goal and direction line.

## 3. What is computed

`interfaces/scripts/package_library.ts` writes, per skill with a component: its problems, each one's script, and
its `Draw`; and the findings above. `procedure/durations.py` prices each item's runs in drops of those scripts.

## 4. Open

- The game does not yet run library components. Until it does, a skill's item exists in `items.json` but is not
  posed in the game.
