# Theory review 3 of note 115: deciding staleness and reuse without byte-for-byte checks (round 2, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 3: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 4). I did not look for it before recording
  this. Theory review 2 (round 1's reader B) was read for the closure table, after my review 1 was
  recorded.
- **Reviewed:** [note 115](../../theory/115-staleness-without-byte-checks-resolution.md) at `5940d77d`
  (round 2: `c1d942c2`, `565dee73`, `5940d77d`; whole note, with the diff from `4089ae4d`), its index
  row, and the code §6 says landed:
  - `resume.outside` and `_owner`;
  - `verify.before`, `differs`, `stage_state`, `license_findings`;
  - `dag.py`'s C12;
  - `git_gate.py`'s licence.
- **Checked against:**
  - decisions 2026-12-01 "No byte-for-byte checks" and "Kernel changes are licensed by their commit,
    and no record is voided by its format (note 115 R7, R8)";
  - CLAUDE.md rules 13 and 16;
  - `docs/workflow-correction.md` (W1, W9);
  - my review 1.
- **Method.** Reading, and
  [`115-staleness-without-byte-checks-review-3-check.py`](115-staleness-without-byte-checks-review-3-check.py)
  (same directory).
  - It reruns review 1's two unit probes and adds two.
  - It prints a measurement of R8 over every ledger record made before note 115. That measurement
    reads each record's own stored input digests once, as evidence of what the run read; it is not
    a check the tools run.
  - `test_pipeline.py` and `test_dag.py`: 83 pass.

## Question

Are review 1's findings closed? Are R2's owner rule, R7 (licence by commit) and R8 (old records read
at a commit) sound, and true to what the note and the decision say of them?

## Verdict

**Not accepted.** Three blocking findings.

- **Review 1 is closed.**
  - B1: a file outside any distribution and outside the interpreter's folders is held by
    `[size, mtime, ctime, inode]`. Probe `test_r1_b1_…` recomputes. On this image, the system
    libraries' ctimes are the image's build times (libc 2026-11-05), so this does not recompute in
    every new container.
  - B2: C12 is in §1, and `dag.py` names a commit and asks git. Nothing in `dag.py` calls a missing
    `verify` function.
  - B3: blessings are gone.
  - E1: R1 now says what `holds` does.
  - Note 114 review 25 B1: `SEEK_HOLE` and `SEEK_DATA` are untraced. Probe `test_r1_note114_…` is
    untraced, then recomputed.
- **B1** is blocking: "the standard library" is decided by folder, so a module the image's build
  added to the library folder is held by `sys.version`. This image's `sitecustomize.py` is one, and
  every unit runs it.
- **B2** is blocking: R7 is checked only by hooks, which a clone without them does not run. Once an
  unlicensed kernel change is in history, nothing reports it. Before round 2 the stale blessing did,
  in every later `verify.py`, and §5 does not state the loss.
- **B3** is blocking: R8's premise, that a record's base is the commit HEAD's history held at its
  recorded time, is false for 10 of the 11 ledger records it applies to. It voids records whose
  inputs are exactly as their run read them, the reruns it was made to avoid, and it is unsound in
  principle.

## Blocking findings

**B1. "The standard library" is decided by folder.**

- **What the note says.**
  - §2: "a file of the interpreter's installation (its executable, libpython, the standard library)
    by the interpreter's build (`sys.version`)".
  - H5: "An installed file edited in place without a new version of its distribution is held … No
    installer does that".
- **What the code does.** `resume.outside` returns `["python", sys.version]` for any real path under
  the `stdlib` or `platstdlib` folder outside a `-packages` folder, whoever put it there.
  - This image's `/usr/local/lib/python3.13/sitecustomize.py` lies there. It begins "Added by the
    sandbox image's build; not part of python-build-standalone's Python". It chooses which `zlib`
    module loads and, under an environment flag, the heap's page size.
  - Every unit's interpreter runs it.
  - An image built with another `sitecustomize.py` and the same Python keeps every unit. That is
    exactly the image build that H5 says no installer does.
- **Probe** (`test_new_module_added_to_the_library_folder`, fails at `5940d77d`). A module is put in
  the library folder with `VALUE = 1`, and a unit imports it. The trace holds it as
  `['python', '3.13.18 …']`. After the module is changed to `VALUE = 2`, the unit is kept with 1.
- **What would fix it.** Hold a file by the interpreter's build only when the build's own record
  lists it. Otherwise give it the full stat, as for any other file. Python has no RECORD of its own
  install, but the build's file list can be taken once per interpreter from its install manifest,
  or as the files whose mtime is the build's clamped date. Name the image-added files the code
  finds, `sitecustomize.py` among them, in §5.

**B2. R7 is checked only by hooks, and nothing finds an unlicensed change afterwards.**

- **What the note says.** R7: "The commit-msg hook checks it on what is staged, with HEAD's verifier;
  the push gate checks it over the pushed commits' messages, with the remote's. Nothing is stamped,
  so nothing is renewed." §5 states the shell-write residual for derived files, but nothing for
  kernel files.
- **What is true.**
  - Both checks are client-side hooks. A clone runs them only after a procedure tool has set
    `core.hooksPath` (`verify.install_hooks`).
  - A session that edits a kernel file with the editor and commits and pushes before running any
    tool passes neither hook.
  - Before round 2, the change then left the file differing from its blessing, and every later
    `verify.py`, in any clone, reported it until it was blessed. With the stamps gone, `verify.py`
    compares the kernel with HEAD only, so once the change is in HEAD nothing reports it.
- **Probe** (`test_new_unlicensed_kernel_change_committed_without_hooks`, fails at `5940d77d`). In the
  scratch repository with `core.hooksPath` unset, `procedure/pipeline.py` gains `WEAKENED = True`
  and is committed. `verify.py` then exits 0 ("0 error(s)").
- **What would fix it.** Check licences over history, not only at the hook, since git already keeps
  history. For example, have `verify.py` read every commit since a recorded checked commit and apply
  `license_findings` to each with its own message: R7's rule, applied where any later run sees it,
  and still storing no stamp. Or state the loss in §5 as a residual with W1's argument and its
  measured frequency.

**B3. R8's base is not what the run read.**

- **What the note and the decision say.**
  - R8: "A ledger entry or a review recorded before this note … is read at the commit HEAD's history
    held at its recorded time (`git rev-list --before`), with every file it names read at that
    commit."
  - The decision: "A record's base is a fact about the past that git can answer … so a format
    change can't make it false."
- **What is true.** A run reads its checkout, not the last commit before it. Threads run a stage on
  uncommitted inputs, or on a commit pushed and rebased later, whose committer date then postdates
  the run. Measured over every pre-note-115 record in the ledgers (`r8_measure`):

  | Record | Inputs | Differ at R8's base from what the run read | Differ now | State |
  |---|---|---|---|---|
  | grade4/certify | 317 | 0 | 5 | stale |
  | grade4/rank | 415 | 108 | 5 | stale |
  | grade4/record | 452 | 148 | 2 | stale |
  | grade4/check-translate | 415 | 108 | **0** | stale |
  | grade4/interfaces | 316 | 4 | 11 | stale |
  | euclid-book1/sweep | 7 | 1 | **0** | stale |
  | euclid-book1/translate | 168 | 2 | **0** | stale |
  | game/constants | 7 | 1 | 1 | stale |
  | game/reference-path | 41 | 5 | 9 | stale |
  | game/coin-schedule | 21 | 2 | **0** | stale |
  | game/literals | 18 | 1 | **0** | stale |

- **What follows.**
  - The rule's purpose fails. Five records whose inputs are now exactly what their run read (bold)
    are stale under R8, which are the reruns §2a says R8 removes.
  - The rule is unsound in principle. Where the run read content X′ and R8's base holds X, a
    checkout that goes back to X (a revert of the change the run was made for) reads as current for
    outputs made from X′.
  - No record is wrongly current today, since all eleven are stale.
- **What would fix it.** R8 cannot recover what the run read from git, because the run's base was
  never recorded and only the digests say what it read. So either give up R8 and let the eleven
  records read "not run" once, which they now cost anyway as stale; or state R8's hypothesis (the
  run was made on a clean checkout of the last commit before its time) together with this
  measurement showing it fails for 10 of 11. In both cases, correct the decision's "can't make it
  false".

## Earlier rounds' findings

| Finding | Status at `5940d77d` |
|---|---|
| Review 1 B1 (outside file's mtime set back) | Closed for files no distribution owns (probe recomputes). B1 above is its remaining case. |
| Review 1 B2 (C12 missed; `dag.py` called `verify.sha`) | Closed (C12 by commit; no missing call). |
| Review 1 B3 (blessing by a one-second timestamp) | Closed (blessings removed). |
| Review 1 E1 (R1's wording) | Closed. |
| Note 114 review 25 B1 (`SEEK_HOLE`) | Closed (untraced; probe recomputes). |

## Live instances

- **B1:** every unit runs `sitecustomize.py`. No image change has happened within a session.
- **B2:** none known. Every kernel change on main so far went through hooks that checked blessings.
- **B3:** none wrongly current. All eleven old records are stale, and five of them for no change.
