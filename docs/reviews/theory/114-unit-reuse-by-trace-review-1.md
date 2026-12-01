# Theory review 1 of note 114: keeping a unit's result while what it used is unchanged (round 1, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 1: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `a08fc93c` (the
  whole note, new text) and its index row; the implementation it states it is applied in:
  `procedure/resume.py`, `procedure/pipeline.py` (R1), grade 4 `tools/certify.py` and `tools/rank.py`,
  and `procedure/tests/test_pipeline.py`. Nothing in these changed between `a08fc93c` and `54db5a0f`.
- **Checked against:** note 93 (R1, R2, §6) and its banner; the decision 2026-12-01 "A unit is kept
  while everything its computation used is unchanged (note 114)"; grade 4's `pipeline.json` (the
  certify and rank stages' declared inputs); `docs/research-asks.md` A4 (evaluate every option);
  `docs/workflow-correction.md` W9; CLAUDE.md rules 2 and 12.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-1-check.py`](114-unit-reuse-by-trace-review-1-check.py) (same
  directory). Its probes run the real `resume.py` in the scratch repository of `test_pipeline.py`; at
  `a08fc93c` both fail, each keeping a unit whose record is stale. `count` reproduces §1's rows from git
  objects. `test_pipeline.py`: the 36 tests pass.

## Question

Is Theorem 1 true, and does R2 as implemented keep only units whose record would be unchanged? Among
sound rules, is the one taken the least recomputation, as §0's objective orders?

## Verdict

**Not accepted.**
- **B1** is blocking: Theorem 1 is false. A function the unit creates or inspects but never starts is
  recorded only by its skeleton (`def` header, body `pass`), yet its body decides observable behaviour.
  Two probes keep a stale record. No live instance: no stored output carries a trace yet (§6, migration).
- **B2** is blocking: the trace is stored inside the output, so a recomputed upstream unit whose record
  is unchanged still changes the bytes every downstream reader hashed. In grade 4 every rank unit reads
  every certificate, so a recompute of any one certificate recomputes all 40 rank records. That is the
  waste §1 measured (0 of 120). A sound option with strictly less recomputation is not evaluated, so
  "the options are separated" (§2) rests on an incomplete option set.
- **B3** is blocking: a C extension module outside the standard library is recorded only by the path
  its import resolved to, never by content, and its loading does not make the unit untraced. §3 and
  §4 say otherwise. No live instance: grade 4's tools import none.
- **E1 to E4** are editorial.

Verified: §1's rows 1 to 3 reproduce from git (certificates 2, 3 and 70 of 108 changed; rank records
0 and 0 of 40, the first rank run at `9c702926`). Row 4 (the DAG thread's run) is cited, not on main,
and not reproduced. The changes §3's Corollary and §6's tests name (comment, docstring of a function
that ran, main-loop print, unused body, another function's body, a module constant, an environment
variable, a shadowing import, a process start) behave as stated.

## Blocking findings

**B1. Theorem 1's induction assumes equal states, but the states differ in the code of functions
that never started.**

- **What the note says.** §3: the trace holds each module's skeleton, "with every module- or
  class-level function body replaced by `pass`", and the full AST only "of each … function whose code
  started executing". The proof: "Equal AST hashes give equal instructions … Code that never ran in the
  old run is never reached in the new one." §4: "Docstrings are hashed when any module that ran contains
  `__doc__`".
- **Why it fails.** A module's top-level code holds, as constants, the code objects of all its
  functions, compiled from their full bodies. Equal skeletons therefore do not give equal instructions:
  `MAKE_FUNCTION` builds a function from a different code object. Executing a body is one way that code
  object can matter, not the only one. Its docstring (`f.__doc__`, also copied by `functools.wraps` and
  `property`) and its kind (generator, coroutine, async generator: whether a call runs the body or
  returns an object without starting it) are read without the body ever starting, and with them its
  other code attributes. In Python 3.13, `sys.monitoring` reports no `PY_START` when a generator is
  created, only when it first runs.
- **Probes** (check file, both fail at `a08fc93c`):
  - `test_b1a`: the unit returns `lib.g.__doc__` and never calls `g`. The scan sets `docs: true`, but
    the skeleton drops the docstring with the body. After the docstring is edited, the unit is kept
    with the old text.
  - `test_b1b`: the unit returns `type(lib.g()).__name__` where `g` contains `yield`. `g` is called,
    but its body never starts, so only its skeleton is traced. After `yield 1` becomes `return 1`, the
    unit is kept with `"generator"` where the code now gives `"int"`.
- **What would fix it.** The skeleton must carry what a function's existence exposes without running
  it: its docstring when `docs` is set, and its code flags (generator, coroutine, async generator). The
  proof must then name the reads of a code object other than starting it, and show each one is traced.
  A route the trace does not cover (`__code__` attributes of a never-started function, today with `pos`
  set but only the header hashed) goes to §5 or makes the unit untraced.

**B2. A trace stored in the output defeats reuse downstream. The option that avoids this is not
evaluated.**

- **What the note says.** The objective (§0): "among sound rules, the least recomputation." §2:
  T "is never coarser than S … so T is taken. The options are separated." §1 measured 0 of 120 rank
  records changed across reruns.
- **What the implementation does.** `resume._unit_main` writes `{**rec, "unit_trace": tr}` into the
  output file. Grade 4's `rank_family` calls `r_t()` and `targets()`, which glob and read every
  certificate in `certificates/`, so each rank unit's trace holds one `read_dirs` digest of all their
  bytes. The certify trace changes whenever a certify unit recomputes because a function it ran
  changed, including when its certificate is unchanged. §3's Corollary names such a change: "even when
  it would not change the record". That rewrites the certificate's bytes, and the rank stage (which
  declares `certificates/*.json` as an input) then recomputes all 40 rank records. §6's own example, a
  change to one family's generator that "recomputed [that family] alone", recomputes every rank record
  downstream.
- **The unevaluated option.** T with the trace kept beside the record (a sidecar file, or a field the
  readers do not hash) keeps the downstream unit by Theorem 1 itself, because the bytes it read are
  unchanged. It is sound wherever T is, and it recomputes strictly less. §2 has to compare it, or show
  why it is not available. The choice of T is not settled until it does.

**B3. C extensions outside the standard library are neither hashed nor refused.**

- **What the note says.** §3, the trace: "any code outside the repository and the standard library by
  file content". §4: a record is written untraced when the unit "loaded a C library".
- **What the implementation does.** Code outside the repository is hashed only when `sys.monitoring`
  reports a Python code object from it (`trace`, branch `else: files[f] = None`). An extension module
  runs no Python code. Its import raises only the `import` audit event, with no `open` of the `.so`.
  Checked here by importing `_cffi_backend` from site-packages under an audit hook: the only event is
  `import`. `trace` records that import's resolved path (`resolve`), not its content. "Loaded a C
  library" is implemented only as the `ctypes.dlopen` event. A package upgraded in place therefore
  leaves the unit kept.
- **What would fix it.** Hash a resolved extension module's file by content, or make the unit untraced
  when one is imported. Either way, §3 and §4 must say which. No grade 4 tool imports a third-party
  module today, but R2 governs "every unit-by-unit stage tool".

## Editorial findings

- **E1.** §4 says docstrings are hashed when "any module that ran" contains a token. `trace` scans only
  the repository's modules (`srcs = … for f in code`). Read literally, the text would always hash them,
  because the standard library contains `__doc__` (`functools.py`). The text should say "any repository
  module that ran", and §5 should name standard-library readers (`dataclasses`, `inspect.getdoc` called
  from the standard library) as an unscanned route.
- **E2.** A module's own code object starts at line 1. `trace` maps each started line to the def whose
  span contains it, so a module whose first line is a def or its decorator records that def as "ran"
  whether or not it did. This is sound but coarser than the rule, and it hides B1 in a probe that has
  no line before the def. The module's start should map to the skeleton only.
- **E3.** "T … is never coarser than S on the files S hashes" (§2) is false for units R2 writes
  untraced (a process started, a socket, the whole environment read, a refusal). T recomputes those on
  every run, where S kept them while the digest held. The claim needs that exception.
- **E4.** The decision's **Why** says "of 432 certificates recomputed across four full certify runs on
  main, 75 changed", and then counts the DAG thread's run as a separate fifth run. In §1, 432 is four
  comparisons: three runs on main against their predecessors, and the DAG thread's run. The first run,
  `939ff2c6`, is the baseline. The decision should count as §1 does.

## Live instances

None. No stored certificate or rank record carries a trace yet (`grep unit_trace`: 0 files), so
nothing has been kept under R2. B1 and B3 become live from the first traced run onward, wherever a
unit reads a never-started function's docstring or kind or imports a third-party extension. B2 is live
on grade 4's next certify run that recomputes any family: it then recomputes all 40 rank records.
