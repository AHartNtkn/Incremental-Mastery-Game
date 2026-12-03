# Brainstorm 08: how the teaching interfaces are organized and quality-gated

2026-11-25. The project lead's ask:

> "Writing one real problem" requires tight integration with the
> declarative dragging interfaces. These must be developed to act as ideal
> teaching aids for each of the skills. Think carefully about the best way
> to organize and quality gate this.

This note proposes the organization and the gates. It builds on
[brainstorm 07](07-composing-skill-interfaces.md) (one interface per unit,
holes, no automation, annotated guides), note 15 §§7.9–7.15, and the
decisions of 2026-11-24/25. The prototypes in `prototypes/dragging/` stay
sketches; nothing here extends them.

## 0. Short answer

> **Superseded in part (2026-11-25).** Note 15 §7.16 (with rules 8–13
> from note 40) governs: the stored worked solution is the trace, and the
> interface is derived from it. Route search below still runs, to find
> untraced methods, shortcuts and ties, never to supply a trace.

1. **The interface is the trace.** Today `traces.py` lists each problem's
   routes by hand. From now on a gate problem's routes are *computed* by
   running its interface headless and enumerating every successful route
   within the item's move budget. Each committed move carries its owning
   production id, so a route is a production-id list in `traces.py`'s
   format. `containment.py` builds the DAG from those derived routes.
   A hand trace survives only as a claim that the derived routes are checked
   against, until every node is realized.
2. **Three layers, one direction of dependency.**
   - an **engine** that knows nothing about geometry: the skill-interface
     contract, holes and call trees, the move log, lesson/test/guide modes,
     the guide runner, the route enumerator and the gate runner;
   - a **domain kit** per subject: the shared workspace, the subject's base
     gestures (declared base, performed by the player, never automatic),
     the rule shelf, the visual vocabulary;
   - **skill modules**, one per registry production, each holding exactly
     that unit's moves, its gesture, its annotation templates, its menus
     with declared foils, its checker, and the unit's own gate items with
     their annotated solutions.
   A skill module reaches another unit only through a typed hole, never by
   importing its internals. That is what makes "one interface per unit"
   true by construction rather than by review.
3. **Modes cannot change moves, because modules never see the mode.** The
   functions that offer moves, build menus, apply moves and render previews
   take no mode argument. Lesson feedback is a separate function the
   engine calls only in lessons, after a commit.
4. **Quality gates run in two tiers.** An automated suite every module must
   pass before it is merged (§4), and an independent fresh reviewer per
   batch who gets the standards and the code, never my conclusions (§5).
   The project lead's playtest is the last word on whether a skill is taught well.

## 1. Why the interface has to be the source of the traces

The DAG thread's provisional edges (42 of 68) all start at generated
single-step gates with no realized item. Realizing them by hand-writing a
problem and then hand-writing its trace repeats the failure the review
found: what the trace says and what the interface lets the player do drift
apart, and nobody notices. Three concrete ways they drift:

- **The interface reveals steps the trace omits.** A real inference
  interface makes the player locate the premises, pick the rule from a
  shelf that has other rules on it, and state the conclusion.
  Whether those are one unit or three is a registry question, but it can
  only be asked once the gesture exists.
- **The interface admits routes the author did not think of.** A shortcut
  through a tool, or a tie between two methods, only shows up if someone
  searches the interface's state graph.
- **Co-occurrence merges are artefacts of the bank.** Two steps that always
  appear together in the hand traces are merged into one atom. A realized
  gate for one of them shows whether they separate.

So the trace is read off the interface, and the hand trace is a test.
(Superseded by note 15 §7.16 and note 40 F4: the trace is written and
checked first; these drifts are caught by the conformance gate G10, which
fails any admitted route that matches no stored trace.)

## 2. The skill-module contract

Each unit gets one module, named by its registry id. It declares:

| Part | What it is | Checked by |
|---|---|---|
| `id`, `role` | the registry production it owns (execute, infer, recognize, choose, scope) | G1 |
| input, output types | what a hole of this unit is given and returns | G1, G9 |
| moves | the committing moves it adds to the workspace, each with a step label; a joint gesture is a declared ordered bundle that commits once | G1, G3 |
| effects | each move's effects, from the domain's closed list of primitive effects | G3 |
| menus | at each choice or recognition site, the options offered, the foils and why each foil is there (the confusion it detects), and the stated response model (theory/25 C3) | G8 |
| holes | which moves need another unit's value, typed by callee and input | G1, G9 |
| checker | is an output correct for an input | G4 |
| annotations | per move: the goal text (shown first) and the direction (shown after the delay), taken from the trace step the move realizes (its reason, and its rule applied to its inputs; note 15 §7.16), never written separately; per foil: the explanation shown when a lesson refuses it | G4, G10, review |
| gate items | whole unsupplied tasks: givens generator, goal, move budget, palette mask if any, and the annotated solution script | G4–G7 |
| lesson items | worked examples (guide scripts), practice items; may supply work | review |

The domain kit supplies everything that is floor: what a drawing tool
draws by itself while it is dragged (tool physics), keeping marks attached
to the parts they label, the layout, labels for new objects. Nothing in the
kit may produce a statement, a result or an object the player didn't make.

### Subject specifics

How the contract applies to a particular subject (its workspace, gestures
and first skills) is written next to that subject's content, not here,
because the person who will learn the subject reads these notes (decision
2026-11-25, below). For Book I it is
`content/euclid-book1/interfaces.md`. One general rule that every kit
follows: a step that states a result (a conclusion, a computed value) is
always a player commit, including its reason; the interface never writes a
result, and a wrong result, wrong premise or wrong rule can all be
committed and are graded.

## 3. How problems, annotations and the registry link

```
traces.py REGISTRY ──export──► registry.json ◄── skill modules declare ids
                                     │
skill modules + gate items ──enumerate routes──► derived/routes.json
                                                  (traces.py format,
                                                   per item: routes,
                                                   d+/d-, units ∩ and ∪)
                                     │
            containment.py (DAG thread) builds the DAG from derived
            routes for realized gates, hand traces for the rest
                                     │
            gate G6 rebuilds and diffs against the committed DAG
```

- The registry stays the DAG thread's, in `traces.py`. A small export
  writes it to JSON so the TypeScript side reads the same ids. A module
  that owns an id the registry lacks fails G1; the fix is a registry change
  requested from the DAG thread, never a local id.
- **Route enumeration** runs the real module code headless: breadth-first
  over canonical workspace states (sets, so reorderings of independent
  moves collapse), carrying the set of units used, up to the item's move
  budget. It reports every successful route as a production-id list, the
  intersection and union of units at accepting ends (theory/25 C1), and the
  two distances d₊/d₋ for the item's claim (§7.12 item 6). If the search
  cannot finish within its limits the item fails; a cutoff is never read as
  "no other route".
- **Annotated solutions** are the item's worked solution (its trace, note
  15 §7.16), walked through the item's own interface: each trace step is
  one move, and its annotation is the step's own reason and rule. The same script is the lesson's worked
  example, the correction after a failure, and the solvability witness. Its
  call tree pulls in each hole's own script, so a unit's explanation is
  written once.
- **Logs** follow theory/25 C1a: move id, owning unit, step label, hole
  slot and frame, compact or expanded, onset, drag start, release, menu
  offered, hover, undo, guide reveal time and directed/unaided. Time is
  exclusive per node.

## 4. Automated gates

Run by `npm run gates` on every module, and again on every caller when the
registry or base changes. A module ships only when all pass.

| # | Gate | How it is checked |
|---|---|---|
| G1 | **Contract** | Every move has exactly one owning unit and a step label in the registry or base; one module per unit; holes typed by a registered callee. |
| G2 | **Mode blindness** | Type-level (no mode parameter on moves, menus, apply, preview), plus a property test: on random walks, lesson and test offer identical moves and reach identical states. |
| G3 | **No automation** | Every effect a move or the glue produces is either base/floor or a player commit of its own unit; previews show only floor effects; checkers only score committed answers. Static audit of declared effects plus a dynamic check that each unit-typed effect in a run traces to one commit. |
| G4 | **Solvability** | Each item's annotated script, run through the guide in test mode, passes the checker; geometry scripts replay on fresh givens (90 draws bounds the failure rate at 5% with 99% confidence, §7.9 item 9). |
| G5 | **Guide never plays** | The guide runner has no way to apply a move; a property test that it advances only on player move events, and that the goal is shown before the direction. |
| G6 | **Edges from real traces** | Enumerated routes written to `derived/routes.json`; `containment.py` rebuilt on them; the resulting DAG must equal the committed one, or the diff goes to the DAG thread as a trace change. |
| G7 | **One new unit, no shortcut, no tie** | From the derived routes: each gate item's routes share the claimed unit (∩ contains it); the item's new units on the DAG are exactly one; where a shortcut exists, d₊ ≤ budget < d₋; routes whose unit sets differ are reported as ties. A search that is not exhausted fails G7 and publishes a partial certificate (§4.1). |
| G8 | **Wrong options** | Every choice or recognition site has at least two committable options; each foil is committable, is graded wrong by the checker, and names the confusion it detects; required confusable pairs are both present; nothing in the rendering marks the right option (no disabled foils, no snapping to the answer only). Guess floor 1/m recorded. |
| G10 | **Trace conformance** (note 15 §7.16) | Before the interface is built, each item's worked solution passes the step check (every step's result follows from its recorded inputs by its recorded rule; no answer-only step). Then, per item and seed, the interface's admitted routes are the trace's steps in an allowed order, one commit per step with the step's result; a step with no commit or a commit with no step fails. Implemented in `interfaces/src/engine/conformance.ts` (with note 15 §7.16 rules 8–11). |
| P | **Procedure P produced the units** | `procedure/check.py --stage translate` on the subject: stored domain, step-checked worked solutions, split and anchors, every DAG unit an atom of the split, and the translation record of note 15 §7.18. Implemented; see `procedure/README.md`. |
| G11 | **Presentation** (note 15 §7.18 rule 13) | Every move declares the mode (drag or entry) and template the translation record assigns its step type, every commit on an admitted route has an assigned mode, and the prompt has at most two sentences. Implemented in `interfaces/src/engine/gates.ts` (`g11Presentation`). |
| G12–G16 | **Carriers, display timing, counts, columns, support** (note 15 §7.18 rules 4, 7–9, 11–13) | Operands are visible published carriers whose origins are exactly the trace step's inputs and the product is shown with the player's value (G12); nothing visible or previewed shows a pending result and display code never consults a checker (G13); m, a, e at every commit with ε, N and the record's e, plus the item guess rate (G14); E_v from the routes equals the record and agrees with the DAG (G15); replay at every recorded parameter (G16). `interfaces/src/engine/presentation.ts`. |
| G9 | **Log is complete** | Replaying the log reproduces the final state and the call tree; every required field is present; returns close only their own slot. |

### 4.1 Certifying a route set (theory 37)

G6 and G7 rest on the route set, so the route search is itself gated.
The rules taken from [theory 37](../theory/archive/37-certifying-route-sets-answer.md):

- **Admitted** means a success with no smaller successful subset. The
  search checks this over sets of commits, so a commit's key must not
  depend on labels or on the order premises were picked. Keys are tested
  by searching the script's own moves alone (below): a key that splits
  one commit into two shows up as the script failing to find itself.
- **Order matters for decision events.** A set key shares all orders of
  the same commits, so every success is replayed in every order and each
  distinct event sequence is its own route.
- **Exhaustion is reported, never assumed.** A search that stops at the
  state limit publishes a partial certificate instead of a route set:
  the completed depth k; the shortest admitted length (exact if found by
  k, otherwise between k+1 and the shortest proved witness); forced ⊆
  ∩ and possible ⊇ ∪ over the witnesses; units witnessed on some routes
  and absent from others (a certified tie; a decision event that appears
  only on some orders is not a unit of the gate and fails it only if the
  claim needs it, note 15 §7.15 item 11); and the claim's two
  distances as bounds.
- **Witnesses.** The routes found by depth k, plus an exhaustive search
  restricted to the moves of the item's own script. Every subset of the
  script's moves is in that search, so each minimal success it finds is
  admitted for the whole item.
- **Disposition.** A certified tie or bypass within the cap rejects the
  item as written. Otherwise it stays provisional and earns no credit; if
  routes exist by k, lowering the cap to k is offered as a format change
  priced as in theory 37 Q3; with none by k, a cap of k is unsolvable.
- **Long items.** Before building one, price the search: exact methods
  whose cost does not grow with the construction sets (a bounded symbolic
  encoding, goal regression, symmetry or order reductions) are exact only
  under the conditions theory 37 states, and each must keep the
  smaller-competitor test. Calling a tool as one macro move is exact only
  when the provider passes the Q2 checks (entry and return fixed by the
  contract, no caller uses an intermediate object, matching and minimality
  preserved). Otherwise choose among givens, palette mask, tighter cap or
  split by declared cost (Q3).

## 5. Independent review and playtest

Automated gates check the rules, not whether an interface teaches well.
For that, each batch gets a **fresh reviewer** (a separate agent with no
access to my reasoning) who receives the standards (decisions, note 15
§§7.9–7.17, brainstorm 07 and this note), the code, the stored worked
solutions, and screenshots or a recording of each item played in lesson and
test mode. For each worked solution the reviewer answers note 15 §7.16 rule
2's question: would a careful teacher accept this as showing every step a
learner takes? The reviewer checks
the rubric below and tries to break the gates (a route the enumerator
missed, a cue that gives away a choice, an annotation that does the
thinking). Findings and my decision on each go into the batch's log, as
the DAG review did.

**Rubric for an ideal teaching interface** (what the reviewer scores):

1. The gesture matches the mental step: one commit per unit, and the thing
   dragged is the thing reasoned about.
2. The figure is the workspace: statements live on the figure as marks, the
   ledger only lists them with their reasons.
3. Every plausible error can be made, and each named error has a lesson
   explanation of why it fails, not just that it fails.
4. Annotations say why, not only what; the goal comes first, the direction
   after the delay.
5. The same unit looks and works the same everywhere it is used.
6. Nothing on screen gives away an open decision (layout, colour, snapping,
   ordering of options).
7. No chrome the step does not need.

**No playtest by the learner.** The project lead is the learner for the test
subject, so he does not review or play its problems, lessons or
annotations (decision 2026-11-25). Quality of subject content rests on the
automated gates and the fresh reviewers. Human testing of the engine's
feel (gestures, guide pacing, layout) uses content from a subject he
already knows, such as the 4th-grade slice, built on the same engine and
domain-independent parts.

## 6. First vertical slice

A few skills at the bottom of one chain of the test subject's DAG, chosen
so the slice exercises every layer: a single inference on its own, a
second inference that the hand traces currently merge with it, a
construction that uses both inside it, and a construction that calls that
construction as a tool, filled compact (cite) or expanded (redo it), which
is the composition test. The list is in the subject's own interface note.

The slice is done when all nine gates pass on it, the derived routes are
handed to the DAG thread, and the fresh review is back.

## 7. Questions the slice will raise for the DAG thread

Registry and procedure questions go to the DAG thread (and procedure-only
ones to `docs/theory`), not decided here. The ones already visible:

- Is locating an inference's premises part of the inference unit or its
  own recognition unit? The interface makes it a separate tap; the
  registry decides the key.
- Does picking the rule from a shelf with other rules on it add a choice
  and negative judgments at every inference site (§7.15 item 5)? If so,
  each item's palette becomes a design input with DAG consequences.
- What palette does a single-step gate declare: base plus its own unit,
  or everything before it in the order?
- Plan choices whose grounds are unrecorded are not posed as separate
  commits by any interface; they show only through the moves made. Are
  they graded steps (§7.13 item 5)?
