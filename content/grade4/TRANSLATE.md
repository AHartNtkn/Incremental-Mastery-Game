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
| Number board | One board per step type. It has one detent per value of R_T, the type's certified whole-number results (the union of the certificates' `results`). Each detent shows its number and sits at its place-value position in hundred charts side by side: the hundreds digit names the chart, the tens digit the row and the ones digit the column, with cells of 44 px. A cell whose value is not in R_T is not drawn, and a row or chart with no detent is left out. Two 10 × 10 charts with a one-column gap take 21 of the 29 columns, so the board's positions are 0 to 199. The board is infeasible for a type with a result outside 0 to 199, or with one result (rule 8: e = 0) | Note 78 rule 5 (decision "Template selection counts only functional foils and sizes number boards to the type"); canvas ÷ target for the 44-px cells and the two charts |
| Ranking law | Rule 11's "largest least e" counts a type with two or more certified results under the blind law uniform on the template's responses that are in R_T. A type with one result, or with no whole-number results, is counted under the blind law below. Feasibility (rule 8) is always the blind law below | Note 78 rule 4 |
| Tray | A chart family's item has one tray of tiles, 0 to 9: a chart cell's language, the same one digit per place the chart-field accepts. A type takes the tray only if every result it gives is a tile. The tray is shown when some type of the family takes it | Note 79 §2.1 (decision "Column digits are committed at their chart cell; …"); note 80 §3 (decision "A chart cell's tray offers its digits, and a faster drag of equal evidence dominates") |
| Drag against drag | Between a type's number board and the tray, both one drag per commit, the one with the lower worst-case count of inspected items (carriers plus values) at every commit makes the other infeasible, given ranking e at least the other's. The board's count exceeds the tray's by n_t + r − 11 (n_t the types the tray serves in the family, r = \|R_T\|). A tie anywhere leaves both to rule 11 | Note 80 rule 6 |
| Pick of a step's input carriers (the `ports` law of option-drop, number-board and every field) | An ordered group: one visible carrier per input port in the signature's order, each of the port's declared sort; a click appends a carrier, and a carrier may be picked again. At single-input and bounded ports every sort-respecting assignment is legal, so one carrier may fill several ports ((H)). At a `*` port the carriers are pairwise distinct, at most the display's carriers of its sort: an undecided interim, whose size bound is research (draft pick-star-size-bound). On a mixed signature (two ports of one sort, one of them taking a list) no law is stated, and every candidate that picks by ports is ineligible; no grade 4 signature is mixed. The legal groups multiply the responses in m, and a counts the responses each enabled step's binding accepts (`tools/bindings.py`, reading "H"). A candidate whose pick cannot bind some step's own inputs at an instance of Θ is ineligible (rule 7(a); the certificates' `ineligible`) | Note 104 §§3–5 (decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures"); note 69 §4 rules 1 and 4 |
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
option-chip, board-detent, row-gap, answer-slot, chart-cell (an empty
cell of the place-value chart reserved for one product: its column, row and
index name the step, `tools/chart.py` `place_of`), tray-tile (a tile of the
item's tray, showing one whole number).

**Drag templates** (one drag each: pick, drop, snap at release, the drop's
effect):

| Template | Pick | Drop | Responses m |
|---|---|---|---|
| option-drop | the step's input carriers, as one ordered group | one chip of the type's option vocabulary | the vocabulary's size |
| number-board | the step's input carriers, as one ordered group | one detent of the type's board | \|R_T\| |
| tile-to-cell | one tile of the tray | the empty chart cell reserved for the step's product | 10 |
| card-drop | one of the cards (or numbers) not yet used | the place the step fills | the cards still free |
| gap-drop | the item, or the divider | one gap of the row it goes into | the gaps |
| place-drop | the digit the step locates | one place label of its number's chart | the number's places |
| slot-fill | one value shown | the slot the step fills | the distinct values shown |

**The tray's tiles are never used up.** Dropping a tile on an empty chart
cell writes its number there, and the tile stays in the tray, so a number
can be used again. A tile released anywhere other than an empty chart cell
goes back to the tray and commits nothing. A filled cell is not refilled,
because the commit is final.

**Field templates** (typed, committed with enter): number-field,
chart-field (one digit per place, its places labelled ones, tens, hundreds,
thousands, ten-thousands, hundred-thousands, millions, lowest first: the words
the stored reasons use, `tools/teacher.py` `PLACE`; the chart layout draws the
same labels as its column headings, note 79 §3), fraction-field, decimal-field,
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
  length unit or its square, which an item lists as the context's own
  words (feet and square feet), each the result of the matching
  production on the step's inputs.
- **Written forms.** A step whose act is writing a form gets fields only.
  A board of finished values would supply a recognition response instead
  (resolution §3 (c)–(d)). These are the numeral (`pv.compose`,
  `pv.combine`, `name.read`), expanded form (`pv.term_*`, 4.NBT.2), the
  chart (`pv.split`, 4.NBT.1), a fraction (`frac.of_parts`, 4.NF), a
  decimal (`dec.write`, 4.NF.6) and an equation (`eq.write_*`, 4.OA.2–3).
- **Whole numbers**: the type's number board (§1) when R_T lies in 0 to
  199 and has two or more values, and a number-field always. Tile-to-cell
  applies when every occurrence of the type has a chart cell (rule 7(d)).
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
3. the largest whole-number result of every step type, and the set of
   them (`results`, stored as runs [lo, hi]: R_T, note 78 §7.1);
4. the whole-number responses each context-drawn drag template offers
   (`responses`; the rank stage ranks a template whose responses leave
   R_T, below), and the inputs of
   each type that accepts several responses (`check_inputs`);
5. the place-value chart: each product key's row and the most cells per
   column and row (`chart`, note 79 §2.2).

The translation record takes each pair's e as the least over every
family's certificate. It sizes each board to R_T (§1) and refuses it as
§1 says.

**The ranking where responses leave R_T.** R_T is the union over every
certificate, so a family cannot know it while it is certified. Where a
family's recorded responses for a context-drawn drag template all lie in
R_T, the declared law is the ranking law (§1) and the certificate's least
e stands. Where one lies outside, the `rank` stage (`tools/rank.py`),
run after every certificate is written, computes the least under the
ranking law context by context: at a context with responses V, W = V ∩
R_T and e = 1 − a/|W|, a being the responses of W the type accepts. A
family certified by enumeration is enumerated again over the same
support; for a family certified by proof the least is proved in
[`proofs/rank/`](proofs/rank/copy.md) and stated in `tools/rank.py`, and
the proof's cells and witnesses are replayed, which may only refute it. A
refused family is written with its failures and never stamped as done,
and the record refuses it. The record refuses a template whose
responses leave R_T in a family the rank stage has no least for.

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
- **The place-value chart** (note 79 §2), for a family whose traces write
  numbers into the chart (`pv.split`) and read the answer off it
  (`pv.compose`). It has a column per place, the given numbers written in
  as rows, and per column the working, carry, regroup and answer cells,
  as many as the certificate's chart records over Θ (the maximum per
  column and row; a final carry's column included). Every cell is drawn
  from the start, at every parameter, so the cells show no decision's
  outcome. Each product's cell is its key (column, production, ordinal),
  and its row is the certificate's: the answer row where `pv.compose`
  reads the key at every occurrence, the carry row for `pv.tens`, the
  regroup row for `pv.add_ten` and `sub.lend`, and the working row
  otherwise. For these families the rack is infeasible. Its unlabelled
  places drop the chart the method carries forward (rule 10).

The rack is selected for every family that does not write a chart, and the
chart for every family that does. The rack meets rule 10 as follows:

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
