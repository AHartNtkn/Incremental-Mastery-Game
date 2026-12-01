# Theory review 20 of note 114: keeping a unit's result while what it used is unchanged (round 10, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 20: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 19). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `345544b6`
  (§3, §4 R2, §5 and §15), and `procedure/resume.py` at that commit. That means the tracer command
  (`TRACER`), `syscalls` (the parse of strace's per-process logs), the reduced `Watch`, and
  `trace`.
- **Checked against:** my review 18 (round 9), the §15 closure table, and strace 6.8's output on
  this machine. I read a sample log for `stat`, `lstat`, `openat` with `-y` decoration, `getdents64`
  and `access`.
- **Method.**
  - [`114-unit-reuse-by-trace-review-20-check.py`](114-unit-reuse-by-trace-review-20-check.py) is
    review 16's probe script with three changes. It runs as the pipeline runs the tools, with
    `PYTHONDONTWRITEBYTECODE=1`. It gives each probe an existing `HOME`, so that `site`'s user
    lookup does not open a socket and make every unit untraced. And it adds three probes, R10-1 to
    R10-3. It writes nothing in the repo. Python 3.13.18.
  - Without the first change, the tool process's own `__pycache__` write in `procedure/` lands
    within the 50 ms margin, and the first run of every probe is untraced. That is sound, but it
    hides keeping, which is what the probes test.
  - `procedure/tests/test_pipeline.py` run: 60 pass.

## Question

Is review 18 L1 closed? Does the parse of the tracer's output record soundly what the unit asked
the kernel, and does R2's claim hold that "a call the model does not model makes the unit
untraced"?

## Verdict

**Fail.** Two blocking findings.

```
R10-1: another process's /proc entry changes          first: COMPUTED  next: KEPT  STALE  kept {'adj': '0'}, fresh {'adj': '500'}
R10-2: a folder a mkdir found existing is removed     first: COMPUTED  next: KEPT  STALE  kept {'first': False}, fresh {'first': True}
R10-3: a different standard input (residual, H2)      first: COMPUTED  next: KEPT  stale, as §5 states
R8-1 and every probe of reviews 2 to 16                all sound; unchanged reruns are kept (B3's spawn unit is recomputed, as R2 says)
```

- **Review 18 L1 is closed.**
  - `started` and the start-up environment are taken in the tool's process before
    `subprocess.run`.
  - The tracer records the interpreter's opens from its `execve` on: the dynamic linker's
    `libpython` and system libraries, and the helper's imports.
  - Those opens land in *files* and are bracketed. The binary itself is hashed before the launch,
    so a change on either side of that hash shows at the next run.
- **The parse.**
  - `-xx` puts every path in hex, so no path can hold the `") = "` that `syscalls` splits on, nor
    the commas and quotes it tokenises on.
  - Per-thread logs (`-ff`) leave no interleaved calls. An unfinished call is untraced. A path
    relative to a descriptor resolves through `-y`'s decoration, and a bare relative path resolves
    through the unit's recorded working directory, which the unit cannot change (`chdir` and
    `fchdir` are untraced).
  - Module-load opens are subtracted per path by count, so a module's source opened again as data
    is still hashed.
  - I found no defect in the parse itself. Both findings are in what the parse chooses to drop.

## Blocking findings

**M1. §3 says the reads left out of *files* include "the unit process's own `/proc/self`". The
code drops every path under `/proc/<digits>/`: `p.startswith("/proc/") and p.split("/")[2].isdigit()`.
That covers every process on the machine, not only the unit's own. A read of another process's
state is then neither hashed nor untraced.**

- **Probe R10-1.** The unit returns `/proc/<pid>/oom_score_adj` of a `sleep` that the probe
  started. Changing that value from 0 to 500 keeps the unit with "0".
- **What closes it.** The tracer names the unit's own processes: the pids of the per-process logs
  in `calls/`. Drop `/proc/self/` and `/proc/<pid>/` for those pids only. Treat another pid's entry
  like other kernel state without a ctime, or make the unit untraced.

**M2. R2 leaves out "Calls that only write (unlink, rename, mkdir, chmod, …)", because "their
effect on anything the unit read shows in that item's ctime bracket". But a write call's outcome is
itself a read. `mkdir` answers whether the path existed (`EEXIST`), `unlink` and `rmdir` answer
whether it was there (`ENOENT`, `ENOTEMPTY`), and `rename` and `link` answer the same. A unit
that branches on that outcome has read the state of a path that no item of the trace names.**

- **Probe R10-2.** The unit returns `{'first': True}` if `os.mkdir(H / 'flag')` succeeds and
  `{'first': False}` on `FileExistsError`. `flag` exists at the first run, made by the probe and
  not by the unit. Removing it afterwards keeps the unit with `False`, while a fresh run gives
  `True`.
- **Scope.** `os.makedirs(..., exist_ok=True)` gives the same result either way, but `exist_ok`
  is decided inside Python from the error, so the call cannot tell the cases apart. A failed
  `O_CREAT|O_EXCL` open is the same kind of read. It is recorded today as the path's kind
  "missing", which the next run's stat contradicts, so it only over-recomputes.
- **What closes it.** Record each write call's outcome as a read of the path's prior state. A
  success of `mkdir`, `symlink`, `link` or an exclusive create means "missing". `EEXIST` means it
  exists. A success of `unlink` or `rmdir` means it exists, and `ENOENT` means missing. Compare
  that with the path's kind at the next run, except for paths the unit created itself in the run.
  Or make any write call outside the helper's scratch untraced, if grade 4's units make none
  (pool semaphores under `/dev/shm` would need checking).

## Residual confirmed

R10-3: a unit that reads its inherited standard input is kept when the input changes. §5 names this
under H2 ("a read through a descriptor the unit inherited"), so it is not a finding. The probe
shows that the residual is real and that it is easy to reach.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
