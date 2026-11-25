# Review: teaching interfaces, slice 1

> Copied into the repo on 2026-11-25 from the project folder (`reviews/`). Its fixes landed in commit 7e06a63 (see that commit message for what was done with each finding); expanded holes (P5) are still not built.

2026-11-25. Independent reviewer, repo `main` at 2e14f3d. Nothing was committed. Probe tests were run from a temporary file that was then deleted, and `content/euclid-book1/derived/` was byte-identical after the gate run.

**Subject-neutral by design.** The owner of the project is the future learner of the test subject, so this review contains no subject content. Items are called **I1–I4** in the order of `SLICE_ITEMS` (`interfaces/src/euclid/skills/items.ts`). I1 and I2 are single-step inference gates, I3 is a construction gate, and I4 is a construction gate that calls I3's construction as a tool. Units are named only by role. Evidence is given as file:line, so anyone who wants the specifics can open the files.

## Verdict

The engine's skeleton is sound. One module owns each unit. Move functions take no mode argument. The guide has no access to `apply`. Search failures are reported, never treated as "no other route". `vitest` passes (10/10), `tsc` is clean, and the gate run reproduces the committed report: G6 fails, G7 fails on I3 and I4, and I4's search stops at depth 5 of 12 after 400k states.

The slice is **not ready**, for three reasons:

- **Test mode leaks the result.** A learner can submit, undo and submit again.
- **The single-step gates don't need the skill.** I1 and I2 can be passed without knowing the rule.
- **The compact tool writes results into the ledger.** I4's tool citation adds three statements the learner never made.

Several gates also check less than brainstorm 08 §4 says they do. I planted three violations that pass G2 or G3 unchanged.

## Confirmed findings

### P1. Test mode leaks pass/fail through repeated Submit (blocking)
- **Evidence:** `ui/Workspace.tsx:189-192`. Submit can be pressed any number of times in test mode, and Undo is always available (`:180`). I scripted this in Playwright on I1 in test mode: commit a wrong statement, Submit ("Not passed."), Undo, commit another, Submit ("Pass."). `Session.submit` (`engine/session.ts:151`) has no one-shot guard. Brainstorm 07 §5 says tests get "pass or fail; one submission".
- **Recommendation:** in test mode, Submit ends the session: lock moves, log the submission, and make further submits a no-op. Enforce this in `Session`, not only in the view, and add a gate check that a test session accepts exactly one submit.

### P2. I1 and I2 can be passed without the skill (blocking)
- **Evidence:** In each item:
  - The palette has one card (`items.ts:33,48`), so there is no rule choice.
  - The givens contain exactly one type-correct premise binding. A probe of `offers()` gave 3 instances each, all with the same premises.
  - The 3 instances differ only in the conclusion, and the prompt (`items.ts:32,47`) states the right conclusion word for word.
  
  So a learner who doesn't know the rule picks the only card, taps the only premises and copies the prompt. G8 passes because it checks only that *some* wrong instance is committable (`engine/gates.ts:176-190`), not that the wrong options can't be ruled out without the unit. §7.15 item 10 (no premise foils) and a stated goal together leave nothing to decide.
- **Recommendation:** pose a goal that doesn't spell out the statement to be named, for example "show something about segment X" with the conclusion's pairing open. Alternatively, accept that these gates certify only execution mechanics and say so in the node's claim. Add a G8 check: for each script step, at least one wrong option must be consistent with the prompt and the visible givens (a "prompt-eliminable foil" detector).

### P3. Test grading tolerates wrong statements, and the cap allows two guesses (blocking)
- **Evidence:** In the probe, an I1 test session committed a wrong statement and then the right one, and `submit()` returned `{ok:true}`. The grade functions check only that a sound target fact exists (`items.ts:41,58,80,98`) and ignore unsound facts in the ledger. The cap is 2 on 1-move items (slack of 1, which is exactly one extra guess), but equal to the script length on I3 (8) and I4 (12), with no slack. README "Budgets" says shortest route plus slack.
- **Recommendation:** either fail a test with any unsound committed statement (as a written proof would) or score it as a failed attempt at that unit. Set caps by one stated rule. If 1-step items keep slack, the slack must not allow a second statement of the same unit.

### P4. Compact tool citation writes statements the learner never made (blocking)
- **Evidence:** `skills/tools.ts:30-39`. One cite commit creates a point, two segments and **three ledger statements**, all marked sound, with no premises (screenshot: three ledger lines appear after the side is picked). I4's script then uses one of these statements as a premise (`items.ts:105`). Brainstorm 08 §2 says "a step that states a result … is always a player commit, including its reason; the interface never writes a result." G3 passes because the effects are self-labelled with the tool's own unit (`tools.ts:39`, checked at `gates.ts:86-89`).
- **Recommendation:** the compact form should return only the tool's declared output (the new point and segments). Any statement about them should be the learner's own commit, citing the tool as its reason, which makes it a graded step. Alternatively, record explicitly in `decisions.md` that a cited tool's proved properties are part of its compact output, and that G6/G7 count them that way.

### P5. Expanded holes aren't implemented, and I4's cap makes them impossible (important)
- **Evidence:** `Session.openFrame`/`closeFrame` (`session.ts:134-150`) are never called anywhere (grep), and no module declares holes. The hand trace's expanded route for I4 has 18 units (`registry.json`, problem `copy-segment-to-point`, route `inline`), but I4's cap is 12. `interfaces.md` ("Tools … expanded = do the construction in place inside a frame") and brainstorm 08 §6 ("the composition test") describe something that doesn't exist and couldn't pass this cap.
- **Recommendation:** implement frames for the tool, with the log fields and G9 checks for slots and returns. Set I4's cap so that the expanded route fits, or state that I4 tests only the compact form. Until then, mark the composition test as not done.

### P6. Wrong moves reveal the guide's direction early, corrupting the directed/unaided flag (important)
- **Evidence:** `engine/guide.ts:33`. The refusal message always includes `s.direction`, whatever the time and even for non-instructional steps. Probe: at t=0 with a 4 s delay, a wrong commit returns the full direction; the right move at t=500 is then logged `directed:false`. The same happened in the UI. Any wrong tap is a free early reveal, which breaks the "goal first, direction after the delay" rule and the fast-guide evidence (decision 2026-11-24). G5 (`gates.ts:129-157`) never inspects the refusal text.
- **Recommendation:** before the reveal, a refusal repeats only the goal. After it, it may repeat the direction. If the refusal does reveal the direction, set `revealAt` to the refusal time. Add both cases to G5.

### P7. The guide is brittle: equivalent moves are refused and Undo can leave it stuck (important)
- **Evidence:**
  - (a) `sameMove` compares args by position (`guide.ts:8-9`). Picking the same two premises in the other order, or naming the two conclusion segments in the other order, gets "Not this one." even though `verdict` is `{ok:true}` (probe and UI).
  - (b) Undo is enabled in guide mode, but `Guide.step` never goes back. In I3, after two moves plus Undo, redoing the undone move is refused, and the move the guide now expects needs the undone object, so the guide can't be finished (UI run: "Not this one … moves kept: 1 / 8").
  - (c) The direction for a mark step names neither of the two available crossings (`kit/base.ts:84`), and tapping the other one is refused. The highlight covers only point ids (`Workspace.tsx:77-79`), so crossings, cards, ledger lines and the tool toggle are never highlighted.
- **Recommendation:** compare moves by the spec's canonical `key`, not raw args. Make Undo step the guide back. Give every direction an unambiguous target and highlight every operand type.

### P8. G3 trusts self-reported effects and doesn't scan the modules it audits (important)
- **Evidence:**
  - Probe 1: an `op.join` whose `apply` also adds a sound ledger statement but reports only its `draw` effect passes G3.
  - Probe 2: oracle calls placed under `euclid/skills/` and `euclid/kit/` pass the source scan, because the regex exempts those paths (`gates.ts:101`).
  
  Brainstorm 08 says the check covers "guards, menu construction, previews, checkers and glue" and that "each unit-typed effect in a run traces to one commit". The implementation never compares states.
- **Recommendation:** in G3, diff `state` before and after each commit and classify every change (new fact, new point, new incidence) against the declared effects. A new fact from a base move must fail. Restrict the oracle exemption to the `oracle:` property definitions themselves.

### P9. G2 checks argument count and runs no view (important)
- **Evidence:** `gates.ts:59` uses `Function.length`. Probe: an `offers` that reads a mode from a closure and hides wrong options in lessons passes G2. The walks commit only sound moves for 6 steps, and `Workspace.tsx`, where lesson and test actually differ (P1), is never exercised.
- **Recommendation:** run G2's property test through the view, rendering both modes headless and comparing the interactive targets and shelf, or make modules pure and forbid module-level mutable state. Add wrong commits to the walks.

### P10. G7 skips the forcing test on both construction gates and doesn't check the palette rule (important)
- **Evidence:** the claim/two-distance check runs only `if (it.palette.includes(it.claim))` (`gates.ts:167`). For I3 and I4 the claim unit is deliberately left out of the palette, so nothing checks that the routes certify the claim. I4's claim unit has no module at all, and G1 doesn't check claims. "One new unit" is approximated by "claimed by some slice item" (`scripts/gates.ts:35`). Nothing checks §7.15 item 10's palette rule (base + strict predecessors + own unit). G6 diffs against hand traces instead of rebuilding `containment.py` as 08 §4 says.

  The G7 failure on I3 is real: its routes add a choice and a negative judgment that have no gates, so as built it introduces more than one new unit.
- **Recommendation:** for combination nodes, define the claim predicate explicitly (for example, the grade's target consumed through the expected call structure) and run the two-distance test on it. Check palettes against the DAG's strict predecessors. Implement G6 as written, or rename it.

### P11. The posed choices on screen don't match the decision events in the traces (important)
- **Evidence:** the UI shelf shows every palette card at all times, including the tool card (`Workspace.tsx:81,205-211`). The enumerator emits `choose`/`judge-not` only when another `menu:"rules"` spec has bindings (`session.ts:32-40`), and the tool has no `menu`. At I3's first two inference sites the learner sees two cards, but the derived route records no choice there. In I4 the tool card sits on the same shelf but is never a judged option. Under §7.15 item 8 a choice is a step exactly where the interface poses it, so the derived traces under-record decisions (or the UI poses choices it doesn't grade).
- **Recommendation:** render the shelf from `catalog.menuAt(...)` (disabling or hiding cards that can't be committed is itself a cue, so decide this per §7.12 item 3 and document it), or emit events for every card shown. Give the tool card a declared menu, or put it on a separate shelf.

### P12. Annotation and menu content is thin, and some of it is never shown (important; rubric items 3, 4, 6)
- **Evidence:**
  - The `why` text is never rendered: `Guide.view` returns only goal and direction (`guide.ts:21-26`).
  - Goals are generic per-unit templates. No item overrides them (`items.ts` has no `goal:`).
  - Base goals name the move type ("draw…", "join…", "mark…"), which gives away the next decision during the "unaided" window.
  - Every script step is `instructional:true`, against 07 §8's default (earlier units are non-instructional).
  - No module declares `menus`, so foils name no confusion and G8's foil loop (`gates.ts:193-197`) checks nothing.
  - Lesson explanations are one generic sentence per unit, with no per-error explanation.
  - Statements are not marked on the figure (rubric 2). README's base includes "reading marked equalities on a figure", but nothing is drawn.
  - The cap counter "n / 8" in I3 equals the script length, so it shows the exact solution length (rubric 6, minor).
- **Recommendation:** show `why` after the commit in guide and lesson modes. Write item-level goals that state the aim rather than the move. Derive the instructional flag from the graph. Declare menus with a confusion for each foil, and make G8 require them. Draw equality marks on the figure.

## Minor findings

- **P13. Bundle builder throws.** Tapping the same point twice for a conclusion segment and pressing "State it" throws `move not offered` (uncaught page error), and the previous message stays on screen (`Workspace.tsx:89,221`; `session.ts:89`). Validate in the builder, or catch the error and say why the move isn't allowed.
- **P14. Log gaps.** `offered` is computed after `apply`, so it records the next state's offer count (probe: 4 before, 3 logged; `session.ts:116`). `dragStart` is never passed by the view, and hover isn't logged. G9 checks neither these fields nor the call tree or slots (08 §3, theory/25 C1a).
- **P15. Docs don't match code.**
  - `interfaces.md` says rule cards are *dragged* to the ledger and conclusions named by *dragging* point to point. Both are taps and clicks.
  - It says "marked unsound". The flag exists, but it isn't shown in any mode, which is correct for tests but means lessons never show it either.
  - `PENDING_BASE = ["op.mark"]` (`scripts/gates.ts:18`) says the mark move isn't yet in the registry's base, but `registry.json` already lists it. That makes the G1 exemption dead code that could hide a future problem.

## Suspicions (not reproduced)

- **S1. Unchecked pruning premises.** The leaf bound (`enumerate.ts:84`) is sound only if `goalLeaves` bounds the unconsumed commits of every irredundant success, and every enabling use is declared in `deps`. `goalLeaves` is hand-entered and unchecked. The subtraction inference reads incidence and order through `between` (`skills/inferences.ts:55`) but declares only its two facts as deps (`:65`), so a commit that only enables it would count as an unconsumed leaf. On I3 the bound turned out loose: with `goalLeaves` cut to 2, both routes were still found. A tight item could lose routes silently while reporting `exhausted:true`. Fix: compute leaves from the grade's actual reads, or turn the bound into a checked assertion.
- **S2. Order-dependent decision events.** Dedupe keys on the set of moves (`enumerate.ts:62-65`), but decision events depend on which other cards have bindings *at commit time*. Two orderings of the same move set can carry different events, and only the first one reached is kept. In this slice the dependencies force the order, so I couldn't produce a divergence. Fix: include the event multiset in the visited key, or assert that events don't depend on order.
- **S3. I4 has no route results.** At depth 5 of 12 nothing is known about ties or shortcuts for I4, including whether a route avoids the tool. The derived file correctly lists no routes, but brainstorm 08 §6's "slice done" condition can't be met until I4 is certified (theory 36) or redesigned smaller.

## What holds up

Modules own their moves uniquely and the catalog enforces it (`session.ts:17-23`). The guide can't apply a move. Test commits show nothing (`Workspace.tsx:71`). Lesson refusals come only after a commit. Wrong statements can be committed and are tainted downstream (`kit/ledger.ts:79-81`). Search cutoffs are reported honestly. The planted-violation tests are a good habit; they need the probes above added.
