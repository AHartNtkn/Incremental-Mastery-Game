# 87. Which workflow rules cost more than they protect

> **Superseded** by [decisions.md, "2026-11-30. Theory holds mathematics; workflow rules live in docs/workflow.md"](../decisions.md#2026-11-30-theory-holds-mathematics-workflow-rules-live-in-docsworkflowmd) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** research (Claude, 2026-11-26); R1 and R2 applied (docs/workflow-correction.md W1 and W8, decision 2026-11-26 "Review findings are measured defects, and behaviour-preserving changes need no review round"); R3 and R4 decided (decision 2026-11-26 "A blessing may cite the existing decision whose text the change implements") and landed by the pipeline tool's builder (c4229ea2); R5 and R6 decided (decision 2026-11-26 "The look's image checks warn, and the status block leaves CLAUDE.md") and landed by that builder (f4c62545); review 1 failed on wording (F1, F2, C1, C2, applied), awaiting review 2. Governs: the workflow's own rules: kernel scope, blessing licences, tool re-reviews, and what a review finding must show (docs/workflow-correction.md W1, W5, W7, W8; CLAUDE.md rules 12-14).

2026-11-26. Claude's research. Procedure only. Opened from Anthony's
remark of 22:50 UTC, "Identifying overregulation and reducing it may be
wise", read as a question about the project's own process.

**The question.** Which rules, refusals, gates and review rounds of the
workflow cost more than they protect: duplicated, never triggered,
contradictory, or blocking right work? A rule is kept when the record
shows it caught a real error. It is cut or narrowed only when the record
shows its cost and no error it caught that something else would not also
have caught.

## 1. Measured on main, 2026-11-26 (at 1f1b6d5)

**Decisions.** `docs/decisions.md` has 165 entries in 2,800 lines, 132 of
them dated today. 65 entries carry a `**Licenses:**` line. They exist
because rule 13 needs a *new* entry, added in the same commit, for every
change to a procedure-class kernel file (`verify.py`, the
`kernel: ... needs a decisions.md entry added in this commit` refusal).
Those 65 entries are 101 KB of the file's 254 KB (40%). At least 19 of
them implement text that an earlier entry already decided, so the new
entry restates it. Examples:

- review fixes: "Tool reviews 1 answered", "Game constants ... (review 1
  fixes)", "dag.py refuses every containment cycle ... (review 1)",
  "Julia certificate stages pin OpenBLAS threads (review 2)",
  "Handed-on findings are items naming their stage (pipeline review 8)",
  "The look's screenshot is a new image file" (its own text: "Implements
  three clauses of ... that review 10 found unenforced"), and the three
  preview entries from pipeline reviews 12 to 14;
- carrying out an earlier decision: "The game constants review declares
  its question", "Grade 4's reviews state their questions", "Grade 4's
  productions declare their port sorts", "Book I: port sorts for every
  production", "check.py reproduces note 77's decision anchors", "Grade
  4's rendered items are reviewed by looking at them", and Book I "trace
  review 11/12/13 applied";
- a pinned value changed: "CI pins Julia 1.10.5", superseded within the
  hour by "CI pins Julia 1.10.14".

Every thread is told to read "the decisions in docs/decisions.md that
mention" its task (CLAUDE.md, "Find what governs your task"). The
restating entries are what make that reading long.

**Tool reviews.** There are 72 tool review files. 20 are passes of 12
lines or fewer. Of those, 7 reviewed a change that kept behaviour: a
rename (`coins` to `timber` to `inspiration`; game reviews 10, 11 and 12,
game-constants review 7) or doc comments or a `why` text only (game
reviews 8 and 13, game-constants review 9). Each says behaviour is
unchanged and the tests pass. Nothing requires those rounds.
`verify.py` `tool_review_state` only reports "files changed since the
pass"; it refuses nothing. The rounds came from treating that status line
as a demand.

**Review findings that no worker's input produced.** The pipeline tool's
reviews 10, 12, 13 and 14 were about the look form and the preview
command. Their defects were made by the reviewer planting inputs no
worker had produced:

- review 10: a 0-byte `empty.png`, the path `../../../../game/x.png`, and
  a committed screenshot under a new name, each accepted as a look;
- review 12: a write through `node_modules/..` from the preview's scratch
  copy.

Each finding became a decision, a kernel change and a further review.
The fix for review 12 undid changes in the real tree after a preview.
Review 13 then found that this undo would delete a review written during
a 20-minute render, or revert a builder's edit: the guard against a write
that had never happened would destroy real work. Review 14 passed its
replacement, which still refuses the preview and adds a rule that "a
preview does not run alongside edits to the same tree". The same pattern
then reached `pipeline.py run` ("A refused stage run lists stray
changes"). Meanwhile no subject declared a preview, so the command had
rendered nothing for anyone.

The backstop already existed. A preview that wrote a derived file in the
real tree would be caught by `verify.py` at commit (W4), through the git
hooks that refuse any commit the verifier rejects. Any other stray file
shows in `git status` before a commit.

**Theory notes about screens.** Notes 77 to 81 took 6, 6, 10, 3 and 2
review rounds (27 in all), with no screenshot (note 86 §1). These reviews
did catch real errors. For example, note 78 review 5 U2: rule 4 gave
every build a least ranking e of 0. Note 79 review 8 DD1: the scoring
rule dropped right acts and kept wrong ones. So the cost is not in the
reviewing. It is in deriving by formal rule what a rendered item shows at
once, which the second common-sense inspection showed in about 20
minutes on the 47 + 38 fixture. That is already being answered: by the
preview decision ("A family's items can be previewed without a pipeline
run"), by the look step, and by note 86, which is under review. This note
does not cut there.

**Anthony's sign-off.** No rule, refusal or gate in the repository asks
for Anthony's approval. `procedure/` and `.claude/` contain no such
check, and CLAUDE.md rule 2 forbids asking him. A refusal that asks for
his sign-off comes from the session's own permission layer, outside the
repository, so there is nothing here to cut.

## 2. What the record shows was worth its cost (kept)

- **Kernel blessing (W7, rule 13) as such.** It answers a measured
  failure: 14 of 59 commits after rule 12 changed a subject's productions
  with no recorded reason (W7). Every procedure change since then cites
  its rule.
- **verify.py and the git hooks.** They answer `translation_types.json`
  going stale on main with nothing reporting it (W4). Since then, stale
  and hand-edited stages show in `status` (for example ✱ sweep for Book
  I).
- **Independent tool reviews of behaviour changes.** Review 1 of the
  pipeline, ask-builder, dag-builder, item-compiler, procedure-p and
  game-constants each failed on real defects that the builder's tests
  passed.
- **Theory reviews.** They caught real derivation errors (§1).
- **A review answers its declared question.** Book I trace reviews 1 to
  14 failed 13 times on findings outside rule 2's question. Once bound to
  it, reviews 15 and 16 converged: one finding, then accepted.
- **The look step.** It found the 435-cell board, the rows with no
  columns, and decision lessons with one answer. Every articulated check
  had passed them.
- **The research-ask construction (A1–A9).** It answers asks 45, 48 and
  49, which passed their own checklists. It also stopped an ask
  correctly at A4: no ask was sent for the planner's leaf value, because
  the objective ties there.
- **One builder per tool.** It answers two threads editing `check.py` and
  `compile.ts` for their own subjects. It costs messages: the preview
  needed three builders. There has been no conflicting edit since.
- **Kernel scope over `interfaces/src/engine/`.** I checked whether the
  runtime helpers had been swept in with the gates. `guide.ts` and
  `annotate.ts` are imported by `gates.ts`, and G-checks read
  `guide.ts`, so they are gate inputs and correctly kernel. The only
  non-gate file is `interfaces/scripts/preview.ts`, with 2 commits. That
  cost is too small to justify a kernel change.

## 3. Rules

**R1. A review finding is a defect only when it is measured (W1).** A
review fails, and a fix starts, only on a defect shown in one of three
ways:

- on the stored work;
- on the work in flight;
- on an input that the tool's ordinary use produces.

A failure the reviewer can only produce by planting an input that ordinary
use cannot produce (a hand-made file, a path no command writes, a write no
declared command makes) is written as a residual line (W9). It does not
fail the review and does not open a change. If such an input later turns
up in real work, it is a measured defect, and W5 applies. An input the
tool's own rules reach from a state ordinary use produces counts as
ordinary use, even if no worker has reached it yet: a reachable game state
computed with the tool's functions, or a parameter in the domain a
governing note quantifies over (game review 15 finding 1, and theory
reviews such as note 78's U2, are of this kind and stay findings).

*From:* pipeline reviews 10, 12, 13 and 14 (§1). They produced four
decisions, three kernel changes and an undo that would have deleted real
work, all guarding against writes that never happened, while verify's
commit gate already covered derived files. W1 already asks for this
("Reproduce the problem in the repository first ... not against a
complaint"). R1 says that it binds a reviewer's findings as much as a
builder's changes.

**R2. A change that keeps behaviour needs no tool review round.** These
count as keeping behaviour:

- a rename;
- a comment or wording change;
- an inputs-only rerun of a stage whose outputs the ledger records that
  changes no value in the outputs (only text, such as a `why`). A rerun
  that changes a value, such as a new constant that moves every price,
  is a behaviour change and is reviewed.

To qualify, the tool's tests must be unchanged and pass. Such a change
leaves the status at "files changed since the pass", and the next
review of a behaviour change covers it. Whether a change keeps behaviour
is the builder's claim in the commit message, so the next reviewer can
challenge it.

*From:* the 7 rename and comment rounds (§1). None of them found
anything.

**R3. A blessing may cite the existing decision whose text the change
implements.** A procedure-class kernel change may be blessed by an
existing `decisions.md` entry when both of these hold:

- the entry already names the file on its **Licenses:** line;
- the change brings the file into line with that entry's text, as a
  review fix does, or as carrying out a clause the entry states.

The commit message states what the old code misread, which W7 asks for.
A new entry is needed only when the change alters the rule the file
implements. "To make it pass" stays refused: the cited entry must state
the behaviour the change produces, and the tool's reviewer checks that
against the diff.

*From:* §1. 65 licence entries (40% of decisions.md), of which at least
19 restate an earlier decision, and two pairs were superseded within an
hour. Subject-class kernel files may already cite a review or a theory
note (`verify.py` `resolves`). R3 extends to procedure files a smaller
version of what subject files already have.

**R4. A preview reports stray changes in the real tree and does not
refuse them.** The comparison around a preview stays, as a printed list.
The clause "a preview does not run alongside edits to the same tree" is
struck, along with the refusal. Commit-time verification (W4, the git
hooks) stays the gate for derived files.

*From:* §1. The refusal duplicates verify's gate for derived files. Its
only other effect is to refuse a preview, after a 20-minute render,
because the worker edited something meanwhile.

**R5. The look's image checks warn instead of refusing.** `look_errors`
checks three things about a review's screenshot:

- its image signature;
- that it sits under the review's folder;
- that it is not a blob already in HEAD.

These checks were review 10's planted inputs turned into kernel code
("The look's screenshot is a new image file"). Under R1, they guard only
against inputs ordinary use does not produce. They now print a warning
and do not refuse. The look itself stays a refusal: a screenshot, a
description, and the "Would I be proud of it?" answer, with a No unable
to pass. That is a measured protection (§2).

*From:* review 1 of this note, §3.

**R6. The generated status block leaves CLAUDE.md.**
`pipeline.py status --write-claude` writes the block to its own file,
`docs/status.md`. CLAUDE.md keeps one line linking to it. The edit
guard's protected region moves with the block.

*From:* review 1 of this note, §3. 84 of the last 400 first-parent
commits on main touch CLAUDE.md, 43 of them review or status commits.
Concurrent threads conflict on the block and resolve it by hand, and
three merges on main still carry a combined diff there. The block's one
protection, that a thread reads the current state on start, is kept by
the linked file and by `pipeline.py status`, which rule 13 already makes
the first command of every piece of subject work.

## 4. How it is applied (W10)

- R1 and R2 are prose amendments of W1 and W8 in
  `docs/workflow-correction.md`, with the decision above. They need no
  tool, because they remove demands rather than add refusals (W2 does
  not apply to a cut). Reviewers of every tool are told (W10).
- R3 and R4 change `procedure/verify.py` and `procedure/pipeline.py`,
  which the pipeline tool's builder owns (W8). They are handed to that
  builder. CLAUDE.md rule 13 points at R3. Until it lands, the verifier
  still asks for a new entry.

## 5. Residual (W9)

- R1 rests on the reviewer's judgment of what "ordinary use produces".
  The next reviewer can challenge a finding that was written off as a
  residual.
- R2 rests on the builder's claim that behaviour is kept. A false claim
  surfaces at the next behaviour review, which sees the whole diff since
  the last pass.
- R3 lets a misdescribed fix cite an old entry. The tool's reviewer
  compares the diff with the cited text, as W8 already requires.
- R3 reads the cited entry's **Licenses:** line from HEAD, so a
  blessing commit cannot widen an old entry's licence to cover a new file
  (pipeline builder, c4229ea2).
- `pipeline.py run` keeps its refusal on stray changes. A stage run
  writes the ledger, and the refusal keeps a stray write out of a stage's
  recorded provenance (rule 13). That is not a duplicate of the commit
  gate, so R4 covers only the preview.
- Nothing here measures refusals that never fired. The guard and the
  verifier log nothing when they pass. A count of how often each
  refusal fires would show the next candidates for cuts. Building that
  count is left to the pipeline builder's judgment.
