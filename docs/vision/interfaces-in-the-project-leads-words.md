# Lessons, problems, interfaces and puzzles, in the project lead's words

This is the governing statement of how the game's skill interfaces,
lessons, tests, worked examples and puzzles are meant to work. Every
point is the project lead's own words, quoted with the date (UTC) and where he said
it. Sources: `understanding/project-lead-chat-verbatim.md` and
`project-lead-threads-verbatim.md` in the project folder (his messages to
2026-11-30, read in full on 2026-12-01 for this file) and his project-chat
messages of 2026-12-01. Anything built for interfaces, items, lessons,
tests, walkthroughs or puzzles must follow this file. Where a decision,
note or procedure says otherwise, this file wins and the other text is
wrong (decision 2026-12-01 "Items are playgrounds, not replays of one
stored method").

Written because the project lead asked for it: "You might also benefit from
reviewing what I've said on the topic before, and codifying the philosophy
around how these things should be designed into somewhere permanent
instead of just acknowledging it and moving on" (2026-12-01 20:13).

## 1. An item is a playground, not a replay

The core statement (2026-12-01 20:13, project chat):

> the original design intent for the interfaces for the various lessons is
> that there was like a library of reusable Dragology components, which
> would be used for the creation of all of the skill tests and lessons, as
> well as those components being used for the puzzles. It was never
> supposed to be the case that every lesson or skill only has one
> solution. In the sense that you have to replay exactly a particular set
> of steps, and if you don't replay those steps, it's wrong. That's
> actually really, really bad for developing intuition. Like you want a
> general playground, which is restricted in such a way that you're pushed
> to do the right thing. You're not supposed to have a bunch of guardrails
> there. In particular, the students should 100% be able to shoot
> themselves in the foot, which is why we have an undo button, right? The
> student should not be docked for making a wrong step. They should be
> docked, I guess, if they make the problem literally impossible to solve,
> but we don't necessarily need to even judge that, right? The student can
> figure out how to judge that themselves. And eventually, the amount of
> time they'll take will be so high that it will be considered hard
> regardless of whether or not they eventually solve it.

> I'm suspecting that it was this kind of textbook philosophy where
> there's exactly one right answer and then anything that deviates from
> that is bad, or it's graded in such a way that when you show your work,
> it has to be a specific set of steps and anything else is considered
> wrong. Like, that's completely, not only is that just like shitty
> pedagogy, that goes against the philosophy that I myself have
> articulated across all of these sessions.

What follows from it, stated as he states it:

- **One library of components.** Every skill's lessons, every test and
  every puzzle are built from the same reusable drag components.
- **Many solutions.** Any way of reaching a correct end state counts. No
  item has "the" sequence of steps.
- **Restriction, not guardrails.** The item pushes toward the right thing
  by what it offers (which components, which givens, how they are laid
  out), never by refusing moves.
- **The student may shoot themselves in the foot.** Wrong moves are made,
  kept and seen; undo is how the student recovers.
- **No docking for a wrong step.** What is judged is the end state. The
  cost of a wrong move is the time it takes, and time is what grades
  difficulty (§5).
- **The student judges a dead end.** The game need not detect an
  impossible state.

## 2. Declarative dragging is the interface for everything

> One of the things I'd like to investigate is the usage of declarative
> dragging for the creation of intuitive visual interfaces for skill tests.
> So declarative dragging is a library as well as a theoretical framework
> for designing very simple interfaces. And I think it has a lot of
> potential to being a kind of unified way of creating simple interfaces
> across different questions. (2026-11-24 20:48)

> That's good! The demos are promising, and I'm comfortable adopting
> declarative dragging interfaces as the default interface, and especially
> tracking wasted or unproductive moves + time spent against mastery.
> (2026-11-24 22:13)

Wasted and unproductive moves are *tracked against mastery*: recorded,
and counted through the time they cost (§5), not refused.

> "Writing one real problem" this requires tight integration with the
> declarative dragging interfaces. These must be developed to act as ideal
> teaching aids for each of the skills. (2026-11-25 01:12)

Whether a step is dragged or typed is not his call: "The actual answer
should come from some objective assessment of how to best convey the
actual skill in question" (2026-11-25 18:45).

## 3. The interface never does a skill's work, and skills nest

> if there's a skill somewhere corresponding to a particular step, then
> that skill should actually be used rather than being automated. It's
> very important. ... There's a certain sense in which the fraction
> reduction applet, whatever that looks like, would be embedded inside
> the linear equation solving applet. And it may be useful to create a
> sort of broad framework to actually implement that consistently and
> coherently. That way we aren't scrambling to figure out what looks
> reasonable anew every single time. (2026-11-24 23:02)

The component that carries a skill is the same component wherever the
skill is used, inside other skills and inside puzzles. The player
performs every step a skill covers; the interface does only what no skill
covers.

## 4. The intended solution is a guide the student walks, at their own pace

> I think it makes sense to have a kind of annotation system that would
> guide the correct or intended solution. And in fact, we want this in
> general because if the player gets a problem wrong, we want to be able
> to correct them and say, this is how you were supposed to solve that.
> And I think having this integrated into the interface as like a
> step-by-step guide that allows the player, it tells the player, hey,
> move this over here, do this over here, step by step, allowing them to
> walk through the explanation at their own pace. ... this would be used
> both for the initial explanation for how to do certain problems, as well
> as explanations for the correct solutions of failed problems. ... this
> could be used as a sort of rough test to ensure that the problem is
> actually solvable. ... you can mark them as being non-instructional so
> that when the player fails, they're not tediously told how to reduce
> fractions or any other steps. Instead, it focuses specifically on those
> salient steps that are relevant to the problem. (2026-11-24 23:16)

> I think it's important that the annotations direct the player to do
> specific moves rather than playing automatically. That way, it requires
> active participation in order for the explanation itself to proceed.
> (2026-11-24 23:17)

> if the player encounters a skill that they've already mastered, they can
> quickly go through the instructions by actually just solving it very
> quickly. And if we observe that they're solving it so quickly that they
> must not have actually read the instructions and then we can conclude
> that they're actually pretty good at the skill (2026-11-24 23:18)

> When a failure is being explained, there's a delay between steps.
> Doesn't make sense. ... The delay also has no indicator, making the
> appearance of a step always a surprise to the player. This is annoying
> and feels condescending. (2026-11-26 16:01)

So the stored worked solution has one job in play: it is *the intended
solution*, walked as a guide (first explanation, correction after a
failure, proof the problem is solvable, the par for timing). It is one
solution among the many an item accepts, not the definition of the item.
The answer-only guide he rejected ("Write 66. ... This does not reflect
the reasoning required to solve the problem", 2026-11-25 16:25) was a
complaint about the guide, not a request that the interface accept only
the guide's steps.

## 5. Grading: the end state, time against par, and undo

> the speed and the efficiency with which a player does a particular
> lesson should be used to calculate how well they did, mapping onto
> analogs of, easy, medium, and hard Anki ratings. ... it should scale
> relative to the expected amount of time that going through the intended
> solution should take. So each step should take a certain amount of
> time ... And then the sum of that across all of the different steps
> should be basically like the par time for the player. If they get
> within a small multiple of that, or better, it's considered easy for
> them. And then there's a scale for medium and hard past that. ... the
> usage of undo, I guess, wouldn't undo the amount of time that's taken so
> far. So the need for an undo would immediately suggest that it's harder
> purely by virtue of taking more time. So the calculation doesn't need to
> be that complicated. (2026-12-01 19:07)

> a redo button for lessons and problems in general, I think is actually
> justified. (same message; "redo" here is the undo button)

> because the interface knows what part is being used at any given time,
> we can detect which skill the player is slow on, potentially. And so if
> the player is, is slow on a particular skill or fails a particular
> skill, we can actually identify which part, we can distribute blame
> across the different skill interfaces, indicating which things the
> player is actually weak on. (2026-11-24 23:21)

Read together with §1: an attempt passes or fails on its end state. How
well it went is its time against the intended solution's par. Credit and
blame go to the skill whose component was in use: time spent in a
component is that skill's time, and a failed end state is blamed on the
components that produced it. Wrong moves are never counted one by one.

## 6. Tries and failure

> I think it actually does make sense to end a lesson after a certain
> amount of tries. Forcing the player to wait for another lesson. I'm not
> entirely sure what the best thing to do here is, but we can copy what
> Math Academy does. I do think it's actually a bad idea to give a player
> infinite retries, allowing them to build up maximum frustration.
> (2026-12-01 19:02)

With §1, a "try" is an attempt at a problem judged by its end state, not
a single move: moves are never refused, so there is nothing per move to
count.

> I don't think a retry should repeat the same problem. (2026-12-02 03:00)

> For the look back, I guess it can be fine. The question is how it would
> be accessed. I guess there could be a button in the problem-solving
> interface. (2026-12-02 03:01, on looking back at the worked example
> while practising)

> if you fail a particular lesson, that should act as negative assignment
> for sub-skills as well. (2026-12-01 19:02)

## 7. Problems: hands-on, not textbook

> Textbook-style word problems are likely suboptimal and unambitious (and
> I'm also against textbooks style problems where they can be avoided for
> regular skills). (2026-11-24 20:00)

> There is a deeper issue. The problem is a textbook style word problem.
> (2026-11-25 16:53)

> "No procedure says how a sampled problem becomes a hands-on game task
> instead of a prose exercise." this is its own research topic.
> (2026-11-25 17:09)

> I suggest 10 or so per skill, with the selected one being random? It's
> also conceivable that some problems for a skill can have prerequisites
> the skill doesn't itself have, and these enter the pool of possible
> problems when its prerequisites are met. (2026-11-24 19:55)

> it *should* be possible for there to exist different problems with
> different dragging interface constructions for the *same skill*.
> Further, some of those example problems can use prerequisites that
> aren't required for the skill itself; in such a case, the problems are
> locked until those additional prerequisites are met. This is a *design
> option* for problem creators. It is explicitly NOT a constraint that
> each skill uses the same interface for all example problems (though
> there will generally be a component associated specifically with the
> skill; how that's used in the problems can vary). In any case, there's a
> set of prerequisites for each problem (this may be larger than the set
> for the skill itself), and the skill exercises what the skill ads to
> that set, nothing more. (2026-12-07 00:16)

## 8. Puzzles are built from the same components

> I think it probably would make sense to complete the full mastery DAG so
> that we have a complete kit of declarative dragging interfaces for all
> of the skills. And then that gives us the ingredients that we can use to
> design the actual problems. And then we could take a kind of
> Zachtronics-like approach ... they make lots and lots, sometimes
> hundreds of different puzzles. They play them, and they see, which ones
> require the most interesting thought ... The standards really are the
> collection of puzzles as a whole rather than individual ones.
> (2026-11-26 19:35)

> we do want the puzzles to become handwork per topic ... designed with
> the care and standards that a problem in a Zach-like game, a good one,
> actually has. ... The puzzles are more complicated, much more
> complicated than the actual skill problems themselves (2026-11-26 19:32)

> you can try solving the puzzles according to various different metrics.
> You can optimize the number of moves, or minimize the number of unique
> moves, or something like that. ... exactly what these metrics might be
> might vary from domain to domain, so we can keep them open. And also, we
> can actually have that be part of the API for these problem games.
> (2026-11-26 19:38)

A puzzle needs the components to run a skill on whatever values the
player makes. A component that can only replay a stored problem cannot
host a puzzle, which is a second proof that items must not be replays.

On the library, 2026-12-06 (project chat and thread):

> On a related note, the structure of the project at least as I've
> described it previously, was that you are supposed to make a library of
> reusable components, and the puzzles and the skills use those reusable
> components. Were those reusable components, was that library actually
> developed for 4th grade? (2026-12-06 23:12)

> "a puzzle needs no component the skills don't already have." that's not
> necessarily the case. A puzzle should never have anything that would be
> a true skill, but it could have connective tissue or decorations that
> don't appear in skills, required to make a larger puzzle. I don't want to
> ban the addition of non-skill components that may aid constructing
> problems. (2026-12-06 23:24)

> Approved. (2026-12-06 23:29, of the reworded puzzle sentence)

## 9. The common-sense test

> There definitely does need to be a kind of common sense step for the
> skill interactable reviews that just basically says, look at it. Is this
> actually acceptable? Would you be proud of this? (2026-11-26 20:17)

## How to use this file

Before building or changing any interface, item, lesson, test, guide or
puzzle, read this file and check the work against each section. A
mechanism that refuses a move, counts a wrong move against the player,
accepts only one stored sequence, or plays a step for the player
contradicts it and is a defect, whatever note or decision introduced it.
