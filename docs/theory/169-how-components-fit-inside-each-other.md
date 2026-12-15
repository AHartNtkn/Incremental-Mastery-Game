# 169. How components fit together into problems and puzzles

**Status:** open (revised 2026-12-12 after clarifying that components are reusable building blocks, not
ready-made problems, and that intermediate steps are never judged right or wrong). Governs: the component
library's framework (`interfaces/src/library/`), what a component maker builds (procedure/tasks.md job 4),
and how problems and puzzles compose components (jobs 5 and 7).

**Why this was revised.** The earlier version of this note defined each library entry (`ComponentDef`) as a
ready-made parameterized problem (`start(givens)` with a built-in `result(state)` slot) and ran a per-step
judge (`Rules.judge`) on every drop. Both contradict the accepted architecture:
1. A component is a reusable Dragology building block representing pieces and manipulations—never a
   ready-made problem, and with no goal or answer of its own (`interfaces/README.md`, "Components are
   building blocks, not problems"; `P.md`, Step 5).
2. Intermediate steps and intermediate components have no notion of "right" or "wrong" and are never judged;
   only a problem's final submission is checked against what the problem asks for (`docs/design.md`, "Blame
   and credit go to the right skill"; `interfaces/README.md`, "The interfaces" and "Components work on any
   values").

## 1. The constraints

From accepted text (`interfaces/README.md`, `P.md`, `docs/design.md`, `procedure/tasks.md`) and note 163:

- **(C1) Components are building blocks, not problems.** Each skill is represented in the shared library by
  the component or components that hold its pieces and manipulations. A component has no goal, no answer
  slot, and no pass/fail check of its own.
- **(C2) Problems and puzzles are assembled from components.** A problem (job 5) or puzzle (job 7) composes
  the target skill's component(s) with whatever other components it needs (such as equation workspaces,
  arithmetic tools, or other skills' components), plus the problem's own starting state and final-submission
  check (or, for a puzzle, its multi-objective scoring). A skill's problems do not all have to use the same
  composition (`interfaces/README.md`, `P.md` "The problem writer is free").
- **(C3) Playground model; no intermediate judging.** Every interface is a playground: legal moves apply the
  component's rules to whatever pieces the player manipulates, with no legal move blocked or judged right or
  wrong. Only final submission passes or fails against what the problem asks for.
- **(C4) Step and timing recording.** A drag that works a skill's component belongs to one step of that skill (a step may take several); other drags, such as bringing work back into view or connecting components, belong to no skill and count for nothing. The interface records which steps were
  taken (tagged by the skill/component they belong to) and how long each took, so timing credit and blame go
  to the right skill on a solved problem and walkthroughs can highlight only the steps of the target skill.
- **(C5) Same component everywhere.** Wherever a problem or puzzle involves a skill, that skill's component
  is brought in from the library and acts the same as in its own lessons.
- **(C6) Multimodal, physical-feeling manipulation.** Where helpful, components support linked simultaneous
  views of the same object that can be manipulated independently (`interfaces/README.md`, "No textbook
  questions").
- **(C7) Clean-room separation.** Whoever builds a component (job 4) or writes a problem (job 5) never sees
  the skill side's collected problems or solutions (`procedure/tasks.md`).

## 2. What follows for the framework

- **Separation of component and problem:**
  - A **library component** defines a reusable piece/manipulation (or linked set of views) over shared
    domain values: how it renders, what legal drag manipulations it offers on pieces in a workspace, and how
    each drag updates the workspace state and logs a step record tagged with its skill and elapsed time. It
    exposes *no* problem-level `start(givens)` and *no* final answer checker.
  - A **problem** defines a workspace assembled from one or more library components, an initial workspace
    state, a final-submission predicate (what the problem asks the end state to satisfy), and a worked
    solution (a sequence of drags in that workspace, used only as a guide for the worked example, failed-try
    walkthrough, and expected duration—never as the sole accepted route).
- **Composition without nesting-as-subroutine:** Because components are manipulations over shared workspace
  pieces (for instance, applying commutativity inside an equation workspace alongside arithmetic
  manipulations), composition cannot assume every interaction is a rigid caller→callee subroutine box with a
  fixed return slot. Components must be able to compose both **side-by-side / embedded** (e.g. via
  Dragology `embed`) and **as manipulations over shared objects/views** in a workspace.
- **No per-step judge in runtime:** `Rules.judge` is not part of the framework. Only the problem's final
  submission check runs at submit time.
- **Walkthroughs:** Because step records tag which skill's component each drag belongs to, a walkthrough of
  the worked solution highlights only the drags belonging to the skill being taught and leaves prerequisite
  skills' drags to the player.

## 3. Open design work

- **The concrete TypeScript composition API (`interfaces/src/library/framework.ts`).** The current
  `ComponentDef<S>` in `framework.ts` still reflects the retired model (one skill = one ready-made problem
  template with `start(givens)` and `result(state)`). It needs to be redesigned around:
  1. Shared domain object / view types that components in a subject operate on so independently built
     components (job 4) compose cleanly.
  2. A workspace/problem container type (`ProblemDef`) that combines chosen library components, an initial
     state, a final-submission checker, and a worked-solution guide.
  3. Uniform step-timing and skill-attribution logging across composed components.
