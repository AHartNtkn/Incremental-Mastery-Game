# Procedure P: identifying the skills and building a subject's items

## What the procedure is for

**The procedure.** This is how a subject's skills are found, so that the game can be built on them: the skill graph, and each skill's lessons and problems. Whoever builds a subject's content follows it. Its goal is every skill a learner needs for the subject, with nothing left out. Each step's output is what the next step works from.

**What the search must produce.** Every skill of the subject, from its base up, with nothing left out. A skill is identified by what it takes in and what it produces. A missing skill is never noticed by anyone. It just makes every lesson that needs it fail for a reason no lesson teaches. So completeness matters more than anything else here.

**What a DAG covers.** A DAG is built to cover a subject, such as a school course or the contents of a textbook. What belongs to a subject isn't sharply defined, and no rule settles it. The best guide is material described as being about that subject, especially problems for it shown with their full solutions. Most of the skills those solutions use should be fairly clear. Whoever builds the DAG has to make an honest effort to be thorough, including every skill the subject really involves and leaving out what isn't relevant to it.

**Reproducible.** Given the same problems and solutions, anyone following the procedure gets the same skills and the same graph.

**Methods don't assume what a skill looks like.** Skills come in many forms: a single operation, a choice between moves, several steps done together, and so on. Finding skills, writing their problems, grading answers and checking the results each use one method for every form of skill, with no special cases. If a method fails for some form, the method is fixed rather than given an exception.

## Step 1: collecting

**Step 1: collect worked solutions.** Gather every problem that the material written about the subject solves in full: the worked examples in textbooks and similar material, and any exercise or exam question whose full solution a source prints. Each problem is stored with where it came from, what it gives, what it asks for, and the source's solution. The source's answer format, such as multiple-choice options or a blank to fill in, isn't kept, because it's how the publisher marks the problem, not part of it. Each source's chapters and sections are used to check that no worked solution is missed. They are also used to find any part of the subject that the material teaches but solves no problem for. There, we write a problem and its worked solution ourselves, as a careful teacher would show it, and mark them as ours. Chapters and sections decide no skill.

**Hard problems step 4 asks for.** When the collected problems don't show whether one form of a skill's problems needs some other skill, step 1 writes a hard problem of that form and its worked solution, as a careful teacher would, and marks them as ours.

**Sources are evidence, nothing more.** An outside problem shows what the subject contains. Its name, chapter, standard, tags and answer format decide nothing, and it is never posed to a player. Neither is any problem collected to find skills, including ones we wrote ourselves. Many skills have no common name in any source. So skills are never read off a source's headings or names; they come from the solutions, by the rules of step 3.

**A source's story is presentation.** A source often poses its problem as a story or a question in words. Like its answer format, that is how the publisher poses the problem, not part of it. Step 1 stores what the problem gives and asks as the things themselves: the numbers, shapes, groups and relations the story describes. So no skill takes in a sentence, and none consists of reading one.

**Which skills are included.** A skill belongs to the subject when the material about the subject teaches it, even if other skills already solve the same problems. This holds for any taught method that other skills make redundant, such as a second method for the same task, a shortcut that works only on some problems, or a strategy that reshapes a problem into an easier one using its structure. Skills the material doesn't teach aren't sought out. Where a subject has little written material, the honest judgment described in "What a DAG covers" decides instead. Skills are found only from the worked solutions, so every skill the material teaches must be used in at least one of them. If the material teaches a skill that none of them uses, step 1 has us write a problem and its worked solution for it.

**Where the graph starts.** Each subject states what it assumes every player can already do before starting it, such as the arithmetic an algebra course expects. That is the base. It is written down as a list before any skills are found: what every collected outside source treats as already known, either by saying so or by setting problems for it only as review of earlier work. Anything in the base is never taught or checked, and its steps are never broken down further. Every other step belongs to a skill, even when it feels obvious.

## Step 2: dividing

**Step 2: divide each worked solution into its steps.** Each worked solution collected in step 1, ours included, is divided into the steps a student takes, by the rule below. Where a source does several steps in one line, or skips a step, each is written as a step of its own. The exception is a group of steps that together answer another collected problem: that group is one step, and its steps aren't written out again. Each step records what it works on (what the problem gives, or what earlier steps produced) and what it produces, written as the values, figures and relations involved, not in the source's words.

**One step, however it is written.** A solution may write one step on several lines, such as deciding to do something and then doing it. Those lines are one step. Lines are separate steps only where a learner could do one without the other.

**No circular solutions.** A problem's solution may not use a fact that can only be shown by first showing what the problem asks for, since that would assume the answer. A fact the problem itself gives is allowed. This holds for every way of solving the problem that the game accepts, not only the stored solution.

## Step 3: sorting

**Step 3: sort the steps into skills.** Label every step of every solution with the skill it belongs to, or with the base, by the rules below and the base written down in step 1. Skills the subject assumes every student already has are its starting point, not skills it teaches.

**Which steps are skills.** A step whose result no later step works on, and which only decides which step comes next or what a step works on, is never a skill of its own. Nor is an internal step of a method that isn't taught or practiced as a standalone skill of the subject (whether in the outside material or, where written material is sparse, by honest judgment of what the subject involves). Both belong to the skill whose solution directly contains them. Every other step uses a skill of its own, unless it is in the base.

**Steps that recur together.** A group of steps that recurs together across the solutions of different problems, always taking in the same kind of thing and producing the same kind of thing, is a candidate skill, even when no collected problem asks for its result whole. If it does what a listed skill does, the group is labelled as one step of that skill. For example, separating eggs, beating the whites and folding them into a batter recur together in many recipes, always taking eggs and a batter and producing a lighter batter, so that group is a skill even though no recipe is only that.

**Problems that differ only in what they give.** Two problems have the same form when one can be turned into the other by changing only the values of its givens, without adding or removing a given or writing one in a different notation. Two problems belong to one skill when they are the same except for the particular things they give, such as different values, a different figure or different positions, and they are solved by the same method. When different problems of the same form call for different extra steps or variations, they belong to one skill if all of those variations can be covered together in a single hard problem, and they are separate skills if they cannot. A simpler problem where some step of the skill is simply not needed is never a skill of its own.

**Different methods and different questions.** Two solutions use the same method when they take the same steps and use the same other skills. Doing one of those other skills a different way does not make a different method. Where one problem can be solved by two methods, each method is a separate skill. Choosing between them is a skill of its own only where other problems of the same form can be solved with just one of them. Problems that ask different questions, or write what they give in different ways, belong to one skill when the same method answers them all. They are separate skills when they need different methods. A problem whose answer is fixed by the results of one skill on several inputs, such as putting fractions in order, finding the greatest, or counting how many pass a test, belongs to that skill, unless getting from those results to the answer takes a step of its own.

**A new method must differ from the nearest one.** A solution gets a method of its own only if the nearest existing method, used on the same problem, would take different steps. If the nearest method would take the same steps, the solution uses that method, even when this problem's values make one of those steps need a skill the method's other problems didn't. For example, paying a bill by counting out notes from the largest down is one method, whether the bill needs two notes, five notes, or coins as well. Paying by handing over too much and counting back the change is a different method, because on the same bill it takes different steps.

**When a combination is its own skill.** Doing several skills together is a skill of its own only when it needs something beyond them, such as deciding how they fit together. A problem that just uses skills the player already has, one after another, with nothing extra, is practice of those skills, not a new skill. A method made only of skills the player already has is still a new skill if the player has to decide which skill to use next, and that decision is different in different problems of the same form. Telling the time is not a new skill: the player already reads an analog clock and reads a digital clock, and the kind of clock in front of them says which to use, so there is nothing to decide. Paying an exact amount with as few coins as possible is a new skill: the player already knows how to add each kind of coin, but every problem is just an amount to pay, and at each step the player must work out which coin to add next from what is still owed, which differs from amount to amount. If every problem uses the same skills in the same order, the method is just practice.

**A skill isn't one problem's quirk.** A step that only one collected problem needs, because of something unusual about that problem, is not a skill of the subject unless the subject's material teaches it in its own right. Steps like that are left out, and the problem's other steps still count for the skills they use.

**Naming the skill each step uses.** Step 3 groups steps by the skill each one uses, so everyone labelling steps has to name a step's skill the same way. Step 3 keeps a list of the subject's skills, each with what it takes in and what it produces, and labels every step with one skill from that list:

1. A skill is identified by what it takes in and produces, never by a caption or a description. What it takes in includes how large its values get, fixed to the power of ten that covers the largest values the material about the subject teaches it on, such as "a whole number up to 100"; every problem of the skill stays within that, ours included, and its component is built for all of it. Where several methods take in and produce the same things, each is also identified by the steps it takes. For example, going across town by bus and going by bike start and end at the same places, and are told apart by the steps each takes.
2. A fact that applies in different situations, each with its own conditions, is one skill per situation, because a learner can know one and not another. "A year is a leap year if it's divisible by 4 but not by 100, or if it's divisible by 400" is two skills.
3. A step that only decides which step comes next, or what a step works on, is named by what it decides, not by the option picked. It's a step only where at least two options could actually be used at that point and the learner has to pick one.
4. Reading something already shown on the screen isn't a step.

**Every skill can be done with pieces.** What a skill takes in and what it produces can each be shown as pieces on the screen, and doing the skill is a move on them that the interfaces' rules allow. The skill graph isn't finished while any skill fails this. When one does, a solution copied the source's presentation, and the fix is in the solutions, not in a special component.

## Step 4: connecting

**Step 4: connect the skills.** Skill A comes before skill B when A is necessary to do B: the solutions of B's hard problems, starting from what they give, require A under B's method, not merely when A happens to appear in some example problem (individual problems of B may still require extra skills of their own, which unlock those problems without adding edges to B). B's method requires A when, for every form of B's problems, the hard problem of that form needs A. One hard problem covers every variation among problems of one form, so it needs every skill that any problem of that form needs. A skill that only problems of some forms need, because of what else they state or how they write what they give or ask, is an extra of those problems and does not come before B. Where they use a result that several methods produce, only one of those methods comes before B: the one with the fewest skills before it. What produced B's inputs inside some larger collected problem doesn't count. Nothing else adds an edge: not teaching order, difficulty, relatedness or how a textbook explains B. Edges already implied by others aren't drawn: if A comes before B and B before C, no separate edge goes from A to C.

**When every form needs its own version of a step.** Sometimes every form of B's problems takes the same step, but what that step needs depends on the form, so each form uses a different skill for it and no one skill is needed by every form. Each of those skills is still an extra of its own form's problems. But B comes after one of them, the one with the fewest skills before it, so a learner never meets B before they can do that step in some form. For example, every load of laundry needs washing, but wool is washed by hand and cotton in the machine. Doing laundry comes after machine washing, the simpler of the two, and hand washing stays an extra of the wool loads.

**When a form's problems don't show what it needs.** Sometimes the problems of every other form of B use a skill A, but no collected problem of one form does. The collected problems then don't show whether that form's hard problem needs A. Step 4 reads the answer from a hard problem of that form written in step 1. If its solution uses A, A comes before B. If it doesn't, A is an extra of the other forms' problems.

**When the hard problem takes another method.** Sometimes the hard problem step 1 writes for one form of B can't be solved by B's method, and its solution takes another method that answers the same question. Then B's method doesn't reach that form. That form's problems belong to the method that solved its hard problem, and step 4 doesn't count them among B's forms. For example, biking works for most trips across town, but if the hardest trip of one kind, such as crossing the river at night, can only be made by bus, then trips of that kind belong to the bus, not the bike.

**The graph.** The graph has one node per skill, and its edges are the ones step 4 draws. It is a fact about the subject, worked out from its content before release, the same for everyone, and independent of how any skill is presented.

- *The graph is fixed for everyone.* Player data never changes it. Only each player's frontier and memory differ.

## Step 5: components

**Step 5: build each skill's components.** Each skill gets the reusable component or components in the shared library that represent its pieces and manipulations, never a ready-made problem and with no goal or answer of its own. A component follows these rules:

1. A move does exactly what the skill's rule does to whatever it's given. No legal move is blocked or judged right or wrong; it simply leaves whatever state it produces.
2. Nothing gives the answer away before the player moves. There are no drop targets that only accept the right piece, no colouring by correctness, no previews of results, and no layout or order chosen by the answer.
3. Anything the player must work out, such as which piece goes where, starts out not worked out.
4. If several designs follow these rules, use the one that guessing beats least often.

## A skill's problems

**A finite set we have seen.** Each skill has a finite, complete set of problems made for it. Every problem a player can ever be shown is in that set, and we have looked at every one before release. Nothing is posed that nobody has seen. How the set is made is up to us.

**Made for this skill.** Each problem has its own set of prerequisite skills: the skill's own, plus any others the problem's writer chose to use. It exercises what the skill adds to that set, nothing more.

**It must take the skill to pass.** Guessing and random moves must not reach a passing answer. Repeating the worked example's moves must not pass a problem either, unless repeating those moves on new values is exactly what the skill is. Neither may the well-known wrong ways of doing the skill. A wrong method often gives the right answer on some problems and only fails on others. So each problem is chosen so that the common wrong methods give a wrong answer on it. A problem that can be passed without the skill doesn't count as evidence, and it is changed.

**The problem writer is free.** Whoever writes a skill's problems can design each one however they see fit, as long as it meets the rules in this section. When a problem is too easy to pass without the skill, the fix is to redesign that problem. For example, it can be built so that getting it right takes several correct decisions rather than one. Every problem is still scored the same way: one problem, one result. How a problem is designed says nothing about the skill's component or the component library, and it's never a reason to change the skill graph, such as merging the skill into another.

**It covers the whole skill.** Each skill has a fixed initial practice sequence for its lesson that ramps from easy to medium to hard right after the worked example, and a pool of hard problems for all scored problems and reviews after that. Every hard problem exercises the whole skill on its own, so passing one shows mastery of all of it.

**Memory can't stand in for skill.** The set is large enough that when a problem comes back, the player is unlikely to remember its answer. A set that's too small is reported short.
