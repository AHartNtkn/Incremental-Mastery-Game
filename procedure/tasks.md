# Content creation: the tasks, what each may see, and how threads are split

Every task that makes a subject's content, what it may have in view and
what it must never have in view, and how threads are organized so that
those lines hold. P (`procedure/P.md`) says how each task is done; this
file says who does it with what in front of them.

## 1. The rule

**A task never has in view anything its output must not depend on.** If
a task's output must not copy, resemble or be fitted to some material,
the thread doing that task never has that material: not in its brief, not
in its checkout, not in a message from another thread. An error that
needs the material to happen then cannot happen, and nothing has to check
for it afterwards (locked, "how the work is done": make the right thing
easy and the wrong thing hard; fix causes, not symptoms).

Three consequences:

- **What crosses a line is made by a tool.** Where one task's output is
  another's input, the handoff is written by code that cannot carry the
  excluded material (for example, a skill's definition with every value
  and every piece of wording from a sampled problem removed), never typed
  or summarized by a thread that has seen both sides.
- **A check that needs excluded material is a tool, and it returns only a
  verdict.** "This problem is a sampled problem" is decided by a tool
  comparing digests; the thread sees "refused: equal to a problem examined
  to find skills", never the problem.
- **A thread that would need to cross a line to do its task is a finding.**
  It reports what it needed and why, and the split or the handoff is
  fixed. It does not open the file.

Why this rule (ours, at the project lead's request of 2026-12-03 16:47):
the failures below each happened because one thread held both the
material and the task that must not depend on it. Separating the work is
the fix of their cause; each check that caught them afterwards treated a
symptom.

| Failure | When | What it needed |
|---|---|---|
| Sampled exam problems, reworded with the exam's numbers, were posed as each item's first problem; generator draws from items' descriptions were posed | decision 2026-12-03 "The game's problems are our own" | the thread writing posed problems had the sampled bank |
| Published grade 4 standards were used to decide skills | design A6, 12-02 16:30 report | the thread finding skills had the sources' standards and tags |
| The DAG was computed from compiled items, gate reports and durations | commit 5c0a8c88 "DAG from the skills side only" | the thread building the DAG had the presentation side's outputs |
| Problems were built as textbook exercises with an answer field | decision 2026-11-25 "Skills come only from procedure P; problems are hands-on tasks" | the thread building items worked from the source's statements and answer formats |
| Monument puzzles were the course's own families posed on card-made numbers | note 116 §2, "family designs" | the thread designing puzzles had the families and their problems |

## 2. The tasks

One row per task, in the order of work (P §7.16; CLAUDE.md "Order of work
for a subject"). "Sampled material" means the sources, the problems
examined to find skills (external ones and ones written under note 39 S6),
their traces, and everything written from them: the bank, the domain
files, the anchors' problems, split and anchor records, and the subject's
`DOMAIN.md` and `LOG.md`.

| # | Task | Produces | May see | Never sees | What the separation makes impossible |
|---|---|---|---|---|---|
| 1 | **Sample** the domain: choose the instruments, transcribe every item, and write problems where sets are thin (note 39 S1–S6, note 50) | each problem's statement and answer, stripped of its name, chapter, standard, tags and answer format (S5), under an id and in an order that tell none of them; a provenance record | the sources whole; the subject's goal | — | nothing: it is the one task that reads the sources, and its output carries none of what row 2 must not see |
| 2 | **Find the skills**: trace every bank problem, split, anchor, fill gaps, declare the base (P §7.3 steps 2–5, §7.15 item 6) | the step library (productions), taught methods, traces, split and anchors | the stripped statements and answers from 1; P; the step library | the sources and the provenance record (names, chapters, standards, tags, answer formats); posed problems, the kit, compiled items, gate reports, durations, puzzles | skills copied from a table of contents or a standard (locked: "Its name, chapter, standard, tags and answer format decide nothing"; P §7.2: "the named partition cannot be reproduced if it is never read"); a graph fitted to how skills are presented (locked: "independent of how any skill is presented") |
| 3 | **Build the DAG and the skill definitions** (P §7.13; `procedure/dag.py`) | `dag.json`; each skill's definition as the handoff of §3 | what 2 produced | as 2 | as 2 |
| 4 | **List each skill's well-known wrong methods** (locked "A skill's problems": "It must take the skill to pass") | executable wrong methods, each with its source in the research on learners' errors | skill definitions; the step library; published research on errors | sampled material; any skill's problems | wrong methods chosen to match what written problems already defeat, which would make the test pass on wrong work (locked: "A check that passes on wrong work is a wrong check") |
| 5 | **Build the subject's kit**: templates per step type, conventions, rendering (P §7.18 rules 6–11; `interfaces/src/kits/<subject>/`) | the template kit; the cost box for durations (note 44) from its sources | skill definitions; the step library; the engine and every kit; the interface documents; the subject's posed problems, rendered | sampled material | a textbook format (an answer blank, a choice list, the source's layout) carried into the kit (locked, interfaces: "No textbook questions") |
| 6 | **Write each skill's problems** (locked "A skill's problems"; P §7.18 rule 12) | `problems/<skill>.json`, each problem with why it is there; every problem looked at, rendered | the skill's definition and those of the skills it contains; the step library and taught methods; the kit, compiler and renders; the problems tool and its verdicts; the wrong methods; the minimum set size | sampled material; any external problem set or exam for the subject, including by web search | a posed problem copied from, or written to resemble, a problem examined to find skills (locked: "Problems examined to find skills are never posed") |
| 7 | **Compile items and run the gates** (P §7.16 steps 5–6; `interfaces/scripts/`) | items, gate reports | as 6 | as 6 | (a tool stage; it runs in a problem-side checkout) |
| 8 | **Lessons** | nothing to author: the game assembles a lesson from the skill's problems and the kit (`game/src/core/lesson.ts`; the worked example is one of the skill's own problems) | | | |
| 9 | **Design and choose monument puzzles** (note 116; design A9) | puzzle designs, their measured solutions, the chosen set | the finished kit and engine; skill definitions; the DAG | sampled material; every skill's problems (the measurement "deeper than a skill problem", note 116 M4, is a tool that returns its verdict) | a puzzle that is a dressed-up exercise (locked, note 116: "not a dressed-up exercise"; "made from the finished kit") |
| 10 | **Play the chosen puzzles** (locked, note 116: "Playing it is the final test") | what the player found, and whether it asked for a thought worth having | each puzzle as a player sees it | its stored solutions, Pareto front, best scores and design notes | judging whether the best results are hard to find while already knowing them (locked, puzzles: "Casual fiddling shouldn't reach them") |

Town and building art, and the base declared for a subject, involve no
material any of the rows above must not see, so they have no line of
their own. For Book I, every report to the project lead carries process,
procedure and numbers only (CLAUDE.md binding rule 10); that is a line
between the work and its reader, and it holds for every row.

The documents every row may read (the governing documents named in
CLAUDE.md, `docs/`) cite sampled problems by id only, never by their
statement or numbers. A document that quotes one is fixed.

## 3. What crosses each line

- **Skill side to problem side: the skill definitions.** For each skill,
  its definition as P derives it, written by the `dag` stage: its id and
  title, the skills it contains, the base, and its own structure as the
  schema P's anti-unification gives (P §7.3, "Ingredients": the
  problem-specific values abstracted away), with every value and every
  piece of wording from a sampled problem removed. What a skill's
  definition contains beyond that is the skill's own (CLAUDE.md ruling 7);
  the handoff only guarantees it carries no sampled instance: a step's
  option set or deciding feature crosses only where every occurrence of
  the step agrees on it, and a written anchor's family crosses without
  its own figure, which was taken from a sampled problem
  (`procedure/definitions.py`). The step
  library and the taught methods cross as code; they hold no sampled
  problem and cite none by content.
- **Problem side to skill side: refusals only.** When writing or
  compiling finds that the step library is wrong (two acts under one key,
  P §7.18 rule 2; a problem that needs a step no skill has), the problem
  side reports the step type and the reason. It never sends a problem; the
  skill side finds its own separating problem.
- **Sampled-problem refusal.** The skill side publishes a digest of each
  sampled problem's givens (`skills.json` "sampled", written by
  `procedure/definitions.py`); the problems tool refuses an equal problem
  by digest and never reads the bank.
- **Puzzles.** The measurement M4 compares a puzzle with the items of the
  skills it performs by one number per skill, the commits its item takes,
  which the problem side publishes (`gate_work.json`, written by the
  subject's `tools/gate_work.py` in the interfaces stage); the designer
  sees no skill's problems through it.

## 4. How threads are organized

**One thread per task type and subject, started by the coordinator in
the order of work.** For a subject:

1. one **skill-finding** thread for rows 1–3, or two when sampling is
   large (row 1 apart from rows 2–3, so the finder never sees sources);
2. after the DAG and definitions are committed, in parallel: one
   **wrong-methods** thread (row 4), one **kit** thread (row 5), and one
   or more **problem-writing** threads (rows 6–7), each owning a list of
   skills;
3. after the kit and every problem set are complete, one **puzzle**
   thread (row 9);
4. then one **puzzle-playing** thread per round (row 10), or the person
   playtesting.

**A thread never changes task type.** A thread that has seen material is
never later given a task that must not see it; the coordinator starts a
new thread instead. The same holds for a fresh read (CLAUDE.md binding
rule 3): the reader works under the row of the work it reads.

**What a brief contains:** the row number and task; the governing
documents for that row (CLAUDE.md "Find what governs your task"); the
inputs and the paths it writes; its checkout command (below); the paths
it must not open; and where to report a line it would need to cross.

**What a brief never contains:** any content from the other side of the
row's line: no sampled problem, statement, number, figure or story; no
excerpt of a trace, a log or a gate report from the skill side for a
problem-side thread; no stored solution or front for a player. The
coordinator briefs by row and by path, never by pasting.

**Messages between threads** across a line carry only the handoffs and
refusals of §3.

**The checkout.** A thread's first command narrows its working tree to
what its row may see, so a search over the repository cannot turn up
excluded material by accident (the realistic way exposure happens):

```
git sparse-checkout set --no-cone <the row's paths>
```

Problem-side rows (4–7, 9) exclude, for each subject:
`content/<subject>/DOMAIN.md`, `content/<subject>/LOG.md`, and in
`content/<subject>/procedure/`: `domain/`, `bank/`, `extend.json`,
`split.json`, `anchors.json`, `anchor_families.json`, `defined_by.json`,
`routes.json` (the route search's record, which holds the anchors' routes
with their values), `families.md` (the traced families, by sampled item id),
and the skill side's tools (`tools/build.py`, `tools/split_anchor.py`,
Book I's `tools/definitions_hook.py` and `tools/test_menus.py`, which
replays the bank). What they read from the skill side is
`content/<subject>/dag.json`, `content/<subject>/skills.json`, the step
library (`productions.py`) and the taught methods that hold no sampled
problem (grade 4's `tools/teacher.py`). They also
exclude `families.json` and `sweep.json` (the traced families'
declarations and parameter grids), grade 4's `tools/catalog.py` (the
families, each with its solve) and `checkers.py` (the families'
checkers, kept out of the step library), and Book I's `tools/solve*.py` and
`tools/anchors.py` (one solver per sampled family, and the slices of
their solutions): each is written from a sampled problem, and nothing
sampled crosses (note 147 C5). Book I's `tools/problems.py` still poses
from those solvers, so it is rebuilt on a figure constructor that names
no sampled family before a problem-side thread runs it. Row 9 also excludes `problems/`,
`solved/`, `instance_commits.json` and the compiled items
(`interfaces/src/<subject>/items.json`, `instances.json`), and reads
`gate_work.json`.
Rows 2–3 exclude the sources and the item table (all of `domain/`
but `domain/statements.json` and Book I's `domain/screen.json`: grade 4's `sources.csv`, `items.csv`,
`mapping.py`, `transcribed.json`, `statements.py`, `README.md` and
`LOG.md`; Book I's `sources.csv`, `items.csv`, `dropped.csv`,
`forms.json`, `screen/`, `search/`, `bank_params.json`, `build.py` and
`README.md`) and read
`domain/statements.json` (and Book I's `domain/screen.json`, the screen
by problem id, so the skill side can check completeness), and they exclude everything the problem side
writes: `problems/`, `solved/`, `translation*.json`, `bounds.json`,
`gates/`, `gate_work.json`, `instance_commits.json`, `durations*.json`,
`puzzles/`, the kits and compiled items. A
tool that fails in a narrowed checkout because a file is missing has
found a line it crosses; that is fixed in the tool.

The repository's history still holds every file. The brief says not to
read excluded paths from history either. The same holds for the digests
of the sampled problems in `skills.json` (`sampled`), which the problems
tool needs to refuse posing a sampled problem: any test that refuses
them is a membership test, and small numeric givens can be enumerated
against it, so the brief says not to search the digests either. Making that impossible too would
need the sampled material in a repository the problem-side threads are
not given.

## 5. Where the current layout crosses these lines

Both subjects run each side in a narrowed checkout. With the sources,
the item table and the problem side removed, the trace, check and dag
stages give the same bank and DAG. With the sampled material removed,
the problems, types, record, check-translate, interfaces and gates
stages run, and Book I's commits (instances) stage too. The lines are
held by these tools:

- the sample stage writes only what the skill side reads of the domain,
  `domain/statements.json` and Book I's `domain/screen.json` (each
  in-scope part's problem id, production sketch and the keys its screen
  bound holds, never its source; `domain/screen/screen.py --record`), and
  for `domain/statements.json` (grade 4's `domain/statements.py`, Book I's
  `domain/build.py`: each sampled problem's id, family, givens or figure
  and weight, and Book I's untraced requested results in our words; never
  the item table's sources, standards, headings, references, tags or
  answer formats). An id is the family (Book I, one sampled problem per
  family), the family and a digest of the givens (grade 4), or a digest
  of the requested result (Book I's untraced results); parts that pose
  the same problem are one entry with their weights summed, and the file
  is in the order of the ids, so neither an id nor the order tells where a
  problem was found. Book I's build refuses a requested result that cites
  a numbered statement, a book, a paper, a document or a year. Each
  subject's `DOMAIN.md` holds only what the skill side reads of the
  domain; the sources, the search, the screen and the sample stage's calls
  are in `domain/README.md` (and grade 4's `domain/LOG.md`). The standards
  codes once cited in grade 4's step library, taught methods and log are
  gone;
- every sampled problem and what was written from it sits in `domain/`,
  `bank/`, the anchor records, `families.json` (the families'
  declarations: problems of D, never a skill's definition, note 147 C5),
  `sweep.json`, grade 4's `tools/catalog.py` and `checkers.py`, and Book
  I's solvers, all on the skill side;
- the dag stage writes `skills.json` (`procedure/definitions.py`), and
  `dag.json` names no sampled problem (`defined_by.json` keeps that on
  the skill side); `dag.py` takes the step library's equivalences from
  `productions.py`, not from the translation record;
- each subject's problems tool (`tools/problems.py`) writes every skill's
  problems from `problems/<node>.json`, refuses a sampled problem by
  digest, and reads the skill side only through `dag.json`,
  `skills.json`, the step library and the taught methods; the types,
  record, check-translate and commits stages, the item compiler, the
  gates and the bindings check read only the posed problems (`solved/`)
  and `skills.json`, never `bank/`, `domain/` or the item table;
- the puzzles stage reads `gate_work.json` for M4, never the compiled
  items;
- no subject compiles a sampled problem into an item, and no posed
  problem is drawn from a sampled problem's worked solutions.

Still crossing: Book I's problems tool, which poses from the sampled
families' solvers (above), until it is rebuilt. Every skill of both subjects has
no problems yet: the pools once in Book I's `written/`, and the instances
built from the bank, were made with the sampled problems in view and are
deleted; problem-writing threads write them again (rows 6–7). Grade 4's
puzzles were measured against items compiled from sampled problems; the
puzzle thread measures them again once every skill has its problems
(row 9). Book I's `suppose` node is defined in `skills.json` like every
other (supposing the contrary, posed with the argument it opens, note
51).

The project folder is shared by every thread, so no checkout narrows it:
it holds nothing made from sampled problems (its previews of them were
removed on 2026-12-03).

The wrong methods in grade 4's `procedure/wrong.py` were written by a
thread that had sampled material. They need no rewrite: each is an
executable method from the research on learners' errors, with its
source, and holds no sampled problem, so nothing of the bank can reach a
posed problem through them. Its list is not complete; the rest of row 4
is done by a wrong-methods thread.
