# Brainstorm 06: declarative dragging as the interface for skill tests

2026-11-24. The project lead asked us to investigate declarative dragging
as one way to build intuitive visual interfaces for skill tests. The
decision it led to is 2026-11-24 "Skill tests use declarative dragging by
default"; every step is a drag (design.md A7). This file keeps what that
decision rests on. The early sketches it was tried on, and its first
version's lesson and test switches, are in git history: interfaces are now
built as described in [`interfaces/README.md`](../../interfaces/README.md).

## What declarative dragging is

Source: Horowitz, Blinn & Heer, *Declarative Dragging*, UIST 2026 (best
paper award), [paper](https://declarative-dragging.github.io/D2.pdf),
[site](https://declarative-dragging.github.io/). The library is
**Dragology** ([GitHub](https://github.com/declarative-dragging/dragology),
MIT, npm `dragology` 0.2.0), for React and SVG.

The paper's two ideas:

- **Model-driven dragging.** The author writes a render function from model
  state to SVG, and for each draggable element says which model states
  dragging it can lead to. When a drag starts, the engine *speculatively
  renders* each of those states, finds where the dragged element sits in
  each rendering, and builds the interaction from those positions: snapping,
  drop zones, previews and animated transitions. No coordinate code.
- **Composable drag behaviours.** A small language of operators:
  - primitives: a fixed state; `vary` (continuous parameters, solved by
    numerical optimisation so the element follows the pointer); `dropTarget`
    (drop onto a named element, for moves where the dragged thing doesn't
    end up where it was dropped);
  - combinators: `closest` (snap to the nearest target), `between`
    (interpolate inside the targets' convex hull), `whenFar` (fall back to
    another behaviour away from targets), `switchToStateAndFollow`
    (e.g. drag a new piece out of a toolbar);
  - modifiers: `withFloating` (the element follows the pointer while the rest
    previews the drop), `withSnapRadius` (optionally chaining several moves
    in one drag), `onDrop`, `during`, `withOverlay`.

The paper's study (13 developers) found concise code and polished results,
and named the main friction: thinking in *sets of reachable states* rather
than single updates, which gets hard for collections. The authors built it
for mathematical material: their gallery includes proof by dragging,
equation rearranging, tree rewriting, automata and string diagrams.

## Why it fits a skill test

A declarative-dragging interface is a move set: a state, the states each
drag can reach, and a grader that reads the final state. That is the shape
of a skill test as the theory notes want it.

- **Grading reads the model, never the pixels.** Snapping maps every drag to
  one of the listed states, so an answer can't be "nearly right" because of
  a shaky hand.
- **Every drop is a named move**, so an attempt yields a sequence of steps
  with their times, not one right/wrong bit. That is what per-skill blame
  and grading by time against par read.
- **The guess rate can be computed** from the reachable states before any
  player data: for example 4 passing rectangles out of 256 on a 16 × 16
  grid, or about 6 × 10⁻⁵ for placing three fractions on a line in 24ths.
  For a multi-step problem it is a walk over the move graph (gate G14).
- **The framework's default previews each move's result**, which can carry
  out a step the player should do. A previewed result is a step performed
  by the interface, so interfaces show no preview of a skill's step
  (decision 2026-11-24 "Interfaces never perform a step that is a skill").
