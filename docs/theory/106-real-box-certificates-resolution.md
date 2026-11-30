# 106. Certifying real parameter boxes: similarity reduction and interval cells

**Status:** research (Claude, 2026-11-30); proposed rule (§6), for review: §5 measured the interval replay of §3, which cannot decide exact incidences, so §3 is withdrawn and §6 replaces it. Governs: note 15 §7.18 rule 12 for families with real ranges; the resolution of problem 38 §6 cell format; a subject's certify stage. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 15 §7.18 rule 12 certifies a family over its
declared parameter set Θ. When a family's parameters are real ranges
(`{"range": [lo, hi], "real": true}`, procedure-p since 2026-11-30), Θ is
uncountable, so it has no enumeration and must be certified by cells, each
with a checked proof (resolution of problem 38 §6). No subject yet has
such a certificate. The first subject with real ranges has 29 sampled
families whose supports the record stores as outstanding, so
`check.py --stage translate` fails on exactly those 29, and no item of
theirs can be compiled for play. This note asks what cell certificate is
sound for such families and buildable by a tool, and whether it follows
from existing text or needs the outside researchers (CLAUDE.md rule 2).

**Inputs.**
- Resolution of problem 38 §6, obligations 1–4. In particular: "Each
  obligation must be checked in a decidable language or discharged by a
  checked mathematical proof", and "A parameterized transition table with
  decidable cell guards and proved commutation equations can be checked
  in exactly the same way. The existence of finitely many sampled graphs
  does not prove a partition." Also its "Restriction of Θ" paragraph and
  its limit theorem: "an incomplete symbolic search must report the
  uncovered cell or unproved implication."
- Note 15 §7.18 rule 12, and check.py's translate stage: cells are boxes
  in the declared parameters. They come either from cuts
  (`construct.cells_from_cuts`) or from a hand-given partition that
  `_partition_check` tests for disjointness and representatives. Each
  cell needs a proof file.
- Notes 65, 70 and 83: the box. It leaves out every configuration whose
  readings are within a margin (1°, or the side ratio 1/5) of a relation
  no declaration holds. It snaps a declared relation that lies within
  the margin.
- The first subject's declarations, measured (counts only, rule 10). Each
  family's parameters are of three kinds: a rotation (a full turn), one
  overall length that only sets the scale, and the rest, which fix the
  figure's shape. Some families give point coordinates instead, with
  2n coordinates for n points. Taking out rotation and scale (and, for
  coordinates, the four parameters of a similarity) leaves the shape
  dimension. Over the 29 families it is 0 for 3 families, 1 for 8, 2 for
  8, 3 for 4, 4 for 4, and 22 for 1; 1 family is not classified by this
  rule.
- The sweep stage (note 70 L5): 17,000 draws and 113,394 grid draws kept,
  with 0 failures. That is evidence, not a certificate (§6: "sampled
  graphs do not prove a partition").

## 1. The options

- **O0, status quo.** The supports stay outstanding. The 29 families
  are reported and never built.
- **O1, interval cells.** Each cell is an axis box. Its proof is a
  replay of the family's solver and of every check, run in interval
  arithmetic with outward rounding over the whole cell. A cell is proved
  when every comparison the replay makes is decided on it.
- **O2, written proofs.** Each family gets a mathematical proof that every
  stored method replays over Θ, checked by reviewers.
- **O3, a finite lattice.** Θ is redeclared as a finite grid and
  enumerated.

## 2. What follows from the inputs

**O3 fails rule 12's mass statement.** A grid has measure zero under the
declared continuous law, so as a restriction of Θ it loses all its mass
(§6, "Restriction of Θ"). Redeclaring the law as discrete changes the
sampled target, which note 39 fixes from the sources. The grid is also
not small: at the display's resolution (640 px on a side) a family with
three real parameters has about 2.6·10⁸ points. O3 is out.

**O1 is a decidable language in §6's sense.** Interval arithmetic with
outward rounding is sound: the computed interval contains every value
the operation takes over the cell. So a comparison decided on intervals
is decided for every θ in the cell. A replay in which every comparison is
decided is therefore "a parameterized transition table with decidable
cell guards". A program checks it by rerunning it, which is a
reproduction (CLAUDE.md rule 12), not a sample.

**O1 terminates where the box keeps a margin.** Every check a stored
method makes needs a strictly weaker condition than the box imposes:
a construction needs a crossing to exist, which needs an angle above 0,
and the box keeps every reading at least 1° from such a boundary. So on
Θ's closure each check holds with a positive margin. Then a small
enough cell decides it. A cell that straddles Θ's boundary is either
decided, or shown outside Θ by an interval proof that a declared bound
fails throughout it.

**Where O1 is costly, and the reduction that helps.** Near the boundary
the number of cells grows like (1/h)^(d−1) in d dimensions. With h about
the margin (1° ≈ 0.017 of a turn), d up to 2 costs a few hundred cells,
and d = 4 costs around 10⁵. The rotation and the overall scale do not
change any check that reads only angles, ratios of lengths, orientation
and incidence. If every check and every box reading is of that kind, a
cell may span the whole range of those parameters. Then d is the shape
dimension measured above: at most 2 for 18 of the 29 families (corrected: a family with two rotations has only one that is a similarity of the whole figure; readers A and B of the stopped round 1).

**O2 is sound but not built by a tool.** Its proofs are judgments, and
each would need two independent reviews (decision 2026-11-30, note 96)
for every family. It is the fallback for a family whose cells O1 cannot
decide.

**The derivation separates the options.** O1 is sound by the inputs'
own text, and a tool builds it. O2 covers what O1 leaves. O0 keeps
nothing that O1 would lose, since O1 certifies only what it decides and
reports the rest. So there is no ask. The rule follows.

## 3. Rule

1. **Cells.** A family with real ranges is certified by explicit axis
   boxes in its declared parameters (check.py's hand-given partition,
   tested for disjointness and representatives). The boxes are made by
   bisection. The certify tool starts from the declared box and splits
   the cell along its widest shape parameter, until each cell is proved,
   shown outside Θ, or at the depth bound.
2. **The proof of a cell** is the interval replay. The family's solver
   and every check of every stored method run with each parameter set to
   the cell's interval. Every arithmetic operation and elementary
   function is rounded outward, and every comparison must be decided on
   the whole interval. The record of a proved cell names the solver and
   productions by their content hashes. check.py reproduces it by
   rerunning the replay on that cell.
3. **Similarity parameters.** A parameter may span its whole range in
   every cell only when a written lemma proves that no check, box reading
   or snap depends on it. That means rotation, and translation or overall
   scale where they are parameters. The lemma is a checked proof, read
   against the code and reviewed like any proof file. Until it passes, the
   parameter is cut like the others.
4. **Outside Θ.** A cell where an interval proof shows a declared bound
   failing throughout is outside Θ, and it is recorded as such.
5. **Uncovered.** A cell still undecided at the depth bound is uncovered.
   Its measure is recorded. The family is then either restricted to its
   proved cells, with the lost cells and their mass under the declared law
   (§6 "Restriction of Θ"), or certified for those cells by a written
   proof (O2). It is never certified by its sweep.
6. **Evidence and freeness over Θ.** In a proved cell, every decided
   branch fixes the replay's discrete structure: which steps occur, which
   points, lines and facts are visible, and which cards apply. So m and a
   are constants there. Where m depends on lengths (places along an
   object), the tool records its interval. The least e per (type, template)
   is taken over every proved cell's lower bound. A commit is free over Θ
   (note 91 rule 5) when it is free in every proved cell.
7. **Depth bound.** The tool records the bound it used. A larger bound
   only splits cells further, so it never undoes a proof.

## 4. What this does not settle

- Whether every production's numeric code can run on intervals
  unchanged. Any operation without an outward-rounded interval form
  makes the replay refuse; it never guesses. This is an engineering
  matter, measured by the certify tool.
- The family with shape dimension 22 is likely uncovered at any feasible
  bound, so rule 5 applies to it.
- Cells along point coordinates: for a family given by coordinates,
  rotation and scale are not single parameters, so rule 3 does not apply
  and the cells are in all 2n coordinates.

## 5. Measured: the interval replay does not decide exact incidences (2026-11-30)

A prototype ran §3's replay: the family's real solver and every check,
with each parameter an outward-rounded interval, `math` functions and
`min`/`max` given interval forms, and rounding taken as monotone. It used
the simplest family, whose shape dimension is 0.

- At a single point, every parameter a zero-width interval, the replay
  passes: the solver, the step checks, the figure findings and the
  family's checker all agree with the float run.
- On a cell 0.001 wide in its length and 0.1° wide in its rotation, one
  replay meets 412 comparisons that no interval decides. 238 are one
  incidence test (|cross product| < ε, ε about 10⁻⁹), and 152 are two
  reach tests (`lo > reach + 1e-9`, `reach >= 1 - 1e-9`). 18 compare two
  angles that are equal by the figure's symmetry, and 4 compare equal
  lengths.
- These relations hold identically over the cell: a point constructed on
  a line is on it for every θ. So an interval of positive width always
  straddles the test's threshold, however small the cell. Exploring both
  outcomes at each undecided comparison does not terminate within 64
  choices.

So §2's claim that "on Θ's closure each check holds with a positive
margin" is false for exact relations, and §3's rule cannot be built on
the code as it stands. The margin argument holds only for the strict
relations, those the box keeps at least 1° from a boundary.

**What remains.** Each of these is a new A4 option, still to be
evaluated before any rule or ask:
- **O1′.** Decide exact relations symbolically, as identities in θ, for
  example from each point's construction. Decide strict relations by
  intervals. This changes how the productions test incidence, which is a
  kernel change.
- **O2.** Written per-family proofs, as in §1.
- **O0.** The status quo.

## 6. A4 again, and the rule

**What the stopped round 1 found, beyond §5** (readers A and B; nothing
recorded):
- Exact incidences are tested against EPS = 10⁻⁷ and are zero by
  construction. So an interval replay would need cells about 10⁻⁷ wide,
  which agrees with §5.
- A snap flips at a margin surface inside Θ. A cell that crosses the box's
  rejection surface stays split at every depth. Proving a cell's checks
  over the whole cell and certifying cell ∩ Θ avoids this.
- Rotation changes evidence as well as checks. place-on's places are
  spaced by the scale of an axis-aligned frame, so m depends on the
  rotation. A similarity lemma about the checks says nothing about the m
  and a that rule 6 reads.
- check.py's hand-given partition tests coverage only when every axis is
  a list of values. Real-axis cells are not tested for coverage, and the
  code calls that path a residual.

**The options now.**
- **O0, status quo.**
- **O1′.** Exact relations decided symbolically and strict ones by
  intervals. This needs every incidence test in the productions to know
  how its point was constructed: a kernel change across the productions.
  The cells and the evidence bounds of rule 6 would still have to cover
  rotation, and check.py's real-axis coverage gap would still remain.
- **O2, written proofs, one cell per family.** One cell is the whole
  declared box, as `construct.cells_from_cuts` makes it with no cuts, so
  coverage holds by construction and no partition check is needed. It
  certifies cell ∩ Θ. Its proof file is a checked mathematical proof, read
  by two independent reviewers (note 96).

**A4.** O1′ and O2 are both sound forms under §6 of the resolution of
problem 38, and each certifies all of Θ where it succeeds. So the
objective (rule 12's certificate over Θ, with any lost mass stated) ties
between them where both succeed. That is A4's first exit, so there is no
ask, and this note decides on what remains:
- O1′ needs a kernel change across the productions before any family is
  certified.
- O2 can start at once, needs no change to the procedure's tools, and is
  also O1′'s fallback.
- O0 is kept for each family until its proof passes.

**Rule (replaces §3).**
1. **One cell.** A family with real ranges is certified by one cell, the
   declared box (`cells_from_cuts` with no cuts). The cell's proof file
   lives beside the content, at `content/<subject>/proofs/<family>.md`.
2. **What the proof shows**, for every θ in the box that the box keeps
   (cell ∩ Θ), with the snap applied:
   - (a) the solver completes, and every stored method replays, every step
     accepted by its production;
   - (b) the family's checker accepts each method's last result;
   - (c) a lower bound on e for every (step type, selected template) the
     family uses, with m and a bounded over Θ, rotation included;
   - (d) the free commits are free at every θ (note 91 rule 5).
3. **Shared lemmas.** Lemmas used by many families (exact incidences hold
   by construction; what the checks read is similarity-invariant; how the
   places of place-on are counted) are written once in
   `content/<subject>/proofs/lemmas.md`. They are reviewed like the
   family proofs.
4. **The sweep and grids are not a proof.** A family proof may cite them
   only as a check that its statements agree with the code. Until its proof
   passes, a family's support stays outstanding (O0).
5. **The record** reads each passed proof's path into the family's
   support (`method` "cells", one cell, `proof` the file). check.py
   already requires the file to exist.
