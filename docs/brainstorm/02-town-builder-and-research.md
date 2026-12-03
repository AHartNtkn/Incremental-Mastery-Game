# Brainstorm 02: town builder and the research bar

Round two (2026-11-23). The project lead's response to round one, plus Claude's
follow-up thinking. Nothing here is decided, though several of the project lead's
points were adopted in design.md's screen philosophy.

## The project lead's reactions to round one

- **Echoes (B)** don't fit ordinary skills well. They might fit **projects**:
  the capstone pieces some courses have, which combine many learned skills to
  build one big thing. A project isn't a node in the graph; it sits beside it.
  Just an idea, not a commitment.
- **Workshop (A)** mirrors the DAG too literally. The picture is uniform: no
  exploration, no wondering what the next building will look like.
- **Map (C)**, fog of war especially, has more potential: newly revealed areas
  can harmonize visually with the topics they hold.
- **Repair / decay framings** (roads breaking, etc.) are rejected. See
  design.md's "Honest, never harsh".

## The project lead's concept: town / kingdom / institution building

**Topics are purchased buildings.**
- The player spends resources to buy new topics, like buying tracks in the
  racing game, but there are many more of them.
- A topic is only purchasable once its prerequisites are mastered in the
  ordinary way.
- Each topic is a building with a thematically, ideally historically,
  appropriate identity. For maths: farming, surveying, actuarial work, etc.
- Exercising a skill improves its building's efficiency through upgrades, or
  creates a new resource.

**The DAG is shown subtly.**
- Prerequisite edges are roads between buildings, with people travelling
  them.
- A topic whose prerequisites are partly mastered is a **construction site**.
  Each mastered prerequisite adds a road leading into it. When the last road
  arrives it becomes buildable and the player can invest to build it.

**The review timer is a research bar.**
- After a topic is first learned, researchers at that building start studying
  how to get more out of it. Their research bar fills over time. That bar *is*
  the time until the next review.
- When it's full, there's a task at the building. (It's a review; the player
  needn't think of it that way.) It lives at the same building because it's
  similar to the task first done there.
- How well you do sets the boost: many correct answers, fairly quickly, gives
  a big boost; a poor showing gives a small one. Then the bar resets.
- As intervals lengthen, the bar fills more and more slowly. Each building's
  potential gets wrung dry, so to keep the number growing you have to move on
  to new topics.
- This is mechanically identical to decay but framed entirely positively.

The project lead isn't wedded to the town framing: the point is the abstract mechanic,
and other framings could carry it.

## Claude's follow-up

### Why the research bar is right

The bar takes the abstract SRS timer and makes it a promise ("something good
is coming") instead of a threat. It also does three things for free:

1. **Diminishing returns push the player to the frontier.** A building's
   income growth per hour is roughly boost ÷ interval. Intervals grow with
   each success, so mature topics contribute less and less *new* growth, and
   the frontier is always the best investment. That's the right learning
   incentive, and nobody has to explain it.
2. **Failure becomes "more opportunities soon."** A weak review shortens the
   SRS interval. In this framing that reads as "the researchers found loose
   ends; there's a follow-up shortly". It's a small boost now and another
   chance sooner, never a loss.
3. **The player can't pull reviews early** (design.md: the player never decides when a review comes up), because the bar
   simply isn't full.

### Things to settle inside the research-bar mechanic

- **A full bar nobody touches.** With no decay, the only cost of ignoring it is
  the boost you aren't getting. That's probably enough. But the memory model
  is still ticking, so a very overdue review is harder and, honestly scored,
  pays less. Is that OK, or should overdue reviews be scored gently?
- **Speed in the boost.** "Correct and fairly quick" is right, but accuracy
  should dominate and speed should only add on top of accuracy, so rushing
  never pays. Speed can be relative to the player's own earlier times on that
  topic, rather than a fixed clock.
- **Encompassing via the roads.** Reviewing an advanced topic implicitly
  exercises its prerequisites. Make this visible: when the research at a deep
  building completes, travellers carry findings down the roads to its
  prerequisite buildings, which get a small boost and have their bar
  advanced or reset to match the implicit credit. The roads become functional
  as well as decorative, and the player sees why advanced topics are worth
  more.
- **Permanent boosts mean the number stops being a readout of retention.**
  That's the trade the project lead is choosing (positive framing over honesty), and
  it seems right. Worth naming so we don't drift back.

### The purchase gate

Making the player *buy* topics is a good hook, but it's the one place the
outer loop can throttle learning: a player who is ready and willing to learn
shouldn't be told "come back when you can afford it". Options:

- Price the next frontier topics so that current income always covers them
  within a short wait, i.e. prices track income.
- Let the lesson be the construction: start the build for free (or cheaply),
  and pay resources for optional extras on completion (bigger building,
  specialists, cosmetics).
- Keep a hard price, but on the *buildings that bring bonuses*, not on access
  to the lesson itself.

Leaning: learning access is never blocked for long; resources decide
*how much* you get out of what you learned, not *whether* you may learn.

### Thematic mapping at scale

Hand-authoring a building for every topic doesn't scale to hundreds of
topics. Probably: **districts** per topic cluster (a market quarter for
arithmetic, a surveyors' quarter for geometry, a counting house and insurers
for probability and statistics, a harbour and navigation school for
trigonometry), with buildings in a district sharing a style and varying in
detail. Fog of war then reveals districts, which is where the big "what's
over there?" moments live.

### Projects as wonders

The project lead's project idea fits naturally as **wonders**: large structures beside
the town that need outputs from many buildings across districts, and that are
completed by a capstone project rather than a review. They're also the
natural place for an echo-like element, if there is one: a finished wonder
keeps doing something because you built it well.

### Other skins for the same abstract mechanic

The abstract mechanic is: *each learned item has a timer the player can't
control → when it completes, an opportunity appears at that item →
performance sets a permanent boost → the next timer is longer.* Other
framings that carry it without dramatizing forgetting:

- **Voyages.** Each topic is a port or route; ships go out and come back with
  cargo, and unloading is the task. Voyages grow longer as routes reach
  further out, and they pair well with fog of war since ships chart the
  unknown.
- **Orbits.** An observatory: each topic is a comet whose return is the
  opportunity, and each successful observation sends it on a wider, slower
  orbit.
- **Correspondence.** A scholar's study: each topic has a correspondent whose
  next letter brings a question; answer well and they send something valuable
  back, with longer gaps between letters as the exchange matures.

The town remains the richest for visual variety and discovery; voyages are
the strongest alternative.

## Open questions for round three

1. ~~Purchase gate~~ Decided: see `decisions.md` (2026-11-23).
2. ~~Overdue reviews~~ Decided: honestly. See `decisions.md`.
3. ~~Spatial gameplay~~ Decided: fixed, authored layout. See `decisions.md`.
4. ~~Projects in the prototype~~ Decided: exactly one. See `decisions.md`.
