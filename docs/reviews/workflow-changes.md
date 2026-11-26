# Grades of workflow changes

Principle W11 of [`../workflow-correction.md`](../workflow-correction.md):
each workflow change is measured after it has been in use, and graded on
whether the work actually goes through it. A failing grade names the step
that let the failure through, and the amendment made there (W5).

| Change | Graded | Measurement | Grade | Amended at |
|---|---|---|---|---|
| Rule 12, "construct, don't check" ([note 56](../theory/56-correct-by-construction-resolution.md), 2026-11-26 04:00 UTC) | 2026-11-26, [note 66](../theory/66-tools-as-the-only-write-path-resolution.md) §1 | The item compiler was called only by its test; Book I's interfaces stayed hand-written; no declared order of tools; a stale `translation_types.json` on main; the "edits to checks need a decision" clause was enforced by nothing | Mostly not used: the real constructions (step builders, `construct.py`) predated or accompanied it, and the rule itself guided nothing and blocked nothing | Rule 13 and note 66 (pipeline, ledger, guard, kernel blessing); W2, W3, W10 of workflow-correction.md |
| Rule 13, "tools are the only write path" ([note 66](../theory/66-tools-as-the-only-write-path-resolution.md), 2026-11-26 13:50 UTC) | Due after a day of use | Early sign: the grade 4 thread ran `types` through the pipeline and recorded its ledger (e9a1e70) | Pending | — |
| Sweep T5, T6, T9–T12 and the pipeline registry (decisions.md 2026-11-26, "Notes, decisions, coverage, tool reviews, grades and status are written by tools") | Due after a day of use | To measure: new theory notes and decision entries made by `note.py` and `decide.py`; coverage warnings falling to zero as S6, T7, T8 land; tool reviews recorded with `review-tool` | Pending | — |
| Rule 15, "no backwards compatibility" (decisions.md 2026-11-26, "No backwards compatibility for mechanic changes until the game is roughly final") | Due after the next game mechanic change | To measure: game changes after it add no migration, version field or legacy fallback; migrate() and GameState.version are gone from game/src. Prose only (W2): nothing refuses new compatibility code, the game reviewer catches it | Pending | — |
| Reviews answer their declared question (decisions.md 2026-11-26, "A review answers its declared question; other findings are handed on to their stage") | Due after the next two Book I trace reviews | To measure: whether Book I trace reviews converge once margin and grid findings are handed on to `translate`; how many findings each review lists on the question versus handed on; whether any reviewer lists a non-question finding as on the question (W9: the tool cannot tell) | Pending | — |
