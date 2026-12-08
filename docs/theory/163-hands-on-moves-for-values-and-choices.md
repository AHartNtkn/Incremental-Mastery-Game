# 163. What a step is when the action itself is the step

**Status:** open (Claude, 2026-12-08): §5 states what remains. Governs: the templates the types stage (`content/grade4/procedure/tools/translate.py`)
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
also gives away which values can occur. A supply of digits 0 to 9 to drag into a place, and a scale that
shows every value of a range, are the same two things: a keypad and a list. With any of them the player
works the value out elsewhere and hands it over.

**The starting point this leaves.** "Components work on any values" says that a component *carries out its
skill* on the values the problem and the player give it, and "Hands, not reading" that the state of the
pieces shows what happened. So a step is an action on pieces. The player gives the action what it acts on
and how (which pieces, how many, where to, which action), the action happens to the pieces, and the
state it leaves is the result. Nothing is handed over to a slot. The question is never where a result is
put; it is which action the step is.

**R1 inside that.** If the action happens to the pieces, the interface carries out its consequence: joined
groups lie together, a traded bundle becomes one larger piece, a cut leaves two parts. R1 then says what
the step must be: the part of the action that the learner can get wrong is what the player gives it.
The consequence of an action, once given, is how pieces behave, not a skill. A step whose whole content
is a consequence, with nothing given by the player that could be wrong, is not a step of the game.

## 3. Grade 4's steps as they are defined now

From `translation_types.json`, grouped by what the step produces:

| Form | Step types | Current template |
|---|---|---|
| A choice between options (carry or not, which method, a comparison sign) | 51 | option-drop 49, word-field 2 |
| A value (a whole number, fraction, decimal, count with unit, pair, digits of a chart) | 64 | number-field 55, fraction 2, decimal 1, count-unit 2, pair 2, chart 1, number-board 1 |
| A relation or equation written out | 26 | relation-field 21, equation-field 5 |
| The answer statement | 1 | answer-field |
| A value taken as it is | 1 | take |

Every row is defined as a function from values to a value or an option: what a written solution writes
next. None is defined as an action on pieces. That is why every template the types stage could find is a
way to hand over a value: a field, a board of values, a chip.

## 4. What a step looks like when the action is the step

**Choices.** Each option is a different action on the pieces, and the player takes one of them: carrying
is moving a bundle into the next place, not carrying is leaving it. The player's next action is the
choice. Guessing passes a/m for a of the m actions open at that point.

**Values.** A value is never produced by writing or picking it. It is the state of pieces after the actions
that make it: 7 and 8 joined are a group of 15 units; ten units traded for a ten leave 1 ten and 5 units.
Where the source writes a numeral, the pieces' state is that quantity, and a numeral shown beside it is a
reading of the state (P step 3, rule 6: reading what is on the screen is not a step). What the player can
get wrong, and so what a step is, is the action given: joining the wrong groups, trading a bundle of nine,
sharing unequally, moving a part to the wrong place.

**Steps that are only a value.** A step defined as "the value of f on these inputs" with no action, such as
an addition fact, has no counterpart in this world: joining two groups gives their total as a consequence,
which R1 does not count as the learner's step. Whether the knowledge such a step stands for shows up at all
in play (for example as the time a player takes to trade, which "Speed counts" rates) is decided by the
solutions, not by the interface: P's "Every skill can be done with pieces" says the fix is in the
solutions.

## 5. What remains open

- **The solutions.** Grade 4's solutions were written as numerals on paper. Under P's "Every skill can be
  done with pieces", each must be written again as actions on pieces, and the skills found again from
  those actions (P steps 2 to 4). The 64 value steps and the 26 written-relation steps are the ones whose
  definitions change; the 51 choices mostly keep their options as actions.
- **The pieces.** Which pieces grade 4's actions act on (units, bundles of ten and a hundred, equal parts,
  lengths, angles) follows from the actions the solutions use and each skill's definition (interfaces,
  "A skill's component goes wherever the skill goes"), and is worked out with them.
