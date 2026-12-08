# 167. What counts as one skill

**Status:** applied to P (Claude, 2026-12-08): the nine paragraphs of §5 accepted by the project lead (17:30 UTC); tools and rebuilds follow.
Governs: what P counts as one skill, which steps of a solution are skills of their own, what the base is,
where edges come from, and what step 1 must collect; so grade 4's and Book I's rebuilds.

**The question.** Grade 4's graph (commit e83969e2) has 310 nodes, and Book I's has 276. Grade 4's are
143 nodes for choosing which pieces a step uses, 55 nodes that each hold one option of a choice, 10 from
one kind of digit-card problem, counting steps such as "the next number", and about a hundred nodes a
grade 4 course would recognise. No node is a whole method such as adding multi-digit numbers or long
division, and whole parts of the subject (estimating, multiples, patterns, most of measurement and
decimals, line plots, geometry words) have no node. Edges are read off which steps happened to come
before a skill in the collected problems, so one place-value step has 14 prerequisites, among them two
options of a fraction choice. Book I has 102 pick nodes and 59 nodes for choosing where a step applies.
The project lead names Math Academy's course lists as the target size ("most of the course titles, which
are the actual skills that they use ... that's the target we're going for", 2026-12-08 00:44), and
before that warned that skill nodes sit between what textbooks name, many with no common name
(2026-11-24 20:43), and that a breakdown "where every step is explicit ... is too much" (2026-11-24
21:10). Which of P's rules produce the graph above, and what must they say instead? The target can't
be "match an outside course list", since most subjects have none (project lead, 2026-12-08 01:00).

## 1. Which rules make every step a skill

- **(R1) "What the search must produce":** each skill is "something a learner can get wrong while
  doing everything else in the problem right". Every step of every solution meets this, so it does
  not tell a skill from a step.
- **(R2) "Find skills by solving problems":** "Every step is a candidate skill. A step is its own
  skill when some problem needs it at a point where the learner has already learned everything else
  that problem uses." For any step s, the problem "everything up to s is done; do s" is such a
  problem, so every step is a skill. "Two steps are one skill only when no problem could ever need one
  without the other" then keeps them apart, since a step can nearly always be posed alone.
- **(R3) "Sources are evidence":** "a correct breakdown comes out far finer than any table of
  contents, and a breakdown about the size of one has missed most of the skills." A course list such
  as the target is a table of contents, so this sentence rejects the target outright.
- **(R4) "The graph":** "A skill is anything a learner can get wrong on its own", the same test as R1.
- **(R5) Naming rule 3:** a choice is named "by what is being decided and the option picked", so each
  option is its own node (the 55).
- **(R6) Naming rule 4:** "Finding the right pieces among others on the screen is a step of its own",
  which with R2 makes a skill of choosing each step's inputs (the 143; Book I's 59; note 151).
- **(R7) Step 3:** "count each kind of choice between methods as a skill of its own. Two skills found
  this way are one skill only if ...", R2's test again.
- **(R8) Step 4:** A comes before B when "following a use of B back through the steps it builds on, as
  far as what the problem gives, always passes through A". The steps that made B's inputs in one
  problem are that problem's, not B's, so with few uses of B the intersection keeps whatever those
  problems did first (note 156 §1 found the same).
- **(R9) "Where the graph starts":** the base is "kept as small as possible", so grade 4's base is
  two symbols and counting on, adding facts and the like are skills of grade 4.
- **(R10) Step 1** names sources to collect from, but nothing makes collecting cover what the material
  teaches. Grade 4 collected from two state tests only, so strands those tests don't pose never had a
  problem, and "Skills are found only from the worked solutions" left them out.

R1, R2, R4 and R7 together are the formalization the project lead ruled out on 2026-11-24: each line of
a fully explicit solution becomes a node. R5, R6 and R8 multiply it.

## 2. What a skill is

Every term below is one a literal reader can apply the same way each time. Two earlier drafts failed
that: "what one lesson teaches" is circular (design.md defines a lesson as teaching one skill), and "one
kind of problem" leaves "kind" undefined. Section 6 lists each term and how it is pinned down.

- **A skill has problems of its own.** The project lead's method (2026-11-24 21:10): find a worked
  example, identify the "discrete isolated skills" in it, "and then for each of those, you need to find
  exercises for those skills". A skill is something outside sources set exercises for. The
  mastery-learning reference the project lead pointed to states a node as something the learner can do,
  with a checkable outcome and sample problems (graph-standards §2). P's naming rule 1 already identifies
  a skill by what it takes in and what it produces.
- **Which steps are skills of their own.** "Something a problem could ask for" is unbounded: any
  intermediate result can be asked for in a contrived problem, including one we write ourselves. Two
  bounds make it decidable. (a) A step whose result no later step works on, and which only decides which
  step comes next or what a step works on, is never a skill of its own (this is note 151 §1's *choose*
  step). Notes 137 §2 and 145 §1 show why: its result has a few possible values, and no posing of it alone
  holds a player without it under design.md's bound ("at most 1 time in 10"); inside its solution it is
  tested by that solution's result. (b) Any other step is a skill of its own only when some outside source
  sets a problem whose whole answer is that step's result. Both kinds of step otherwise belong to the
  skill whose solution directly contains them (P step 2 nests a used skill's solution beneath the step
  that uses it).
- **When problems share one skill.** Two problems have the same form when one becomes the other by
  changing only the values of its givens, without adding or removing a given or writing one in another
  notation. Problems of one form whose solutions' steps use the same skills are one skill. Where problems
  of one form are solved with different sets of skills, each set makes a skill of its own. So a problem
  that needs one more skill than others of its form is its own skill, and larger values that need no
  further skill are the same skill (note 164 §2). The rule is well founded: it reads only which skills
  solutions use, down to the base.
- **Choices.** Where one problem can be solved with different sets of skills, choosing between them is a
  skill of its own only where other problems of the same form can be solved with just one of them; only
  then can a learner who holds every set still fail by choosing (the project lead's "recognition of the
  applicability of a particular move", 2026-11-24 20:48). A choice whose options are not separate sets of
  skills is a step of type (a) above (note 77 §2: a node holding one option is passed by always answering
  that option).
- **Edges.** "Doing B always involves doing A" (P, "How skills are found") holds when the solutions of
  B's problems, from what those problems give, use A. What produced B's inputs inside a larger problem is
  not part of doing B.
- **The base.** "Nothing taken as already known" has no floor: read literally it reaches reading the
  notation and holding a pencil. The base is a list written before skills are found: what every collected
  outside source treats as already known, either by saying so or by setting problems for it only as
  review of earlier work. A base kept "as small as possible" makes a subject re-teach the earlier courses
  it builds on, and those are other subjects' content (design.md, "The demo and the release").
- **Collecting covers the sources.** "Which skills are included" already says every skill the material
  teaches must appear in some solution. That holds only if collecting covers every worked example and
  every form of exercise in the outside sources, checked against their own chapters and sections. This
  needs no outside course.

## 3. What each change does

- Grade 4: the 143 piece-choosing nodes and 55 option nodes become parts of the method skills they
  belong to; methods (adding and subtracting multi-digit numbers, long division, converting mixed
  numbers and so on) become nodes; counting and single-digit facts move to the base; strands the
  material teaches get collected problems and so their skills. Edges follow methods, so a skill's
  prerequisites are the skills its method uses.
- Book I: its pick nodes and where-to-apply nodes become parts of the skills they serve, under the same
  rules. Only counts are reported for Book I.
- Tools: `procedure/dag.py` and `procedure/check.py` implement R2, R5, R6 and R8 and are rewritten after
  acceptance; tasks.md needs no change.

## 4. Alternatives considered

- **Keep step-sized skills and group them into lessons.** design.md makes each skill one lesson, one
  building and one review card, and note 145 shows step-sized skills can't meet the guess bound. It
  changes the game's core to keep a unit the target rejects.
- **Size skills by matching an outside course.** Rejected by the project lead (most subjects have none).
- **Keep P and apply it differently.** R1, R2 and R5 to R8 state the step-sized unit outright; no
  reading of them gives the target.

## 5. Proposed paragraphs, and how each could be misread

Each paragraph was read as a literal-minded agent would read it, and the wording fixed where that reading
fails. No example comes from grade 4 or Book I, the subjects the rules are tested on.

**1. "What the search must produce", first sentence.** Current: "Every skill a learner must master to
reach the subject's goal, each one something a learner can get wrong while doing everything else in the
problem right, with nothing left out and nothing taken as already known."

> Every skill of the subject, from its base up, with nothing left out. A skill is identified by what it
> takes in and what it produces; "Find skills by solving problems" says which steps use a skill of their
> own and when problems share one.

Closes: regress below any starting point; "can get wrong while doing everything else right", which every
step meets; an undefined "goal" (scope stays with "What a DAG covers").

**2. "Find skills by solving problems", last three sentences.** Current: "Every step is a candidate
skill. A step is its own skill when some problem needs it at a point where the learner has already
learned everything else that problem uses. Two steps are one skill only when no problem could ever need
one without the other."

> A step whose result no later step works on, and which only decides which step comes next or what a step
> works on, is never a skill of its own. Nor is a step whose result no outside source asks for as the whole
> answer of a problem. Both belong to the skill whose solution directly contains them. Every other step
> uses a skill of its own, unless it is in the base. Two problems have the same form when one can be
> turned into the other by changing only the values of its givens, without adding or removing a given or
> writing one in a different notation. Problems of the same form whose solutions' steps use the same
> skills are one skill. Where problems of one form are solved with different sets of skills, each set
> makes a skill of its own.

Closes: any intermediate result made a skill because a contrived problem, or one we wrote, could ask for
it; a worksheet that asks a steering question making that step a skill; "kind of problem" and "way of
solving" read at any size; a node per option of a decision.

**3. "Sources are evidence, nothing more", last two sentences.** Current: "Most skills have no name and
no problem of their own in any source: they are the steps, choices and combinations that named problems
silently bundle. So a correct breakdown comes out far finer than any table of contents, and a breakdown
about the size of one has missed most of the skills."

> Many skills have no common name in any source. So skills are never read off a source's headings or
> names; they come from the solutions, by the rules in "Find skills by solving problems".

Closes: "far finer than any table of contents" taken as a size target that rewards fragments; a count of
headings used as a floor or ceiling.

**4. "The graph", first sentence.** Current: "A skill is anything a learner can get wrong on its own: an
operation, recognising that a move applies, choosing between moves, or doing several skills together."

> A skill is identified by what it takes in and what it produces, and found by the rules in "Find skills
> by solving problems". Where one problem can be solved with different sets of skills, choosing between
> them is a skill of its own only where other problems of the same form can be solved with just one of
> them.

Closes: a "recognise when this applies" node for every skill; a choice node wherever another method could
in theory be used; a second definition of a skill that drifts from paragraph 2. Doing several skills
together stays governed by "When a combination is its own skill".

**5. "Where the graph starts".** Current: "Each subject states what it assumes every player can already
do before starting it, such as reading its notation or counting. That is the base. Anything in the base is
never taught or checked, so it is kept as small as possible: a step belongs there only if no player the
subject is meant for could plausibly fail it. Everything else is a skill, even when it feels obvious."

> Each subject states what it assumes every player can already do before starting it, such as the
> arithmetic an algebra course expects. That is the base. It is written down as a list before any skills
> are found: what every collected outside source treats as already known, either by saying so or by
> setting problems for it only as review of earlier work. Anything in the base is never taught or checked,
> and its steps are never broken down further. Every other step belongs to a skill, even when it feels
> obvious.

Closes: a base shrunk toward nothing, so a subject re-teaches the earlier courses it builds on; guesses
about what players "could plausibly fail"; a base chosen after the graph; one generous source setting the
base for all.

**6. Step 1, one sentence added at the end.**

> Collecting covers every worked example and every form of exercise in the outside sources that set
> problems for the subject, not only tests; each source's chapters and sections are used to check that
> none is missed, and decide no skill.

Closes: collecting from tests alone; one problem per chapter standing in for a chapter with several forms
of exercise.

**7. Step 3.** Current: "Group the steps of all the solutions by the skill each one uses, and count each
kind of choice between methods as a skill of its own. Two skills found this way are one skill only if it
can be shown that no problem could ever need one without the other. It isn't enough that none of the
collected problems separates them, because a problem outside the collection might. Every step of every
solution is then labelled with its skill."

> Label every step of every solution with the skill it belongs to, or with the base, by the rules in "Find
> skills by solving problems" and "Where the graph starts".

Closes: step 3 restating the size rule in its own words and drifting from paragraph 2.

**8. Naming rules 3 and 4.** Rule 3, current: "A choice is named by what is being decided and the option
picked. It's a step only where at least two options could actually be used at that point and the learner
has to pick one. Picking an option shows the learner knows it applies, not that they know the others
don't."

> A step that only decides which step comes next, or what a step works on, is named by what it decides,
> not by the option picked. It's a step only where at least two options could actually be used at that
> point and the learner has to pick one.

Rule 4, "Finding the right pieces among others on the screen is a step of its own.", is removed.

Closes: one node per option picked; a node for choosing each step's inputs.

**9. Step 4, first three sentences.** Current: "Skill A comes before skill B when every use of B in the
solutions involves A. That means following a use of B back through the steps it builds on, as far as what
the problem gives, always passes through A. Only then is an edge drawn, and only once every collected
problem has been solved, since an unsolved one could show B used without A."

> Skill A comes before skill B when the solutions of B's problems, starting from what they give, use A.
> What produced B's inputs inside some larger collected problem doesn't count.

Closes: edges copied from whatever came earlier in the collected problems; edges dropped on the argument
that "a problem could give B anything directly", since what B's problems give is fixed by their form.

**What paragraph 2 does to sizes.** Where a course lists several topics that differ only in the size of
their values and use the same skills, paragraph 2 makes them one skill.

## 6. How each loose term is pinned down

- **Kind of problem** (removed). Replaced by *form*: two problems have the same form when one becomes the
  other by changing only the values of its givens, without adding or removing a given or changing a
  given's notation. One skill is problems of one form whose solutions' steps use the same skills.
- **Way of solving, method** (removed). Read as the set of skills a solution's steps use.
- **Case, harder case** (removed). Problems of one form that need different sets of skills are different
  skills.
- **Larger values** (removed). Covered by *form*: changing values never changes the form.
- **"Only about how the solution goes on"** (pinned). A step whose result no later step works on, and
  which only decides which step comes next or what a step works on.
- **Material, sources** (pinned). The outside sources collected in step 1; problems we write ourselves
  never make a step a skill.
- **Teaches** (removed). Replaced by "asks for as the whole answer of a problem".
- **Base** (pinned). A list written before skills are found: what every collected outside source treats
  as already known, by saying so or by setting problems for it only as review.
- **Goal** (removed). Scope stays with "What a DAG covers".
- **Kept:** problem, gives, asks for, solution, step, works on, produces, notation, skill: P already uses
  each in this sense.
