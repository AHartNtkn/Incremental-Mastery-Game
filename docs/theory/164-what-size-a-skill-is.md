# 164. What size a skill is

**Status:** applied (Claude, 2026-12-08): §4's two paragraphs are in P, approved by the project lead.
Governs: how a skill graph is made and judged (P), and so grade 4's redo.

**The question.** The project lead names Math Academy's public course lists as the target for what a skill
is. Its 4th grade course has 140 topics. Each topic's problems are whole problems solved one way, such as
adding numbers of a given size, or a method with a named model, with a case split out where it is harder
(rounding up a 9). Grade 4's graph has 285 nodes: 142 single steps, such as deciding whether to carry and,
separately, writing the carried ten, and 143 steps of finding the pieces a step uses. Why did P's rules
give skills so much smaller than the target, and what must P add?

## 1. The accepted text

- **(S1)** "Every step is a candidate skill. A step is its own skill when some problem needs it at a point
  where the learner has already learned everything else that problem uses. Two steps are one skill only
  when no problem could ever need one without the other." (P, how skills are found)
- **(S2)** "A skill is anything a learner can get wrong on its own." (P, the graph)
- **(S3)** P step 2: a solution writes "every step a student actually takes"; "A choice records the
  options and what about the problem decides between them." Naming rule 3: "A choice is named by what is
  being decided and the option picked. It's a step only where at least two options could actually be
  used." Rule 4: "Finding the right pieces among others on the screen is a step of its own."
- **(S4)** "When a combination is its own skill": doing several skills together is a skill only when it
  needs something beyond them; otherwise it is practice.
- **(S5)** "Made for this skill": each problem uses the skill and any others its writer chose, and
  "exercises what the skill adds to that set".
- **(S6)** "Each lesson adds exactly one new skill on top of skills already mastered." (design.md)

## 2. What already matches the target

A topic's problems are whole problems that need one new thing on top of earlier topics. S5 and S6 say the
same: a skill is what its lesson adds, and its problems are whole problems that use it with earlier
skills. A topic that only makes the numbers larger, with nothing new to get wrong, has no step that S1
could make a skill, so P already treats it as practice; a larger size that brings a new case is a new
step under naming rule 2 (one skill per situation). P's text needs nothing for these.

## 3. What P let through

**One step written on several lines.** Grade 4's solutions were written line by line on paper, where
deciding to carry and writing the carried ten are two lines, and S3 made each line a step: the choice
(rule 3) and then the writing. Nothing in P says that a choice and what it chooses to do are one step.
In every problem the choice "carry" is followed by carrying, and carrying is never done without that
choice, so a learner can never do one without the other. The 32 decision and card-choice nodes split
in this way.

**A step from one problem's quirk.** Some steps exist because the sample held one unusual kind of problem
(grade 4's digit-card puzzles). "Which skills are included" admits a skill "when the material about the
subject teaches it", and a source that solves one such puzzle can be read as teaching its steps, so P lets
them through.

**Story readings.** Removed by P's "A source's story is presentation".

**Finding the pieces.** S3 rule 4 and S1 make finding the right pieces among others a skill for each kind
of step: finding what to add is never needed without adding, but adding is needed without finding. The
target has no such unit; the accepted text keeps it.

## 4. What P must add

> **One step, however it is written.** A solution may write one step on several lines, such as deciding
> to do something and then doing it. Those lines are one step. Lines are separate steps only where a
> learner could do one without the other.

> **A skill isn't one problem's quirk.** A step that only one collected problem needs, because of something
> unusual about that problem, is not a skill of the subject unless the subject's material teaches it in its
> own right. Steps like that are left out, and the problem's other steps still count for the skills they use.

Checked against P: the first agrees with S1 (it decides what counts as one step before S1 is applied)
and with naming rule 3 (a choice is still a step, named by the option picked, and includes doing what it
picks). The second sharpens "Which skills are included" for a step only one problem needs; the problem's
other steps still count, so no skill is lost with it.

## 5. What the redo does

1. Strip each collected problem's story (P, step 1).
2. Write each solution so that each step is one thing the learner does with the pieces, a choice together
   with what it chooses to do.
3. Apply S1 to those steps; leave out steps that only one unusual problem needs.
