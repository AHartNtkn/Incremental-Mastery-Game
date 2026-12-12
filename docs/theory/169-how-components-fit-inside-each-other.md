# 169. How components fit inside each other

**Status:** answered (Claude, 2026-12-09). Governs: the component library's framework
(`interfaces/src/library/`), what a component maker builds and hands back (procedure/tasks.md job 4),
and what the problems, interfaces and durations stages read from a component.

**Why it was asked.** The skills of a graph built by `procedure/dag.py` are a form and a method: each one
takes named givens, produces a result judged by a named checker, contains other skills, and applies some
rules of the step library as its own steps (`skills.json`). The interfaces text says a contained skill's
component sits inside the calling skill's interface, and that "one framework makes components fit inside
each other". No such framework existed. The library held templates filled in per step type, which
note 163 §4 found fail its test 1. So the question is what a component is, for a skill of that shape,
such that each component can be built on its own by one maker and every skill's interface is still
assembled from the components that already exist.

## 1. The constraints

From the accepted text (interfaces/README.md, P, design.md, tasks.md), and from note 163 §3, which
works out the tests every component is judged by:

- **(C1)** "Each skill has its component in the library, and what that component is follows from the
  skill's own definition. When one skill's work calls another, the called skill's component sits inside
  the calling skill's interface, and the player does that step with it there just as in its own lessons."
- **(C2)** "Components work on any values. A component applies its rules to whatever values the problem and
  the player give it, and only the final submission is judged against what the problem asks for, never
  against a stored solution."
- **(C3)** "Every drag is one step, so the interface records, for every attempt, which steps were taken and
  how long each took, without judging any step right or wrong."
- **(C4)** "Any valid route counts ... the stored solution is a guide, never the only accepted route."
  "Every problem is something the player builds or carries out with the pieces on the screen, and the
  end state they reach is their answer."
- **(C5)** P step 5 rules 1 to 3: a move does what the rule does to whatever it's given, and no legal move
  is blocked or judged right or wrong; nothing gives the answer away; what the player must work out starts
  out not worked out.
- **(C6)** "The walkthrough spells out only the steps the problem is about. Steps that use skills the
  player already has are left for them to do without instructions." "The worked example is shown in the
  same interface as the problems."
- **(C7)** tasks.md job 4: whoever builds one skill's component sees the skill's definition and the
  component library, never the collected problems or solutions.
- **(C8)** Note 163 §3, tests 1 to 6.

## 2. What follows

**A component starts from the givens alone (C2, C5 rule 3).** A component is a function from a problem's
givens to a starting state. Nothing else enters it: not the result, not a worked solution. So the same
component poses any problem of its skill, and what the player must work out starts out not worked out.

**Only the final submission is judged (C2, C4).** The component is a playground: it constrains what pieces
exist and what manipulations are legal, and says which piece of its state is its result, if one has been
made. Intermediate steps and intermediate component states have no notion of "right" or "wrong" and are
never judged. On final submission, a problem passes when the skill's checker (`produces`) accepts the end
state's result on the problem's givens. Nothing about the route is checked, so any valid route counts.

**Every drop is one step, recorded for timing and walkthroughs (C3, C1).** In a skill's own interface, each
drop either applies one of the skill's own manipulations, or works inside a contained skill's component. A
drop records which step was taken (its rule, inputs and resulting state) and how long it took, never
whether it was "right" or "wrong" (C5 rule 1). A drop inside a contained component is recorded by that
component in the same way, so the record of a whole attempt is a tree: each record sits under the chain of
skills it was made in. On a solved problem, timing credit and blame go to the skill whose component the
time was spent in (design.md, "Blame and credit go to the right skill").

**A base step is carried out by the component (P, "Where the graph starts"; C8 test 2).** The base is
what every player can already do, and "anything in the base is never taught or checked". So a base step
is no skill, and R1 of note 163 ("no interface ever performs a step that is a skill") doesn't reach it.
In a base step, the player still chooses which pieces it works on, because that choice belongs to the
skill whose method contains the step (P). The component then works out the result by the base rule. No
place, line or set of options is offered for a base result, since there is nothing in it for the
learner to get wrong (note 163 test 2). The drop is recorded like any other, with the base rule's name,
so its time is counted.

**One step is one drag (C8 test 4; P, "One step, however it is written").** Choosing what a step works on
and doing the step are one step. So the drag that picks a step's pieces also does the step, for example
dropping one piece on another, or a tool on the pieces. Filling slots first and applying a tool after
takes several drags for one step, and fails test 4.

**A contained skill is called, not copied (C1).** The calling component holds the contained component's
whole state at a place in its own state, and draws it there with that component's own drawing.
Dragology's `embed(draggable, path)` does exactly this: the contained component's drags and state
changes are lifted back into the caller's state unchanged. So a contained component acts the same
everywhere it appears (note 163 test 5), and it never needs to know who called it. What the caller
supplies is the givens of the call, which are pieces of its own state. Which pieces the call works on is
part of the caller's step that makes the call (P: a step that only decides what a step works on belongs
to the skill whose solution contains it). It is recorded as a call record naming the contained skill and
the values passed. When the call's own result is made, that piece is available to the caller, with no
intermediate pass/fail check on it.

**A caller's layout doesn't depend on what a contained component holds.** Dragology previews each drop
by drawing the states it could lead to and comparing where the dragged piece lands in each. If the caller
moved or scaled a contained component by its result, a drop inside it would be previewed somewhere else
and land nowhere. So the caller fixes where and how large the contained component is drawn, and it
shows the call's result as a piece of its own.

**A skill only some cases use is called in those cases.** A skill's cases may use a skill that its other
cases don't (`case_uses` in skills.json). That skill is still a prerequisite, because the skill's problems
must include every case (P step 4 and "A skill's problems"). Where a case does, its step is that skill's own step, so R1 of note 163 applies: the caller calls its
component there, and never does the step itself.

**A choice between methods is a component like any other.** A `choose:` skill contains the skills of the
methods it chooses between. Its component offers each method's component, and the player's step is which
one to call. This is the same call record, so the framework needs nothing extra for it.

**The walkthrough and the worked example need only the record (C6).** Each record names the skill it was
made in. A walkthrough shows instructions for the records whose skill the problem is about and leaves
the others to the player. So these need no field of their own in a component.

**What a maker builds (C7).** One module per skill: its skill id, its starting state from the givens,
its drawing with drags, and its result. The module uses the components of the skills it contains from
the library, never a copy of them. A maker sees the skill's definition, the definitions of the skills it
contains, and the library. No per-step judge is part of the runtime; only final submission is checked
against what the problem asks for.

## 3. The contract

In `interfaces/src/library/framework.ts`:

- `ComponentState`: any plain object with `steps`, the records of the drops made in this component, in
  order.
- `StepRecord`: either `{kind: "own", rule, inputs, result}` or `{kind: "call", skill, at, givens}`. `at`
  is where in the state the contained component's state is held.
- `ComponentDef<S>`: `{skill, start(givens): S, draggable: Draggable<S>, moves(state): S[], dragged(to): string, result(state): value | undefined, size?}`.
  `moves` is every state one drop in this component's own drawing leads to, the same target states its drag
  specs offer; `allMoves(def, state, lib)` adds each held call's moves lifted into the caller's state. The
  interfaces stage replays worked solutions and measures guessing on them (note 170).
  `dragged(to)` names the drawn piece whose drop leads to `to`, and `draggedPiece(def, from, to, lib)` gives that
  id with the chain of call places down to the component the drop is made in, so a walk can point at the piece.
- `own(state, rule, inputs, result, next)`: the state a drop leads to, with the own-step record
  appended. A component's drag specs build their target states with it, so a drop can't change the state
  without recording the step.
- `call(state, def, at, givens)`: the state with the contained component started on those givens at
  `at`, and the call record appended.
- `records(def, state)`: the tree of records in an end state, each with the chain of skills it was made
  in, for timing attribution and walkthroughs. On final submission, only the end state's result is checked
  against the skill's checker.

The library's index maps each skill id to its component. A subject is finished when every skill of its
graph is in the index (interfaces/README.md, "The library is kept apart from the skill graph").

## 4. What this leaves open

- **What kind of value each given is.** `skills.json` names each given but not its sort, so a maker
  can't tell a whole number from a figure. The skill side's definitions add each given's sorts (asked
  of the solver-handoff thread on 2026-12-09).
- **Guessing (note 163 test 6, design.md "How rarely guessing can pass").** It is measured over an item,
  the problems posed together, by the interfaces stage. A component's part is only to be the design
  guessing beats least among those that pass tests 1 to 5.
