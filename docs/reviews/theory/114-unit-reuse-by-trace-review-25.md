# Theory review 25 of note 114: keeping a unit's result while what it used is unchanged (round 13, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 13 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 25: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 26). I did not look for it before recording
  this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `ca19da57` (round 13,
  §18, the new H2 descriptor classes and H5; whole note, with the diff from `c2c6fcf1`) and its index
  row, and `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** review 23 (mine) and §18's table; Linux's `lseek` (`SEEK_DATA`, `SEEK_HOLE`);
  CLAUDE.md rules 2 and 12.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-25-check.py`](114-unit-reuse-by-trace-review-25-check.py) (same
  directory). It reruns my probes from reviews 1 to 23 against `ca19da57` and adds one.
  `test_pipeline.py`: 65 pass.

## Question

Is review 23 B1 closed? Is every call H2 now allows on a descriptor (`resume.DESC_CALLS`, `FCNTL_OK`,
`IOCTL_OK`) answered from what the trace holds, or from what the unit's own processes made?

## Verdict

**Not accepted.** One finding.

- **Review 23 B1 is closed.** Both probes (`fgetxattr`; `flock` against another process's lock) are
  now untraced at their first run, and each recomputes after its change.
- **Every earlier probe gives the sound outcome:** the 13 from reviews 1 to 17, review 19's five,
  review 21's two (the append probe is traced, kept, then recomputed), and review 23's two.
- **The default deny holds as far as I read it.**
  - `cls` gives an unknown descriptor no class, so a call on any descriptor the unit did not make
    is untraced.
  - `fcntl` and `ioctl` are allowed by command only.
  - A failed call on a file or an output pipe is untraced.
  - The input is `/dev/null`.
  - Paths cut at 4096 bytes are untraced.
- **H5** is stated with its reason and where grade 4 relies on it. That is a hypothesis, not a hole.
- **Grade 4 stays traced.** `turn_degrees` is traced (107 files, 64 KB), kept in 0.01 s, and took
  3.6 s to compute traced here.
- **B1** is blocking: `lseek` is allowed on a file for any `whence`, but `SEEK_HOLE` and `SEEK_DATA`
  answer the file's allocation, which the content hash does not fix.

## Blocking finding

**B1. `lseek` with `SEEK_HOLE` or `SEEK_DATA` answers more than the content.**

- **What the note says.** H2: the allowed calls "are reads (`read`, `pread`, `readv`) and `lseek`,
  `fstat` and `mmap`, which answer from the file's content and kind, or from what the unit's
  processes wrote". §5's residual names a stat's fields other than the kind and size, which covers
  `fstat`'s `st_blocks`, but nothing else.
- **What the implementation does.** `DESC_CALLS["lseek"]` allows the call on a *file* whatever its
  third argument. `SEEK_SET`, `SEEK_CUR` and `SEEK_END` answer from the size. `SEEK_HOLE` and
  `SEEK_DATA` answer where the file system has blocks, which is not a function of the bytes. A sparse
  file and the same bytes written out have one hash and different answers.
- **Probe** (`test_new_hole_found_by_lseek`, fails at `ca19da57`). `tools/data.bin` is 4096 bytes of
  `a`, a gap, then `b` at 1 MiB. On this ext4 file system that is a sparse file, and the unit's
  `os.lseek(fd, 0, os.SEEK_HOLE)` gives 4096. The test then writes the same bytes back out, so the
  content hash is unchanged and the file has no hole. The unit is kept with 4096, while a fresh run
  gives 1048577.
- **What would fix it.** Allow `lseek` only with `SEEK_SET`, `SEEK_CUR` or `SEEK_END`, read from the
  call's third argument as `fcntl` and `ioctl` commands already are, and make any other `whence`
  untraced. Or name the file's allocation in §5 next to `st_blocks`, as H2's residual. Then H2's
  "answer from the file's content and kind" is true for every allowed call.

## Earlier rounds' findings

| Finding | Status at `ca19da57` |
|---|---|
| Review 23 B1 (locks and extended attributes through a descriptor) | Closed (both probes untraced, then recomputed). |
| Review 21 B1, review 19 B1 and B2 | Still closed. |
| Reviews 1 to 17 (my probes) | Still closed. |

## Live instances

None. Python's own seeks are `SEEK_SET`, `SEEK_CUR` and `SEEK_END`, and no grade 4 tool calls
`SEEK_HOLE` or `SEEK_DATA`. No trace is stored yet.
