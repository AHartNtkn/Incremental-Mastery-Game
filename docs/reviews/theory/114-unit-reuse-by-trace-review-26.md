# Theory review 26 of note 114: keeping a unit's result while what it used is unchanged (round 13, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 13 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 26: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 25). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `ca19da57`: H2's
  descriptor classes, H5, §5 and §18. Also that commit's `procedure/resume.py`: the tracer filter
  (`%file,%desc,%network,%ipc` plus the process calls), `DESC_CALLS` and the classes, `_run`'s
  `/dev/null` input and output pipes, and the bracket on files the unit made.
- **Checked against:** my review 24 (round 12) and the §18 closure table.
- **Method.**
  - [`114-unit-reuse-by-trace-review-26-check.py`](114-unit-reuse-by-trace-review-26-check.py) is
    review 24's probe script with two probes added, R13-1 and R13-2. It writes nothing in the repo.
    Python 3.13.18, strace 6.8.
  - `procedure/tests/test_pipeline.py` run: 65 pass.

## Question

Are review 24's P1 and P2 closed? H2 now says: "Every read from outside the process is a system call
the tracer sees, or a read of `os.environ` (§5 lists the rest)." The tracer now shows the classes
`%file`, `%desc`, `%network` and `%ipc`. Does every read from outside the process fall in one of
those classes, or in §5's list?

## Verdict

**Fail.** One blocking finding. P1 and P2 are closed, and every earlier probe is sound.

```
R13-1: the host name changes (uname)                    COMPUTED -> KEPT      STALE  kept 'probe-a', fresh 'probe-b'
R13-2: free memory changes (sysinfo)                    COMPUTED -> KEPT      STALE  kept 241, fresh 232
R12-1: a lock another process held is released          COMPUTED -> COMPUTED  sound (flock is untraced)
R12-2: free inodes change (fstatvfs)                    COMPUTED -> COMPUTED  sound (fstatfs is untraced)
R12-3: another process writes a truncated file           COMPUTED -> COMPUTED  sound (in files, bracketed)
R11-1, R10-1, R10-2, R8-1 and every probe of reviews 2 to 16   sound; unchanged reruns kept
R10-3: a different standard input                       the unit now reads /dev/null; kept '' equals fresh ''
```

- **P1 is closed.** Every call on a descriptor is now traced. A call is allowed only on the classes
  `DESC_CALLS` names, and `fcntl` and `ioctl` only for the commands named in `FCNTL_OK` and
  `IOCTL_OK`. `flock` and `fstatfs` leave the unit untraced.
- **P2 is closed.** A truncating open is in *files*, and every name the unit made is bracketed. A
  file the unit removed is H5's hypothesis, which the note now states, with where grade 4 relies on
  it.
- **The standard-input residual is gone.** The unit's input is `/dev/null`, so R10-3's two inputs
  never reach it. The probe's "STALE" label compares the kept record with the input text, not with a
  fresh run.

## Blocking finding

**Q1. Default deny is still decided by the tracer's filter, not by the model. The filter is a list
of classes (`%file`, `%desc`, `%network`, `%ipc`, and five named calls). A system call outside those
classes is never shown, so it is neither allowed by a rule nor refused. Some of those calls read
state from outside the process that is neither a file nor inherited: `uname` (the host name, the
kernel's release) and `sysinfo` (free memory, the number of processes, uptime, load). H2 says every
such read is a call the tracer sees. §5's list does not name these: "state the unit inherits other
than descriptors, such as resource limits" covers `getrlimit` and `getuid`, not live system state.**

- **Probe R13-1.** The unit returns `os.uname().nodename`. Each run is started under `unshare -u`
  with its own host name. Changing the name from `probe-a` to `probe-b` keeps the unit with
  `probe-a`.
- **Probe R13-2.** The unit returns `os.sysconf('SC_AVPHYS_PAGES')`, which glibc answers through
  `sysinfo`. Another process takes 512 MB between runs, and the unit is kept with the old count.
- **Scope.** The same holds for every call outside the four classes that answers about the system.
  That includes `sysinfo` and `uname`, and also `getcpu`, `sched_getaffinity` (inherited, so it is
  §5's), `syslog`, `getpriority` on another process, and `kcmp`. Which calls fall outside depends on
  strace's class tables, not on anything the note states.
- **What closes it.** Make the filter itself default deny.
  - Trace every call (`-e trace=all`, or trace everything except a named list of calls that answer
    only about the process itself or the clock: `brk`, `mprotect`, `futex`, `clock_gettime`,
    `getpid`, `rt_sigaction` and the like).
  - Have `syscalls` allow a call by name only when the model names it, and make every other call
    leave the unit untraced. That is the rule round 11 already applies to the calls it sees.
  - H2 can then list the calls left untraced as a finite list, each with why it answers nothing from
    outside, instead of relying on strace's classes.
  - Or, if the cost is too high, name `uname` and `sysinfo` in §5 as residuals, and state in H2 that
    the filter is a list of classes and which outside state it leaves out.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
