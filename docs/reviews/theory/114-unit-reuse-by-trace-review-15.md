# Theory review 15 of note 114: keeping a unit's result while what it used is unchanged (round 8, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 15: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 16). I did not look for it before recording
  this. Pipeline review 34, which round 8 answers, was read for J1.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `e9859291` (the
  round 8 commit, whole note, with the diff from `ed004f58`) and its index row, and
  `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** pipeline review 34 J1 and review 14 E1 as §13 cites them; CPython 3.13's
  `os.DirEntry` (`is_symlink`, `is_dir`, `is_file`, `stat`); CLAUDE.md rules 2 and 12.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-15-check.py`](114-unit-reuse-by-trace-review-15-check.py) (same
  directory). It reruns my probes from reviews 1 to 13 against `e9859291` and adds three listing
  probes, one per `DirEntry` test that pipeline review 34 named as unrecorded. Each probe checks that
  an unchanged rerun is kept, and that after the change the unit recomputes to what a fresh run
  gives. `test_pipeline.py`: 54 pass.

## Question

Does a listing now record everything a `DirEntry` answers from it, so that J1 is closed? Is §4's
watch list (review 14 E1) now what the code does?

## Verdict

**Pass.** No finding.

- **J1 is closed.** `listing` hashes each entry as its name, its own kind (`link`, `dir`, `file`,
  `other`, from `is_symlink`, and from `is_dir` and `is_file` without following) and its followed kind
  (from `stat()`, `missing` for a broken link). These are the answers of every `DirEntry` kind test,
  with or without following. Each of the three new probes recomputes after its change and is kept
  when nothing changed:
  - `is_file()` after a file becomes a broken link;
  - `is_symlink()` after a folder becomes a link to an equal folder;
  - `is_dir(follow_symlinks=False)` after the same change.
- **What a `DirEntry` can still answer.** It can also give `inode()` and the fields of `stat()` beyond
  the kind. These are stat fields other than the kind, which §5 already lists under H2.
- **Review 14 E1 is closed.** §4's watch list names `readlink` and says what `stat`, `lstat` and
  `stat(follow_symlinks=False)` each record, and that each is checked by the same call. That matches
  `stat_`, `lstat_`, `readlink_` and `holds`.
- **Earlier probes.** My probes from reviews 1, 3, 5, 7, 9, 11 and 13 still pass. Review 13 passed
  round 7 on reading and those probes, and missed J1. Its `os.walk` probe recomputed through
  `os.walk`'s other reads, as pipeline review 34 notes.

## Earlier rounds' findings

| Finding | Status at `e9859291` |
|---|---|
| Pipeline review 34 J1 (listing records only `is_dir()`) | Closed (three probes recompute; unchanged reruns kept). |
| Review 14 E1 (§4's watch list) | Closed. |
| Reviews 1 to 13 (my probes) | Still closed. |

## Live instances

None.
