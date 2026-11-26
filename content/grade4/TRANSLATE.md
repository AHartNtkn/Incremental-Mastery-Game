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
arguments of the draw. Each certificate establishes three things over the
whole of Θ:

1. the worked solutions can be written and step-checked, and the
   checker accepts every answer;
2. the least e of every (step type, template) pair at every commit;
3. the largest whole-number result of every step type (the number board
   must reach it).

The translation record takes each pair's e as the least over every
family's certificate. It refuses the board to a type when some certified
result is 435 or more.

**By enumeration.** `certify.py` runs the draw with a random source that
visits every sequence of choices: every value of `randint`, `choice`,
`sample` and `shuffle` (draws do not call `random()`, so every choice
path is a finite sequence of uniform choices). For every instance it writes the worked solutions, checks
the answer and counts the responses at every commit. The checker must
also refuse at least one wrong answer near the right one; a checker that
accepts them all fails the family. Evidence is floored to six places, so
a recorded e is never above the true one. It refuses a support
of more than 2,000,000 choice paths per argument combination unless it is
given a larger `--limit`.

**By proof.** A support too large to enumerate is certified by a written
proof over finitely many cells ([`proofs/`](proofs/README.md); resolution
§6). Every step's bounds rest on finite tables of input tuples, which
`prove.py` runs through the productions themselves. `prove.py` also
replays each cell's least and greatest instance and a fixed sample of it.
A replay can refute a proof but never supplies a value. Where a proof
gives a lower bound on e rather than its exact value, the joint selection
is unchanged. The bound is 0.5, and e\* ≤ 0.5 because every binary
decision's best template has m = 2. A proof may instead show the least e
over Θ exactly and name a witness that attains it. The certificate marks
which values are exact, attained or bounds.

**Every step type the support uses has a sampled problem.** Σ_D is
taken over the whole support (note 15 §7.3). An instance whose worked
solution uses a step type no sampled problem shows fails the
certificate, and the bank is extended by the generator
(`tools/extend.py`, LOG item 87), never the support narrowed.

**The sampled problems.** The bank estimates the target distribution
(§7.2), so every sampled problem of a family must be an instance of its
Θ. `certify.py` checks each one by membership in the enumerated support;
`prove.py` finds each one's cell and checks that the draw writes exactly
its givens. A problem outside Θ fails the family. Where a draw is a
deliberate correction that loses part of the source's support, the
record says so (`restricted`, with what is lost and its mass). A
declared range that describes the givens is compared with what the
support contains, and a difference is reported.

**What a certificate does not check.** That the step types of each route
match the routes the interfaces offer is checked by gates G10 and G16,
not here. An e of 0 for a template is not a family failure: rule 8
discards that template for that type.

**What the certificates found.** The first full run found instances
outside the bank where a trace could not be written. Each was fixed at
its cause (LOG item 82). Bank membership then found draws narrower than
the problems they sample, and they were widened (LOG item 83). The
families were certified again with the final code. Sampling
never certifies a family.

The status of every family is in `procedure/translation.json`
(`families.<id>.support`), with its cells, representatives and proof or
certificate file.

## 5. Layouts (rule 10)

Each family has two candidate layouts:

- **The neutral rack** (resolution §4). The givens are placed in the
  family's public order: numbers as number-cards, pictures as figures,
  and each clause of a story as a phrase-card holding its numbers as
  number-cards. The goal is one sentence, and every product gets an
  empty, unlabelled place.
- **The statement with fields.** It is infeasible for every family: its
  givens are tokens of text and every commit is a result field, which
  rule 13 refuses.

The rack is selected for every family. It meets rule 10 as follows:

- **Every initially filled place holds a given.** No slot is labelled
  with a role the player must infer. The product places are empty and
  unlabelled.
- **The layout is the same for every instance of a family.** The
  generator never chooses an arrangement, an option order or geometry by
  the answer, so no layout choice can leak it. The order of the cards is
  the givens' public order, which is fixed per family. Their values are
  the instance's.
- **A relation the player must establish starts unestablished.** This
  covers an order, a placing of cards, a point on a line and a role
  assignment. An order is established by ordering steps whose products
  go in empty places. Cards are placed into empty places. A point is
  marked on an unmarked line. A role assignment is made when a clause is
  read as a relation.
- **A relation that is given survives.** Figures (models, number lines,
  scales, protractors) are given whole.

The rest of rule 10 is checked on the built interfaces at step 6:

- the cues at every reachable display, preview and menu (G13);
- the binding of every operand to its carrier (G12);
- an unsupplied replay of every promised method at every recorded
  parameter or cell representative (G10, G16).
