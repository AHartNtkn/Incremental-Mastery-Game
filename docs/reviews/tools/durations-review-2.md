# Tool review: `durations` (review 2)

**Verdict: fail.** Three blocking findings. On the grade 4 items, the
tool's maximum item time (U) is below what the engine can actually take,
and the stated day budget (H) does not cover every charged execution.
Note 44 needs H to be an upper bound on every charged execution (a
certificate). On real items it is not one.

- Reviewer: "Re-review the durations tool"
  (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVNXW1KwEdm7GcwRmRunTD2R). The coordinator
  assigned this re-review on 2026-11-30, and `procedure/owners.json`
  records the assignment.
- Builder: "Build the skill graph and durations stages".
- Reviewed on main at `176cb10e`. Files:
  - `procedure/durations.py` (sha256 `4018385d…`, blessed);
  - `procedure/tests/test_durations.py` (`17da8831…`, blessed).
- Changes since review 1:
  - `dada0110`: refusals are priced at the sites the session offers,
    under its per-site cap (decision 2026-11-26 "Durations price refusals
    at the sites the session offers, under its per-site cap");
  - `69d73607`: unsourced values in the grade 4 box are marked (input
    only).

Judged against:

- note 44 (resolution) items 1–4 and Q1–Q3;
- note 42 Q2–Q3;
- note 67 §§4–6;
- theory 68 §§4–5, and the decisions "A lesson item allows three tries at
  each commit site" and "Durations price refusals at the sites the session
  offers, under its per-site cap";
- CLAUDE.md rules 8 and 12;
- `docs/workflow-correction.md` W1, W3, W8 and W9 (note 87 R1).

## How this was measured

**Real content, separately.** The repository has no compiled grade 4
items. `interfaces/src/grade4/items.json` does not exist, so the
`durations` stage has never run (`pipeline.py status`: "○ durations"). To
review the code on the items ordinary use produces (W1), I did this:

1. I exported `HEAD` to a scratch directory outside the repository.
2. I ran the declared `interfaces` command there
   (`npm run compile -- grade4`). It compiled 287 items. Nine problems
   were not built, because the record refuses their families.
3. I ran `procedure/durations.py ../../grade4` on those items. It wrote
   287 rows and refused nothing.

Nothing was written into the repository.

**Independent oracle** (note 56 §3, an oracle). It is a search over every
lesson execution of an item, using the engine's own rules:

- `compile.ts`:
  - `enabled`: a step of a method still alive, using that method's own
    `deps` and `after`;
  - `apply`: a right commit keeps alive only the methods that contain the
    step.
- `session.ts`:
  - a refusal counts against the site `args[0]`;
  - the third refusal at one site ends the item;
  - there is no item-wide bound, because `compile_items.ts` passes no
    `refusedCap`.

For each item, the search returns the longest commit-and-refusal cost at
the box's upper end. It finished on 283 of the 287 items. The other 4
exceed a 200,000-state limit.

The oracle script and the session probe are in the project folder,
`reviews/durations-review-2/`.

Own tests: 6 of 6 pass.

## Review 1's findings

| Review 1 | Status |
|---|---|
| Field mismatch (`commit_cap`, string `feedback`), fixed in `0b2025e` before review 1 closed | **Closed.** The tool reads `cap.refused_per_site`, `cap.refused_in_lesson` and the `feedback` object, which `compile_items.ts` writes. It ran on all 287 real items without a field refusal. |
| Every item refused until theory/68 settles the bound | **Closed.** Theory 68 §5 settled three tries per site. The tool prices refusals at offered sites (`dada0110`). |
| F4: not on the path (W3) | **Open.** Grade 4 declares the stage, but it has never run, because no items exist. Book I still declares no `durations` stage. `owners.json` says `missing`, which is accurate. |
| F5: what refuses in practice (a hand-written `durations.out.json` passes the commit gate, and `dag.py` reads it) | **Closed as a residual.** By W1 and note 87 R1, a hand-made file is not ordinary use. Note 67 §6 now states this residual (W9). |
| F6 (dag-builder only) | Not this tool's finding. |

## Findings

### D1 (blocking). The tool caps refusals at a total the engine does not enforce, so U and H are below the engine's real maximum

`item_row` truncates the refusal pool at `cap.refused_in_lesson`
(`durations.py:126`) and treats it as a bound the session enforces. The
docstring says so: "(cap.refused_in_lesson in all)".

The session enforces only the per-site bound. Two facts show this:

- `compile_items.ts:128` publishes `refused_in_lesson = 2·budget + 1`;
- `compileItem` is called without `refusedCap`, so
  `session.ts:163`'s `overItem` never fires.

Along a method, the engine also offers sites of other living methods
(`compile.ts` `enabled`). So a lesson execution can refuse more than
2s + 1 commits, where s is the number of commits on the longest route.

Measured on the 287 compiled grade 4 items:

- All 68 items with more than one method have more offered sites than
  `budget` along some method.
- The oracle finished on 64 of the 66 well-formed multi-method items. On
  **59 of those 64, the tool's item maximum is below the oracle's.** The
  worst is NYSTP-2024-33: 2.44 against 3.57 minutes, 32% low.
- When I remove only the truncation, the tool's maximum reaches or
  exceeds the oracle on all 59.

A second, smaller cause is in the same lines. `item_row` merges `deps`
and `after` across methods by sig (`durations.py:107–110`). `compile.ts`
keeps them per method, and 27 items differ between methods. The merge
hides sites that the engine offers. On 2 of the 59 items, per-method
dependencies alone would close the gap.

This is against note 44: H is σ+ times the maximum over every charged
execution, and U is the exact maximum payable time. That is also the
reason the decision of `dada0110` gives for its change. With an H below
the real maximum, the day-budget certificate fails.

The text the tool follows makes the same assumption. Note 67 §4 and the
decision text both say "`cap.refused_in_lesson` refusals in all". The
decision "A lesson item allows three tries at each commit site" says the
cap is a published count, and the session does not enforce it.

**For a pass:** price the per-site bound the engine enforces, with no
total cap that it does not enforce, and use each method's own `deps` and
`after`. Alternatively, the session's owner can enforce a total, and the
tool can read it. Whichever is chosen, amend the note 67 §4 sentence. The
published `refused_in_lesson` is also wrong for these 68 items. That
belongs to the item-compiler tool and is relayed below.

### D2 (blocking). A scored item has no finite longest execution, and the tool prices it as finite

`node_minutes` charges the scored items as 3 · max item time, using the
lesson-mode maximum. Scored items run in `test` mode (`game/src/ui/Card.tsx`,
stage `count`), where nothing bounds the length of the execution:

- a wrong commit is kept;
- the step stays enabled;
- the move cap is checked only at submit (`session.ts:210`);
- undo is free.

Probe on compiled item MCAS-2024-25, whose budget is 11:

- in `test` mode, 500 wrong commits were all kept, and the item had not
  ended;
- 300 commit-then-undo pairs also left the item open;
- in `lesson` mode, the third wrong commit ended the item.

Theory 68 §4 item 3 lists this as open: "Tests: enforcing the move cap at
commit time and closing the undo loop, so a scored item is finite too".
Note 44 says unrestricted retries support no finite τ or H, and the
tool's own rule refuses "an item whose engine enforces no cap". Yet the
tool checks only the lesson fields and publishes a finite H for every
item. The same holds for reviews, which are also run in `test` mode and
priced from the same row.

**For a pass:** refuse any item whose `test` execution is unbounded,
until the session enforces the move cap at commit time and closes the
undo loop (68 §4 item 3, the session owner's change). Then price the test
maximum that the session actually enforces, rather than the lesson
maximum.

### D3 (blocking). The worked example and the corrective walk are priced as reading only, but the player commits every step in them

`item_row` prices the example as `sentences × (prompt + goal and direction
lines)`, with no commits (`durations.py:136`). Note 67 §4 says the same.
The protocol requires commits:

- **The worked example is a guided session.** The player commits every
  step of one method (CLAUDE.md rule 8; `Card.tsx`, stage `walk` with
  `mode="guide"`). Misdirected moves count against the per-site bound
  (decision "A lesson item allows three tries at each commit site": "In a
  lesson or guided session …").
- **After an item ends by refusal, "the corrective walk follows"** (same
  decision). After a missed lesson, the game offers "Show me how", which
  is another guided walk. So a failing execution can be longer than the
  longest passing one. Note 67 §4's "H = U. Every failing execution is no
  longer than the longest passing one" does not hold.

Note 44 item 1 asks for the work the player actually does, the worked
example and the continuation branches included.

On the grade 4 items, at the box's low end, the example's commits alone
(one method, no refusals) are a median 29% of the tool's lesson L. So L
and U both leave out a guided walk, and H leaves out a second one on the
failing branch.

**For a pass:** price each guided walk as an execution of the scripted
method under the guided per-site bound, plus its lines. Price the failing
branch with its corrective walk. Amend note 67 §4.

### D4 (editorial). The stated slack of the bound for an item ended by refusal is larger than the note suggests

On items with a single method, where D1 does not apply, the tool exceeds
the oracle on 129 of 217 items, by up to 26% (MCAS-2025-7a, among
others). This is the bound "completing m with the dearest site refused
once more in place of m's cheapest commit". Note 67 §4 states it as an
upper bound, so it is not a defect. But τ = U is the award itself (note
44 Q1). An exact maximum is cheap to compute: the oracle above takes
seconds per item. With an exact maximum, the stated slack would no
longer be needed.

On the 5 multi-method items where the tool is high, part of the excess
has another cause. The tool takes the union of sites over all other
methods. Two such sites are not always offered on one path, because
committing toward one method kills the other. The worst case is
NYSTP-2024-22, 11% high. The decision text says "another method's step
whose dependencies are shared steps while that method is alive". It is
true for each other method on its own, but not for all of them together.

### D5 (editorial). The tool does not refuse an item that cannot be completed

In 2 problems, the methods can never complete: GEN-closest_left-cmp.decide_more_places
(both methods) and NYSTP-2026-19 (one method). The chart's `after`
edges (`compile.ts`, the answer-cell rule) close a cycle in the
dependencies. For example, `pv.split` waits on `dist.decide_from_candidate`,
which waits through `cmp.whole` … `pv.bring_down` on `sub.decide_no_regroup`,
which needs `pv.split`.

Note 44's L is the minimum over payable executions, and these items have
none. The tool still writes L as one full method. The defect is the
compiler's, relayed below. A refusal in the tool would have caught it.

## Not this tool's, relayed

To the item-compiler builder:

- D1's published `refused_in_lesson = 2s + 1` is false for every
  multi-method item.
- D5's dependency cycle.

To the session owner:

- D2: tests are unbounded (68 §4 item 3).

## Still open from review 1

F4 (W3): the stage has never run through `pipeline.py`. It needs:

- the `interfaces` stage, to produce `interfaces/src/grade4/items.json`;
- a `durations` stage declared for Book I.

The fact that the stage has not run on real content is reported
separately from D1–D3. Those three were measured on the items that the
declared interfaces command produces, so they stand regardless.
