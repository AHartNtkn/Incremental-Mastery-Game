# Working in this repo

An incremental game whose growth is driven by real mastery learning. Claude
owns this repo's contents: commit and push straight to `main`, no pull
requests, no asking Anthony for permission to change it.

Read this file before any work. It does not replace the governing
documents. It tells you which ones govern your task and how to follow them.

## The binding rules

These come from [`docs/decisions.md`](docs/decisions.md) (2026-11-25
entries unless dated otherwise). The decision text is the authority; this
is a pointer to it.

1. **Research, procedures and decisions are binding.** Find what governs a
   piece of work and follow it exactly. Never substitute a shortcut, a
   familiar convention or an invention, however standard it is elsewhere.
2. **Unsettled means research, not asking.** When nothing settles a
   question, or the governing text is unclear or contradicts itself, treat
   it as a research question and work toward an objective answer. Do not
   ask Anthony to rule on it; he has no special authority on what the
   right answer is. Never ask him for permission to do the right thing.
   See [How to settle an open question](#how-to-settle-an-open-question).
3. **Done means the governing procedure produced the work** and the work
   was checked against the governing documents. Passing your own checks is
   not done: certification against a hand-written list certifies the list.
4. **Skills come only from procedure P** (note 15 §7.3, in the order of
   work of §7.16) run on stored, step-checked worked solutions of sampled
   problems. Never from topic lists, standards, syllabus headings, chapter
   names or your own sense of what the topics are.
   `procedure/check.py` enforces this.
5. **Problems are hands-on tasks in the game's interfaces, not textbook
   exercises with an answer field.** Source exercises only estimate the
   target distribution (note 15 §7.2). Construct tasks using the
   rules of note 15 §7.18 (from the
   [resolution of problem 38](docs/theory/38-hands-on-task-resolution.md)).
   Which steps are typed is decided there by evidence, never declared.
6. **The worked solution comes first.** The stored trace (every step a
   learner takes, with inputs, rule, result and reason) is the primary
   artefact. Interfaces are derived from it, never the reverse. An
   answer-only step ("Write 66.") cannot be stored.
7. **The DAG is fixed up front from content analysis.** One DAG for
   everyone; learner data never add, remove or reorder an edge. Edges are
   containment in execution only (note 15 §7.13); there is no other kind
   of edge. One new unit per lesson.
8. **Interfaces never perform a step that is a skill** (2026-11-24). The
   player commits every step, base steps included.
9. **Research asks are about procedure only** (2026-11-24): no subject
   content, no learner data or experiments, phrased so the answer is a rule
   Claude can apply alone. Write them straight into `docs/theory/` at the
   next free number and say they are there; do not ask whether to send.
10. **Anthony is the future Euclid learner.** Reports to him carry process,
    procedure and numbers only: no Book I theorems, constructions, proof
    strategies or problem content. He does not review or playtest Book I
    content. Subject specifics live beside the content, not in `docs/`.
11. **Research asks follow [`docs/research-asks.md`](docs/research-asks.md)**
    (2026-11-25, extended 2026-11-26). Every open problem meets its items
    Q1–Q20 before it is committed, and committing it sends it. In short:
    name the decision and map every outcome, including partial ones and
    those that decide nothing; settle first what existing results and a
    short derivation settle, and ask only the residue; source every
    constraint, premise, parameter and threshold, and pose nothing
    conditional on an open question or a note still being written; fix
    one objective, ours; check that every requested quantity is finite and
    that the objective separates the options, on the simplest instance
    and at the operating point where the game runs; take worst cases only
    over reachable states and a bounded class of instances; ask for
    guarantees that must beat the one every policy gets free; no latitude
    clauses, with a recorded latitude check; an independent pre-send
    review that tries to break the draft; frozen once committed. Draft
    outside `docs/theory/`, then `python3 procedure/check_ask.py <draft>`
    must pass before the commit (it checks shape, not substance). When
    applying an answer, a value taken from an example in it is not a
    derivation: an unowned parameter is an open question. When an answer
    shows an ask was ill-posed, grade it in
    [`docs/reviews/research-question-quality.md`](docs/reviews/research-question-quality.md)
    and add the missing item to the standard in the same commit.

## Find what governs your task

Before starting, read every document in the row for your task, then the
decisions in `docs/decisions.md` that mention it. Struck text (`~~…~~`)
and "Superseded" banners mark what no longer applies; follow the pointer.

| Task | Governing documents | Open questions you must not settle by invention |
|---|---|---|
| Identify a subject's skills, build its DAG | Note 15 §7 (§7.3 procedure, §7.16 order of work and rules 1–13, §§7.9–7.15 rules, §7.17 conflict resolutions, §7.18 translation into hands-on items); [`procedure/README.md`](procedure/README.md); notes 38 (tasks), 39 (sampling the domain), 43 (the base); decisions of 2026-11-25 | — |
| Sample the domain | Note 39 (S1–S5); note 50 (H1–H4, historical papers); note 15 §7.2; for grade 4, [`content/grade4/DOMAIN.md`](content/grade4/DOMAIN.md); for Book I, [`content/euclid-book1/DOMAIN.md`](content/euclid-book1/DOMAIN.md) | — |
| Write worked solutions (traces) | Note 15 §7.16 rules 1–3, 8–12; `procedure/README.md` (step format) | — |
| Choose gates, generators, pricing of open choices | Note 15 §§7.11–7.15 (notes 28, 31, 32, 34, 35, 37) | — |
| Build a teaching interface or skill module | Note 15 §7.16 rules 4–6, 13; [brainstorm 08](docs/brainstorm/08-building-teaching-interfaces.md) §§2–5 as amended by its banner; [brainstorm 07](docs/brainstorm/07-composing-skill-interfaces.md); note 25 (adopted in decisions 2026-11-24); [`interfaces/README.md`](interfaces/README.md) | — |
| Turn sampled problems into game tasks | Decision "problems are hands-on tasks"; note 15 §7.18 (rules from the [resolution of problem 38](docs/theory/38-hands-on-task-resolution.md), which holds the exact tests); `procedure/README.md` step 5 | — |
| Scheduler, memory model, lesson offers | Notes 01, 09, 10, 46 (objective), 47 (lesson offer) and the resolutions of 41 (value), 42 (pass rules) and 44 (durations); decision "The scheduler is derived"; [`game/src/core/`](game/src/core/) | [48](docs/theory/48-bias-terminal-value-resolution.md) governs the singleton. [49](docs/theory/49-planner-certificates-and-quitting-resolution.md) gives the high-budget continuation, low-budget maintenance rule, day-log guarantees and class-wide quitting result. The multi-node discount remains provisional. Finiteness and attainment of the maximum bias below the hold budget remain open. |
| Economy and pacing | Notes 11–14; decisions on income, completion, failed lessons | Note 14's ungameable-pacing question (unposed until a playtest) |
| What the player sees, any player-facing text | [`docs/vision/gameplay-in-anthonys-words.md`](docs/vision/gameplay-in-anthonys-words.md), [`docs/vision/writing-style-references.md`](docs/vision/writing-style-references.md), [brainstorm 09](docs/brainstorm/09-the-screen.md), [`docs/principles.md`](docs/principles.md) | — |
| Game prototype code | [`game/README.md`](game/README.md) (its "choices made here" are labelled stopgaps, not derivations) plus the rows above | — |
| Write a research ask (an open problem for the researchers) | [`docs/research-asks.md`](docs/research-asks.md) (the standard Q1–Q20, the note layout, applying an answer); decisions "Research asks are about procedure only", "Research questions go straight into the docs", "Open problems meet the question standard" and "Research asks follow the ask standard"; `procedure/check_ask.py` | — |
| Review someone else's work | The rows above for that work; brainstorm 08 §5 (reviewer brief) | — |

The full map of theory notes, with each one's status and what it governs,
is [`docs/theory/README.md`](docs/theory/README.md). What the research
established but the workflow does not yet enforce is
[`docs/audit-research-vs-workflow.md`](docs/audit-research-vs-workflow.md):
read its open gaps before building, because nothing will stop you from
violating them.

## How to settle an open question

1. Search the governing documents first (`docs/decisions.md`, note 15 §7,
   the theory index). Many "open" questions are already answered in a
   later section or a resolution note.
2. If the texts conflict, settle it from the results themselves, not by
   recency, and record it where the conflict lives (as note 15 §7.17 did),
   editing the earlier text to point at the resolution.
3. If nothing settles it, research it: write a theory note at the next
   free number that states the question, works it out from the existing
   results and literature, and gives a rule (notes 39 and 40 are examples).
   If it needs the outside researchers, write it as an open problem that
   meets [`docs/research-asks.md`](docs/research-asks.md) instead.
4. Add the note to `docs/theory/README.md` and, when it becomes a rule,
   carry it into note 15 §7, `procedure/`, or `docs/decisions.md`, and into
   a check where one can enforce it.

Do not stop to ask Anthony; do not pick a convention because it is
familiar.

## Order of work for a subject

From note 15 §7.16. A run that skips or reorders these is not following P.

1. **Sample** the domain (note 39) into `content/<subject>/procedure/domain/`.
2. **Trace** every bank problem as a stored worked solution, step-checked,
   and have the traces reviewed (would a careful teacher accept this?).
3. **Split** and **anchor**: units are labels on trace steps.
4. **Translate** each family into hands-on items (note 15 §7.18): publish
   the instrument conventions, choose one mode and template per step type
   by evidence, lay out the givens, certify the parameter range, select
   the build jointly; record it in `procedure/translation.json`.
5. **Interfaces**, derived from the traces and the translation.
6. **Gates**, including P, G10 trace conformance and G11 presentation
   (`npm run gates` in `interfaces/`).
7. **DAG** by containment, built only by builders that call
   `procedure/guard.py` first.

`python3 procedure/check.py content/<subject>` must pass before step 4,
and `python3 procedure/check.py content/<subject> --stage translate`
before step 5.

## Status of the work (keep this current)

- **Grade 4:** the earlier DAG was deleted on 2026-11-25 for skipping
  procedure P. The restart has its domain plan (`content/grade4/DOMAIN.md`);
  the bank is pending; its tasks are built by note 15 §7.18.
- **Euclid Book I:** restarting under P. The old build is blocked (its
  traces are unit-id lists), so its builders refuse to run and gates P and
  G10 fail. The domain is stored and its editions examined
  (`content/euclid-book1/DOMAIN.md`, note 50); 33 bank problems have
  stored, step-checked worked solutions in `content/euclid-book1/procedure/`
  (trace review 1 applied; review 2 next), then Split and anchor.
- **Game:** runs its built-in stub until a DAG produced by P exists.
- **Research:** resolutions for problems 38 and 41–44 are in the
  [theory index](docs/theory/README.md).

## Repo conventions

- Layout: [`README.md`](README.md). Decisions in `docs/decisions.md`;
  theory and research in `docs/theory/` (index in its README); exploration
  in `docs/brainstorm/` (nothing there is decided unless a decision or
  note 15 adopts it); Anthony's own words in `docs/vision/`; subject
  content under `content/<subject>/`; the procedure's checks in
  `procedure/`; interfaces in `interfaces/`; the game in `game/`.
- When a new rule supersedes old text, strike or banner the old text with
  a pointer in the same commit. Never leave two live versions.
- Record decisions in `docs/decisions.md` with date, who decided, and why.
- The project folder (`/mnt/project-files/`) holds snapshots of documents
  as sent to researchers. The repo is canonical; brief from the repo.
- Other threads work in this repo at the same time: pull before you
  start, pull before you commit, and don't move files someone is editing.
- When briefing a thread, name its governing documents. When a thread
  reports, check its result against them before calling it done.
