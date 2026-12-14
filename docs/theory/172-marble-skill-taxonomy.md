# 172. What Marble's open skill taxonomy can teach P

**Status:** reference (Claude, 2026-12-14; rewritten the same day after the project lead's correction
that the goal is P, not any one graph). A study of one outside project, not a rule. Input to P
(`procedure/P.md`). Builds on note 168 (how established systems find skills) and note 167 (what counts
as one skill); read those first.

**The question.** The project lead pointed to Marble's open-source skill taxonomy
(github.com/withmarbleapp/os-taxonomy, read at commit d0e6832 of 2026-11-30) as a fully public
mastery-learning project that uses AI openly. The repository exists to make a method that turns any
subject into a game (README, "The repository is a way of making it"); grade 4 and Book I are tests of
that method. So the question is about method only: how does Marble reason when it decides what a skill
is, where an edge goes and how AI produces and checks its work, which of its failures are the same
kind as P's, and what in its method would make P produce the right skills for any subject from P's
own inputs? Grade 4's current faults (skills split too finely, no node for multi-digit addition or
subtraction, edges drawn from one odd problem, skills resting on one problem) are used only as
symptoms of P. Marble's graph is not a reference to copy or check against, and nothing here uses an
outside list of skills, standards or topics as an input or a check, since most subjects have none.

## 1. What the project is

A JSON dataset for ages 4–12 across nine subjects: 1,810 topics (581 in mathematics) and 3,796
prerequisite edges (1,213 among mathematics topics), plus links from each topic to the curriculum
standards it covers (Common Core, England's National Curriculum, Australia v9, Ontario, NCERT and
others), parent-facing assessment prompts, and agent-written teaching research. It is published under
ODbL (database) and CC BY-SA (text). Importing its graph into ours would make our graph a derived
database under ODbL's share-alike terms; using it as a reference or checklist does not.

**A topic** has a name, a one-paragraph description, three "evidence" lines saying what a learner
does to show mastery, one assessment prompt, a type (conceptual, procedural, representational,
language, meta), an age range, and its standards. **An edge** says topic X depends on topic Y, is
marked hard or soft, and carries a one-line reason.

**How it was built is mostly not public.** The first release (2026-07-08, 1,590 topics) arrived as an
export from Marble's product database, with no generation code or prompts. What is public is everything
since: agent-run curation passes (via a Codex skill, `.agents/skills/taxonomy-curation`), each landing
as a reviewed pull request with a written report under `reports/`. So the "explicit AI" in it is AI
curating a graph against curricula, writing teaching research, and building lessons
(`.agents/skills/marble-builder`), not a published pipeline that produces the graph from sources.

## 2. How it defines and splits a skill

Its rule (docs/curation/principles.md): **one assessable mastery claim per topic**. Split two things
"when success on one does not establish the other"; grade, country, age, medium, vocabulary "or a
larger practice number alone does not establish a new claim"; "do not split mechanically at every
numerical boundary or turn a progression into a collection of near-duplicate topics." A topic has no
difficulty levels inside it.

**Its unit is the curriculum standard, not the solution step.** Topics were distilled from standards,
and curation passes go standard by standard. That gives the opposite failure to ours: where our P
produced too many small skills from solution steps, Marble's agents produced near-duplicate topics per
grade and per country. Its Australian cleanup (reports/acara-v9-cleanup-2026-10-23.md) reviewed 314
agent-added topics and retired 106 of them as repeats "authored for different grades, media, or
contexts". The graph still carries 61 topics whose names end "(age N+)", and among them its multi-digit
addition sits in grade-sized pieces: "Adding and subtracting (age 7+)" is column addition and
subtraction up to three digits, "(age 8+)" the same up to four digits, linked by a hard edge whose
reason is "four-digit columnar methods extend three-digit columnar methods". By its own rule, and by
note 168 §2(a), those are one skill.

**Size.** For grade 4 its Ontario pass maps 130 topics (126 reused, 4 new), the same order as Math
Academy's 140 and far below our 318. So it agrees with note 168 on grain: a node is about one
lesson-sized kind of exercise.

## 3. How it draws prerequisites

Each edge is a judgment about one pair, written with a reason and marked hard or soft. The rule: "a
dependency says topicId depends on prerequisiteId. Explain the learning reason and choose hard versus
soft deliberately. Curriculum sequence, shared grade or thematic similarity alone is insufficient."
There is no derivation from solutions.

What the data shows about the result: 203 of the 730 hard mathematics edges give "extends" or "builds
on" as their reason, that is, progression rather than necessity; 818 of all 3,796 edges are implied by
other edges (transitively redundant); 78 edges have no reason. Its own passes keep finding
over-drawn hard edges: Ontario grade 4 turned 13 hard edges soft "where they imposed an optional
sequence, advanced bundle or method", grade 2 corrected gates "where the old prerequisite imposed an
unnecessary method", and every grade report lists "prerequisite repairs".

So its edges are not a better source of edges than ours. Two things it does with them are useful
(§5.3).

## 4. What checks it applies

- **Mechanical** (`scripts/validate.mjs`, about 600 tests): schemas, ids resolve, the graph is
  acyclic, generated fields agree with authored ones, checksums. Its docs say plainly that "a passing
  DAG check is not pedagogical proof".
- **An age-order check on hard edges** (run in its private builder, reported in each pass): for every
  country, no hard prerequisite of a topic may be taught at a later age than the topic, and none may be
  missing from that country's curriculum. Ontario grade 4: "zero missing or later-age prerequisite
  issues"; a flagged edge is reported, never cleared by inventing an age.
- **Clause-by-clause coverage ledgers.** Each curriculum pass gives every standard a disposition, Full,
  Partial, Gap, Unverified or Out of scope, naming the topics that cover it and whether each covers the
  whole standard, a component, or only a prerequisite. "Gap" requires "a documented search" of existing
  topics first.
- **Validators tested by mutation.** The research gap-fill (reports/math-science-gapfill-2026-11-18)
  ships five mutation tests that check the validator catches deliberate faults (edited baseline,
  missing additions, copied stimuli, invented edges). This is our "a check that passes on wrong work is
  a wrong check" made into a test.
- **Teaching, practice and assessment use distinct stimuli**, checked by a rule that no passage of 12
  or more tokens is shared; the same idea as our "keep out of view" rule, cheaply enforced.
- **Honest scope statements.** Each report separates what was mechanically validated, what was
  independently reviewed, and what remains unchecked (for example, "572 historical Full claims remain
  unrecertified").

None of these uses learner data. Like note 168's systems, it does not claim its graph is right.

## 5. Where Marble's method fails the way P does

**Both methods emit a unit per input item and only merge afterwards.** Marble's agents read one
standard at a time and wrote topics for it, so the same skill appeared once per grade, country and
context until a later pass retired a third of them (§2). P's earlier versions read one solution step at
a time and wrote a skill for each distinct step or combination of steps (note 167 §1, note 168 §1).
The unit of generation was the input item in both, and in both the merge came later, as a cleanup,
against a list that had already grown. The cause is the same: the generating step never had to show
that a new unit differs from an existing one before adding it.

**Both draw edges for progression and method preference.** Marble's hard edges often say "extends",
and its passes keep softening edges that "imposed an optional sequence, advanced bundle or method"
(§3). P's odd-problem edges are the same fault in another form: an edge read off what one problem
happened to do, rather than off what every accepted way of doing the later skill requires.

**Neither can see a unit that no input poses whole.** Marble found knowledge "already used inside
broader topics" with no topic of its own and called the fix an extracted claim (Ontario grade 2: four
of five additions). P's equivalent is grade 4's multi-digit addition: used inside many solutions, never
the whole of a collected problem, so no rule promoted it.

## 6. Lessons for P's method

Each lesson uses only what P already has: the collected problems, their worked solutions, the steps
and the skill list. None depends on the subject having a curriculum.

### 6.1 Reuse first, and an addition needs a written mismatch

Marble's curation rule: before adding a topic, search the existing ones, inspect the candidates'
whole claims, and "record the decisive mismatch". Its split test is that two things are separate only
"when success on one does not establish the other". In P's terms: when step 3 meets a step that no
skill on its list yet names, it may add a skill only by writing down the existing skill nearest to it
and a concrete problem that the candidate solves and the nearest skill's method does not (or the
reverse). A candidate that differs only by values, digit count or a step that drops out has no such
problem, and P's "Problems that differ only in what they give" already says it is the same skill; the
written mismatch makes the rule something a tool can enforce at the moment of adding rather than in a
cleanup. This changes the unit of generation from "each step" to "each step that survives a comparison
with the list", which is the cause §5 names.

### 6.2 A recurring group of steps is a candidate skill

P's step 2 makes "a group of steps that together answer another collected problem" one step. Nothing
treats a group of steps that recurs across many solutions, always with the same kind of input and
output, as a candidate skill when no collected problem poses it whole. Marble's extracted claims are
exactly such groups. A rule for P: where the same sequence of skills, taking and producing the same
kinds of thing, appears in solutions of several different problems, it is put to step 3 as a candidate
skill on its own, and if accepted, step 1 writes a problem and worked solution that poses it whole (as
P already does for a skill the material teaches but solves no problem for). This finds multi-digit
addition in grade 4 from the solutions alone, and works the same in any subject where a method is
always used inside larger problems.

### 6.3 Every edge carries its witness, and an edge must hold for every accepted method

Marble writes a reason on every edge, and its repairs remove edges that impose one method or an
optional sequence. For P the reason is a witness: the hard problem of B and the step of B's method that
uses A. Two things follow that a tool can apply. An edge whose witness is a step of one collected
problem, rather than of B's method, is not an edge (P step 4 already says so; the witness makes it
visible). And an edge holds only if every method the game accepts for B's hard problems uses A; where
one accepted method does without A, A is a skill of that method, not of B. This is the general form of
Marble's "imposed a method" repair, stated so a literal reader applies it the same way each time.

### 6.4 A skill needs more than one problem of its own form

Marble asks each topic for evidence that tells understanding from a lucky answer: "a successful case,
a near miss and a transfer to a different context". The general form for P: a skill exists only if
several distinct problems of its own form can be posed, differing in what they give, and each needs the
skill. A step whose only instance is one collected problem, and for which no second problem of the same
form exists, is the quirk P's "A skill isn't one problem's quirk" excludes. Counting, for each skill,
how many collected problems use it, and asking for a second problem of its form where the count is one,
turns that rule into a report.

### 6.5 How the AI work is organised

- **A versioned rule file plus reviewed precedents.** Marble's agents work from a short principles
  file and a file of reviewed example decisions, each saying what it decided and warning against
  over-generalising it. P has the rules; it has no set of decided cases (case or method, merge or
  split, edge or not) that a labelling agent reads beside them. Precedents calibrate how an agent reads
  a rule; they would be drawn from both subjects' decisions, written as process only for Book I.
- **Bounded slices with checkpoints.** Each Marble pass has a frozen scope, input hashes and a report
  of what it decided and why, so a pass can be reviewed and resumed. P's jobs could record the same.
- **Validators tested by mutation.** A check is shown to catch faults by feeding it deliberately wrong
  input (§4). This is "a check that passes on wrong work is a wrong check" as a test.
- **Retire with a mapping, and say what was checked.** Merges record old to new with the reason; each
  report separates what was mechanically validated, what was reviewed and what was not checked.

Each lesson that would add a step to the work still needs the four things AGENTS.md asks for before it
is proposed.

## 7. What not to take

- **Its graph, or any outside list, as a reference or a check.** Its grain happens to be near the
  target, but its boundaries follow curriculum grades in places and a quarter of its hard mathematics
  edges are progression; more basically, P must work for subjects with no such list.
- **Curriculum standards as units.** Its history (§2, §5) is the evidence against generating units per
  source item.
- **Its assessment prompts.** They are a parent's single question; P's "it must take the skill to pass"
  is stricter.

## 8. Sources

- withmarbleapp/os-taxonomy, README.md, AGENTS.md, CHANGELOG.md, PROVENANCE.md,
  docs/curation/principles.md, docs/curation/alignment-guidelines.md, docs/curation/reviewed-examples.md,
  .agents/skills/taxonomy-curation/SKILL.md, scripts/validate.mjs.
- Reports: acara-v9-cleanup-2026-10-23.md; ontario-grade2-mathematics-2026-10-23.md;
  ontario-grade4-mathematics-2026-10-24.md; math-science-gapfill-2026-11-18/README.md.
- Counts in §§2–3 computed from data/topics.json and data/dependencies.json at the commit read.
