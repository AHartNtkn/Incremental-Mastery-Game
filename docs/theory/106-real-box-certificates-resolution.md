# 106. Certifying real parameter boxes: similarity reduction and interval cells

**Status:** research (Claude, 2026-11-30); round 3, proposed rule (§8.5), for review. §§1–6 (round 1) and §7 (round 2) are superseded by §8; each failed both of its reviews. §8 rebuilds A1–A4 with procedure/ask.py as it stands after note 105 (draft docs/ask-drafts/real-box-certificates-3.json, with its exit record). The construction exits at A4 with the options separated, so there is no ask. The question is §8.1's A1. Governs: note 15 §7.18 rule 12 for families with real ranges; content/euclid-book1/procedure/domain/families.json params; content/euclid-book1/procedure/tools/record.py supports. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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

> **Superseded by §7 (round 2).** Kept as round 1's record; nothing in §§1–6 or in the question and inputs above is live.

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

> **Superseded by §7 (round 2).**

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

> **Superseded by §7 (round 2).** Withdrawn in round 1 already (§5).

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

> **Superseded by §7 (round 2).**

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

> **Superseded by §7 (round 2), with two corrections (round 1 review 2, F5).** The incidence test's tolerance is EPS = 1e-7, not 1e-9. An identically held relation is decided once its enclosure is narrower than the tolerance, so "however small the cell" below is false: at a cell width of about 1e-11 the replay decides every comparison except one `min` tie (`productions.py` line 287) that a zero-width point also meets. That is a cost, about 3.6e13 cells for a full turn of the simplest family, not an impossibility.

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

> **Superseded by §7 (round 2).** Its A4 took a tie exit A4 does not have and chose O2 by tie-breakers no input supplies (round 1 reviews 1 and 2, F1).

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

## 7. Round 2: the construction, A1–A4

> **Superseded by §8 (round 3).** Both round 2 reviews (3 and 4) failed it. Its O3 declares the stored instances as Θ, which rule 14 and resolution 38 §6 exclude. Its A1–A4 were set under an ask.py that note 105 had replaced, and its draft, `docs/ask-drafts/real-box-certificates.json`, carries no exit record. That draft is kept as round 2's record and is not live.

Built with `procedure/ask.py` from A1, as both round 1 reviews asked (decision 2026-11-30 "A question a well-defined question can settle goes to the researchers"; note 105 adopted). A4 separates the options, so the construction stops there. There is no ask, and this note decides.

### 7.1 Decision record (A1)

**Decided:** the certificate form by which note 15 §7.18 rule 12 certifies the parameter support of a family whose declared parameters are real ranges. This also settles whether the first subject's 29 sampled families with outstanding supports can be certified.

**Lands in:** `docs/theory/15-skill-structure-formulation.md`, `content/euclid-book1/procedure/tools/record.py`, `content/euclid-book1/procedure/domain/families.json`, `content/euclid-book1/TRANSLATE.md`.

**Options:**
- **O0.** No certificate. Each such family's support stays outstanding, and `check.py --stage translate` fails on it by name.
- **O1.** Interval replay over cells of the real box, each cell decided by interval arithmetic on the productions as they are.
- **O1′.** Exact relations decided symbolically and strict ones by intervals. This needs every incidence test to know how its point was made.
- **O2.** One cell per family (the declared box), with a hand-written proof of resolution 38 §6 obligations 1–4, read by two reviewers.
- **O12.** O1′ where it decides a family, and O2 for the rest.
- **O3.** The family declares a finite parameter set, its stored instances, and rule 12 enumerates it. Every instance is replayed and checked by the stages that check a bank problem now.

**Status quo:** O0.

### 7.2 Inputs (A2)

| Input | Kind | Value | Source |
|---|---|---|---|
| `rule12` | objective | Certify the whole declared parameter set Θ: enumerate a finite Θ; for an infinite Θ give finitely many cells covering Θ with a bidirectional replay correspondence per cell (resolution 38 §6 items 1–4). An incomplete search reports the uncovered cell as an outstanding obligation, and the family is not certified. A restricted Θ′ is a different declared scope, with its lost cases and mass recorded. | docs/theory/15-skill-structure-formulation.md §7.18 |
| `obligations` | constraint | Each obligation is checked in a decidable language or discharged by a checked mathematical proof. For a finite Θ, enumerate it: exhaustive tables certify every compliant explicitly finite instance with total, inspectable primitives. | docs/theory/38-hands-on-task-resolution.md §6 |
| `restriction` | constraint | A release on Θ′ is a different declared scope. Conditioning D on Θ′ needs D(Θ′) > 0, and an empty or zero-mass retained support cannot be sampled by that rule. | docs/theory/38-hands-on-task-resolution.md §6 |
| `no_new_law_from_samples` | constraint | A translation of sampled instances never authorizes a different target distribution, an unproved family, or an edge inferred from two labels on one trace. | docs/theory/15-skill-structure-formulation.md §7.18 |
| `computed` | constraint | A value the procedure determines is computed by its function. A check stays only as judgment and proof that no function can decide ("Construct, don't check"). | CLAUDE.md |
| `detection` | constraint | A full theory review detects a defect with probability 0.199 to 0.507. Two independent reviewers read each round. | 2026-11-30. Two independent reviewers read each review round of a theory note (note 96, note 92 C2) |
| `real_ranges` | constraint | A range marked real is the reals in [lo, hi]; it has no enumeration and is certified by cells. An unmarked range is the integers in it. A listed parameter is its values. | 2026-11-29. A declared range is integers unless marked real; real ranges are certified by half-open cells |
| `scope` | model | Book I's parameters range over declared boxes, each narrower than the wording and recorded as restricted. The generator draws each range uniformly (`sweep.py`, `rnd.uniform`). | content/euclid-book1/DOMAIN.md |
| `code` | model | The certified object is the productions and stages as they run: incidences tested with EPS = 1e-7, reach tests with 1e-9, coordinates rounded to 9 places. The frame is axis-aligned, so the places and m depend on rotation. | content/euclid-book1/procedure/productions.py |
| `served` | operating point | Items are compiled from the bank's stored problems only, one per sampled family now (`bank_params.json`). No item is ever built at a θ the bank does not store. | interfaces/scripts/compile_items.ts |
| `families` | operating point | 29 kept sampled families with real ranges, every support outstanding. 5 are refused under rule 7(d). 124 anchors are certified by enumeration over their one stored instance. | content/euclid-book1/procedure/translation.json |
| `interval_cost` | parameter | An interval replay decides every comparison only at a cell width of about 1e-11: about 3.6e13 cells for a full turn of the simplest family. At width 1e-3, 412 comparisons are undecided. | docs/reviews/theory/106-real-box-certificates-review-2.md |
| `anchor_precedent` | parameter | An anchor's Θ is its one stored, step-checked instance, certified by enumeration (`thetas` [{}]). | content/euclid-book1/procedure/tools/record.py |

**Constraint search.** The components searched were note 15 §7.18 rule 12, `domain/families.json`, `tools/record.py`, `construct.param_domain` and check.py's translate supports. The terms searched in `docs/decisions.md` and `docs/principles.md` were: real, range, cells, certif, Θ, parameter, support, variet, generali, transfer, memoriz, fresh, instance, per family, uniform, proof, reviewer. No hit makes the continuous box mandatory, and none prices the variety of a family's figures. The hits on "variety" (principles §10) concern the world's visuals.

### 7.3 Domain (A3)

**Start states:** the build as it stands. That is the record after the translate stage, with every sampled family's support outstanding. The reachable states are those the pipeline's stages produce from the declarations and the bank.

- **Simplest:** one kept sampled family of shape dimension 0 (rotation and scale only), with its one stored bank instance. Source: docs/reviews/theory/106-real-box-certificates-review-2.md.
- **Operating point:** the 29 kept sampled families with real ranges, one stored bank instance each, as the record holds them. Source: content/euclid-book1/procedure/translation.json.

### 7.4 Evaluation of every option (A4)

| Option | Families certified (simplest instance; operating point) |
|---|---|
| O0 | 0 of 1; 0 of 29 |
| O1 | 0 within any run the build can make: the simplest instance alone needs about 3.6e13 cells |
| O1′ | between 0 and 29, never above; not evaluated (a kernel change comes first, and the bounds on m and a over rotation are not worked out) |
| O2 | between 0 and 29, never above; each proof passes two reviewers whom a defect escapes with probability 0.24 to 0.64, and it covers exact geometry, not the code's tolerances |
| O12 | between 0 and 29, never above; the better of O1′ and O2 family by family |
| O3 | 1 of 1; 28 of 29 now and 29 of 29 once the item compiler compiles suppose steps (owed under every option), on the declared finite scope, with the old box's whole mass recorded as lost |

**Free guarantee:** no option certifies more than the 29 kept families. Every option keeps the 5 refused families refused and the 124 anchors certified.

**The objective's text.** Row `rule12` asks for a certificate of "the whole declared parameter set Θ". Its own words fix three things the comparison turns on.
1. For a finite Θ the certificate is enumeration. Row `obligations` says "exhaustive tables certify every compliant explicitly finite instance with total, inspectable primitives".
2. For an infinite Θ the certificate is cells, each with a proof checked "in a decidable language or ... a checked mathematical proof".
3. Θ may be restricted: "a restricted Θ′ is a different declared scope", with its lost cases and mass recorded.

The objective counts the families whose declared Θ is certified. It puts no price on a restriction beyond recording it. Row `restriction` refuses one use of a restriction: sampling the old law conditioned on a zero-mass Θ′. Row `no_new_law_from_samples` refuses one claim: that sampled instances certify a law other than the one declared.

**O0** certifies 0. It is the status quo.

**O1** is buildable but cannot be run. Row `interval_cost` measures it: every comparison is decided only at a cell width of about 1e-11, about 3.6e13 cells for a full turn of the simplest instance. Within any run the build can make, its value is 0 on the simplest instance and at the operating point.

**O1′** lies between 0 and 29. Before any family is tried, every incidence test in the productions must carry how its point was made (row `code`). The evaluation also has to bound the evidence counts m and a over rotation, because the frame is axis-aligned. Neither part has been done, so its value at the operating point is not known.

**O2** lies between 0 and 29. A proof is about exact geometry, but the certified object decides by tolerances (row `code`), so each proof also owes an error analysis of the code. A defect in a proof escapes both reviewers with probability between 0.493² ≈ 0.24 and 0.801² ≈ 0.64 (row `detection`). Row `computed` requires the checks that a function can decide to be computed. O2 proves them by hand.

**O12** takes the better of O1′ and O2 family by family. It lies between 0 and 29.

**O3.** Row `served` says no item is built at a θ the bank does not store: today that is one instance per family. O3 declares each family's Θ to be its stored instances. That is a finite Θ, so `rule12` certifies it by enumeration: each instance is replayed and checked by the stages that already check every bank problem.
- All 29 instances pass the trace and translate stages now. All but one compile. That one waits on the item compiler's suppose step, which is outstanding for that family under every option, because each option's certificate includes the item's replay.
- Its value is therefore 28 of 29 now, and 29 of 29 once the compiler compiles suppose steps. On the simplest instance it is 1 of 1. The same form certifies the 124 anchors (row `anchor_precedent`).
- What it gives up is recorded. Under the old law (row `scope`, uniform on the box), the finite Θ has mass 0, so the old box's whole mass is the lost mass.
- It meets row `restriction`, because nothing samples the old law conditioned on Θ′. The new law is uniform over the stored instances.
- It meets row `no_new_law_from_samples`, because it claims nothing about the box. The record states that the scope is the stored instances, and the sweep stays evidence about the box only.

**Comparison.** O3 attains the free guarantee's upper bound, less only what every option owes the compiler, with certainty and at once. O1′, O2 and O12 each attain at most that, and only in the states where every one of their family certificates succeeds. O0 and O1 attain 0.
- So O3 weakly dominates every other option on the objective, in every state.
- It strictly dominates in every state where one of those options fails a family.
- Those states are not excluded: O2's proofs have a nonzero escape probability, and O1′'s bounds are not evaluated.

The options are separated, and O3 is decided.

The quantity on which O1′ or O2 could beat O3 is the lost mass of the old box. The objective records lost mass but does not rank by it. No input row prices it, and no constraint makes the box mandatory (see the search above). If a later decision makes the continuous box mandatory, that changes the objective, and this comparison restarts at A1.

### 7.5 Rule

1. **A sampled family's Θ is its stored instances.** Its parameter set is the finite set of the parameter values of its bank problems (`bank/<id>.json` `params`, after any snap).
   - While the bank holds one problem per family, `domain/families.json` declares each parameter as `{"values": [v]}`, where v is the stored value. `construct.param_domain` then reads a finite Θ, and `construct.enumerated_support` lists it.
   - The generator's box moves, unchanged, to the family's `box` key. The sweep and the stop grids read it, as evidence about the box only.
2. **The record certifies by enumeration.** `tools/record.py` writes each such support with:
   - `method` "enumerated";
   - `thetas`, the enumerated support;
   - `instances`, their number;
   - `covers`, the stages that check each bank problem: the trace stage's step check, the types stage's languages and counts, and the item compiler's replay.

   It refuses a family whose declared θ differs from a stored bank problem's params, and one with a declared θ that no bank problem stores. check.py's existing test of an enumerated support applies unchanged.
3. **The loss is recorded.** Each such support records `restricted`: the old box, and its lost mass under the box's uniform law, which is 1.0 (a finite Θ is null under it).
   - Nothing samples the box's law conditioned on Θ. The law is uniform over the stored instances.
   - Rule 4's checks are already computed on the stored instances only (row `served`).
4. **More than one instance per family** needs a declaration of a finite list of θ, which `construct.param_domain` does not read now (it reads products of listed axes). That declaration is owed when the bank first stores a second problem of one family. How many instances the bank stores per family is its own decision. The status quo is one.
5. **What it supersedes.**
   - `TRANSLATE.md` §4's "outstanding until each family's cell proofs exist".
   - `record.py`'s outstanding support for sampled families.

   A family whose per-instance checks have not all passed is not certified by this. Today that is the one whose problem waits on the compiler's suppose step: the item compiler's refusal stays that problem's outstanding obligation.

### 7.6 What this does not settle

- Whether a family's figures must range over a continuum. No input says so now. A decision that says so changes the objective and restarts this at A1.
- How many instances per family the bank stores (rule 4).
- Certificates for a subject that serves items at a θ the bank does not store. None does now (row `served`).

## 8. Round 3: the construction, A1–A4

Built step by step with `procedure/ask.py` after note 105 (ee35f1db or later). The draft is `docs/ask-drafts/real-box-certificates-3.json`. Its `exit` record is A4's second exit: the derivation decides. The draft holds every row's quote, the whole disposal of the units the A1 rows link, and the search terms. This section restates the draft; where the two differ, the draft governs.

### 8.1 Decision record (A1)

**Decided:** the certificate form by which note 15 §7.18 rule 12 certifies the parameter support of a sampled family whose declared parameters are real ranges.

**Lands in:** note 15 §7.18, `content/euclid-book1/procedure/tools/record.py`, `content/euclid-book1/TRANSLATE.md`.

**Rows of CLAUDE.md's table:** "Turn sampled problems into game tasks" and "Sample the domain".

**Component: certificate form.** Its scope is both A3 instances. Its values are:
- none (outstanding);
- interval cells;
- symbolic and interval cells;
- a written proof over one cell;
- symbolic and interval cells where they decide, and a written proof elsewhere;
- the stored instances as Θ. This value is excluded by note 15 §7.18 (rule 14, and rule 12's restriction, which conditions the law). See §8.4.

**Options**, each one setting of the component:

| Option | Certificate form |
|---|---|
| O0 | none (outstanding) |
| O1 | interval cells |
| O1′ | symbolic and interval cells |
| O2 | written proof, one cell |
| O12 | symbolic and interval cells where they decide, written proof elsewhere |

**Status quo:** O0.

### 8.2 Inputs (A2)

| Input | Kind | Quote or value | Source |
|---|---|---|---|
| `rule12` | objective | "Certify the whole declared parameter set." | note 15 §7.18 |
| `obligations` | constraint | "Each obligation must be checked in a decidable language or discharged by a checked mathematical proof." | resolution 38 §6 |
| `cells` | constraint | "Give finitely many inhabited cells and prove their disjoint union is Θ" | resolution 38 §6 |
| `correspondence` | constraint | "Prove in both directions the initial layout and source-method correspondence" | resolution 38 §6 |
| `masses` | constraint | "If masses vary, give the parameter formula and prove the required inequalities and ranking extrema." | resolution 38 §6 |
| `global_checks` | constraint | "Check §§1–5 and §7 on these records." | resolution 38 §6 |
| `restriction` | constraint | "If Θ is mandatory, any omitted parameter is a coverage failure." | resolution 38 §6 |
| `conditioning` | constraint | "An empty or zero-mass retained support cannot be sampled by that rule." | resolution 38 §6 |
| `no_new_law` | constraint | "In particular a successful translation of sampled instances cannot authorize a different target distribution" | resolution 38, What the builder records |
| `domain_D` | constraint | "Source material is used only to estimate D: its exercises, worked examples and exam problems are samples, and a generator can extend them." | note 15 §7.2 |
| `scope_first` | constraint | "A scope is a decision about which target to serve, made before P runs" | note 39, Result (S3) |
| `stored_domain` | constraint | "a template in the builder's own words with its parameters, their declared ranges and the constraints a generator must respect" | note 39, Result (S4) |
| `target` | constraint | "the Book I target is using the text's results and solving new problems; the text's own proofs are practice material, not things to reproduce." | decision 2026-11-26 "Book I target weights" |
| `book1_weights` | constraint | "Anthony's target sets the weight of *reproducing* to zero" | Book I DOMAIN.md, Classes and weights |
| `computed` | constraint | "Construct, don't check" | CLAUDE.md rule 12 |
| `detection` | constraint | "capture-recapture puts a full review's detection at 0.199 to 0.507 for theory" | decision 2026-11-30 "Two independent reviewers …" |
| `real_ranges` | constraint | "A real range has no enumeration (`enumerated_support` refuses it) and is certified by cells" | decision 2026-11-29 on real ranges |
| `book1_box` | model | the declared boxes paragraph ("Parameters range over declared …") | Book I DOMAIN.md, What is stored (S4) |
| `code` | model | The certified object is the productions as they run: incidences tested against EPS = 1e-7, reach tests against 1e-9, coordinates rounded to 9 places, the box applied inside the solver, and an axis-aligned frame, so the places and m depend on rotation. | `productions.py` |
| `families` | operating point | 34 sampled families with real ranges, one bank problem each. 5 are refused under rule 7(d), and 29 are kept with outstanding supports. | `tools/record.py` |
| `interval_cost` | parameter | The incidence tests are decided at cell width 1e-7. Every comparison a zero-width point decides is decided at about 1e-11. At 1e-3, 412 comparisons on the simplest family are undecided. A full turn at 1e-11 is about 3.6e13 cells. | round 1 review 2's check script |
| `grade4_precedent` | parameter | Grade 4's sampled families are certified over their whole declared integer ranges by enumeration, not over their bank problems. | grade 4 `tools/certify.py` |

The rendered note quotes each row's whole paragraph or list item (R2). The draft records the disposal of every unit the two rows link: 7 are cited by rows, and 20 are marked "does not bear", each with its reason.

**Search terms** used in `docs/decisions.md` and `docs/principles.md`: real, range, cells, certif, Θ, parameter, support, proof, reviewer, interval, memoriz, reproduce, new problems, variet, instance. The hits that bear are rows `target`, `real_ranges` and `detection`.

### 8.3 Domain (A3)

**Start states:** the build as it stands. That is the record after the translate stage, with every kept sampled family's support outstanding.

- **Simplest:** a kept sampled family of shape dimension 0. Its real parameters are a rotation and one length that sets the scale, so its declared box has two real axes. Source: `domain/families.json`.
- **Operating point:** the 29 kept sampled families, as the record holds them. Source: `tools/record.py`.

### 8.4 Evaluation of every option (A4)

| Option | Simplest instance | Operating point |
|---|---|---|
| O0 | 0 of 1 | 0 of 29, at every point |
| O1 | certified only by a run to width about 1e-11 (about 3.6e13 cells) | unknown, at most 29; never a family O1′ does not certify |
| O1′ | 1 where s₁ holds | the families where s₁ holds; at least O1 at every point |
| O2 | 1 where s₂ holds | the families where s₂ holds |
| O12 | 1 where s₁ or s₂ holds | the families where s₁ or s₂ holds; at least every other option at every point and family |

**Free guarantee:** no option certifies a family outside the 29 kept. Every option leaves the 5 refused families refused and the 124 anchors certified, and no option changes a declared box.

**The objective and its terms.**
- Row `rule12` is "Certify the whole declared parameter set." Its context is the family, and the declared parameter set is the one the domain stores. Row `stored_domain` says each family is stored "with its parameters, their declared ranges and the constraints a generator must respect". Row `scope_first` says a scope is "a decision about which target to serve, made before P runs".
- So the objective is read per family, on the box `families.json` declares, and no option may change that box.
- Row `no_new_law` closes the other way out: "a successful translation of sampled instances cannot authorize a different target distribution". That is why A1 excludes the stored instances as Θ. Rule 12's own restriction conditions the law, and row `conditioning` refuses a zero-mass support.
- Row `real_ranges` says a real range "has no enumeration ... and is certified by cells". So every option is a cell certificate or none.
- Rows `obligations`, `cells`, `correspondence`, `masses` and `global_checks` say what a cell certificate must show. They do not choose between a decidable check and "a checked mathematical proof": either one discharges an obligation.

**A point** is a state A4 leaves open, per family f:
- s₁(f): whether the symbolic-and-interval replay decides f's obligations within the build;
- s₂(f): whether a written proof of f's obligations passes its two reviewers.

Neither is evaluated here. O1′ has not been built and needs a change across the productions (row `code`), and no proof has been written.

**Each option, family by family:**
- **O0** certifies no family at any point.
- **O1** certifies f when an interval replay on the productions as they are finishes. On the simplest instance that needs a width of about 1e-11, about 3.6e13 cells for a full turn (row `interval_cost`). No input row bounds the build's compute, so its value is "certified if run to that width".
- **O1′** certifies f wherever O1 does, because it can use the same cells. It also certifies f wherever deciding the exact relations symbolically shrinks the cells enough (s₁(f)). So O1′ ≥ O1 at every point, for every f.
- **O2** certifies f exactly where s₂(f) holds. Its proof must cover what row `code` names (tolerances, rounding, the box inside the solver), or it does not certify that code. Row `detection` gives how often such a proof is wrong: with two readers, a defect escapes both with probability 0.493² ≈ 0.24 to 0.801² ≈ 0.64 (with one reader, 0.49 to 0.80). That is a property of the certificates row `obligations` accepts, not a separate objective.
- **O12** certifies f where s₁(f) or s₂(f) holds. So at every point and for every f: O12 ≥ O1′ ≥ O1, O12 ≥ O2, and O12 ≥ O0.

**Comparison, by brief 5's test.** The test is taken at each point, context by context. No row sources an aggregate over families.
- At every point and for every family, O12 is at least every other option.
- It is strictly above O0 wherever any certificate succeeds, and strictly above O1′ or O2 wherever only the other one succeeds.
- Every other option is weakly dominated by O12. The status quo O0 is among them, so it could not stand as a no-decision row either.

The options are separated, and O12 is decided.

**Row `computed`** orders the two parts inside O12. What the symbolic-and-interval replay decides is computed. A written proof covers only what the replay leaves undecided.

### 8.5 Rule

1. **O12.** A sampled family with real ranges is certified by cells of its declared box (`construct.cells_from_cuts`). Each cell's obligations (resolution 38 §6, items 1–4) are decided by a symbolic-and-interval replay wherever that replay decides them. Only what the replay leaves undecided is discharged by a written proof, read by two reviewers.
2. **First build step.** The productions record how each point is made, so that an exact relation (a point on a line it was constructed on, an equality the construction makes) is decided symbolically, and strict relations are decided by intervals over the cell. Three things go with this:
   - the cells bound m and a over rotation (row `masses`);
   - check.py tests coverage of real-axis cells, which it does not do now;
   - the record runs rule 8 and rule 11 on the certified bounds, not on the bank's one instance.
   This is a change to kernel files. It is licensed by a decision citing this note once the note is adopted, and it is reviewed under the workflow correction.
3. **Until a family's certificate passes,** its support stays outstanding and check.py reports it by name (rule 12), as now.
4. **Declarations do not change.** `domain/families.json` keeps its boxes. No stage below Sample rewrites them (rows `scope_first`, `stored_domain`).

### 8.6 What this does not settle

- Whether s₁ holds for any family. That is the first build step's measurement, on the simplest instance first.
- The proof format for what the replay leaves. It is written when the replay's undecided remainder is known.
- Whether a declared box should be narrowed to {θ | P(θ)} for a family whose template fails somewhere in it. That is rule 12's restriction with the law conditioned, and it is a decision for that family when a certificate finds such a θ.
