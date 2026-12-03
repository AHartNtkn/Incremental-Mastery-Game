# Brainstorm 06: declarative dragging as the interface for skill tests

2026-11-24. The project lead's ask: investigate declarative dragging, a library and
a theoretical framework for building simple direct-manipulation interfaces,
as a unified way to build intuitive visual interfaces for skill tests. Cover
compass-and-straightedge geometry, and especially domains that aren't
obviously geometric. Nothing here is decided.

Out of scope, on purpose: this note does not propose a skill breakdown or a
DAG for Euclid or anything else. The move names in the prototypes ("postulate
3", "transpose", "modus ponens") are the rules of each interface, not
proposed nodes. Which of them are separate skills is the open question of
[`theory/16`](../theory/archive/16-skill-structure-ask.md) Q7.

> **Follow-up (2026-11-24):** the lesson/test switches of §2.2 automate
> skill steps and are superseded by
> [brainstorm 07](07-composing-skill-interfaces.md): lessons and tests offer
> the same moves, the interface performs no step of any skill in the DAG,
> and sub-skills are embedded as holes. The prototypes are kept as sketches.

Prototypes: [`prototypes/dragging/`](../../prototypes/dragging/) (five working
interfaces, with model tests), also playable at
<https://claude.ai/artifact/RpgfAurASMCPTp3RVTEg6b> (private to the project lead).

## 0. Short answer

Declarative dragging fits the game unusually well, and for a reason that
goes beyond looks: **a declarative-dragging interface is a move set.** You
write a function from a state to a picture, and for each draggable thing you
list the states a drag can reach. That is exactly the shape of a skill test
as the theory notes want it: a state, a set of moves, and a grader that reads
the final state.

Four things follow, and each lines up with something already in the docs:

1. **Grading reads the model, never the pixels**, so it is exact and
   automatic (brainstorm 05's "answers are constructions in structured
   inputs").
2. **What a problem tests is written down in its drag specs.** Whether only
   legal moves are offered decides whether "recognising which move applies"
   is part of the problem. Whether the result is previewed decides whether
   "carrying the move out" is. The project lead's distinction between using a move,
   recognising when it applies, and combining moves becomes a set of
   explicit switches, so a problem's components are fixed by its
   construction rather than tagged afterwards
   ([`theory/15`](../theory/15-skill-structure-formulation.md) §9.1).
3. **Every drop is a named move**, so an attempt yields a sequence of steps,
   not one right/wrong bit. When illegal moves are reachable, a wrong step is
   a named misconception ("affirming the consequent", "combined unlike
   terms"), which is the "wrong answers that point somewhere" case of
   theory/15 Proposition 6.
4. **The guess rate can be computed** from the set of reachable states
   before any player data (4 passing rectangles out of 256 on a 16 × 16 grid;
   about 6 × 10⁻⁵ for placing three fractions on a line in 24ths).

The main cost is the opposite side of point 2: the framework's default is to
preview the result of every move, which is what makes it feel good and also
what gives answers away. A test has to take the previews out on purpose. In
the prototypes that is one small modifier.

It does not replace typed answers. Bare computation, audit corrections and
anything numeric stay typed.

## 1. What declarative dragging is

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
  Authors can write their own operators; the prototypes use one.

The paper's study (13 developers) found concise code and polished results,
and named the main friction: thinking in *sets of reachable states* rather
than single updates, which gets hard for collections. It also lists limits
that matter here (§5).

The authors built it for mathematical material. The demo gallery already
includes proof by dragging (Actema-style subformula linking for
propositional logic), Graspable-Math-style equation rearranging, algebraic
tree rewriting, lambda-calculus beta reduction, regex automata, heaps and
2-3 trees, Tower of Hanoi, permutations and string diagrams. Andrew Blinn's
original motivation was a math game.

## 2. Why the shape matches our problem model

A skill test in the prototypes is:

| Part | What it is | Example (linear equations) |
|---|---|---|
| State | plain data | the two sides as lists of terms |
| Render | state → SVG | chips on either side of "=" |
| Moves | for each element, the reachable states | reorder, transpose, combine, divide |
| Grader | final state → pass, or the first unmet requirement | x alone with coefficient 1, same solution as the original |
| Log | each drop as a named move, with whether it was sound | `transpose → 3x = 20 − 5` |

### 2.1 Grading is exact

The grader never looks at the drawing. For Euclid I.1 it looks for a point at
distance AB from both A and B and checks that both sides are drawn. For the
rectangle it checks width × height and the perimeter. The answer can't be
"nearly right" because of a shaky hand: snapping maps every drag to one of
the listed states, and `vary` drops are rounded in the model.

### 2.2 The drag specs say what the problem tests

Every problem asks the player to do some things and has the interface do the
rest. With declarative dragging the split is visible in two places:

- **Which moves are reachable.** Offer only legal moves and the player never
  has to recognise whether a move applies: the interface has done it.
  Offer illegal moves too and recognising applicability is back in the
  problem, and its failures are observable.
- **What the preview shows.** The framework's default renders the resulting
  state during the drag. That carries out the move for the player. Hide it
  and predicting the result is back in the problem.

Each prototype has a lesson mode and a test mode that differ only in these two
switches:

| Prototype | Lesson mode gives away | Test mode asks for |
|---|---|---|
| Compass & straightedge | where the circle falls and which points it creates | knowing that before drawing |
| Linear equations | which moves are legal; the sign after transposing; the sum after combining | choosing legal moves (illegal ones are offered); choosing the sign |
| Proof steps | which cards combine; what they derive | recognising which rule applies (any drop is accepted) |
| Area & perimeter | the side lengths, area and perimeter | computing them |
| Fractions on a line | which 24th a marker sits on | converting to 24ths |

A third switch is the number of moves: one move tests a single rule, a
sequence tests choosing and ordering rules. Chaining in one drag
(`withSnapRadius` with chaining) is available but not used here, because one
drop per step keeps the log clean.

This is the point most relevant to the project lead's concern about granularity.
"Use the move", "recognise when it applies" and "combine moves" are
different things a problem can ask for, and with these interfaces which of
them a given problem asks for is decided by its code, not by a tag someone
wrote. It doesn't say which of those differences are separate skills for
learners. That is theory/16 Q7's question, and it needs learner data. What
it does give that question is cheap, controlled variation: the same problem
with one switch flipped is the pair of problems theory/15 §7.3's variation
method asks for.

### 2.3 Steps, not one bit

Brainstorm 04 §3 notes that the simulator observes each component's outcome,
while a real game sees one right/wrong per problem. A move log is in between:
it records each step, and when illegal moves are reachable, a wrong step
names its error. In the prototypes:

- Algebra: "The equation no longer has the original solution. It first went
  wrong at move 1 (transpose)."
- Proof steps: dropping `s` onto `p → s` derives `p`, shaded as unsound, and
  logs `ERROR affirming the consequent`. A goal reached through an unsound
  card doesn't pass.

Two cautions. Steps help attribution only as far as each move type maps to
known components, which is again the open question. And with free retries and
undo, a log mixes exploration with the answer. Whether the engine should use
step-level evidence at all is an engine question (CLAUDE.md's "Calculate, don't guess and check"), not decided
here.

### 2.4 The guess rate is computable

Because the reachable states are listed, the chance that blind dragging
passes can be counted before any player data: 4 of 256 rectangles for
"area 48, perimeter at most 32" on a 16 × 16 grid (0.016), and (1/25)³ ≈
6 × 10⁻⁵ for three fractions on a line in 24ths. For multi-step problems
with a finite move graph, the same can be done with a random walk over it.
That gives a floor for g_q in theory/15 §4 (a player with partial knowledge
guesses better than blind dragging, so the real guess rate is higher).

Slips go the other way: a drop on the wrong target is an interface slip that
raises s_q. Snapping and position previews (which give nothing away) keep
these low, and Dragology refuses two targets in the same place. A widget's
first use still belongs in a lesson (brainstorm 05).

## 3. Domain by domain

### Compass and straightedge

The natural case. State: points, segments, circles. Moves: drag from a point
to another point to draw a segment or a circle through it (Euclid's
postulates 1 and 3; postulate 2, extending a segment, would be one more).
Intersections become new points automatically, so a point can only exist if
it was constructed; there is no eyeballing. The prototype grades I.1
(equilateral triangle) and I.10 (bisect a segment).

Two things worth keeping:

- **Replay on fresh givens.** The log is in model terms ("circle centre A
  through B"), so a construction can be re-run on random positions of A and B
  and checked again. That rejects constructions that only work in the
  figure drawn, which is how a grader tells a general construction from a
  coincidence.
- **Theorems, not just constructions.** Several of Euclid's proofs are
  manipulations: I.4 is superposition, literally moving one triangle onto
  another. That is a `vary` drag that snaps when vertices coincide.

### Arithmetic

Brainstorm 05's construct and place formats are declarative-dragging
interfaces as written:

- Area and perimeter (prototype): one continuous drag of a corner.
- Fractions on a number line (prototype): one 25-way choice per marker.
- Others from brainstorm 05: clock hands (`vary` an angle; there is a clock
  demo), the gear tray (there is a gears demo), the tile painter,
  place-value regrouping (drop a ten-rod onto the ones column and it becomes
  ten units, which is a reachable state like any other).
- **Not a fit:** bare computation and the audit sheet's corrected value.
  These are numbers, and typing is the honest input. Dragology can embed
  ordinary HTML inputs where a page needs both.

### Algebra

The equation prototype is the Graspable Math idea (and Dragology has a
Graspable Math demo). Graspable Math carries out every move for the player:
excellent for exploring, but on its own it tests only strategy. Test mode puts
execution back for transposition (the player picks the sign) and offers the
two classic illegal moves. The general rule: **a move whose result the
interface computes is not tested by that problem.** In the prototype,
combining and dividing still compute the arithmetic, which is reasonable only
if that arithmetic is treated as already mastered.

### Logic and proof steps

The prototype is forward reasoning with cards: drop A onto A → B to derive B,
drop two non-implications together to conjoin them, drag one side of a
conjunction out. Lesson mode outlines the cards a dragged card can legally
combine with and previews the result; test mode accepts any drop and records
misconceptions. Dragology's own proof demo does backward and forward
reasoning by linking subformulas (Chaudhuri 2013; Actema, Donato, Strub &
Werner 2022), which covers full propositional natural deduction.

### Beyond these

Anything whose state has a natural picture and whose steps are local
rewrites: sorting and data-structure operations, permutations, automata,
lambda reduction, graph algorithms, probability trees, combinatorial
puzzles. The demo gallery shows most of these working.

### Where it doesn't fit

- Typed numbers and words (computation, estimates, definitions).
- Freehand drawing, scrubbing, or anything where the path of the pointer is
  the answer (the paper's stated limit).
- Explanations and proofs in prose (not auto-gradable anyway).
- Very large reachable sets: the paper measures about 1.5 s to start a drag
  with 512 target states. A continuous `vary` avoids this where the space is
  numeric (the rectangle uses it instead of 256 states).

## 4. A unified template

If adopted, each skill-test format becomes one content-package entry
(brainstorm 04's "templates, each with its component tags, generator and
answer checker"):

- state type and generator (fresh numbers or givens per problem),
- render function,
- move specs, with the two switches (illegal moves offered; previews shown),
- grader returning pass or the first unmet requirement,
- error map from illegal move types to named misconceptions.

The lesson and test versions are the same entry with the switches flipped,
so introducing a widget in a lesson costs nothing extra. Because each move's
target states are a list, a keyboard alternative (cycle through targets,
confirm) can be generated from the same specs, which matters for
accessibility. Graders and error maps are code and can be tested by
replaying known solutions and known mistakes, as the prototypes' tests do;
that makes AI-written problem templates checkable, unlike AI-written skill
lists.

## 5. Costs and risks

- **Maturity.** Research software at 0.2.0. The README says there is no
  documentation yet; the repository is ahead of the npm release. Expect API
  changes.
- **Platform.** React and SVG on the web. That matches the prototype's
  decided platform (a browser game, [`decisions.md`](../decisions.md)). A
  later desktop companion app would need a web view, or a port of the idea
  (the paper sketches what SwiftUI or Compose would need).
- **Previews give answers away by default.** Every test needs a deliberate
  check of what its previews and its offered moves reveal.
- **Touch.** One touch at a time; fine for single-finger dragging on
  phones.
- **Authoring.** Listing reachable states is the hard part for authors
  (the paper's main finding). For our formats the lists are short and
  natural (moves of a rule system), which is the easy case.

## 6. The prototypes

[`prototypes/dragging/`](../../prototypes/dragging/): `npm install`, then
`npm run dev`. `npm test` runs the model tests (each problem solved by its
intended moves, and each named misconception produced by its illegal move).
Five tabs:

| Tab | Moves | Grader |
|---|---|---|
| Compass & straightedge | segment, circle | Euclid I.1 and I.10 |
| Linear equations | reorder, transpose, combine, divide | solved, and still equivalent; names the first bad move |
| Proof steps | modus ponens, ∧ introduction, ∧ elimination | goal derived soundly |
| Area & perimeter | drag the corner | area and perimeter; blind guess rate shown |
| Fractions on a line | drop on a tick | every fraction on its tick; blind guess rate shown |

The test-mode previews are hidden by `blind`
(`prototypes/dragging/src/blind.ts`), a custom Dragology modifier that keeps a
drag's drop state but renders the starting state instead.

## For the project lead

1. Should Dragology be the default for the prototype's construction and
   place formats (it fits the decided browser platform), with typed input
   kept for bare computation and audits?
2. Should "which moves are offered" and "what is previewed" be standard,
   recorded fields of every problem template, as the components it does or
   doesn't test?
