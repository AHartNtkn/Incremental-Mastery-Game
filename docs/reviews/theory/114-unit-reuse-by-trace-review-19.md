# Theory review 19 of note 114: keeping a unit's result while what it used is unchanged (round 10, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 19: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 20). I did not look for it before recording
  this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `345544b6` (the
  round 10 commit, whole note, with the diff from `cba4b48e`) and its index row, and
  `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** review 17 B1 (mine) and §15's table; strace 6.8's output format with `-ff -y
  -xx`; CLAUDE.md rules 2 and 12.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-19-check.py`](114-unit-reuse-by-trace-review-19-check.py) (same
  directory). It reruns my probes from reviews 1 to 17 against `345544b6` and adds five. My earlier
  scripts deleted `HOME` after the usercustomize probe instead of restoring it, as §15 notes; this
  script restores it. `test_pipeline.py`: 60 pass. Overhead was timed on grade 4's
  `certify` (below).

## Question

Is review 17 B1 closed? Is `resume.syscalls` a sound reading of the tracer's logs, and does every
system call whose answer the unit can depend on either reach the trace or make the unit untraced?

## Verdict

**Not accepted.** Two findings, both soundness.

- **Review 17 B1 is closed.** `_FORMAT` is taken once as the tool's process loads `resume.py`, and
  the unit's process reads `resume.py` through the tracer, so it is in *files*, bracketed. Probe
  `test_r9_b1`: a unit that edits the helper during its run is written untraced, and the next run
  recomputes it.
- **Earlier probes.** All 13 of my probes from reviews 1 to 15 pass at `345544b6`.
- **The parsing holds.**
  - `-ff` writes one log per thread, so no call is split into `unfinished`/`resumed` halves.
  - `-xx` prints every string as hex escapes, so no path can hold `) = ` and the last match of
    `\)\s+= ` is the return.
  - Each log is read from the first `execve` that returned 0. A second successful `execve` anywhere
    makes the unit untraced.
  - A failed open is recorded as `missing` whatever the error (`EACCES`, `EISDIR`, `EEXIST` of an
    `O_EXCL` open). This recomputes more than needed but is sound. A `stat` of an empty path
    (`fstat` of a descriptor) is skipped because its open is recorded.
  - Every `%file` call outside the five modelled sets and `WRITE_CALLS` makes the unit untraced:
    `chdir`, `statfs`, `getxattr`, `name_to_handle_at`, `inotify_add_watch` and the rest.
- **B1** is blocking: every path under `/proc/self/` and `/proc/<pid>/` is dropped from *files*.
  Some of these are reads from outside the process, and others are any file in the file system.
- **B2** is blocking: the answers of the calls in `WRITE_CALLS` are discarded. A failed `mkdir`,
  `unlink`, `rename` or `link` tells the unit whether a path exists.
- **Overhead on grade 4.**
  - `forms_compare`: 29.1 and 28.6 s bare, 29.3 and 28.9 s as a traced unit, about 1%. The note
    reports 8%.
  - `turn_degrees`: 0.1 s bare, 1.0 to 1.4 s traced. Each unit pays about 1 s for its own process,
    the tracer and the hashing.
  - Each trace is about 61 KB and holds 107 files. A `kept` check takes 0.01 s.
  - A traced record equals the bare one.
  - The cost is a fixed ~1 s per unit, which matters only for families that compute in well under a
    second.

## Blocking findings

**B1. `/proc/self/` and `/proc/<pid>/` are dropped as "the unit process's own state".**

- **What the note says.** §3 leaves out "the unit process's own `/proc/self`". H2: "Every read from
  outside the process is a system call the tracer sees". §4 R2: a call the model does not account for
  makes the unit untraced.
- **What the implementation does.** `trace()` skips every opened path that starts `/proc/self/`, or
  `/proc/` followed by any number, with the comment "the unit process's own state (its memory map)".
  Under those prefixes are:
  - **the environment**, `/proc/self/environ`. That is the whole environment as the process started,
    which the note treats as "read the whole environment" when it comes through `os.environ`.
  - **any file**, by `/proc/self/root/<path>`, `/proc/self/cwd/<path>` and `/proc/self/fd/<n>`.
  - **other processes' state**, `/proc/<pid>/…` for any pid, the parent's included.
- **Probes** (all four fail at `345544b6`, each keeping a stale record):
  - `test_new_environment_read_through_proc_self_environ`: the unit returns `TOY_X` as read from
    `/proc/self/environ`. It is kept with `TOY_X` unset, then set to 1, then set to 2.
  - `test_new_file_read_through_proc_self_root`: the unit returns the content of `tools/data.txt`,
    read as `/proc/self/root/<its absolute path>`. After the file changes from `a` to `b`, it is kept
    with `a`.
  - `test_new_file_read_through_proc_self_cwd`: the same, read as `/proc/self/cwd/tools/data.txt`.
  - `test_new_other_process_state_through_proc_pid`: the unit returns `TOY_X` from the parent's
    `/proc/<ppid>/environ`. It is kept after `TOY_X` changes.
- **What the runtime actually reads there.** Under strace, Python 3.13's start-up and a grade 4
  `certify` unit open only `/proc/self/maps` and `/proc/self/stat`, and readlink `/proc/self/exe`
  (the interpreter, which `startup` already hashes).
- **What would fix it.** Drop only the named files that are the process's own run-time state
  (`maps`, `stat`, and the like). Make any other open under `/proc/self/`, `/proc/thread-self/` or
  `/proc/<pid>/` untraced. Or, for `root`, `cwd` and `fd`, resolve the path through the link and
  record the target like any other file.

**B2. A write call's answer is a read, and it is discarded.**

- **What the note says.** §4: "Calls that only write (unlink, rename, mkdir, chmod, …) are left out;
  their effect on anything the unit read shows in that item's ctime bracket."
- **What the implementation does.** `syscalls()` skips every call in `WRITE_CALLS`, whether it
  succeeded or failed. But the call's return value depends on the file system:
  - `mkdir`, `link` and `symlink` fail with `EEXIST` exactly when the path exists;
  - `unlink`, `rmdir` and `rename` fail with `ENOENT` when it does not;
  - `rmdir` fails with `ENOTEMPTY` when the folder has entries.

  A unit that branches on that answer has read the path's existence, and the ctime bracket covers
  only items already in the trace. The bracket argument is about the call's effect, not its answer.
- **Probe** (`test_new_existence_answered_by_a_failed_mkdir`, fails at `345544b6`). The unit returns
  `exists` when `os.mkdir('tools/sub/thing')` raises `FileExistsError`, and `made` otherwise. Nothing
  else lists or stats `tools/sub`. After `thing` is deleted, the unit is kept with `exists`, while a
  fresh run gives `made`.
- **What would fix it.** Record a write call's outcome as a read of its path (or paths): its success,
  or its error number, checked by rerunning the same test (`lexists`, a listing for `ENOTEMPTY`).
  Or make any failed write call untraced. Then state in §4 that a write's answer is a read.

## Earlier rounds' findings

| Finding | Status at `345544b6` |
|---|---|
| Review 17 B1 (`format` taken after the run) | Closed (`_FORMAT` at load; probe `test_r9_b1`: untraced, then recomputed). |
| Reviews 1 to 15 (my probes) | Still closed (13 probes pass, with `HOME` restored). |

## Live instances

None found. Grade 4's `certify` opens only `/proc/self/maps` and `/proc/self/stat` there and makes no
failing write call (strace of `turn_degrees`). No trace is stored yet.
