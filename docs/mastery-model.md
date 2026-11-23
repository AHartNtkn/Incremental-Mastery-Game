# The inner loop: mastery model

Reference: Math Academy's published approach (see "The Math Academy Way").
This file is a working summary of the pieces the game has to hook into, not a
spec. We'll firm it up when we start building.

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
