# Workflow rules in force

The one place where the project's workflow and process rules are stated
(decision 2026-11-30 "Theory holds mathematics; workflow rules live in
docs/workflow.md"). Each rule is stated once, with no derivation. Its
reason is in the `decisions.md` entry that made it. **Enforced** names the
tool that refuses a violation, or says *judgment* where no tool can.

`decisions.md` is the dated log of how the rules came to be. Rules are read
here, and game and pipeline rules are read in the code, data and tests that
implement them. A decision that changes a rule edits this file, or that
code, in the same commit.

## Where things live

- **L1. Theory is mathematics.** `docs/theory/` holds models,
  definitions, theorems and derivations that some part of the project
  needs, plus the asks sent to the outside researchers and their answers.
  It holds no workflow or process rules. *Enforced:* `procedure/note.py`
  (the skeleton says so); judgment of the theory readers (V2).
- **L2. Game and pipeline rules live where they run.** A rule for the
  game, the items, the traces or a stage is implemented in code or data,
  with a test. Where a theory result justifies it, the code carries a
  one-line pointer to that note. Subject specifics live beside the
  content (`content/<subject>/`). The content-build rulebook is
  [`procedure/P.md`](../procedure/P.md), once note 15 §7, with the same numbering.
  *Enforced:* the kernel (B3) for the files it lists; judgment elsewhere.
- **L3. Process notes are historical.** Notes 56, 66, 87, 92 to 97, 103,
  105, 107 to 109, 111 and 113 carry a banner and are not reviewed or
  extended. Their measurements are in `docs/process-measurements/`. Their
  rules in force are the ones on this page.

## Open questions

- **Q1. The research programme.** Claude is always looking for
  ambitious, well-defined mathematical research questions whose solutions
  would reduce ambiguity in any part of the project. Their purpose is to
  make each part as good as it can be where it isn't yet clear what that
  looks like, not to get unstuck. Each one is posted in `docs/theory/` for
  the outside researchers, as an ask built by `procedure/ask.py`
  ([`research-asks.md`](research-asks.md)), and its result is applied when
  it lands. Asks are about procedure only: no subject content and no
  learner data (Anthony, 2026-11-30 22:39 and 22:46 UTC). *Enforced:*
  `ask.py`, `check_ask.py` and the edit guard enforce the asks' form.
  Keeping the search going is judgment.
- **Q2. Working decisions.** Every unsettled question is decided now by
  the organiser, the project's coordinator, from evidence, and recorded
  with `decide.py add`. That covers process, workflow, design and
  organisation, and also questions that research may later sharpen.
  Decisions don't wait on the programme (Q1), and a result that lands
  improves them. Anthony is not asked to rule. *Enforced:* judgment.
- **Q3. Held decisions.** When a decision cannot be settled and the
  status quo blocks the build, the organiser places an undominated
  feasible interim and records it in `decisions.md`, with its cost.
  *Enforced:* judgment.

## Reviews

- **V1. What blocks.** A finding blocks only when it is shown on stored
  work, on work in flight, or on an input that ordinary use produces. A
  reachable state computed with the tool's own functions counts, and so
  does a parameter in a domain that a governing note quantifies over.
  Any other finding is recorded as a follow-up and does not block.
  *Enforced:* judgment.
- **V2. Theory notes.** Each round is read by two independent readers,
  and neither sees the other's findings first. Each blocking finding
  states its live instance and what was checked. Non-blocking findings go
  into the note as follow-ups. Once the blocking findings are fixed, one
  reader verifies the fixes, with no re-review of the whole note. A round
  with no blocking finding passes. *Enforced:* judgment.
- **V3. Tools and stages.** A different thread from the one that made the
  change reviews it, from a clean export (`verify.py --full`), against
  the governing rules. It is recorded with `pipeline.py review` or
  `review-tool`. A change that keeps behaviour needs no review round: a
  rename, a comment, or a rerun that changes no value. The commit says
  so. *Enforced:* `owners.json` and `pipeline.py status` show reviews
  that are stale or missing.
- **V5. Research asks before sending.** Two independent readers read the
  rendered draft. A finding blocks only if it would make the sent ask
  unanswerable, misleading, or unable to settle the decision it is for.
  Every other finding is written as a note on the ask. A reader with no
  blocking finding records `pass`. *Enforced:* `ask.py send` refuses
  without two passing readings of the current draft. Which findings block
  is judgment.
- **V4.** Whatever is reviewed is reviewed in full, never sampled. Content
  reviews have one reader.

## Making artefacts

- **B1. Tools are the only write path.** Derived artefacts are written
  only by `pipeline.py run <subject> <stage>`, which records provenance in
  the ledger. Theory numbers come from `note.py`, asks from `ask.py`, and
  decisions from `decide.py`. *Enforced:* the edit guard
  (`.claude/settings.json`), the git hooks and `verify.py`.
- **B2. Construct, don't check.** A value that a procedure determines is
  computed by the one function that implements its rule, and is never
  typed. A check is kept only as a reproduction, an independent oracle or
  judgment, and the commit that adds it says which. *Enforced:* the
  kernel (B3).
- **B3. Kernel changes are recorded.** A file listed in
  `procedure/kernel.json` changes only together with `pipeline.py bless`
  citing a `decisions.md` entry. That entry's **Licenses:** line names
  the file, or the entry is an existing one whose text the change
  implements. "To make it pass" is never the reason. *Enforced:*
  `verify.py`, the hooks.
- **B4. Long stages keep finished units.** `pipeline.py run` passes an
  input digest, and unit-by-unit tools resume through
  `procedure/resume.py`. *Enforced:* `pipeline.py`.
- **B5. No backwards compatibility** (CLAUDE.md rule 15). *Enforced:*
  `dag.py` refuses dropping ids a saved town uses unless a fresh start is
  declared.

## Changing the workflow

- **W1. Measure the defect first.** Reproduce it on the repository, name
  the commit and the file, and write the change against that.
- **W2. One object guides and refuses.** A change is done when a tool,
  status line or skeleton both guides the right step and refuses the
  wrong one. A rule that exists only as text is half done, and the commit
  says which half is missing.
- **W3. A tool is done when the current work goes through it.** It is
  declared as a stage, run on the stored work, shown in `status`, and the
  old path is closed.
- **W4. One writer per derived file.** Every derived file has one stage.
  *Enforced:* `verify.py`.
- **W5. Fix the step that let a failure through,** not its symptom.
- **W6. Prefer construction to refusal, and refusal to warning.**
- **W7. Any thread may change a tool.** It runs the tool's tests and tells
  the last builder in `owners.json` if that thread is active. A different
  thread reviews the change (V3).
- **W8. State the residual,** meaning what the change cannot enforce and
  who catches that instead.
- **W9. Migrate the work in flight in the same commit,** and list what is
  not migrated yet, with its owner.
- **W10. Grade the change later** in
  [`reviews/workflow-changes.md`](reviews/workflow-changes.md).

## Repository

- **P1.** Pull before starting and before committing. Push with
  `python3 procedure/push.py`. A refused push is fixed, never pushed past
  with `--no-verify`. *Enforced:* the pre-push hook.
- **P2.** A commit subject is at most 72 characters. *Enforced:* the
  `commit-msg` hook.
