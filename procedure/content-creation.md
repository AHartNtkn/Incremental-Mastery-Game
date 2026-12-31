# Game content creation

**Game content creation.** This is the process that turns a skill DAG into what the player sees and uses, including the problems for each skill. Its input is the finished DAG and, for walkthrough text, traces of the program. It is wholly separate from DAG creation: the player never uses the subject's CHR program. A little of its domain may be shown where that helps the player, such as a walkthrough drawing the places where symbols can go and marking the ones the current step uses.

**What the CHR rules are for.** Each skill in the DAG comes with the CHR rules that define it. Content creators use the rules to settle exactly what the skill is, because its name can be read in more than one way. The rules can also serve as broad inspiration, but apart from walkthrough text they are not to be copied. They were written so that a program could be decomposed, not to be shown to a player. The best way to present a skill may look nothing like its rules.

**Walkthrough text can come from the program.** A walkthrough's text may be generated from a trace, which is a record of the subject's CHR program solving that problem step by step. The trace gives what each step does. Why it does it comes from meanings the subject supplies, kept apart from the program: what each given in a problem stands for, and, for each kind of step, what the step does to those meanings and how to say it. The program is never written or changed to make its walkthroughs read better, because it exists to be decomposed into skills. When the text reads badly, the meanings or the way of saying them are changed instead.

**Methods don't assume what a skill looks like.** Skills come in many forms: a single operation, a choice between moves, several steps done together, and so on. Writing problems, grading answers and checking the results each use one method for every form of skill, with no special cases. If a method fails for some form, the method is fixed rather than given an exception.

**Components and problems are made together.** A skill's components and its problems are designed, built and revised at the same time, by makers who work together. Making the problems shows what is wrong with the components, and changing the components changes which problems are possible. So neither is finished first and handed over to the other. Both may be revised many times, and neither is final until they work well together.

**Working isn't enough.** A component or problem is kept only when a playtester says a player would enjoy it even if nothing were being tested. Fixing every fault a playtester lists doesn't make a dull piece good. When a piece works but is dull, its maker starts again from a different idea instead of polishing the one it has. If the new idea is no better, the better of the two is kept and reported as falling short. This is on trial: it's dropped if the first ten pieces remade this way come out no better.

## Components

**Components.** A component is something on the screen that the player moves or changes to do a skill. Every skill gets one or more components. They are kept in a shared library, `interfaces/`, so that different problems and skills can use the same ones. A component is not a problem: it has no goal or answer of its own. It follows these rules:

1. A move does exactly what the skill does, to whatever it's given. No legal move is blocked or judged right or wrong. It simply leaves whatever state it produces.
2. Nothing gives the answer away before the player moves. There are no drop targets that only accept the right piece, no colouring by correctness, no previews of results, and no layout or order chosen by the answer.
3. Anything the player must work out, such as which piece goes where, starts out not worked out.
4. If several designs follow these rules, use the one that guessing beats least often.

## A skill's problems

**A finite set we have seen.** Each skill has a finite, complete set of problems made for it. Every problem a player can ever be shown is in that set, and we have looked at every one before release. Nothing is posed that nobody has seen. How the set is made is up to us.

**Made for this skill.** Every problem for a skill must use that skill. Any other skill it uses must come earlier in the DAG, because the player hasn't learned the later ones yet.

**Each problem has its own idea.** Every problem is built around something about the skill that is worth noticing, and the player notices it by solving the problem. The maker can say in one sentence what that is, and no other problem for the skill has the same answer. Problems that differ only in their values share one idea, so only the best of them is kept. An easy problem can have a small idea, but it still has one.

**Enough problems.** A skill needs enough problems to practice on. Sometimes it has too few, because most problems that use it also use another skill that doesn't come earlier in the DAG. The game then waits to unlock the skill until the player has learned that other skill too, and those problems can be used. This doesn't change the DAG.

**It must take the skill to pass.** Guessing and random moves must not reach a passing answer. Repeating the worked example's moves must not pass a problem either, unless repeating those moves on new values is exactly what the skill is. Neither may the well-known wrong ways of doing the skill. A wrong method often gives the right answer on some problems and only fails on others. So each problem is chosen so that the common wrong methods give a wrong answer on it. A problem that can be passed without the skill doesn't count as evidence, and it is changed.

**The problem writer is free.** Whoever writes a skill's problems can design each one however they see fit, as long as it meets the rules in this section. When a problem is too easy to pass without the skill, the fix is to redesign that problem. For example, it can be built so that getting it right takes several correct decisions rather than one. Every problem is still scored the same way: one problem, one result. When making a problem shows that a component is wrong or missing something, the component is changed. The DAG isn't: a problem's design is never a reason to change it, such as by merging the skill into another.

**It covers the whole skill.** Each skill has one easy problem and one medium problem for its lesson, and a pool of hard problems for the rest of the lesson and all reviews. Every hard problem exercises the whole skill on its own, so passing one shows mastery of all of it.

**Memory can't stand in for skill.** The set is large enough that when a problem comes back, the player is unlikely to remember its answer. A set that's too small is reported short.
