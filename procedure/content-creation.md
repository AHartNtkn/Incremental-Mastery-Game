# Game content creation

**Game content creation.** This is the process that turns a skill DAG into what the player sees and uses, including the problems for each skill. Its input is the finished DAG. It is wholly separate from DAG creation: the player never uses the CHR program or its domain.

## Components

**Step 5: build each skill's components.** Each skill gets the reusable component or components in the shared library that represent its pieces and manipulations, never a ready-made problem and with no goal or answer of its own. A component follows these rules:

1. A move does exactly what the skill's rule does to whatever it's given. No legal move is blocked or judged right or wrong; it simply leaves whatever state it produces.
2. Nothing gives the answer away before the player moves. There are no drop targets that only accept the right piece, no colouring by correctness, no previews of results, and no layout or order chosen by the answer.
3. Anything the player must work out, such as which piece goes where, starts out not worked out.
4. If several designs follow these rules, use the one that guessing beats least often.

## A skill's problems

**A finite set we have seen.** Each skill has a finite, complete set of problems made for it. Every problem a player can ever be shown is in that set, and we have looked at every one before release. Nothing is posed that nobody has seen. How the set is made is up to us.

**Made for this skill.** Every problem for a skill must use that skill. Any other skill it uses must come earlier in the DAG, because the player hasn't learned the later ones yet. DAG creation checks this by running the program on the problem and seeing which skills it uses.

**Enough problems.** A skill needs enough problems to practice on. Sometimes it has too few, because most problems that use it also use a skill that isn't before it. DAG creation then puts that other skill before it. The player unlocks the skill later, and those problems become usable.

**It must take the skill to pass.** Guessing and random moves must not reach a passing answer. Repeating the worked example's moves must not pass a problem either, unless repeating those moves on new values is exactly what the skill is. Neither may the well-known wrong ways of doing the skill. A wrong method often gives the right answer on some problems and only fails on others. So each problem is chosen so that the common wrong methods give a wrong answer on it. A problem that can be passed without the skill doesn't count as evidence, and it is changed.

**The problem writer is free.** Whoever writes a skill's problems can design each one however they see fit, as long as it meets the rules in this section. When a problem is too easy to pass without the skill, the fix is to redesign that problem. For example, it can be built so that getting it right takes several correct decisions rather than one. Every problem is still scored the same way: one problem, one result. How a problem is designed says nothing about the skill's component or the component library, and it's never a reason to change the skill graph, such as merging the skill into another.

**It covers the whole skill.** Each skill has a fixed initial practice sequence for its lesson that ramps from easy to medium to hard right after the worked example, and a pool of hard problems for all scored problems and reviews after that. Every hard problem exercises the whole skill on its own, so passing one shows mastery of all of it.

**Memory can't stand in for skill.** The set is large enough that when a problem comes back, the player is unlikely to remember its answer. A set that's too small is reported short.
