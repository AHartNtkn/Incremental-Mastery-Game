# 167. A skill is what one lesson teaches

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

## 2. What a skill must be, from the accepted text

The game's own rules fix the unit, independently of any outside list.

- **A skill is what one lesson teaches.** design.md: "Each lesson adds exactly one new skill on top of
  skills already mastered"; a lesson is one worked example, practice, then scored problems. P "Made for
  this skill": each problem "exercises what the skill adds". A skill is therefore the largest thing a
  learner holding the prerequisites can learn from one worked example, and the smallest thing whose
  problems can be posed on their own.
- **A step whose result only steers its method can't be posed so that it takes the skill to pass.**
  Deciding whether to carry has two outcomes; choosing which digits to add next has a few. Note 137 §2
  and note 145 §1 show that no posing of such a step holds a player without it under the bound in
  design.md ("at most 1 time in 10"), because its whole input is a few symbols. The fault is not in the
  posing: the step is not something a problem asks for. Posed inside its method, the same choice is
  tested by the method's result, whose answer space is large.
- **A step whose result means something outside its method is a skill.** Regrouping ten ones as one
  ten, finding a digit's place value, or comparing two numbers produce things of the subject that other
  methods and other problems use. These are the steps that a source may give exercises for on their own,
  and that the project lead's 11-24 method finds ("discrete isolated skills" with "exercises for those
  skills ... embedded into larger problems").
- **A case is its own skill when the method's worked example doesn't teach it.** P "It covers the whole
  skill" puts every case of a skill in its problems. A case that a learner who has followed the skill's
  one worked example still can't do needs a lesson of its own, so it is a skill after the method's
  (the target's "Rounding Up the Digit 9" is such a case). A case that only uses larger values, with
  nothing the worked example didn't show, is practice (note 164 §2).
- **A choice between methods is a skill; a choice inside one method is not.** The project lead's
  "recognition of the applicability of a particular move" (2026-11-24 20:48) is a skill where the
  options are skills of their own, since knowing each method does not teach when to use it. A choice
  among one method's cases is that method's own content, and picking each option is the same skill
  (note 77 §2 showed that a node holding one option is passed by always answering that option).
- **Edges come from the method, not from the problem around it.** "Doing B always involves doing A"
  (P, philosophy) holds when B's own method uses A in every case B covers. What produced B's inputs in a
  given problem is not part of doing B, since a problem can hand B its inputs.
- **The base is what the subject's own material expects before it starts.** The target course starts
  from an earlier course and teaches none of its facts. A base kept "as small as possible" makes the
  subject re-teach every earlier subject, and those earlier skills are a subject's own town in the long
  run (design.md, "The demo and the release").
- **Collecting covers the material.** "Which skills are included" already says every skill the
  material teaches must appear in some solution. That can only be met if collecting is checked against
  what the material teaches: its own chapters and sections, or, for a single text, its own parts. This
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

## 5. Proposed paragraphs

Each item gives the current wording that changes and its replacement. Text not quoted stays as it is.

**1. "What the search must produce"** (philosophy). Current first sentence: "Every skill a learner must
master to reach the subject's goal, each one something a learner can get wrong while doing everything
else in the problem right, with nothing left out and nothing taken as already known." Proposed:

> Every skill a learner must master to reach the subject's goal, with nothing left out and nothing taken
> as already known. A skill is one new thing a learner learns as a whole in one lesson, on top of skills
> already mastered.

**2. "Find skills by solving problems"** (philosophy). Current last three sentences: "Every step is a
candidate skill. A step is its own skill when some problem needs it at a point where the learner has
already learned everything else that problem uses. Two steps are one skill only when no problem could
ever need one without the other." Proposed:

> Every step belongs to a skill, but a step isn't a skill by itself. A step is its own skill when what it
> produces means something outside the method it's part of, so that a problem could ask for it alone. A
> step whose result only steers its method, such as deciding whether to carry or which digits to take
> next, is part of that method's skill.

**3. "Sources are evidence, nothing more"** (philosophy). Current last two sentences: "Most skills have
no name and no problem of their own in any source: they are the steps, choices and combinations that
named problems silently bundle. So a correct breakdown comes out far finer than any table of contents,
and a breakdown about the size of one has missed most of the skills." Proposed:

> Many skills have no common name in any source: they sit between the things a textbook names, such as a
> harder case of a method or choosing between two methods. So a correct breakdown is finer than a
> textbook's headings, but each skill is still a whole thing learned in one lesson, never one line of a
> method.

**4. "The graph"** (philosophy). Current first sentence: "A skill is anything a learner can get wrong on
its own: an operation, recognising that a move applies, choosing between moves, or doing several skills
together." Proposed:

> A skill is one thing learned as a whole in one lesson: a method, a case of a method that its worked
> example doesn't teach, recognising when a method applies, choosing between methods, or doing several
> skills together where that needs something beyond them.

**5. "Where the graph starts"** (philosophy). Current: "Anything in the base is never taught or checked,
so it is kept as small as possible: a step belongs there only if no player the subject is meant for could
plausibly fail it." Proposed:

> The base is what the subject's own material expects its learners to know before they start, such as an
> earlier course, and nothing more. Anything in the base is never taught or checked.

**6. New, after "When a combination is its own skill":**

> **When a case is its own skill.** A harder case of a method is a skill of its own when a learner who
> has learned the method from its worked example still couldn't do it, because it needs something that
> worked example doesn't show. Every other case is part of the method's skill, and its problems cover
> them all. The same method on larger values, needing nothing new, is practice.

**7. Step 1, one sentence added at the end:**

> Collecting covers everything the material teaches: each part of it that teaches something, such as a
> textbook's chapter or section, has problems collected for it. This only makes sure nothing is missed; a
> chapter still decides no skill.

**8. Step 3.** Current: "Group the steps of all the solutions by the skill each one uses, and count each
kind of choice between methods as a skill of its own. Two skills found this way are one skill only if it
can be shown that no problem could ever need one without the other. It isn't enough that none of the
collected problems separates them, because a problem outside the collection might. Every step of every
solution is then labelled with its skill." Proposed:

> Label every step of every solution with the skill it belongs to: its own skill if its result means
> something outside its method, and otherwise the skill of the method it is part of. A choice between
> methods that are skills of their own is a skill too, whichever method it picks.

**9. Naming rules 3 and 4.** Rule 3, current: "A choice is named by what is being decided and the option
picked. It's a step only where at least two options could actually be used at that point and the learner
has to pick one. Picking an option shows the learner knows it applies, not that they know the others
don't." Proposed:

> A choice between methods is named by what is being decided, not by the option picked. It's a step only
> where at least two options could actually be used at that point and the learner has to pick one. A
> choice inside one method isn't named on its own; it is part of that method.

Rule 4, "Finding the right pieces among others on the screen is a step of its own.", is removed.

**10. Step 4.** Current first three sentences: "Skill A comes before skill B when every use of B in the
solutions involves A. That means following a use of B back through the steps it builds on, as far as what
the problem gives, always passes through A. Only then is an edge drawn, and only once every collected
problem has been solved, since an unsolved one could show B used without A." Proposed:

> Skill A comes before skill B when B's own method uses A, in every case B covers. What made B's inputs
> in a particular problem doesn't count, because a problem could give B those inputs directly.
