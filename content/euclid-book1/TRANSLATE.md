# Book I: translation into hands-on items (P step 4)

2026-11-26. Draft, in progress. How the Book I families become hands-on
items. The governing text is note 15 §7.18 and the
[resolution of problem 38](../../docs/theory/archive/38-hands-on-task-answer.md),
with [note 69](../../docs/theory/69-compiled-offers-and-wrong-acts.md)
(offers from legal bindings; pick and drop laws as predicates). The step types'
candidates are `procedure/translation_types.json`, written by the types stage
(`procedure/tools/translate.py`); the build's record is
`procedure/translation.json`, written only by the translate stage, and
`python3 procedure/check.py content/euclid-book1 --stage translate` checks it.
Each family's support is its skill's problems (§4).

This file states the instrument and the candidates. It declares no
template for any step type: which one each takes is an output of the
selection, and every one is a drag (§7.18 rules 6, 8, 11).

## 1. The instrument (rule 6), published before the candidates

| Convention | Value | Source |
|---|---|---|
| Device and pointer | A desktop window and a mouse | The project lead's description of the game as "something like a desktop companion" ([his words](../../docs/vision/gameplay-in-the-project-leads-words.md)); grade 4's instrument (content/grade4/TRANSLATE.md §1) |
| Canvas | 1,280 × 720 CSS px, the figure drawn in a square region of 640 × 640 px, the rest for cards and the palette | Grade 4's canvas; DOMAIN.md "Position and scale are free, and the canvas fixes them at translation" |
| Minimum hit target | 44 × 44 CSS px | WCAG 2.2 SC 2.5.5, as in grade 4 |
| Figure scale | The figure's scale (note 64 J5) drawn at no less than 128 px, so that the margin of note 61 F4 (1°) is at least 2 px at the scale | Note 61 F4; note 64 J5 |
| Snap | A drop snaps to the carrier whose hit target contains the release point; no snap selects by correctness | Resolution §3 test 3 |
| ε, N | None declared | As grade 4: rule 9 then needs 1 ≤ a and e > 0 |
| Able law | Always a legal correct response | Resolution §3 default |
| Blind law | Uniform on the distinct responses the template can produce at that commit: every legal binding of visible carriers to the type's ports (note 69 §4 rule 4) with every response of the template, one target per response | Resolution §3 default; note 69 §4 |
| Right acts | Every act equal to an enabled step of an alive method, counted with every ordering of its inputs within their sorts | Note 69 §4 rule 2; tool review 1 (F2) |
| Error model | Any legal response of the template | Resolution §3 |
| Readers | None. Every value used is a given shown on a carrier or the product of a step | Note 43 Q1 |
| Media | None. Every explicit operation is competence, base steps included | §7.18 rule 2, the conservative default |

**Carriers.**

- *point*: a labelled dot of the figure.
- *line*: a drawn segment, ray or line of the figure, with its named points.
- *circle*: a drawn circle, with its centre and named points.
- *angle-mark*: an arc at a vertex, named by its three points; shown only
  where a fact on a card names that angle.
- *fact-card*: a stated relation (a given, or a product), in Book I's words.
- *proposition-card*: one card of the family's palette (families.json
  "palette"): a proposition, definition, postulate or common notion, by its
  name and its enunciation shortened (`procedure/faces.json`, copied into the
  record's `conventions.faces`).
- *tool-card*: one tool of the tool tray: join, produce, circle.
- *option-chip*: one option of a decision (the trace's `options`), or one
  method of a plan.
- *relation-chip*: one relation of the supposition tray, in Book I's words
  ("is greater than", "lies on", "are in one straight line", "are
  similar"; the record's `conventions.relations`).
- *goal-card*: the item's goal, as a statement.

**Drag templates** (one drag each: pick, drop, snap at release, the drop's
effect). Each is a predicate on carriers (note 69 §5):

| Template | Pick | Drop | Responses m |
|---|---|---|---|
| tool | one tool-card of the tray | the operand group the player has selected (two points, in order) | 3 tools × ordered pairs of distinct visible points |
| place-on | a point-maker from the tray | a place on a drawn line or circle, or a crossing of two | crossings and the line's free places, at the snap's resolution |
| cite | one proposition-card of the palette | the operand group the player has selected on the figure and the cards, in the order selected | palette cards × legal ordered bindings to the card's ports |
| option-drop | the operand group the player has selected | one option-chip of the step | legal bindings × options |
| state | the fact-cards the player has selected | the goal-card | the non-empty sets of visible fact-cards |
| suppose | the operand group the player has selected | one relation-chip of the supposition tray | relation-chips × legal ordered bindings to the relation's ports |

The base gestures take these templates by the gesture they name: join, produce
and circle take tool (the tool says which gesture: one drop of a point on
another could not, item compiler, 2026-11-27); point and mark take place-on;
state takes state. A tool takes two distinct points, and a join's two orders are the same act.

**The frame** (tool review 2, R2-1). At each commit the figure is drawn in
the box of the points visible at that commit, widened on each side by a
quarter of its larger extent, and fitted to the figure's square region. It
reads only what the player sees, never a point the worked solutions draw
later, so the figure grows as points are made. A place of place-on lies in
that frame: a ray reaches its edge, and the crossings are those of every two
drawn objects, straight or circular, that fall inside it. Where no place in
the frame makes the step, place-on is ineligible there. A point taken anywhere is not
offered by place-on: its production accepts every place, but only the
trace's place continues a stored method, so the item's acceptance would
disagree with the production (rule 7(b)). It is an obstruction under
note 69 §5 until the production evaluator exists (theory review 2 of note
91, R2-1).

**No field templates.** Every commit is a drag; there is no text input
(§7.18 rule 8, amended 2026-12-01).

**The supposition** (the step that opens a reductio). What is supposed is
not the contrary of a card: one card can be supposed two different ways
(tool review 1, F4), so no card can be the pick. A supposition is
a relation among carriers the player can see: two drawn straight lines,
three points, a point and a circle, two segments of circles stated on
fact-cards. So the player selects the carriers the supposition is about,
in order, as for any operand group, and drops the group on a
relation-chip of the supposition tray. The chip's relation makes its fact
of the group, in the form the productions write it, and that fact is
supposed: it sits on a fact-card and the argument from it begins in its
own figure. A group that does not fit the relation's ports supposes
nothing (a wrong act, kept and undoable; no mode refuses a move).

The tray is the step type's vocabulary, as a decision's chips are its
options: one chip per relation the stored worked solutions suppose, read
from their `supposed`, each with the ports its fact's terms are carried on
(`tools/translate.py` RELATIONS, published as the record's
`conventions.relations`). The types stage refuses a supposition of a
relation the tray has no chip for, and a chip no supposition uses.

| Relation-chip | Ports, in order | The fact supposed |
|---|---|---|
| is greater than | two drawn straight lines | the first is greater than the second |
| is equal to | two drawn straight lines | the first is equal to the second |
| are in one straight line | three points | the three are in one straight line, the second between the others |
| are not in one straight line | three points | the three are not in one straight line |
| is greater than a right angle | three points | the angle they make at the second is greater than a right angle |
| is less than a right angle | three points | the angle they make at the second is less than a right angle |
| lies on | a point, a circle | the point is on the circle |
| are similar | two fact-cards, each a segment of a circle | the two segments are similar |

m counts every chip on every legal ordered binding of the display's
carriers to its ports; a counts the acts whose fact is the step's or that
of another enabled supposition of an alive method (two orders of one
straight line's ends, for example, make one fact). Where no act makes the
step's fact, the template is ineligible there (rule 9's coverage). Beside
e, `e_at_binding` is the evidence at the step's own group (the carriers of
its fact's terms): there the group's sorts leave one chip, so it is 0, and
the assessed act is the choice of the group.

**Selecting an operand group.** Clicking a point, line, angle-mark or card
appends it to the group, in order, and a carrier may be appended more than
once (a figure may share a vertex between two triangles, and the traces
bind the same point twice). The group is shown as a strip; clicking an
entry of the strip removes it. The group is the player's binding, counted
in m (note 69 §4 rule 4): every ordered tuple of visible carriers of the
ports' sorts is a legal binding. Nothing in the group is pre-selected,
coloured or ordered by the interface.

**The commit's binding, and the residual.** The item compiler binds each
commit to its trace step's inputs for now (note 69 §5, "theory/69 §4 not
yet compiled" in compile.ts). The evidence the types stage records is e
under the laws above: every legal binding in m, and every right act of
every alive method in a. Beside it, each cite type records `e_at_binding`,
the evidence where the binding is the trace step's own. Until the compiler
offers every legal binding, items run on that smaller space, and the gate
report says so (note 69 §5).

## 2. Which templates a step type may use (rules 7–9)

Computed by `tools/translate.py` (the types stage) from the posed problems' commits, with e at every
commit under the laws above, into `translation_types.json`:

- a decision (a figure case, a plan) takes option-drop: m is its options;
- a supposition takes suppose: m is every relation-chip on every legal
  binding (§1, "The supposition");
- a base gesture takes its gesture's template;
- every other step (a proposition, definition, postulate, common notion,
  or construction cited as a tool) takes cite. m counts every card of the
  palette on every legal binding.

For every template, a counts the acts that make the trace's step and every
other enabled step of an alive method that the template can make (note 69
§4 rule 2). For cite, the step's own act is counted in every ordering of
its inputs within their sorts that gives its result, with any card that
gives the same result on them; another enabled step counts all its
orderings without running them. Each of these over-counts, so e is not
overstated. Past 50,000 orderings, a counts the orderings without running
them. For place-on, the right places are those on every object the step's
point is on (a crossing, or a point taken on a line); where no place the
template offers makes the step, the template is ineligible (rule 9's
coverage), never given a = 1.

## 3. First family

Not built yet.

## 4. A skill's problems (rule 12)

A skill's problems are the finite set the game poses for it, each looked at
before release: `procedure/problems/<node>.json`, written by a
problem-writing thread (procedure/tasks.md rows 6–7): a family's figure in
its declared parameters, or one step posed alone, taken from a figure of any
family, each with why it is in the set. `procedure/tools/problems.py` (the
problems stage; P.md "A skill's problems") writes their worked solutions by
the taught methods into `procedure/solved/<node>.json` and keeps a problem
only when they pass every stored worked solution's checks (replay, figure
findings, checker, menus, a gesture its template can make) and use only the
skills the node contains; a sampled problem is refused by digest. A set
short of POOL_PROBLEMS is reported short.

**The centre's reading (note 83's question left to this stage).** A reading
of two points, one constructed as the midpoint of two others, is that
pair's coincidence at half its measure. The instrument guarantees a reading
is legible only at the margin (§1: 1° is at least 2 px at the figure's
scale), and the learner sees the midpoint at half the pair's distance. So
the half measure is the one that must clear the margin. Where a family's
methods construct its named figure's centre (the meet of the diagonals,
the midpoint of each), the family declares it (families.json "figure"
"centre"), and the box reads the named figure's corners at half the bend.
Measured on the family that declares it: the sweep's 8 failed draws, all
with the named figure 1° to 2° from a collapse, are left out by the box
instead, and the sweep has no failure there.

## 5. The kit Book I's items need

Book I's kit is `interfaces/src/kits/euclid-book1/index.ts`, written by
this thread; `compile.ts` is the item compiler's. It reads the record's
`commits` (per problem, trace and step: `listed`, `size` = m, `right`):

- **`responses`**: cite lists the palette's cards; option-drop the trace's
  options; tool lists `"<tool>:A>B"` for each tool and ordered pair of
  visible points; place-on the place coordinates; state the trace's set
  and one other non-empty set; suppose the tray's relation-chips, the
  right one the relation of the supposed fact.
- **`product`**: the right response gives the step's result as the trace
  stores it; any other gives no product until the production evaluator
  exists (note 69 §5).
- **`face`**: a fact in Book I's words, a card by its name and enunciation
  (`conventions.faces`), an option by what it says (a method option by
  the record's `option_faces`); a point, line or circle by its letters ("the
  point E", "AB produced beyond B", "the circle with centre O through A"); a
  tool response by the act ("join AF"); a place on the figure as "the place
  shown on the figure", never by its coordinates; a relation-chip by its
  relation's words (`conventions.relations`).
- **`givenCarrier`, `productCarrier`**: by the value's shape (point, line,
  circle, fact-card); option-drop's product sits on its chip, and a
  supposition's (the fact supposed) on a fact-card.

The kit is committed at `interfaces/src/kits/euclid-book1/index.ts`
(book1-translate review 4, R4-3). It reads the record's `commits`, keyed by
problem, trace and the step's scope path (its id; inside a supposition
`<supposition id>/<id>`, review 4 R4-1), and `option_faces`, a method
option's words taken from the stored traces (review 4 R4-2). `tools/record.py
--preview <family> <dir>` writes one family's record for a preview copy.
