# 163. A hands-on move for a step whose result is a value or a choice

**Status:** open (Claude, 2026-12-08). One question of meaning, §5, decides between the constructions of
§4. Governs, once settled: the templates the types stage (`content/grade4/procedure/tools/translate.py`)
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

**Values.** The player must bring the pieces into a state that is the value. Three kinds of state exist,
and whether each is allowed is the question of §5:

- **(V1) A collection.** The value is how many pieces the player has put together, from an unlimited supply
  (units, tens, hundreds; for a fraction, equal parts). The end state is the quantity itself. Guessing:
  one value out of every collection the supply allows, far below 1/10. Cost: building 87 takes 15 drags,
  and every drag is a step (R3), so the step's time and blame are spread over moves that are not the
  skill; the move count is not one step.
- **(V2) A position on a full scale.** The value is a point the player marks on a scale that shows every
  value of a declared range, the same scale for every problem of the type, chosen before any problem
  (a number line, a ruler, a dial). The scale is an instrument, not a list built from the answers, and
  the step is one drag. Guessing: one mark out of the scale's positions. Cost: a scale of every whole
  number up to 1,000,000 can't be drawn at a usable size, so large values need a scale per place, which
  is V3.
- **(V3) Digits at their places in the work.** The value is written where the written method puts it: a
  digit in its column of a written sum, a numerator over its bar. Each digit comes from a supply of 0 to 9
  that stays the same for every problem. The end state is the worked page. Guessing: 1/10 per digit.
  Cost: on a problem that is one fact (7 + 8) there is no worked page around the result, so the place the
  digits go is an answer box in all but name.

V1 and V2 are clearly states of pieces. V3 differs from a field only in where the result stands: in the
work, as a piece later steps take as input (R6), rather than apart from it.

## 5. The question of meaning

R2 forbids "an answer to type" and asks for an end state the player "builds" with the pieces. It does not
say whether putting digits into the places a written method uses (V3) is building or typing, nor whether
marking a value on a full scale (V2) is building or picking. The project lead decides what R2 means; what
follows from each meaning is below.

- **If V3 is building:** every value step keeps one drag per digit, at its place. Steps whose result is
  a single fact posed alone (55 number steps include such facts) need a worked page to stand in, or are
  posed only inside a problem whose page gives the result a place.
- **If only V1 and V2 are building:** small values (up to about 200, the canvas's two hundred-charts) take
  V2; larger values take V1, at a drag per piece. Written methods, whose acts are writing digits in
  columns, have no realization, so the written methods of grade 4 (column addition, subtraction,
  multiplication, long division) stop being skills of the game.
- **If none is:** no value step has a realization, and the grade 4 graph, which is mostly arithmetic,
  can't be built under R2.

**Our reading, until he answers:** V3 is building, because its end state is the worked page and the digits
are the pieces later steps use. On that reading, a value step is realized as V3 where the work gives the
result a place and V2 otherwise, and a field is never used.
