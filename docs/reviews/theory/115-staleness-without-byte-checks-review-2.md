# Theory review 2 of note 115: deciding staleness and reuse without byte-for-byte checks (round 1, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 2: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 1). I did not look for it before recording this.
- **Reviewed:** [note 115](../../theory/115-staleness-without-byte-checks-resolution.md) at `4089ae4d`
  (§1 to §7). Also the code its §6 says landed:
  - `procedure/verify.py`: `differs`, `blob`, `form`, `same_form`, `stat_holds`, `changed`,
    `binding`, `uncovered`, `stage_state`;
  - `procedure/resume.py`: `outside`, `kept`, `holds`, `same_code`, and `trace`'s split into *repo*
    and *outside*;
  - `pipeline.py`'s check of R1.
- **Governing:**
  - decision 2026-12-01 "No byte-for-byte checks", and its two follow-ups "Unit reuse and stage
    staleness by git and parsed form (note 115 R3, R4)" and "Bindings by commit and git, and no
    rebuild comparisons (note 115 R5, R6)";
  - CLAUDE.md rule 16;
  - `docs/workflow-correction.md` (W9: state what the change cannot enforce);
  - note 114, whose hypotheses note 115 keeps.
- **Method.**
  - [`115-staleness-without-byte-checks-review-2-check.py`](115-staleness-without-byte-checks-review-2-check.py)
    builds a scratch git repository holding `resume.py` and `verify.py`, commits it, runs a toy unit
    with `PIPELINE_BASE` set to that commit, makes one change, and compares the kept record with a
    fresh compute. It writes nothing in the repo. Python 3.13.18, git as installed.
  - I read the installed files' times with `stat`.
  - `procedure/tests/test_pipeline.py` run: 69 pass.

## Question

Does each rule decide "changed" by what affects results, as the decision asks? Does a result held
under R2 and R3 equal what a fresh run gives? Are the premises the note gives for each signal true?

## Verdict

**Fail.** Three blocking findings, and one place where the rule's text and the code differ. The
decision's direction holds up: the two controls behave as R2 says.

```
control: a file the unit reads is edited                 KEPT -> COMPUTED  sound
control: a comment added to the tool                     KEPT -> KEPT      sound (nothing that affects results changed)
S1: the read file is edited under --skip-worktree        KEPT -> KEPT      STALE  kept 'alpha', fresh 'omega'
S2: the read file is edited under --assume-unchanged     KEPT -> KEPT      STALE  kept 'alpha', fresh 'omega'
S3: an installed package is upgraded, same size          KEPT -> KEPT      STALE  kept '2.1.0', fresh '2.1.1'
```

## Blocking findings

**F1. R2 holds a file outside the repository "while its size and mtime are", on the premise that
"the container image fixes both, and an edit or a reinstall moves them" (§2, `resume.outside`). In
this container that premise is false.**

- **What the installed files carry.**
  - Every installed third-party module under `/usr/local/lib/python3.13/dist-packages` has an mtime
    of `1980-01-02 00:00:00`. That is the time a wheel's zip entries hold, and the installer keeps
    it.
  - 5,362 of the 5,364 standard-library `.py` files, the interpreter's binary and `libpython` have
    `2024-01-01 00:00:00`, a clamped build time.
  - The ctimes are clamped the same way.
- **What that means.** A reinstall or an upgrade made the same way leaves the mtime where it was. The
  check then rests on size alone, and an upgrade that keeps a file's size (a version string
  `2.1.0` to `2.1.1`, a one-character fix) is held.
- **Probe S3.** An outside package `vpkg` is installed at `2.1.0` with the installer's time. It is
  then upgraded to `2.1.1`: the same size, a new `dist-info`, and the same time. The unit that
  returns `vpkg.VERSION` is kept with `2.1.0`.
- **Why the trace does not see it otherwise.** Round 6 of note 114 records the finder's candidates,
  not the listing of the path entry, so the renamed `dist-info` is not seen either. `sys.version`
  catches a rebuilt interpreter, but not a reinstalled library.
- **What closes it.** The note has to give a signal whose premise holds, or state the premise as a
  hypothesis with where it fails. Note 114 chose ctime because no writer can set it back. Within one
  container, ctime (with size and inode) does move on a reinstall. Across images, the clamped ctimes
  show that no stat signal survives, so a trace carried to a new image needs the form (a module's
  syntax tree, as R2 already uses for repository code), or the installer's own record (the
  `dist-info` version of the package that owns the file). Either way, §5 has to name the case.

**F2. H3 says "Git's answer is right". But git's index can carry flags that make `git diff` report
a file as unchanged without looking at it: `--skip-worktree`, which sparse checkout sets, and
`--assume-unchanged`. R2's signal is git's answer about the file. With either flag set, git answers
about the index, not about the file.**

- **Probes S1 and S2.** The unit returns `t/data.txt`. After either flag is set on that file and
  the file is edited, `git diff --name-only B -- t/data.txt` is empty, and the unit is kept with
  the old text.
- **What closes it.** Either:
  - `differs` treats any path carrying either flag (shown by `git ls-files -v` as a lower-case tag or
    `S`) as changed;
  - or H3 states that no such flag is set in a checkout the pipeline runs in, and the commit gate
    refuses one.

  The same applies to a clean filter or an end-of-line conversion in `.gitattributes`: git then
  compares the cleaned form, not the bytes a reader opens. H3 should name these as well.

**F3. §2 drops Q2 ("is what is stored exactly what the tools would make") because "the edit guard
and rule 13 already refuse [a hand edit] where they are made". The guard does not refuse it where it
is made in every case, and §5 does not state what is now unenforced, as W9 requires.**

- **What the guard says it covers.** `procedure/hooks/protect.py`'s docstring:
  - it refuses derived files only for the editor tools (Edit, Write, MultiEdit, NotebookEdit);
  - for Bash it only installs the git hooks;
  - and it says that "procedure/verify.py finds whatever gets past it (a file written by a shell
    command instead of an editor tool)".
- **What note 115 removes.** It removes exactly what found that: C3's "hand-edited" state and C10's
  rebuild.
- **Where the guard does not run.** It runs only in sessions started in the repo. This thread's own
  working directory has been `/home/user` at times, where `.claude/settings.json` is not loaded.
- **What follows.** A derived output written by a shell command, or by a session started outside
  the repo, is now seen by nothing. Rule 13 still forbids it, but nothing refuses it.
- **What closes it.** The decision stands. The note owes, under W9:
  - a line in §5 stating this residual;
  - a correction of §2's "already refuse where they are made" to what is true;
  - and an amendment of `protect.py`'s docstring, which still promises that `verify.py` finds such a
    write.

## Rule and code differ

**F4. R1 says "a run whose `B` is not on the remote's main when it is checked (rebased away) is
treated as changed". The code holds any `B` present in the clone (`verify.has_commit`, `cat-file -e`),
whether or not it is on `origin/main`. `pipeline.py run` only prints a warning (`merge-base
--is-ancestor`).** Holding against a `B` that is present is sound, since `git diff B` is still
defined. So this is a mismatch of text and code, not a stale result. The text should say what the
code does: a `B` absent from the clone is treated as changed.

## What holds

- The two controls behave as R2 says: an edited data file recomputes, and a comment in the tool is
  kept.
- R2's `.json` form keeps types and key order. A reader in another language that orders keys
  differently (JavaScript puts integer keys first) only recomputes more, so H1 is safe in that
  direction.
- `stat_holds` for a file not yet committed uses the full stat, ctime included, so a write in the
  same checkout cannot be hidden. The bracket during the run is still note 114's ctime check.
- `kept`'s anchoring moves a trace to the new commit only when git reports every named file equal to
  that commit, after `holds` has checked each stat. That is sound.

## Not checked here

- R5 and R6 in use (`ask.py`'s draft version, `check_ask.py`'s frozen-ask diff, `git_gate.code_key`).
  I read their rule text, but I did not probe them.
- A grade 4 run under R3 and R4.
