# 172. What the skill side has to hand over so a skill can be built

**Status:** settled (Claude, 2026-12-16). Parts 1 and 2 of §3 are in P and tasks.md, in the project lead's
wording; part 3 was dropped (§5). This note holds the reasoning only and governs nothing.

**The question.** The making side builds a skill's component and problems from its definition alone
(procedure/tasks.md, "What passes between the two groups"). What must the definition carry so that a component
can be checked against the skill's own method, its result can be built to, and its problems can be worked and
replayed?

## 1. What happened

After the grade 4 graph was rebuilt under the current P, every one of its 327 definitions has an empty
`own_steps`. Each states what the skill takes and produces in words, and nothing else about its method.

- **No rule for a step.** P step 5, rule 1 says "A move does exactly what the skill's rule does", but no step of
  P writes a skill's rule down. Every maker of the last round had to invent one, and the judge
  (`component_brief.py judge`) had nothing to check it against, so nothing on the making side could tell whether a
  component practises the skill's own method (interfaces/README.md, "The interfaces"). (An earlier draft said the
  kept component's step differs from the solutions'; it doesn't, and that claim was wrong.)
- **No shape for the result.** Each given's kind is written by code from the problems' forms, but a result is
  only a sentence. Makers chose its structure themselves.
- **No worked solutions on new givens.** The packager replays each problem's worked solution on the component and
  measures guessing from the rules of its own steps (`package_library.ts`). A worked solution on givens the
  writer chose needs the method worked step by step by rule, so with no rules there is no `solve` handoff, no
  problem can be added (`problem_brief.py add`), and every skill reports "no problems".

## 2. The cause

All three come from one omission. P step 2 records each step's result as a sentence with values in it, and P
step 3 names a skill by what it takes and produces. Nowhere does P ask for a step to be stated as a rule that
can be applied to values nobody has seen. The earlier pipeline had such rules (a step library, judged by
`construct.judge`), and the judge, the route search and the packager still expect them; the current P never
asked for them, so the rebuild didn't produce them.

The making side can't supply them. A rule is a fact about the taught method, and only the skill side sees the
solutions it is read from (AGENTS.md, "Keep out of view what the work must not depend on").

## 3. The fix, in three parts

1. **Each step's rule (P step 3).** Every kind of step that is a skill's own gets a rule: what it produces from
   what it works on, exact enough that anyone applying it to the same values gets the same result, or the same
   verdict where several results are right. It holds for every value the skill takes, and it must give the
   recorded result of every step labelled with it. That last condition is also a check on labelling: steps no
   one rule fits don't use one skill.
2. **Results as values (P step 2, and the definition's "produces").** Each step's result is written in the same
   notation as the problem's givens, so a tool can run a rule against it, and code can read each skill's result
   kind from its answer steps the way it already reads each given's kind.
3. **The method on any givens (P, "A skill's problems").** A skill's method, built from its step rules and the
   methods of the skills it contains, is worked on any givens the skill takes by a tool on the skill side, and
   must reproduce each collected solution of that skill. Each problem's worked solution comes from that tool,
   never by hand; the writer sees only its output, as `problem_brief.py` already arranges.

Writing the problems themselves stays job 5, content work that runs only with the project lead's permission.

## 4. Why this is a step worth adding (AGENTS.md, "Adding a step to the work")

1. **The failure.** Section 1: no component's moves can be checked against the skill's method, and no problem
   can be worked or replayed.
2. **Why it can't be prevented another way.** The rule is read from the collected solutions, which the making
   side must never see; no tool on the making side can recover it.
3. **Why the step catches it, at a lower cost.** A rule is written once per kind of step on the skill side and
   checked by a tool against every step already labelled with it. Without it, every maker of every skill invents
   a rule nobody can check.
4. **Removal test.** Part 1's labelling check is removed if, over the first 20 skills given rules, it finds no
   step labelled with a skill whose rule doesn't fit it.

## 5. What was settled

- **Part 3 dropped.** Worked solutions belong to problems; skills are read from them, not the other way round. A
  tool that works a skill's method on new givens is not a step of P.
- **No step order.** A method is the set of its kinds of step and which works on which one's result; the order a
  solution lists them in means nothing beyond that. procedure/dag.py compares methods by that shape.
- **Rules don't fix move size.** A skill's rules say what it does, not how finely a component's moves divide the
  work (P step 3, "Each step's rule"); the maker brief checks agreement, not step-for-step moves.
- **Removal test.** Not met: over the grade 4 run (9,329 steps of 391 skills), the rule check found 430 steps
  that disagree, almost all mislabels or faulty divisions. Their recurring causes became the step 1, 2 and 3
  sentences added the same day.
