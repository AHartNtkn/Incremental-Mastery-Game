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
Each family's support is its stored pool (§4).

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
| Blind law | Uniform on the distinct responses the template can produce at that commit: every legal binding of visible carriers to the type's ports (note 69 §4 rule 4) with every response of the template, one target per response; a field, uniform on its bounded language | Resolution §3 default; note 69 §4 |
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
  name and its enunciation shortened (`domain/faces.json`, copied into the
  record's `conventions.faces`).
- *tool-card*: one tool of the tool tray: join, produce, circle.
- *option-chip*: one option of a decision (the trace's `options`), or one
  method of a plan.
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

**Field templates** (typed, committed with enter):

- *fact-field*: a relation in Book I's words, its terms named by their
  points (a language bounded by the figure's named points and the
  relation words of the productions' facts). A supposition is typed here:
  the bank supposes two different things from one card, so what is
  supposed is a statement the learner frames, not the contrary of a card
  (tool review 1, F4). No drag offers a supposition: the
  types record carries that row as ineligible, with this reason (tool
  review 2, R2-2).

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

Computed by `tools/translate.py` (the types stage) from the bank's commits, with e at every
commit under the laws above, into `translation_types.json`:

- a decision (a figure case, a plan) takes option-drop: m is its options;
- a supposition takes the fact-field;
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

A typed fact (fact-field) is not eligible where the step cites a card: the
assessed act is the citation (the trace's pick is between cards, note 54),
and a typed fact gives no response to it.

## 3. First family

Not built yet.

## 4. The stored pool (rule 12)

A family's pool is its sampled problem and the problems chosen farthest
first from it (`procedure/tools/pool.py`, the pool stage; P §7.3 step 1):
the family's own draw from its box proposes candidates, and a candidate is
kept only when its worked solutions pass the bank's checks (replay, figure
findings, checker, menus) and use only step types the bank shows. There is
no parameter set to certify. The sweep stage (`sweep.json`) stays a
robustness check of the box; it is not the pool.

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
  and one other non-empty set; fact-field the supposed fact and one other.
- **`product`**: the right response gives the step's result as the trace
  stores it; any other gives no product until the production evaluator
  exists (note 69 §5).
- **`face`**: a fact in Book I's words, a card by its name and enunciation
  (`conventions.faces`), an option by what it says (a method option by
  the record's `option_faces`); a point, line or circle by its letters ("the
  point E", "AB produced beyond B", "the circle with centre O through A"); a
  tool response by the act ("join AF"); a place on the figure as "the place
  shown on the figure", never by its coordinates.
- **`givenCarrier`, `productCarrier`**: by the value's shape (point, line,
  circle, fact-card); option-drop's product sits on its chip.

The kit is committed at `interfaces/src/kits/euclid-book1/index.ts`
(book1-translate review 4, R4-3). It reads the record's `commits`, keyed by
problem, trace and the step's scope path (its id; inside a supposition
`<supposition id>/<id>`, review 4 R4-1), and `option_faces`, a method
option's words taken from the stored traces (review 4 R4-2). `tools/record.py
--preview <family> <dir>` writes one family's record for a preview copy.
As it stands:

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
// face: the words a carrier shows: a fact in Book I's words, a card by its name and enunciation (the
// record's conventions.faces, from domain/faces.json), an option chip by what it says.
//
// givenCarrier / productCarrier: the carriers of TRANSLATE.md §1 by the value's shape: a point
// ({pt, at}), a line ({seg}, {ray}), a circle ({circle}), a fact-card (a fact, or a list of facts).
import type { CompiledStep, Language, StepAt, TemplateKit } from "../../engine/compile";
import record from "../../../../content/euclid-book1/procedure/translation.json";

type Commit = { size: number; listed: string[]; right: string };
const REC = record as unknown as { commits: Record<string, Record<string, Record<string, Commit>>>; conventions: { faces?: Record<string, string> } };
const COMMITS = REC.commits;
const CARDS = REC.conventions?.faces ?? {};

// ---- faces: a fact in Book I's words (TRANSLATE.md §1, fact-card)
const COUNT = ["", "", "two", "three", "four", "five", "six"];
function term(t: string): string {
  if (t === "R") return "a right angle";
  const [k, n] = [t.slice(0, t.indexOf(":")), t.slice(t.indexOf(":") + 1)];
  if (k === "a") return `the angle ${n}`;
  if (k === "s") return n;
  if (k === "t") return `the triangle ${n}`;
  if (k === "S") return `the square on ${n}`;
  if (k === "q") return `the figure ${n}`;
  return t;
}
function side(ts: string[]): string {
  const rights = ts.filter((t) => t === "R").length, rest = ts.filter((t) => t !== "R").map(term);
  if (!rest.length) return rights === 1 ? "a right angle" : `${COUNT[rights] ?? rights} right angles`;
  const parts = [...rest, ...(rights === 1 ? ["a right angle"] : rights > 1 ? [`${COUNT[rights] ?? rights} right angles`] : [])];
  return parts.length === 1 ? parts[0] : `${parts.slice(0, -1).join(", ")} and ${parts[parts.length - 1]} together`;
}
function sentence(f: unknown): string {
  if (!Array.isArray(f)) return String(f);
  const [k, a, b] = f as [string, unknown, unknown];
  if (k === "=" || k === ">") {
    const many = (a as string[]).length > 1;
    const verb = k === "=" ? (many ? "are equal to" : "is equal to") : many ? "are greater than" : "is greater than";
    return `${side(a as string[])} ${verb} ${side(b as string[])}`;
  }
  if (k === "par") return `${a} is parallel to ${b}`;
  if (k === "line") return `${(a as string).split("").join(", ").replace(/, ([^,]*)$/, " and $1")} are in one straight line`;
  if (k === "pg") return `${a} is a parallelogram`;
  if (k === "sq") return `${a} is a square`;
  if (k === "rh") return `${a} is a rhombus`;
  if (k === "absurd") return "which is impossible";
  if (k === "not") return `it is not so that ${sentence(a)}`;
  return JSON.stringify(f);
}
const isFact = (v: unknown) => Array.isArray(v) && typeof v[0] === "string";
const OPTION: Record<string, string> = { same: "on the same side", opposite: "on the other side" };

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

export const KIT: TemplateKit = {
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
  face(carrier: string, value: unknown): string | undefined {
    if (carrier === "proposition-card") return CARDS[String(value)];
    if (carrier === "option-chip") {
      const v = String(value);
      return OPTION[v] ?? (CARDS[v] ? `by ${CARDS[v].split(":")[0]}` : undefined);
    }
    if (carrier === "fact-card") {
      if (isFact(value)) return sentence(value);
      if (Array.isArray(value) && value.every(isFact)) return value.map(sentence).join("; and ");
      if (isObj(value) && Array.isArray(value.facts)) return (value.facts as unknown[]).map(sentence).join("; and ");
    }
    return undefined;
  },
  productCarrier(template: string, step: CompiledStep): string {
    return PRODUCT[template] ?? carrierOf(JSON.parse(step.result));
  },
};
```
