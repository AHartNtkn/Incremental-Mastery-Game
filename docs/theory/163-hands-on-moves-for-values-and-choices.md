# 163. A hands-on move for a step whose result is a value or a choice

**Status:** answered (Claude, 2026-12-08); its paragraph for interfaces/README.md awaits the project
lead's approval. Governs: the templates the types stage (`content/grade4/procedure/tools/translate.py`)
may offer, and so every skill's component.

**Why it is open.** The types stage gives 92 of grade 4's 143 step types a field: a box the player writes
the step's result into and commits with Enter. 49 more drop their inputs onto a chip labelled with an
option, and one onto a board of the type's possible results. The packager now lists the 202 of 280
skills whose problems answer through a field. Those components follow the resolution of problem 38
(archive/38-hands-on-task-answer.md, "Result": "A typed answer is appropriate when it realizes the
required act and no better eligible assignment under the drag default is available"). Accepted text says
otherwise, so this note works out what a step's move may be from the accepted text alone, and replaces
that sentence of the resolution for this game (§2).

## 1. The constraints

From interfaces/README.md and P, as accepted:

- **(R1)** "No interface ever performs a step that is a skill, so every step a learner must master is one
  the learner performs."
- **(R2)** "There's no text box." "No prompt with a blank to fill, no answer to type or pick from a list.
  Every problem is something the player builds or carries out with the pieces on the screen, and the end
  state they reach is their answer. Multiple choice is one thing this rules out, not the only one."
- **(R3)** "Every drag is one step." "Every step is a move on the screen, and the state of the pieces shows
  what happened. Text explains only what the pieces can't."
- **(R4)** "Components work on any values. A component carries out its skill on whatever values the problem
  and the player give it, judged by the skill's own rule, never by a stored solution."
- **(R5)** P step 5, rule 1: "A move does exactly what the skill's rule does to whatever it's given. A wrong
  move isn't blocked; it shows its own wrong result." Rule 2: no drop targets that only accept the right
  piece, no colouring by correctness, no previews of results. Rule 3: what the player must work out starts
  out not worked out. Rule 4: among designs that follow these rules, the one guessing beats least.
- **(R6)** "A skill's component goes wherever the skill goes": a called skill's component sits inside the
  calling skill's interface, and the player does that step there.
- **(R7)** design.md, "How rarely guessing can pass": at most 1 time in 10, whatever the player tries.

## 2. What the constraints settle

**A step's result is supplied by the player (R1).** Let a step have inputs x and rule f. If the interface
showed f(x) after any move whose only content is "apply this step to x", it would perform the step. So
in every realization, the information that distinguishes f(x) from the step's other possible results
comes from the player's move.

**R5 rule 1 is consistent with R1 only on one reading.** "Whatever it's given" must include what the player
supplies: the move takes the input pieces and the player's own act (a destination, an arrangement, a
choice of next move), and shows the result that act stands for, right or wrong. A move that takes only the
input pieces and computes f would break R1.

**A field is ruled out.** A field is a box set apart from the problem's pieces, which holds any string of
its language until Enter commits it. It is "a blank to fill" and its content is "an answer to type"
(R2), whether its characters come from a keyboard, an on-screen keypad or dragged tiles. Its end state is
not a state of the problem's pieces. This replaces, for this game, the resolution's sentence quoted
above: problem 38 asked which of drag and entry fits each step, with entry allowed, and the accepted
interfaces text has since removed entry.

**A menu of results is ruled out.** A set of destinations that enumerates the step's possible results for
the player to choose among, such as option chips or a board whose detents are the type's certified
results R_T, is a list to pick from (R2). The board is a list built from the answers themselves, so it
also gives away which values can occur.

**What is left.** The player's act must leave the problem's own pieces in a state that is the step's
result, and that state must be reached by the player, not computed (R1, R2, R3). So the question is only
which states of pieces can stand for a value or a choice without being a typed answer or a picked one.
That depends on the form of the step's result.

## 3. The forms of grade 4's steps

From `translation_types.json` (each type's current template), grouped by what the step produces:

| Form | Step types | Current template |
|---|---|---|
| A choice between options (carry or not, which method, a comparison sign) | 51 | option-drop 49, word-field 2 |
| A value (a whole number, fraction, decimal, count with unit, pair, digits of a chart) | 64 | number-field 55, fraction 2, decimal 1, count-unit 2, pair 2, chart 1, number-board 1 |
| A relation or equation written out | 26 | relation-field 21, equation-field 5 |
| The answer statement | 1 | answer-field |
| A value taken as it is | 1 | take |

The 21 relation fields are the story-reading steps that the proposed P paragraphs ("A source's story is
presentation") remove from the graph. The remaining forms are choices and values.

## 4. Constructions

**Choices.** A choice step is a point where at least two options could be used and the player picks one (P
step 3, rule 3). Within a hands-on task each option is a different next move on the pieces: carrying is
moving a ten into the next column, not carrying is going on to the next column; one method or another
starts with its own first move. Realize the choice as that move: the player's first move after the
decision point shows which option they took, and the state of the pieces shows it (R3). There is no chip
and no list (R2). Guessing passes at a/m for a of m options available at that point, as with chips, and a
problem with several such points multiplies (R7 is met by the problem, not the step, P "The problem
writer is free"). This needs no question of meaning: it follows from R2 and R3. Its cost: a choice whose
options have no move of their own on the pieces (a decision recorded and then acted on by a later step
only) has no realization, and P's rule 3 then says it is not a step of its own: the decision and the
move it leads to are one act.

**Values.** The player must bring the pieces into a state that is the value. Three kinds of state are
candidates:

- **(V1) A collection.** The value is how many pieces the player has put together from an unlimited supply
  (units, tens, hundreds; for a fraction, equal parts).
- **(V2) A position on a full scale.** The value is a point the player marks on a scale that shows every
  value of a declared range, the same scale for every problem of the type, fixed before any problem (a
  number line, a ruler, a dial).
- **(V3) A digit at its place in the work.** The value is put where the written method puts it, a digit
  in its column of a written sum or a numerator over its bar, from a supply of 0 to 9 that is the same for
  every problem.

## 5. Which of these R2 allows

R2 forbids "an answer to type or pick from a list" and asks for an end state the player "builds or carries
out with the pieces". Its text leaves open whether V2 is picking and whether V3 is typing. Three things
settle it: the distinction R2 draws, the rest of the interfaces text, and what the research on such
interfaces means by the same distinction.

**The distinction R2 draws.** R2 sets a problem's end state, "the pieces", against an answer given to the
interface: a blank, a typed answer, a list. Hutchins, Hollan and Norman (1985, *Direct Manipulation
Interfaces*, Human-Computer Interaction 1, 311-338) name this pair: in the *conversation* metaphor the
user tells the system a result through an intermediary language, and in the *model-world* metaphor the user
acts on the objects of the task, which are themselves the interface. A field or a menu is conversation:
it exists to receive what the player says the result is. The interfaces text asks for a model world:
"a small playground", "the state of the pieces shows what happened". So the test of a destination is
whether it belongs to the world of the problem, which would be there and mean the same whatever the
answer, or exists to receive the answer.

- A **blank** exists only to receive the answer. A box marked "?" or "=" with nothing else in it fails,
  whether it is typed into, filled from a keypad or filled by dragging digit tiles.
- A **list** is a set of destinations made from the possible answers (option chips, a board of the type's
  certified results R_T). It fails.
- A **place in the work** is part of the problem's world: a written column sum has a ones place whether
  or not anyone has worked it, and what lands there is a piece the next steps use (R6). V3 passes where
  the work has such a place.
- A **full scale** is an instrument of the problem's world, as a number line or a ruler is: it shows every
  value of its range, is the same for every problem, and says nothing about which values are answers. V2
  passes. The number board of note 78 fails only because its detents are R_T; a board of every value of
  a fixed range would pass.
- A **collection** (V1) is a model world and passes this test.

**"Every drag is one step" (R3).** Each step is exactly one drag, so blame and time go to the step. V1
takes one drag per piece, 15 drags to make 87, so it fails wherever the step is one act; it serves only
where gathering the pieces is itself the skill. V3 is one drag where the step writes one digit, which is
how written methods work: each column's digit is its own step (note 79). A step whose result has several
digits and no column of its own, such as a multiplication fact with a two-digit product, takes V2.

**R1 and R5.** Each of V2 and V3 has the player choose the value. A wrong drop lands where it is dropped
and shows that wrong value (R5 rule 1); nothing is filtered or coloured (rule 2); the scale and the supply
are the same before every answer (rule 3).

**Prior art agrees on where the line falls.** Gesture-based algebra systems (Graspable Math: Ottmar,
Weitnauer, Landy and others, 2015-2020) let the learner pick a transformation by dragging terms and then
carry it out themselves; they are model worlds, and they perform the arithmetic, which suits them because
arithmetic is not what they assess. Here R1 forbids that, which is why the player, not the interface,
supplies the value, through a place in the work or a scale.

**Answer.** A value step's result goes:

1. where the work has a place for it, one digit per step, from a fixed supply of 0 to 9 (V3); else
2. at a point of a full scale over a fixed range, in one drag (V2), the range set by the type's values and
   the canvas; else
3. a step with neither has no realization, and the types stage reports it.

A choice is the next move (§4). Never a field, a keypad, a box made only for the answer, or a menu drawn
from the answers. A fact posed alone ("7 + 8") is posed on a scale (V2), since a box beside it would be a
blank.

**What it changes.** The types stage offers tile-to-cell, a full-range scale, the next move for choices,
and the existing card, gap and place drops; it never offers a field or an R_T board. The written methods
keep their per-digit steps. The packager's field finding stays until no type has a field.

**A paragraph this needs.** R2's text is right but left the line open, and makers drew it in the wrong
place. Proposed for interfaces/README.md, for the project lead's approval, after "No textbook questions":

> **Where a result goes.** A step's result goes where the problem's own world has a place for it: a digit
> in its column of a written method, a point on a number line or scale that shows every value in its
> range, or, for a choice, the next move on the pieces. A place that exists only to hold the answer, or a
> set of options made from the possible answers, is a blank or a list, however it is filled.
