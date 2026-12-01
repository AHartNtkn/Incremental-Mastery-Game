# Correcting the workflow

Binding (`decisions.md`, 2026-11-26 "Workflow changes follow
docs/workflow-correction.md"). `CLAUDE.md` routes here anyone who changes
the workflow itself. That covers:

- a stage, tool, constructor or check;
- a gate, the guard or the verifier;
- a rule in `CLAUDE.md`;
- the research-ask construction;
- a procedure file.

The workflow will keep changing while it is built. This file says how to
change it so that each change makes the right work easier and the wrong
work harder, and is not just one more rule.

Each principle comes from a failure this project actually had. The
failures are recorded in [note 66](theory/66-tools-as-the-only-write-path-resolution.md) §1,
[`research-asks.md`](research-asks.md) ("How the construction meets the
history") and
[`reviews/research-question-quality.md`](reviews/research-question-quality.md).

## The principles

**W1. Measure the defect before changing anything.** Reproduce the problem
in the repository first. Rebuild, diff, count, and name the commit and the
file. Write the change against that measurement, not against a complaint.

*From:* rule 12 was written in answer to a complaint, without measuring how
work was being produced. The measurement afterwards (note 66 §1) showed:

- the constructions it asked for mostly already existed;
- its new tool was unused;
- a stale file it should have caught was on main.

This binds a review's findings as it binds a builder's changes ([note
87](theory/87-workflow-overregulation-audit-resolution.md) R1). A review
fails, and a change starts, only on a defect shown on the stored work, on
the work in flight, or on an input the tool's ordinary use produces. An
input the tool's own rules reach from a state ordinary use produces counts
as ordinary use, even before a worker reaches it: a reachable game state
computed with the tool's functions, or a parameter in the domain a
governing note quantifies over. A failure the reviewer can produce only
with an input ordinary use cannot produce (a hand-made file, a path no
command writes, a write no declared command makes) is written as a
residual (W9): it does not fail the review or open a change. If that input
later turns up in real work, it is measured, and W5 applies.

*From:* pipeline reviews 10, 12, 13 and 14: four decisions, three kernel
changes and an undo that would have deleted real work, all against writes
that never happened, while the commit gate already covered derived files
(note 87 §1).

**W2. A rule that lives only in prose is not done.** A workflow change is
done when one object does both of these at the point of action:

- it guides the worker to the right step (a tool, a `status` line, a
  generated skeleton);
- it refuses the wrong one (a construction that cannot represent it, a
  guard, a refused run).

A text-only rule, a checklist or a check alone does half the job. Say in
the commit which half is missing and why.

*From:* note 66 §2. Rail interlocking, jigs, poka-yoke, LCF and double
entry each use one object to guide and block. In this repo, prose A1–A9
and the order of work guided only. `check.py`, `check_ask.py` and the
gates blocked only.

**W3. A tool is not done until the current work goes through it.** Doing
that has four parts:

- declare the tool as a stage in the subject's `pipeline.json`;
- run it on the stored work, so the ledger records its provenance
  (adopting stored outputs by a byte-for-byte rebuild was removed by
  note 115 R6);
- put it in `pipeline.py status`, so the next worker sees it;
- name what it replaces and close the old path (the guard, a struck text).

A tool that nothing calls yet is reported as missing, not built.

*From:* `compile.ts` was built and tested, but no item came from it.
Book I's interfaces stayed hand-written.

**W4. One writer per derived file, and the record of what made it.** Every
derived file is owned by exactly one stage. Stale outputs must show
without anyone looking for them (`verify.py`, `status`); a hand edit is
refused where it is made (the edit guard), not found afterwards by
comparing bytes (note 115 R6). A new
derived file gets its stage in the same commit that introduces it.

*From:* `translation_types.json` was stale against the bank on main, and
nothing reported it.

**W5. Fix the step that let the failure through, not the symptom.** When
work comes out wrong, find the step of the tool or construction that let
the wrong result be made, and change that step. Never add a separate check
that catches the symptom afterwards.

A check is added only as one of note 56 §3's three kinds:

- reproduction;
- independent oracle;
- judgment.

The commit says which kind it is.

*From:* research-asks A9, and asks 48 and 49, which passed their own
checklists because the checklist tested the draft against the author's
reading.

**W6. Prefer refusal over warning, and construction over refusal.** In order
of preference:

1. a form that cannot express the wrong result (a typed builder, a
   generated row);
2. a refusal at the moment of the wrong act (the guard, a refused run);
3. a warning.

Shingo's control-type poka-yoke over the warning type. Use a warning only
for a state that is legitimately temporary, such as a stale stage while its
rerun is in progress, and say so.

*From:* note 66 §2. Rule 12's edit clause was a request with nothing
behind it.

**W7. Changing the kernel is its own recorded act.** A change to a file in
`procedure/kernel.json` needs:

- a `decisions.md` entry in the same commit, naming the rule the code
  implements and showing that the old code misread it, with the file on
  its **Licenses:** line, or a `Licensed-by:` line in the commit message
  citing an existing entry that already licenses the file (note 115 R7;
  nothing is stamped).

"To make it pass" is never the reason. The verifier from before the change
judges the change.

*From:* rule 12, and note 56 §6: nothing in a check constrains its own
editing. 14 of 59 commits after rule 12 changed a subject's productions,
and nothing recorded why.

> The one-builder-per-tool part of W8 and step 3 below are superseded by decision 2026-11-30 "Any thread may change a tool (note 92 C4)": any thread may change a tool, running its tests and telling its last builder if that thread is active. Builder and reviewer of a change stay different threads.

**W8. Builder and reviewer are different threads, and each tool has one
builder at a time.** [`procedure/owners.json`](../procedure/owners.json)
names, for each tool:

- the thread that may change it (the builder);
- the thread that reviews it independently (the reviewer).

A thread changes a tool's files only while it is that tool's builder. A
review runs the tool and checks it against its governing documents, not
against the builder's account (a byte-for-byte rebuild of the stored
outputs is no part of it: decision 2026-12-01 "No byte-for-byte checks").

A change that keeps behaviour needs no review round ([note
87](theory/87-workflow-overregulation-audit-resolution.md) R2). That means
a rename, a comment or wording change, or an inputs-only rerun of a stage
the ledger records that changes no value in its outputs (only text, such
as a `why`), with the tool's tests unchanged and passing. A rerun that
changes a value is a behaviour change. The
builder says so in the commit message. `status` keeps showing "files
changed since the pass", and the next review of a behaviour change covers
it and can challenge the claim. *From:* 7 tool review rounds of renames
and comments, none of which found anything.

*From:*

- CLAUDE.md rule 3 (passing your own checks is not done);
- ask 49's grading (an author certifying their own construction);
- reviewers who had to rebuild outputs by hand (review 24);
- two threads editing `check.py` and `compile.ts` for their own subjects.

**W9. State the residual plainly.** Every workflow change says what it
cannot enforce and who catches that instead. Examples: a shell write gets
past the editor guard, and verify catches it at commit; judgment stays with
the review. A change that claims to make a failure impossible when it only
makes it unlikely sets up the next silent failure.

*From:* note 66 §4.

**W10. Migrate the work in flight with the change.** In the same commit:

- the stored outputs are rerun;
- the threads whose work changes are told what changes for them, naming
  the governing documents;
- what is not migrated yet is listed with its owner.

A rule that existing work does not yet meet is a status line, not a rule.

*From:* rule 12 bound the interfaces "never written by hand" while every
Book I interface was hand-written, and nothing said so.

**W11. Grade every workflow change afterwards.** A day or a few uses later,
measure whether the work actually goes through the change (W1 again). Write
the grade in
[`reviews/workflow-changes.md`](reviews/workflow-changes.md). A change that
is not used, or that forced a workaround, is amended at the step that
caused it (W5).

*From:* the grading of research asks
(`reviews/research-question-quality.md`), which is what found the defects
in asks 45, 48 and 49.

## The procedure for a workflow change

Each step produces what the next one reads, so the change is built, not
argued.

1. **Defect.** Write the measurement (W1): what was produced, how, what was
   wrong, and which commit or file shows it.
2. **Governing text.** Name the rule the change implements and where it
   lives: a decision, a note or §7. If none exists, settle it first ("How to
   settle an open question" in `CLAUDE.md`).
3. **Owner.** Take the tool in `procedure/owners.json`, or ask the
   coordinator for it. Do not change a tool another thread builds (W8).
4. **Mechanism.** Choose by W6. Write down what guides and what blocks
   (W2), and the residual (W9).
5. **Build and wire.** Declare the stage, close the old path, and license
   the kernel files with the decision added in this commit (W3, W4, W7).
6. **Migrate.** Rerun the stored work, tell the affected threads,
   and list what is not migrated (W10).
7. **Review.** The reviewer named in `owners.json` checks the change from a
   clean export against the governing text (W8).
8. **Grade later.** Add a row to `reviews/workflow-changes.md` (W11).
