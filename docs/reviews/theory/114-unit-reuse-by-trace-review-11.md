# Theory review 11 of note 114: keeping a unit's result while what it used is unchanged (round 6, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 11: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 12). I did not look for it before recording
  this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `f0a4a560` (the
  round 6 commit, whole note, with the diff from `bb777c67`) and its index row, and
  `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** review 9 (mine) and §11's table; CPython 3.13's `importlib._bootstrap_external`
  (`FileFinder.find_spec`, `_path_is_mode_type`, `PathFinder.invalidate_caches`) and `posixpath.realpath`;
  CLAUDE.md rules 2 and 12; `docs/workflow-correction.md` W9.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-11-check.py`](114-unit-reuse-by-trace-review-11-check.py) (same
  directory). It reruns my probes from reviews 1, 3, 5, 7 and 9 against `f0a4a560` and adds one.
  `test_pipeline.py`: 52 pass.

## Question

Does round 6 close round 5's finding? Is a module search now a function of what the trace records,
whatever route asks for it? And do §2's claims on recomputation still hold?

## Verdict

**Not accepted.** One finding, on recomputation and on what a stat records. Soundness is not affected
today.

- **Round 5 is closed.**
  - Review 9 B1: the probe `test_r5_b1` (a shadow appearing for `importlib.util.find_spec`) now
    recomputes.
  - I read `FileFinder.find_spec` in 3.13. Its answer depends on which candidates are in its cache of
    the folder's names, which the wrapper records with their kinds, and on `_path_isfile` and
    `_path_isdir`, which go through `_path_stat`, which is wrapped. Its cache refill (`_path_stat`
    of the folder's mtime) is wrapped too, and `invalidate_caches` at the watch's start makes every
    finder fill again under it. Zip entries on the path go through `_path_stat` in `zipimporter`.
    I found no route that bypasses these.
  - My earlier probes (reviews 1, 3, 5, 7) still pass.
- **B1** is blocking: a stat through `os.lstat` records the link's own kind, but `holds` compares it
  with `kind()`, which follows the link. Any unit that lstats a symbolic link (`Path.resolve`,
  `os.path.realpath`, `glob`) is therefore recomputed on every run, with nothing changed and with no
  "written without a trace" message. §2 lists the cases where T′ recomputes more than S as complete,
  and this case is not among them. The fix this calls for needs a read the trace does not record
  (the link's target).

## Blocking finding

**B1. An lstat is recorded with the link's kind and checked with the target's.**

- **What the note says.** §3: "each path stat'ed and the kind it had (file, directory, missing)". §2:
  "T′ recomputes more than S in one case: a unit R2 writes untraced while S would have kept it. That
  happens when the unit: …", followed by a list. On that list rests "It recomputes no more than S
  except for untraced units."
- **What the implementation does.**
  - The `lstat_` wrapper records `"other"` for a symbolic link (`S_ISREG` and `S_ISDIR` are false
    for `S_IFLNK`).
  - `holds` checks each recorded stat with `kind(p)`, which calls `os.stat` and follows the link
    (`"file"`).
  - The two never agree, so the trace never holds.
  - `posixpath.realpath`, which `Path.resolve()` and `os.path.realpath` call, lstats every component
    of the path.
- **Probe** (`test_e1_symlink_unchanged_is_kept`, fails at `f0a4a560`). `tools/data.json` is a link
  to `a.json`. The unit returns `Path('tools/data.json').resolve().read_text()`. Rerun with nothing
  changed, it is recomputed. The trace's `stats` hold `data.json: "other"`.
- **Why the fix is not only a comparison.** If `holds` compared like with like (an lstat kind with an
  lstat), a link retargeted to another existing file would keep the unit. The lstat kind stays
  "other", the old target the unit read is unchanged, and the new target is never named in the
  trace. `os.readlink`, which `realpath` calls, returns the target, and that read is neither recorded
  nor listed in §5 under H2. So a sound fix records which call was made and the link's target
  (`readlink`), and §3 and H2 name the target as a read.
- **Scope.** Grade 4's `teacher.py` runs `Path(__file__).resolve()`, as does `resume.py`. No component
  of this checkout's path is a link (`realpath` of the root is itself), so grade 4's units are not
  affected here. A checkout under a linked folder would recompute every unit on every run. Soundness
  holds today only because the mismatch always recomputes.

## Earlier rounds' findings

| Finding | Status at `f0a4a560` |
|---|---|
| Review 9 B1 (`util.find_spec` bypasses the wrapper) | Closed (probe `test_r5_b1` recomputes; searches recorded at the file system). |
| Reviews 1, 3, 5 and 7 (my probes) | Still closed. |

## Live instances

None. No trace is stored yet, and no path this checkout's units resolve passes a link.
