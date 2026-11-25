# Brainstorm 08: how the teaching interfaces are organized and quality-gated

2026-11-25. Anthony's ask:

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
   - a **domain kit** per subject (Euclid first): the shared figure and
     proof workspace, the base gestures (join, circle, extend, mark a
     crossing), the rule shelf, the visual vocabulary;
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
   Anthony's playtest is the last word on whether a skill is taught well.

## 1. Why the interface has to be the source of the traces

The DAG thread's provisional edges (42 of 68) all start at generated
single-step gates with no realized item. Realizing them by hand-writing a
problem and then hand-writing its trace repeats the failure the review
found: what the trace says and what the interface lets the player do drift
apart, and nobody notices. Three concrete ways they drift:

- **The interface reveals steps the trace omits.** A real inference
  interface makes the player locate the premises on the figure, pick the
  rule from a shelf that has other rules on it, and state the conclusion.
  Whether those are one unit or three is a registry question, but it can
  only be asked once the gesture exists.
- **The interface admits routes the author did not think of.** A shortcut
  through a tool, or a tie between two methods, only shows up if someone
  searches the interface's state graph.
- **Co-occurrence merges are artefacts of the bank.** `inf.trans_seg` is
  merged into `inf.radii` today only because they always appear together in
  the hand traces. A realized gate for the radii inference shows whether
  they separate.

So the trace is read off the interface, and the hand trace is a test.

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
| annotations | per move: the goal text (shown first), the direction (shown after the delay), the why; per foil: the explanation shown when a lesson refuses it | G4, review |
| gate items | whole unsupplied tasks: givens generator, goal, move budget, palette mask if any, and the annotated solution script | G4–G7 |
| lesson items | worked examples (guide scripts), practice items; may supply work | review |

The domain kit supplies everything that is floor or base: drawing what a
compass draws while it is dragged (tool physics), keeping marks attached to
the parts they label, the ledger's layout, labels for new points. Nothing
in the kit may produce a statement, a point the player didn't mark, or an
equality mark the player didn't place.

### What this means for Euclid

- **Constructions:** the player drags a compass from a centre to a point,
  joins and extends with a straightedge, and marks a crossing by tapping it
  (base gestures, performed by the player, never automatic: the prototype's
  auto-intersections go).
- **Inferences** are statement-and-reason, the way a careful written proof
  is: the player drags a rule card from the shelf to the ledger, fills its
  premise slots by tapping figure parts, then places the conclusion marks
  (ticks on the two segments, arcs on the two angles) on the figure. The
  interface never writes a conclusion. A wrong conclusion, a wrong premise,
  or the wrong rule can all be committed and are graded.
- **The shelf is a menu.** It offers the rules whose conclusion sort matches
  the goal sort, from the palette the item declares (note 15 §7.12 item 3).
  Choice and recognition events are emitted by the engine from the menu at
  each commit site, not written by authors.
- **Recognition** (find the two triangles matching SAS data) is a drag of a
  triangle outline onto another with a vertex correspondence; foils are the
  confusable pairs that menu coverage requires.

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
- **Annotated solutions** are move scripts in the item's own interface, each
  step a move id plus annotation. The same script is the lesson's worked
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
| G7 | **One new unit, no shortcut, no tie** | From the derived routes: each gate item's routes share the claimed unit (∩ contains it); the item's new units on the DAG are exactly one; where a shortcut exists, d₊ ≤ budget < d₋; routes whose unit sets differ are reported as ties. |
| G8 | **Wrong options** | Every choice or recognition site has at least two committable options; each foil is committable, is graded wrong by the checker, and names the confusion it detects; required confusable pairs are both present; nothing in the rendering marks the right option (no disabled foils, no snapping to the answer only). Guess floor 1/m recorded. |
| G9 | **Log is complete** | Replaying the log reproduces the final state and the call tree; every required field is present; returns close only their own slot. |

## 5. Independent review and playtest

Automated gates check the rules, not whether an interface teaches well.
For that, each batch gets a **fresh reviewer** (a separate agent with no
access to my reasoning) who receives the standards (decisions, note 15
§§7.9–7.15, brainstorm 07 and this note), the code, and screenshots or a
recording of each item played in lesson and test mode. The reviewer checks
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

Anthony playtests each batch; his verdict overrides the rubric.

## 6. First vertical slice

The bottom of the construction chain, which exercises every layer:

- `gate:inf.radii`: the radii inference on its own (inference ledger, rule
  shelf, conclusion marks). Its item also shows whether `inf.trans_seg`
  separates from it.
- `gate:inf.trans_seg` if it separates.
- `equilateral-on-segment`: construction canvas, base gestures, the circle
  choice among base tools, inference holes inside a construction.
- `copy-segment-to-point`: the equilateral construction used as a tool, as
  a hole filled compact (cite) or expanded (draw it again), which is the
  composition test.

The slice is done when all nine gates pass on it, the derived routes are
handed to the DAG thread, and the fresh review is back.

## 7. Questions the slice will raise for the DAG thread

These are registry and procedure questions, so they go to the DAG thread
(and procedure-only ones to `docs/theory`), not decided here:

- Is locating an inference's premises part of the inference unit or its
  own recognition unit? (The interface makes it a separate tap; the
  registry decides the key.)
- Does picking the rule from a shelf with other rules on it add a choice
  and negative judgments at every inference site of every rider (§7.15
  item 5)? If so, the shelf's palette per item becomes a design input with
  real DAG consequences.
- What palette does a single-step gate declare: base plus its own unit, or
  everything before it in the order?
