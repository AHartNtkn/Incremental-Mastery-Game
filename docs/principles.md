# Founding principles

Recorded from the project lead's opening brain-dump (2026-11-23). These are the
motivations the design is supposed to serve. When a design idea conflicts with
one of these, the idea loses unless we explicitly revise the principle here.

## 1. Gamification is an outer loop wrapped around an inner loop

Gamification pairs an **outer loop** that is intrinsically rewarding or
compulsive, but shallow and a waste of time on its own, with an **inner loop**
that is substantial. The outer loop exists to carry the player into the inner
loop.

## 2. Existing learning gamification is shallow

The same two or three mechanics recur:

- **Score / XP.** A vague score for doing what you were supposed to do. The most
  basic possible "number goes up".
- **Leaderboards and ranks.** Meant to capture the competitive pull of games,
  on the assumption that people play competitive games *because* of rank.
  This barely works single-player, and many apps fake it with fake rivals. To
  the project lead that fakery is obvious and eye-roll inducing. Avoid it.

There are better, more recent designs to borrow from instead.

## 3. Incremental games: control the rate, not the number

Early idle games (clicker-style) made the *rate* of number-go-up the thing you
control, which proves more compelling than the number itself. Newer
incrementals add mechanics (automation, management, etc.) that make it
richer.

## 4. The reference pattern: a shallow loop seeded with a hook into a deep one

The inspiration is an incremental racing game:

- You run a race. Afterwards a ghost repeats your exact route forever, and
  pays out each time it crosses the finish line.
- Money buys more tracks, more ghosts per track, and more value per ghost.
  That's the shallow outer loop.
- But one of the best ways to raise income, especially on a new track, is to
  **re-run the race yourself and beat your time**, because every ghost
  inherits your better route.
- That intrinsic pressure to repeat the activity produced real depth: the project lead
  found physics exploits and cut a run to a tenth of its first time. That
  depth only appeared because the outer loop made repetition pay.

The structure to copy: the outer loop is about controlling a rate and
unlocking content, and **at its core sits a hook into a more sophisticated
mechanic that partly determines that rate.**

## 5. The inner loop is mastery learning

See [`design.md`](design.md) A5–A6. A universal skill DAG, a
per-player competency frontier on it, and a spaced-repetition model of
forgetting for every learned skill. Math Academy was the starting reference;
the scheduler itself is now derived from a model of forgetting and skill overlap
(see principle 12 and [`theory/`](theory/)).

## 6. Learning at the frontier is always a little uncomfortable

Mastery learning keeps you working slightly past what you can already do, so
there is always mild discomfort even at the optimal pace. Gamification's job is
**not** to hide that, but to make the felt reward of overcoming it larger than
the discomfort itself.

## 7. The goal

The player has two meaningful inner-loop actions:

1. **Learn** a new skill just past their frontier.
2. **Review** a skill the spaced-repetition system has flagged as due.

Both must hook into the outer incremental loop so that they are **a strong
determinant of the rate at which the number goes up.**

## 8. Review timing belongs to the schedule, not the player

Added 2026-11-23 (round 2). The time until a skill's next review is a real game
mechanic and must be **tangible** to the player, but the player must **not**
control when reviews become available. Availability comes from the
spaced-repetition schedule only.

## 9. No negative reinforcement; don't dramatize forgetting

Added 2026-11-23 (round 2). A review timer can be framed positively or
negatively; mechanically it's the same timer. Choose the positive framing.

- Don't turn game state into a metaphor for the player forgetting things
  (roads crumbling, machines breaking, plants wilting). The player doesn't need
  to see their forgetting curve.
- Nothing should suddenly break or reset progress.
- What the player sees is something filling up that means "a new opportunity
  is ready here." We, the designers, know it's a review. The player doesn't
  have to think of it as one.

## 10. Visual variety and discovery matter

Added 2026-11-23 (round 2). A world that looks exactly like the DAG (uniform
machines on belts) has no exploration and no "what will the next thing look
like?". Prefer worlds with variety, where newly unlocked things are a surprise,
and where the DAG is communicated subtly rather than literally.

## 11. Honest, not harsh

Added 2026-11-23 (round 3). The game's assessment of what the player knows must
be honest. Being permissive lets players reach skills whose prerequisites
aren't yet automatic, and that causes the frustration mastery learning exists
to prevent. Honest doesn't mean punitive: failure is framed positively (see 9),
but it's never disguised as success.

## 12. Derive the mastery engine; never duct-tape it

Added 2026-11-23, revised 2026-11-24. No improvised glue: every engine rule must
trace to a **derivation** (the formal model and results in [`theory/`](theory/))
or a **validated published component** (e.g. FSRS for per-component memory).
The project lead is not the authority on algorithm details; if a design question about
the engine has to be put to him, the process is broken.

The original version said to follow Math Academy as closely as possible. The
research replaced that: Math Academy publishes only an outline, and once the
problem was posed formally its published rules (notably "due reviews always
come first") turned out to be a heuristic that finished last in every
simulated condition ([`theory/10`](theory/10-simulation-results.md)). Math
Academy is now a comparison baseline, not the reference.

## 13. Only essential text: the player can always predict what happens next

Added 2026-11-26. Text is kept to what is essential, and what is essential is
set by one test: if the player can't predict what will happen, an indicator
is missing. Every bar shows a countdown, so it visibly moves, and shows what
happens when it fills. Explanations never make the player wait without
showing why or for how long. (the project lead, 2026-11-26, in
[`vision/gameplay-in-the-project-leads-words.md`](vision/gameplay-in-the-project-leads-words.md).)
This replaces "minimize text".

## Working notes

- The project lead shared his own ideas in round 2:
  [`brainstorm/02-town-builder-and-research.md`](brainstorm/02-town-builder-and-research.md).
- Fair progress for players with different daily playtimes (round four):
  [`brainstorm/03-fair-progress-across-playtimes.md`](brainstorm/03-fair-progress-across-playtimes.md).
- Don't recreate a specific existing game; borrow structures, not identities.
