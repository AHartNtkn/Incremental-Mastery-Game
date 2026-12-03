# Brainstorm 01: what the player sees

Round one of open brainstorming (2026-11-23), before the project lead shares his own
ideas. Goal: several genuinely different pictures of the game from the
player's side, plus the questions that cut across all of them. Nothing here is
decided.

## The core equation

Every concept below shares one skeleton, taken from the ghost-racing pattern:

```
number      = ∫ income dt
income      = f(knowledge state)          ← the outer loop reads this
knowledge   = changed only by learn / review
```

So **income comes from what you know, not from what you did.** Lessons and
reviews don't pay out directly like XP. They change your knowledge state, and
the state is what earns, continuously, while you're away. Learning is the
derivative of income; your actions are the *second* derivative of the number.
That's the ghost: the ghost doesn't pay you for racing, it pays you for having
a good route.

A consequence we get for free: the number becomes an honest readout. If income
falls, it's because the memory model says you're forgetting.

What the concepts vary is what a topic *is* in the outer game, what memory
strength looks like, and how the DAG appears on screen.

---

## Concept A: The Workshop (the graph is the supply chain)

**What you see.** A factory floor. Each topic you've learned is a machine.
A machine's recipe takes in the goods made by its prerequisite machines and
outputs its own good. Deeper topics make more valuable goods. The DAG isn't
drawn as a tech tree; it *is* the conveyor network.

- **Learn** = build a new machine. You can only place one whose input goods
  you already produce, which is exactly the frontier rule. The lesson is the
  "commissioning" of the machine; pass it and the machine starts running.
- **Memory** = calibration. Machines drift as retrievability decays and their
  throughput drops. A due review shows as a machine flashing for maintenance.
- **Review** = recalibrate. Reviewing a deep machine sends a calibration pulse
  back up its input belts, refreshing the upstream machines it encompasses.
  Encompassing becomes something you can watch.
- **Outer loop**: spend money on belt speed, parallel production lines,
  storage, contracts that demand specific goods.

**Why it might work.** It makes prerequisite structure *felt*: a weak
foundational topic visibly bottlenecks everything downstream, so the player
wants to fix it. And deep topics are wanted because they make the expensive
goods.

**Risk.** Factory games invite layout fiddling, which competes with learning
time. Layout should probably be automatic; the player decides *what* to build,
not where.

## Concept B: Echoes (your best performance keeps performing)

**What you see.** The closest analogue to the ghost game. Each topic has an
*echo*: a replay of your best review on it, solving its problems at your
recorded accuracy and pace, forever, earning each time it finishes a set.

- **Learn** = record a topic's first echo.
- **Memory** = echoes fade toward transparency as retrievability falls and
  earn less.
- **Review** = a fresh run against your echo. Matching it restores it; beating
  it (cleaner, then more fluent) upgrades it. That's the "re-run the race"
  hook.
- **Outer loop**: more echoes per topic, venues that multiply certain
  branches, and so on.

**The important difference from racing.** In the racing game, unlimited
retries are good. In learning, grinding one topic over and over is massed
practice, which is inefficient. So upgrade attempts can only happen in
**review windows** that the spaced-repetition schedule opens. Scarcity becomes
part of the design: a review window opening is an event, like a race you can
only enter today.

**Risk.** Pace pressure breeds anxiety and guessing. Accuracy must dominate;
fluency only counts once accuracy is perfect.

## Concept C: The Map (exploration and territory)

**What you see.** The DAG laid out as a continent. Learned topics are
settlements; frontier topics are visible through fog at the edge of your
territory; everything beyond is unexplored.

- **Learn** = found a settlement at the border. New terrain and landmarks
  appear, so each lesson has a "what's over the hill" reveal.
- **Memory** = roads. Trade routes between settlements wear down as you
  forget, and an overgrown road breaks the route through it.
- **Review** = travel and repair. Reviewing a far-flung settlement repairs the
  road all the way back toward the capital (encompassing).
- **Outer loop**: caravans run trade routes, and income scales with how long a
  maintained route is. Deep, well-reviewed chains are the most lucrative.

**Why it might work.** Exploration is a strong pull to make frontier
discomfort feel like adventure. And the map is a portrait of what you know.

**Risk.** Graphs with thousands of nodes don't lay out nicely as geography.
Might need regions (one per course) with a world map above.

## Concept D: The Guild (topics as characters)

**What you see.** A roster. Learning a topic recruits someone who embodies
it. Your crew goes on idle missions and brings back gold.

- **Learn** = a recruitment trial.
- **Memory** = stamina or morale, decaying on the forgetting curve.
- **Review** = a training session that restores and levels them.
- **Outer loop**: a mission board where missions demand a *party* covering
  several topics. Advanced recruits need their prerequisites in the party as
  mentors. That rewards keeping whole branches healthy, not just one star.

**Why it might work.** Characters carry personality and attachment, which is
a strong long-term motivator.

**Risk.** Kitsch ("meet Factoring Quadratics!"). Better as an aesthetic
choice for some subjects than as the default.

## Concept E: The Sky (minimal and abstract)

**What you see.** A night sky. Topics are stars; prerequisite edges are faint
lines. Learned stars shine, brightness tracks memory strength, and light is
the currency.

- **Learn** = ignite a star at the edge of the lit region.
- **Review** = rekindle a dimming star; deep stars rekindle the stars beneath
  them.
- **Outer loop**: constellations. When every star in a pattern (a cluster of
  related topics) is bright at once, the pattern lights up and multiplies its
  output. Telescopes and new sky regions are the purchases.

**Why it might work.** Calm and beautiful, low cognitive load, so the
learning gets all the attention. The set bonus is a clean, non-nagging reason
to keep clusters reviewed.

**Risk.** Thin. The outer loop may be *too* shallow to hook anyone.

## Concept F: Seasons (a structural idea, not a skin)

Could sit on top of any concept above. The outer economy **resets** every
season (say, weekly) or every short run, prestige-style. Knowledge never
resets. It is the permanent multiplier you start each run with.

- Each season is a short, punchy incremental run, and how far you get is
  determined by what you know and how fresh it is.
- The rival is **last season's you**: your past run replays alongside the
  current one, a real ghost instead of a fake leaderboard.
- It solves the incremental-game problem of numbers growing until they're
  meaningless, and gives returning players a clean restart instead of a
  graveyard of decayed stuff.

---

## Cross-cutting questions

These come up whichever concept we pick.

1. **Make the payoff equal the learning value.** If income ∝ retrievability,
   players will want to review early and often, which is bad learning. Better:
   a review's reward is proportional to how much it *raises stability*, which
   naturally peaks when the review is due and is near zero when it's early.
   Likewise, learning a topic should pay by depth and by how many new frontier
   topics it opens.
2. **What do you do when nothing is due and you're tired?** The ghost game
   always lets you retry; we can't (see Echoes). The outer loop needs some
   shallow thing to do then, but it must saturate fast so it never replaces
   learning.
3. **Decay without guilt.** Returning after a week to a wilted world is a
   reason to quit. Options: decay income but never destroy anything; frame a
   pile of overdue reviews as a comeback bonus; seasons (Concept F).
4. **Where the reward lands.** The biggest visual and economic payoff should
   land at the moment of passing a lesson. That's when relief is highest, and
   it should be the moment the reward outweighs the discomfort (design.md M3).
5. **Failure.** A failed lesson should feel like "not yet", never cost money.
   A failed review honestly lowers state, and that's fine because it's true.
6. **Choice at the frontier.** Math Academy mostly picks your next task. The
   game may want the player to choose *which* frontier topic to learn, since
   choice is where strategy and ownership come from. How much can we give
   without hurting learning efficiency?
7. **Honest competition.** If there's any comparison, it's against your own
   past (Concept F's ghost of last season), not fake rivals.
8. **Content.** We need a graph and problems for a prototype. Small and
   well-understood is best to start (e.g. a slice of arithmetic or algebra).

## Rough first instincts

Not a decision. If forced to pick today: **A (Workshop) on top of F
(Seasons)**, because it makes the DAG structure itself the thing you play
with, and seasons fix decay guilt and fake competition at once. **B
(Echoes)** is the most faithful to the ghost game and worth prototyping just to
feel whether performance-replay works for problem solving.
