# Tool review: `decisions` (review 1)

**Verdict: pass, with findings.** Reviewer: "Review the pipeline and
records tools" (owners.json). Builder: "Build tools that make right work
easy". Reviewed at `375d636` (files unchanged from `6dbe3aa`). Judged
against CLAUDE.md "Repo conventions" (date, who, why; strike or banner the
superseded text in the same commit), rule 13, W7, and
`docs/audit-workflow-tools.md` T6 and item 19. Files: `procedure/decide.py`,
`procedure/tests/test_decide.py`.

## What was checked

- `decide.py add` from the command line in a scratch worktree, superseding
  an earlier decisions.md entry: one heading format (`YYYY-MM-DD. title`),
  Who/What/Why required and non-empty, the banner placed under the named
  heading with a working anchor, refused before writing anything when a
  target file or heading is missing. `verify.decision_findings` found the
  banner; removing it is reported.
- decisions.md on main holds three heading formats (44 `:`, 27 `.`, 4 `—`);
  the tool leaves them as they are, as T6 asks, since blessings cite them.

## Findings

**F1. The banner check does not check where the banner is.**
`decision_findings` accepts the banner anywhere in the target file, so a
banner under the wrong heading, or one left behind after the heading it
belonged under was edited away, passes. The check should look under the
named heading.

**F2. The format is enforced only by the guard.** A heading added by a
shell write in another format, or a renamed heading that no blessing
cites, passes verify. With the guard not running in this project's
threads (pipeline review 1, F1) the tool is advisory today. The pipeline
should run verify at commit; verify could then also refuse a heading added
since HEAD that is not in the tool's format.

**F3. A decision is not tied to the kernel file it licenses.** `--governs`
is free text. Pipeline review 1, F6: a decision with "x" in every field
blesses any procedure file. The construction fix spans both tools:
`decide.py` takes the governed paths, and `bless` requires the cited entry
to name the path.

## Against the four questions

Right thing easy: yes. Wrong thing hard: the banner and format rules are
constructed by the tool; bypass detection is partial (F1, F2). Real work:
the `6dbe3aa` entry has the tool's format; usage is graded later (W11).
Matches the governing text: yes.
