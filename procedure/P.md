# Procedure P: identifying the skills and building a subject's items

## How skills are found

**What the search must produce.** Every skill of the subject, from its base up, with nothing left out. A skill is identified by what it takes in and what it produces; "Which steps are skills" says which steps use a skill of their own, and "Problems that differ only in what they give" and "Different methods and different questions" say when problems share one. A missing skill is never noticed by anyone. It just makes every lesson that needs it fail for a reason no lesson teaches. So completeness matters more than anything else here.

**Find skills by solving problems.** Skills are found from the worked solutions collected in step 1, divided into their steps in step 2.

**Which steps are skills.** A step whose result no later step works on, and which only decides which step comes next or what a step works on, is never a skill of its own. Nor is a step whose result no outside source asks for as the whole answer of a problem, whether or not that source solves the problem. Both belong to the skill whose solution directly contains them. Every other step uses a skill of its own, unless it is in the base.

**Problems that differ only in what they give.** Two problems have the same form when one can be turned into the other by changing only the values of its givens, without adding or removing a given or writing one in a different notation. Two problems belong to one skill when they are the same except for the particular things they give, such as different values, a different figure or different positions, and they are solved by the same method. What a problem gives can make it need an extra step that other problems don't. Those problems are cases of the skill, and its problems must include every case. A case is a skill of its own only when the sources teach its extra step separately and set exercises just for it. A case where a step is simply not needed is never a skill of its own.

**Different methods and different questions.** Where one problem can be solved by two methods, each method is a separate skill. Problems that ask different questions, or write what they give in different ways, belong to one skill when the same method answers them all. They are separate skills when they need different methods. Putting several answers in order, or picking one out of many, is a skill of its own only when it needs something beyond the skills it uses.

**Sources are evidence, nothing more.** An outside problem shows what the subject contains. Its name, chapter, standard, tags and answer format decide nothing, and it is never posed to a player. Neither is any problem collected to find skills, including ones we wrote ourselves. Many skills have no common name in any source. So skills are never read off a source's headings or names; they come from the solutions, by the rules in "Which steps are skills", "Problems that differ only in what they give" and "Different methods and different questions".

**A source's story is presentation.** A source often poses its problem as a story or a question in words. Like its answer format, that is how the publisher poses the problem, not part of it. Step 1 stores what the problem gives and asks as the things themselves: the numbers, shapes, groups and relations the story describes. So no skill takes in a sentence, and none consists of reading one.

**Every skill can be done with pieces.** What a skill takes in and what it produces can each be shown as pieces on the screen, and doing the skill is a move on them that the interfaces' rules allow. The skill graph isn't finished while any skill fails this. When one does, a solution copied the source's presentation, and the fix is in the solutions, not in a special component.

**One step, however it is written.** A solution may write one step on several lines, such as deciding to do something and then doing it. Those lines are one step. Lines are separate steps only where a learner could do one without the other.

**A skill isn't one problem's quirk.** A step that only one collected problem needs, because of something unusual about that problem, is not a skill of the subject unless the subject's material teaches it in its own right. Steps like that are left out, and the problem's other steps still count for the skills they use.

**Edges come from the same solutions.** A comes before B when doing B always involves doing A. A skill is one way of doing something: where a problem can be solved in different ways, each way is a separate skill with its own edges. Nothing else adds an edge: not teaching order, difficulty, relatedness or how a textbook explains B.

**Reproducible.** Given the same problems and solutions, anyone following the procedure gets the same skills and the same graph.

**Where the graph starts.** Each subject states what it assumes every player can already do before starting it, such as the arithmetic an algebra course expects. That is the base. It is written down as a list before any skills are found: what every collected outside source treats as already known, either by saying so or by setting problems for it only as review of earlier work. Anything in the base is never taught or checked, and its steps are never broken down further. Every other step belongs to a skill, even when it feels obvious.

**The graph.** A skill is identified by what it takes in and what it produces, and found by the rules in "Which steps are skills", "Problems that differ only in what they give" and "Different methods and different questions". Where one problem can be solved with different sets of skills, choosing between them is a skill of its own only where other problems of the same form can be solved with just one of them. The graph has one node per skill, and an edge from A to B when doing B always involves doing A. It is a fact about the subject, worked out from its content before release, the same for everyone, and independent of how any skill is presented.

- *The graph is fixed for everyone.* Player data never changes it. Only each player's frontier and memory differ.

## A skill's problems

**A finite set we have seen.** Each skill has a finite, complete set of problems made for it. Every problem a player can ever be shown is in that set, and we have looked at every one before release. Nothing is posed that nobody has seen. How the set is made is up to us.

**Made for this skill.** Each problem has its own set of prerequisite skills: the skill's own, plus any others the problem's writer chose to use. It exercises what the skill adds to that set, nothing more.

**It must take the skill to pass.** Guessing and random moves must not reach a passing answer. Repeating the worked example's moves must not pass a problem either, unless repeating those moves on new values is exactly what the skill is. Neither may the well-known wrong ways of doing the skill. A wrong method often gives the right answer on some problems and only fails on others. So each problem is chosen so that the common wrong methods give a wrong answer on it. A problem that can be passed without the skill doesn't count as evidence, and it is changed.

**The problem writer is free.** Whoever writes a skill's problems can design each one however they see fit, as long as it meets the rules in this section. When a problem is too easy to pass without the skill, the fix is to redesign that problem. For example, it can be built so that getting it right takes several correct decisions rather than one. Every problem is still scored the same way: one problem, one result. How a problem is designed says nothing about the skill's component or the component library, and it's never a reason to change the skill graph, such as merging the skill into another.

**It covers the whole skill.** Across the set, every case the skill includes appears, so passing them means being able to do all of it.

**Memory can't stand in for skill.** The set is large enough that when a problem comes back, the player is unlikely to remember its answer. A set that's too small is reported short.


## What a DAG covers

**What a DAG covers.** A DAG is built to cover a subject, such as fourth-grade math or Book I of Euclid. What belongs to a subject isn't sharply defined, and no rule settles it. The best guide is material described as being about that subject, especially problems for it shown with their full solutions. Most of the skills those solutions use should be fairly clear. Whoever builds the DAG has to make an honest effort to be thorough, including every skill the subject really involves and leaving out what isn't relevant to it.

## Methods don't assume what a skill looks like

**Methods don't assume what a skill looks like.** Skills come in many forms: a single operation, a choice between moves, several steps done together, and so on. Finding skills, writing their problems, grading answers and checking the results each use one method for every form of skill, with no special cases. If a method fails for some form, the method is fixed rather than given an exception.

## When a combination is its own skill

**When a combination is its own skill.** Doing several skills together is a skill of its own only when it needs something beyond them, such as deciding how they fit together. A problem that just uses skills the player already has, one after another, with nothing extra, is practice of those skills, not a new skill.

## The procedure

**The procedure.** This is how a subject's skills are found, so that the game can be built on them: the skill graph, and each skill's lessons and problems. Whoever builds a subject's content follows it. Its goal is the one in "What the search must produce": every skill a learner needs for the subject, with nothing left out. Each step's output is what the next step works from.

**Step 1: collect worked solutions.** Gather every problem that the material written about the subject solves in full: the worked examples in textbooks and similar material, and any exercise or exam question whose full solution a source prints. Each problem is stored with where it came from, what it gives, what it asks for, and the source's solution. The source's answer format, such as multiple-choice options or a blank to fill in, isn't kept, because it's how the publisher marks the problem, not part of it. Each source's chapters and sections are used to check that no worked solution is missed. They are also used to find any part of the subject that the material teaches but solves no problem for. There, we write a problem and its worked solution ourselves, as a careful teacher would show it, and mark them as ours. Chapters and sections decide no skill.

**Step 2: divide each worked solution into its steps.** Each worked solution collected in step 1, ours included, is divided into the steps a student takes, by "One step, however it is written". Where a source does several steps in one line, or skips a step, each is written as a step of its own. The exception is a group of steps that together answer another collected problem: that group is one step, and its steps aren't written out again. Each step records what it works on (what the problem gives, or what earlier steps produced) and what it produces, written as the values, figures and relations involved, not in the source's words.

**Which skills are included.** A skill belongs to the subject when the material about the subject teaches it, even if other skills already solve the same problems. A digit-sum test for divisibility by three is a skill of a course that teaches it, though long division answers the same question. Skills the material doesn't teach aren't sought out. Where a subject has little written material, the honest judgment described in "What a DAG covers" decides instead. Skills are found only from the worked solutions, so every skill the material teaches must be used in at least one of them. If the material teaches a skill that none of them uses, step 1 has us write a problem and its worked solution for it.

**Step 3: sort the steps into skills.** Label every step of every solution with the skill it belongs to, or with the base, by the rules in "Which steps are skills", "Problems that differ only in what they give", "Different methods and different questions" and "Where the graph starts". Skills the subject assumes every student already has are its starting point, not skills it teaches.

**Naming the skill each step uses.** Step 3 groups steps by the skill each one uses, so everyone writing solutions has to name a step's skill the same way. The subject publishes a list of the skills its solutions use, each with what it takes in and what it produces, and every step names one skill from that list:

1. A skill is identified by what it takes in and produces, never by a caption or a description.
2. A fact that applies in different situations, each with its own conditions, is one skill per situation, because a learner can know one and not another. "A year is a leap year if it's divisible by 4 but not by 100, or if it's divisible by 400" is two skills.
3. A step that only decides which step comes next, or what a step works on, is named by what it decides, not by the option picked. It's a step only where at least two options could actually be used at that point and the learner has to pick one.
4. Several skills used together as one move are named by the full sequence they stand for.
5. Reading something already shown on the screen isn't a step.

**Step 4: connect the skills.** Skill A comes before skill B when the solutions of B's problems, starting from what they give, use A. What produced B's inputs inside some larger collected problem doesn't count. Nothing else adds an edge. If a use of B can't actually be carried out without A, but its solution shows no A step, that solution is missing a step, and the fix is to add that step, not the edge. Edges already implied by others aren't drawn: if A comes before B and B before C, no separate edge goes from A to C.

**Step 5: build each skill's component.** Each skill gets a component in the shared library: the piece on the screen that the player drags to carry out the skill. The component follows these rules:

1. A move does exactly what the skill's rule does to whatever it's given. A wrong move isn't blocked; it shows its own wrong result.
2. Nothing gives the answer away before the player moves. There are no drop targets that only accept the right piece, no colouring by correctness, no previews of results, and no layout or order chosen by the answer.
3. Anything the player must work out, such as which piece goes where, starts out not worked out.
4. If several designs follow these rules, use the one that guessing beats least often.

**No circular solutions.** A problem's solution may not use a fact that can only be shown by first showing what the problem asks for, since that would assume the answer. A fact the problem itself gives is allowed. This holds for every way of solving the problem that the game accepts, not only the stored solution.
