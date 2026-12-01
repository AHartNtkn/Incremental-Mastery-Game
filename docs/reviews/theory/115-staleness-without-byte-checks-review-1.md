# Theory review 1 of note 115: deciding staleness and reuse without byte-for-byte checks (round 1, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 1: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 2). I did not look for it before recording
  this.
- **Reviewed:** [note 115](../../theory/115-staleness-without-byte-checks-resolution.md) at `4089ae4d`
  (whole note) and its index row. Also the code it says landed:
  - `procedure/resume.py`: `kept`, `holds`, `same_code`, `outside`, `trace`;
  - `procedure/verify.py`: `differs`, `blob`, `form`, `same_form`, `stat`, `stat_holds`;
  - `procedure/pipeline.py run`'s anchor;
  - every caller of `verify` in `procedure/`.
- **Checked against:**
  - decision 2026-12-01 "No byte-for-byte checks" and its two follow-ups ("Unit reuse and stage
    staleness by git and parsed form (note 115 R3, R4)", "Bindings by commit and git, and no rebuild
    comparisons (note 115 R5, R6)");
  - CLAUDE.md rules 2, 12, 13 and 16;
  - `docs/workflow-correction.md` (W1, W9);
  - note 114 §5 and its open review 25 B1.
- **Method.** Reading, and
  [`115-staleness-without-byte-checks-review-1-check.py`](115-staleness-without-byte-checks-review-1-check.py)
  (same directory).
  - It holds one control and three probes on `test_pipeline.py`'s scratch repository, with the unit's
    files committed so that the run is anchored at a commit (R1).
  - My note 114 probe script (review 25) still gives the sound outcome on every probe of reviews 1 to
    23 against `4089ae4d`. Two of its probes print the trace's old `files` field and now raise before
    asserting.
  - `test_pipeline.py`: 68 pass, 1 fails (`test_kernel_edit_needs_a_new_decision`, B3). That test fails
    in 5 to 6 of 10 runs alone.

## Question

Does each rule replace its byte check with one that decides the same question, by git and what
affects results, and is unit reuse (R2, R3) still sound under the hypotheses the note states? Is §1's
list of byte checks complete?

## Verdict

**Not accepted.** Three blocking findings and one non-blocking.

- **What holds.**
  - R2's handling of repository files is sound as far as I read and probed.
    - A file git reports unchanged since `B` is as `B` holds it (H3).
    - A file git reports changed keeps the unit only when its parsed form is equal. Control
      `test_control_reformatted_json_is_kept`: a reformatted `.json` file keeps the unit, and a
      changed value recomputes it.
    - A file that differed from `B` when it was read is held by `[mtime, ctime, size, inode]`, and
      its ctime cannot be set back.
    - A file restored during the run is caught by note 114's ctime bracket, which `trace` keeps.
    - `kept`'s re-anchoring at a new commit needs git to report every named file equal to that
      commit, which, with `holds` passing, is what the unit read.
  - Nothing in `holds` reads a digest. A `.py` file read as data (not run) counts as changed on any
    change git reports, so a comment there recomputes; that is sound.
  - No repository reader of `.json` uses `parse_float`, `parse_int` or `object_pairs_hook`, so
    comparing the parsed value (with `json.dumps` of it keeping types and key order) matches what
    the readers see, as H1 says.
- **B1** is blocking: R2 keeps a file outside the repository by its size and mtime, which a writer can
  set back. The note states as fact that "any reinstall or edit moves" them and names no hypothesis.
- **B2** is blocking: §1's list misses `dag.py`'s publish check (C12), a sha256 of the previous
  `dag.json` compared with a stored one. R6 removed the `verify.sha` that check calls, so the second
  publish of any DAG raises.
- **B3** is blocking: R5's "blessing changed in the same change" is decided by the blessing's
  timestamp, which has a resolution of one second. `test_pipeline.py`'s own test of it fails in about
  half of its runs.
- **E1** is non-blocking: R1 says a run whose `B` is not on the remote's main "is treated as changed";
  `holds` only asks whether this clone has `B`.
- **Note 114 review 25 B1** (`lseek` with `SEEK_HOLE` answers allocation) is still open, and note 115
  makes it reachable on a committed file. It is listed below; it is note 114's to close.

## Blocking findings

**B1. A file outside the repository is held by size and mtime, which the writer controls.**

- **What the note says.** §2 Q1: "a file outside the repository … is identified by its stat (size
  and mtime), which the container image fixes and which any reinstall or edit moves." R2: "A file
  outside the repository is unchanged while its size and mtime are." §5 states H1 to H3, and none
  covers this.
- **What is true.** The mtime is set by the writer:
  - `os.utime`, `touch -d`, `cp -p`, `tar -x`, `rsync -a`, and an installer that extracts an archive
    keeping its members' times all put an old mtime on new bytes;
  - a file rewritten at the same size keeps the size.

  Unlike the repository's uncommitted files, which R2 holds by `[mtime, ctime, size, inode]`, nothing
  here cannot be set back. These files are the standard library, the interpreter, system libraries
  and any data a unit reads outside the checkout. The edit guard and rule 13 do not reach them, so
  §2 Q2's argument (the writers are bound) does not apply.
- **Probe** (`test_new_outside_file_rewritten_with_its_mtime_set_back`, fails at `4089ae4d`). A unit
  returns the content of a file in a temporary folder outside the repository, which is `a`. The file
  is rewritten as `b` and its old mtime is put back. The unit is kept with `a`.
- **What would fix it.** Either key on something the writer cannot set back, or name the case as a
  hypothesis with its evidence.
  - Adding the ctime and inode to the key cannot be faked, but changes with a new container.
  - The hypothesis would be: no writer outside the repository puts back an earlier mtime at the same
    size. Its evidence would be that the image's files are written once at build, and that the
    pipeline's own installs (`env-setup.sh`) write new times.

  Then §2's sentence and R2 are true as stated.

**B2. §1 misses `dag.py`'s digest, and R6 broke it.**

- **What the note says.** §1: "Every check in the repository whose verdict is that bytes equal stored
  bytes or a stored digest of them, found by reading `procedure/`". The decision lists "a file's or an
  output's content hash stored and compared later".
- **What the code does.** `procedure/dag.py`'s C12 (note 67) refuses a publish that drops an id
  unless `procedure/fresh-start.json` declares `"abandons": "<sha256 of the previous dag.json>"`. It
  computes that digest as `V.sha(out)` when `dag.json` exists, or reads the ledger's recorded output
  hash when it does not, and compares it with the declared one (`publish_check`). That is a stored
  digest of a file's bytes compared later, and §1 does not list it.
- **Why it matters now.** R5/R6 removed `verify.sha`, and R4 made the ledger record outputs as a list
  of names. So once a DAG is published, the next publish raises: `AttributeError` on `V.sha`, or on
  `.get` of a list when `dag.json` is gone. It does not refuse or pass as C12 says.
  Probe `Inventory.test_new_dag_publish_digest` (fails at `4089ae4d`): `dag.py` calls `V.sha(`, and
  `verify` has no `sha`. No subject has published a DAG yet, so nothing has hit it.
- **What would fix it.** Add C12 to §1 and replace it by R5's binding: the declaration names the
  commit whose `dag.json` it abandons, and git reports that commit's `dag.json` equal to the one being
  replaced. Change `dag.py` with its blessing and decision (rule 13), with a test that publishes twice.

**B3. Whether a blessing changed is decided by a one-second timestamp.**

- **What the note says.** R5: "A kernel file changed since `BASE` … needs its blessing changed in the
  same change, with its decision; the blessing holds no digest."
- **What the code does.**
  - `check_kernel` refuses a moved kernel file whose `kernel.json` entry equals `BASE`'s
    (`head_k.get(f) == b`).
  - With the digest gone, `bless` writes `{"because", "class", "blessed": now()}`, and `now()` is to
    the second.
  - So a bless that gives `BASE`'s reason, which note 87 R3 allows, writes an entry equal to `BASE`'s
    whenever it falls in the same second as the bless `BASE` holds, and the change reads as unblessed.
- **Evidence.** `test_kernel_edit_needs_a_new_decision` commits and re-blesses within one second
  when it runs fast. Run alone ten times at `4089ae4d`, it failed 6 times; the check script's run
  failed 5 of 10. The failures are the runs under one second, and every run of 1.05 s or more passed.
  It failed in my full run of `test_pipeline.py`, so the push gate passes or refuses a push by chance.
  In use, a real re-bless comes minutes after `BASE`'s, so the rule works by the clock, not by what
  it is meant to decide.
- **What would fix it.** Record in the blessing what makes it of this change: the commit it was made
  at (HEAD when blessed). That always differs from the one in `BASE`'s entry, which was made before
  `BASE`. Or compare whether `git` reports the entry's line changed since `BASE` rather than its value.
  Either way, the test then does not depend on its speed.

## Non-blocking finding

**E1. R1's "treated as changed" is not what `holds` does.** R1: "A run whose `B` is not on the
remote's main when it is checked (rebased away) is treated as changed." `holds` refuses only when this
clone lacks `B` (`has_commit`); `pipeline.py run` warns when HEAD is not on `origin/main`. Comparing `B`
with the working tree is sound whatever `B`'s ancestry, so the code is fine and R1 overstates it. Say
"is not held in a clone that lacks it".

## Note 114's open finding

| Finding | Status at `4089ae4d` |
|---|---|
| Note 114 review 25 B1 (`lseek` `SEEK_HOLE`/`SEEK_DATA` answer allocation, not content) | Open. Probe `test_note114_r25_b1_hole_in_a_committed_file`: with the file committed, writing the same bytes back out leaves git reporting no change, and the unit is kept with the old hole offset. My review 25 probe passes now only because its file is uncommitted and so held by stat. |

## Live instances

- **B1:** none known. The image's library files are not rewritten during a session.
- **B3:** none in use: real re-blessings come minutes after `BASE`'s. The flaky test is in the push gate.
- **B2:** latent. No subject has a `dag.json` or a ledger record of the `dag` stage, so the first
  publish passes and the second would raise.
