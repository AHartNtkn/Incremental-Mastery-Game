# 115. Deciding staleness and reuse without byte-for-byte checks

> **Withdrawn 2026-12-01** by decision "Process has to earn its place" (docs/decisions.md). The process this note designs or tunes is removed; kept as history only. Do not apply it or continue its rounds.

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
  - a file outside the repository is identified by who installed it, not
    by its stat: installed files carry clamped times (a wheel's 1980, a
    build's fixed date; theory review 2, F1), so an upgrade that keeps a
    file's size keeps its stat too. A file a distribution owns is held by
    that distribution's name and version (the installer's own record); a
    file of the interpreter's installation (its executable, libpython, the
    standard library) by the interpreter's build (`sys.version`); any other
    file by its full stat (size, mtime, ctime, inode), which holds only in
    the same container, so a new container recomputes it;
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
  writers are the project's own sessions, bound by rule 13 (tools are the
  only write path). The edit guard refuses a hand edit where it is made
  only for the editor tools in a session started in the repository; a
  shell write, or a session started elsewhere, gets past it (theory
  review 2, F3). The byte comparison caught those afterwards, at the cost
  of hashing every output at every check and of the full rebuild (about
  five hours for grade 4). By W1 a failure that only a broken rule can
  produce is a residual, not a reason for a standing check: none of the
  writes it would catch has happened in ordinary use. These checks are
  removed, not replaced, and the residual is stated in §5. Determinism
  stays a hypothesis (note 114 H1), not something rebuilt to prove.

### 2a. Invalidation that asks for revalidation

The same test applies to every mechanism that marks a record invalid and
asks for it to be made again (Anthony's question, 2026-12-01 15:00: why
would the repository ever benefit from that?). Each one, with what it
prevents and what it cost:

| Mechanism | Prevents | Cost measured | Verdict |
|---|---|---|---|
| Stage staleness (R4) and unit reuse (R3) | building on outputs made from inputs that have since changed | none beyond the rerun the change needs | keep: it is caching, a rerun only when an input changed |
| A record missing or in an older format reads "not run" or "recorded before note 115", and the stage, the unit or the review must be made again | nothing: the outputs and reviewed files were what they were | 2026-12-01: about 40 minutes of reruns (Book I, grade 4, game, eleven certificates), every output identical; six review records re-recorded that nobody re-read; grade 4's certify would have cost hours | remove (R8): a record is read at the commit it was made at |
| Kernel blessings: a stamp per kernel file in `kernel.json`, renewed with `pipeline.py bless` after every change | nothing the commit itself does not show: the licence is the decision, and git holds the change | 67 re-stamps on 2026-12-01 with no file changed, a conflict on every concurrent kernel change, and a two-push transition each time the stamp's format changes | remove (R7): the commit that changes a kernel file licenses it |
| A review "no longer covers" a changed file until it is recorded again | that a change nobody has read is taken as read | a re-record that reads nothing | keep as information (R5): the review's commit and what changed since, for the next review to read; never a stamp to renew |
| Readings of an ask's draft, theory review rounds, the freeze of a sent ask | that a text is sent or settled on judgment of another text | a reading of the changed text | keep: judgment of a specific text |

## 3. Rules

- **R1 (anchor).** A run records the commit `B` it ran on (`git rev-parse
  HEAD`). A run whose `B` is absent from the clone where it is checked is
  treated as changed; a `B` present in the clone is sound to diff against
  whether or not it is on main (theory review 2, F4). A commit never
  pushed, or rebased away, is absent from a fresh clone, so long runs are
  made from a pushed commit; `pipeline.py run` warns when HEAD is not on
  `origin/main`.
- **R2 (changed).** A tracked file `f` is unchanged since `B` when git
  reports no change to `f` between `B` and the working tree. If git
  reports a change, `f` is still unchanged for a reader when its old and
  new forms are equal by what affects results: for code, the AST of each
  definition that ran and the module's skeleton (note 114 §3); for a
  `.json` file, the parsed value, with its types and key order (a reader
  iterates a dict in file order), layout dropped; otherwise it is changed.
  A repository file that differed from `B` when it was read is unchanged
  while its stat is. A file outside the repository is unchanged while
  its owner is (§2: its distribution's version, the interpreter's build,
  or else its full stat). A path git answers about from the index rather
  than the file (flagged assume-unchanged or skip-worktree) or through a
  clean filter counts as changed. A value read from `/proc/sys` or `/sys` is asked
  again (note 114 H4).
- **R3 (unit reuse, replaces note 114's C1 and C2).** A unit's trace
  holds `B`, the repository files it read (as code or as data), the
  files outside the repository it read (with their owner, R2), and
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
  change to them since; what changed since is information for the next
  review to read, not a state to clear by recording the same review again.
  A reading of an ask's draft records the draft's version, which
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
- **R7 (licence, replaces the blessings).** `procedure/kernel.json` lists
  the kernel files and stores nothing about them. A commit that changes a
  kernel file by what affects results (R2), or changes the list itself,
  licenses the change: it adds a `decisions.md` entry whose **Licenses:**
  line names the file, or its message carries `Licensed-by: <heading>`
  citing an entry that already named the file before the change (note 87
  R3; for a subject file, also a governing file, a review or a theory
  note). The commit-msg hook checks it on what is staged, with HEAD's
  verifier; the push gate checks it over the pushed commits' messages,
  with the remote's. Nothing is stamped, so nothing is renewed.
- **R8 (no record format voids a record).** A ledger entry or a review
  recorded before this note, which holds digests and no commit, is read at
  the commit HEAD's history held at its recorded time (`git rev-list
  --before`), with every file it names read at that commit. A stage, a
  review or a downstream tool acts on a record only when R2 finds a real
  change; a missing commit is the only case that counts as changed.
- **R9 (none added).** No new check compares bytes or a digest of bytes.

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
  is git's design, not something the pipeline checks. Git answers about
  the index instead of the file for a path flagged assume-unchanged or
  skip-worktree, and compares a filtered path's cleaned form: R2 counts
  such paths as changed (`verify.differs`). An end-of-line conversion set
  by `core.autocrlf` or `.gitattributes` would also compare a converted
  form; the repository sets none, and a reader of such a file is H1's
  defect.
- **Allocation (note 114 review 25 B1; theory review 1 of this note).**
  `lseek` with `SEEK_HOLE` or `SEEK_DATA` answers a file's allocation,
  which neither git's record nor the file's form holds, so rewriting the
  same bytes changes the answer while R2 finds no change. A unit that asks
  it is not traced (`resume.py`), so it recomputes every run; a mapping
  ioctl (`FS_IOC_FIEMAP`) was already untraced.
- **H5.** An installed file edited in place without a new version of its
  distribution is held (R2). No installer does that; a hand edit of an
  installed package is outside ordinary use (W1).
- **Shell writes (theory review 2, F3).** A derived file written by a
  shell command, or in a session started outside the repository, where
  the edit guard is not loaded, is refused by nothing and found by
  nothing: rule 13 forbids it, and the byte comparison that found it
  afterwards is gone (§2, Q2). Who catches it: the next run of its stage,
  which rewrites it, and a review that reads it.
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

- **R1, R2 (outside files, flags), R7, R8** (2026-12-01, after theory
  review 2 and pipeline review 43): `procedure/resume.py` (`outside` by
  owner), `procedure/verify.py` (`differs` counts flagged and filtered
  paths; `before`; `stage_state` and `uncovered` read older records at
  their commit; `license_findings` replaces `check_kernel`),
  `procedure/hooks/git_gate.py` (`licence` at commit-msg; the push gate
  passes the pushed messages), `procedure/pipeline.py` (`bless` and
  `classify` removed; `review-tool` no longer refuses an unblessed file),
  `procedure/kernel.json` (the stamps dropped), `procedure/hooks/protect.py`
  (`kernel.json` is edited by hand; its docstring states the shell-write
  residual), `procedure/decide.py`, and their tests. Theory review 1's
  B1 (a writer sets an outside file's mtime back) is closed by the same
  change: an owned file is held by its version, any other by a stat that
  includes the ctime, which no writer sets back. B3 (a blessing equal to
  `BASE`'s when made in the same second, the push gate's intermittent
  failure) goes with the blessings. `lseek` by allocation is untraced
  (§5).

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
