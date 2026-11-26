# Tool review: `ask-builder` (review 1)

**Verdict: fail.** Reviewer: "Review the pipeline and records tools"
(owners.json). Builder: "Build tools that make right work easy". Reviewed
at `375d636` (files unchanged from `6dbe3aa`). Judged against
`docs/research-asks.md` (A1–A9 and the property table), CLAUDE.md rule 11,
note 66 §5, `docs/audit-workflow-tools.md` T11 and `workflow-correction.md`
W3, W6. Files: `procedure/ask.py`, `check_ask.py` and their tests.

Experiments ran in a scratch worktree, with a throwaway draft `zz`.

## Findings

**F1 (blocking). No ask can be built: `ask.py set <slug> A1` always
crashes.** `cmd_set` calls `need(not missing, f"... {missing[0]} ...")`;
the f-string is evaluated before `need`, and for A1 `missing` is empty,
so it raises `IndexError` (reproduced from the command line). Every later
step is then refused because A1 is missing. The bug is in the code since
`3492f95` (the tool's first commit). The tests call `parse` and `render`
directly and never the `set` command, which is why 45 passing tests did
not show it. By W3 the tool is not on the path: no ask has gone through
it, and none could.

**F2. A6 accepts an unknown that decides nothing.** With both sides of
U1's cut mapped to the status quo, the tool stored A6, rendered an
outcome table whose every row is the status quo, and `send` wrote the
note (reproduced; the stray snapshot was removed at once, see F4). A6 says
each cell maps to the option A4's comparison then selects; an unknown
whose two sides select the same option is not a comparison, and the A6
exit ("likely every answer lands in a no-decision row") is left to a
self-declared flag. By W6 the form should not express it: refuse
`below == above`.

**F3. A2 accepts a source that is a note still in flight.** An input
sourced to note 67 (index status "Being applied") was accepted. A2's exit
and property Q19 say no ask is built "on a note still being written".
`resolves` only checks that the path exists. The theory index carries each
note's status, so the tool can refuse sources whose row is not settled.
A2 also does not require a `model` input, which A2 lists with the
objective and the operating point.

**F4. `send` writes the researchers' snapshot to a fixed absolute path,
from any checkout, before the commit that sends it.** Running `send` in a
scratch worktree wrote `/mnt/project-files/theory/68-open-problem-zz.md`
into the shared project folder (deleted immediately). A test run, a
dry run, or a send later abandoned leaves a snapshot of an ask that was
never sent. A8 says committing sends; the snapshot should follow the
commit (or be written only from the main checkout and removed on abort).

**F5. `grade` does not check what it grades, and the C/D amendment check
is satisfied by any mention.**

- `grade 9999 --grade A` recorded a note that does not exist.
- `grade 21 --grade B` silently moved note 21 out of D, with no reason
  and no record of the earlier grade.
- `grade 49 --grade D --amends A5` was accepted after appending
  `<!-- A5 -->` to `research-asks.md`: the check looks for any changed
  line mentioning the step, not a change to that step's section.

It should refuse a note that is not an answered open problem, refuse a
regrade without a stated reason, and require the diff to touch the named
step's section (`### A5.`) or its parser in `ask.py`.

**F6. The A8 freeze is not on any path.** `check_ask.py` can show a
committed ask changed outside its banner and addenda, but nothing runs it
after `send`: verify does not, the guard only refuses creating an ask
(and the guard does not run here; pipeline review 1, F1). An edit to a
sent ask passes everything.

## Against the four questions

- Right thing easy: the design is (next, set, render, send), but F1 makes
  the first step impossible.
- Wrong thing hard: partly. The order, the source check, one unknown per
  comparison and the generated questions work; F2, F3, F5, F6 are gaps.
- Real work goes through it: no ask has been built with it (F1).
- Matches the procedure: A1–A7 mostly; A2 (in-flight sources, model row),
  A6 (degenerate rows), A8 (freeze) and A9 (grading) fall short.

Fail, for F1. F2 to F6 should be fixed with it, each with a test that runs
the command, not the function.
