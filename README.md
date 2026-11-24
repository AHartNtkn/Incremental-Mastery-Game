# Incremental Mastery Game

An experiment in building an incremental (idle / "number goes up") game whose
production rate is driven by real mastery learning: learning new topics just
past the player's knowledge frontier, and doing spaced-repetition reviews.

The idea in one line: **the outer loop is a shallow, compulsive incremental
economy; the inner loop is mastery learning; and the inner loop is the main
thing that sets how fast the outer number grows.**

## Layout

| Path | What it holds |
| --- | --- |
| [`docs/principles.md`](docs/principles.md) | Anthony's founding motivations and design principles. The "why". |
| [`docs/mastery-model.md`](docs/mastery-model.md) | The inner loop: the skill graph, frontier, and forgetting model we build on (Math Academy as the reference). |
| [`docs/mastery-engine-sourcing.md`](docs/mastery-engine-sourcing.md) | What Math Academy publishes about its engine, what it doesn't, and how we fill gaps without inventing. |
| [`docs/brainstorm/`](docs/brainstorm/) | Open-ended design exploration, one file per round. Nothing in here is decided. |
| [`docs/brainstorm/01-what-the-player-sees.md`](docs/brainstorm/01-what-the-player-sees.md) | Round 1: six player-facing concepts and the questions they share. |
| [`docs/brainstorm/02-town-builder-and-research.md`](docs/brainstorm/02-town-builder-and-research.md) | Round 2: Anthony's town builder and research-bar ideas, with follow-up. |
| [`docs/prototype-blockers.md`](docs/prototype-blockers.md) | The decisions still blocking a playable prototype, with recommendations. |
| [`docs/decisions.md`](docs/decisions.md) | Things we have actually agreed on. Empty until we agree on something. |

## Status

Brainstorming what the game looks and feels like to a player. No code yet.
