# 164. What size a skill is

**Status:** answered (Claude, 2026-12-08); §6's paragraphs for P await the project lead's approval.
Governs: how a skill graph is made and judged (P), and so grade 4's redo.

**The question.** The project lead names Math Academy's public course lists as the target for what a skill
is: its 4th grade course has 140 topics, each a whole task done one way, such as adding numbers of a given
size, or a method with a named model ("... using area models"), with a case split out where it is harder
(rounding up a 9). Grade 4's graph has 285 nodes: 142 single steps, such as a decision whether to carry or
the step that adds the carried ten, and 143 steps of finding the pieces a step uses. Does a skill of a
topic's kind and size conflict with accepted text, or did the graph come out step-sized because of how P
was applied?

## 1. The accepted text

- **(S1)** "Every step is a candidate skill. A step is its own skill when some problem needs it at a point
  where the learner has already learned everything else that problem uses. Two steps are one skill only
  when no problem could ever need one without the other." (P, how skills are found)
- **(S2)** "A skill is anything a learner can get wrong on its own: an operation, recognising that a move
  applies, choosing between moves, or doing several skills together." (P, the graph)
- **(S3)** Step 3: each kind of choice between methods is a skill of its own; naming rule 3, "A choice ...
  is a step only where at least two options could actually be used at that point and the learner has to
  pick one"; rule 4, "Finding the right pieces among others on the screen is a step of its own."
- **(S4)** "Doing several skills together is a skill of its own only when it needs something beyond them."
- **(S5)** "Made for this skill. Each problem has its own set of prerequisite skills: the skill's own, plus
  any others the problem's writer chose to use. It exercises what the skill adds to that set."
- **(S6)** "How a problem is designed ... is never a reason to change the skill graph, such as merging the
  skill into another." (P, the problem writer is free)
- **(S7)** "Each lesson adds exactly one new skill on top of skills already mastered." (design.md)
- **(S8)** "Every skill can be done with pieces" (P), and "Every drag is one step" (interfaces).

## 2. A topic is a skill posed as its smallest whole task

A topic, given the topics before it, asks for one new thing inside a whole task. That is S7 and S5
together: a skill is what the lesson adds, and its problems are whole tasks that need it, using any
skills already held. The topic's title names the task in which the new thing is first needed. So the
kind of unit the target asks for is the one S1, S5 and S7 already describe; what differs is the size of
"one new thing", and that comes from what counts as one step.

## 3. Where the graph came out smaller than the text asks

**A decision and the action it picks are one step (S1, S3, S8).** Grade 4's solutions were written as
lines on paper, where a decision ("carry") and its action (writing the carried ten) are two lines, and
each line became a step. Written as actions on pieces, taking the action is the choice: the option taken
is the action the player does. S3 rule 3 still holds, since the learner has to pick among actions. S1
then gives one skill: in every problem the decision is needed exactly where its action is. The 32
decision and card-choice nodes are of this kind. This is not merging skills (S6 is about the problem
writer, and S1 is the rule that says when two steps are one skill): the paper form had split one step in
two.

**Story readings.** The 17 situation readings and the other steps that take a sentence are removed by P's
"A source's story is presentation"; what each situation means is found again as actions on pieces.

**Steps from one kind of collected problem.** Some steps exist because the sample held a particular kind
of problem (grade 4's digit-card puzzles). P's "Which skills are included" decides them when the skill
side is redone: a step stays when the subject's material teaches it.

## 4. Where the text and the target differ

**Finding the pieces.** S3 rule 4 makes finding the right pieces among others a step, and S1 makes it a
skill whenever a problem needs it with everything else held: finding what to add is never needed without
adding, but adding is needed without finding, so the two are separate. Topics have no such unit. Under the
accepted text these skills stay, one per kind of step whose pieces must be found among others.

**Size with nothing new.** A topic that only makes the numbers larger, with no new action and no new case
of an action, is practice under S4, not a skill. Where a larger size brings a case the learner can get
wrong on its own, S2 and naming rule 2 (one skill per situation) give it a skill of its own, as the topics
split out their harder cases.

## 5. What the redo does

1. Strip each collected problem's story (P, step 1).
2. Write each solution as actions on pieces, a decision being the action it picks (S8).
3. Apply S1 to those steps. Decisions join their actions; finding-the-pieces steps stay; a larger size is
   a skill only where it brings a new case.

With §6's paragraphs, the graph that results has skills of the target's kind, each posed as the smallest whole task that needs
it, and more of them than the topic list wherever S1 or S3 rule 4 separates what a topic teaches at once.

## 6. What P lacks

P's rules let a graph of 285 step-sized nodes through, so its standards for making and judging a graph
miss what §§2-4 found. Proposed for P, "Philosophy: how skills are found":

> **A skill is taught as a whole task.** Each skill is taught and tested as a whole task the learner does
> from start to finish, done one way. What makes it a new skill is the one thing it adds to tasks the
> learner can already do, and it is named for the task, not for the step it adds.

> **A new skill is a new way to go wrong.** A task becomes a new skill where it gets harder in a way the
> learner hasn't met before: a new action, a new case of one, or a new way of fitting actions together.
> The same task done more times or on bigger values, with nothing new to get wrong, is practice.

> **One action is one step, however it is written.** A written method may spread one action over several
> lines, such as deciding to do something and then doing it. Those lines are one step. Steps are split
> only where a learner could do one part without the other.

> **A skill isn't one problem's quirk.** A step that only one collected problem needs, because of something
> unusual about that problem, is not a skill of the subject unless the subject's material teaches it in its
> own right. That problem is then left out as outside the subject.

A comparison with published course outlines is not a standard: most subjects the game is meant for have
none. Checked against P: they agree with "Find skills by solving problems" (every step is still a candidate,
and the second paragraph says which candidates are new), "When a combination is its own skill" (which
covers combining; the second paragraph covers scaling), "Which skills are included", and naming rules 3
and 4; the fourth sharpens "Which skills are included" for a step only one problem needs, and agrees with
"What a DAG covers", which leaves out what isn't relevant to the subject (a choice is still a step, taken as the action it picks). "A source's story is presentation"
already says a word problem is its skill in a setting, so no paragraph repeats it.
