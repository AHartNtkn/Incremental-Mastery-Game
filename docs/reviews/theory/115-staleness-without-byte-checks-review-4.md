# Theory review 4 of note 115: deciding staleness and reuse without byte-for-byte checks (round 2, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 4: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 3). I did not look for it before recording this.
- **Reviewed:** [note 115](../../theory/115-staleness-without-byte-checks-resolution.md) at `5940d77d`
  (rounds `565dee73` and `5940d77d`): §2's new bullet on outside files, §2a, R1, R2, R7, R8, H3, H5,
  the shell-write residual, and §6. Also the code those commits landed:
  - `resume.outside` and `_owner`;
  - `verify.differs` (index flags and filters), `before`, `uncovered`, `stage_state` and
    `license_findings`.
- **Governing:**
  - decisions 2026-12-01 "No byte-for-byte checks" and "Kernel changes are licensed by their commit,
    and no record is voided by its format (note 115 R7, R8)";
  - CLAUDE.md rule 16;
  - `docs/workflow-correction.md`.
- **Checked against:** my review 2 (round 1).
- **Method.**
  - [`115-staleness-without-byte-checks-review-4-check.py`](115-staleness-without-byte-checks-review-4-check.py)
    is review 2's script with three probes added (R2-1 to R2-3). It also gives S3's package a
    `RECORD`, in a folder named `site-packages`, so that `_owner` is exercised.
  - R2-2 appends a line to the image's `sitecustomize.py`, then restores the file's bytes and times.
    It writes nothing in the repo.
  - A one-off measurement read the 11 ledger records that hold no commit. For each input, it compared
    the digest the record holds with the file at `before(ran)`. This is evidence for this review, not
    a check anyone runs.
  - `procedure/tests/test_pipeline.py` and `test_git_gate.py` run: 83 pass.

## Question

Are review 2's F1 to F4 closed? Do R8 (a record made before note 115 is read at the commit HEAD's
history held at its recorded time) and the new owner rule for outside files hold what the run read?

## Verdict

**Fail.** Three blocking findings. Review 2's F1 to F4 are closed for the cases they named.

```
S1: the read file is edited under --skip-worktree                   KEPT -> COMPUTED  sound
S2: the read file is edited under --assume-unchanged                KEPT -> COMPUTED  sound
S3: an owned package is upgraded, same size, installer's time        KEPT -> COMPUTED  sound (owner's version)
controls: a data edit recomputes; a comment is kept                  sound
R2-1: nsb upgrades beside nsa in a shared namespace folder           KEPT -> KEPT      STALE  kept '1.0', fresh '1.2'
R2-2: the image's sitecustomize.py changes, sys.version stays        KEPT -> KEPT      STALE  kept None, fresh 1
R2-3: an old record whose run read an uncommitted input, reverted    changed() = []    judged current; the run read v1, the file is v0
```

- **F1 is closed for an owned file.** S3's package, which now has a `RECORD`, is held by its version,
  and the upgrade recomputes.
- **F2 is closed.** `differs` counts a path tagged lower-case or `S` by `git ls-files -v`, or one under
  a `filter` attribute, as changed.
- **F3 is closed.** §5 states the shell-write residual and who catches it, and `protect.py`'s
  docstring no longer says `verify.py` finds such a write.
- **F4 is closed.** R1 says what the code does.

## Blocking findings

**G1. R8's base is not what the run read. `before(ran)` is the last commit on HEAD's history
committed before the run's recorded time. A run made on inputs that were not committed yet, or
committed and then rebased by `push.py`'s pull (which gives the commit a new committer date), read
files that this commit does not hold.**

- **Measured on the repository's 11 records without a commit.** In 7 of them, inputs differ from the
  file at `before(ran)`: 279 inputs in all, for example 108 of grade 4's `check-translate` and 148
  of its `record`.
- **Why nothing is wrong today.** Every one of those inputs is also reported changed now, so the
  records read stale. That is the conservative direction.
- **Where it goes wrong.** Once such an input is restored to `before(ran)`'s version, for example by
  `git revert` of the commit that held what the run read, `changed` finds no change, and the stage
  reads current on outputs made from other inputs.
- **Probe R2-3** builds exactly this:
  - `x` is `v0` at commit C0;
  - the run reads `v1` before it is committed, and its recorded time follows C0;
  - `v1` is committed, then reverted.
  - `verify.changed(before(ran), {x})` is empty.
- **The same holds for reviews.** `uncovered` reads an old review at `before(recorded)`.
- **What closes it.** An old record may be read at `before(ran)` only for inputs that no commit after
  it touched. `git log --format= --name-only <before(ran)>..HEAD -- <inputs>` names the inputs whose
  read version is not known, and those count as changed. That is git's record, and no digest is
  compared. Today it costs nothing beyond what R8 already reruns, because all 279 inputs are stale
  anyway.

**G2. R2 holds a file of the interpreter's installation by `sys.version`, and H5 says "no installer"
edits an installed file in place without a new version. This container's own image does exactly
that. `/usr/local/lib/python3.13/sitecustomize.py` says of itself "Added by the sandbox image's build;
not part of python-build-standalone's Python". It is dated 2026-11-21, while the interpreter was built
on 2026-10-26 (`sys.version`). `_sysconfigdata__linux_x86_64-linux-gnu.py` was also rewritten on
2026-11-21. Every unit runs `sitecustomize` (`site` is run inside the unit), and `outside()` maps both
files to `["python", sys.version]`.**

- **Probe R2-2.** The unit returns a name that `sitecustomize` defines. When the file changes and
  `sys.version` does not, the unit is kept with the old answer. The probe restores the file
  afterwards.
- **What closes it.** A file in the interpreter's folders that the build did not install has no
  owner. Two ways to tell:
  - Hold by `sys.version` only what the interpreter's own install record lists. python-build-standalone
    ships none, so its build date bounds the files instead: a file whose ctime or mtime is after the
    build is not the build's.
  - Or hold every file in the interpreter's folders that carries no installer record by its full
    stat, as other unowned files are.

  Either way, H5's "no installer does that" has to go: the image's build is an installer, and it
  did.

**G3. `_owner` maps a top-level name to the first distribution whose `RECORD` lists it (`setdefault`
over `os.listdir(site)`). In a namespace folder shared by several distributions (`google`, `zope`,
`sphinxcontrib` and the like), each file is then held by whichever distribution the listing names
first, not by the one that installed it. On ext4 the listing is in hash order of the names, so
whether an upgrade is seen depends on the new version string.**

- **Probe R2-1.**
  - `nsa` and `nsb` both install into `ns/`.
  - The unit reads `ns/m_nsb.py`, which is recorded as owned by `nsa 1.0`.
  - `nsb` is upgraded to `1.2` (same size, the installer's time), a version after which `nsa` still
    lists first. The unit is kept with `1.0`.
  - With `1.1`, `nsb` lists first, so the owner changes and the unit recomputes. That only happens
    by luck of the hash.
- **Scope.** No shared top-level folder exists in this container's `dist-packages` today. The rule
  governs every unit-by-unit stage, though, and §2 states it for any installed file.
- **What closes it.** Map each file by its full path as `RECORD` lists it, not by its first
  component, and treat a path that two records list as unowned (full stat).

## Not checked here

- R7's licence check across a multi-commit push, where a later commit cites an entry an earlier
  pushed commit added. I read it as a usability question, not a soundness one, and did not probe it.
- A grade 4 run under R3 and R4.
