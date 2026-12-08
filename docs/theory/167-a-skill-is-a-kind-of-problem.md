# 167. A skill is a way of solving one kind of problem

**Status:** Claude's research (2026-12-08); answered, paragraphs proposed to the project lead, none accepted yet.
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

A definition through the lesson ("a skill is what one lesson teaches") is circular, since design.md
defines a lesson as teaching one skill. The criterion has to come from problems and their solutions.

- **A skill has problems of its own.** The project lead's method (2026-11-24 21:10): find a worked
  example, identify the "discrete isolated skills" in it, "and then for each of those, you need to find
  exercises for those skills". A skill is something there can be exercises for. Every title on the
  target list names one kind of problem ("Adding Three-Digit Numbers", "Rounding Up the Digit 9",
  "The Factors of a Number"), and the mastery-learning reference the project lead pointed to states a
  node as something the learner can do with a checkable outcome and sample problems
  (graph-standards §2). So a skill is a way of solving one kind of problem: problems that give the same
  kinds of things and ask for the same kind of result.
- **What a problem asks for.** "Something a problem could ask for" is unbounded: any number inside a
  solution (a carried digit, one digit of a sum) could be asked for in a contrived problem. The bound is
  the subject's material: a step is a skill of its own when the material asks for its result as the
  whole answer of a problem, or teaches it as something to do by itself. A step whose result is only
  about how its solution goes on (whether to carry, which digits to take next, which pieces the next step
  uses) is never one, even where some worksheet asks it; it belongs to the skill whose solution it steers.
  Notes 137 §2 and 145 §1 give the same line from the other side: such a step has a few possible
  results, and no posing of it alone holds a player without it under design.md's bound ("at most 1 time
  in 10"). Inside the solution it steers, it is tested by that solution's result.
- **When one kind of problem is several skills.** P already makes each way of solving a problem its own
  skill. Within one way, problems are one skill unless some of them need a skill the others don't; those
  are a skill of their own, after the simpler one, and telling the cases apart is part of the harder
  skill (otherwise "which case is this?" comes back as a node of its own). Rounding up a 9 needs regrouping, which other
  roundings don't, so it is its own skill, as on the target list. The same kind of problem on larger
  values that needs no further skill is the same skill (note 164 §2). The rule is recursive but well
  founded: it reads only which skills solutions use, down to the base.
- **Choices.** Choosing between ways of solving, where each way is a skill, is a skill: knowing each way
  does not teach when to use it (the project lead's "recognition of the applicability of a particular
  move", 2026-11-24 20:48; P "When a combination is its own skill"). A choice among one way's cases is
  part of that way, and picking each option is the same skill (note 77 §2 showed a node holding one
  option is passed by always answering that option).
- **Edges come from the way of solving, not from the problem around it.** "Doing B always involves doing
  A" (P, "How skills are found") holds when B's own way of solving uses A in every problem of B's kind.
  What produced B's inputs in a given problem is not part of doing B, since a problem can give B its
  inputs.
- **The base is what the subject's own material uses without teaching.** "Nothing taken as already
  known" has no floor: read literally it reaches counting, reading digits and holding a pencil. The
  target course starts from an earlier course and teaches none of its facts. A step is in the base when
  the material uses it without teaching it, or only reviews it from an earlier course; the base is
  written down as a list before skills are found, and its steps are never broken down. A base kept "as small as possible" makes the subject re-teach every earlier subject, and those earlier skills are a subject's own town in the long
  run (design.md, "The demo and the release").
- **Collecting covers the material.** "Which skills are included" already says every skill the material
  teaches must appear in some solution. That can only be met if collecting is checked against what the
  material teaches: its own chapters and sections, or, for a single text, its own parts. This needs no
  outside course.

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

Each paragraph was read as a literal-minded agent trying to satisfy its words while missing its point
would read it. "Closes" lists the failures that reading produces under the current or earlier wording,
which the proposed wording rules out.

**1. "What the search must produce", first sentence.** Current: "Every skill a learner must master to
reach the subject's goal, each one something a learner can get wrong while doing everything else in the
problem right, with nothing left out and nothing taken as already known."

> Every skill a learner must master to get from the subject's base to its goal, with nothing between them
> left out. A skill is a way of solving one kind of problem; "Find skills by solving problems" says how
> the kinds are told apart.

Closes: "nothing taken as already known" regressing to counting and reading digits; "can get wrong while
doing everything else right", which every step meets; "one kind of problem" left free to be any size.

**2. "Find skills by solving problems", last three sentences.** Current: "Every step is a candidate
skill. A step is its own skill when some problem needs it at a point where the learner has already
learned everything else that problem uses. Two steps are one skill only when no problem could ever need
one without the other."

> Every step of a solution is either in the base or belongs to a skill. A step is a skill of its own when
> the subject's material asks for its result as the whole answer of a problem, or teaches it as something
> to do by itself. A step whose result is only about how the solution goes on, such as whether to carry or
> which digits to take next, is never a skill of its own, even where some source asks it; it belongs to the
> skill whose solution it steers. Problems that give the same kinds of things, ask for the same kind of
> result, and whose solutions use the same skills are one skill. Where some of them use a skill the others
> don't, those are a skill of their own, and telling them apart from the simpler ones is part of it. Larger
> values that use no further skill are the same skill.

Closes: any number inside a solution (a carried digit, one digit of a sum) made a skill because some
contrived problem could ask for it; a worksheet's "does this need regrouping?" making a steering step a
skill; "one way of solving" split by line order or stretched to cover a whole strand; a "which case is
this?" node beside each harder case; a larger size with nothing new made a new skill.

**3. "Sources are evidence, nothing more", last two sentences.** Current: "Most skills have no name and
no problem of their own in any source: they are the steps, choices and combinations that named problems
silently bundle. So a correct breakdown comes out far finer than any table of contents, and a breakdown
about the size of one has missed most of the skills."

> Many skills have no common name in any source, such as a harder case that uses one more skill, or
> choosing between two ways of solving. So skills are never read off a source's headings or names; they
> come from the solutions, by the rules in "Find skills by solving problems".

Closes: "far finer than any table of contents" taken as a size target that rewards fragments; a count of
headings used as a floor or ceiling; "never one line of a solution" rejecting a skill that is one line.

**4. "The graph", first sentence.** Current: "A skill is anything a learner can get wrong on its own: an
operation, recognising that a move applies, choosing between moves, or doing several skills together."

> A skill is a way of solving one kind of problem, found by the rules in "Find skills by solving
> problems". Choosing between ways of solving is a skill of its own only where the subject's material
> teaches more than one way for problems of one kind and the learner has to pick.

Closes: a "recognise when this applies" node made for every skill (the shape of Book I's 102 pick nodes);
a choice node wherever some other method could in theory be used; a second definition of a skill that
drifts from paragraph 2. Doing several skills together stays governed by "When a combination is its own
skill".

**5. "Where the graph starts".** Current: "Each subject states what it assumes every player can already
do before starting it, such as reading its notation or counting. That is the base. Anything in the base is
never taught or checked, so it is kept as small as possible: a step belongs there only if no player the
subject is meant for could plausibly fail it. Everything else is a skill, even when it feels obvious."

> Each subject states what it assumes every player can already do before starting it, such as reading its
> notation or counting. That is the base. It is written down as a list before any skills are found. A step
> belongs there when the subject's material uses it without teaching it, or only reviews it from an
> earlier course. Anything in the base is never taught or checked, and its steps are never broken down
> further. Everything else is a skill, even when it feels obvious.

Closes: a base shrunk toward nothing, so grade 4 re-teaches counting and single-digit facts; each thread
guessing what players "could plausibly fail"; a base chosen after the graph to make it look right; a base
step broken into smaller steps.

**6. Step 1, one sentence added at the end.**

> Collecting covers every kind of exercise and worked example in the sources that teach the subject, not
> only in tests; a source's chapters and sections are used to check that none is missed, and decide no
> skill.

Closes: collecting from tests alone (grade 4's two state tests), so strands that tests don't pose have no
problem and no skill; one problem per chapter standing in for a chapter that teaches several things.

**7. Step 3.** Current: "Group the steps of all the solutions by the skill each one uses, and count each
kind of choice between methods as a skill of its own. Two skills found this way are one skill only if it
can be shown that no problem could ever need one without the other. It isn't enough that none of the
collected problems separates them, because a problem outside the collection might. Every step of every
solution is then labelled with its skill."

> Label every step of every solution with the skill it belongs to, or with the base, by the rules in "Find
> skills by solving problems" and "Where the graph starts".

Closes: step 3 restating the size rule in its own words, so the two drift apart (they did: step 3's
merge test is the one paragraph 2 replaces).

**8. Naming rules 3 and 4.** Rule 3, current: "A choice is named by what is being decided and the option
picked. It's a step only where at least two options could actually be used at that point and the learner
has to pick one. Picking an option shows the learner knows it applies, not that they know the others
don't."

> A choice between skills is named by what is being decided, not by the option picked. It's a step only
> where at least two options could actually be used at that point and the learner has to pick one. A
> choice among the cases of one skill isn't named on its own; it is part of that skill.

Rule 4, "Finding the right pieces among others on the screen is a step of its own.", is removed.

Closes: one node per option picked (55 in grade 4); a node for choosing each step's inputs (143 in grade
4, 59 in Book I); a skill's cases relabelled "methods" so the choice between them comes back.

**9. Step 4, first three sentences.** Current: "Skill A comes before skill B when every use of B in the
solutions involves A. That means following a use of B back through the steps it builds on, as far as what
the problem gives, always passes through A. Only then is an edge drawn, and only once every collected
problem has been solved, since an unsolved one could show B used without A."

> Skill A comes before skill B when solving B's problems, from what they give, uses A. What produced B's
> inputs inside some larger collected problem doesn't count.

Closes: edges copied from whatever came earlier in the collected problems (a place-value step with 14
prerequisites, two of them options of a fraction choice); edges dropped on the argument that "a problem
could give B anything directly", since what B's problems give is fixed by B's kind.

**What paragraph 2 does to sizes.** Math Academy's five addition topics that differ only in the number of
digits use the same skills, so paragraph 2 makes them one skill; a case such as rounding up a 9, which
uses regrouping, stays its own skill as on their list.
