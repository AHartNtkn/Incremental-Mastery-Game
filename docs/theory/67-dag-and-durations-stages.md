# 67. Building the skill graph and the standard durations as stages

**Status:** resolution (Claude, 2026-11-26), written by the builder of the
`dag-builder` and `durations` tools (`procedure/owners.json`; T3 and T4 of
`audit-workflow-tools.md` §4) under
`workflow-correction.md` steps 1–4. It settles
what §§7.13–7.15 of [note 15](15-skill-structure-formulation.md) and
[note 44](archive/44-standard-durations-answer.md) leave to the builder, so that
`procedure/dag.py` and `procedure/durations.py` implement written rules
rather than choices made in code. Carried into the decisions log (removed 2026-12-08; see git history) ("The DAG and
the standard durations are built by shared stages (note 67)").

> **Amended by note 115** (decision 2026-12-01 "No byte-for-byte checks"). C12's fresh-start declaration names a commit that holds the previous `dag.json`, not its sha256: it covers that graph while git reports it unchanged since the commit by its parsed value (`procedure/dag.py`).

## 1. Defect (W1)

Measured at `7dffec7` (main, 2026-11-26 14:35 UTC).

**The DAG.** Both subjects declare a `dag` stage with no tool
(`pipeline.py status grade4`: "9. dag no tool"). No `dag.json` exists, and
the game runs its stub. Both subject threads planned their own builder
(audit O2); the one Book I had (`containment.py`) is blocked and read
hand-written routes.

To see what containment gives on stored work, the grade 4 bank (262
problems, 216 atoms, no `call` steps) was run through the rules below in a
scratch script (canonical steps as `compile.ts` makes them, routes = stored
methods). The measurement is what the design rests on:

| Gates used | Items whose lesson would introduce more than one unit (§7.15 item 1) | Cycles |
|---|---|---|
| Every bank problem, calls matched only against other bank problems | 153 of 262 (17 with none, 92 with one) | 12 mutual item pairs |
| One least realization per family (§7.14 item 1), plus a single-step gate for each atom (§7.13 item 1; §7.15 items 9–10) | 0 by construction (§3, C7) | 0 |

In the second row, 87 of the 216 atoms have a realized single-step gate (a
family whose least item is exactly that step); 129 need a generated one,
provisional until realized (§7.15 item 7). The graph has 102 composition
nodes and 675 containment edges, 619 after transitive reduction.

`procedure/dag.py` was dry-run on the same bank, with a stand-in for the
compiled items: the 253 problems whose step types all have a mode. It
refuses 38 of the 189 families. Each has two or more taught methods, and
every realization has a method with two or more steps that another method
lacks. Those steps are not common calls (§7.13 item 2), so that method's
lesson would introduce several units. No other realization helps (§7.14
item 4; L2 item 1: "report that the gate cannot ship on this graph").

Without those families, it builds 234 nodes:

- 92 step nodes with a realized gate;
- 84 step nodes with a generated gate;
- 58 composition nodes.

The graph is acyclic, with 478 covering edges. The 38 families are a
content finding for the grade 4 thread. The remedies are theirs, in the
bank: a realization with one method, method nodes with their own scored
gates (L2 item 3), or written problems between the methods' steps.

Without single-step gates, a fact retrieval such as `mul.fact` that occurs
inside a larger problem is local work there, and 153 lessons would each
introduce several units. That is the "leap" of Proposition 9(b), and §7.15
item 1 forbids it.

**The durations.** `procedure/durations.py` implements note 44, but:

1. no stage runs it, and no subject has its input `durations.json`;
2. its input lists the tasks by hand, with each lesson's item pool and the
   sentence count of every screen. These are values the procedure
   determines (the pool is the node's gate, set by the DAG; the sentences
   are what the compiled item displays), so rule 12 forbids typing them;
3. it counts one `commit` feature for every commit, where note 44 item 2
   asks for one count per kind of commit;
4. it assumes one execution per method. The engine does not end an item on a
   refused commit (`session.ts` judges the move count only at finish), so
   nothing bounds the commits in one item. Note 44 then gives no finite τ or
   H ("unrestricted ... retries within an item ... cannot support a hard
   wall-clock guarantee").

## 2. Governing text

- Nodes, gates and edges: note 15 §7.13 items 1–5, §7.14 items 1–4, §7.15
  items 1–5, 7, 9–13; [note 35](archive/35-containment-gate-answer.md) L1–L3;
  [note 37](archive/37-certifying-route-sets-answer.md) (route sets).
- Base: P §7.15 item 6 (`construct.base_of`).
- Durations: note 44; the lesson and review protocols of
  [note 42](archive/42-pass-rules-answer.md) Q2–Q3; game README choices 9, 10
  and 12.
- Write paths: [note 66](66-tools-as-the-only-write-path.md);
  [note 56](56-correct-by-construction.md).

## 3. The construction of the DAG

Inputs: the compiled items and their wiring (`interfaces/src/<s>/items.json`,
schema `compiled-items/1`, from the `interfaces` stage); which route sets the
gates certified (`procedure/gates/routes.json`, `routes/1`, from the `gates`
stage); the split (`construct.split`); the base (`construct.base_of`); the
per-item minutes (§4). Every value below is computed from these.

**C1. Routes.** An item's admitted routes are its compiled methods. Every
admitted order of a method executes the same steps (`linearExtensions`), and
a compiled item emits no order-dependent event (its decisions are trace
steps), so containment is decided on a method's step set with its wiring.

**C2. One class per registered whole task.** A family is a registered whole
task with its own checker. Its representative is its least feasible
realization (note 35 L1; §7.14 item 1), ordered by:

1. constructor count, taken as the longest method;
2. then the total steps;
3. then the canonical encoding of the methods' signatures;
4. then the problem id.

Feasible means it compiled; once the gates stage has run, certified route
sets (§7.15 item 12) come first. It must also pass C7 and C8 on the graph
the other classes' choices make. That coupling is L1's "lexicographically
least feasible tuple" in stable class order. The builder starts every class
at its least realization. Each class that C7 or C8 refuses moves to its next
one, and the graph is rebuilt, until nothing is refused or every refused
class has run out of realizations.

This search returns the least feasible tuple, and its refusals are sound,
exactly when every realization it passed over or refused is *refuted
alone*: infeasible whatever the other classes choose. The test uses
M_max, the units of every candidate gate or atom whose contract embeds in
every route of that realization. A larger mastered set only makes C7 and C8
easier to meet, so a realization that fails at M_max fails under every
tuple. Any tuple lexicographically smaller than the result then puts some
class at a refuted realization.

When some passed-over realization is not refuted alone, the classes'
choices are coupled. This builder does not search coupled tuples, so it
refuses rather than return a tuple that may not be the least (review 1,
F3).

A class with every realization refuted alone is reported as a claim about
the bank's compiled problems. L1's menu is generated from the registry, and
nonexistence there would need an exhaustion argument (§7.14 item 1), which
this builder does not make. The
family's other items are practice for that node, not gates. Adding them
never changes the DAG (L1, "Why further practice leaves the DAG fixed").

**C3. A single-step gate for every atom.** For atom x, a representative is a
*realized* dedicated gate of x when, on every route, its non-base work is
exactly x's steps. Base steps are the context L3 allows. One or more steps
of x satisfy this; they may be repeated. Such a family is x's node, and its
item is x's gate. Several families realizing x give one node with those
items (L1: "reuse the same node for the same certified task"; §7.15 item 2:
a gate is a set of items).

An atom with no realized gate gets a *generated* one: one step of x on
givens, with no foils (§7.15 item 10). Its routes are the distinct (kind,
arity) forms in which x occurs. It is provisional until a bank problem
realizes it (§7.15 item 7). Realizing it means adding a sampled or written
single-step problem to the bank, which is the subject's input.

This holds for every role: executions, inferences and recognitions by §7.15
item 9, choice and scope steps by the role-neutral test of item 3. A merged
atom (several step types, §7.3 step 3) gets no generated gate. If it has no
realized one, the builder refuses.

**C4. Calls are matched by contract** (§7.15 item 4; L2). A route r of a
gate calls node u when some admitted route of one of u's gate items *embeds*
in r. The embedding is computed after the base steps are removed from u's
route; their products count as u's givens. It is an injective map of u's
steps to r's steps that:

- keeps the rule, the kind and the number of inputs;
- sends every product input and every `after` dependency of u to the image
  of its source step;
- binds each of u's givens to one carrier of r across all its uses, a
  given or a product. This is binding identity: which object feeds which
  port, including repeated uses (§7.18 rule 3; L1, "wiring"). Two distinct
  givens of u may bind to one carrier, since the contract then runs on that
  instance.

Embedding composes, so a call of u carries u's own universal calls (L2:
"transitive by substitution").

**C5. Edges.** u → v iff u is called on every route of some gate item of v
(union over items of the common calls, §7.15 item 2; §7.13 item 2;
§7.14 item 2). Every cycle of distinct nodes is a construction error, and
the builder refuses it (§7.13 item 2; L2: "Reject a cycle of distinct
required nodes"). An earlier version merged two composition classes whose
gates execute each other. Review 1 (F1) found that this inferred an alias,
which L1 allows only under a declared registry equivalence. Two families
that are one task are an equivalence the subject declares; the tool never
infers it. On grade 4's stand-in, one such pair is refused: the families
asking for a missing numerator and a missing denominator.
The subject declares an equivalence in its translation record as
`families[F].same_task = G` with a non-empty `why`, G being the class's
one canonical family. The builder then takes F and G as one problem
class: one node, whose realizations are both families' compiled items
(C2 picks among them), with both families listed on the node. An
equivalence that names a family with no compiled item, names the family
itself, or points at a family that is itself declared equivalent to
another is refused.
The published `prereqs` are the transitive reduction.

**C6. Components.** K(v) is the union over v's gate items of the units on
every route. A unit is the atom of a non-base step (`construct.atom_of`).

**C7. One new unit.** Let M(v) be the union of K(u) over v's strict
predecessors. new(v) is the units on the witness route that are not in M(v).
The witness route is the first method with the fewest such units. The build
refuses a node with more than one (§7.15 item 1). By C3 and C4, every
occurrence of a step is a call of that step's node when the step gate is
generated or matches. So a step node has exactly its atom. A one-method
composition node has none (`newUnit: null`, allowed by §7.15 item 1 when its
scored claim is the combination).

With several methods, a step that one method has and another lacks is called
on some routes only. It is not an edge (§7.13 item 2), so it is new work on
its own route. The count therefore decides real cases. It also catches an
occurrence that a realized gate's contract does not match (L3's "local
work").

**C8. Lesson availability** (§7.14 item 4; L2 item 1). Every gate item of v
needs a route whose units lie in M(v) ∪ new(v). Otherwise the builder
refuses.

**C9. Provisional.** A node is `provisional` when its gate is generated, or
when one of its gate items lacks a certified route set. Otherwise it is
`certified`. An edge is provisional when either end is.

**C10. Minutes.** Each node's lesson and review pools are its gate items:
its listed gate items, or else the one item compiled under its own id, as
the game serves them (`game/src/content/schema.ts`). τ, H and L come from
`durations.node_minutes` on the per-item table (§4). The durations stage
writes τ of the lesson and of the review into the node's `minutes` in
`dag.json`, which skill prices are computed from (`game/src/core/economy.ts`).
A node with no compiled item has no minutes, and a course with such a node
is priced by the floor rule (theory/160 §4).

**C11. Guard.** `dag.py` calls `guard.require_procedure_p` first.

**C12. Id stability** (CLAUDE.md rule 14). A saved
town holds progress keyed by node and unit ids, and only growth that keeps
every existing node id, unit id and node's components keeps a town
working. A renamed unit loads silently and is never taught again. So
`dag.py` compares the new graph with the previous one before it writes.
The previous graph is the stored `dag.json`, or, if that file is gone,
the hash the ledger recorded for it. The builder refuses a publish that
drops or renames a node id or unit id the previous graph had, or that
changes a kept node's components. A refusal is lifted only when
`procedure/fresh-start.json` declares a fresh start,
`{"abandons": "<sha256 of the previous dag.json>", "why": "..."}`. The
declaration covers that one previous graph, so it lapses on the next
publish. A previous graph that is recorded but no longer stored also
needs the declaration. Nothing in the game handles a rename (rule 15).

Not derived here, and left as stated gaps:

- **Topics:** the packaging of §7.3 step 6 by the lesson-grain criterion of
  §7.6. The field is omitted; the game defaults to one topic per node.
- **Titles:** player-facing text, governed by the vision documents. The
  builder writes the node id.
- **Pricing of open choices** (§7.14 item 5). The representative is the
  least feasible one; alternatives are not priced.

## 4. The durations stage

**Inputs.**

- `content/<s>/procedure/durations.json` holds the chosen inputs only: the
  box (minutes per feature, `[a-, a+]`) and the speed `[σ-, σ+]` (note 44
  item 3). It no longer lists tasks.
- `items.json` supplies everything counted.

**Features** (note 44 item 2):

- `commit:<mode>`, one per mode of the translation record (§7.18 rule 7).
  The mode is the gesture kind the instrument conventions publish, so it is
  the finest kind of commit with a declared transport. A box finer than
  that, per template, is a declared convention a subject may add, keyed
  `commit:<mode>:<template>`, and it then takes precedence;
- `extra_options`, the options at a decision minus one;
- `done`, one per Done (Next, Close) a run ends with, and one per failed
  Done in a practice item. Under theory 110 §4a (open), a test ends with a
  Done (F1) or with the first commit past budget (F2), so a test is priced
  at `budget` + 1 commits plus a Done, which covers both;
- `undo`, one per undo the session allows;
- `sentences`, the sentence presentations displayed: the item screen's
  `prompt_sentences`, one per non-empty goal and direction line of the
  worked example, and one per feedback line shown.

A box with no range for a feature that occurs is refused.

**Per item** (amended after review 2 of durations, D1–D5). An item is
priced as the engine runs it (`session.ts`, `compile.ts`), in each mode the
game runs it in (`game/src/ui/Card.tsx`). Each method keeps its own `deps`
and `after`, as `compile.ts` does.

- **Practice item (lesson mode).** The player commits right steps along the
  methods still alive. At every site offered on the way (a step while it is
  enabled), the player can make up to `cap.refused_per_site` refusals, each
  followed by the lesson feedback line. One more refusal at a site ends the
  item. The session enforces no item-wide total, so none is applied
  (`cap.refused_in_lesson` is a bound that follows, not a cap). The maximum
  is exact, by search over the states (done steps, offered sites). Past
  200,000 states, or when undo is allowed, every site of the item is priced
  at its per-site bound, which is again an upper bound.
- **Scored item (test mode).** Every commit is kept, right or wrong. There
  are at most `budget` + 1 commits in all. Theory 110 §4a leaves open
  whether the session offers no commit at `budget` (F1), or keeps the first
  commit past it and ends the item (F2); either way, at most `budget` + 1. A wrong commit leaves its step
  undone (`compile.ts` `apply`), so the step stays on offer and can be
  committed again, and no method dies (durations review 3, R3-1). The
  maximum is exact, by search over the states (done steps, the dearest
  step with a wrong response offered so far): along a path of right
  commits, the rest of the budget goes to that step. Past 200,000 states,
  the bound is `budget` times the dearest step. Undos and redos
  (`cap.undo.test`) are added at the dearest step.
- **Guided walk (guide mode).** This is the worked example, and "Show me
  how" after a miss. The player makes the script's directed commits. At
  each script step, up to `cap.refused_per_site` moves are refused, each
  priced at the dearest move offered there, with the guide's lines. One more
  refusal ends the walk.

In a practice item, Done fails while the item is incomplete ("Have another
look"). The session offers it again only after an act, and a refused
commit is no act (theory 110 rule 6, published as `cap.done_after_act`).
So a failed Done and its line may come at the start and after each
accepted commit or undo, and the lesson maximum prices that line there.

The shortest payable execution is one method's commits with no refusal,
plus the lines the mode displays. A scored item can be submitted before any
commit, so a review's shortest completion is its prompt alone.

**Refused items** (note 44: unrestricted retries give no finite τ or H, and
an item with no payable execution has no L):

- an item that publishes no `cap.refused_per_site`;
- an item that publishes no undo bound per mode (`cap.undo`). Undo is free
  in every mode, so commit, undo and commit again repeats without end;
- an item whose test cap is not enforced at commit (`cap.kept_at_commit.test`, published per mode as theory 110 round 16 does);
- an item whose practice Done can fail again with no act in between
  (`cap.done_after_act`);
- an item with a method whose `deps` and `after` form a cycle;
- an item whose script does not name its steps (`script[].key`).

Until the session publishes the undo bound and enforces the test cap
(theory 68 §4 item 3), the stage refuses every item.

The stage writes `procedure/durations.out.json`: per item, the unscaled
minimum at a- and maximum at a+ for `walk`, `lesson` and `test`, and
`test_any`, the shortest submission of a scored item.

**Per node**, in `durations.node_minutes`, called by the durations stage
after it writes the table (C10):

- **Lesson** (note 42 Q2: a worked-example walk, one practice item, two
  scored items, a third on disagreement; on a miss, "Show me how"):
  - L = σ- (min walk + min practice + 2 · min test);
  - τ = U = σ+ (max walk + max practice + 3 · max test). Passing
    executions show no "Show me how";
  - H = U + σ+ · max walk. A missed lesson adds the walk, so a failing
    execution can be longer than any passing one (D3).
- **Review:** one scored item. It is paid even when missed (note 44), so
  τ = H = σ+ (max test + max walk) and L = σ- · min test_any. The game
  charges a review its cap times these (game README choice 12; note 42
  Q3).

The game today runs no corrective walk after a practice item that ends by
refusal: Card goes on to the scored items. If one is added, it adds a walk
to the practice item's maximum.

## 5. Order of stages and what each reads

`dag` (T3) → problems → `interfaces` (T1) → `durations` (T4), as each
subject's `pipeline.json` runs them. Items are keyed by skill, so the
problem side reads the DAG. `dag` writes `dag.json` without minutes, and
`durations` then adds them (C10), so `durations` is rerun after every `dag`
run.

## 6. Residual (W9)

- Matching by contract (C4) decides calls from rule names, products,
  dependencies and given bindings. A host stretch with the same wiring
  but a different *meaning* still counts as a call: for example, a value
  constraint the provider's checker imposes. The gates' forcing test
  (§7.12 item 6) and review catch that.
- The realization search (C2) is exact only when every passed-over
  realization is refuted alone. Otherwise it refuses, so a bank whose
  classes' choices are coupled has no DAG until an exact tuple search is
  built.
- What the tools refuse in practice (review 1, F5):
  - `dag.json` and `durations.out.json` are protected from hand edits only
    by the `pipeline` tool's guard and verifier.
  - The game loads `dag.json` without checking its provenance (`game` has
    no builder).
  - `guard.require_procedure_p` used to count the `dag` stage itself. It
    now counts only the stages before the running one (`7b24117`, decision
    "A stage's guard requires only the stages before it").
- Generated gates are proposals. Whether x's premises can be posed as
  public givens (L1) is a realization question the subject's bank answers.
  Until then the node and its edges are marked provisional, and nothing
  blocks the game from offering them.
- The durations price a guided walk along the compiled script (seed 0).
  An item whose script depends on the seed (`scriptFor`) is priced on
  seed 0's walk.
- The sentence count assumes one presentation per displayed line. A
  reading-time model finer than that is a declared feature the box would
  add.
- C12 compares against the previous graph in this working tree and its
  ledger. A town saved from a graph that never reached `main`, or a
  ledger entry removed together with `dag.json`, escapes the comparison.
- Both tools are kernel files. A builder could still edit them to pass
  (note 66 §4). The blessing and the reviewer named in `owners.json` are
  what stand against that.
