# Working in this repo

**Documentation.** Documentation should consist only of paragraphs whose exact wording the project lead was shown and explicitly accepted. Any change to a paragraph's wording needs the same acceptance.

**Published isn't proof.** A published number or method is used only when we can say why it applies to this game, never just because it was published.

**The project lead is a future Book I learner.** The project lead plans to learn Book I of Euclid through the game, so nothing brought to the project lead reveals its content: no theorems, constructions, proof ideas or problems. Reports about Book I carry only process, procedure and numbers, and the project lead doesn't review or playtest Book I content.

**Research.** Claude keeps looking for open questions whose answers would make some part of the game clearly right where it is now unclear. It aims for the most ambitious question that can still be fully answered. Each question is worked out in a numbered note in `docs/theory/`. A question Claude can't settle itself goes to the outside researchers. The notes hold mathematics and research only. Rules for how the work is done don't go in them.

**What research questions may contain.** A question sent to the outside researchers is about how we build the game and its content, such as how to set prices or how to find a subject's skills. It never asks about the subject matter itself, never asks for experiments or player data, and is worded so the answer is a rule we can apply ourselves.

**Researchers' answers.** Answers from the outside researchers are kept exactly as they arrived, in `docs/theory/archive/`. They are not documentation. When an answer settles something, what it settles is written as a paragraph for the project lead to accept, and that paragraph can cite the answer.

**Adding a step to the work.** A new check, review or required step is added only with these four things written beside it:

1. A failure that actually happened here.
2. Why the failure can't be prevented instead, either by fixing what caused it (often a badly written rule) or by a tool that produces the right result.
3. Why the step would have caught that failure, at a cost well below what the failure cost.
4. A test for removing it again, such as "removed if it catches no real problem in its first 20 uses."

## Philosophy: quality standards

**Right, not plausible.** The standard for any piece of work is whether it is correct, not whether it looks reasonable or follows a familiar convention. Where a question can be settled by reasoning or mathematics, it is settled that way. Values are worked out from what they must satisfy, never guessed and adjusted until something passes.

**Checks are not the goal.** Work is judged by its result. Passing its own checks doesn't make work done. It's done when it was made the way its procedure says, it agrees with these philosophy sections, and its actual output has been looked at. A check that passes on wrong work is a wrong check.

**Would you be proud of it?** This is the last step for everything. When you think something is done, before handing it over, look at the whole of it and ask whether any part of it is something you aren't proud of. If so, it isn't done.

## Philosophy: how decisions are made

**Goals come from the project lead. Designs are worked out.** The project lead says what the game is for. Everything within those goals is a question with a right answer, and it's ours to work out. We don't settle it by taste, by convention, or by asking the project lead to choose. Once something is worked out, we act on it without waiting for approval.

**Calculate, don't guess and check.** When a design has to meet several constraints, we find a way to calculate it from those constraints. Trying things until something passes is not a method.

**Numbers are derived.** Every constant follows from the constraints. Sometimes the constraints leave a number free. Then we work out what each possible value would trade off, and propose an extra goal that would settle it. The project lead chooses among goals, never among values.

**Ask about meaning, not about design.** When it's genuinely unclear what the project lead meant, we ask once and give our best reading, and we keep working on that reading in the meantime. What's right, given what he meant, is ours to settle.

**State the problem first.** When we can't settle a question, we write it as a precise mathematical problem whose answer would settle it. We solve it ourselves if we can. Anything we can't solve goes to outside researchers. We write it so that it can be understood with nothing else in hand.

**Only real decisions are attributed.** We record what the project lead actually decided, stated in our own words. A rule we adopt ourselves is stated as ours, with our own reason. Whoever makes it, a decision states the general rule that covers its case, not a fix for just the one failure that brought it up.

**One current answer.** Each decision has exactly one live version. When it changes, the new text replaces the old rather than sitting beside it. A standing question's answer can only be replaced, never just removed. When two of our documents disagree, we settle it by which one is right, not which is newer, and fix the wrong one right away.

**What exists isn't evidence.** Existing code and content don't show what the design is. They are checked against the design and fixed wherever the two differ.

## Philosophy: how the work is done

**Make the right thing easy and the wrong thing hard.** The best way to do that is usually a tool that produces the right result. A check that only rejects wrong work is a last resort.

**Fix causes, not symptoms.** When something goes wrong, we fix whatever allowed it, so it can't happen again. We don't just patch the one case.

**Process has to earn its place.** Every check, review or required step has a cost each time it's used. We add one only for a failure that has actually happened, and only if it would have caught that failure at a cost well below what the failure cost. Process that can't show this is removed.

**Build, don't type.** Anything a rule determines is produced by the code that implements the rule, never written by hand.

**Output comes first.** Process exists to produce work. Imperfect work that can be looked at and fixed is better than none. An automated run that takes much longer than fifteen minutes means the procedure is wrong.

**Documents say what's true now.** When something changes, the old text is rewritten or deleted, not kept alongside the new. The repository's history keeps the past.

**No backwards compatibility, for now.** Until the game is nearly final, nothing is kept working just for the sake of an older version. That covers old formats, old code paths, conversions, and anything else that exists only to support what came before. When something changes, the old version is simply dropped.

## How to settle an open question

1. Read every researched answer to the question and the notes they
   cite before deriving anything. A
   construction that exists is applied or replaced with a reason, never
   missed (note 13's exponential prices were, on 12-01).
   Then search the governing documents (`docs/decisions.md`, P §7,
   the theory index). Many "open" questions are already answered in a
   later section or a resolution note.
2. If the texts conflict, settle it from the results themselves, not by
   recency, and record it where the conflict lives (as P §7.17 did),
   editing the earlier text to point at the resolution.
3. If nothing settles it, research it: create a theory note with
   `python3 procedure/note.py new <slug> --title ... --section ... --governs ...`
   (it takes the next free number and writes the index row), stating the question and working it out
   from the existing results and literature. If a well-defined question
   can clear it up, it goes to the outside researchers ("Research" at the top of this file). Do not settle by your own design what a
   researcher can settle by a well-defined question; if it rests on
   several decisions, open a program index note (note 92 is the pattern).
4. When the result settles a rule, update the note's index row and carry the rule into
   P §7 (`procedure/P.md`), `procedure/`, or `docs/decisions.md` (by hand:
   date, who decided, what, why). Add a check only under the rule at the
   top.

## Order of work for a subject

From P §7.16. A run that skips or reorders these is not following P.
Each step is done by the thread type that
[`procedure/tasks.md`](procedure/tasks.md) assigns it, with only the
inputs its row allows: start a new thread rather than hand a thread a
task whose row excludes something it has already seen.
Each subject's `procedure/pipeline.json` declares these steps as stages,
and `python3 procedure/pipeline.py status <subject>` walks them.

1. **Sample** the domain (note 39) into `content/<subject>/procedure/domain/`.
2. **Trace** every bank problem as a stored worked solution, step-checked.
   Read them yourself: would a careful teacher accept this?
3. **Split** and **anchor**: units are labels on trace steps.
4. **Translate** each family into hands-on items (P §7.18): publish
   the instrument conventions, choose one mode and template per step type
   by evidence, lay out the givens, pose a small pool of instances per
   family and compute its properties (P §7.18 rule 12 as amended), select
   the build jointly; record it in `procedure/translation.json`.
5. **Component library, then interfaces.** Every skill gets its
   component in the library, and items are assembled from the library
   (interfaces/README.md: "One kit for everything" and the three paragraphs
   after it). No tool builds this yet: today `interfaces/src/engine/compile.ts`
   compiles items from the traces, the translation and a per-subject
   template kit, which is not that library, so a subject built this way
   is not finished.
6. **Gates**, including P, G10 solvability and G11 presentation
   (`npm run gates` in `interfaces/`).
7. **DAG** by containment, built only by builders that take their
   units from `construct.split` and call `procedure/guard.py` first.

`python3 procedure/check.py content/<subject>` must pass before step 4,
and `python3 procedure/check.py content/<subject> --stage translate`
before step 5 (the pipeline's `check` and `check-translate` stages).
Both run in seconds.

## Status of the work

`python3 procedure/pipeline.py status` lists every pipeline's stages; git
log says what ran last. No status file is kept.

## What stays and why

Each piece of process that survived decision 2026-12-01, with the failure
it prevents. Anything not listed here has no standing; remove it if found.

- **`procedure/check.py`** (seconds): refuses a DAG built on traces whose
  steps don't run, or units that don't partition the traces. That failure
  would ship wrong lessons, and it has happened (a hand-written unit list
  was "certified" before procedure P; decision 2026-11-25).
- **`procedure/guard.py`**: the DAG builder runs check.py first. Same
  reason, one line.
- **The Python tests and the `game/` and `interfaces/` Vitest suites**:
  run by whoever changes the code they cover, before pushing. Not a gate.
  They catch regressions in code other threads rely on, at the cost of
  seconds to a minute or two.
- **`procedure/note.py`**: allocates theory-note numbers, because
  concurrent threads picking numbers by hand collided.
- **`procedure/pipeline.py`**: runs a stage's commands in order. A
  Makefile, nothing more.
- **`game/tools/literals.py`** (the game's `literals` stage): refuses
  numbers typed into core modules instead of computed, which the project lead asked
  for ("Those should be calculated, not hard coded", 11-26).
- **One live version of each rule**: two live versions of a rule have
  repeatedly sent threads in different directions. Old versions are
  deleted, not bannered ("No outdated information").

## Repo conventions

- Claude owns this repo's contents: commit and push straight to `main`,
  no pull requests, no asking the project lead for permission to change it.
- Layout: [`README.md`](README.md). Decisions in `docs/decisions.md`;
  theory and research in `docs/theory/` (index in its README); exploration
  in `docs/brainstorm/` (nothing there is decided unless a decision or
  note 15 adopts it); the project lead's own words in `docs/vision/`; subject
  content under `content/<subject>/`; the procedure's checks in
  `procedure/`; interfaces in `interfaces/`; the game in `game/`.
- Record decisions by hand at the end of `docs/decisions.md`: date, who
  decided, what, why, and what it supersedes.
- Keep commit subjects short; detail goes in the body.
- With the project lead: explain before acting, and when something he
  said is unclear, ask rather than reply "understood". Treat advice,
  his included, as advice: think it through before acting on it.
- A constraint put to him comes with its concrete consequences for the
  game and the realistic alternatives, each with its consequences. K3
  was agreed without either, and the consequence it hid (every skill due
  every day once the budget went, overriding FSRS's own schedule, which
  he had already agreed to) surfaced a day later (12-07). Trial: dropped
  if the next ten constraints put to him this way surface nothing he
  would have answered differently. `docs/constraints.md` holds only
  conditions on what the game computes or does; rules about how we work
  live here and in the philosophy sections (12-07 02:51).
- `procedure/env-setup.sh` sets `pull.rebase` and installs the game's and the interfaces' npm
  packages; `node_modules/` is never tracked.
- There is no CI and no push gate. Run the tests for what you changed,
  then `git pull --rebase && git push`.
- The project folder (`/mnt/project-files/`) holds snapshots of documents
  as sent to researchers. The repo is canonical; brief from the repo.
- Other threads work in this repo at the same time: pull before you
  start, pull before you commit, and don't move files someone is editing.
- When briefing a thread, name its governing documents. When a thread
  reports, check its result against them before calling it done.
