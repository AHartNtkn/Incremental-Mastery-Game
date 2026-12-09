# Content creation: the jobs, what each may see, and how threads are split

**What this file is.** This file lists the jobs that make a subject's content, says what each job may and may not see, and lays out the threads so those limits hold. Procedure P says how each job is done. This file says who does it, and with what in front of them.

**The two sides.** A subject's work has two sides. The skill side finds the skills: it collects worked solutions, divides them into steps, sorts the steps into skills and connects them (P steps 1 to 4). Everything it handles comes from outside material, or is written by us where that material solves no problem, and the game never poses or imitates any of it. The making side builds what the player sees: components, problems, puzzles, buildings and art. Nothing from the skill side's collected problems or solutions ever reaches the making side.

**What crosses between them.** The making side gets only the skill graph and each skill's definition: what the skill takes in, what it produces, and which skills it contains. These are written out by code that leaves out every number and every piece of wording from the collected problems. When the making side finds a definition wrong, it reports which skill and why, never a problem. Whether a new problem matches a collected one is decided by a tool that answers only yes or no.

**The jobs.**

1. *Collecting worked solutions* (P step 1). Sees the outside material, and writes our own problem and solution where it solves none.
2. *Dividing worked solutions into steps* (P step 2). Sees the collected problems and their solutions, but not where each came from.
3. *Sorting steps into skills and connecting them* (P steps 3 and 4). Sees the divided solutions. Whether some source sets a problem whose whole answer is a given result, or sets exercises just for a case, it learns from a tool that answers only yes or no.
4. *Building one skill's component* (P step 5). Sees the skill's definition and the component library. Never sees the collected problems or solutions.
5. *Writing one problem for one skill.* Sees the skill's definition and those of the skills it contains, the component library, and the skill's problems written so far. Never sees the collected problems or solutions.
6. *Finding one skill's wrong methods.* Sees the skill's definition and those of the skills it contains, and the research literature. Never sees the collected problems or solutions, nor the skill's problems. Writes the wrong ways of doing the skill that research on learners documents as common, each with its source, as a rule a tool can run on any problem.
7. *Designing one puzzle.* Sees the finished component library and the skill definitions. Never sees any skill's problems, so a puzzle can't turn into a dressed-up exercise.
8. *Playing one puzzle before it's kept.* Sees it only as a player would, never its stored solutions or best scores.
9. *Making one building, one upgrade or one piece of art.* Sees the town so far and the skill the piece stands for.

**The threads.** For each subject, the coordinator starts one thread for the skill side, jobs 1 to 3. When collecting is large, it starts two, so whoever finds the skills never sees the sources. Once the graph is finished, it starts an orchestrator for each kind of making job: components, then problems, then puzzles once the library is complete, and buildings and art at any time. Each orchestrator hands out its pieces one at a time, each to its own agent, and keeps the component library in order as pieces come back. A thread never moves to a job that must not see what it has already seen. A new thread is started instead. A brief names the job, the accepted paragraphs that govern it, what it reads and writes, and what it must not open, and it never pastes in material from the other side.

**Which model makes content.** The agents that make content run on Sonnet models, which suit one-piece-at-a-time work at much lower cost than Opus. These are the agents doing jobs 4 to 9: components, problems, wrong methods, puzzles, puzzle playtests, and buildings, upgrades and art. The skill side, jobs 1 to 3, finds the skills and builds the skill graph that directs the content. It isn't content and isn't done by Sonnet models.
