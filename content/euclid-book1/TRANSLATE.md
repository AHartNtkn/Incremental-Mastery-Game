# Book I: translation into hands-on items (P step 4)

2026-11-26. Draft, in progress. How the Book I families become hands-on
items. The governing text is note 15 §7.18 and the
[resolution of problem 38](../../docs/theory/38-hands-on-task-resolution.md),
with [note 69](../../docs/theory/69-compiled-offers-and-wrong-acts-resolution.md)
(offers from legal bindings; pick and drop laws as predicates). The step types'
candidates are `procedure/translation_types.json`, written by the types stage
(`procedure/tools/translate.py`); the build's record is
`procedure/translation.json`, written only by the translate stage, and
`python3 procedure/check.py content/euclid-book1 --stage translate` checks it.
The parameter-range certificates take note 83 and the sweep stage as input.

This file states the instrument and the candidates. It declares no list of
step types to be typed or dragged: that is an output of the selection
(§7.18 rules 6, 8, 11).

## 1. The instrument (rule 6), published before the candidates

| Convention | Value | Source |
|---|---|---|
| Device and pointer | A desktop window and a mouse | Anthony's description of the game as "something like a desktop companion" ([his words](../../docs/vision/gameplay-in-anthonys-words.md)); grade 4's instrument (content/grade4/TRANSLATE.md §1) |
| Canvas | 1,280 × 720 CSS px, the figure drawn in a square region of 640 × 640 px, the rest for cards and the palette | Grade 4's canvas; DOMAIN.md "Position and scale are free, and the canvas fixes them at translation" |
| Minimum hit target | 44 × 44 CSS px | WCAG 2.2 SC 2.5.5, as in grade 4 |
| Figure scale | The figure's scale (note 64 J5) drawn at no less than 128 px, so that the margin of note 61 F4 (1°) is at least 2 px at the scale | Note 61 F4; note 64 J5 |
| Snap | A drop snaps to the carrier whose hit target contains the release point; no snap selects by correctness | Resolution §3 test 3 |
| ε, N | None declared | As grade 4: rule 9 then needs 1 ≤ a and e > 0 |
| Able law | Always a legal correct response | Resolution §3 default |
| Blind law | Uniform on the distinct responses the template can produce at that commit: every legal binding of visible carriers to the type's ports (note 69 §4 rule 4) with every response of the template, one target per response | Resolution §3 default; note 69 §4 |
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
  name only.
- *option-chip*: one option of a decision (the trace's `options`), or one
  method of a plan.
- *goal-card*: the item's goal, as a statement.
- *suppose-place*: the place where a supposition is put, beside the goal-card.

**Drag templates** (one drag each: pick, drop, snap at release, the drop's
effect). Each is a predicate on carriers (note 69 §5):

| Template | Pick | Drop | Responses m |
|---|---|---|---|
| point-to-point | a point | a point other than the pick | ordered pairs of distinct visible points |
| place-on | a point-maker from the tray | a place on a drawn line or circle, or a crossing of two | crossings and the line's free places, at the snap's resolution |
| cite | one proposition-card of the palette | the operand group the player has selected on the figure and the cards, in the order selected | palette cards × legal ordered bindings to the card's ports |
| option-drop | the operand group the player has selected | one option-chip of the step | legal bindings × options |
| state | the fact-cards the player has selected | the goal-card | the non-empty sets of visible fact-cards |
| suppose | one fact-card or the goal-card | the suppose-place | the visible fact-cards and the goal-card |

The base gestures take these templates by the gesture they name: join, produce
and circle take point-to-point (a join's pair unordered, the other two
ordered); point and mark take place-on; state takes state.

**Field templates** (typed, committed with enter):

- *fact-field*: a relation in Book I's words, its terms named by their
  points (a language bounded by the figure's named points and the
  relation words of the productions' facts).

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
yet compiled" in compile.ts). The evidence the translate stage records is
counted over every legal binding, as the laws above say. Beside it, each
cite type records `e_at_binding`, the evidence where the binding is the
trace step's own. Until the compiler offers every legal binding, items run
on that smaller space, and the gate report says so (note 69 §5).

## 2. Which templates a step type may use (rules 7–9)

Computed by `tools/translate.py` (the types stage) from the bank's commits, with e at every
commit under the laws above, into `translation_types.json`:

- a decision (a figure case, a plan) takes option-drop: m is its options;
- a supposition takes suppose;
- a base gesture takes its gesture's template;
- every other step (a proposition, definition, postulate, common notion,
  or construction cited as a tool) takes cite. m counts every card of the
  palette on every legal binding. a counts the acts that make the trace's
  step: its card on its inputs in every ordering within their sorts, and
  any card that gives the same result on them. That is an upper bound on
  note 69 §4 rule 2's correct acts, so e is not overstated. Past 50,000
  orderings, a counts the orderings without running them.

A typed fact (fact-field) is not eligible where the step cites a card: the
assessed act is the citation (the trace's pick is between cards, note 54),
and a typed fact gives no response to it.

## 3. First family

Not built yet.

## 4. Parameter certificates (rule 12)

Not built yet. Input: note 83 and the sweep stage (`sweep.json`).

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

## 5. The kit Book I's items need (proposal to the item compiler)

Book I's kit (`interfaces/src/kits/euclid-book1/index.ts`) is written by
this thread; `compile.ts` is the item compiler's. Agreed shape, against
`compile.ts` as it stands:

- **`responses(template, step, givens, at)`** returns a `Language`, read
  from the record's `commits` (per problem, trace and step, as grade 4):
  - cite: `listed` is the palette's cards (production ids); `size` is m,
    every card on every legal binding;
  - option-drop: the trace's options;
  - point-to-point: the ordered pairs `"A>B"` of the points visible at
    the step (a join lists each pair once);
  - place-on: the place ids of the figure at the step, `size` the places;
  - state: the visible fact-cards' sets, listed as the trace's set and
    one other, `size` the non-empty sets;
  - suppose: the visible fact-cards and the goal-card.
- **`product(template, step, response, at)`** (new, optional): the product
  the response sets on the step's inputs, or `undefined` when it cannot be
  computed yet. A commit is right when its response's product equals the
  step's result. For cite, the step's own card gives the result and any
  other card gives `undefined` until the production evaluator exists
  (note 69 §5); for option-drop the option is the product; for the
  gestures, the trace's own pair, place, set or fact gives the result.
- **`givenCarrier(layoutId, name, value)`**: point (`{pt, at}`), line
  (`{seg}`, `{ray}`), circle (`{circle}`), fact-card (a fact or a list of
  facts); a component of a list of facts is a fact-card.
- **`productCarrier(template, step)`**: by the result's shape, as for a
  given; option-drop's product sits on its option-chip.

The renderer needs the figure carriers drawn from their values (a point at
`at`, a line through its named points, a circle by centre and point) and
the ordered operand strip (a carrier may be in it twice). Those are the
item compiler's.

The kit as drafted (committed at `interfaces/src/kits/euclid-book1/index.ts`
once Book I's `translation.json` exists, since it imports that file):

```ts
// Book I's template kit: a chosen input of the interfaces stage, written by Book I's translate thread
// (content/euclid-book1/TRANSLATE.md §5).
//
// responses: what a template offers at one commit, read from the translation record's `commits`
// (content/euclid-book1/procedure/tools/translate.py), per bank problem, trace and trace step: the
// listed responses, the template's number of distinct responses there (m, every card on every legal
// binding for cite, note 69 §4 rule 4) and the listed response whose product is the step's result.
//
// product: the product a response sets on the step's inputs. Trace-restricted (note 69 §5): the right
// response gives the step's result; any other gives undefined (no product) until the production
// evaluator exists. For option-drop the right response is the result itself.
//
// givenCarrier / productCarrier: the carriers of TRANSLATE.md §1 by the value's shape: a point
// ({pt, at}), a line ({seg}, {ray}), a circle ({circle}), a fact-card (a fact, or a list of facts).
import type { CompiledStep, Language, StepAt, TemplateKit } from "../../engine/compile";
import record from "../../../../content/euclid-book1/procedure/translation.json";

type Commit = { size: number; listed: string[]; right: string };
const COMMITS = (record as unknown as { commits: Record<string, Record<string, Record<string, Commit>>> }).commits;

function commitAt(at: StepAt, step: CompiledStep, template: string): Commit {
  const c = COMMITS?.[at.problem]?.[String(at.trace)]?.[at.id];
  if (!c) throw new Error(`euclid-book1 kit: the translation record has no commit ${at.problem} trace ${at.trace} ${at.id} (${step.rule}, ${template}); run the translate stage`);
  return c;
}

const isObj = (v: unknown): v is Record<string, unknown> => !!v && typeof v === "object" && !Array.isArray(v);

/** The carrier a value sits on in the figure layout. */
function carrierOf(value: unknown): string {
  if (isObj(value)) {
    if ("pt" in value) return "point";
    if ("seg" in value || "ray" in value) return "line";
    if ("circle" in value) return "circle";
    if ("facts" in value) return "fact-card";
  }
  if (Array.isArray(value)) return "fact-card"; // a fact, or a list of facts ([["=", ...], ...])
  throw new Error(`euclid-book1 kit: no carrier for ${JSON.stringify(value)}`);
}

const PRODUCT: Record<string, string> = {
  "option-drop": "option-chip",
  state: "fact-card",
  suppose: "fact-card",
};

export const KIT: TemplateKit & { product(template: string, step: CompiledStep, response: string, at: StepAt): string | undefined } = {
  responses(template: string, step: CompiledStep, _givens: Record<string, unknown>, at: StepAt): Language {
    const c = commitAt(at, step, template);
    return { listed: c.listed, size: c.size };
  },
  product(template: string, step: CompiledStep, response: string, at: StepAt): string | undefined {
    return response === commitAt(at, step, template).right ? step.result : undefined;
  },
  givenCarrier(_layoutId: string, _name: string, value: unknown): string {
    return carrierOf(value);
  },
  productCarrier(template: string, step: CompiledStep): string {
    return PRODUCT[template] ?? carrierOf(JSON.parse(step.result));
  },
};
```
