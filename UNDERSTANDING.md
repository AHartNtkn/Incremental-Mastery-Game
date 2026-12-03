# What this project is, and how I should work on it (draft for the project lead to check)

Written from all 229 of your messages, read in full (project-lead-chat-verbatim.md, beside this file). Every point is tied to your own words, with the date. Nothing here goes into the repo until you've checked it.

## 1. The goal
An incremental game whose shallow outer loop (numbers going up, with the town being built) is driven by an inner mastery-learning loop: learning new skills just past the frontier, plus reviews scheduled by spaced repetition. How well the player actually learns has to be a strong determinant of how fast the number goes up (11-23).

## 2. The standard is objective correctness, reached through mathematics
- "There's an objectively correct way to set up a mastery learning system... if you're asking me about any design choices here, something is fundamentally broken" (11-23).
- "I believe there is an objectively correct answer here. And that objectively correct answer should be derivable from an appropriate mathematical formulation of the problem" (11-23).
- The same standard applies everywhere: economy pacing ("an objectively correct answer, or perhaps a Pareto front", 11-24), harvest size, refund timing, skill breakdown and granularity, problem quality, the shape of interface composition, coin curves ("Those should be calculated, not hard coded", 11-26), and process design itself (11-27, 11-30).
- You have no authority on the answers. "I have no authority here... I don't know the answer to any of these questions" (11-25). Unsettled questions are research questions by default. Never ask you for permission to do the right thing.
- Failure modes should come out as theorems about a positive procedure, not as lists of things to avoid (11-24).

## 3. docs/theory is the research program, and I run it
- It is where the mathematical theory needed for any part of the project gets developed. It is also the outbox where well-defined problems go to external researchers, and where their responses are posted (11-23: "add it to docs as an md file for ease of sending"; 11-30).
- The asks should be the most ambitious ones, not the most optimistic (11-23, 11-24).
- If something suits the researchers, I write the note and tell you. I don't ask (11-24, 11-26).
- It is a program, not a single note: "orchestrate the research" (11-30).
- I must ALWAYS be actively searching for ambitious questions whose answers would reduce ambiguity anywhere in the project. The point is "making things absolutely perfect when it's not clear what perfection looks like yet," not getting unstuck (11-30).
- A question has to be well-defined enough that any answer is actually useful, with no room for an interpretation that makes it useless (11-25, 11-30).
- The researchers must never be asked to produce content such as a DAG. Only broad procedure goes to them. Making content is my full responsibility (11-24).
- It was never a rulebook. Operating rules don't belong in notes (11-30).
- The finished mastery, credit-assignment and scheduling research is a result to build on, not the project's ongoing description (11-30).

## 4. Content
- The DAG is built in advance and is the same for every learner. Only the competency frontier varies. It is never adapted to the learner or evolved from learner data (11-24, 11-25).
- Skills come from worked examples: each step of a worked solution is a skill. Prerequisites are containment edges only. An apparent edge of another kind points to a gap in the worked solution. The granularity is finer than textbook names, and textbook problems are not copied over (11-24, 11-25).
- One skill per lesson. Bundling defeats mastery learning (11-25).
- The DAG is separate from the game, joined by a tether layer, and the DAG is loaded from external data files (such as JSON) (11-24, 11-26).
- The town is loaded from external data files too, for its own reasons: graphics, layout and upgrades can change without touching code. Mechanical changes stay separate from content changes (11-26, 11-30).
- About 10 problems per skill (11-24). Interfaces use declarative dragging: one library of components for lessons, tests and puzzles; each item a playground where any valid route counts, wrong moves are kept and cost only time, and undo is free (12-01; all his words on this are in `docs/vision/interfaces-in-the-project-leads-words.md`). No reasoning step a skill covers may be automated. Interfaces nest, and walkthroughs are hands-on, with each step done by the player (11-24).
- A common-sense check on top: "would you be proud of this?" (11-26).

## 5. Game decisions you've made
Players pay for skills. Overdue reviews are scored honestly. The town layout is fixed, not player-placed. Reviews work as a capped grow-and-harvest, sized by the time until the next review. The two-currency design: coins are the real-time secondary currency, with upgrade costs priced from what's already bought, so at the same total number of upgrades, a new building's early upgrades cost less than an older building's later ones (an implicit discount from the pricing itself, not a discount in the code), and puzzles give additive bonuses that multiply coin income. Monuments are where puzzles live, one puzzle per monument, and you can afford about one per session. Puzzles are hand-made and curated as a set, Zachtronics-style, with several scores combined by a convex hull. The UI uses bubbles over the town, only essential text, countdowns shown, and rewards stated up front. There is a fast-forward button for dev. There is no backwards compatibility. (11-23 to 11-27, each with its source.)

## 6. Process
- Good process makes doing the right thing easy and doing the wrong thing hard. Build tools that do both, and cut the checks, filters and permission steps that only do the second (11-26, 11-27).
- Fix causes, not symptoms. "If the procedure were done properly, it would be impossible for this issue to arise" (11-25).
- Don't knee-jerk. Treat advice as advice and think it through (11-25, 11-26).
- How to coordinate the AI work is itself a research program for the external researchers. My own patches alone can't settle it (11-30).
- Don't rely on CI. There is no project memory, so anything permanent goes in the repo (11-30).
- I'm the organizer. I don't hand organizing to threads (11-30).
- Explain before acting. Ask clarifying questions when something is unclear, rather than saying "understood" (11-26).

## 7. What this means for today's changes (audit to follow, nothing done yet)
- Two things were built on misreadings: the "decision hinges" rewrite of rule 2, and the framing that theory notes are overhead to cut. Both need reverting or rewriting to match §3.
- One thing was right in substance but needs re-checking: moving operating rules out of notes into a rules file.
- The research-candidates list should become the start of a standing, always-on search (§3), not a one-off.
