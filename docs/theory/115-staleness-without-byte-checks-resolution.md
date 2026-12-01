# 115. Deciding staleness and reuse without byte-for-byte checks

**Status:** research (Claude, 2026-12-01); in progress. Governs: procedure/resume.py (unit reuse), procedure/pipeline.py and procedure/verify.py (stage staleness, ledger, review and tool-review bindings, kernel blessings, reproduction), procedure/ask.py (frozen asks), procedure/hooks/git_gate.py; replaces note 114's file hashes. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Decision 2026-12-01 "No byte-for-byte checks"
removes every check whose verdict is that some bytes equal some stored
bytes or a stored digest of them. The pipeline uses such checks to decide
that a stage or a unit is stale, that a stored output is what its tool
made, that a review or a blessing still applies, and that an ask has not
changed since it was sent. For each of these, what decides the question
by what affects results, at a cost proportionate to it?

The decision stands on its merits, not on who raised it. A byte-identity
check answers a proxy question. What matters is whether something that
affects a result changed; byte identity reports a change for a comment, a
reformatted file, a fresh clone or a reinstalled library that changes no
result, so it buys recomputation and re-review for nothing (the five-hour
recheck of grade 4 was this). The one thing it adds over git's record is
protection against a hand edit of a derived file, which the edit guard
and rule 13 already refuse where the edit is made. So its cost is real
and its verdict decides nothing that matters, which makes it waste. The
same test applies to any check in the workflow: when one costs real
compute or review time and its verdict changes no decision, find it and
remove it, without waiting for someone to point it out.

## 1. The checks (W1)

Every check in the repository whose verdict is that bytes equal stored
bytes or a stored digest of them, found by reading `procedure/` (no
check in `interfaces/` or `game/` compares file bytes):

| # | Where | What it compares | What it is for |
|---|---|---|---|
| C1 | `resume.py` trace *files*, *read_dirs*, `startup.binary` | sha256 of every file a unit read (about 107 per grade 4 unit: the interpreter's binary, `libc`, the standard library, the repository's data) | a unit is reused while nothing it read changed (note 114) |
| C2 | `resume.py` trace *record*, `_FORMAT` | sha256 of the stored record; sha256 of `resume.py` | the trace belongs to this record; the trace was written by this helper |
| C3 | `pipeline.py run`, `verify.stage_state` | sha256 of each declared input and output in the ledger | a stage is stale when an input changed; "hand-edited" when an output differs from its last run |
| C4 | `PIPELINE_INPUTS_DIGEST` | sha256 of the input hashes | a unit kept only under the same declared inputs (note 93) |
| C5 | `verify.review_state`, `pipeline.py review` | sha256 of the reviewed outputs | a review covers the outputs as they are |
| C6 | `verify.tool_review_state`, `pipeline.py review-tool` | sha256 of the tool's files | a tool review covers the tool as it is |
| C7 | `kernel.json`, `verify.check_kernel`, `pipeline.py bless` | sha256 of each kernel file | a kernel file changes only with a blessing and a decision |
| C8 | `ask.py` (render hash, graded copy) | sha256 of the rendered ask | a sent ask is frozen |
| C9 | `git_gate.py` status hash | sha256 of the status rows | the status block is regenerated |
| C10 | `verify.py --full`, `pipeline.py adopt` (`reproduce`) | a clean rebuild of every stage, byte for byte against what is stored | the stored outputs are what the tools make |
| C11 | `test_pipeline.py` | a recomputed unit leaves its record's bytes; other byte-identity asserts | tests of C1 to C10 |
| C12 | `dag.py` (note 67 C12, `fresh-start.json`'s `abandons`) | sha256 of the previous `dag.json` against the digest the declaration states | a fresh start covers exactly the previous graph |

`certify.py`'s instance digest is a key that deduplicates instances, not a
check, and stays (decision "No byte-for-byte checks").

## 2. What each question needs

Every check above answers one of two questions.

- **Q1. Has something a result depends on changed since the result was
  made?** (C1, C3, C4, and C5, C6, C7, C8 in the form "has the reviewed,
  blessed or sent thing changed since?") A byte comparison answers a
  stronger question, whether any byte changed, at the cost of reading and
  hashing every file every time. The result depends on less than the
  bytes: on the code that ran, as its AST (note 114 already compares code
  so, and a comment changes nothing), and on the data as parsed. And
  whether a file changed at all is already recorded, free, by version
  control: git knows which tracked files a commit or the working tree
  changed since any earlier commit. So:
  - a tracked file is unchanged since commit B when git reports no change
    to it between B and the working tree (`git diff --name-only B --`);
  - only a file git reports changed is compared, and then by what affects
    results: code by the AST of what ran (old source from `git show B:path`),
    JSON by its parsed value; anything else is changed;
  - a file outside the repository (the interpreter, the standard library,
    system libraries) is identified by its stat (size and mtime), which
    the container image fixes and which any reinstall or edit moves. The
    Python version string identifies the interpreter;
  - a file under the repository that differs from the commit when it is
    read (edited, untracked or ignored) has no record in git of the form
    that was read. It is judged by its stat (mtime, ctime, size, inode),
    which a write moves and cannot set back, so the result holds for it
    only in the same checkout, until a run after a commit anchors it;
  - the answers a reader got that are not files (a listing, a kind, a
    link, an access answer, an environment value, a kernel tunable) are
    asked again and compared as answers, as note 114 already does.

  A fresh clone gives every file a new mtime and ctime, so a stat
  signature for tracked files would recompute everything in every new
  session, which is the five-hour recheck again; git's record survives
  the clone. Git decides "changed" by its own records (the index's stat
  cache, and its object store where that is not enough); the pipeline asks
  for git's answer and stores none of its own, so no check here computes
  or keeps a digest.
- **Q2. Is what is stored exactly what the tools would make?** (C2's
  record binding, C3's "hand-edited", C7, C9, C10, C11.) This guards
  against a hand edit or a tampered file. Within this repository the only
  writers are the project's own sessions, which rule 13 (tools are the
  only write path) and the edit guard already bind; checking afterwards,
  byte for byte, that they obeyed is the security theater the decision
  names, and the full rebuild is the waste it names (about five hours for
  grade 4). These checks are removed, not replaced. Determinism stays a
  hypothesis (note 114 H1), not something rebuilt to prove.

## 3. Rules

- **R1 (anchor).** A run records the commit `B` it ran on (`git rev-parse
  HEAD`). A run whose `B` is not on the remote's main when it is checked
  (rebased away) is treated as changed, so long runs are made from a
  pushed commit; `pipeline.py run` says so when HEAD is not on
  `origin/main`.
- **R2 (changed).** A tracked file `f` is unchanged since `B` when git
  reports no change to `f` between `B` and the working tree. If git
  reports a change, `f` is still unchanged for a reader when its old and
  new forms are equal by what affects results: for code, the AST of each
  definition that ran and the module's skeleton (note 114 §3); for a
  `.json` file, the parsed value, with its types and key order (a reader
  iterates a dict in file order), layout dropped; otherwise it is changed.
  A repository file that differed from `B` when it was read is unchanged
  while its stat is. A file outside the repository is unchanged while its
  size and mtime are. A value read from `/proc/sys` or `/sys` is asked
  again (note 114 H4).
- **R3 (unit reuse, replaces note 114's C1 and C2).** A unit's trace
  holds `B`, the repository files it read (as code or as data), the
  files outside the repository it read (with their size and mtime), and
  the answers it got (listings, kinds, links, access, writes, environment
  values, start-up state), as note 114 records them, with the values
  themselves (a unit that reads a variable whose name marks a secret is
  not traced, so no secret is written into a trace). It holds while R2
  finds every file unchanged and every answer equal, and while the record
  is there. The trace is bound to nothing else: no record hash, no helper
  hash; a trace written by another version of `resume.py` is not held
  when git reports `resume.py` changed since its `B` and its syntax tree
  differs, and a run whose `resume.py` changed after it loaded it writes
  no trace.
- **R4 (stage staleness, replaces C3 and C4).** The ledger records, for
  a stage, `B`, its matched inputs (each with its stat when it differed
  from `B`), the outputs it wrote, and the inputs whose stat moved while
  it ran. A stage is stale when the matched inputs differ from that list,
  one moved during the run, an output it wrote is gone, or R2 finds an
  input changed since `B`. Its outputs are compared with nothing; "hand
  edited" is no longer a state. Units receive `B` (`PIPELINE_BASE`) in
  place of the digest. The commit gate refuses a commit that touches the
  inputs of a gate stage that has not passed on them; a gate stale only
  for reasons the commit does not touch (a fresh clone of a run on
  uncommitted inputs) is a warning. In the commit and push gates the
  tree verified is an export, so an input read before it was committed is
  judged by its stat in the checkout, and git must report the checkout's
  file equal to the staged one (or the pushed commit's).
- **R5 (bindings, replaces C5, C6, C7, C8).** A review or a tool review
  records the commit it was made at and its files (each with its stat
  when it differed from that commit). It covers them while R2 finds no
  change to them since. A kernel file changed since `BASE` (HEAD, or the
  remote in the push gate) by what affects results needs its blessing
  changed in the same change, with its decision; the blessing holds no
  digest. A reading of an ask's draft records the draft's version, which
  every `set` moves, and each quoted paragraph as its source reads now
  (values, like an environment variable's); the text handed to the
  reader must name that version and hold those paragraphs. A sent ask
  is frozen by git's own account of which lines changed since the commit
  that added it: only the banner, and appended addenda. The verifier asks
  git, never a stored digest.
- **R6 (removed).** C9's code key becomes git's own name for the pushed
  tree with the unread prose left out (`git write-tree`), so no digest of
  ours is kept. C10's rebuild comparison (`verify.py --full`, `adopt`'s
  reproduction), the comparison of `docs/status.md` with a fresh render
  (the file is rewritten whenever a tool records something, and
  `pipeline.py status` prints the live state), a look's warning that an
  image's bytes are already committed, and C11's byte-identity tests are
  removed. A unit whose new record has the same parsed value as the stored
  one leaves the file untouched; that is a write policy, tested by the
  file's mtime, as is "a refused command writes nothing".
- **R7 (none added).** No new check compares bytes or a digest of bytes.

## 4. Order of work

R3 and R4 first (the five-hour recheck and note 114), then R5 and R6,
each by `docs/workflow-correction.md`, with its tests and a review round.
Note 114's §3 and §4 R2 are amended to R3 when it lands.

## 5. Hypotheses and residuals (W9)

- **H1.** A reader of a `.json` file is affected by its parsed value and
  key order, not by its layout. A tool that reads a `.json` file as text
  (a regular expression over it, its length) breaks this; none in the
  repository does, and a reader that does is a defect to fix in the
  reader.
- **H2.** A stage input that is a `.py` file is compared by its whole
  syntax tree, docstrings included: a stage is not stale for a comment. A
  tool that reads its own comments as data breaks this.
- **H3.** Git's answer is right: the index's stat cache is refreshed when
  a stat differs, and a racily clean entry is compared by content. This
  is git's design, not something the pipeline checks.
- A run on uncommitted repository files holds only in the checkout that
  made it (R2); a fresh clone recomputes those units and shows the stage
  stale. Long runs are made from a pushed commit (R1).
- Note 114 §5's residuals stand.

## 6. What landed

- **R3, R4** (2026-12-01): `procedure/resume.py` (`kept`, `holds`,
  `trace`, `compute`), `procedure/verify.py` (`differs`, `same_form`,
  `changed`, `stage_state`, the commit gate's rule), `procedure/pipeline.py`
  (`run` records `B`; `snapshot` by stat; `adopt` removed with the
  reproduction it relied on), `procedure/hooks/git_gate.py` (the checkout
  passed to the verifier), and their tests. Ledger records and unit
  traces written before this are not held: each stage reads "not run"
  until it runs again, and its units recompute once. A kept trace, or a
  current stage, that holds a file by its stat is anchored at the run's
  commit once git reports every file it names as that commit holds it,
  so it then holds in any clone of that commit.
- **R5, R6** (2026-12-01): `procedure/verify.py` (`binding`, `uncovered`,
  `review_state`, `tool_review_state`, `check_kernel`; `reproduce`,
  `--full` and the status comparison removed), `procedure/pipeline.py`
  (`review`, `review-tool`, `bless`, `look_errors`, `preview`),
  `procedure/ask.py` (`draft_state` in place of `draft_hash`),
  `procedure/check_ask.py` (`frozen_errors` by `git diff`),
  `procedure/hooks/git_gate.py` (`code_key`), and their tests. `bless`
  still writes each file's digest until the verifier that ignores it is
  HEAD's, since HEAD's verifier judges each commit; the next commit stops
  writing it and blesses every kernel file again without it. Review
  records written before this read "recorded before note 115" until they
  are recorded again.
- **C12** (2026-12-01; missed by the first sweep of §1, found when
  `dag.py` still called the verifier's removed `sha`): the fresh-start
  declaration names a commit that holds the previous `dag.json`, and it
  covers that graph while git reports no change since that commit by its
  parsed value (R2). A graph the ledger recorded but that is no longer
  stored is read from the run's commit instead of being reported lost.

## 7. What is not a byte check and stays

- `certify.py`'s instance digest: a key that deduplicates instances
  within a run, never compared with a stored one to decide anything.
- `check.py`'s reproduction of the split and anchors (note 56 §2): it
  compares parsed values a construction computes, not bytes.
- Git's own records (the index's stat cache, object ids, `git diff`):
  the pipeline asks git and keeps nothing of its own.
- Scripts kept as the record of past reviews (`docs/reviews/`) and
  measurements (`docs/theory/92-measurements/`) that compared bytes:
  they are evidence of what was measured then, not checks anyone runs.
