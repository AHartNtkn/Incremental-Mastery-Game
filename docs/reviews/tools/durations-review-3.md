# Tool review: `durations` (review 3)

**Verdict: fail, on one blocking finding.** The bound for a scored item
leaves out wrong commits that repeat the same step. On 172 of 270 grade 4
items, it is below what the engine allows. All five findings of review 2
are closed in the code.

- Reviewer: "Re-review the durations tool"
  (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVNXW1KwEdm7GcwRmRunTD2R), as
  `procedure/owners.json` names it.
- Builder: "Build the skill graph and durations stages".
- Reviewed: `ba9d7751` (decision 2026-11-30 "Durations price each mode as
  the engine runs it, and refuse unbounded items (durations review 2)";
  note 67 §§4, 6 amended), on main at `ba9d7751`. Files:
  - `procedure/durations.py` (sha256 `5c2e6b6c…`, blessed);
  - `procedure/tests/test_durations.py` (`138de3b9…`, blessed).

Judged against the same texts as [review 2](durations-review-2.md):

- note 44 items 1–4 and Q1–Q3;
- note 42 Q2–Q3;
- note 67 §§4–6;
- theory 68 §§4–5;
- `session.ts`, `compile.ts` and `game/src/ui/Card.tsx` as the engine and
  protocol being priced;
- W1, W8 and W9.

Own tests: 9 of 9 pass in `test_durations.py`, and `test_dag.py` passes.

## How this was measured

The repository still has no compiled items, so the stage has not run (F4,
below). I measured the same way as in review 2:

1. I exported `HEAD` to a scratch directory and ran the declared
   `interfaces` command there. It compiled 287 grade 4 items.
2. The session does not yet publish the fields the tool now requires.
   Without them, every item is refused, which is correct. To price the
   items anyway, I patched each item in memory, in scratch only:
   - `cap.undo` = 0 in every mode;
   - `cap.kept_at_commit` = true;
   - each `script[i].key` set from `methods[0].steps[i].key`, which is
     what `compile.ts` scripts (`scriptOf(methods[0])`).

   Nothing was written into the repository.

The scripts and the per-item numbers are in the project folder,
`reviews/durations-review-2/`: `review3.py`, `lesson3.py` and
`review3.json`.

## Review 2's findings

| Review 2 | Status |
|---|---|
| D1: total cap the engine does not enforce; dependencies merged across methods | **Closed.** The lesson maximum is an exact search that applies only the per-site bound and uses each method's own `deps` and `after`. Against review 2's oracle, with each refusal priced with its feedback line, it is equal on **all 272** items both price. On the 4 items past the search limit, the fallback prices every site at its bound, which is an upper bound. |
| D2: scored items unbounded | **Closed as a refusal.** Items are refused without `cap.kept_at_commit`, and without a `cap.undo` bound in each mode. The undo half goes beyond D2: undo is free in every mode today. So until the session changes, the stage refuses every item. That is right under note 44. |
| D3: guided walks priced as reading | **Closed.** The worked example, and "Show me how" after a missed lesson or review, are priced as the script's directed commits. Each step allows up to the per-site bound of refused moves, at the dearest move offered there, plus the lines shown. A lesson's H = U plus one walk. |
| D4: loose bound for an item ended by refusal, and a union of sites | **Closed.** The search is exact. |
| D5: a method that can never complete | **Closed.** Refused. Both items, GEN-closest_left-cmp.decide_more_places and NYSTP-2026-19, are refused with a message naming the cycle. |
| F4 (review 1): not on the path | **Open.** Grade 4 has no compiled items, and Book I declares no `durations` stage. |

The builder's divergence from the decision text is noted in §4: the
decision says "the corrective walk follows" an item ended by refusal, but
`Card.tsx` runs none after the practice item. I checked: `Card.tsx` goes
from `try` to `count` on `onDone`, with no walk. So the tool prices what
the game does. The mismatch between the game and the decision belongs to
the game's owners, not to this tool.

## Findings

### R3-1 (blocking). The test bound leaves out repeated wrong commits at one step, so H is below the engine's maximum

The tool's scored-item bound is the `budget` dearest *distinct* steps of
one method (`durations.py:201`). Note 67 §6 states it as an upper bound.

In test mode, the engine does more than that:

- A wrong commit is kept.
- It leaves `done` unchanged (`compile.ts` `apply`: `{ ...s, wrong }`), so
  the same step stays enabled and can be committed again.
- It does not narrow which methods are alive, so a step of any method still
  alive stays on offer too.
- With `kept_at_commit`, the only limit is `budget` kept commits in all.

The longest scored execution is therefore up to `budget` commits. Each one
goes to the dearest step enabled at that point, repeats included. Review
2's probe showed this: 500 wrong commits at one item were all kept.

I checked this with an exact search over these rules. It allows a right
commit or a kept wrong commit at any enabled step, at most `budget` kept,
and Done at any time. It finished on 270 of the 276 items the tool prices.
**On 172 of the 270, the tool's test maximum is below the engine's.**
Examples:

| Item | Methods | Budget | Tool (min) | Engine (min) |
|---|---|---|---|---|
| MCAS-2026-13 | 1 | 16 | 2.18 | 14.57 |
| MCAS-2026-29 | 2 | 43 | 5.92 | 39.17 |
| MCAS-2025-7b | 1 | 18 | 3.96 | 16.76 |
| MCAS-2024-33 | 1 | 26 | 3.05 | 11.20 |

The scored item is counted three times in a lesson's U and once in a
review's τ. So the lesson's H, and the review's H, are not certificates.
Note 67 §6's sentence "an upper bound, exact when the budget covers the
method" is false.

**For a pass:** price the test as the engine runs it, from the
reachable states. The exact search above is the dearest enabled step at
each of up to `budget` commits, and it is cheap. A coarse bound,
`budget` × the dearest step of any method, also holds. Amend the §6
residual.

### R3-2 (relayed, not this tool's). Nine items are refused because their script walks a step before it is enabled

The tool refuses 9 items with "script step j … is not offered where the
walk reaches it":

- GEN-stated-angle_equation_solve;
- MCAS-2024-16, -28c, -29 and -4;
- MCAS-2025-12 and -22;
- MCAS-2026-27;
- NYSTP-2025-43.

All of them are chart items. The chart's answer-cell rule in `compile.ts`
adds `after` edges to later decisions, so the script's order, which is the
trace order, is no longer a valid order. For example, in MCAS-2025-12,
`pv.all_zero` at script step 2 waits on decisions at steps 3, 4, 8, 9,
13 and 14. The game's guide would direct a move that the session does not
offer.

The refusal is correct (rule 12: a construction refuses bad inputs). The
defect has the same root as review 2's D5, and it is relayed to the item
compiler.

## Still open

- F4 (W3): the stage has never run. It needs the `interfaces` stage, a
  Book I `durations` stage, and, before any item passes, the session
  fields `cap.undo`, `cap.kept_at_commit` and `script[].key`.
- `verify.py --full` did not finish. It ran on the reviewed tree and was
  stopped at its 30-minute limit, while it was still rebuilding Book I's
  earlier stages. This tool has no stored outputs, so a clean-export
  rebuild would compare nothing of its own. The measurements above take
  the place of that rebuild for this tool.
