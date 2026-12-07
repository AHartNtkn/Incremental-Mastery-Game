# Brainstorm 08: how the teaching interfaces are organized and quality-gated

The project lead's ask (2026-11-25):

> "Writing one real problem" requires tight integration with the
> declarative dragging interfaces. These must be developed to act as ideal
> teaching aids for each of the skills. Think carefully about the best way
> to organize and quality gate this.

This note is the organization and the gates. It builds on
[brainstorm 07](07-composing-skill-interfaces.md) (one interface per unit,
holes, no automation, annotated guides), P §§7.9–7.18, and the decisions of
2026-11-24 to 2026-12-01.

## 0. Short answer

1. **Three layers, one direction of dependency.**
   - an **engine** that knows nothing about any subject: the
     skill-interface contract, holes and call trees, the move log,
     lesson/test/guide modes, the guide runner, the route search and the
     gate runner;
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
2. **Modes cannot change moves, because modules never see the mode.** The
   functions that offer moves, build menus, apply moves and render previews
   take no mode argument.
3. **Automated gates** every module must pass (§4). A fresh read (§5) only
   when someone has a specific doubt it would settle (CLAUDE.md binding
   rule 3).

## 1. The worked solution comes first

The stored worked solution (the trace) is written and step-checked first,
and the interface is compiled from it (P §7.16, note 56 §4). The route
search runs the real interface to find what the traces don't cover:
shortcuts, untraced methods and ties between methods. The conformance gate
G10 fails any route it finds that matches no stored trace.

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
| annotations | per move: the goal text and the direction, taken from the trace step the move realizes (its reason, and its rule applied to its inputs; P §7.16), never written separately | G4, G10, review |
| gate items | whole unsupplied tasks: givens generator, goal, move budget, palette mask if any, and the annotated solution script | G4, G10 |
| lesson items | worked examples (guide scripts) and practice items | review |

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

- The registry of productions is the subject's `procedure/productions.py`.
  Modules declare its ids; a module that owns an id the registry lacks
  fails G1, and the fix is a registry change, never a local id.
- **Route search** runs the real module code headless: breadth-first over
  canonical workspace states (sets, so reorderings of independent moves
  collapse), carrying the set of units used, up to a fixed state limit. It
  is never required to finish, and a search that stops early is not a
  failure (P §7.15 item 12). Each route found is checked against the
  stored traces (G10).
- **Annotated solutions** are the item's worked solution (its trace, P
  §7.16), walked through the item's own interface: each trace step is
  one move, and its annotation is the step's own reason and rule. The same script is the lesson's worked
  example, the correction after a failure, and the solvability witness. Its
  call tree pulls in each hole's own script, so a unit's explanation is
  written once.
- **Logs** follow theory/25 C1a: move id, owning unit, step label, hole
  slot and frame, compact or expanded, onset, drag start, release, menu
  offered, hover, undo, guide reveal time and directed/unaided. Time is
  exclusive per node.

## 4. Automated gates

Run by the subject's `gates` stage (`interfaces/scripts/run_gates.ts`) on
every compiled item. A module ships only when all pass.

| # | Gate | How it is checked |
|---|---|---|
| G1 | **Contract** | Every move has exactly one owning unit and a step label in the registry or base; one module per unit; holes typed by a registered callee. |
| G2 | **Mode blindness** | Type-level (no mode parameter on moves, menus, apply, preview), plus a property test: on random walks, lesson and test offer identical moves and reach identical states. |
| G3 | **No automation** | Every effect a move or the glue produces is either base/floor or a player commit of its own unit; previews show only floor effects; checkers only score committed answers. Static audit of declared effects plus a dynamic check that each unit-typed effect in a run traces to one commit. |
| G4 | **Solvability** | Each item's annotated script, run through the guide in test mode, passes the checker; scripts replay on fresh instances (90 draws bounds the failure rate at 5% with 99% confidence, P §7.9 item 9). |
| G5 | **Guide never plays** | The guide runner has no way to apply a move; a property test that it advances only on player move events, and that each step shows its goal and, once its delay passes (zero in the game), its direction. |
| G8 | **Wrong options** | Every choice or recognition site has at least two committable options; each foil is committable, is graded wrong by the checker, and names the confusion it detects; required confusable pairs are both present; nothing in the rendering marks the right option (no disabled foils, no snapping to the answer only). Guess floor 1/m recorded. |
| G10 | **Trace conformance** (P §7.16) | Before the interface is built, each item's worked solution passes the step check (every step's result follows from its recorded inputs by its recorded rule; no answer-only step). Then, per item and seed, the interface's admitted routes are the trace's steps in an allowed order, one commit per step with the step's result; a step with no commit or a commit with no step fails. Implemented in `interfaces/src/engine/conformance.ts` (with P §7.16 rules 8–11). |
| P | **Procedure P produced the units** | `procedure/check.py --stage translate` on the subject: stored domain, step-checked worked solutions, split and anchors, every DAG unit an atom of the split, and the translation record of P §7.18. Implemented; see the procedure README (removed 2026-12-07; see git history). |
| G11 | **Presentation** (P §7.18 rule 13) | Every move declares the template the translation record assigns its step type (every step is a drag, P §7.18 rule 8), every commit on an admitted route has an assigned mode, and the prompt has at most two sentences. Implemented in `interfaces/src/engine/gates.ts` (`g11Presentation`). |
| G12–G16 | **Carriers, display timing, counts, support** (P §7.18 rules 4, 7–9, 11–13) | Operands are visible published carriers whose origins are exactly the trace step's inputs and the product is shown with the player's value (G12); nothing visible or previewed shows a pending result and display code never consults a checker (G13); m, a, e at every commit with ε, N and the record's e, plus the item guess rate (G14); replay at every recorded parameter (G16). `interfaces/src/engine/presentation.ts`. |
| G9 | **Log is complete** | Replaying the log reproduces the final state and the call tree; every required field is present; returns close only their own slot. |

## 5. Independent review and playtest

Automated gates check the rules, not whether an interface teaches well.
When someone has a specific doubt that a fresh read would settle, a
**fresh reviewer** (a separate agent with no access to the builder's
reasoning) receives the standards (the decisions, P §§7.9–7.18,
brainstorm 07 and this note), the code, the stored worked solutions, and
screenshots or a recording of each item played in lesson and test mode.
For each worked solution the reviewer answers P §7.16 rule 2's question:
would a careful teacher accept this as showing every step a learner takes?
The reviewer checks the rubric below and tries to break the gates (a route
the search missed, a cue that gives away a choice, an annotation that does
the thinking). Its findings are advice, not a gate.

**Rubric for an ideal teaching interface:**

1. The gesture matches the mental step: one commit per unit, and the thing
   dragged is the thing reasoned about.
2. The figure is the workspace: statements live on the figure as marks, the
   ledger only lists them with their reasons.
3. Every plausible error can be made, and is graded wrong.
4. Annotations say why, not only what; each step shows its goal and its
   direction together.
5. The same unit looks and works the same everywhere it is used.
6. Nothing on screen gives away an open decision (layout, colour, snapping,
   ordering of options).
7. No chrome the step does not need.

**No playtest by the learner.** The project lead is the learner for the
test subject, so he does not review or play its problems, lessons or
annotations (decision 2026-11-25). Quality of subject content rests on the
automated gates. Human testing of the engine's feel (gestures, guide
pacing, layout) uses content from a subject he already knows, such as
grade 4, built on the same engine.
