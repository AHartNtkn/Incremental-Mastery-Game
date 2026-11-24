# The inner loop: mastery model

> **Superseded in part (2026-11-24).** This was the round-1 summary of Math
> Academy's approach. The engine is now derived rather than copied: see
> [`theory/01-formulation.md`](theory/01-formulation.md) for the model,
> [`theory/09`](theory/09-status-after-three-rounds.md) and
> [`theory/10`](theory/10-simulation-results.md) for what was settled, and
> [`decisions.md`](decisions.md) for the chosen scheduler. The *data*
> concepts below (graph, encompassing, frontier, lessons, reviews) still
> describe what the game hooks into. The Math Academy *rules*, especially
> "due reviews are always done first", are not what we use.

## Data

- **Knowledge graph.** A DAG of topics, universal across all players. Edges are
  prerequisite relations.
- **Encompassings.** A weighted relation layered on the DAG: practising an
  advanced topic implicitly exercises some simpler topics it contains. Credit
  flows down these edges ("implicit repetition"), so reviewing a hard topic can
  count as a partial review of easier ones.
- **Per-player state on each topic.** Not started / learned, plus a memory
  model: a spaced-repetition stability (how long until it's due) that grows
  with successful reviews and shrinks with failures.
- **Frontier.** The topics whose prerequisites are all learned but which aren't
  learned yet. These are the only topics a player can learn next.

## Player actions

- **Lesson** on a frontier topic: worked examples, then practice problems. Pass
  to mark it learned and seed its review schedule.
- **Review** of a due topic: a few problems. Success extends the interval;
  failure shortens it. A review of an advanced topic is chosen when possible
  because it also refreshes what it encompasses.
- (Later) **Quizzes** and a **diagnostic** to place a new player on the graph.

## Properties the game must respect

- Reviews have most value when they're due. Reviewing too early adds little;
  grinding one topic repeatedly is massed practice and inefficient.
- Accuracy comes first. Speed (automaticity) matters, but only once accuracy is
  solid. Guessing must not pay.
- The learning-efficient choice and the game-optimal choice should be the same
  choice. Any gap there is a place players will learn badly to play well.
