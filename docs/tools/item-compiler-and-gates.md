# The item compiler and gates stages

How the `interfaces` and `gates` stages of a subject's pipeline build and
check its items.

## Governing text

- Note 56 §4: items are compiled from the traces, the record and a kit;
  §6: a refusal is fixed in the inputs.
- Note 66 §6 item 1 and §3: the stage is the only write path for
  `interfaces/src/<subject>/`.
- §7.16 rules 4, 5, 10, 11: every trace step is one commit, a decision
  included; conformance is a gate; one trace per admitted method.
- §7.18 rules 8, 9, 11: m, a and e at every commit; the guess rate over
  the whole capped play tree.
- §7.14 and note 56 §5 item 4: gates are chosen by the DAG stage. Where a
  subject has `procedure/problems/`, the stages pose its skill sets: one
  item per DAG node, keyed by node id, built from `solved/<node>.json`
  (seed 1 is the worked example). Otherwise an item is keyed by its bank
  problem.

## Mechanism

**Guides.** `pipeline.py status <subject>` shows the `interfaces` and
`gates` stages with their commands; the stage refuses with the next input
to fix (the record, the kit, a trace).

**Blocks.**

- `interfaces/scripts/compile_items.ts <subject>` (stage `interfaces`)
  compiles every bank problem with `compileItem` and writes
  `interfaces/src/<subject>/items.json` and `index.ts`. It refuses and
  writes nothing if any problem does not compile. The items in the game
  are made by `compileItem` at load from `items.json`; none is written by
  hand.
- `interfaces/scripts/run_gates.ts <subject>` (stage `gates`, after
  `interfaces`) runs P, G1–G5, G8–G14 and G16 on every compiled item and
  writes `procedure/gates/report.md` and `routes.json`. The dag stage reads
  `routes.json`: only items whose route search is exhausted and passes G10
  are marked certified.

**Acts on every legal binding (theory/69 §4, built 2026-12-01).**

- A template whose pick binds `ports` takes an act (step type, binding,
  response) on every legal group of visible carriers: an ordered group
  under the subject's published reading where the record's law says
  `pick.order: "ordered"` (grade 4's (H): `tools/translate.py` PORTS_LAW,
  `tools/bindings.py` LAWS). A ports law that states no order is refused
  at compile, never read as a set, so the compiler and the renderer read
  each law one way (tool review 5, I5-1). The
  legality and the counts are `src/engine/bindings.ts`, which writes
  again `construct.fits`' grammar and `bindings.py`'s readings;
  `scripts/check_bindings.ts` reproduces `bindings.count` and
  `bindings.decodes` on every stored context, and run_gates reports it as
  gate B (grade 4: 5,329 contexts and 15,152 groups agree).
- The verdict uses the traces (rule 2). A wrong act kept in a test sets
  its product, carrier `wrong:<k>`, in the chart cell of a step on the
  same binding, else on its type's product carrier (rule 3). A lesson
  refuses it and counts it at the site its type and binding name.
- `counts`: m is the legal groups times the responses, a the accepted
  (binding, response) pairs (rule 4). Under a free reading (no cap,
  repeats everywhere) the groups on any display are counted exactly by
  `countFree`: the words of carriers the signatures' automaton accepts,
  by subset construction over classes of carriers that fit the same
  ports, so a group with two parses counts once and the cost does not
  grow with the number of groups. Under a reading with caps they are
  counted by sort (`countOrdered`, grade 4's (H)) where each carrier is in
  one sort; a display with a carrier in two sorts under such a reading is
  refused at compile, never enumerated or bounded. A repeating `*` run is
  no longer than the reading's reach both where the groups are counted
  and where an act is accepted (`legalOrdered` takes the display), so the
  session accepts exactly the groups it counts (tool review 7).
  `refused_in_lesson`'s sites are the same exact counts. A count, an m
  or a site total past the largest double is refused at compile, checked
  on the full display, which bounds every state's (tool review 8). Gate B reproduces
  either form: a subject's `bindings.annotate` gives a context's sorts as
  counts by sort or as each carrier's sorts, and `bindings.count` takes
  the same form. Where the subject's `bindings.decodes` takes `display=`
  (a list-form subject), gate B passes it, so the reach is reproduced
  too.
- A component input `…#k` is read as `procedure/check.py` reads it
  (`componentOf`): an element of a list, or a fact of a construction's
  result (an object carrying `facts`); never a character of a number or
  a string.
- After a wrong commit in a test, an act off a step's own binding is
  graded by the subject's bounds table (`bounds.json`); outside its bounds
  it is unscored, and where the table does not tabulate it (a typed input,
  a field type) it is unscored and logged `ungraded`.
- `compile_items.ts` writes each item's ports, the sorts of every value it
  can show, the reading and the bounds table into `items.json`, and
  `refused_in_lesson` counts every legal group as a site. It refuses a
  trace step whose own inputs are not a legal group (§7.18 rule 7(a)), a
  ports type without ports, sorts or reading (note 69 §5), and an item
  whose step types share a field template without the kit's words for
  each.
- The renderer commits the act of the target's step type on the picked
  group. A field shared by two or more ports types of an item is drawn
  once per type, captioned, so the act names its type (§7.18 rule 7(a)).
- Not done: the route search, G10, G12 and G14's guess rate walk the
  listed acts only (each enabled step's binding with its listed
  responses); report.md says so (research candidate 12). A typed wrong
  value the compiler was not given a sort for is bound at no port. Where
  a wrong binding is tried is research candidate 13; until it is settled,
  `refused_in_lesson` (about 7.7e15 on a grade 4 item) is not a bound a
  durations stage may read (tool review 5).

**Inputs that stay chosen.** The kit (`interfaces/src/kits/<subject>/`) is
the subject's code: each published template's language at a step, and
its rendering (resolution of problem 38 §3). The prompt is the family's
declared `requested` result, verbatim (§7.18 rules 1, 10).

**What the gates do not catch.**

- Whether a kit's language is the published template's is judgment for
  the translation review; G14 catches a kit that gives a smaller e than
  the record claims, not one that gives a larger one. Note 56 §5 item 5
  (one definition shared with the translate tool) is the subject
  thread's to build into its kit.
- The prompt's wording (the family's `requested` names givens by their
  parameter letters) is player-facing text: judgment for the translation
  review against the writing-style references.
- A step whose production accepts several results (a check, not a run)
  is posed with only the trace's result accepted: another right value
  would be a route no trace matches (§7.16 rule 11). Whether such steps
  need a trace per accepted value is the subject's.
- Graph gates (G6, G7, G15) read the DAG and run after the dag stage; they
  are not part of this stage. Until that stage exists they run nowhere.
- The session enforces the move cap on kept commits at submit; in a lesson
  or guided walk the third refusal at one commit site ends the item
  (theory/68 §5, decision "A lesson item allows three tries at each commit
  site"), published in `items.json`'s `cap` as `refused_per_site` and
  `refused_in_lesson` = 2s + 1, s every step a drop target names and every
  legal group of a ports type on the item's largest display.

## Items posed together (G14, 2026-12-01)

An item whose guess rate (the product of a/m along its script) is over
MAX_GUESS is posed as n of its family's problems side by side, n the
fewest with g^n ≤ MAX_GUESS (`together` in `engine/compile.ts`, chosen in
`scripts/compile_items.ts`). The members are the family's distinct problems, the bank problem first;
where there are fewer than n (a decision whose whole input is a sign or a
flag) they repeat in turn, since each is still a response a guess must get
right, as in a row of drills. A family with one distinct problem is not
grouped. A chart family is grouped only where its chart places none of the
members' steps (an anchor's one step), since a chart lays out one problem.
Each member keeps its own steps and traces, renamed with a `~k` suffix.

The renderer draws a template only where one of the item's moves can use
it along the worked solution: the one catalog holds every item's base
steps, and drawing the rest put a keyboard on items that type nothing.
