# Tool review: `theory-notes` (review 1)

**Verdict: pass, with findings.** Reviewer: "Review the pipeline and
records tools" (owners.json). Builder: "Build tools that make right work
easy". Reviewed at `375d636` (files unchanged from `6dbe3aa`). Judged
against CLAUDE.md "How to settle an open question" steps 3–4,
`docs/theory/README.md`, `docs/audit-workflow-tools.md` T5 and item 18,
and `workflow-correction.md` W3, W5, W9. Files: `procedure/note.py`,
`procedure/tests/test_note.py`.

## What was checked

- `note.py new` from the command line in a scratch worktree: it took the
  counter's number, wrote the skeleton and the index row in the named
  section, and moved the counter. `--resolves` keeps the open problem's
  number and refuses a second resolution or a number that is not an open
  problem (tests and reading).
- `ask.py send` numbers through the same `allocate`.
- `verify.theory_findings` re-derives the invariant independently (a row
  per file, a file per row, one number per note except an open problem
  and its resolution, the counter above every number). On main it reports
  nothing. This is a proper reproduction (W5).

## Findings

**F1. The race the audit named (O4) is detected, not removed.** Two
branches from the same commit each ran `note.py new`; both took 68. In the
same index section the merge conflicts on the row; in different sections
it merges cleanly. Either way main can hold two notes numbered 68, and
verify reports it only afterwards. Since merges are not gated (pipeline
review 1, F1 and F2), the duplicate lands and blocks the next committer,
who did not cause it. The tool should say this in its residual (W9); T5's
"removes the race" overstates it.

**F2. The refusing half depends on the pipeline tool.** The guard that
refuses creating `docs/theory/NN-*.md` by hand does not run in this
project's threads, and nothing runs verify at commit (pipeline review 1,
F1). Until that is fixed, a note made by hand with a hand-moved counter
lands unnoticed. This is the pipeline's defect, not this tool's; this
pass covers the allocator and its re-derivation.

**F3 (minor).** `--kind research` (the default) names every research
note `NN-<slug>-resolution.md`, as notes 66 and 67 are named. That matches
current practice but makes the pairing rule in verify rely on
`-open-problem-` alone to tell a pair from a collision.

## Against the four questions

Right thing easy: yes, one command. Wrong thing hard: the numbering
invariant is re-derived at every verify (F1, F2 limit when). Real work:
no note has been created since the tool landed, so W3 use is graded later
(W11). Matches the governing text: yes.
