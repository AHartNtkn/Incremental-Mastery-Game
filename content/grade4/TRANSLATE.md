# Grade 4: translation into hands-on items (P step 4)

2026-11-26. How the grade-4 families become hands-on items. The governing
text is note 15 §7.18 and the
[resolution of problem 38](../../docs/theory/38-hands-on-task-resolution.md).
The build's record is `procedure/translation.json`, and
`python3 procedure/check.py content/grade4 --stage translate` checks it.
The tools are `procedure/tools/translate.py` (the instrument, the
candidates and their evidence) and `procedure/tools/certify.py` (the
parameter certificates).

What the translation decides is how each step is presented: drag or
typing, on which template, with which layout. The skills and the edges of
the DAG do not depend on these choices as long as every route still
conforms to its worked solution (resolution §1, fixed-bank theorem). Rule
4's checks are recorded with the gates.

## 1. The instrument (rule 6), published before the candidates

The instrument is fixed before any step type is assigned. It contains no
list of the types to be typed.

| Convention | Value | Source |
|---|---|---|
| Device and pointer | A desktop window and a mouse | Anthony's description of the game as "something like a desktop companion" ([his words](../../docs/vision/gameplay-in-anthonys-words.md)) |
| Canvas | 1,280 × 720 CSS px. The game draws its canvas at this logical size and never smaller; a smaller window scrolls | The instrument's declaration |
| Minimum hit target | 44 × 44 CSS px | WCAG 2.2 success criterion 2.5.5, Target Size (Enhanced). It is the published size for users with limited motor accuracy, a class that includes 9–10-year-olds. The research on touch targets puts adults' plateau near 20 mm (Chen et al. 2013) and recommends twice that for young children (Nielsen Norman Group, 2018). With a mouse the needs are smaller, so 44 px is conservative |
| Number board | The detents 0 to 434: 29 columns × 15 rows of 44 px. One 44-px row of the canvas is left for the operands being dragged | Canvas ÷ target |
| Number field | Whole numbers of at most 7 digits | The largest number in the bank is 1,000,000 |
| ε, N | None declared | Rule 9 needs only 1 ≤ a and e > 0 when no bound is declared. The selection maximizes the least e anyway (rule 11) |
| Able law | Always a legal correct response | Resolution §3 default |
| Blind law | Uniform on the distinct responses the template can produce at that commit, one target per response. For a field, uniform on its bounded language | Resolution §3 default |
| Error model | Any legal response of the template: any chip, detent, card, gap, place or value it can reach, any string of the field's language | Resolution §3 |
| Readers | None. Every value used is either a given shown on a carrier or the product of a step | Note 43 Q1: the grade-4 traces read nothing for free |
| Media | None. Every explicit operation is competence, base steps included | §7.18 rule 2, the conservative default |

**Carriers.** number-card, digit-cell (a place of a chart), fraction-card,
decimal-card, word-card, phrase-card (a clause of a story, its numbers as
number-cards), figure (a shape, model, number line, scale or protractor),
option-chip, board-detent, row-gap, answer-slot.

**Drag templates** (one drag each: pick, drop, snap at release, the drop's
effect):

| Template | Pick | Drop | Responses m |
|---|---|---|---|
| option-drop | the step's input carriers, as one group | one chip of the type's option vocabulary | the vocabulary's size |
| number-board | the step's input carriers | one detent of the board | 435 |
| card-drop | one of the cards (or numbers) not yet used | the place the step fills | the cards still free |
| gap-drop | the item, or the divider | one gap of the row it goes into | the gaps |
| place-drop | the digit the step locates | one place label of its number's chart | the number's places |
| slot-fill | one value shown | the slot the step fills | the distinct values shown |

**Field templates** (typed, committed with enter): number-field,
chart-field (one digit per place), fraction-field, decimal-field,
count-unit-field, pair-field, equation-field, relation-field (a relation
word and its quantities in role boxes), answer-field (one box per part of
the answer), word-field.

## 2. Which templates a step type may use (rules 7–9)

Every step type gets every template whose responses can express its
result. Its evidence at a commit is e = 1 − a/m, with m the distinct
responses and a the accepted ones; the type's e is the least over every
commit of every instance of every family (§4).

- **Choices** (`*.decide_*`, `*.meth_*`): option-drop on the trace's
  options, or a word-field on the same words.
- **Signs, yes or no, names**: option-drop on the vocabulary: <, =, >;
  yes, no; square, not a square; the five figure names of 4.G.1; the
  length unit or its square.
- **Written forms.** A step whose act is writing a form gets fields only.
  A board of finished values would supply a recognition response instead
  (resolution §3 (c)–(d)). These are the numeral (`pv.compose`,
  `pv.combine`, `name.read`), expanded form (`pv.term_*`, 4.NBT.2), the
  chart (`pv.split`, 4.NBT.1), a fraction (`frac.of_parts`, 4.NF), a
  decimal (`dec.write`, 4.NF.6) and an equation (`eq.write_*`, 4.OA.2–3).
- **Whole numbers**: number-board when every result the type must give
  is below 435, and a number-field always.
- **Placements**: card-drop, gap-drop or place-drop, as the step places a
  card, an item in a row, or finds a digit's place. A number-field or
  word-field is the alternative.
- **Responses of two or more parts** (a count and its unit, a factor pair,
  a relation with its quantities in roles, ranks, the answer statement):
  fields. One drag places one value, and a drag that carried the whole
  tuple would do the step's work (resolution §3, "Objects").

The selection is `procedure/check.py`'s joint rule (rule 11) on these
candidates. Every type with a drag of positive evidence at every commit
takes a drag; the entry set 𝒯 is what is left, and it is an output.

## 3. What the translation changed in the traces

A commit where every possible response is right carries no evidence under
any template (rule 8). Three steps had that property and are no longer
steps (LOG item 81): the first item of an insertion, the last card of a
card puzzle, and the last number when lining up. Lining up now reads
which number comes next with its own key, `ord.next`.

## 4. Parameter certificates (rule 12)

A family's Θ is the support of its draw: every instance the generator can
produce, over the values its declared parameters take where they are
arguments of the draw. `certify.py` enumerates the support exactly. It
runs the draw with a random source that visits every sequence of choices.
For every instance it writes and step-checks the worked solutions, checks
the answer, and counts the responses at every commit. A family is
certified only when every instance passes. A family whose support is too
large to enumerate needs a symbolic proof in `proofs/`. Sampling never
certifies a family.

## 5. Layouts (rule 10)

Status: pending, recorded with the certificates.
