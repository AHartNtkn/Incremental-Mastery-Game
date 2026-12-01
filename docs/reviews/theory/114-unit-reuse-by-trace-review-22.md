# Theory review 22 of note 114: keeping a unit's result while what it used is unchanged (round 11, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 11 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 22: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 21). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `0dfcc276` (the
  latest commit touching it), with `6284e1c9`'s changes to `procedure/resume.py`: `/proc` default
  deny, the `writes` item and `writable`, and the make and change calls.
- **Checked against:** my review 20 (round 10), the §16 closure table, §3's "When each item is
  recorded", and H2 and §5.
- **Method.**
  - [`114-unit-reuse-by-trace-review-22-check.py`](114-unit-reuse-by-trace-review-22-check.py) is
    review 20's probe script with one probe added, R11-1. It writes nothing in the repo. Python
    3.13.18, strace 6.8.
  - `procedure/tests/test_pipeline.py` run: 62 pass.

## Question

Are review 20's M1 and M2 closed? §16 says the rule is now "default deny throughout: a call is
left out of the trace only when the model names it … and everything else is either recorded or
makes the unit untraced." Does that hold?

## Verdict

**Fail.** One blocking finding. M1 and M2 are closed, and every earlier probe is sound.

```
R10-1: another process's /proc entry changes        COMPUTED -> COMPUTED  sound (now untraced)
R10-2: a folder a mkdir found existing is removed   COMPUTED -> COMPUTED  sound (the failed mkdir is untraced)
R11-1: a file opened for appending grows            COMPUTED -> KEPT      STALE  kept {'size': 3}, fresh {'size': 10}
R10-3: a different standard input                   stale, the residual §5 states
R8-1 and every probe of reviews 2 to 16              sound; unchanged reruns kept
```

- **M1 is closed.**
  - A read under `/proc` is now untraced, unless it is the process's own `maps` or `stat` for a pid
    that has a log in `calls/`, or a read of `/proc/sys`, whose content is compared (H4).
  - An open must resolve (`-y`) to the tool's `realpath` of the same path, so `/dev/stdin` and the
    magic links are untraced too.
- **M2 is closed.**
  - A failed write call is untraced.
  - A name the unit makes is recorded as free (`writes: new`), and `writable` checks it at the next
    run, so R10-2's success case recomputes when the name is taken.
  - A change or removal is allowed only on a name the unit made in the run.
  - `link`'s and `rename`'s two operands are resolved against their own descriptors.

## Blocking finding

**N1. "Default deny throughout" holds only for calls that name a path. The tracer is filtered to
`%file`, `getdents`, `fchdir`, the socket calls and `io_uring_setup`. A call on a descriptor
(`lseek`, `fstat`, `read`, `pread`, `mmap`) is never seen, so it is neither recorded nor untraced.
On a descriptor the unit opened for reading this costs nothing, because the file's content is
hashed and bracketed. On one it opened write-only, the trace keeps only `writes: create` or `open`,
which means the file is writable. Yet the descriptor still answers what the file holds, through its
size.**

- **Probe R11-1.**
  - The unit returns `open(H / "log", "a").tell()`. That is an `O_WRONLY|O_CREAT|O_APPEND` open,
    whose position is the file's size, and the unit writes nothing.
  - The file holds 3 bytes at the first run. An outside writer then makes it 10.
  - The next run keeps `{'size': 3}`, while a fresh run gives 10. `log` is in no item: the open is
    write-only, so it is not in *files*, and `writable` still holds.
- **Why §5 does not cover it.** H2's residual names "a stat's fields other than its kind (size or
  time used as data)", meaning a `stat` call whose kind is recorded. Here no stat is made. The size
  comes from the open file's position, through a call the tracer filter excludes, on a file the
  trace treats as written and not read. §16 states that the rule leaves out nothing it does not
  name.
- **What closes it.** Either treat any write open of an existing file without `O_TRUNC` as a read,
  hashed and bracketed (the unit's own write then moves the ctime, and the unit is untraced, which
  is sound). Or add the descriptor calls that answer about a file (`lseek`, `fstat`, `fstatat` with
  an empty path, `pread`, `mmap`) to the filter, and record or refuse them on write-only
  descriptors. Then restate §16's "default deny" as what it covers: every call the filter shows.
  State in H2 which calls the filter does not show, and why each is safe.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
