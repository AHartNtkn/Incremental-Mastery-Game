# Theory review 23 of note 114: keeping a unit's result while what it used is unchanged (round 12, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 12 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 23: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 24). I did not look for it before recording
  this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `c2c6fcf1` (round 12,
  §17 and the new H2 list of descriptor calls; whole note, with the diff from `0dfcc276`) and its
  index row, and `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** review 21 (mine) and §17's table; Linux's descriptor calls (`fgetxattr`,
  `flock`, `fcntl`, `ioctl`); CLAUDE.md rules 2 and 12.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-23-check.py`](114-unit-reuse-by-trace-review-23-check.py) (same
  directory). It reruns my probes from reviews 1 to 21 against `c2c6fcf1` and adds two.
  - The toy unit no longer appends to `computed.log`. The tool's main loop logs each compute instead,
    outside the unit, as §17 asks: since round 12 an append from inside the unit is a read of the
    log's size.
  - `test_pipeline.py`: 63 pass.

## Question

Is review 21 B1 closed? Is H2's new list of untraced descriptor calls true: is the answer of every call
on a descriptor from a traced open a function of what the trace records?

## Verdict

**Not accepted.** One finding.

- **Review 21 B1 is closed.** Every open of a file, except an exclusive create or a write-only
  truncating open, now puts the file in *files*.
  - Probe `test_r11_size_…`: the unit is traced, kept with nothing changed, and recomputed to the new
    size after the file grows.
  - With the log append moved out of the unit, every earlier probe gives the sound outcome: the 13
    from reviews 1 to 17, review 19's five (untraced at the first run, then recomputed), and review
    21's rename probe (untraced).
- **The new tracer entries** (`pidfd_open`, `pidfd_getfd`, `process_vm_readv`, `ptrace`,
  `open_by_handle_at`) are not modelled. Each therefore makes the unit untraced, as §3 says.
- **B1** is blocking. H2's argument covers only answers that are a function of the file's content.
  Some descriptor calls on a file in *files* answer something else: its extended attributes, and
  locks held by other processes. Neither is recorded, and neither makes the unit untraced.

## Blocking finding

**B1. A descriptor call can answer more than the file's content.**

- **What the note says.**
  - H2: "Each is safe because of where its descriptor came from: an open the tracer saw: the file is
    in *files*, hashed and bracketed, so every answer that is a function of its content (bytes, size)
    is fixed".
  - §5's residual under H2 names only a stat's fields other than the kind, inherited descriptors, C
    `getenv` and shared memory.
- **What the implementation does.** A file opened for reading is kept by content. Calls on its
  descriptor are not traced, and some of them answer state that is not content:
  - **Extended attributes.** `fgetxattr` and `flistxattr` return the file's extended attributes. The
    same read by path (`getxattr`) is a `%file` call, unmodelled, and makes the unit untraced; the
    descriptor form does not. Setting an attribute moves the ctime, but the ctime only brackets the
    run, and between runs the check compares content.
  - **Locks.** `flock(LOCK_NB)`, `fcntl(F_GETLK)` and `F_OFD_GETLK` answer whether another process
    holds a lock on the file.
  - **Flags.** `ioctl(FS_IOC_GETFLAGS)` returns the file's attribute flags (immutable, append-only),
    and `fstatfs` describes the file system the file is on.
- **Probes** (both fail at `c2c6fcf1`, each keeping a stale record):
  - `test_new_extended_attribute_through_a_descriptor`: the unit returns
    `os.getxattr(fd, 'user.k')` of `tools/data.txt`, which is `1`. After the attribute is set to `2`,
    the content unchanged, the unit is kept with `1`.
  - `test_new_lock_through_a_descriptor`: the unit returns whether `flock(LOCK_SH|LOCK_NB)` succeeds,
    which gives `free`. While another process holds an exclusive lock, the unit is kept with `free`,
    while a fresh run gives `locked`.
- **What would fix it.** Trace `fgetxattr`, `flistxattr`, `flock`, `fcntl`, `ioctl` and `fstatfs`, and
  model each by its request. Make the unit untraced for any request whose answer is not a function of
  the file's kind or content.
  - Python's `open` calls `ioctl(TCGETS)` (`isatty`) on every open, and `fcntl(F_GETFD)` on some.
    Under strace, grade 4's `turn_degrees` makes 700 `TCGETS` and 4 `F_GETFD` calls and nothing
    else of these.
  - `TCGETS` on a file in *files* answers its kind (not a terminal), and `F_GETFD`/`F_SETFD`/
    `F_GETFL`/`F_SETFL`/`F_DUPFD` answer the unit's own descriptor state. These can be allowed.
  - Locks, extended attributes, `FS_IOC_*` and `fstatfs` cannot be allowed.

  Otherwise name them in H2 and §5 as residual, and show they are absent where traces are used.

## Earlier rounds' findings

| Finding | Status at `c2c6fcf1` |
|---|---|
| Review 21 B1 (a write open's size read through its descriptor) | Closed (probe `test_r11_size_…`: kept unchanged, recomputed after the file grows). |
| Review 19 B1 and B2 | Still closed (five probes untraced, then recomputed). |
| Reviews 1 to 17 (my probes) | Still closed. |

## Live instances

None. Under strace, grade 4's `turn_degrees` makes no lock, extended-attribute, `FS_IOC_*` or
`fstatfs` call. No trace is stored yet.
