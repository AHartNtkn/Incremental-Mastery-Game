# Brainstorm 04: where problems come from, and what a topic is

2026-11-24. Anthony's questions after [`prototype-blockers.md`](../prototype-blockers.md):
where do review questions come from (about 10 per skill, one picked at
random?), can a problem have prerequisites its skill doesn't, and how should
topics be broken down and tested. Nothing here is decided.

## The model already has a slot for all of this

In the component model ([`theory/01`](../theory/01-formulation.md) §2.1), a
topic T is a set of components K(T), and a question on T succeeds with
probability depending on the recall of every component it uses. Nothing
requires every question on T to use *exactly* K(T). So the natural unit is
the **problem**, each tagged with its own component set K(q) ⊇ K(T)'s new
component.

## 1. A bank of about 10, picked at random

**Corrected 2026-11-24.** The first version of this section said a fixed bank
of 10 would repeat within a week. That was wrong. The simulator
(`sim/practice_counts.py`, `sim/results/practice_counts.txt`, rollout
planner, 15 min/day) counts the explicit tasks on a topic after it's learned:

| | Week | Month | 90 days |
|---|---|---|---|
| Reviews, 200-topic graph (median) | 1 | 2 | 3 |
| Reviews, 22-topic toy graph (median) | 1 | 2 | 2 |

Lesson attempts average 1.1 per topic. At 3–5 problems per review, the median
topic uses about 4 review problems in its first week and about 10 in its
first three months. Implicit practice through later topics doesn't count,
because those problems come from the later topics' own pools.

So **a fixed bank of about 10 per skill is workable**, with two conditions:

- **Keep the lesson's problems separate from the review pool.** A lesson's
  worked example and practice would otherwise use up most of the bank before
  the first review.
- **Watch the heavily reviewed tail.** On the toy graph, once every topic is
  learned, a few topics get 25–100 reviews over a year, because there is
  nothing left to learn and the budget goes into reviews. That's a
  small-graph artifact (the 200-topic graph tops out at 7 reviews in 90 days),
  but it's where a fixed bank would repeat.

A repeat months later is also weak evidence of memorizing the answer. Random
selection that avoids the most recently seen problem is enough.

Templates (fixed form, randomized numbers) remain an option where they're
cheap, as in 4th-grade arithmetic, but they aren't required for honesty.
Later the planner could choose problems deliberately (below).

## 2. Problems with their own extra prerequisites

This works, and it's a good idea. A template for T that also uses skill X has
K(q) = K(T) ∪ K(X). Three consequences:

- **Eligibility.** The template enters T's pool only once X is learned, as
  Anthony suggested. Otherwise the player fails T's review because of X,
  which is dishonest about T.
- **Credit.** A pass is a success for every component in K(q), so it is also
  an implicit review of X. Encompassing becomes a property of problems, not
  only of topics, and the topic-level weights fall out as averages over the
  pool.
- **Blame.** A fail is attributed across K(q) in proportion to each
  component's chance of having been the one that failed (theory/01 §2.4).
  Mostly that's the weakest, so a failure on an X-flavoured problem when X is
  rusty lands mostly on X, which is right.

It also gives the planner more options: when X is nearly due, a T-review
using an X template covers both (repetition compression at the problem
level).

## 3. A gap this exposes in the simulator

The simulator observes **each component's outcome separately**. A real game
sees one right/wrong per problem. The engine must do the blame inference of
§2.4 instead, and the scheduler results in theory/10 haven't been checked
under that weaker observation. This is the most important thing to
re-simulate before the engine is built, and it's an engine question, not one
for Anthony.

## 4. What a topic is

> Follow-up (2026-11-24): [`theory/15`](../theory/15-skill-structure-formulation.md)
> turns these rules into a formal model and asks, in
> [`theory/16`](../theory/archive/16-open-problem-skill-structure.md), what an
> objectively best breakdown and test problem would be.

A working rule, consistent with the model:

- **One new component per topic.** K(T) minus its prerequisites' components
  is one thing the player can't do yet. If a lesson teaches two, a failure
  can't say which, and the topic should split.
- **Learnable in one lesson** (worked example, then guided practice) at its
  standard duration.
- **Every problem in its pool exercises that new component.** A problem
  that doesn't belongs to another topic.
- **Prerequisites are exactly the components its problems need.** Extra
  per-template ones are tagged on the template (2).

## 5. Testing

- **Lesson:** worked example, then practice problems until a pass rule says
  the new component is learned. That rule is unwritten; it should come from
  the response model (stop when the posterior that the player can do it is
  high enough, or when it's clear they can't yet), not from a fixed "8 of
  10".
- **Review:** 3–5 problems. Results are combined by likelihood (§2.4), so
  there's no separate score-to-credit table to invent.
- **Speed** is an observation, not a bonus: a slow correct answer is
  evidence of weaker memory. It can wait until after the first prototype.

## What the content package holds

Since the DAG is decoupled from the game: topics; prerequisite edges;
components per topic; templates, each with its component tags, generator and
answer checker; lesson text and worked examples. The adapter maps topics to
building slots.

One tension to keep in view: the town layout is fixed and hand-authored, but
the DAG is expected to change. The adapter has to place new topics somewhere,
so the layout probably needs authored *slots per district* rather than a
building per specific topic.
