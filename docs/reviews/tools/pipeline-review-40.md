# Tool review 40: pipeline (note 114 round 11, review 39 corrected)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 6284e1c9, the commit review 39 passed. Probed in a scratch worktree of 6284e1c9, never
on main.
**Governing:** note 114 §3 (*writes*), §4 R2, §16 ("a call is left out of the trace only when the
model names it"); theory reviews 21 B1 and 22 N1; workflow-correction.md W1, W8
**Verdict:** fail (N1). This replaces review 39's pass, which missed it.

## Finding

**N1 (blocking).** Theory reviews 21 (B1) and 22 (N1) both report this. I reproduced it
independently.

A file opened write-only without truncation is recorded only as writable (`writes: create` or
`open`). Its descriptor still answers what the file holds:

- `lseek` gives its size, and Python's append mode calls it to set `tell()`;
- `fstat` gives every stat field.

Neither call is in the tracer's filter, which covers path calls, listings, `fchdir` and sockets. So the
answer is neither recorded nor makes the unit untraced. This contradicts §16, which says a call is
left out only when the model names it.

**Probe.** `log` holds `abc`. The unit returns `open("log", "a").tell()`, which is 3, and writes
nothing. The traced record is `{"size": 3}`. Then `log` becomes `abcdefghij`. `kept` answers True,
while a fresh compute gives `{"size": 10}`.

Opening a log in append mode is ordinary use (W1). No grade 4 unit opens a file for writing: the
pool's semaphores are names it makes. So no grade 4 record is affected.

**What closes it.** Either treat every successful write-only open of a file the unit did not make
as a read of its content, hashed and bracketed like a read open, or make it untraced. Or add the
descriptor calls (`lseek`, `fstat`, `read`, `pread`, `mmap`) to the tracer and model them.

## What stands from review 39

M1 and M2 are closed, every earlier probe is sound, 62 of 62 tests pass, and grade 4's
`forms_compare` stays traced, equal to `certify()` run directly and kept. That all stands as review
39 recorded it. I recorded review 39 before reading the round's two theory reviews. Before recording
a pass, I now read the round's theory reviews whenever they are already filed.
