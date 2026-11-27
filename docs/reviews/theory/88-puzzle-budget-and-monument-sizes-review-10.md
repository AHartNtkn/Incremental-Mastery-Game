# Theory review: note 88 §4c, Prop. 7 and Rule M′ from the monument's role (review 10)

**Verdict: pass, with two corrections.** Neither changes the price the
game runs on. AE1 to AE3 are resolved:

- the measurement shows F_max is not monotone in p;
- Prop. 7 shows correctly that Prop. 1's least-budget argument does not
  reach a monument's price;
- p = 0 is the one price that leaves the coin economy as it is without
  the monument.

Two things are wrong. Rule M′ is a reading of Anthony's words, not
something they settle, and §2 keeps a sentence that contradicts it
(AF1). On the coordinator's question, his words do not settle the
intent, and a one-line question to him is warranted (AF2).

Reviewer: the thread that wrote reviews 1 to 9 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `f8c0d99`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §4c against review 9 and the measurement table.
- Prop. 1 (§1) and its premise.
- Anthony's 00:42–00:43 words and the question they answer
  (`docs/vision/anthony-in-his-own-words.md` §6).
- Decision 2026-11-26, the second currency ("Monuments, the wonder
  included, are bought with the second currency"), with Anthony's 19:29
  advice as note 76 records it.
- Decision 2026-11-24 on the wonder, with its 2026-11-26 amendment.
- Note 88 §2.

## Review 9's findings

| Finding | Status | Where |
|---|---|---|
| AE1 Prop. 1 still fixes the price | Resolved, differently | The 23:08 reason is withdrawn. A measurement shows F_max is a non-monotone step function of p. Prop. 7 shows that Prop. 1's premise ("a larger budget moves no price and opens nothing") fails for p_j, so the least budget is not the rule for it. That answers AE1 at its root: AE1 assumed Prop. 1 governs p_j |
| AE2 leftover statements | Resolved | The old ∎ and "What a zero price means" are gone. §2 item 3 is struck as withdrawn |
| AE3 the question to Anthony | Resolved in the note, reopened here as AF2 | The note now treats the role as intent, which is his to state |

## What holds

- **The measurement.** F_max rises from 0 to 1000, falls at 1500, then
  rises again. So no search that assumes a direction finds its least. A
  complete search needs the breakpoints of three nested calculations,
  jointly over every price. The note says so and does not claim it.
- **Prop. 7.** Prop. 1 chose the least budget because a budget changes
  only puzzlers' income. A monument price changes three other things:
  - it lowers d, which makes levels cheaper for everyone;
  - it charges every member p_j;
  - above the coins on hand, it delays the puzzle and stops level
    purchases while the reference saves (Rule M).

  These pull in different directions on note 11's vector, and no stated
  objective weighs a 0.5% budget against them. So minimizing F_max over
  p_j is an extension Prop. 1 does not license. The measured argmin near
  1500 sits on the return grid, which supports reading it as a tuning
  artefact.
- **p = 0 is neutral.** At zero, every member's coins, d, every level
  price and the puzzle's opening (by its units, as note 76 item 5 opens
  any puzzle) are exactly those of the same path without the monument.
  Any positive price changes at least every buyer's coins. So if a
  monument has no role in the coin economy, zero follows, and nothing is
  picked.

## Corrections

**AF1 (Rule M′ is a reading, and §2 still states the other one).** Rule
M′ is labelled "derived", resting on "His later words give a monument
one role … They give it no role in the coin economy." The words are
"Monuments were just a diegetic location for puzzles that's distinct
from other kinds of buildings". They answer his own question just
before them, "What do you think the relationship between puzzles and
monuments is?", and the line before says "one per monument". So "just"
contrasts with the misunderstanding about how puzzles relate to
monuments. It says nothing about coins. Three texts point the other way:

- decision 2026-11-26 states "Monuments, the wonder included, are
  bought with the second currency", from his 19:29 advice;
- decision 2026-11-24 had the wonder "costs nothing", and the
  2026-11-26 amendment struck that sentence when the wonder became a
  bought monument;
- note 88 §2, still live: "That contradicts what monuments are for,
  goals bought with coins (note 76, Anthony 19:29)."

Review 7 read "bought" as naming the currency, and that reading still
stands. But the zero price follows from a reading of 00:43, not from
the words alone. Label Rule M′ as following from the reading "no role
but the place", give the reason it is the plainest reading, and name
the three texts above as what the other reading rests on. Strike or
point the §2 sentence at §4c. As it stands, §2 and §4c are two live
versions of what monuments are for.

**AF2 (the intent question is warranted).** The coordinator reads
Anthony's words as settling the intent, so no question goes to him. I
do not think they settle it, for AF1's reasons. The two readings give
different rules:

- "only the place" gives p = 0;
- "something to save for" gives a positive price, which needs a saving
  length that §2 found no source for.

The note itself says the role is "his to state". CLAUDE.md rule 2 bars
asking him to rule on what is right. It does not bar asking what he
intends a game element to be, and §4's late-puzzle question was the
same kind. Recommendation: run on p = 0 meanwhile, as the plainest
reading, and send one line, for example: "Should a monument be
something the player saves coins for, or only the place its puzzle
lives, opening free when its skills are learned?" That costs him one
reply. It closes the only remaining reading behind the coin rules.

## Common-sense look

- **For the player.** A monument appears free when its puzzle's skills
  are learned, and the puzzle is playable at once. That matches "just a
  place for the puzzle", and nothing in the economy shifts because of
  it. Good.
- **The wonder.** The prototype's wonder was its end goal, and since
  2026-11-26 it is a bought monument. A free wonder that opens itself
  with its last skill is a different ending from one the player saves
  for. That is the clearest case where Anthony's intent matters, and the
  reason AF2's question is worth one line.
- **Nothing typed.** p = 0 is fixed by the role, and the alternative is
  refused for lack of a source, not guessed.

## The rule

§4c with Prop. 7 and Rule M′ can stand in `docs/decisions.md`, with
AF1 written in and AF2's question sent or, if the coordinator declines,
the reading recorded as unconfirmed. Still open: the tail's length if
content makes the rules infeasible (§4a).
