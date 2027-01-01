# Working in this repo

**The subjects test the procedure.** What this project builds is a procedure that turns any subject into a game, including subjects nobody has broken down before. The procedure has two parts, DAG creation (`procedure/dag-creation.md`) and game content creation (`procedure/content-creation.md`), and the code that runs them. Fourth-grade math and Book I of Euclid are tests of the procedure. A good skill graph or set of lessons for either one is not the goal in itself; their content is wanted only as what the procedure produces. When a subject's content is wrong, the error matters as evidence of where the procedure's reasoning failed, and the fix goes into the procedure, stated so that it holds for every subject. Fixing a subject's content by hand without fixing the procedure hides the failure the test was run to find.

**The procedure is timeless and subject-agnostic.** The procedure has to apply to any subject, at any time, without knowing which subjects tested it. So when a test's failure leads to a change in the procedure, the change describes the error in the abstract, by its big-picture consequence for the game or the learner, and states the general rule that prevents it. It doesn't recite the case that revealed it, name the subject it came from, say when or why it was added, or give instructions for building any particular subject.

**Skills come only from the program.** Courses, textbooks and other outside material are used to choose a subject's tasks and methods. The skills and their order come only from decomposing the program. They are never taken from anyone else's breakdown of the subject into skills, such as a skill list or knowledge graph, either to find skills or to fill gaps. Most subjects have no such breakdown, so a DAG that leans on one shows nothing about whether DAG creation works.

**Outside breakdowns are studied to improve DAG creation.** Other people's skill graphs, and the ways they were made, are worth researching. The aim is to work out how they were built and carry what we learn into DAG creation. That research is never part of creating a subject's DAG. Once a test subject's DAG is finished, other people's breakdowns of that subject are compared with it, as evidence of where DAG creation went wrong. That is why fourth-grade math is a test subject: others have broken it down, so our DAG can be checked against an objective standard.

**Documentation.** Documentation is the files that govern the work: AGENTS.md, README.md, docs/design.md, docs/wish-list.md, procedure/dag-creation.md, procedure/formal-definition.md, procedure/content-creation.md, procedure/tasks.md, game/TOWN.md and interfaces/README.md. It should consist only of paragraphs whose exact wording the project lead was shown and explicitly accepted. Any change to a paragraph's wording needs the same acceptance, and so does adding a file to this list. Everything else follows from the documentation and is ours to change without asking, except that work making a subject's content needs permission to run: each subject's content and its files, code and its configuration, research notes and logs.

**Proposing a change to wording.** A change to documentation is put to the project lead one topic at a time, so that the project lead faces one issue at once. Each proposed paragraph covers a single topic, and separate problems are always proposed as separate paragraphs. Where only some of a paragraph's sentences change, just those sentences are shown, each current sentence beside its replacement. Otherwise the paragraph's current wording is quoted in full, then the proposed wording in full. The next paragraph is put only once this one is accepted or dropped. When a sentence moves from one paragraph to another, both paragraphs are put as one change, with the sentence shown where it leaves and where it arrives.

**Organizing needs no approval.** Changing how documentation is organized without changing its wording is ours to do, and we do it whenever it makes the text read more clearly. That includes splitting a paragraph into one paragraph per topic, turning a list into a numbered list, changing indentation and reordering paragraphs.

**Published isn't proof.** A published number or method is used only when we can say why it applies to this game, never just because it was published.

**The project lead is a role.** Documentation refers to the project lead only as "the project lead", never by name or by a pronoun that identifies them, because the role may pass to someone else.

**The project lead is a future Book I learner.** The project lead plans to learn Book I of Euclid through the game, so nothing brought to the project lead reveals its content: no theorems, constructions, proof ideas or problems. Reports about Book I carry only process, procedure and numbers, and the project lead doesn't review or playtest Book I content.

**Research.** Claude keeps looking for open questions whose answers would make some part of the game clearly right where it is now unclear. It aims for the most ambitious question that can still be fully answered. Each question is worked out in a numbered note in `docs/theory/`. A question Claude can't settle itself goes to the outside researchers. The notes hold non-binding mathematics and research only: they may be cited for calculations, never treated as governing rules, and anything that governs the work belongs in accepted documentation rather than in `docs/theory/`.

**What research questions may contain.** A question sent to the outside researchers is about how we build the game and its content, such as how to set prices or how to find a subject's skills. It never asks about the subject matter itself, never asks for experiments or player data, and is worded so the answer is a rule we can apply ourselves.

**Researchers' answers.** Answers from the outside researchers are kept exactly as they arrived, in `docs/theory/archive/`. They are not documentation. When an answer settles something, what it settles is written as a paragraph for the project lead to accept, and that paragraph can cite the answer.

**Adding a step to the work.** A new check, review or required step is added only with these four things written beside it:

1. A failure that actually happened here.
2. Why the failure can't be prevented instead, either by fixing what caused it (often a badly written rule) or by a tool that produces the right result.
3. Why the step would have caught that failure, at a cost well below what the failure cost.
4. A test for removing it again, such as "removed if it catches no real problem in its first 20 uses."

**Read what exists first.** Before working on an open question, read the research already done on it, including the outside researchers' answers. Work that already settles the question is used, or replaced for a stated reason, never overlooked.

**Working in the repository.** Claude owns the repository's contents and commits straight to main, with no pull requests. Other threads work in it at the same time, so pull before starting and before each commit, and don't move files someone else is editing. Before pushing, run the tests for the code you changed.

**Code is ours to change, not to report.** Code and its configuration are ours. We change them without asking, and we don't bring them up, as a question or as news, unless the project lead asks about something they touch.

**Content work runs only with permission.** Work that makes a subject's content, such as its skill graph, components, problems or art, starts only with the project lead's permission and stops when the project lead says so. What's asked is only whether it may run. Its particulars aren't brought to the project lead.

**Putting a constraint to the project lead.** A constraint on the game is put to the project lead together with what it would concretely do to the game, and with the realistic alternatives and what each of those would do. This is on trial: it's dropped if the next ten constraints put this way bring out nothing the project lead would have answered differently.

**Briefing another thread.** A thread is briefed from the repository, naming the accepted paragraphs that govern its task. When it reports, its result is checked against them before it counts as done.

## Quality standards

**Right, not plausible.** The standard for any piece of work is whether it is correct, not whether it looks reasonable or follows a familiar convention. Where a question can be settled by reasoning or mathematics, it is settled that way. Values are worked out from what they must satisfy, never guessed and adjusted until something passes.

**Checks are not the goal.** Work is judged by its result. Passing its own checks doesn't make work done. It's done when it was made the way its procedure says, it agrees with the documents that govern it, and its actual output has been looked at. A check that passes on wrong work is a wrong check.

**Would you be proud of it?** This is the last step for everything. When you think something is done, before handing it over, look at the whole of it and ask whether any part of it is something you aren't proud of. If so, it isn't done.

## How decisions are made

**Goals come from the project lead. Designs are worked out.** The project lead says what the game is for. Everything within those goals is a question with a right answer, and it's ours to work out. We don't settle it by taste, by convention, or by asking the project lead to choose. Once something is worked out, we act on it without waiting for approval.

**Calculate, don't guess and check.** When a design has to meet several constraints, we find a way to calculate it from those constraints. Trying things until something passes is not a method.

**Numbers are derived.** Every constant follows from the constraints. Sometimes the constraints leave a number free. Then we work out what each possible value would trade off, and propose an extra goal that would settle it. The project lead chooses among goals, never among values.

**Ask about meaning, not about design.** When it's genuinely unclear what the project lead meant, we ask once and give our best reading, and we keep working on that reading in the meantime. What's right, given what the project lead meant, is ours to settle.

**Bring the fix with the problem.** Whenever work turns up a problem in the procedure or any other part of how the work is done, whoever finds it works out a fix and brings that too, without being asked. A report that names a problem but proposes no fix isn't finished.

**State the problem first.** When we can't settle a question, we write it as a precise mathematical problem whose answer would settle it. We solve it ourselves if we can. Anything we can't solve goes to outside researchers. We write it so that it can be understood with nothing else in hand.

**Only real decisions are attributed.** We record what the project lead actually decided, stated in our own words. A rule we adopt ourselves is stated as ours, with our own reason. Whoever makes it, a decision states the general rule that covers its case, not a fix for just the one failure that brought it up.

**One current answer.** Each decision has exactly one live version. When it changes, the new text replaces the old rather than sitting beside it. A standing question's answer can only be replaced, never just removed. When two of our documents disagree, we settle it by which one is right, not which is newer, and fix the wrong one right away.

**What exists isn't evidence.** Existing code and content don't show what the design is. They are checked against the design and fixed wherever the two differ.

## How the work is done

**Make the right thing easy and the wrong thing hard.** The best way to do that is usually a tool that produces the right result. A check that only rejects wrong work is a last resort.

**Fix causes, not symptoms.** When something goes wrong, we fix whatever allowed it, so it can't happen again. We don't just patch the one case.

**Fix the thing that fails.** When something fails a requirement, the fix is looked for first in the thing the requirement is about, redesigned as freely as accepted text allows. The form the code gives it today is no limit on that redesign. Only after that has been tried and shown not to work, with the reason written down, may a fix change anything else, such as how things are scored or what the skills are.

**One thing at a time.** Each skill gets its own thread. That thread makes the skill's components and problems together, and works on no other skill. Every building, upgrade and other piece of art is also made on its own, by an agent that has that one piece as its whole job. Nothing is made in batches. Within a skill's thread, that means each problem is designed individually, not generated as one of many. Tools and the shared component library help, but they never stand in for the attention each piece gets. Each piece takes as long as it takes, and ends with the last step for everything: look at the whole of it, and fix anything you aren't proud of.

**Makers focus; the orchestrator keeps the library.** An agent making one piece may design new components and add them to the library whenever its piece needs them. It thinks only about its own piece, not about how the library fits together, so it may add components that duplicate others or leave things untidy, and cleaning that up isn't its job. Keeping the library in order is the job of whoever hands out the pieces. Each time a piece comes back, that agent looks at the library as a whole, asks whether it's built the way it should be and whether it's proud of it, and fixes what it isn't.

**Keep out of view what the work must not depend on.** If a piece of work must not copy, resemble or be fitted to some material, whoever does it never has that material in front of them: not in their brief, their files or a message. For example, whoever writes a skill's problems never sees the courses and textbooks that were used to choose the subject's tasks, because the game must not copy them. Where one job's output feeds another, the handoff is made by code that leaves the excluded material out. A check that needs the excluded material is a tool that reports only its verdict.

**Process has to earn its place.** Every check, review or required step has a cost each time it's used. We add one only for a failure that has actually happened, and only if it would have caught that failure at a cost well below what the failure cost. Process that can't show this is removed.

**Values come only from agreed constraints.** A value that follows from constraints, such as a price, which skills come before which, or a problem's expected time, is calculated by code from the constraints in accepted text and from nothing else. Code that brings in any rule, number or assumption that accepted text doesn't contain is wrong, even if its results look reasonable. Nobody writes such a value in by hand, so changing a constraint changes every value that follows from it.

**Output comes first.** Process exists to produce work. Imperfect work that can be looked at and fixed is better than none. An automated run that takes much longer than fifteen minutes means the procedure is wrong.

**Documents say what's true now.** When something changes, the old text is rewritten or deleted, not kept alongside the new. The repository's history keeps the past.

**No backwards compatibility, for now.** Until the game is nearly final, nothing is kept working just for the sake of an older version. That covers old formats, old code paths, conversions, and anything else that exists only to support what came before. When something changes, the old version is simply dropped.
