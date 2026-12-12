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
- **(C4)** Intermediate steps are never judged right or wrong; only the final submission passes or fails,
  when the end state's result is accepted by what the problem asks for (design.md, "Blame and credit go to
  the right skill"; interfaces/README.md, "Components work on any values").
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

**Random play's rate is measured against the end-state acceptance, not per-step verdicts.** Under C4, no
intermediate step fails an attempt—only final submission does. A component's player steps still expose what a
player supplies: at a player's step along the worked script, the distinct results offered by drops applying the
same rule to the same values are that step's options. A player's step with only one option is one the component
works out itself (C3), and is listed as a note 163 test 2 failure; a base step with more than one option is one
the component wrongly leaves to the player, and is listed. Because intermediate steps are never judged, a random
player who submits an end state passes whenever that submitted end state is accepted by the checker—so `Π 1/options`
along the worked script is exact only when every step on the script uniquely determines an accepted end state;
where multiple routes or end states pass, random play's true rate is the probability that a skill-free policy
submits an accepted end state (§4).

**The answer classes are the accepted end states.** Under C4, two problems that one remembered answer passes alike
are those whose accepted end states (or the submitted answer pieces) coincide—not those with matching intermediate
step lists, since intermediate steps are not checked. With the problems' own prerequisites (`needs`) the `Draw` is
complete and `posingRate` gives the bound, at the lesson and over every posable problem; a skill above MAX_GUESS
is listed.

**A problem whose every step is base is not the skill's.** Anything in the base is never taught or checked (P,
"Where the graph starts"), and a problem exercises what the skill adds to its prerequisites ("Made for this
skill"). A worked solution all of whose steps are base on its values (multiply on 5 × 80: 5 × 8 and 4 tens)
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
- **Exact skill-free pass rate under final-submission-only judging:** `package_library.ts` currently computes `g`
  as `Π 1/options` over own steps along the worked script and keys answer classes by own-step results; once
  components have multiple routes or accepted end states, both must be computed over the component's reachable
  submitted end states instead.
