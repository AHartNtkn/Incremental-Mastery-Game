# Theory review 3 of note 114: keeping a unit's result while what it used is unchanged (round 2, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 3: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 4). I did not look for it before recording
  this. Round 1's reviews (1, mine; 2, reader B) and pipeline review 28 were read in full, as round 2
  answers them.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `73af03be` (the
  round 2 commit, whole note) and its index row, with what it says implements it at that commit:
  `procedure/resume.py`, grade 4's `pipeline.json` (traces declared as outputs) and `tools/rank.py`,
  `procedure/tests/test_pipeline.py`, and the decision 2026-12-01 "Note 114 round 2: traces beside the
  record, and the reads round 1 found".
- **Checked against:** reviews 1 and 2 and pipeline review 28 (each finding's closure, §7);
  note 93 §6; CLAUDE.md rules 2 and 12; `docs/workflow-correction.md` W9.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-3-check.py`](114-unit-reuse-by-trace-review-3-check.py) (same
  directory; it reads the trace at `resume.trace_path`, where round 2 keeps it). It reruns review 1's
  probes against the new `resume.py` and adds one new probe. `test_pipeline.py`: 42 pass. Review 2's
  check script: B1 and B2 now recompute. It stops at B3 because its precondition expects a spawn unit
  to be kept once, and round 2 never keeps one. That is the fix, and B4a and B4b are covered by the new
  tests and by `_spec` and `trace` as read.

## Question

Does round 2 close every blocking and editorial finding of round 1? Is Theorem 1, with H1–H3, true
of the trace R2 records, and does §2's separation now hold?

## Verdict

**Not accepted.** One blocking finding and three editorial items.

- **Round 1 is closed.** Every row of §7's table holds, checked against the code. Review 1 B1 (a
  never-started function's docstring and kind), B2 (the record's bytes unchanged when only its trace
  changes) and B3 (extension modules by content) are closed, and the check file's first three probes
  pass. Review 2 B1 to B6 and pipeline review 28 F1 to F3 are closed by the changes §7 names. The
  editorial items of reviews 1 and 2 are applied, and §1's figures were confirmed against the
  pipeline file and `prove.PROOFS`.
- **B1** is blocking: a data file read through the import system's loader (`pkgutil.get_data`,
  `loader.get_data`) is still excluded as an import read. The new probe keeps a stale record.
- **E1 to E3** are editorial.

## Blocking finding

**B1. A data file read through the loader's `get_data` is dropped as "the import system's own read".**

- **What the note says.** §3, *files*: "each file opened for reading, including during a module's
  import … The import system's own reads of sources are covered by *code* and *imports*." §4: opens
  are reported with "the import system's own reads excluded". H2 assumes every outside read is made
  "through Python's watched calls", and §5 lists no exception for this one.
- **What the implementation does.** `Watch.from_import` excludes an open whose immediate caller's file
  is `<frozen importlib…>`. `pkgutil.get_data(package, resource)` (and a direct
  `__loader__.get_data(path)`, and `importlib.resources` for a loader without `files()` support) calls
  `SourceFileLoader.get_data`, which is defined in `<frozen importlib._bootstrap_external>` and opens
  the file with `io.open_code`. That open is excluded. But the file it reads is a package data file,
  not a source the import system resolved, so neither *code* nor *imports* covers it.
- **Probe** (`test_new_data_read_through_the_import_loader`, fails at `73af03be`): `lib` reads
  `pkgutil.get_data('lib', 'table.json')` in the unit's body. The trace's `files` holds no
  `table.json`. After the file changes, the unit is kept with the old table.
- **What would fix it.** Exclude only reads of the files the import system loads as modules (the
  origin and cached file of a resolved spec, already covered by *code* and *imports*), and record every
  other `get_data` open. Or record every open, which is sound and costs only duplicate entries for
  sources. Alternatively, make a `get_data` caller untraced. Whichever is chosen, §3 and §4 must state it.
- **Scope.** No grade 4 tool or production calls `get_data` (searched). R2 governs every unit-by-unit
  stage tool.

## Editorial items

- **E1.** §2, "Soundness first": "S keeps no stale unit that T′ recomputes unless the cause is one of
  §5's reads." That says T′ is never sounder than S, which the sentence before it denies (an
  undeclared file). The claim the conclusion needs is the converse: T′ keeps no stale unit that S
  recomputes, unless the cause is one of §5's items.
- **E2.** §2: "Their residuals are §5's, each one a read outside the model." §5 also holds two items
  that are not reads: "The helper itself" (`resume.py`'s watching code, which S hashes as a declared
  input and T′ does not) and stage-level staleness. Either say "each one outside the model or the
  trace", or list the helper as T′'s one residual that S does not have.
- **E3.** §3 keeps an extension module "by its file's content, since an extension module runs no
  Python code". The shared libraries such a module links are loaded by the dynamic linker, with no
  audit event and no hash. A rebuilt library under an unchanged `.so` changes the code that runs. This
  belongs in §5 under H2.

## Earlier rounds' findings

| Finding | Status at `73af03be` |
|---|---|
| Review 1 B1 (never-started function's docstring and kind) | Closed (probes r1_b1a and r1_b1b pass; skeleton keeps kind and docstring, full bodies under code-object tokens). |
| Review 1 B2 (trace inside the record) | Closed (trace at `trace_path`, record hash in it; probe r1_b2: same result keeps the record's bytes). |
| Review 1 B3 (extension modules by path) | Closed (resolved imports outside the standard library hashed by content); E3 above remains. |
| Review 1 E1 to E4 | Applied (scan wording; module start no longer marks a def; §2's exception for untraced units; decision recount in the round 2 entry). |
| Review 2 B1 to B6, E1 to E5 | Closed or applied (review 2's script, tests, code as read). |
| Pipeline review 28 F1 to F3 | Closed (same changes as review 2 B1 to B3). |

## Live instances

None. No grade 4 tool reads data through `get_data`, and no trace is stored yet (`traces/` does not
exist at `73af03be`).
