# Theory review 21 of note 114: keeping a unit's result while what it used is unchanged (round 11, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 11 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 21: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 22). I did not look for it before recording
  this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `0dfcc276` (round 11,
  `6284e1c9`, and the note-only `0dfcc276`; whole note, with the diff from `345544b6`) and its index
  row, and `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** review 19 (mine) and §16's table; CLAUDE.md rules 2 and 12.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-21-check.py`](114-unit-reuse-by-trace-review-21-check.py) (same
  directory). It reruns my probes from reviews 1 to 19 against `0dfcc276` and adds two.
  - Review 19's five probes are now `test_r10_…`. A probe is sound when the unit is written untraced
    at its first run, or when it is kept with nothing changed and recomputed after the change.
  - `setup_unit` takes `untraced_ok`, so that being untraced is not counted as a failure.
  - `test_pipeline.py`: 62 pass.

## Question

Are review 19 B1 (`/proc`) and B2 (a write call's answer) closed? Does every write call whose answer
the unit can depend on now reach the trace or make the unit untraced?

## Verdict

**Not accepted.** One finding.

- **Review 19 B1 is closed.**
  - All four `/proc` probes are now untraced at their first run (`environ`, `root/…`, `cwd/…`, the
    parent's `environ`), and each recomputes after its change.
  - The test that the kernel's name (`-y`) is the path the tool's process resolves now is a sound
    guard against magic links and descriptor names.
  - `maps` and `stat` are left out only for a pid in the tracer's logs.
- **Review 19 B2 is closed for the calls it named.**
  - A failed `mkdir` makes the unit untraced (probe `test_r10_existence_…`).
  - A name the unit made is recorded as `new` and checked by `writable`.
  - Any call that changes or removes a name the unit did not make is untraced.
  - New probe `test_new_rename_destination`: `os.replace` of a file the unit made onto a name it did
    not make. This was the case I suspected, because the destination's kind decides `EISDIR`. It is
    untraced, because `rename` lists both of its paths as changed names, so the destination must
    also be one the unit made.
  - The cost: the usual atomic-write pattern (a temporary file, then `os.replace` onto an existing
    file) and `os.makedirs(…, exist_ok=True)` on an existing folder are always untraced. Grade 4's
    units use neither (§16).
- **Earlier probes.** All 13 of my probes from reviews 1 to 17 still pass.
- **B1** is blocking: a file opened only for writing is recorded as writable, but its descriptor
  answers the file's size and every stat field. That answer is neither recorded nor untraced.

## Blocking finding

**B1. A file opened for writing without truncation is read through its descriptor.**

- **What the note says.** §3 *writes*: "each file it opened for writing, whose success answers that
  it could, recorded as `create` … or `open`". §16: "a call is left out of the trace only when the
  model names it, … everything else is either recorded or makes the unit untraced". The code skips a
  `stat` of a descriptor because "its open is recorded".
- **What the implementation does.** An open with `O_WRONLY` (with or without `O_APPEND`/`O_CREAT`) and
  no `O_TRUNC` counts into *writes*, not *opens*. The file's content and stat are therefore not in
  the trace. Its descriptor still answers:
  - `lseek(fd, 0, SEEK_END)`, which Python's append mode always calls, gives the size;
  - `fstat(fd)`, which Python's `open` always calls, gives every field.

  Neither call is in the traced set, and the `fstat` is skipped on the strength of a recorded open
  that, for a write, records only writability.
- **Probe** (`test_new_size_of_a_file_opened_for_appending`, fails at `0dfcc276`). `tools/sub/log`
  holds `abc`. The unit returns `open('tools/sub/log', 'a').tell()`, which is 3, and writes nothing.
  The trace holds `writes: {…/tools/sub/log: "create"}` and no *files* entry for it. After the file
  is rewritten to `abcdef`, the unit is kept with 3, while a fresh run gives 6.
- **What would fix it.** For an open for writing of a file that existed before the open (anything but
  an exclusive create or a truncating one), record the file by content like a read and bracket it by
  ctime. Its own writes then move its ctime and make the unit untraced, which is sound. Or make such
  an open untraced. A truncating open leaves only the stat fields beyond the kind, which §5 already
  lists under H2.

## Earlier rounds' findings

| Finding | Status at `0dfcc276` |
|---|---|
| Review 19 B1 (`/proc/self/`, `/proc/<pid>/` dropped) | Closed (four probes untraced, then recomputed). |
| Review 19 B2 (write calls' answers discarded) | Closed for failed calls and changed names (probe untraced). A write open's descriptor is open: B1 above. |
| Reviews 1 to 17 (my probes) | Still closed. |

## Live instances

None. The writes of grade 4's units are exclusive creates under `/dev/shm` (§16), which this finding
does not reach. No trace is stored yet.
