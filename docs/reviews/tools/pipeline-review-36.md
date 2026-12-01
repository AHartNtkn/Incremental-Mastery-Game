# Tool review 36: pipeline (note 114 round 8, review 35 corrected)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** e9859291, the commit review 35 passed. Probed in a scratch worktree of e9859291, never
on main.
**Governing:** note 114 §4 R2 ("a traced file, a fully read directory or a listed directory has a
ctime after the unit started" is written untraced); theory review 16 K1; workflow-correction.md W1, W8
**Verdict:** fail (K1). This replaces review 35's pass, which missed it.

## Finding

**K1 (blocking).** Theory review 16 (reader B, round 8) reported this. I reproduced it independently.

The followed kind that round 8 adds to each listed entry is the kind of a link's target. That target
can lie outside the listed folder. R2's changed-during-run check stats the listed folder, not the
targets of its links. The listing is hashed after the unit ends. So if a target changes kind while the
unit runs, the trace records the new kind, the next run finds it equal, and it keeps a record computed
from the old kind.

**Probe.** `d/l` is a link to `../x`, and `x` is a file. The unit records
`[(e.name, e.is_file()) for e in os.scandir("d")]`, which gives `[["l", true]]`, and then replaces `x`
with a folder. The trace is written. The next `kept` answers True, while `l` is no longer a file.

This is the during-run case that note 93 R1 and pipeline reviews 18–19 treat as ordinary: another
thread edits a file while a stage runs. Here the unit makes the change itself, which stands in for
that edit. The same gap existed before round 8, through `is_dir()` of a linked folder. Grade 4 lists
only by name patterns and reads no listed entry's kind, so no grade 4 record is affected.

**What closes it.** Either check the ctime of each listed link's target along with the folder, or record
each listing at the moment the unit lists it, as `stats` already records the kind the unit saw.

## What stands from review 35

The J1 fix, the probes, the 54 tests and the grade 4 end-to-end check stand as review 35 recorded them.
Only the verdict changes.
