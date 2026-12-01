# Theory review 5 of note 114: keeping a unit's result while what it used is unchanged (round 3, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 5: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 6). I did not look for it before recording
  this. Round 2's reviews (3, mine; 4, reader B) and pipeline review 29 were read in full, since
  round 3 answers them.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `4d2e7d52` (the
  round 3 commit, whole note, with the diff from `73af03be`) and its index row, and what it says
  implements it: `procedure/resume.py`, `procedure/verify.py` (`reproduce`) and
  `procedure/tests/test_pipeline.py`.
- **Checked against:** reviews 3 and 4 and pipeline review 29 (each finding's closure, §8); CLAUDE.md
  rules 2 and 12; `docs/workflow-correction.md` W9.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-5-check.py`](114-unit-reuse-by-trace-review-5-check.py) (same
  directory). It reruns review 1's and review 3's probes against `4d2e7d52` and adds one new probe.
  `test_pipeline.py`: 44 pass.

## Question

Does round 3 close round 2's findings? With H1–H4, is Theorem 1's base case ("The two interpreters
start equal") established for what the trace records?

## Verdict

**Not accepted.** One blocking finding.

- **Round 2 is closed.**
  - Review 3 B1, which is review 4 F2: probe `test_r2_b1` now traces `table.json` and recomputes.
    Import-system reads are sorted at the end, and only module origins, code that ran and `.pyc` are
    dropped.
  - Review 4 F1: `startup()` puts the `PYTHON*`, `LANG`, `LANGUAGE` and `LC_*` variables and the
    executable in the trace, and `holds` compares them.
  - Review 3 E1, which is review 4 F3: §2 now states "T′ keeps no stale unit that S recomputes", and
    the two items that escape T′ but not S are named.
  - Pipeline review 29 F4: `reproduce` leaves `<base>/traces/` out of the comparison, and ancestors
    of the checkout are no longer recorded as stats.
  - Editorial: review 3 E2 and E3 and review 4 E1 are applied (§5 "outside the model or the
    trace"; the linked libraries under H4; the full list of untraced cases, with refusals no
    difference).
  - Review 1's probes still pass.
- **B1** is blocking: the base case still leaves out start-up state read from files. Code that
  `site` runs before the watch starts is neither in the trace nor in H4. The new probe keeps a stale
  record.

## Blocking finding

**B1. Files the interpreter reads and runs at start-up, before any watched step, are neither
traced nor excluded by a hypothesis.**

- **What the note says.** Proof: "Their start-up environment is equal, and with H4 it fixes the
  interpreter's configuration: flags, default encodings, hash seed and warnings." H4 covers only
  "the system's locale data and the shared libraries an extension module links". §5's start-up item
  says the same.
- **What else start-up depends on.** Before `_unit_main` starts the watch, `site` runs at start-up
  in every unit interpreter. It reads the `.pth` files in each site directory and executes their
  `import` lines. It runs `sitecustomize.py` and, in the user site directory (`~/.local/…`, located
  through `HOME`), `usercustomize.py`. These can change any state a later step reads: `sys.path`
  (and so where an import resolves), patched modules, `builtins`. None of these files is opened
  under the watch. The user site directory depends on `HOME`, which `startup()` does not hash. And
  `holds` re-resolves imports along each import's *recorded* search path, so a `sys.path` that
  changes at start-up is not seen either.
- **Probe** (`test_new_startup_file_run_by_site`, fails at `4d2e7d52`). `HOME` is fixed to a scratch
  directory whose user site holds `usercustomize.py`, which sets `builtins.MAGIC = 1`. The unit
  returns `MAGIC`. After the file is changed to set `2`, with no change to the environment, the unit
  is kept with `1`.
- **This container.** `/usr/local/lib/python3.13/site-packages` holds `apt-dist-packages.pth` and
  `zz-distutils-precedence.pth`, which extend `sys.path` and install an import hook at start-up.
  Neither is hashed.
- **What would fix it.** Either record start-up's own inputs: `sys.path` as start-up left it (compared
  in `holds` with what start-up gives now), the `.pth`, `sitecustomize.py` and `usercustomize.py`
  files in the site directories by content, and `HOME` if the user site is enabled. Or start the unit
  interpreter with `-S` (and `-s`) and import `site` under the watch. Or name the gap as a hypothesis
  and put it in §5. Note that the last option leaves T′'s soundness claim against S resting on files
  neither rule hashes.

## Earlier rounds' findings

| Finding | Status at `4d2e7d52` |
|---|---|
| Review 3 B1 = review 4 F2 (`get_data` reads) | Closed (probe `test_r2_b1` recomputes). |
| Review 4 F1 (start-up environment) | Closed for the environment and the executable; B1 above is the start-up files. |
| Review 3 E1 = review 4 F3 (§2 backwards) | Closed. |
| Review 3 E2, E3; review 4 E1 | Applied. |
| Pipeline review 29 F4 (traces in `verify --full`) | Closed (traces left out of `reproduce`; ancestors of the checkout not recorded). |
| Reviews 1 and 2, pipeline review 28 | Still closed (review 1's probes pass; tests 44 pass). |

## Live instances

None. No trace is stored yet (`content/grade4/procedure/traces/` is absent on main at `63b56f5b`),
so no unit has been kept under R2.
