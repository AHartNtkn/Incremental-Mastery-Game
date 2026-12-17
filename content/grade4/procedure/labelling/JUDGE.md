# Job 3: judging one question's solutions

This is the brief for one thread of job 3 (procedure/tasks.md, "Sorting steps into skills and connecting them") that
judges the solutions of one or more grade 4 questions named in its task. The repo is /home/user/Incremental-Mastery-Game;
paths below are from content/grade4/procedure/.

## Governing paragraphs

Read these in procedure/P.md and judge by them only:

- Step 3: "Problems that differ only in what they give", "Different methods and different questions", "A new method
  must differ from the nearest one", "When a combination is its own skill", "Which steps are skills", "Steps that
  recur together", "Each step's rule".
- Step 4: the sentence "Only the steps from B's inputs to B's result belong to B ...".
- procedure/solutions.py docstring for the labels.json fields; procedure/rules.py docstring for rules files.

## What you may open

- `labelling/show.py <question> [n]` prints the question's methods, their definitions and rules, and every solution
  grouped by method, form and shape. `divided/<problem>.<solution>.json` holds any solution in full.
- `labels.json`, `rules/`, `labelling/judged/`, procedure/ code.
- In `divided/` you may add or change only a step's `inputs` and `rule` fields, which exist for the rules: where a
  step you label with a skill has no `inputs`, or names them otherwise than that skill's rule does. Never change a
  step's `works_on`, `produces` or `answer`, or add or remove steps; a step division that looks wrong goes in your
  hand-back for job 2.
- Never open `domain/` directly (show.py gives the givens you need), nor any source headings, chapters or tags.
- Don't edit labels.json, dag.json or skills.json, and don't touch another question's rules or judged file: other
  threads run at the same time, and `labelling/judged.py apply` applies every judgment at the end.

## What to decide, for every solution of the question

1. **Its method.** Two solutions use the same method when they take the same steps, a step being identified by what it
   works on and what it produces. Doing one of the other skills a method uses a different way (by another method of
   that skill, by another skill that gives the same result from the same values, or by a group of steps that together
   do what that skill does) does not make a different method. A solution whose extra steps are what its values call
   for under the method is a variation of that method. A solution that takes different steps on values the nearest
   method handles with its own steps is another method. Decide by what the steps do on the values, never by how many
   solutions take a route. Use an existing method id when its steps match; merge methods that turn out to take the
   same steps; otherwise name a new method `<question>_<short name>`, define it under "skills" (takes and produces in
   the style of labels.json skills, our own words, no value or wording from a collected problem) and write
   `rules/<id>.py`. Solutions taking the same different route are one new method, not one each. Ids that were made by
   splitting on one other skill (`*_by_*`) were made by code that P no longer agrees with: keep one only if it is a
   method by the sentences above.
2. **Its result steps.** Where the solution goes on past its method's result (writing it another way, or doing more
   with it), list the steps that give the method's result. That later work is another skill used after the method,
   not part of it. A method's definition says what it produces as a value; if its produces names a written form that
   a step after the method's own work makes (such as "as a mixed number" or "as a number" after a rename), decide
   whether that form is part of the method's result or a rewrite after it, and reword the definition under "skills"
   if needed so it agrees with the result steps you choose.
3. **Gathering steps.** A step that only gathers, counts or puts in the order they fix the results of one skill on
   several inputs gets the label `gather`. Only a step that works out something more from them is a skill's step.
4. **Other labels**, only where a step's label is plainly wrong by the paragraphs above or the rules can't agree with
   it otherwise (`relabel`). A step that does what a listed skill does is labelled with that skill ("Steps that recur
   together"; the question's name where the skill has several methods), with its `inputs` named as that skill's rule
   names them; it is never given an own rule of the method just because its inputs are named otherwise.

## Rules

Every method of the question must have `rules/<method>.py` with a rule `result` whose inputs are named like the
problem's givens (copy the question's existing rules file). A method has own rules only if steps in its solutions are
labelled with its own name; each own step must agree with one. Where a method takes less than the question's other
methods (it works only on some values), give its `result` rule a `takes` predicate (procedure/rules.py). You may edit
or delete the rules files of your question's methods; delete the file of a method you merge away.

## Your file and the check

Write `labelling/judged/<question>.json` in the format the docstring of `labelling/judged.py` gives, with a decision
for every solution of the question (a decision may keep what is there). Then run

    python3 labelling/judged.py preview <question>

from content/grade4/procedure, and fix your decisions, labels or rules until it reports 0 disagreements.

## What you hand back

Per question: counts of solutions per method before and after, methods merged, new methods (with their definitions),
solutions given result steps, steps labelled gather, and every place where P's wording left you unable to decide,
quoting the sentence (also in "wording_gaps"). Keep it short.
