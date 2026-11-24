# Dragging skill tests

Five skill-test interfaces built with [Dragology](https://github.com/declarative-dragging/dragology)
(declarative dragging, Horowitz, Blinn & Heer, UIST 2026). The reasoning is in
[`docs/brainstorm/06-declarative-dragging-for-skill-tests.md`](../../docs/brainstorm/06-declarative-dragging-for-skill-tests.md).

```
npm install
npm run dev     # open the printed URL
npm test        # model tests: intended solutions pass, named mistakes are named
```

Each interface is a model state, a move set (the states each drag can reach),
and a grader over the final state. Every drop is logged as a named move.
Lesson mode offers only legal moves and previews results; test mode offers
illegal moves too and hides previews (`src/blind.ts`).

| Folder | Interface |
|---|---|
| `src/geometry` | Compass and straightedge (Euclid I.1, I.10) |
| `src/algebra` | Linear equations by moving terms |
| `src/logic` | Forward proof with cards |
| `src/arith` | Area and perimeter; fractions on a number line |

These are interface prototypes. The move names are each interface's rules,
not a proposed skill breakdown.
