# 172. What Marble's open skill taxonomy can teach P

**Status:** reference (Claude, 2026-12-14). A study of one outside project, not a rule. Input to P
(`procedure/P.md`) and to grade 4's rebuild. Builds on note 168 (how established systems find skills)
and note 167 (what counts as one skill); read those first.

**The question.** The project lead pointed to Marble's open-source skill taxonomy
(github.com/withmarbleapp/os-taxonomy, read at commit d0e6832 of 2026-11-30) as a fully public
mastery-learning graph that uses AI openly. How does it define and split skills, draw prerequisites,
use AI and check its work? And which of its practices would fix the problems our grade 4 graph has now:
skills split too finely, no multi-digit addition or subtraction, edges drawn from one odd problem, and
skills that rest on a single problem?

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

## 5. Lessons for our problems

### 5.1 Missing multi-digit addition and subtraction: a standards coverage ledger

Our grade 4 base stops at adding within 1,000, and no skill adds or subtracts multi-digit numbers by
the standard algorithm (only `difference_add_up`, subtraction by adding up). Common Core 4.NBT.4 is
exactly that skill. Marble would catch this at once, because every standard must get a disposition
naming the topics that cover it, and a standard with none is a Gap that must be filled.

P's step 1 already uses a source's chapters and sections to find "any part of the subject that the
material teaches but solves no problem for", and then has us write a problem for it. The fault is that
it uses only the collected sources' own structure; a skill used inside larger solutions but never
posed as a whole problem (multi-digit addition inside every money or measurement problem) never shows
up as a part with no problem. Marble also has a name for the fix: an **extracted claim**, "knowledge
already used inside broader topics" given its own topic so it can be taught and assessed (four of
Ontario grade 2's five additions were these).

**Lesson.** After step 3, put every standard of the subject's published standards (for grade 4, the
Common Core grade 4 list, 29 standards, 37 counting lettered parts) against the skill list and record a disposition for each, as
Marble does. The ledger decides no skill, which keeps "Chapters and sections decide no skill": a Gap
sends step 1 to write a problem and worked solution, and the skills still come from solutions. The four
things AGENTS.md asks for a new step are there: the failure happened (no multi-digit addition; note
167 R10 found whole strands missing for the same reason); it can't be fixed only by better rules
because no solution-driven rule sees a skill that no collected problem poses whole; a 37-row table
costs far less than a rebuild; and it can be removed if it finds no gap in its first two subjects. Book
I has no standards list; there the analogue is the edition's own list of propositions, which step 1
already collects in full.

### 5.2 Skills split too finely: "does success on one establish the other?"

Marble's split test is the KC test of note 168 §1 in one sentence: two things are separate skills
only when success on one does not establish success on the other. P's "Problems that differ only in
what they give" says the same thing in terms of one hard problem covering all variations. Marble's own
data shows what happens without a tool behind the rule: its agents split by grade and digit count
anyway, and a later cleanup removed a third of them. The lesson is AGENTS.md's "make the right thing
easy": the rule works only where a tool groups the candidates. Marble's cleanup worked by listing
**merge candidates** (topics whose claims overlap) and deciding each with a written reason and a
mapping from retired id to surviving id. Our `labelling/verdicts.json` already records case-or-method
verdicts per candidate step; a pass that lists, for each produced quantity, every skill that produces
it (note 168 found 35 variants of one in an earlier build) and asks the split question once per pair
would be the same tool applied to whole skills.

### 5.3 Edges from one odd problem: a reason per edge and an outside order check

P step 4 already says an edge comes from B's hard problems under B's method, not from whatever happened
to come first in one collected problem. Two of Marble's practices would make violations visible:

1. **Every edge carries its reason.** For us the reason is a witness: the hard problem of B and the
   step in its solution that uses A. An edge whose only witness is one collected problem, rather than
   B's method, is then visible in the data instead of hidden in a closure.
2. **An outside order check as a detector.** Marble flags a hard edge A→B when a curriculum teaches A
   later than B. For grade 4 the Common Core grade of each skill gives the same test: an edge from a
   grade 5 idea into a grade 3 one is almost certainly an odd-problem edge. "Published isn't proof"
   holds: curriculum order never adds or removes an edge (P says so), it only picks which edges to
   re-examine against step 4. It is cheap, and the odd-problem edges are a failure that happened.

Marble's hard/soft split is also note 168's two kinds of edge in practice: hard where B is done with
A, soft where A helps learn B. Its passes show the same pressure we have, toward drawing hard edges
for "extends" and method preferences, and its fix is the same as P's: only necessity is hard.

### 5.4 Skills that rest on a single problem: evidence beyond one problem

Every Marble mathematics topic is linked to at least one standard, and its curation rules require a
documented reason before any topic is added. P's "A skill isn't one problem's quirk" states the rule;
what is missing is the report. **Lesson.** For each skill, count the collected problems whose
solutions use it; any skill used by one problem only must show that the material teaches it in its
own right (a standard, a section, a worked example of its own), or it is dropped as the rule says. The
same ledger as 5.1 supplies the evidence, so this costs one extra column.

### 5.5 Smaller lessons

- **Test the checks.** Marble's mutation tests are a cheap way to show a validator rejects the faults
  it is meant to catch. Ours (`procedure/tests`) could add one deliberately wrong input per check.
- **Retire with a mapping.** When skills merge, Marble records old id → new id with the reason, so
  nothing that pointed at the old skill is silently lost. Our rebuilds replace the graph wholesale,
  which is fine under "no backwards compatibility", but the mapping would make each rebuild's changes
  reviewable.
- **Say what was checked.** Each report separates mechanically validated, reviewed and unchecked.
  That matches "checks are not the goal" and would make thread reports easier to judge against their
  governing paragraphs.

## 6. What not to take

- **Its skills or edges as a reference graph.** Its grain is right but its boundaries follow curriculum
  grades in places, and a quarter of its hard mathematics edges are progression. Comparing our skill
  list with its topics is useful for spotting gaps, not for deciding boundaries.
- **Standards as the source of skills.** Its history shows what that gives: one topic per standard per
  country, then a cleanup. Our solution-driven method plus a standards ledger as a completeness check
  takes the useful half.
- **Its assessment prompts.** They are questions for a parent to ask, often one example; our "it must
  take the skill to pass" standard is far stricter.

## 7. Sources

- withmarbleapp/os-taxonomy, README.md, AGENTS.md, CHANGELOG.md, PROVENANCE.md,
  docs/curation/principles.md, docs/curation/alignment-guidelines.md, docs/curation/reviewed-examples.md,
  .agents/skills/taxonomy-curation/SKILL.md, scripts/validate.mjs.
- Reports: acara-v9-cleanup-2026-10-23.md; ontario-grade2-mathematics-2026-10-23.md;
  ontario-grade4-mathematics-2026-10-24.md; math-science-gapfill-2026-11-18/README.md.
- Counts in §§2–3 computed from data/topics.json and data/dependencies.json at the commit read.
