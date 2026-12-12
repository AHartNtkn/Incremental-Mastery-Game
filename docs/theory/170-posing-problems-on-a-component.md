# 170. How a skill's problems are posed and checked

**Status:** open (revised 2026-12-12 after clarifying that problems are assembled from reusable components
rather than parameterized onto one pre-packaged skill component, and that only final submission is judged).
Governs: how job 5 problems are represented, replayed for worked examples/durations, and checked against
`MAX_GUESS` and wrong methods (`interfaces/scripts/package_library.ts`, `procedure/durations.py`).

**Why this was revised.** The earlier version of this note assumed each skill had one ready-made component
taking a single `givens` dict, reduced a problem to a `givens` dict + a formal step-library trace, and
defined passing as *"every player's step is right, judged by its rule."* Under the accepted architecture:
1. A skill's problems are assembled freely from library components (`interfaces/README.md`, "Components are
   building blocks, not problems"; `P.md`, "The problem writer is free"). Different problems for the same
   skill may compose different sets of components, require multiple decisions, and use different layouts.
2. Intermediate steps are never judged right or wrong; only final submission passes or fails
   (`docs/design.md`, "Blame and credit go to the right skill"; `interfaces/README.md`, "Components work on
   any values").

## 1. What each problem of a skill carries

From accepted text (`P.md` "A skill's problems", `docs/design.md` A5, `interfaces/README.md`):

- **Workspace composition:** Which library components are brought in (the target skill's component(s) plus
  any supporting components), and the problem's initial state.
- **Final-submission check:** The predicate deciding whether a submitted end state satisfies what the
  problem asks for. Any valid route in the playground that reaches an accepted end state passes.
- **Problem prerequisites (`needs`):** The skill's own prerequisites plus any other skills whose components
  the problem writer chose to use (`P.md`, "Made for this skill").
- **Worked-solution guide:** One valid drag sequence from the initial state to an accepted end state, used
  for three things only:
  1. The interactive worked example (and failed-try walkthrough, spelling out only the target skill's steps).
  2. Expected time (`procedure/durations.py`, `docs/design.md` "How speed is rated"): summing standard
     times for the intended solution's moves.
  3. Verifying that the problem is actually solvable in its assembled workspace.

## 2. What packaging checks on a skill's problem set

1. **Solvability & worked-example replay:** Replaying the worked-solution guide on the problem's assembled
   workspace reaches a state accepted by the problem's final-submission check.
2. **No skill-free pass above `MAX_GUESS` (1/10):** A player without the skill—using guessing, random
   submissions, copying the worked example, or any documented common wrong method (`wrong.py`)—must pass a
   scored test at most 1 time in 10 (`docs/design.md`, "How rarely guessing can pass"; `P.md`, "It must take
   the skill to pass").
3. **Case coverage and pool size:** Across the skill's problem set, every case of the skill appears (`P.md`,
   "It covers the whole skill"), and the set is large enough that returning problems aren't passed from
   memory (`POOL_PROBLEMS`, note 159).
4. **Clean-room non-overlap:** No problem duplicates a collected problem from the skill side (checked by a
   yes/no tool, `procedure/tasks.md`).

## 3. Open design work

- **Problem representation & packager (`interfaces/scripts/package_library.ts`).** The current packager
  still expects the retired `solved/*.json` step-library traces replayed on a single skill component. It
  must be updated once note 169's `ProblemDef` workspace format is settled.
- **Measuring skill-free pass rate under final-submission-only judging.** Because intermediate steps are
  never judged and any valid route to an accepted end state passes, random-play probability `g` and
  answer-sheet classes must be computed over the problem's reachable/submittable end states (not by
  multiplying `1/options` over intermediate steps along a single worked script).
