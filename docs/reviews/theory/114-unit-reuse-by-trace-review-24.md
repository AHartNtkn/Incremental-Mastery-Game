# Theory review 24 of note 114: keeping a unit's result while what it used is unchanged (round 12, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 12 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 24: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 23). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `c2c6fcf1`: H2's
  new list of untraced descriptor calls, §3 *files*, §4's tracer, §16's narrowed claim and §17. Also
  that commit's change to `procedure/resume.py` (every open that does not truncate a write-only
  file counts as a read, and five calls are added to the tracer).
- **Checked against:** my review 22 (round 11) and the §17 closure table.
- **Method.**
  - [`114-unit-reuse-by-trace-review-24-check.py`](114-unit-reuse-by-trace-review-24-check.py) is
    review 22's probe script with three probes added, R12-1 to R12-3. It writes nothing in the repo.
    Python 3.13.18, strace 6.8.
  - `procedure/tests/test_pipeline.py` run: 63 pass.

## Question

Is review 22 N1 closed? H2 now says each call on a descriptor that the tracer does not show is safe
"because of where its descriptor came from". Does that argument cover every answer such a call
gives?

## Verdict

**Fail.** Two blocking findings. N1's probe is closed, and every earlier probe is sound.

```
R12-1: another process releases a lock the unit tested       COMPUTED -> KEPT  STALE  kept {'free': False}, fresh {'free': True}
R12-2: free inodes of the file's file system change          COMPUTED -> KEPT  STALE  kept ffree 16569513, fresh 16569459
R12-3: another process writes a truncated file during run    COMPUTED -> KEPT  STALE  kept {'size': 7}, fresh {'size': 0}
R11-1: a file opened for appending grows                     COMPUTED -> COMPUTED  sound
R10-1, R10-2, R8-1 and every probe of reviews 2 to 16        sound; unchanged reruns kept
R10-3: a different standard input                            stale, the residual §5 states
```

- **N1's probe is closed.** An append open is now in *files*. It is hashed and bracketed, so R11-1
  recomputes.
- **§16's claim is narrowed** to the calls the tracer shows, as review 22 asked. The finding below
  is about H2's new justification for the calls the tracer does not show.

## Blocking findings

**P1. H2's case for a descriptor from a traced open is that "every answer that is a function of its
content (bytes, size) is fixed". But a call on such a descriptor can also answer things that are not
a function of the file's content, and that move no ctime. H2 does not name these, and §5 does not
list them as residuals.**

- **Probe R12-1.**
  - The unit opens `lockf` for reading, so it is in *files*.
  - It returns whether `fcntl.flock(f, LOCK_EX | LOCK_NB)` succeeds.
  - At the first run, another process holds the lock, so the unit returns `False`.
  - Once that process ends, the next run keeps `False`, while a fresh run gives `True`.
- **Probe R12-2.**
  - The unit opens `data` for reading and returns `os.fstatvfs(fd).f_ffree`, the number of free
    inodes on the file system.
  - After 50 files are made elsewhere, the unit is kept with the old count.
- **Scope.** Other calls of this kind are:
  - `fcntl` with `F_GETLK`, `F_OFD_GETLK` or `F_GETLEASE`;
  - `fstatfs`;
  - an `ioctl` that answers about the device or the file's layout rather than its content.

  H2's "(mode, owner, times, link count)" residual is the fields of a stat. Neither a lock nor a
  file system's counts is one of those fields.
- **What closes it.** There are two ways.
  - Trace the descriptor calls whose answers are not a function of content: `flock`, `fcntl`,
    `fstatfs` and `ioctl`. Either record them or have them make the unit untraced, and then H2 lists
    only calls that answer from content.
  - Or name those answers in H2 and §5 as residuals.

  The first keeps H2's argument a proof. The second needs H2 to list every call that is left out.

**P2. §3 leaves a write-only open that truncates out of *files*, because "its descriptor answers
only the unit's own writes". That holds only if no other process writes the file while the unit
runs, and nothing checks that. The file is in no ctime bracket, which is the rule every other item
uses for a change made during the run (R2, reviews 16 K1 and 18 L1).**

- **Probe R12-3.**
  - The unit opens `out.txt` with `"w"`, then waits until `os.fstat(fd).st_size` is non-zero, for
    at most 3 s, and returns that size.
  - While the unit runs, another process appends 7 bytes to the file.
  - The record says 7. The next run keeps it, because `writable` still holds. A fresh run, with no
    other writer, gives 0.
- **Scope.** The same argument covers an exclusive create (`make`). Its name was free when the unit
  made it, but once made, any process can open it and write to it.
- **What closes it.** The unit's own writes move the ctime, so a ctime bracket cannot tell its writes
  from another process's. Either:
  - put a truncating open into *files*, so that the unit's own write leaves it untraced, and say
    whether that costs any keeping in grade 4 (§16 says `certify` writes only through exclusive
    creates under `/dev/shm`);
  - or state in H2 the hypothesis that no other process writes a file the unit made or truncated
    while the unit runs, and justify it for the pipeline's runs.

## Residual confirmed

R10-3 (standard input) is still stale, as §5 states.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
