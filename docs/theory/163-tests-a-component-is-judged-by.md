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

- **(R1)** "No interface ever takes a step of thought for the learner, even one the subject assumes they already know. It may do what the objects themselves would do, such as pieces staying where they are put or fitting together or not, and it may spare tedium that takes no thought, such as redrawing a diagram after each move. When a configuration the learner reached makes a conclusion obvious, reaching it was the learner's work. A step is the learner's when a learner who can't do it would leave a wrong result for
  it, and not only through a slip of the hand. If the right result can be reached just by moving pieces to
  where the screen already shows they belong, the interface has performed it. Pieces may show
  what the learner's moves produced by how they sit, and that never counts as the interface performing a step."
- **(R2)** "There's no text box." "We don't make textbook-style questions: no wordy prompt with a blank to
  fill, no answer to type, no picking from a list of canned answers, and no dragging tiles as a lazy
  stand-in for typing an answer into a blank. Every problem is something the player builds or works out with
  physical-feeling manipulations on screen, often with several linked views of the same object that can be
  manipulated independently, and the end state they reach is their answer. That does not rule out tiles when
  tiles are genuinely the best manipulative, nor does it rule out problems whose final state falls into a
  finite set (such as reducing an expression to true or false, or choosing which tool to apply)."
- **(R3)** "A drag that works a skill's component belongs to one step of that skill and counts toward it. Other drags, such as bringing earlier work back into view or connecting one component to another, belong to no skill and count for nothing." "A step may take one drag or several, such as dealing pieces out one at a time, whichever way the hands would most naturally do it." "Every step is a move on the screen, and the state of the pieces shows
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

**The player supplies what can be wrong (R1).** A step is the player's exactly when a player who can't do
it would leave a wrong result, other than by a slip of the hand. A design where the right result is reached
by moving a piece to a mark the screen already shows (stopping a run of hops at n, then reading off the
count) performs the step. A design where a mere choice of what to work on (which number to try)
turns into the step's result, right whatever the player does, performs the step. A design where the
player does the step's work on the objects (dealing pieces into rows, which can be done unevenly or stopped
early) leaves it to the player, even though the pieces then show its result by how they sit.

**R5 rule 1 on that reading.** "Whatever it's given" includes what the player supplies. A move takes the
pieces the player chose and what the player did with them, and the component carries out the
consequence by its rules (R4), without blocking or judging the move.

**Textbook questions and lazy tile-typing are ruled out; real manipulatives and finite-set outcomes are not (R2).**
A component fails if it is a textbook question—a prompt with a blank to fill, a typed answer, or a list of
canned answers to pick among—or if it drags tiles merely as a one-to-one swap for typing an answer into a
blank. This replaces, for this game, problem 38's allowance for typed entry. What R2 does *not* ban:
- **Tiles as genuine manipulatives:** tiles are allowed whenever they are genuinely the best physical
  interface for manipulating the problem's objects, rather than a drag-driven keyboard.
- **Outcomes in a finite set:** a component whose end state falls in a finite set (such as manipulating an
  expression until it reduces to true or false, sorting objects, or choosing which tool or method to apply)
  passes R2 as long as the player reaches that state by manipulating the problem's pieces rather than
  picking among canned textbook answers.
- **Multimodal, physical-feeling views:** where helpful, components should show linked simultaneous views
  of the same object that can be manipulated independently.

## 3. The tests a component is judged by

For any skill of any subject, a component passes when all of these hold:

1. **Physical manipulation, not a textbook prompt or drag-keyboard (R2, R3, R4).** The player's moves act on
   pieces of the problem (using tiles only when tiles are genuinely the best manipulative, and linked views
   where helpful), and the end state reached is the answer. No typed blanks, no canned textbook multiple
   choice, and no tiles used solely as a stand-in for typing an answer.
2. **The player's part is the learner's part (R1).** For each own step, a player who can't do it would
   leave a wrong result, other than by a slip of the hand. What the component carries out from them is only their consequence, and pieces
   showing that consequence by how they sit is allowed.
3. **Every legal action shows the state it produces (R5 rules 1 and 2).** No legal move is blocked or judged
   right or wrong, and nothing before the move tells helpful moves apart from unhelpful ones.
4. **Every drag of a skill's pieces belongs to one step of it (R3).** A drag that does parts of several steps
   fails. A drag that belongs to no skill (bringing work back into view, connecting components: framework.ts
   `move`, and starting a contained component with `call`) counts for nothing and must change no skill's work. A step may take
   several drags (framework.ts `part`, then `own` for the drag that finishes it), when that is how the hands
   would most naturally do it.
5. **The same component everywhere (R4, R6).** It works on any values the skill takes and sits unchanged
   inside any skill that calls it.
6. **Guessing (R5 rule 4, R7).** Among components that pass 1 to 5, the one guessing beats least.

A skill whose step only makes sense as reading or filling in a textbook prompt (not acting on the
mathematical objects themselves) fails P's "Every skill can be done with pieces", and the fix is in the
solutions that copied the source's presentation, not in a special component.
