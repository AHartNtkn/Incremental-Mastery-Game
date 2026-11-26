# Tool review: `pipeline` (review 1)

**Verdict: fail.** Reviewer: "Review the pipeline and records tools"
(owners.json). Builder: "Build tools that make right work easy". Reviewed
at `375d636` (the tool's files are unchanged from `6dbe3aa`, the build).
Judged against `docs/workflow-correction.md` (W2, W3, W4, W6, W8, W9),
note 66 §§3–4, CLAUDE.md rules 12–13 and `docs/audit-workflow-tools.md`
T9, T10, T12. Files: `procedure/pipeline.py`, `verify.py`, `kernel.json`,
`hooks/protect.py`, `.claude/settings.json`, `coverage.json`,
`tool-reviews.json`, and the two test files.

Every experiment below ran in a scratch worktree of `375d636`, not on main.
Own tests: 45 of 45 pass (pipeline, protect, note, decide, ask, check_ask).

## What works

- `run` reruns stale predecessors, records input and output hashes, and
  refuses a run that changes a file inside the pipeline's folder that the
  stage does not own (tested: a tool that rewrote its own input was refused).
- `adopt` accepts outputs only when a clean rebuild reproduces them.
- `verify` reports a hand-edited output, an unblessed kernel hash, a
  blessing that does not resolve, and (with `--commit`) a procedure-class
  change blessed by a decision already in HEAD.
- `status` is a usable lever frame: order, state, owning tool and the next
  command. The CLAUDE.md block is generated from the same function.

## Findings

**F1 (blocking). The guard binds no thread in this project, so neither the
edit refusal nor the commit gate exists in practice.** Note 66 §3 says the
hook "binds every session working in the repository". Thread sessions here
start in `/home/user`, not in the repository, so the repo's
`.claude/settings.json` is never loaded. Measured two ways:

- This thread created `docs/theory/99-guard-probe.md` with the Write tool;
  the guard should refuse it and did not run (the file was deleted at once).
- Five commits on main since the guard landed fail the verifier that was
  HEAD when they were made (verify.py did not change between them):
  `14bb027` (2 errors), `7b21cba` (2), `6dcb8c2` (4), `7dffec7` (4),
  `235d2a0` (4). Two are merges, which the hook never sees (F2); the other
  three are plain commits the hook would have refused. `6dbe3aa`'s own
  message says the errors "refuse any commit through the hook", yet they
  had been committed.

W9's residual ("a shell write gets past the editor guard, and verify
catches it at commit") therefore does not hold: verify at commit is the
hook. Nothing on the path runs verify. The fix belongs to the builder; it
needs a gate that does not depend on where a session starts (for example a
git `pre-commit` hook installed by the session start or a CI check on push
that fails main), and the note 66 residual restated.

**F2 (blocking). Even where the hook runs, the commit gate is bypassable
without intent to bypass.**

- It verifies the working tree, not what is committed. Staging an
  unblessed change to `procedure/check.py` and restoring the working-tree
  copy: the hook allowed the commit, and the commit contained the
  unblessed kernel change (reproduced).
- Its regex misses `git -c k=v commit`, `git --no-pager commit`, and every
  command that makes a commit without `commit`: `merge`, `pull`,
  `cherry-pick`, `revert`, `am`, `rebase`. Merges are how threads combine
  work here, and two of the five failing commits above are merges.

**F3. `run` does not see writes outside the pipeline's folder.** `snapshot`
hashes only the base folder. A stage whose tool also appended to
`docs/principles.md` was recorded as clean (reproduced). Outputs may be
declared with a leading `/` (the research and game pipelines, and the
coming interfaces stage writing `interfaces/src/<subject>/`), so the
"refuses a run that wrote outside the stage's outputs" claim of note 66 §3
holds only inside the folder. Also, a refused run leaves its stray writes
in the working tree.

**F4. A tool review of `pipeline` can never be current.** `tool-reviews.json`
and `kernel.json` are among the tool's own files in owners.json. Recording
the review writes `tool-reviews.json`, so `tools` at once reports "files
changed since the pass" (reproduced), and any `bless` of any kernel file
invalidates it again. The records the tool writes should not be the files
the review binds to.

**F5. A subject-class blessing accepts any existing file as its reason,
including the file being blessed.** `bless content/grade4/procedure/productions.py
--because content/grade4/procedure/productions.py` passed `verify --commit`
with 0 errors. Note 66 §4 item 2 asks for "a decision or a governing file,
such as a review or a note". The reason should be restricted to those
(a decisions heading, a review, a theory note), and not the file itself.

**F6. A procedure-class blessing is satisfied by any new heading, whatever
it says.** `decide.py add --title x --who x --what x --why x` followed by
`bless procedure/check.py --because '<date>. x'` passed `verify --commit`.
W7 asks for an entry "naming the rule the code implements". Note 66 §4
admits a bad entry cannot be stopped, but nothing even ties the entry to
the file: `bless` could require the cited entry to name the blessed path
(decide.py already has a `Governs` field), which turns the norm into a
construction.

**F7. Who may review is self-declared.** `owners.json` is neither kernel
nor guarded, and `review-tool --by` is compared to it by string. Any thread
can name itself reviewer and record a pass. Content reviews
(`pipeline.py review`) take no reviewer at all, so a builder can record
its own trace review, against §7.16 rule 2 and W8. This is a residual W9
requires the tool to state; it is not stated.

**F8. Coverage hides a gap the audit named.** `coverage.json` claims
`content/*/procedure/domain/**/*` as chosen inputs. Audit item 2 and sweep
S1 say Book I's `sources.csv` and `items.csv` are derived by
`domain/build.py`; the blanket glob makes them read as covered. T9's
done-when (zero unclaimed files) can be met without S1 being done.

**F9 (minor).** Inputs are declared by hand and an undeclared read is
invisible: a stage stays "current" after a file it reads but does not
declare changes. Only `verify --full`, which no gate runs, would show the
effect. Not claimed by note 66, but it is a residual W9 asks to state.
Editing `owners.json` makes the CLAUDE.md block stale (a warning) until
someone regenerates it.

## Verdict against the four questions

- Makes the right thing easy: yes (status, run, adopt, review, bless).
- Makes the wrong thing hard: no. The refusing half rests on a hook that
  does not run here (F1) and a gate with gaps (F2, F3).
- Real work goes through it: the grade 4 and Book I trace stages and 11
  research stages do; the protection does not (F1).
- Matches the governing procedure: W2 and W6 are met on paper but not at
  the point of action; W9's stated residual is wrong (F1).

Fail, for F1 and F2. F3 to F8 should be fixed in the same pass.
