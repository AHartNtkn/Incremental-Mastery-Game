# Theory review: note 87, which workflow rules cost more than they protect (review 2)

**Verdict: pass.** The fixes for review 1's F1, F2, C1 and C2 are applied in the note, in W1 and W8 of docs/workflow-correction.md, in the decision, and in the workflow-changes rows. Each says what review 1 asked. R3 and R4 landed as the note states (pipeline tool review 16, pass). R5 and R6 take review 1's §3 candidates with their measured costs, and each keeps the protection the record shows was used.

- **Reviewer:** the thread that wrote review 1, not the author of note 87 (CLAUDE.md rule 3, workflow-correction.md W8).
- **Reviewed:** `1a02535` (fixes) and `0053b69` (R5, R6 decision), at `bae10dd2`.

## Review 1's findings

- **F1. Resolved.**
  - W1, R1 and the decision now count as ordinary use any input that the tool's own rules reach from a state ordinary use produces, before any worker reaches it. Examples given are a reachable game state computed with the tool's functions, or a parameter in a governing note's domain.
  - The residual is limited to inputs ordinary use cannot produce: a hand-made file, a path no command writes, a write no declared command makes.
  - Game review 15's finding 1 and note 78's U2 are named as staying findings.
  - Pipeline reviews 10 and 12 remain residuals under the new wording. That is right: no declared command writes through `node_modules/..` or a `../` path.
- **F2. Resolved.** R2, W8 and the decision now exempt only an inputs-only rerun that changes no output value. A rerun that changes a value is called a behaviour change and is reviewed. The coming change of r to √2 is therefore reviewed, as it should be.
- **C1. Resolved.** "At least 19", matching the 19 entries named, in the note, the decision and the workflow-changes row.
- **C2. Resolved.** "7", with game-ui review 10 removed from the list, in the note, W8, the decision and the row.

## R5 and R6 (new)

- **R5. The look's image checks warn.** The three `look_errors` checks (image signature, under the review's folder, not a HEAD blob) become warnings. The look itself stays a refusal: a screenshot, a description, and "Would I be proud of it?", with a No unable to pass. Those are the parts §2 shows caught real defects: the 435-cell board, the rows with no columns, the one-answer decisions.
- **R6. The status block moves to its own file.** It moves to `docs/status.md`, with a one-line link in CLAUDE.md, and the edit guard's protected region moves with it.
  - Its protection, that a thread reads current status on start, is kept by the link and by `pipeline.py status`.
  - Its cost, conflicts on CLAUDE.md, goes. The cost is measured: 84 of 400 first-parent commits touch CLAUDE.md, and three merges carry a combined diff there.

Both still need the pipeline builder to implement them. Their tool review will check the code against this text.

## Also checked

- The note's §5 records the HEAD-read guard on R3 and the reason `run` keeps its refusal. Both agree with pipeline review 16 and with review 1 §2.
- The theory index row and the status line say R1–R4 are applied, R5–R6 are decided and handed over, and review 2 is pending. They match the record.

## Findings

None.
