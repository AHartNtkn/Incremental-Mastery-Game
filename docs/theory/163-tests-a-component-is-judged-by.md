# 163. The tests a component is judged by

**Status:** answered (Claude, 2026-12-08). Governs: how any component is judged against the interfaces
rules. It prescribes no way of presenting any subject matter: how a subject's objects look and move is the
designers' choice, and this note gives only the general tests a design is judged by.

**Why it was asked.** The types stage gives 92 of grade 4's 143 step types a field: a box the player writes
the step's result into and commits with Enter. 49 more drop their inputs onto a chip labelled with an
option, and one onto a board of the type's possible results. The packager now lists the 202 of 280
skills whose problems answer through a field. Those components follow the resolution of problem 38
(archive/38-hands-on-task-answer.md, "Result": "A typed answer is appropriate when it realizes the
required act and no better eligible assignment under the drag default is available"). Accepted text says
otherwise, so this note works out, from the accepted text alone, the tests any component must pass, and
replaces that sentence of the resolution for this game (§2).

## 1. The constraints

From interfaces/README.md and P, as accepted:

- **(R1)** "No interface ever performs a step that is a skill, so every step a learner must master is one
  the learner performs."
- **(R2)** "There's no text box." "No prompt with a blank to fill, no answer to type or pick from a list.
  Every problem is something the player builds or carries out with the pieces on the screen, and the end
  state they reach is their answer. Multiple choice is one thing this rules out, not the only one."
- **(R3)** "Every drag is one step." "Every step is a move on the screen, and the state of the pieces shows
  what happened. Text explains only what the pieces can't."
- **(R4)** "Components work on any values. A component applies its rules to whatever values the problem and
  the player give it, and only the final submission is judged against what the problem asks for, never
  against a stored solution."
- **(R5)** P step 5, rule 1: "A move does exactly what the skill's rule does to whatever it's given. No legal
  move is blocked or judged right or wrong; it simply leaves whatever state it produces." Rule 2: no drop
  targets that only accept the right piece, no colouring by correctness, no previews of results. Rule 3: what
  the player must work out starts out not worked out. Rule 4: among designs that follow these rules, the one
  guessing beats least.
- **(R6)** "A skill's component goes wherever the skill goes": a called skill's component sits inside the
  calling skill's interface, and the player does that step there.
- **(R7)** design.md, "How rarely guessing can pass": at most 1 time in 10, whatever the player tries.

## 2. What the constraints settle, for any subject

**The player supplies what can be wrong (R1).** For a step with inputs x and rule f, if the interface
showed f(x) after a move whose only content is "apply this step to x", it would perform the step. So in
every component, whatever distinguishes a valid final result from other results comes from the player.

**R5 rule 1 on that reading.** "Whatever it's given" includes what the player supplies. A move takes the
pieces the player chose and what the player did with them, and the component carries out the
consequence by its rules (R4), without blocking or judging the move.

**An answer handed over is ruled out (R2).** A component fails if its end state is a result the player
worked out somewhere else and then put into the interface: a place that exists only to receive a result,
or a set of targets or options made from the step's possible results. The test is independent of how the
place or the options look and of how they are filled (keys, tiles, a drag). This replaces, for this
game, the resolution's sentence quoted above: problem 38 allowed entry, and the accepted interfaces text
does not.

## 3. The tests a component is judged by

For any skill of any subject, a component passes when all of these hold:

1. **The step is an action on pieces (R2, R3, R4).** The player's move acts on pieces of the problem, and
   the state the action leaves is the step's result. Nothing is handed over (§2).
2. **The player's part is the learner's part (R1).** What the player supplies to the action (which pieces,
   how many, where, which action) is exactly what a learner of the skill can get wrong. What the component
   carries out from it is only the consequence of what was supplied.
3. **Every legal action shows the state it produces (R5 rules 1 and 2).** No legal move is blocked or judged
   right or wrong, and nothing before the move tells helpful moves apart from unhelpful ones.
4. **One drag is one step (R3).** A step that needs several drags, or a drag that does several steps,
   fails.
5. **The same component everywhere (R4, R6).** It works on any values the skill takes and sits unchanged
   inside any skill that calls it.
6. **Guessing (R5 rule 4, R7).** Among components that pass 1 to 5, the one guessing beats least.

A step for which no component can pass 1 and 2 together, because nothing the learner can get wrong is
left once the action's consequence is carried out, is not a step a component can pose. P's "Every skill
can be done with pieces" then puts the fix in the solutions that found it, not in the component.

## 4. Grade 4 now

Measured on `translation_types.json`: 92 of 143 step types answer through a field, 49 through a chip
labelled with an option and one through a board of its possible results; all fail test 1. One takes a
value as it is. The step types are all defined as a value or an option computed from values, so the tests
are applied when their solutions are written again under P's "Every skill can be done with pieces", and
each component is designed afresh by its maker against §3.
