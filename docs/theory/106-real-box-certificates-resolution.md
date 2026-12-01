# 106. Certifying real parameter boxes

> **Withdrawn 2026-12-01** by decision "Process has to earn its place" (docs/decisions.md). The process this note designs or tunes is removed; kept as history only. Do not apply it or continue its rounds.

**Status:** research (Claude, 2026-11-30); round 15, stopped at A2's exit (§14), for review. §§1–13 are rounds 1–14; each failed at least one of its reviews and is superseded by §14. Round 15 rederives from A1. Its draft is docs/ask-drafts/real-box-certificates-15.json, with its exit record. Two inputs have no source: `proof_reach`, and `float_bound` (an error bound or exact decision for every computation on the certified path, on a fixed interpreter and library). So no rule is proposed and no ask is built. What follows a refuted cell is a separate decision, taken before this one lands. §14.3 is the program index. The status quo runs meanwhile. The question is §14.1's A1. Governs: P §7.18 rule 12 for families with real ranges; content/euclid-book1/procedure/domain/families.json params; content/euclid-book1/procedure/tools/record.py supports. Update this line and the index row when it becomes a rule.

**The question.** P §7.18 rule 12 (`procedure/P.md`) certifies a family over its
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

> **Superseded by §9 (round 5).** Rounds 3 and 4 (reviews 5–8) failed both readers each. Round 4's open findings are carried into §9. These include: a release on Θ′ without rule 4's recompute; a failing cell not told apart from an undecided one; "seek another realization" missing; two readings of "no function can decide" and of the release's scope; and no method carrying an exact relation to the code's float tests. The drafts real-box-certificates-3 and -4 are kept as those rounds' records.

Built step by step with `procedure/ask.py` after note 105. Round 4 patches this section in place (note 103 R2: round 3 rederived it, so round 4 patches it). The draft is `docs/ask-drafts/real-box-certificates-4.json`, and its `exit` record is A4's second exit: the derivation decides. Round 3's draft, `real-box-certificates-3.json`, is kept as that round's record. The draft holds every row's quote, the disposal of every unit the A1 rows link, and the search terms. This section restates the draft; where the two differ, the draft governs.

### 8.1 Decision record (A1)

**Decided:** two things.
- The certificate form by which note 15 §7.18 rule 12 certifies the parameter support of a sampled family whose declared parameters are real ranges.
- What the support is when some of its cells fail.

**Lands in:** note 15 §7.18; `content/euclid-book1/procedure/tools/record.py`; `content/euclid-book1/TRANSLATE.md`; `procedure/check.py`; `procedure/construct.py`; `content/euclid-book1/procedure/productions.py`.

**Rows of CLAUDE.md's table:**
- "Turn sampled problems into game tasks";
- "Sample the domain";
- "Change the workflow (a stage, tool, constructor, check, gate, guard, rule, or the ask construction)".

**Component 1: certificate form.** Its scope is both A3 instances. Its values:
- none (outstanding);
- interval cells;
- symbolic and interval cells;
- symbolic and interval cells, exact algebra for what they leave, and a written proof only for what no function decides.

Four values are excluded:
- **The stored instances as Θ**, by note 15 §7.18.
- **Interval cells with a written proof for the rest**, by CLAUDE.md rule 12: a written proof only for what no function can decide.
- **A written proof over one cell**, by the same rule.
- **Symbolic and interval cells with a written proof for the rest**, by the same rule.

**Component 2: failing cells.** Its scope is both A3 instances. Its values:
- outstanding until every cell passes;
- restricted: the passing cells are kept, the lost cases and mass are recorded, and the law is conditioned.

**Options**, each one setting of both components:

| Option | Certificate form | Failing cells |
|---|---|---|
| O0 | none | outstanding |
| O1 | interval cells | outstanding |
| O1R | interval cells | restricted |
| O1′ | symbolic and interval cells | outstanding |
| O1′R | symbolic and interval cells | restricted |
| O13 | symbolic and interval, exact algebra, proof only for what no function decides | outstanding |
| O13R | the same | restricted |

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
| `computed` | constraint | "A check stays only as a reproduction of a construction, an independent oracle (a family's ✓), or judgment and proof that no function can decide" | CLAUDE.md rule 12 |
| `detection` | constraint | "Content reviews keep one reviewer until content's detection is narrowed." | decision 2026-11-30 "Two independent reviewers …" |
| `keep_passing` | constraint | "In the cell procedure keep the passing cells, refining cells across a threshold if needed." | resolution 38 §6 |
| `support_format` | constraint | "a restricted scope adds `restricted`, `lost`, `lost_mass`, `lost_thetas`" | procedure/README.md, What every subject must store |
| `estimate_only` | constraint | "Source exercises only estimate the target distribution (note 15 §7.2)." | decision 2026-11-25 "Skills come only from procedure P …" |
| `proof_judgment` | constraint | "whether a cell's proof is valid: none of these is decidable by a function" | note 56 §3 |
| `grade4_check` | constraint | "`prove.py` checks the step types the proof names, per-cell" | decision 2026-11-26 "Grade 4 certificates: what the checks implement" |
| `workflow_procedure` | constraint | "Name the rule the change implements and where it lives" | workflow-correction.md, the procedure |
| `real_ranges` | constraint | "A real range has no enumeration (`enumerated_support` refuses it) and is certified by cells" | decision 2026-11-29 on real ranges |
| `book1_box` | model | the declared boxes paragraph ("Parameters range over declared …") | Book I DOMAIN.md, What is stored (S4) |
| `code` | model | The certified object is the productions as they run: incidences tested against EPS = 1e-7, reach tests against 1e-9, coordinates rounded to 9 places, the box applied inside the solver, and an axis-aligned frame, so the places and m depend on rotation. | `productions.py` |
| `families` | operating point | 34 sampled families with real ranges, one bank problem each. 5 are refused under rule 7(d), and 29 are kept with outstanding supports. | `tools/record.py` |
| `interval_cost` | parameter | The incidence tests are decided at cell width 1e-7. Every comparison a zero-width point decides is decided at about 1e-11. At 1e-3, 412 comparisons on the simplest family are undecided. A full turn at 1e-11 is about 3.6e13 cells. | round 1 review 2's check script |
| `grade4_precedent` | parameter | Grade 4 records 186 supports: 172 enumerated, 4 enumerated and restricted with lost cases and mass, and 10 by cells. Each cell has a written proof whose mechanical part `prove.py` replays, and a failed replay refutes the proof. | grade 4 `tools/prove.py` |

The rendered note quotes each row's whole paragraph or list item (R2). The draft records the disposal of every unit the three rows link: 38 units. The decision on skills and procedure P and the README's support format are now cited by rows, as are note 56 §3 and the workflow procedure. The rest are marked "does not bear", each with its reason.

**Search terms** used in `docs/decisions.md` and `docs/principles.md`: real, range, cells, certif, Θ, parameter, support, proof, reviewer, interval, memoriz, reproduce, new problems, variet, instance. The hits that bear are rows `target`, `real_ranges` and `detection`.

### 8.3 Domain (A3)

**Start states:** the build as it stands. That is the record after the translate stage, with every kept sampled family's support outstanding. No support carries `restricted`: record.py writes none, although Book I's DOMAIN.md records every box as restricted from the wording.

- **Simplest:** a kept sampled family of shape dimension 0. Its real parameters are a rotation and one length that sets the scale, so its declared box has two real axes. Source: `domain/families.json`.
- **Operating point:** the 29 kept sampled families, as the record holds them. Source: `tools/record.py`.

### 8.4 Evaluation of every option (A4)

| Option | Value, at every point and for every family |
|---|---|
| O0 | 0 of 1 on the simplest instance; 0 of 29 at the operating point |
| O1 | simplest: decided by a terminating run at about 3.6e13 cells; at most 29; never above O1′ |
| O1R | as O1, and Θ′ released where r(f) holds and a cell fails |
| O1′ | the families where s₁ holds; at least O1 |
| O1′R | as O1′, and Θ′ released where r(f) holds and a cell fails |
| O13 | the families whose every cell is decided by s₁, s₃, or s₂ on the remainder; at least O1′ |
| O13R | as O13, and Θ′ released where r(f) holds and a cell fails; at least every other option |

**Free guarantee:** no option certifies a family outside the 29 kept, changes a declared box, or touches the 5 refused families and the 124 anchors.

**The derivation.**

**Excluded values (A1), from the rows' words.**
- The stored instances as Θ. Row `rule12` renders rule 12 whole: "Sampled seeds prove nothing about Θ", and a restriction is "to the cases a template supports ... condition the law". Row `no_new_law` adds that sampled instances "cannot authorize a different target distribution". Row `conditioning` refuses a zero-mass support.
- Every form that proves by hand what a function decides. That covers interval cells with a proof for the rest, a written proof over one cell, and symbolic and interval cells with a proof for the rest. Row `computed` renders CLAUDE.md rule 12 whole: "A check stays only as a reproduction of a construction, an independent oracle (a family's ✓), or judgment and proof that no function can decide". Each of these three proves by hand obligations that a function decides:
  - the strict comparisons that intervals decide;
  - the incidences a construction makes, which provenance decides;
  - the identities in the parameters (§5's equalities by symmetry), which exact algebra over the reals decides, since the theory of real closed fields is decidable.
- What is left for a written proof is what none of these decides. Row `proof_judgment` (note 56 §3(c)) says that whether such a proof is valid "stay[s] with an independent reviewer". What can be constructed around it is constructed: the replays that can refute it (grade 4's `prove.py`, rows `grade4_check` and `grade4_precedent`).

**The two components.** Rows `keep_passing` ("In the cell procedure keep the passing cells") and `support_format` ("a restricted scope adds `restricted`, `lost`, `lost_mass`, `lost_thetas`") put a second component in A1: what a family's support is when some of its cells fail. Grade 4 records four such supports (row `grade4_precedent`).

**One compute assumption, for every option.** No input row bounds the build's compute or review effort, so cost is not a coordinate. Each method is valued by whether it decides, in finite time, what it is applied to. On the simplest instance, row `interval_cost` shows the interval replay terminates, at about 3.6e13 cells for a full turn, and decides everything a zero-width point decides.

**Points.** A point fixes, for each family f:
- s₁(f): the symbolic-and-interval replay decides every cell's obligations;
- s₃(f): exact algebra decides what the replay leaves;
- s₂(f): some written proof of what both leave passes its reviewer;
- r(f): the cells where f's template fails leave passing cells of positive mass.

None is evaluated here. The replay needs a change across the productions (row `code`), and no proof is written.

**The reviewer count.** Row `detection` quotes the decision's *What*: "Content reviews keep one reviewer until content's detection is narrowed." A cell's proof lies beside the content (grade 4 keeps its proofs in `content/grade4/proofs/`), so it has one reviewer. Content's detection is not measured. A proof that passes but is wrong is not a certificate in fact. It enters every option's proof part identically, so it can only make two options tie and never reverses an order.

**Form, family by family, at every point.** On the same cells:
- O1′ decides at least what O1 decides, because provenance only adds decided relations. So O1′ ≥ O1.
- O13 adds exact algebra, and a proof only for the rest. So O13 ≥ O1′.
- O0 certifies nothing.
- With the scope setting held fixed, O13 ≥ O1′ ≥ O1 ≥ O0 at every point and for every f.
- O13 is strict over O1′ where s₃ holds and s₁ does not, and strict over O0 wherever any form certifies.

**Failing cells, and what "the whole declared parameter set" is.** Row `rule12` reads it as Θ, and Θ has two readings in the rows: the box `families.json` declares, or a Θ′ that rule 12 calls "a different declared scope". The comparison of the R options with their outstanding twins comes out the same under both readings.
- **Under the box reading,** both twins certify the box at exactly the same points, namely where every cell passes. Where a cell fails, both record the failure. Row `restriction`'s paragraph says "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another realization. A release on Θ′ is a different declared scope." The outstanding twin records the failure as outstanding, and the R twin records it as `lost` with its mass. No row makes the release worse:
  - it does not change `families.json` (rows `scope_first`, `stored_domain`);
  - its law is rule 12's own conditioned one, which row `conditioning` admits at positive mass;
  - it is authorized by a certificate over cells, not by sampled instances (row `no_new_law`).
  So the twins tie.
- **Under the Θ′ reading,** the R twin certifies Θ′ wherever r(f) holds and a cell fails, and there the outstanding twin certifies nothing. So R is strictly better at those points.

So R ≥ its outstanding twin under both readings. The comparison does not turn on which reading is right, and A4's "where they give two readings" sentence, which applies where a comparison turns on a term, does not stop it.

**Comparison by brief 5's test** (at each point, context by context; no row sources an aggregate over families). O13R is at least every other option at every point and for every family. It is strictly above:
- O0 wherever any form certifies;
- O1′R where s₃ and not s₁;
- O13 where r(f) holds and a cell fails, under the Θ′ reading.

The status quo O0 is dominated. The options are separated, and O13R is decided.

**Similarity reduction** (round 1, in the note's title) is a choice of cells inside any form: rotation and scale taken out before cutting. It is not a value of the form. Row `code` says the frame is axis-aligned, so the places and m depend on rotation. The reduction therefore needs the frame to be rotation-free first.

### 8.5 Rule

1. **O13R.** A sampled family with real ranges is certified by cells of its declared box (`construct.cells_from_cuts`). Each cell's obligations (resolution 38 §6, items 1–4) are decided in this order:
   - by a replay that decides exact relations from how each point was made, and strict relations by intervals over the cell;
   - then by exact algebra over the reals for what the replay leaves;
   - then, only for what no function decides, by a written proof read by one independent reviewer (decision 2026-11-30 on reviewers; note 56 §3(c)).

   The cell's proof file is the replay's generated output wherever the replay decides, never typed (CLAUDE.md rule 12). A written proof is refutable by replays, as grade 4's `prove.py` makes them.
2. **Failing cells.** Where a cell fails, the passing cells are kept and the support records `restricted`, `lost`, `lost_mass` and `lost_thetas` (procedure/README.md). The law is conditioned on what is kept, as rule 12 requires. This changes neither `families.json` nor what Sample stored.
3. **First build step.** The productions record how each point is made. check.py tests coverage of real-axis cells. The record runs rule 8 and rule 11 on the certified bounds of m and a over each cell, rotation included. record.py also writes `restricted` for the step-4 restriction DOMAIN.md already states (wording to box), which it does not write now. These are changes to kernel files: each is made under docs/workflow-correction.md with a decision naming this note once it is adopted, and reviewed by another thread.
4. **Until a family's certificate passes,** its support stays outstanding and check.py reports it by name, as now.

### 8.6 What this does not settle

- Whether s₁, s₃ or r holds for any family. That is the first build step's measurement, on the simplest instance first.
- The format of a written proof for what no function decides. It is written once that remainder is known, if any is.
- Content's review detection, which the reviewer decision leaves unmeasured.

## 9. Rounds 5 and 6: rederived from A1, then patched; stopped at A2

> **Superseded by §10 (round 7).** Rounds 5 and 6 (reviews 9–12) failed both readers each. Their open findings are answered in §10: the tolerance decisions not entered, the library calls outside "exact algebra only", and a refuted cell read as outstanding where rules 11 and 14 make it infeasible. The drafts real-box-certificates-5 and -6 are kept as those rounds' records.

Round 5 rederived from A1 (method (b)). Round 6 patches it (method (a); reviews 9 and 10). The draft is now `docs/ask-drafts/real-box-certificates-6.json`. Its `exit` record is A2's: "['proof_reach', 'float_bound'] have no source that resolves". Round 5's draft, `-5`, is kept as that round's record.

### 9.1 Decision record (A1)

**Decided:** the certificate form by which rule 12 certifies the parameter support of a sampled family whose declared parameters are real ranges. There is one component, the certificate form. Its values are as in §8.1:
- none;
- interval cells;
- symbolic and interval cells;
- symbolic and interval cells, exact algebra, and a written proof only for what no function decides.

The options are O0 (the status quo), O1, O1′ and O13.

**The three exclusions rest on an open input.** A1 excludes three values, sourced to CLAUDE.md rule 12: interval cells with a written proof for the rest; a written proof over one cell; and symbolic and interval cells with a written proof for the rest. Those exclusions read "no function can decide" as reading (P) of row `proof_reach`. Under reading (F) at least the first and third would stand. So when `proof_reach` is settled, the construction resumes at A1, not at A2 (reviews 9 B2, 10 B1).

**Failing cells are split out (review 9 B1, review 10 B2).** Round 5's component 2 is no longer part of this decision. Rule 12 already sends a family it cannot certify to outstanding, so component 1 can land without it.
- A cell **fails** when one of its obligations is refuted. An undecided cell is not failing: it keeps the family outstanding.
- What follows a failing cell is its own decision, opened by the first certificate that refutes a cell.
- Its order is partly sourced already. Rule 11 puts "parameter coverage (rule 12)" under "Feasibility first" in the joint selection, and resolution 38 §6 says "Record it and seek another realization. A release on Θ′ is a different declared scope". So another family-wide assignment, re-selected by `construct.select`, comes first.
- What no row settles is whether a release on Θ′ is lawful at all instead of outstanding. That turns on whether Book I's declared boxes are "mandatory" in §6's sense. DOMAIN.md records its boxes as `restricted` from the wording and never says "mandatory". This is a term for "How to settle" step 2, and that decision's A2 will carry it.

### 9.2 Inputs (A2)

Round 4's rows (§8.2), every one quoted and resolving, and five rows round 6 adds that resolve (`workflow_decision`, `impossible`, `grade4_limit`, `numeric_guard`, `outward`). Two rows have no source. Round 5's `release_scope` is gone with component 2 (§9.1).

**`proof_reach` (constraint): which obligations a written proof may discharge.** The texts, whole:
- CLAUDE.md rule 12: "only chosen inputs (sampled items, taught methods, reasons, sourced conventions, proofs) are written … A check stays only as a reproduction of a construction, an independent oracle (a family's ✓), or judgment and proof that no function can decide".
- Decision 2026-11-26 "The workflow is correct by construction": "A check stays only as (a) a reproduction of a construction, (b) an independent oracle, or (c) judgment or proof no function decides".
- Note 56 §3: "Three kinds of check survive, each because construction is impossible for its property, not because it is easier." Its (c): "whether a cell's proof is valid: none of these is decidable by a function of the stored data … What can be constructed around them is constructed: the cell partition (P19), the replays that can refute a proof (grade 4 `prove.py`)."
- Note 15 §7.18 rule 12: "Enumerate a finite Θ; for an infinite Θ give finitely many cells covering Θ with a bidirectional replay correspondence per cell (§6 items 1–4). No total algorithm exists, so an incomplete search reports the uncovered cell or unproved implication as an outstanding obligation".
- Grade 4's `certify.py`: "Families whose support is too large to enumerate are certified by the symbolic proofs", with LIMIT = 2,000,000 choice paths per family (row `grade4_limit`).

Two readings fit these words.
- **(P)** A proof may discharge only what no function can decide at all.
- **(F)** A proof may discharge what lies beyond a stated feasibility bound on what a function is asked to run, as grade 4's LIMIT is.

The texts do not fix which. Each of rule 12, the decision and note 56 says what survives as a check, not where a function's reach ends. Note 56's "not because it is easier" rules out cost as a reason for choosing a check over a construction, but grade 4's adopted proofs stand on exactly a size bound, and note 56 cites them (its P20). Under (P) those 10 certificates prove by hand what a function decides. Under (F) they are lawful, but Book I states no bound. Round 4 read (P) without saying so (review 8 B1), and A1's three exclusions read it the same way (§9.1).

**`float_bound` (constraint): by what method a certificate decides the productions' float tolerance tests where exact algebra decides the exact relation beneath them.** It covers angles too, which the code takes in degrees through trigonometric functions. It bears on exact algebra only (value s₃ of the component). Outward-rounded intervals already enclose the code's own float values, so O1 and the interval half of O1′ meet the tests as the code computes them.

The methods are in the literature, and the choice among them is open:
- interval arithmetic with directed rounding, which is the method of row `outward`;
- forward error analysis that bounds each test's float error over the cell;
- robust geometric predicates with floating-point filters and exact fallback;
- exact geometric computation, where the productions test exact relations exactly.

The choice lands in `content/euclid-book1/procedure/productions.py`, a kernel file. Two decisions bear on it without settling it.
- Row `numeric_guard` (decision 2026-11-26 "Book I's step builder and menu search after trace review 4"): "Its tolerance is the bound on the error that rounding the stored points puts into each term of a fact". It sets what the tolerance is for stored points, not how a certificate shows a test holds over a cell of points.
- Row `outward` (decision 2026-11-26 "Reproduce the first-cap probability bounds from the C2 updates"): "Outward rounding on both calculations certifies the probability bounds used for L1 and L2." It adopts one method for one bound, not a method for exact relations in productions.

Round 1's F3 raised the question, and round 4 dropped it (review 8 B4, review 7 E1). Round 5 classed it as a model row (review 9 E1). It is a constraint on what a certificate must show.

### 9.3 Program: what settles each, and what runs meanwhile

This list is the index of the work this note opens, in order.
1. **`proof_reach`** is a conflict between adopted texts. It is settled by "How to settle an open question" step 2, from the texts in §9.2. The resolution is recorded by a `procedure/decide.py add` entry. That entry amends where the conflict lives: CLAUDE.md rule 12's "no function can decide"; the grade 4 certificates decision; and §7.18 rule 12, under rule 14 (whose "an unproved family" this bears on). If (F) is adopted, the entry states Book I's bound. It comes first, because A1's exclusions and the option set rest on it. Then this construction resumes at A1.
2. **`float_bound`** is a question of method. It gets its own construction from A1 (CLAUDE.md rule 2), after `proof_reach`, and that construction may stop at A4 without an ask. It is needed only if the option taken uses exact algebra.
3. **Failing cells** are their own decision, opened when a certificate first refutes a cell (§9.1). Until then every family with an undecided or refuted cell stays outstanding, as rule 12 says now.
4. **This note** resumes at A1 with both inputs settled, under method (b) by note 103 R2's alternation.

**O0's standing (note 111).** It is not derived while A2 is open. It fails no constraint row: each kept family's support stays outstanding, and check.py reports it by name (rule 12). On every reading of `proof_reach` it is weakly below O1: O1 certifies every family O0 does (none) and any family whose cells it decides. Whether O1 is strictly above it turns on `float_bound` and on the cost in row `interval_cost` (about 3.6e13 cells for the simplest family).

**Meanwhile** O0 runs. No kernel file changes on this note.

**Carried editorial items (review 10 E4; review 9 E5, E6).** Round 5 left these open:
- review 8 E1: the disposal of grade 4's DOMAIN.md S4/S5 unit gave "enumerable, so not this decision's case", though 10 grade 4 supports are certified by cells;
- review 8 E2: row `grade4_precedent` was sourced to `prove.py`, while its counts (172, 4, 10) are `translation.json`'s, written by `content/grade4/procedure/tools/record.py`;
- review 7 E4: decision 2026-11-30 "Grade 4's rank stage" was neither a row nor disposed.

Round 6 fixes all three in draft `-6` in a commit of their own (note 103 R3): `grade4_precedent` is sourced to grade 4's `record.py`, the S4/S5 reason names the cell certificates, and the rank-stage decision is row `grade4_rank`. Round 5's O13X is gone with component 2. Its wording (review 10 E3) is taken up in §9.1 as "another family-wide assignment, re-selected by `construct.select`".

## 10. Rounds 7 and 8: rederived from A1, then patched; stopped at A2

> **Superseded by §11 (round 9).** Rounds 7 and 8 (reviews 13–16) failed both readers each. Their open findings are answered in §11. They are: an inventory that typed counts and missed computations on the path; no interim for a refuted cell; a realization-independent refutation sent to the trace stage, against the decisions that send the box to translate's certification; and two `select` hits not entered. The drafts real-box-certificates-7 and -8 are kept as those rounds' records.

Round 7 rederived from A1 (method (b)). Round 8 patches it (method (a); note 103 R2) and answers reviews 13 and 14. Its draft is `docs/ask-drafts/real-box-certificates-8.json`, with A1 unchanged and A2 set again. Its `exit` record is A2's: "['proof_reach', 'float_bound'] have no source that resolves". The drafts `-5` to `-7` are kept as those rounds' records.

### 10.1 Decision record (A1)

**Decided:** the certificate form by which note 15 §7.18 rule 12 certifies the parameter support of a sampled family whose declared parameters are real ranges.

**Lands in:**
- note 15 §7.18;
- Book I's `tools/record.py`, `TRANSLATE.md` and `productions.py`;
- `procedure/check.py`;
- `procedure/construct.py`.

**Rows of CLAUDE.md's table:** "Turn sampled problems into game tasks", "Sample the domain", "Change the workflow".

**One component, the certificate form.** It has eight values. Four are excluded:
- "the stored instances as Θ", by §7.18 (rule 14; round 2's O3);
- "interval cells, written proof for the rest", by CLAUDE.md rule 12;
- "written proof, one cell", by CLAUDE.md rule 12;
- "symbolic and interval cells, written proof for the rest", by CLAUDE.md rule 12.

The options are the four values that remain:
- **O0**, none (outstanding), which is the status quo;
- **O1**, interval cells;
- **O1′**, symbolic and interval cells;
- **O13**, symbolic and interval cells, exact algebra for what they leave, and a written proof only for what no function decides.

**The three CLAUDE.md exclusions rest on an open input.** They read "judgment and proof that no function can decide" as reading (P) of row `proof_reach` (§10.2).
- Under reading (F), at least the first and third excluded values would be admitted, not excluded, once a family's cells pass the stated bound.
- Under (F), nothing is admitted for Book I until Book I's bound is itself sourced (§10.3 item 1).

So when `proof_reach` is settled, this construction resumes at A1.

**What follows a refuted cell is not part of this decision.** Removing it leaves this comparison unchanged. Row `rule12`'s objective counts the families whose whole declared Θ is certified. A release on Θ′ "is a different declared scope", so it certifies Θ′, not Θ. Re-selection replaces the realization. Neither changes which certificate form certifies a family's Θ, so no option's value moves with what follows a refuted cell. That is how review 5 B1, which added the restricted value to round 3, is reconciled with the split.

What the texts say about a refuted cell, and what they leave to that decision. A cell is **refuted** when one of resolution 38 §6's obligations is shown false on it. A cell that is merely **undecided** is rule 12's "uncovered cell or unproved implication", reported as outstanding. Under every reading, a family with a refuted or undecided cell is not certified. What happens next is the split decision's, and round 7's order for it is withdrawn (reviews 13 B2, 14 B3). Its A1 starts from three things.
- **Whether the refutation depends on the realization.** A cell refuted by the solver, the box or the productions (for example, the box rejecting a declared θ, row `edge_rounding`) is refuted in every candidate. It is a defect in those inputs. It is fixed at their stage (Book I's trace stage, under the trace review decisions and row `numeric_guard`), not by selection.
- **The order of re-selection and restriction.** For a cell that does depend on the realization, the texts do not fix the order. Rule 11 puts "parameter coverage (rule 12)" under "Feasibility first" (row `feasibility_first`). §6 reads, whole: "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another realization. A release on Θ′ is a different declared scope" (row `another_realization`). For a Θ that is not mandatory, §6's own line is "keep the passing cells" for a fixed template (row `keep_passing`). So "mandatory" decides which comes first. No searched text defines it or applies it to Book I. DOMAIN.md records its boxes as restricted from the wording and never says "mandatory". This is not a conflict between texts, so it goes by "How to settle" step 3.
- **How a joint selection treats a family no candidate covers.** `construct.select` picks one joint tuple for all families, and refuses the subject when none is feasible (row `select_code`). It has no coverage criterion. Whether a family that no candidate covers is dropped from the tuple and left outstanding is open. The nearest precedent is row `refused_family`, the decision "A family refused under rule 7(d) is a reported obstruction": an uncovered case is "not a pass and not a reason to withhold what is covered". That decision is for rule 7(d) only.

One thing lands with component 1, because without it that decision's trigger cannot be seen. **The record.** `record.py` and `check.py --stage translate` record "outstanding" for every support today. A landed certificate must record a refuted cell apart from an undecided one, with the refuted obligation. That record is what the index (§10.3 item 3) watches. Rows `keep_passing`, `support_format`, `restriction`, `conditioning`, `scope_first` and `no_new_law` serve the split decision. They stay in this draft because they also bound what component 1 may certify.

### 10.2 Inputs (A2)

The draft has 60 rows. Every row but two is quoted or valued from a source that resolves.
- **Round 7 added 14:** `finite_enumerate`, `another_realization`, `feasibility_first`, `select_code`, `parameter_set_computed`, `grade4_by_proof`, `same_place`, `exact_checked`, `margin`, `libm`, `platform_pin`, `record_stage`, `sweep_input` and `sweep`.
- **Round 8 adds 10.** Seven are the "margin" hits on `productions.py`: `every_reading`, `margin_tr7`, `margin_tr8`, `margin_tr9`, `margin_tr10`, `margin_tr13` and `half_bend`. The other three are `edge_rounding`, `decimal_precedent` and `refused_family`.
- **Round 8 corrects existing rows.** It quotes `feasibility_first`, `grade4_by_proof` and `another_realization` whole. It corrects `libm`'s inventory, reclasses `platform_pin` as a model row, and adds to `grade4_limit` and `sweep` what each value counts.
- **The search** adds the component `construct.py select`.

**`proof_reach` (constraint): which obligations a written proof may discharge.** The texts, whole where they bear:
- **CLAUDE.md rule 12.** "a value the procedure determines (a step's result, B, the atoms, the anchors, the selected template, a certificate's parameter set, an item's interface) is computed by the one function that implements its rule … and never typed by hand; only chosen inputs (sampled items, taught methods, reasons, sourced conventions, proofs) are written. … A check stays only as a reproduction of a construction, an independent oracle (a family's ✓), or judgment and proof that no function can decide". Under either reading, then, a proof may discharge an obligation but never types Θ or Θ′ (row `parameter_set_computed`; note 56 §1 lists "the parameter set a certificate covers" as derived).
- **Decision 2026-11-26 "The workflow is correct by construction".** "A check stays only as (a) a reproduction of a construction, (b) an independent oracle, or (c) judgment or proof no function decides".
- **Note 56 §3.** "Three kinds of check survive, each because construction is impossible for its property, not because it is easier." Its (c): "whether a cell's proof is valid: none of these is decidable by a function of the stored data … What can be constructed around them is constructed: the cell partition (P19), the replays that can refute a proof (grade 4 `prove.py`)." Its P20, "Each cell has a proof file", is **Kept** for grade 4.
- **Resolution 38 §6.** "A family certificate covers the declared parameter set Θ … For finite Θ enumerate it. For an infinite Θ, the following is a finite proof format. Each obligation must be checked in a decidable language or discharged by a checked mathematical proof."
- **Note 15 §7.18 rule 12.** "Enumerate a finite Θ; for an infinite Θ give finitely many cells covering Θ with a bidirectional replay correspondence per cell (§6 items 1–4). No total algorithm exists, so an incomplete search reports the uncovered cell or unproved implication as an outstanding obligation".
- **Grade 4's `TRANSLATE.md`, "By proof".** "A support too large to enumerate is certified by a written proof over finitely many cells … `prove.py` runs through the productions themselves … A replay can refute a proof but never supplies a value". The size is set just above it: "more than 2,000,000 choice paths per argument combination". `certify.py` implements it as LIMIT (row `grade4_limit`).
- **Decision 2026-11-26 "Grade 4 certificates: what the checks implement".** "`prove.py` checks the step types the proof names, per-cell constancy, bounds of at least 0.5, attained least values with a witness, and the proof's Θ′: §7.18 rule 12 and resolution §6 (a replay refutes, never sets, a value)".

Three readings fit the words.
- **§6 alone** admits any obligation, given a checked proof. Rows `computed`, `workflow_decision` and `impossible` keep a check only where no function decides. That excludes this reading under both senses of "decides" below, so it does not settle between them.
- **(P):** a proof discharges only what no function can decide at all. Rule 12's and §6's "For finite Θ enumerate it" sit on this side, and so does note 56 §3.
- **(F):** a proof discharges what lies beyond a stated feasibility bound on what a function is asked to run. Grade 4's "By proof" and note 56's P20 sit on this side. Grade 4's own LIMIT is weak support, though. `certify.py` calls it "a bound on the run, not on Θ", and its LARGER table enumerates six families past it, up to 300,000,000 choice paths (row `grade4_limit`). So whether P20's certificates are a case of (F) at all is part of the question.

The conflict lies inside adopted texts, including inside note 56 (§3 against P20). It is not text against code. Under (P), grade 4's 10 cell certificates prove by hand finite supports a function could enumerate. Under (F) they are lawful, but (F) needs a bound, and Book I states none.

**`float_bound` (constraint): by what method a certificate decides the code's float tests over a cell.** Round 7 reduced this to one library bound. That reduction is withdrawn: it left out the solvers' rounding, half the library calls and most of the tests (reviews 13 B1, 14 B1). What the texts and a measurement give is narrower than a method, and is listed here. The method stays pending.

*The certified object* is the path from θ to each test. `solve.rot` places the figure. `trace.pt` stores every given point rounded to 9 decimal places. Then come the productions' tests and the box.

*Library calls on that path* (row `libm`):
- `productions.py` calls `hypot` 11 times, `atan2` 5, `asin` 2, `acos` 2, `sin` 1, and float `**` 9 times.
- `tools/solve.py` calls `cos` 25, `sin` 25, `tan` 2, `atan2` 1, `hypot` 4, `dist` 12, `sqrt` 2, and `**` 8 times.
- `tools/trace.py` calls `atan2` 1 and `**` 2 times.

Of these:
- `sqrt` and + − × ÷ are correctly rounded (IEEE 754);
- `hypot` has a documented bound (CPython: maximum error under 1 ulp since 3.10; the build runs 3.13);
- `dist`, `pow` (every float `**`), `sin`, `cos`, `tan`, `asin`, `acos` and `atan2` have no sourced bound.

*Tests on that path.* Some 51 lines name a tolerance: 34 in `productions.py`, 13 in `solve.py` and 4 in `trace.py`. In `productions.py` the slacks are:
- `EPS = 1e-7` scaled at 2 sites and unscaled at 14;
- 1e-7 at 1 site;
- 1e-9 at 9;
- 1e-6 at 8;
- 1e-15 at 1.

Sign tests with no slack add at least 8 more (review 13 B1 lists them).

*What the margin decisions give.* Row `every_reading`: "The step builder refuses a step whose reading lies within the margin, and the replay reports the same". So margin clearance is a cell obligation: a cell where a logged reading enters the margin is refuted. The box and the snaps (rows `margin`, `margin_tr7` to `margin_tr13`) leave out configurations near declared relations and collapses. Row `half_bend` sets one family's gap at half the bend. These separate only what a reading logs through `_read`, and the declared relations. No source shows that a test outside them is separated on its false side. Examples are `same_place`, a circle's `_on`, the meet's 1e-15 parallel test and the 1e-6 area and placement tests. Over a cell such a test is either decided by the certificate or left undecided.

*A measured defect, outside this decision.* Row `edge_rounding`: at a declared edge of Θ, the box refuses declared θ (63 of 400 draws in one family). `trace.pt`'s 9-place rounding (up to 5e-10 per coordinate) passes the 1e-9 slack of a ratio bound. Without the rounding, all 400 pass. That is a defect in the box's slack, which row `numeric_guard` would set from the rounding bound. It does not depend on the certificate form. Its home is Book I's trace stage (book1-tools). Until it is fixed, every option refutes the cells at those edges. Nine families state ratio bounds with this slack.

*What remains pending:*
- a bound for each library function without one, or a library that has one (a pinned platform library, or a correctly rounded one; row `decimal_precedent` is the project's one certificate computed with a correctly rounded library);
- for each test outside the margin's reach, how a certificate decides it over a cell.

Both bear on O1, O1′ and O13 alike.

**What runs, and the sweep (review 12 E6).**
- Row `record_stage` is the decision that put O0 in place. Every support is "recorded as outstanding … until its cell proofs over the real ranges exist". Its "cell proofs" names a form, which bears on `proof_reach`. Whichever form lands amends that sentence.
- Row `sweep_input` makes the sweep "the input to the translate stage's certification of the parameter ranges".
- Row `sweep` is that input now: 17,000 sweep draws and 113,394 kept grid draws, with 0 failures, at n 500 and seed 12. Trace review 14's run at n 100 had 1 grid failure, a two-point reading it left to this stage. `sweep.json` does not record whether that reading is now excluded or only not drawn. Either way it is evidence, not a certificate. Its 0 failures also count no draw that the box leaves out: `sweep.run` reports an `OutsideBox` as "out". So the sweep cannot show that Θ's edges are covered. Row `edge_rounding`'s refusals are of that kind. Any cell containing that reading must be decided, and the certificate reports it as undecided or refuted.

### 10.3 Program index: what settles each, in order

§10.3 is the index of the decisions this note opens (CLAUDE.md rule 2). Each item reports back here.

1. **`proof_reach`.** It is a conflict between adopted texts, so it goes by "How to settle" step 2, from the texts in §10.2.
   - **Record.** A `procedure/decide.py add` entry. It amends, where the conflict lives:
     - CLAUDE.md rule 12's "no function can decide";
     - the decision "Grade 4 certificates: what the checks implement";
     - grade 4's `TRANSLATE.md` "By proof";
     - note 56 §3 and P20;
     - note 15 §7.18 rule 12 and resolution 38 §6 ("For finite Θ enumerate it").
   - **Governing rules.** Changing CLAUDE.md or a governing rule's text is a workflow change under CLAUDE.md rule 14 (`docs/workflow-correction.md`). The entry also bears on §7.18 rule 14 ("an unproved family").
   - **Book I's bound.** If (F) is adopted, Book I's bound is a parameter, so it needs its own source. It is not typed into the entry. There is no precedent to copy, because grade 4's LIMIT is a run setting (§10.2). Its route is a measurement: the cost per cell of each certificate form on the simplest family (as row `interval_cost` measures O1), and the time the build may spend on the translate stage, which no decision states yet. Until it is sourced, (F) admits nothing for Book I, and the restart at A1 stops at A2 on that parameter.
2. **`float_bound`.** It gets its own construction from A1 (CLAUDE.md rule 2), with §10.2's inventory as its domain. It has two parts: the library bounds, and the tests outside the margin's reach. It lands in `productions.py` and the solvers, and every consumer of `same_place` with them. It may stop at A4 without an ask. It bears on every option except O0. The rounding defect at Θ's edges (row `edge_rounding`) goes first, at Book I's trace stage, as a workflow change under CLAUDE.md rule 14.
3. **A refuted cell.** The split decision opens when a landed certificate first records one (§10.1). Its A1 starts from three points: whether the refutation depends on the realization; the order of re-selection and restriction, which "mandatory" decides (by step 3); and how the joint selection treats a family that no candidate covers.
4. **This note** resumes at A1 once items 1 and 2 are settled, under method (b) by note 103 R2's alternation.

**O0's standing (note 111 "What runs").** O0 is what runs. It fails no constraint row: each kept family's support is outstanding, and check.py names it (rule 12, row `record_stage`). Its standing against the other options is not derived while A2 is open. On every reading, O1 certifies every family O0 does (none). Whether O1, O1′ or O13 certifies any family at all turns on `float_bound` for all three, and for O1 also on row `interval_cost`.

**Meanwhile** O0 runs, and no kernel file changes on this note.

## 11. Rounds 9 and 10: rederived from A1, then patched; stopped at A2

> **Superseded by §12 (round 11).** Rounds 9 and 10 (reviews 17–20) failed both readers each. Their open findings are answered in §12: two search hits never entered, the box fix stated as fixed though its slacks admit θ outside the bounds, an edge measurement whose script no longer runs, and three wording and classing items. The drafts real-box-certificates-9 and -10 are kept as those rounds' records.

Round 9 rederived from A1 (method (b); note 103 R2, round 8 patched) and answered reviews 15 and 16. Round 10 patches it (method (a)) and answers reviews 17 and 18. Its draft is `docs/ask-drafts/real-box-certificates-10.json`, with A1 and A2 set again. Its `exit` record is A2's: "['proof_reach', 'float_bound'] have no source that resolves". The drafts `-5` to `-9` are kept as those rounds' records.

**Round 10's changes** (reviews 17 and 18, blocking items):
- **P §7 is sourced where it lives** (17 B1, 18 B1). Decision 2026-12-01 "Revert the Nov 30 framing changes; note 15 §7 stays in procedure/P.md" leaves note 15 §7 as pointers. Rows `rule12`, `feasibility_first` and `domain_D`, the exclusion of "the stored instances as Θ", A1's landing and the disposal now name `procedure/P.md` §7.18 and §7.2.
- **The search covers the new landing file** (17 B2, 18 B2). `tools/translate.py` and the count it now reads, `tools/bindings.py`, are search components. Their hits are entered (§11.2, "The search").
- **Each summary row is sourced to what computes it, or quoted** (17 B3, 18 B1). Row `float_path` is withdrawn. Its class list was typed, like the counts before it, so the inventory is left whole to `float_bound`'s script. Row `code` is split by the file each part summarises.
- **A2's tests were run past the exit.** ask.py takes the A2 exit before its quote, summary and unit tests. So the draft was also parsed with the two pending rows given a stand-in source, and those tests report nothing (`docs/theory/106-measurements/a2_past_exit.py`). The order in ask.py is handed on to its builder (both reviews' "Handed on").

**Note 103 R3, the commits.** Round 9 was one commit (`c5ed8a08`), so its kinds of fix cannot be split in the history (reviews 17 E3, 18 E3). Its side and citation fixes were the editorial items of reviews 15 (E1–E7) and 16 (E1–E4); its defect fixes were their blocking items (15 B1–B3, 16 B1–B3). Round 10 commits its blocking fixes and its side fixes (review 17 E1–E3, review 18 E1–E5) as two commits.

### 11.1 Decision record (A1)

**Decided:** the certificate form by which P §7.18 rule 12 (`procedure/P.md`) certifies the parameter support of a sampled family whose declared parameters are real ranges.

**Lands in:**
- P §7.18 (`procedure/P.md`; note 15 §7.18 is a pointer to it);
- Book I's `tools/record.py`, `tools/translate.py`, `TRANSLATE.md` and `productions.py`;
- `procedure/check.py`;
- `procedure/construct.py`.

`tools/translate.py` came into this list in round 9. A certificate must bound the evidence counts m and a over Θ: resolution 38 §6 item 3, and row `freeness_over_theta`.

**Rows of CLAUDE.md's table:** "Turn sampled problems into game tasks", "Sample the domain", "Change the workflow".

**One component, the certificate form.** It has eight values. Four are excluded:
- "the stored instances as Θ", by P §7.18 rule 14;
- "interval cells, written proof for the rest", by CLAUDE.md rule 12;
- "written proof, one cell", by CLAUDE.md rule 12;
- "symbolic and interval cells, written proof for the rest", by CLAUDE.md rule 12.

The options are:
- **O0**, none (outstanding), which is the status quo;
- **O1**, interval cells;
- **O1′**, symbolic and interval cells;
- **O13**, symbolic and interval cells, exact algebra for what they leave, and a written proof only for what no function decides.

**The three CLAUDE.md exclusions rest on an open input.** They read "judgment and proof that no function can decide" as reading (P) of row `proof_reach`. Under (F), at least the first and third of these three CLAUDE.md exclusions would be admitted, not excluded. Even then, nothing is admitted for Book I until its bound is sourced. So when `proof_reach` is settled, this construction resumes at A1.

**What follows a refuted cell is a separate decision, and it is taken before component 1 lands.** Moving it out leaves this comparison unchanged. Row `rule12` counts the families whose whole declared Θ is certified. A release on Θ′ "is a different declared scope", and re-selection replaces the realization. Neither changes which form certifies a family's Θ.

It must be taken first (review 15 B2). Once a form lands, it can record a refuted cell. A family would then stay in the selected tuple with a refuted support, a state no row governs:
- row `record_stage` holds a support outstanding only "until its cell proofs … exist";
- `construct.select` applies no coverage criterion (rows `select_code`, `joint_feasibility`).

So the split decision is a precondition of landing component 1 (§11.3 item 3). Until component 1 lands, O0 runs. O0 decides no cell, so no refuted cell exists.

Its A1 starts from these, each left open here.
- **Code faults against P(θ) failing.** DOMAIN.md declares each family's box, so a θ in the declared Θ meets the box's exact predicate. A computed test that rejects such a θ is a fault of the code. So is the reverse: a computed test that admits a θ the exact predicate leaves out, since such a θ is played without being in Θ and no certificate of Θ covers it (review 18 E2). The box's margin readings are still read on the rounded figure (the box-fix decision's residual), so this direction is open; `float_bound` names both. Its fix keeps the declared Θ. Row `edge_fixed` is one, already fixed. A cell where P(θ) itself fails at a declared θ is different: for example, a method's reading inside the margin there (row `every_reading`), or the sweep's two-point reading (row `sweep_input`). Its fixes are another method or a narrower box. A narrower box is a restriction of Θ, so whether it is lawful is the "mandatory" question.
- **Where they are found.** The box and its coverage are the translate stage's certification (rows `box_to_translate`, `sweep_input`), whichever file the fix edits.
- **The order of re-selection and restriction.** "Restriction of Θ" ends: "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another realization. A release on Θ′ is a different declared scope" (row `another_realization`). For a Θ that is not mandatory it says "keep the passing cells" (row `keep_passing`) and "Evaluate each common assignment separately and then test the retained family jointly" (row `common_assignment`). Rule 11 puts parameter coverage under "Feasibility first" (row `feasibility_first`). "Mandatory" has no definition for Book I, so it goes by "How to settle" step 3.
- **A family no candidate covers.** The texts that bear:
  - the record stage already "refuses each type with no feasible candidate, and each family using one, with lost mass" (row `record_refuses`);
  - resolution 38's Result line says "A problem for which this construction fails has a reportable obstruction. It need not have a hands-on translation" (row `obstruction`);
  - the rule 7(d) refusal is reported "not a pass and not a reason to withhold what is covered" (row `refused_family`);
  - feasibility in the joint selection is on `e_declared` (row `joint_feasibility`).

The landing of component 1 must record a refuted cell apart from an undecided one, with the refuted obligation. Rows `keep_passing`, `support_format`, `restriction`, `conditioning`, `scope_first` and `no_new_law` serve the split decision. They stay here because they also bound what component 1 may certify.

### 11.2 Inputs (A2)

The draft has 75 rows. Every row but two is quoted, or is a summary sourced to the code or script that computes it. The two are `proof_reach` and `float_bound`. Past the exit, ask.py's quote, summary and unit tests report nothing (§11, round 10's changes).

**Rows added in round 10.**
- `cite_counts`, `blind_law`, `frame`, `free_point`, `compiled_counts` and `ports_reading` are the search's hits on `tools/translate.py` and `tools/bindings.py` (below).
- `code_productions`, `code_solve`, `code_trace` and `code_translate` replace row `code`, one per file it summarised (review 17 E2, review 18 B1).

**Rows changed in round 10.**
- `rule12`, `feasibility_first` and `domain_D` are sourced to `procedure/P.md` §7.18 and §7.2, where their text is.
- `edge_fixed` is sourced to the script that measures it (review 17's check, item 7) and states what that script computes.
- `sweep` is sourced to `tools/sweep.py`, and states only what that stage computes.
- `grade4_rank` quotes its decision's finding (a written proof's stated value was refuted by instances of Θ). `platform_pin` quotes its decision.
- `float_bound`'s path names the four `code_*` rows, and its landing adds `tools/bindings.py`.

**Row removed in round 10.** `float_path`. It listed classes that its source, review 16's check, does not compute. The inventory is `float_bound`'s first artefact, made there by a script.

**The search** (A2). Its components are those of round 9 with P §7.18 for note 15 §7.18, plus `tools/translate.py` (m, a, places, frame) and `tools/bindings.py` count. Its terms add `translate.py` and `bindings.py`. The 21 entries of `decisions.md` that name either file are:
- **Book I, entered as rows:** "Book I: the translate stage's first part, the step types" (`cite_counts`); "Book I types stage: tool review 1 answered" (`blind_law`); "… tool review 2 answered" (`frame`: the frame, and so the places and m, depend on θ through the visible points); "… a point taken anywhere is placed on free places over the frame" (`free_point`: that commit is an obstruction, with no m or a); "Compiled items take an act on every legal binding" (`compiled_counts`); "Book I's ports pick is ordered …" (`ports_reading`: m is the reading's count over the display).
- **Not bearing: grade 4's files.** Fourteen entries govern grade 4's own `tools/translate.py`, `tools/bindings.py`, `record.py`, `rank.py` or `pipeline.json`, a different subject's files with integer ranges. They are "Grade 4's record covers the anchors …", "Grade 4's productions declare their port sorts", "Stated-method realizations …", "Grade 4's registry equivalences …", "Template selection counts only functional foils …", "Grade 4's record writes the place-value chart …", "Grade 4 ranks drag templates …", "Grade 4's record is its own tool …", "Grade 4 counts a check type's accepted field responses …", "A unit step's options are its context's two unit words", "Grade 4's ports pick is ordered, with (H) …", "Grade 4 stages that call translate.candidates declare bindings.py …", "The interfaces stage compiles one family into a file for a preview …" (compile_items and preview scripts) and "A look that finds a wrong template …" (an assessed act read from a source, which fixes a template, not Θ).
- **Not bearing: the compiler's response language.** "A kit's responses at a step are asked per trace occurrence" governs `compile.ts`. Its counts reach this note only through Book I's own count, rows `cite_counts` and `ports_reading`.

**Rows added since round 8.**
- `freeness_over_theta` and `evidence_decision` are note 91 §5 rule 5 and the decision that puts it in force. Both are hits on `construct.py select` (review 16 B2).
- `joint_feasibility` is the other `select` hit.
- `box_to_translate`, `obstruction`, `common_assignment` and `record_refuses` are the split decision's sources.
- `edge_fixed` is the box's measured fault and its fix.
- `float_path` (withdrawn in round 10) listed the certified path's computations, as reviews 13–16 found them.

**Rows removed in round 9.** `libm` and `edge_rounding` were replaced by `float_path` and `edge_fixed`.

**Rows changed in round 9.**
- Row `code` (split in round 10) named the whole path: solver, trace, productions and box, and translate's evidence.
- Row `interval_cost` now says it was measured on the productions alone, with a 1-ulp widening that no row sources (review 15 E3). That limits its use in O0's standing and as a model for Book I's bound.

**`proof_reach` (constraint): which obligations a written proof may discharge.** It is unchanged from round 8, which reviews 15 and 16 confirm. Its texts are carried here from §10.2 (review 18 E1), whole where they bear:
- **CLAUDE.md rule 12.** "a value the procedure determines (a step's result, B, the atoms, the anchors, the selected template, a certificate's parameter set, an item's interface) is computed by the one function that implements its rule … and never typed by hand; only chosen inputs (sampled items, taught methods, reasons, sourced conventions, proofs) are written. … A check stays only as a reproduction of a construction, an independent oracle (a family's ✓), or judgment and proof that no function can decide". Under either reading, then, a proof may discharge an obligation but never types Θ or Θ′ (row `parameter_set_computed`; note 56 §1 lists "the parameter set a certificate covers" as derived).
- **Decision 2026-11-26 "The workflow is correct by construction".** "A check stays only as (a) a reproduction of a construction, (b) an independent oracle, or (c) judgment or proof no function decides".
- **Note 56 §3.** "Three kinds of check survive, each because construction is impossible for its property, not because it is easier." Its (c): "whether a cell's proof is valid: none of these is decidable by a function of the stored data … What can be constructed around them is constructed: the cell partition (P19), the replays that can refute a proof (grade 4 `prove.py`)." Its P20, "Each cell has a proof file", is **Kept** for grade 4.
- **Resolution 38 §6.** "A family certificate covers the declared parameter set Θ … For finite Θ enumerate it. For an infinite Θ, the following is a finite proof format. Each obligation must be checked in a decidable language or discharged by a checked mathematical proof."
- **P §7.18 rule 12** (`procedure/P.md`). "Enumerate a finite Θ; for an infinite Θ give finitely many cells covering Θ with a bidirectional replay correspondence per cell (§6 items 1–4). No total algorithm exists, so an incomplete search reports the uncovered cell or unproved implication as an outstanding obligation".
- **Grade 4's `TRANSLATE.md`, "By proof".** "A support too large to enumerate is certified by a written proof over finitely many cells … `prove.py` runs through the productions themselves … A replay can refute a proof but never supplies a value". The size is set just above it: "more than 2,000,000 choice paths per argument combination". `certify.py` implements it as LIMIT (row `grade4_limit`).
- **Decision 2026-11-26 "Grade 4 certificates: what the checks implement".** "`prove.py` checks the step types the proof names, per-cell constancy, bounds of at least 0.5, attained least values with a witness, and the proof's Θ′: §7.18 rule 12 and resolution §6 (a replay refutes, never sets, a value)".

Three readings fit the words.
- **§6 alone** admits any obligation, given a checked proof. Rows `computed`, `workflow_decision` and `impossible` keep a check only where no function decides. That excludes this reading under both senses of "decides" below, so it does not settle between them.
- **(P):** a proof discharges only what no function can decide at all. Rule 12's and §6's "For finite Θ enumerate it" sit on this side, and so does note 56 §3.
- **(F):** a proof discharges what lies beyond a stated feasibility bound on what a function is asked to run. Grade 4's "By proof" and note 56's P20 sit on this side. Grade 4's own LIMIT is weak support, though. `certify.py` calls it "a bound on the run, not on Θ", and its LARGER table enumerates six families past it, up to 300,000,000 choice paths (row `grade4_limit`). So whether P20's certificates are a case of (F) at all is part of the question.

The conflict lies inside adopted texts, including inside note 56 (§3 against P20). It is not text against code. Under (P), grade 4's 10 cell certificates prove by hand finite supports a function could enumerate. Under (F) they are lawful, but (F) needs a bound, and Book I states none.

**`float_bound` (constraint): restated with a scope, not a count.**
- **The certified path** is every computation a §6 obligation reads from θ:
  - the solver (row `code_solve`, `tools/solve.py`);
  - the trace (row `code_trace`, `tools/trace.py`: `pt` rounds givens to 9 places, `tool` rounds constructed points to 12);
  - the productions and the box (row `code_productions`, `productions.py`);
  - translate's evidence and places (row `code_translate`, `tools/translate.py`, with the count in `tools/bindings.py`: m and a, which rule 8 and note 91 rule 5 read).
- **What lies on it** is not listed here. Rounds 7 and 8 typed counts, and round 9 typed classes; each list was found to say more than its source computes. No file the setup reads pins the interpreter or the platform library, so no row sources an error bound for any computation on the path.
- **What is pending.** For every computation on that path: an error bound or an exact decision over a cell, on an interpreter and library the build fixes.
- **Where the inventory goes.** It is the first artefact of `float_bound`'s own construction, made there by a script and sourced to it (CLAUDE.md rule 12).

**The box's measured fault is fixed.** Review 16's check measured the box refusing declared θ at 4 of 168 declared parameter edges in 2 families, because a stated bound read the rounded figure with a fixed 1e-9 slack. The box now reads each bound on the stored figure with the error rounding puts into its measure (decision 2026-11-30 "Book I: the box reads a stated bound with the stored figure's rounding error"). Row `edge_fixed` is review 17's measurement after the fix: no edge has a draw the box refuses with `trace.pt`'s rounding and passes without it. That is the decision's measure, refusals that pass without the rounding (review 17 E1). At 125 of the 168 edges some draw is still left out, for other reasons, and each such draw is left out without the rounding too. The measurement reaches only the declared parameter edges. The boundaries of stated bounds that lie inside the parameter box (a length, an angle, the turn round a point) are covered by the fix by construction, but nothing measured them.
- That decision names its home as the translate stage's certification, the stage the trace review 14 decision hands box findings to.
- Its rule is §7.18 rule 12 with §6's P(θ) read at θ.
- `numeric_guard` is only its nearest precedent.
- Its residual (the margin and incidence tests) is part of `float_bound`.

**What runs, and the sweep** (carried from §10.2, review 18 E1).
- Row `record_stage` is the decision that put O0 in place. Every support is "recorded as outstanding … until its cell proofs over the real ranges exist". Its "cell proofs" names a form, which bears on `proof_reach`. Whichever form lands amends that sentence.
- Row `sweep_input` makes the sweep "the input to the translate stage's certification of the parameter ranges". It is evidence, not a certificate.
- Row `sweep` counts no draw the box leaves out, so it cannot show that Θ's edges are covered. Row `edge_fixed` measures those edges directly.

### 11.3 Program index: what settles each, in order

§11.3 is the index of the decisions this note opens (CLAUDE.md rule 2). Each item reports back here.

1. **`proof_reach`.** It goes by "How to settle" step 2, recorded by a `procedure/decide.py add` entry. The entry amends:
   - CLAUDE.md rule 12;
   - the decision "Grade 4 certificates: what the checks implement";
   - grade 4's `TRANSLATE.md` "By proof";
   - note 56 §3 and P20;
   - §7.18 rule 12 and resolution 38 §6.

   It is a workflow change under CLAUDE.md rule 14, and it bears on §7.18 rule 14.
   - **Book I's bound.** If (F) is adopted, Book I's bound needs its own source. Grade 4's LIMIT is not a precedent. Its route is a measurement: the cost per cell of each form over the path in rows `code_*`, and the time the build may spend on the translate stage, which no decision states.
2. **`float_bound`.** It gets its own construction from A1. Its first artefact is the script-made inventory of the path. It lands in `productions.py`, `tools/solve.py`, `tools/trace.py`, `tools/translate.py` and `tools/bindings.py`, together with every consumer of `same_place`. It may stop at A4 without an ask, and it bears on every option except O0. Its candidate sources are a pinned interpreter and library with stated bounds, or a correctly rounded library (row `decimal_precedent`).
3. **The split decision.** Its subjects are code faults in both directions against P(θ) failing, the order of re-selection and restriction, "mandatory" (by step 3), and a family no candidate covers (§11.1). It is taken before component 1 lands.
4. **This note** resumes at A1 once items 1 and 2 are settled, under method (a) by note 103 R2's alternation. Its landing waits on item 3.

**O0's standing (note 111 "What runs").** O0 is what runs. It fails no constraint row: each kept family's support is outstanding, and check.py names it. Its standing against the other options is not derived while A2 is open. Whether O1, O1′ or O13 certifies any family turns on `float_bound` for all three. For O1 it also turns on a cost that row `interval_cost` measured on part of the path only.

**Meanwhile** O0 runs, and no kernel file changes on this note. The box fix of row `edge_fixed` is its own decision and does not depend on this one.

## 12. Rounds 11 and 12: rederived from A1, then patched; stopped at A2

> **Superseded by §13 (round 13).** Rounds 11 and 12 (reviews 19–24) failed both readers each. Their open findings are answered in §13: P §7.18 searched only at rule 12, and Book I's record of narrowing its boxes not entered. The drafts real-box-certificates-11 and -12 are kept as those rounds' records.

Round 11 rederived from A1 (method (b); note 103 R2, round 10 patched) and answered reviews 19 and 20. Round 12 patches it (method (a)) and answers reviews 21 and 22. Its draft is `docs/ask-drafts/real-box-certificates-12.json`, with A1 unchanged and A2 set again. Its `exit` record is A2's: "['proof_reach', 'float_bound'] have no source that resolves". The drafts `-5` to `-11` are kept as those rounds' records. §12 is whole: it carries every text it relies on from §§10–11.

**Round 12's changes** (reviews 21 and 22, blocking items):
- **The search is a script** (21 B1, 22 B1). `docs/theory/106-measurements/search.py` states what "names a component" means, takes `construct.py` and `check.py` whole (A1 lands in both files), prints each hit against the rows and its disposition, and fails on a hit with neither. Its reasons for the hits that do not bear are written in it. Four hits it found are new rows: "Note 91 adopted …" (`free_def`), note 98's ranking switch (`ranking_switch`), "A computed decision is one unit …" (`computed_unit`) and "check.py reproduces note 77's decision anchors" (`anchor_support_read`). §12.2's counts are its output.
- **The box's admit extent is FLOAT plus up to twice a bound's error term, and the box admitted before the fix too** (21 B2, 22 E1). A stated bound and the ratio stop pass a stored measure down to the bound less `FLOAT` and its error term, so an exact figure that rounds to it can lie up to `FLOAT` plus twice that term outside. `edges.py` part 3 exercises the ratio stop with a stored triangle that passes it while an exact triangle rounding to it is 6.5e-9 under 1/5. `param_bounds`' 1e-9 slack, and a fixed 1e-9 on every stated bound, predate the fix: the fix widened the stated bounds' slack, it did not open the admit direction. Rows `box_slack`, `code_productions` and `float_bound` say so.

**Round 11's changes** (reviews 19 and 20):
- **The search is rerun on every component** (19 B1). Two hits on components kept from round 9 had never been entered: "Compiled items are posed on their family's stored instances" (row `posed_instances`) and "Procedure P answers tool review 1 …" (row `cells_cuts`). The rerun found two more that bear and were not rows: "Book I: trace review 12 applied", which declares the stated bounds the box reads (row `stated_bounds`), and the box-fix decision itself, which row `edge_fixed` no longer cites (row `box_fix`). §12.2 "The search" gives every hit.
- **The box errs in both directions, and the fix is stated as moving its fault** (19 B2). The box-fix decision fixed the reject direction at the declared parameter edges. Its slacks open the admit direction: `param_bounds` holds 5e-10 outside every declared parameter edge, and `stated_bounds` and the 1/5 ratio stop widen every bound by `FLOAT` beyond the rounding error (row `box_slack`). Which direction a sound box may err in is left to the split decision and `float_bound`, which both name both directions.
- **The edge measurements are the note's own script** (20 E1). `docs/theory/106-measurements/edges.py` measures both directions; review 17's check no longer runs at this commit, since it splits the note on round 9's heading.

**Round 11's side fixes** (note 103 R3; committed apart from the defect fixes):
- row `code_trace` says `pt` rounds given points to 9 places and `Trace.tool` constructed points to 12, and row `code_solve` names the 12-place rounding of a free point (19 E1);
- §12.3 item 4 says why the next method is (a) (20 E2);
- row `grade4_rank` is a model row with its quote, not a constraint: it is evidence that a written proof can escape, not a limit on the form (20 E3);
- 19 E2 (the "A look that finds a wrong template …" disposition) and 19 E3 (the order of §12.1's code-fault point) were done in the defect commit, inside the search rerun and B2's rewrite that replaced those texts.

### 12.1 Decision record (A1)

**Decided:** the certificate form by which P §7.18 rule 12 (`procedure/P.md`) certifies the parameter support of a sampled family whose declared parameters are real ranges.

**Lands in:**
- P §7.18 (`procedure/P.md`; note 15 §7.18 is a pointer to it);
- Book I's `tools/record.py`, `tools/translate.py`, `TRANSLATE.md` and `productions.py`;
- `procedure/check.py`;
- `procedure/construct.py`.

`tools/translate.py` came into this list in round 9. A certificate must bound the evidence counts m and a over Θ: resolution 38 §6 item 3, and row `freeness_over_theta`.

**Rows of CLAUDE.md's table:** "Turn sampled problems into game tasks", "Sample the domain", "Change the workflow".

**One component, the certificate form.** It has eight values. Four are excluded:
- "the stored instances as Θ", by P §7.18 rule 14;
- "interval cells, written proof for the rest", by CLAUDE.md rule 12;
- "written proof, one cell", by CLAUDE.md rule 12;
- "symbolic and interval cells, written proof for the rest", by CLAUDE.md rule 12.

The options are:
- **O0**, none (outstanding), which is the status quo;
- **O1**, interval cells;
- **O1′**, symbolic and interval cells;
- **O13**, symbolic and interval cells, exact algebra for what they leave, and a written proof only for what no function decides.

**The three CLAUDE.md exclusions rest on an open input.** They read "judgment and proof that no function can decide" as reading (P) of row `proof_reach`. Under (F), at least the first and third of these three CLAUDE.md exclusions would be admitted, not excluded. Even then, nothing is admitted for Book I until its bound is sourced. So when `proof_reach` is settled, this construction resumes at A1.

**What follows a refuted cell is a separate decision, and it is taken before component 1 lands.** Moving it out leaves this comparison unchanged. Row `rule12` counts the families whose whole declared Θ is certified. A release on Θ′ "is a different declared scope", and re-selection replaces the realization. Neither changes which form certifies a family's Θ.

It must be taken first (review 15 B2). Once a form lands, it can record a refuted cell. A family would then stay in the selected tuple with a refuted support, a state no row governs:
- row `record_stage` holds a support outstanding only "until its cell proofs … exist";
- `construct.select` applies no coverage criterion (rows `select_code`, `joint_feasibility`).

So the split decision is a precondition of landing component 1 (§12.3 item 3). Until component 1 lands, O0 runs. O0 decides no cell, so no refuted cell exists.

Its A1 starts from these, each left open here.
- **Code faults against P(θ) failing.** DOMAIN.md declares each family's box, so a θ in the declared Θ meets the box's exact predicate. A computed test that rejects such a θ is a fault of the code, and its fix keeps the declared Θ (row `box_fix`). The box-fix decision fixed that direction at the declared parameter edges (row `edge_fixed`). The reverse is a fault too: a computed test that admits a θ the exact predicate leaves out. Such a θ can be drawn and, once an instances stage stores it, played (row `posed_instances`) without being in Θ, so no certificate of Θ covers it. Book I has no instances stage yet, and its sweep draws within each declared range, so a θ outside a parameter range is never drawn; one that a stated bound or the ratio stop wrongly admits can be. The box admitted in this direction before the fix and after it. `param_bounds`' 1e-9 slack predates the fix, and before it every stated bound had a fixed 1e-9 on the rounded figure. The fix widened the stated bounds' and the ratio stop's slack to `FLOAT` plus each bound's error term, so an exact figure up to `FLOAT` plus twice that term outside a bound can pass (rows `box_slack`, `code_productions`). The margin readings, still read on the rounded figure (the box-fix decision's residual), may admit too. Whether a sound box may err in one direction, and by how much, is for this decision or `float_bound`; both name both directions. A cell where P(θ) itself fails at a declared θ is different: for example, a method's reading inside the margin there (row `every_reading`), or the sweep's two-point reading (row `sweep_input`). Its fixes are another method or a narrower box. A narrower box is a restriction of Θ, so whether it is lawful is the "mandatory" question.
- **Where they are found.** The box and its coverage are the translate stage's certification (rows `box_to_translate`, `sweep_input`), whichever file the fix edits.
- **The order of re-selection and restriction.** "Restriction of Θ" ends: "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another realization. A release on Θ′ is a different declared scope" (row `another_realization`). For a Θ that is not mandatory it says "keep the passing cells" (row `keep_passing`) and "Evaluate each common assignment separately and then test the retained family jointly" (row `common_assignment`). Rule 11 puts parameter coverage under "Feasibility first" (row `feasibility_first`). "Mandatory" has no definition for Book I, so it goes by "How to settle" step 3.
- **A family no candidate covers.** The texts that bear:
  - the record stage already "refuses each type with no feasible candidate, and each family using one, with lost mass" (row `record_refuses`);
  - resolution 38's Result line says "A problem for which this construction fails has a reportable obstruction. It need not have a hands-on translation" (row `obstruction`);
  - the rule 7(d) refusal is reported "not a pass and not a reason to withhold what is covered" (row `refused_family`);
  - feasibility in the joint selection is on `e_declared` (row `joint_feasibility`).

The landing of component 1 must record a refuted cell apart from an undecided one, with the refuted obligation. Rows `keep_passing`, `support_format`, `restriction`, `conditioning`, `scope_first` and `no_new_law` serve the split decision. They stay here because they also bound what component 1 may certify.

### 12.2 Inputs (A2)

The draft has 84 rows. Every row but two is quoted, or is a summary sourced to the code or script that computes it. The two are `proof_reach` and `float_bound`. Past the exit, ask.py's quote, summary and unit tests report nothing (`docs/theory/106-measurements/a2_past_exit.py real-box-certificates-12`; ask.py takes the exit before those tests, and that order is with its builder).

**Rows added in round 12.** `free_def`, `ranking_switch`, `computed_unit` and `anchor_support_read`, the search script's hits (below).

**Rows changed in round 12.** `box_slack` states the admit extent at the ratio stop and `param_bounds`' slack as predating the fix; `code_productions` states each stated bound's and the stop's pass condition; `float_bound`'s admit direction names that extent.

**Rows added in round 11.**
- `posed_instances` and `cells_cuts` are the two hits review 19 found unentered.
- `stated_bounds` and `box_fix` are hits the rerun found: the declaration of the bounds the box reads, and the box-fix decision's rule.
- `box_slack` is the box's admit direction, measured by `edges.py`.

**Rows changed in round 11.**
- `edge_fixed` is sourced to `edges.py` and states the reject direction only.
- `float_bound` names the box's own slacks (row `box_slack`) in its admit direction.

**Rows from earlier rounds, by what they serve.**
- *The question and its form:* `rule12`, `obligations`, `cells`, `correspondence`, `masses`, `global_checks`, `restriction`, `conditioning`, `no_new_law`, `finite_enumerate`, `keep_passing`, `support_format`, `computed`, `parameter_set_computed`, `proof_judgment`, `impossible`, `workflow_decision`, `workflow_procedure`, `real_ranges`, `estimate_only`, `domain_D`, `scope_first`, `stored_domain`, `target`, `book1_weights`, `detection`.
- *The certified path* (round 10 split row `code` by file): `code_productions`, `code_solve`, `code_trace`, `code_translate`, with `book1_box`, `families`, `interval_cost`, `decimal_precedent`, `platform_pin`.
- *The evidence over Θ* (round 9 put `tools/translate.py` in the landing; round 10 entered its hits): `freeness_over_theta`, `free_def`, `ranking_switch`, `evidence_decision`, `joint_feasibility`, `select_code`, `cite_counts`, `blind_law`, `frame`, `free_point`, `compiled_counts`, `ports_reading`.
- *The box and its margins:* `numeric_guard`, `same_place`, `exact_checked`, `margin`, `every_reading`, `margin_tr7` to `margin_tr13`, `half_bend`, `outward`, `sweep_input`, `sweep`, `box_to_translate`.
- *Decision units' anchors, which read a certified support:* `computed_unit`, `anchor_support_read`.
- *Grade 4's precedent:* `grade4_check`, `grade4_precedent`, `grade4_limit`, `grade4_rank`, `grade4_by_proof`.
- *The split decision:* `another_realization`, `feasibility_first`, `common_assignment`, `record_stage`, `record_refuses`, `refused_family`, `obstruction`.

**The search** (A2) is `docs/theory/106-measurements/search.py`. Its components are A1's landing and the search's own: P §7.18 rule 12; `procedure/construct.py` and `procedure/check.py`, each whole; and Book I's `tools/record.py`, `families.json`, `productions.py`, `TRANSLATE.md`, `tools/translate.py` and `tools/bindings.py`. An entry names a component when it matches the pattern the script states (for a Book I file, its name in an entry that also says Book I). Its output at this round:
- 51 entries of `decisions.md` name a component: 31 are rows and 20 are disposed of, each with its reason in the script; none is left.
- By component: P §7.18 rule 12, 6 entries, all rows; `construct.py`, 16 (10 rows, 6 disposed); `check.py`, 25 (11, 14); `productions.py`, 12 (8, 4); `tools/record.py`, 1 (1, 0); `TRANSLATE.md`, 12 (7, 5); `families.json`, 12 (7, 5); `tools/translate.py`, 6 (6, 0); `tools/bindings.py`, 2 (2, 0).
- `docs/principles.md` names none of them.
- Rounds 10 and 11 matched "rule 12" alone, which also caught entries citing CLAUDE.md's rule 12, and Book I's file names in grade 4's entries. Under the script's patterns those are not hits on these components: CLAUDE.md rule 12 is row `computed`, and grade 4's files are not in A1's landing.
- The draft's terms are the earlier rounds' term searches, whose hits are the rows from earlier rounds.

**Round 12's side fixes** (note 103 R3; committed apart from the defect fixes): §12.1 says a θ the box wrongly admits is played only once an instances stage stores it, which Book I does not have yet (21 E1); the eight game-constants and coin entries round 11 grouped are no longer hits, since the script's rule 12 pattern is P §7.18's, and the script lists every hit by name (21 E2); §12.3 item 4 names (b) as the next method. Review 22 E1 was done inside B2's rewrite, in the defect commit.

**`proof_reach` (constraint): which obligations a written proof may discharge.** It is unchanged from round 8, which reviews 15 to 20 confirm. Its texts, whole where they bear:
- **CLAUDE.md rule 12.** "a value the procedure determines (a step's result, B, the atoms, the anchors, the selected template, a certificate's parameter set, an item's interface) is computed by the one function that implements its rule … and never typed by hand; only chosen inputs (sampled items, taught methods, reasons, sourced conventions, proofs) are written. … A check stays only as a reproduction of a construction, an independent oracle (a family's ✓), or judgment and proof that no function can decide". Under either reading, then, a proof may discharge an obligation but never types Θ or Θ′ (row `parameter_set_computed`; note 56 §1 lists "the parameter set a certificate covers" as derived).
- **Decision 2026-11-26 "The workflow is correct by construction".** "A check stays only as (a) a reproduction of a construction, (b) an independent oracle, or (c) judgment or proof no function decides".
- **Note 56 §3.** "Three kinds of check survive, each because construction is impossible for its property, not because it is easier." Its (c): "whether a cell's proof is valid: none of these is decidable by a function of the stored data … What can be constructed around them is constructed: the cell partition (P19), the replays that can refute a proof (grade 4 `prove.py`)." Its P20, "Each cell has a proof file", is **Kept** for grade 4.
- **Resolution 38 §6.** "A family certificate covers the declared parameter set Θ … For finite Θ enumerate it. For an infinite Θ, the following is a finite proof format. Each obligation must be checked in a decidable language or discharged by a checked mathematical proof."
- **P §7.18 rule 12** (`procedure/P.md`). "Enumerate a finite Θ; for an infinite Θ give finitely many cells covering Θ with a bidirectional replay correspondence per cell (§6 items 1–4). No total algorithm exists, so an incomplete search reports the uncovered cell or unproved implication as an outstanding obligation".
- **Grade 4's `TRANSLATE.md`, "By proof".** "A support too large to enumerate is certified by a written proof over finitely many cells … `prove.py` runs through the productions themselves … A replay can refute a proof but never supplies a value". The size is set just above it: "more than 2,000,000 choice paths per argument combination". `certify.py` implements it as LIMIT (row `grade4_limit`).
- **Decision 2026-11-26 "Grade 4 certificates: what the checks implement".** "`prove.py` checks the step types the proof names, per-cell constancy, bounds of at least 0.5, attained least values with a witness, and the proof's Θ′: §7.18 rule 12 and resolution §6 (a replay refutes, never sets, a value)".

Three readings fit the words.
- **§6 alone** admits any obligation, given a checked proof. Rows `computed`, `workflow_decision` and `impossible` keep a check only where no function decides. That excludes this reading under both senses of "decides" below, so it does not settle between them.
- **(P):** a proof discharges only what no function can decide at all. Rule 12's and §6's "For finite Θ enumerate it" sit on this side, and so does note 56 §3.
- **(F):** a proof discharges what lies beyond a stated feasibility bound on what a function is asked to run. Grade 4's "By proof" and note 56's P20 sit on this side. Grade 4's own LIMIT is weak support, though. `certify.py` calls it "a bound on the run, not on Θ", and its LARGER table enumerates six families past it, up to 300,000,000 choice paths (row `grade4_limit`). So whether P20's certificates are a case of (F) at all is part of the question.

The conflict lies inside adopted texts, including inside note 56 (§3 against P20). It is not text against code. Under (P), grade 4's 10 cell certificates prove by hand finite supports a function could enumerate. Under (F) they are lawful, but (F) needs a bound, and Book I states none.

**`float_bound` (constraint): restated with a scope, not a count.**
- **The certified path** is every computation a §6 obligation reads from θ:
  - the solver (row `code_solve`, `tools/solve.py`);
  - the trace (row `code_trace`, `tools/trace.py`: `pt` rounds given points to 9 places, `Trace.tool` rounds constructed points to 12);
  - the productions and the box (row `code_productions`, `productions.py`);
  - translate's evidence and places (row `code_translate`, `tools/translate.py`, with the count in `tools/bindings.py`: m and a, which rule 8 and note 91 rule 5 read).
- **What lies on it** is not listed here. Rounds 7 and 8 typed counts, and round 9 typed classes; each list was found to say more than its source computes. No file the setup reads pins the interpreter or the platform library, so no row sources an error bound for any computation on the path.
- **What is pending.** For every computation on that path: an error bound or an exact decision over a cell, on an interpreter and library the build fixes.
- **Where the inventory goes.** It is the first artefact of `float_bound`'s own construction, made there by a script and sourced to it (CLAUDE.md rule 12).

**The box errs both ways.** Review 16's check measured the box refusing declared θ at 4 of 168 declared parameter edges in 2 families, because a stated bound read the rounded figure with a fixed 1e-9 slack. The box now reads each bound on the stored figure widened by the error rounding puts into its measure, plus `FLOAT` (decision 2026-11-30 "Book I: the box reads a stated bound with the stored figure's rounding error").
- *Reject direction* (row `edge_fixed`, `edges.py` part 1): no edge has a draw the box refuses with `trace.pt`'s rounding and passes without it. At 125 of the 168 edges some draw is still left out, for other reasons, and each such draw is left out without the rounding too. This reaches only the declared parameter edges. The boundaries of stated bounds inside the parameter box (a length, an angle, the turn round a point) are covered by the fix by construction, but nothing measured them.
- *Admit direction* (row `box_slack`, `edges.py` parts 2 and 3): `param_bounds` holds for the parameter 5e-10 outside its range at all 168 edges, a slack of 1e-9 that predates the fix. A stated bound and the ratio stop pass a stored measure down to the bound less `FLOAT` and its error term (row `code_productions`), so an exact figure up to `FLOAT` plus twice that term outside can pass. At the ratio stop, a stored triangle passes while an exact triangle rounding to it is 6.5e-9 under 1/5. Before the fix a fixed 1e-9 on the rounded figure admitted the same way, less far. `FLOAT` "is not itself a derived bound" (the decision's residual).
- So the fix closed the reject direction at the edges and widened the admit direction. The admit direction goes to the split decision and to `float_bound`, with the margin readings.
- That decision names its home as the translate stage's certification, the stage the trace review 14 decision hands box findings to.
- Its rule is §7.18 rule 12 with §6's P(θ) read at θ.
- `numeric_guard` is only its nearest precedent.
- Its residual (the margin and incidence tests) is part of `float_bound`.

**What runs, and the sweep** (carried from §10.2, review 18 E1).
- Row `record_stage` is the decision that put O0 in place. Every support is "recorded as outstanding … until its cell proofs over the real ranges exist". Its "cell proofs" names a form, which bears on `proof_reach`. Whichever form lands amends that sentence.
- Row `sweep_input` makes the sweep "the input to the translate stage's certification of the parameter ranges". It is evidence, not a certificate.
- Row `sweep` counts no draw the box leaves out, so it cannot show that Θ's edges are covered. Row `edge_fixed` measures those edges directly.

### 12.3 Program index: what settles each, in order

§12.3 is the index of the decisions this note opens (CLAUDE.md rule 2). Each item reports back here.

1. **`proof_reach`.** It goes by "How to settle" step 2, recorded by a `procedure/decide.py add` entry. The entry amends:
   - CLAUDE.md rule 12;
   - the decision "Grade 4 certificates: what the checks implement";
   - grade 4's `TRANSLATE.md` "By proof";
   - note 56 §3 and P20;
   - §7.18 rule 12 and resolution 38 §6.

   It is a workflow change under CLAUDE.md rule 14, and it bears on §7.18 rule 14.
   - **Book I's bound.** If (F) is adopted, Book I's bound needs its own source. Grade 4's LIMIT is not a precedent. Its route is a measurement: the cost per cell of each form over the path in rows `code_*`, and the time the build may spend on the translate stage, which no decision states.
2. **`float_bound`.** It gets its own construction from A1. Its first artefact is the script-made inventory of the path. It lands in `productions.py`, `tools/solve.py`, `tools/trace.py`, `tools/translate.py` and `tools/bindings.py`, together with every consumer of `same_place`. It may stop at A4 without an ask, and it bears on every option except O0. Its candidate sources are a pinned interpreter and library with stated bounds, or a correctly rounded library (row `decimal_precedent`).
3. **The split decision.** Its subjects are code faults in both directions (the box's slacks and margins among them) against P(θ) failing, the order of re-selection and restriction, "mandatory" (by step 3), and a family no candidate covers (§12.1). It is taken before component 1 lands.
4. **This note** resumes at A1 once items 1 and 2 are settled, under method (b): round 12 is (a), and note 103 R2 alternates. Its landing waits on item 3.

**O0's standing (note 111 "What runs").** O0 is what runs. It fails no constraint row: each kept family's support is outstanding, and check.py names it. Its standing against the other options is not derived while A2 is open. Whether O1, O1′ or O13 certifies any family turns on `float_bound` for all three. For O1 it also turns on a cost that row `interval_cost` measured on part of the path only.

**Meanwhile** O0 runs, and no kernel file changes on this note. The box fix of row `edge_fixed` is its own decision and does not depend on this one; its admit direction (row `box_slack`) is item 3's and item 2's.

## 13. Rounds 13 and 14: rederived from A1, then patched; stopped at A2

> **Superseded by §14 (round 15).** Round 13 failed both readers (reviews 25 and 26). Round 14 passed reader A (review 27) and failed reader B on one editorial item (review 28 E1): four dispositions in the search script gave a false reason for anchors. It is answered in §14. The drafts real-box-certificates-13 and -14 are kept as those rounds' records.

Round 13 rederived from A1 (method (b); note 103 R2, round 12 patched) and answered reviews 23 and 24. Round 14 patches it (method (a)) and answers reviews 25 and 26. Neither pair has editorial findings, so each round is one commit. Its draft is `docs/ask-drafts/real-box-certificates-14.json`, with A1 unchanged and A2 set again. Its `exit` record is A2's: "['proof_reach', 'float_bound'] have no source that resolves". The drafts `-5` to `-13` are kept as those rounds' records. §13 is whole: it carries every text it relies on from §§10–12.

**Round 14's changes** (reviews 25 and 26, blocking items):
- **The search passes at the commit that cites it** (25 B1, 26 B1). Round 13 counted before it was rebased onto the decision "Component reads follow check.py; gate B reads Book I (note 56 §3)", which names `check.py`, so `search.py` exited 1 at that commit. The script now disposes of it: the entry is the compiler's reading of a `#k` component and gate B's reproduction of Book I's count, and m reaches this note only through rows `ports_reading` and `compiled_counts`. §13.2's counts are the script's output at the commit that carries this round.
- **A disposition its own entry contradicts is refused** (25 B2). "Column digits are committed at their chart cell …" was disposed of as reading no parameter range, but it sizes a layout from "maxima over the certified Θ, recorded by certify.py or stated by proof cells". It is now row `layout_maxima`. The script now refuses a reason that says an entry reads no parameter, or states nothing a certificate of Θ must hold, when the entry itself speaks of Θ, a certified support or every parameter. Rechecking every entry that shared that reason, and every other reason, found one more. "Template selection counts only functional foils …" was disposed of as governing grade 4's files only, but it adopts its rules into §7.18, and its rule 4 reads "R_T, the type's certified result set". It is now row `certified_results`, and the script refuses a grade-4-only reason on an entry that adopts its rule into §7.18. The other nine entries with the layout reason name no Θ, certified support or parameter.

**Round 13's changes:**
- **P §7.18 is searched whole** (23 B1). A1 lands in the section, so `search.py`'s P component is §7.18, not rule 12. Of its 44 hits, three bear and are rows: "A route's success includes the method's scored work …" (`support_not_narrowed`), "A look that finds a wrong template …" (`look_template`, whose round 11 disposition round 12 dropped) and "The interfaces stage builds no family the record refuses …" (`refused_not_built`).
- **Book I's own record of its boxes is entered** (24 B1). The trace review 4 and 5 entries say each refusal was fixed in a solver's step or a family's box (rows `boxes_tr4`, `boxes_tr5`). They are precedent for the split decision's "mandatory" question (§13.1). The review 5 entry's disposition in the script is withdrawn, and the script now refuses an entry that is both a row and disposed of.

### 13.1 Decision record (A1)

**Decided:** the certificate form by which P §7.18 rule 12 (`procedure/P.md`) certifies the parameter support of a sampled family whose declared parameters are real ranges.

**Lands in:**
- P §7.18 (`procedure/P.md`; note 15 §7.18 is a pointer to it);
- Book I's `tools/record.py`, `tools/translate.py`, `TRANSLATE.md` and `productions.py`;
- `procedure/check.py`;
- `procedure/construct.py`.

`tools/translate.py` came into this list in round 9. A certificate must bound the evidence counts m and a over Θ: resolution 38 §6 item 3, and row `freeness_over_theta`.

**Rows of CLAUDE.md's table:** "Turn sampled problems into game tasks", "Sample the domain", "Change the workflow".

**One component, the certificate form.** It has eight values. Four are excluded:
- "the stored instances as Θ", by P §7.18 rule 14;
- "interval cells, written proof for the rest", by CLAUDE.md rule 12;
- "written proof, one cell", by CLAUDE.md rule 12;
- "symbolic and interval cells, written proof for the rest", by CLAUDE.md rule 12.

The options are:
- **O0**, none (outstanding), which is the status quo;
- **O1**, interval cells;
- **O1′**, symbolic and interval cells;
- **O13**, symbolic and interval cells, exact algebra for what they leave, and a written proof only for what no function decides.

**The three CLAUDE.md exclusions rest on an open input.** They read "judgment and proof that no function can decide" as reading (P) of row `proof_reach`. Under (F), at least the first and third of these three CLAUDE.md exclusions would be admitted, not excluded. Even then, nothing is admitted for Book I until its bound is sourced. So when `proof_reach` is settled, this construction resumes at A1.

**What follows a refuted cell is a separate decision, and it is taken before component 1 lands.** Moving it out leaves this comparison unchanged. Row `rule12` counts the families whose whole declared Θ is certified. A release on Θ′ "is a different declared scope", and re-selection replaces the realization. Neither changes which form certifies a family's Θ.

It must be taken first (review 15 B2). Once a form lands, it can record a refuted cell. A family would then stay in the selected tuple with a refuted support, a state no row governs:
- row `record_stage` holds a support outstanding only "until its cell proofs … exist";
- `construct.select` applies no coverage criterion (rows `select_code`, `joint_feasibility`).

So the split decision is a precondition of landing component 1 (§13.3 item 3). Until component 1 lands, O0 runs. O0 decides no cell, so no refuted cell exists.

Its A1 starts from these, each left open here.
- **Code faults against P(θ) failing.** DOMAIN.md declares each family's box, so a θ in the declared Θ meets the box's exact predicate. A computed test that rejects such a θ is a fault of the code, and its fix keeps the declared Θ (row `box_fix`). The box-fix decision fixed that direction at the declared parameter edges (row `edge_fixed`). The reverse is a fault too: a computed test that admits a θ the exact predicate leaves out. Such a θ can be drawn and, once an instances stage stores it, played (row `posed_instances`) without being in Θ, so no certificate of Θ covers it. Book I has no instances stage yet, and its sweep draws within each declared range, so a θ outside a parameter range is never drawn; one that a stated bound or the ratio stop wrongly admits can be. The box admitted in this direction before the fix and after it. `param_bounds`' 1e-9 slack predates the fix, and before it every stated bound had a fixed 1e-9 on the rounded figure. The fix widened the stated bounds' and the ratio stop's slack to `FLOAT` plus each bound's error term, so an exact figure up to `FLOAT` plus twice that term outside a bound can pass (rows `box_slack`, `code_productions`). The margin readings, still read on the rounded figure (the box-fix decision's residual), may admit too. Whether a sound box may err in one direction, and by how much, is for this decision or `float_bound`; both name both directions. A cell where P(θ) itself fails at a declared θ is different: for example, a method's reading inside the margin there (row `every_reading`), or the sweep's two-point reading (row `sweep_input`). Its fixes are another method or a narrower box. A narrower box is a restriction of Θ, so whether it is lawful is the "mandatory" question.
- **Where they are found.** The box and its coverage are the translate stage's certification (rows `box_to_translate`, `sweep_input`), whichever file the fix edits.
- **The order of re-selection and restriction.** "Restriction of Θ" ends: "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another realization. A release on Θ′ is a different declared scope" (row `another_realization`). For a Θ that is not mandatory it says "keep the passing cells" (row `keep_passing`) and "Evaluate each common assignment separately and then test the retained family jointly" (row `common_assignment`). Rule 11 puts parameter coverage under "Feasibility first" (row `feasibility_first`). "Mandatory" has no definition for Book I, so it goes by "How to settle" step 3. The texts it starts from pull two ways:
  - Book I has treated its boxes as inputs to narrow when the code refused a θ: after trace reviews 4 and 5, "every refusal … was fixed in the inputs (a solver's step or a family's box)" and "in the solvers' steps or the families' boxes" (rows `boxes_tr4`, `boxes_tr5`). Those boxes were narrowed at the trace stage, before any certificate, so they are precedent for what a declared box is, not a ruling on Θ once declared.
  - A support is not narrowed for a step type no sample shows: that is "a certificate failure, fixed by extending the bank with the generator …, never by narrowing the support" (row `support_not_narrowed`, whose entry also withdraws an item support Θ′ except "where a template's own predicates fail").
- **A family no candidate covers.** The texts that bear:
  - the record stage already "refuses each type with no feasible candidate, and each family using one, with lost mass" (row `record_refuses`);
  - resolution 38's Result line says "A problem for which this construction fails has a reportable obstruction. It need not have a hands-on translation" (row `obstruction`);
  - the rule 7(d) refusal is reported "not a pass and not a reason to withhold what is covered" (row `refused_family`);
  - feasibility in the joint selection is on `e_declared` (row `joint_feasibility`);
  - a look that finds no surviving template leaves "a reportable obstruction unless the vocabulary is extended under rule 6 and re-certified" (row `look_template`);
  - downstream, "Nothing about a refused family is compiled or gated, and nothing is waived silently" (row `refused_not_built`).

The landing of component 1 must record a refuted cell apart from an undecided one, with the refuted obligation. Rows `keep_passing`, `support_format`, `restriction`, `conditioning`, `scope_first`, `no_new_law`, `boxes_tr4`, `boxes_tr5`, `support_not_narrowed`, `look_template` and `refused_not_built` serve the split decision. They stay here because they also bound what component 1 may certify.

### 13.2 Inputs (A2)

The draft has 91 rows. Every row but two is quoted, or is a summary sourced to the code or script that computes it. The two are `proof_reach` and `float_bound`. Past the exit, ask.py's quote, summary and unit tests report nothing (`docs/theory/106-measurements/a2_past_exit.py real-box-certificates-14`; ask.py takes the exit before those tests, and that order is with its builder).

**Rows added in round 14.** `layout_maxima` and `certified_results` state what a certificate must give beyond the support itself, beside rows `masses` (§6's ranking extrema) and `computed_unit` (25 B2). Where Θ is not enumerated, the proof cells must state a layout's maxima over Θ and a type's result set R_T.

**Rows added in round 13.** `boxes_tr4`, `boxes_tr5`, `support_not_narrowed`, `look_template` and `refused_not_built`: the hits of P §7.18 searched whole, and the trace review 4 and 5 entries' sentence on Book I's boxes (reviews 23 B1, 24 B1).

**Rows added in round 12.** `free_def`, `ranking_switch`, `computed_unit` and `anchor_support_read`, the search script's hits (below).

**Rows changed in round 12.** `box_slack` states the admit extent at the ratio stop and `param_bounds`' slack as predating the fix; `code_productions` states each stated bound's and the stop's pass condition; `float_bound`'s admit direction names that extent.

**Rows added in round 11.**
- `posed_instances` and `cells_cuts` are the two hits review 19 found unentered.
- `stated_bounds` and `box_fix` are hits the rerun found: the declaration of the bounds the box reads, and the box-fix decision's rule.
- `box_slack` is the box's admit direction, measured by `edges.py`.

**Rows changed in round 11.**
- `edge_fixed` is sourced to `edges.py` and states the reject direction only.
- `float_bound` names the box's own slacks (row `box_slack`) in its admit direction.

**Rows from earlier rounds, by what they serve.**
- *The question and its form:* `rule12`, `obligations`, `cells`, `correspondence`, `masses`, `global_checks`, `restriction`, `conditioning`, `no_new_law`, `finite_enumerate`, `keep_passing`, `support_format`, `computed`, `parameter_set_computed`, `proof_judgment`, `impossible`, `workflow_decision`, `workflow_procedure`, `real_ranges`, `estimate_only`, `domain_D`, `scope_first`, `stored_domain`, `target`, `book1_weights`, `detection`.
- *The certified path* (round 10 split row `code` by file): `code_productions`, `code_solve`, `code_trace`, `code_translate`, with `book1_box`, `families`, `interval_cost`, `decimal_precedent`, `platform_pin`.
- *The evidence over Θ* (round 9 put `tools/translate.py` in the landing; round 10 entered its hits): `freeness_over_theta`, `free_def`, `ranking_switch`, `evidence_decision`, `joint_feasibility`, `select_code`, `cite_counts`, `blind_law`, `frame`, `free_point`, `compiled_counts`, `ports_reading`.
- *The box and its margins:* `numeric_guard`, `same_place`, `exact_checked`, `margin`, `every_reading`, `margin_tr7` to `margin_tr13`, `half_bend`, `outward`, `sweep_input`, `sweep`, `box_to_translate`.
- *Decision units' anchors, which read a certified support:* `computed_unit`, `anchor_support_read`.
- *What a certificate states beyond the support* (round 14): `layout_maxima`, `certified_results`.
- *Grade 4's precedent:* `grade4_check`, `grade4_precedent`, `grade4_limit`, `grade4_rank`, `grade4_by_proof`.
- *The split decision:* `another_realization`, `feasibility_first`, `common_assignment`, `record_stage`, `record_refuses`, `refused_family`, `obstruction`.

**The search** (A2) is `docs/theory/106-measurements/search.py`. Its components are A1's landing, each as A1 names it: P §7.18, the whole section; `procedure/construct.py` and `procedure/check.py`, each whole; and Book I's `tools/record.py`, `families.json`, `productions.py`, `TRANSLATE.md`, `tools/translate.py` and `tools/bindings.py`. An entry names a component when it matches the pattern the script states (for a Book I file, its name in an entry that also says Book I). Its output at this round:
- 74 entries of `decisions.md` name a component: 37 are rows and 37 are disposed of, each with its reason in the script; none is left, none is both, and no disposition is one its own entry contradicts.
- By component: P §7.18, 44 entries (24 rows, 20 disposed); `construct.py`, 16 (10, 6); `check.py`, 26 (12, 14); `families.json`, 12 (7, 5); `productions.py`, 12 (8, 4); `TRANSLATE.md`, 12 (7, 5); `tools/translate.py`, 6 (6, 0); `tools/bindings.py`, 2 (2, 0); `tools/record.py`, 1 (1, 0).
- `docs/principles.md` names none of them.
- Most of §7.18's disposed hits are rules on templates, layouts and compiled items for a given instance, which read no parameter range; the script gives each its reason, and refuses that reason where the entry speaks of Θ (round 14). The trace review 5 entry, disposed of in round 12, is now row `boxes_tr5` (review 24 B1).
- The draft's terms are the earlier rounds' term searches, whose hits are the rows from earlier rounds.

**`proof_reach` (constraint): which obligations a written proof may discharge.** It is unchanged from round 8, which reviews 15 to 20 confirm. Its texts, whole where they bear:
- **CLAUDE.md rule 12.** "a value the procedure determines (a step's result, B, the atoms, the anchors, the selected template, a certificate's parameter set, an item's interface) is computed by the one function that implements its rule … and never typed by hand; only chosen inputs (sampled items, taught methods, reasons, sourced conventions, proofs) are written. … A check stays only as a reproduction of a construction, an independent oracle (a family's ✓), or judgment and proof that no function can decide". Under either reading, then, a proof may discharge an obligation but never types Θ or Θ′ (row `parameter_set_computed`; note 56 §1 lists "the parameter set a certificate covers" as derived).
- **Decision 2026-11-26 "The workflow is correct by construction".** "A check stays only as (a) a reproduction of a construction, (b) an independent oracle, or (c) judgment or proof no function decides".
- **Note 56 §3.** "Three kinds of check survive, each because construction is impossible for its property, not because it is easier." Its (c): "whether a cell's proof is valid: none of these is decidable by a function of the stored data … What can be constructed around them is constructed: the cell partition (P19), the replays that can refute a proof (grade 4 `prove.py`)." Its P20, "Each cell has a proof file", is **Kept** for grade 4.
- **Resolution 38 §6.** "A family certificate covers the declared parameter set Θ … For finite Θ enumerate it. For an infinite Θ, the following is a finite proof format. Each obligation must be checked in a decidable language or discharged by a checked mathematical proof."
- **P §7.18 rule 12** (`procedure/P.md`). "Enumerate a finite Θ; for an infinite Θ give finitely many cells covering Θ with a bidirectional replay correspondence per cell (§6 items 1–4). No total algorithm exists, so an incomplete search reports the uncovered cell or unproved implication as an outstanding obligation".
- **Grade 4's `TRANSLATE.md`, "By proof".** "A support too large to enumerate is certified by a written proof over finitely many cells … `prove.py` runs through the productions themselves … A replay can refute a proof but never supplies a value". The size is set just above it: "more than 2,000,000 choice paths per argument combination". `certify.py` implements it as LIMIT (row `grade4_limit`).
- **Decision 2026-11-26 "Grade 4 certificates: what the checks implement".** "`prove.py` checks the step types the proof names, per-cell constancy, bounds of at least 0.5, attained least values with a witness, and the proof's Θ′: §7.18 rule 12 and resolution §6 (a replay refutes, never sets, a value)".

Three readings fit the words.
- **§6 alone** admits any obligation, given a checked proof. Rows `computed`, `workflow_decision` and `impossible` keep a check only where no function decides. That excludes this reading under both senses of "decides" below, so it does not settle between them.
- **(P):** a proof discharges only what no function can decide at all. Rule 12's and §6's "For finite Θ enumerate it" sit on this side, and so does note 56 §3.
- **(F):** a proof discharges what lies beyond a stated feasibility bound on what a function is asked to run. Grade 4's "By proof" and note 56's P20 sit on this side. Grade 4's own LIMIT is weak support, though. `certify.py` calls it "a bound on the run, not on Θ", and its LARGER table enumerates six families past it, up to 300,000,000 choice paths (row `grade4_limit`). So whether P20's certificates are a case of (F) at all is part of the question.

The conflict lies inside adopted texts, including inside note 56 (§3 against P20). It is not text against code. Under (P), grade 4's 10 cell certificates prove by hand finite supports a function could enumerate. Under (F) they are lawful, but (F) needs a bound, and Book I states none.

**`float_bound` (constraint): restated with a scope, not a count.**
- **The certified path** is every computation a §6 obligation reads from θ:
  - the solver (row `code_solve`, `tools/solve.py`);
  - the trace (row `code_trace`, `tools/trace.py`: `pt` rounds given points to 9 places, `Trace.tool` rounds constructed points to 12);
  - the productions and the box (row `code_productions`, `productions.py`);
  - translate's evidence and places (row `code_translate`, `tools/translate.py`, with the count in `tools/bindings.py`: m and a, which rule 8 and note 91 rule 5 read).
- **What lies on it** is not listed here. Rounds 7 and 8 typed counts, and round 9 typed classes; each list was found to say more than its source computes. No file the setup reads pins the interpreter or the platform library, so no row sources an error bound for any computation on the path.
- **What is pending.** For every computation on that path: an error bound or an exact decision over a cell, on an interpreter and library the build fixes.
- **Where the inventory goes.** It is the first artefact of `float_bound`'s own construction, made there by a script and sourced to it (CLAUDE.md rule 12).

**The box errs both ways.** Review 16's check measured the box refusing declared θ at 4 of 168 declared parameter edges in 2 families, because a stated bound read the rounded figure with a fixed 1e-9 slack. The box now reads each bound on the stored figure widened by the error rounding puts into its measure, plus `FLOAT` (decision 2026-11-30 "Book I: the box reads a stated bound with the stored figure's rounding error").
- *Reject direction* (row `edge_fixed`, `edges.py` part 1): no edge has a draw the box refuses with `trace.pt`'s rounding and passes without it. At 125 of the 168 edges some draw is still left out, for other reasons, and each such draw is left out without the rounding too. This reaches only the declared parameter edges. The boundaries of stated bounds inside the parameter box (a length, an angle, the turn round a point) are covered by the fix by construction, but nothing measured them.
- *Admit direction* (row `box_slack`, `edges.py` parts 2 and 3): `param_bounds` holds for the parameter 5e-10 outside its range at all 168 edges, a slack of 1e-9 that predates the fix. A stated bound and the ratio stop pass a stored measure down to the bound less `FLOAT` and its error term (row `code_productions`), so an exact figure up to `FLOAT` plus twice that term outside can pass. At the ratio stop, a stored triangle passes while an exact triangle rounding to it is 6.5e-9 under 1/5. Before the fix a fixed 1e-9 on the rounded figure admitted the same way, less far. `FLOAT` "is not itself a derived bound" (the decision's residual).
- So the fix closed the reject direction at the edges and widened the admit direction. The admit direction goes to the split decision and to `float_bound`, with the margin readings.
- That decision names its home as the translate stage's certification, the stage the trace review 14 decision hands box findings to.
- Its rule is §7.18 rule 12 with §6's P(θ) read at θ.
- `numeric_guard` is only its nearest precedent.
- Its residual (the margin and incidence tests) is part of `float_bound`.

**What runs, and the sweep** (carried from §10.2, review 18 E1).
- Row `record_stage` is the decision that put O0 in place. Every support is "recorded as outstanding … until its cell proofs over the real ranges exist". Its "cell proofs" names a form, which bears on `proof_reach`. Whichever form lands amends that sentence.
- Row `sweep_input` makes the sweep "the input to the translate stage's certification of the parameter ranges". It is evidence, not a certificate.
- Row `sweep` counts no draw the box leaves out, so it cannot show that Θ's edges are covered. Row `edge_fixed` measures those edges directly.

### 13.3 Program index: what settles each, in order

§13.3 is the index of the decisions this note opens (CLAUDE.md rule 2). Each item reports back here.

1. **`proof_reach`.** It goes by "How to settle" step 2, recorded by a `procedure/decide.py add` entry. The entry amends:
   - CLAUDE.md rule 12;
   - the decision "Grade 4 certificates: what the checks implement";
   - grade 4's `TRANSLATE.md` "By proof";
   - note 56 §3 and P20;
   - §7.18 rule 12 and resolution 38 §6.

   It is a workflow change under CLAUDE.md rule 14, and it bears on §7.18 rule 14.
   - **Book I's bound.** If (F) is adopted, Book I's bound needs its own source. Grade 4's LIMIT is not a precedent. Its route is a measurement: the cost per cell of each form over the path in rows `code_*`, and the time the build may spend on the translate stage, which no decision states.
2. **`float_bound`.** It gets its own construction from A1. Its first artefact is the script-made inventory of the path. It lands in `productions.py`, `tools/solve.py`, `tools/trace.py`, `tools/translate.py` and `tools/bindings.py`, together with every consumer of `same_place`. It may stop at A4 without an ask, and it bears on every option except O0. Its candidate sources are a pinned interpreter and library with stated bounds, or a correctly rounded library (row `decimal_precedent`).
3. **The split decision.** Its subjects are code faults in both directions (the box's slacks and margins among them) against P(θ) failing, the order of re-selection and restriction, "mandatory" (by step 3), and a family no candidate covers (§13.1). It is taken before component 1 lands.
4. **This note** resumes at A1 once items 1 and 2 are settled, under method (b): round 14 is (a), and note 103 R2 alternates. Its landing waits on item 3.

**O0's standing (note 111 "What runs").** O0 is what runs. It fails no constraint row: each kept family's support is outstanding, and check.py names it. Its standing against the other options is not derived while A2 is open. Whether O1, O1′ or O13 certifies any family turns on `float_bound` for all three. For O1 it also turns on a cost that row `interval_cost` measured on part of the path only.

**Meanwhile** O0 runs, and no kernel file changes on this note. The box fix of row `edge_fixed` is its own decision and does not depend on this one; its admit direction (row `box_slack`) is item 3's and item 2's.

## 14. Round 15: rederived from A1; stopped at A2

Round 15 rederives from A1 (method (b); note 103 R2, round 14 patched). It answers review 28, whose one finding is editorial (E1); review 27 passed round 14. E1 is the round's only change, so it is one commit. Its draft is `docs/ask-drafts/real-box-certificates-15.json`, with A1 and A2 set again and both unchanged from `-14`. Its `exit` record is A2's: "['proof_reach', 'float_bound'] have no source that resolves". The drafts `-5` to `-14` are kept as those rounds' records. §14 is whole: it carries every text it relies on from §§10–13.

**Round 15's change** (review 28 E1). Four of `search.py`'s dispositions said anchor families have no declared Θ to certify. Book I's `tools/record.py` certifies each anchor over a one-instance Θ, its stored, step-checked trace, by enumeration (`"status": "certified", "method": "enumerated"`). Each reason now says so: an anchor's Θ is its one stored instance, certified by enumeration, with no real range. The conclusion is unchanged, since such a Θ is finite and enumerated, and nothing in this note's question reads it.

**Round 14's changes** (reviews 25 and 26, blocking items; carried from §13):
- **The search passes at the commit that cites it** (25 B1, 26 B1). Round 13 counted before it was rebased onto the decision "Component reads follow check.py; gate B reads Book I (note 56 §3)", which names `check.py`, so `search.py` exited 1 at that commit. The script now disposes of it: the entry is the compiler's reading of a `#k` component and gate B's reproduction of Book I's count, and m reaches this note only through rows `ports_reading` and `compiled_counts`. §13.2's counts were the script's output at round 14's commit; §14.2's are its output at round 15's.
- **A disposition its own entry contradicts is refused** (25 B2). "Column digits are committed at their chart cell …" was disposed of as reading no parameter range, but it sizes a layout from "maxima over the certified Θ, recorded by certify.py or stated by proof cells". It is now row `layout_maxima`. The script now refuses a reason that says an entry reads no parameter, or states nothing a certificate of Θ must hold, when the entry itself speaks of Θ, a certified support or every parameter. Rechecking every entry that shared that reason, and every other reason, found one more. "Template selection counts only functional foils …" was disposed of as governing grade 4's files only, but it adopts its rules into §7.18, and its rule 4 reads "R_T, the type's certified result set". It is now row `certified_results`, and the script refuses a grade-4-only reason on an entry that adopts its rule into §7.18. The other nine entries with the layout reason name no Θ, certified support or parameter.

**Round 13's changes:**
- **P §7.18 is searched whole** (23 B1). A1 lands in the section, so `search.py`'s P component is §7.18, not rule 12. Of its 44 hits, three bear and are rows: "A route's success includes the method's scored work …" (`support_not_narrowed`), "A look that finds a wrong template …" (`look_template`, whose round 11 disposition round 12 dropped) and "The interfaces stage builds no family the record refuses …" (`refused_not_built`).
- **Book I's own record of its boxes is entered** (24 B1). The trace review 4 and 5 entries say each refusal was fixed in a solver's step or a family's box (rows `boxes_tr4`, `boxes_tr5`). They are precedent for the split decision's "mandatory" question (§14.1). The review 5 entry's disposition in the script is withdrawn, and the script now refuses an entry that is both a row and disposed of.

### 14.1 Decision record (A1)

**Decided:** the certificate form by which P §7.18 rule 12 (`procedure/P.md`) certifies the parameter support of a sampled family whose declared parameters are real ranges.

**Lands in:**
- P §7.18 (`procedure/P.md`; note 15 §7.18 is a pointer to it);
- Book I's `tools/record.py`, `tools/translate.py`, `TRANSLATE.md` and `productions.py`;
- `procedure/check.py`;
- `procedure/construct.py`.

`tools/translate.py` came into this list in round 9. A certificate must bound the evidence counts m and a over Θ: resolution 38 §6 item 3, and row `freeness_over_theta`.

**Rows of CLAUDE.md's table:** "Turn sampled problems into game tasks", "Sample the domain", "Change the workflow".

**One component, the certificate form.** It has eight values. Four are excluded:
- "the stored instances as Θ", by P §7.18 rule 14;
- "interval cells, written proof for the rest", by CLAUDE.md rule 12;
- "written proof, one cell", by CLAUDE.md rule 12;
- "symbolic and interval cells, written proof for the rest", by CLAUDE.md rule 12.

The options are:
- **O0**, none (outstanding), which is the status quo;
- **O1**, interval cells;
- **O1′**, symbolic and interval cells;
- **O13**, symbolic and interval cells, exact algebra for what they leave, and a written proof only for what no function decides.

**The three CLAUDE.md exclusions rest on an open input.** They read "judgment and proof that no function can decide" as reading (P) of row `proof_reach`. Under (F), at least the first and third of these three CLAUDE.md exclusions would be admitted, not excluded. Even then, nothing is admitted for Book I until its bound is sourced. So when `proof_reach` is settled, this construction resumes at A1.

**What follows a refuted cell is a separate decision, and it is taken before component 1 lands.** Moving it out leaves this comparison unchanged. Row `rule12` counts the families whose whole declared Θ is certified. A release on Θ′ "is a different declared scope", and re-selection replaces the realization. Neither changes which form certifies a family's Θ.

It must be taken first (review 15 B2). Once a form lands, it can record a refuted cell. A family would then stay in the selected tuple with a refuted support, a state no row governs:
- row `record_stage` holds a support outstanding only "until its cell proofs … exist";
- `construct.select` applies no coverage criterion (rows `select_code`, `joint_feasibility`).

So the split decision is a precondition of landing component 1 (§14.3 item 3). Until component 1 lands, O0 runs. O0 decides no cell, so no refuted cell exists.

Its A1 starts from these, each left open here.
- **Code faults against P(θ) failing.** DOMAIN.md declares each family's box, so a θ in the declared Θ meets the box's exact predicate. A computed test that rejects such a θ is a fault of the code, and its fix keeps the declared Θ (row `box_fix`). The box-fix decision fixed that direction at the declared parameter edges (row `edge_fixed`). The reverse is a fault too: a computed test that admits a θ the exact predicate leaves out. Such a θ can be drawn and, once an instances stage stores it, played (row `posed_instances`) without being in Θ, so no certificate of Θ covers it. Book I has no instances stage yet, and its sweep draws within each declared range, so a θ outside a parameter range is never drawn; one that a stated bound or the ratio stop wrongly admits can be. The box admitted in this direction before the fix and after it. `param_bounds`' 1e-9 slack predates the fix, and before it every stated bound had a fixed 1e-9 on the rounded figure. The fix widened the stated bounds' and the ratio stop's slack to `FLOAT` plus each bound's error term, so an exact figure up to `FLOAT` plus twice that term outside a bound can pass (rows `box_slack`, `code_productions`). The margin readings, still read on the rounded figure (the box-fix decision's residual), may admit too. Whether a sound box may err in one direction, and by how much, is for this decision or `float_bound`; both name both directions. A cell where P(θ) itself fails at a declared θ is different: for example, a method's reading inside the margin there (row `every_reading`), or the sweep's two-point reading (row `sweep_input`). Its fixes are another method or a narrower box. A narrower box is a restriction of Θ, so whether it is lawful is the "mandatory" question.
- **Where they are found.** The box and its coverage are the translate stage's certification (rows `box_to_translate`, `sweep_input`), whichever file the fix edits.
- **The order of re-selection and restriction.** "Restriction of Θ" ends: "If Θ is mandatory, any omitted parameter is a coverage failure. Record it and seek another realization. A release on Θ′ is a different declared scope" (row `another_realization`). For a Θ that is not mandatory it says "keep the passing cells" (row `keep_passing`) and "Evaluate each common assignment separately and then test the retained family jointly" (row `common_assignment`). Rule 11 puts parameter coverage under "Feasibility first" (row `feasibility_first`). "Mandatory" has no definition for Book I, so it goes by "How to settle" step 3. The texts it starts from pull two ways:
  - Book I has treated its boxes as inputs to narrow when the code refused a θ: after trace reviews 4 and 5, "every refusal … was fixed in the inputs (a solver's step or a family's box)" and "in the solvers' steps or the families' boxes" (rows `boxes_tr4`, `boxes_tr5`). Those boxes were narrowed at the trace stage, before any certificate, so they are precedent for what a declared box is, not a ruling on Θ once declared.
  - A support is not narrowed for a step type no sample shows: that is "a certificate failure, fixed by extending the bank with the generator …, never by narrowing the support" (row `support_not_narrowed`, whose entry also withdraws an item support Θ′ except "where a template's own predicates fail").
- **A family no candidate covers.** The texts that bear:
  - the record stage already "refuses each type with no feasible candidate, and each family using one, with lost mass" (row `record_refuses`);
  - resolution 38's Result line says "A problem for which this construction fails has a reportable obstruction. It need not have a hands-on translation" (row `obstruction`);
  - the rule 7(d) refusal is reported "not a pass and not a reason to withhold what is covered" (row `refused_family`);
  - feasibility in the joint selection is on `e_declared` (row `joint_feasibility`);
  - a look that finds no surviving template leaves "a reportable obstruction unless the vocabulary is extended under rule 6 and re-certified" (row `look_template`);
  - downstream, "Nothing about a refused family is compiled or gated, and nothing is waived silently" (row `refused_not_built`).

The landing of component 1 must record a refuted cell apart from an undecided one, with the refuted obligation. Rows `keep_passing`, `support_format`, `restriction`, `conditioning`, `scope_first`, `no_new_law`, `boxes_tr4`, `boxes_tr5`, `support_not_narrowed`, `look_template` and `refused_not_built` serve the split decision. They stay here because they also bound what component 1 may certify.

### 14.2 Inputs (A2)

The draft has 91 rows. Every row but two is quoted, or is a summary sourced to the code or script that computes it. The two are `proof_reach` and `float_bound`. Past the exit, ask.py's quote, summary and unit tests report nothing (`docs/theory/106-measurements/a2_past_exit.py real-box-certificates-15`; ask.py takes the exit before those tests, and that order is with its builder).

**Rows added in round 14.** `layout_maxima` and `certified_results` state what a certificate must give beyond the support itself, beside rows `masses` (§6's ranking extrema) and `computed_unit` (25 B2). Where Θ is not enumerated, the proof cells must state a layout's maxima over Θ and a type's result set R_T.

**Rows added in round 13.** `boxes_tr4`, `boxes_tr5`, `support_not_narrowed`, `look_template` and `refused_not_built`: the hits of P §7.18 searched whole, and the trace review 4 and 5 entries' sentence on Book I's boxes (reviews 23 B1, 24 B1).

**Rows added in round 12.** `free_def`, `ranking_switch`, `computed_unit` and `anchor_support_read`, the search script's hits (below).

**Rows changed in round 12.** `box_slack` states the admit extent at the ratio stop and `param_bounds`' slack as predating the fix; `code_productions` states each stated bound's and the stop's pass condition; `float_bound`'s admit direction names that extent.

**Rows added in round 11.**
- `posed_instances` and `cells_cuts` are the two hits review 19 found unentered.
- `stated_bounds` and `box_fix` are hits the rerun found: the declaration of the bounds the box reads, and the box-fix decision's rule.
- `box_slack` is the box's admit direction, measured by `edges.py`.

**Rows changed in round 11.**
- `edge_fixed` is sourced to `edges.py` and states the reject direction only.
- `float_bound` names the box's own slacks (row `box_slack`) in its admit direction.

**Rows from earlier rounds, by what they serve.**
- *The question and its form:* `rule12`, `obligations`, `cells`, `correspondence`, `masses`, `global_checks`, `restriction`, `conditioning`, `no_new_law`, `finite_enumerate`, `keep_passing`, `support_format`, `computed`, `parameter_set_computed`, `proof_judgment`, `impossible`, `workflow_decision`, `workflow_procedure`, `real_ranges`, `estimate_only`, `domain_D`, `scope_first`, `stored_domain`, `target`, `book1_weights`, `detection`.
- *The certified path* (round 10 split row `code` by file): `code_productions`, `code_solve`, `code_trace`, `code_translate`, with `book1_box`, `families`, `interval_cost`, `decimal_precedent`, `platform_pin`.
- *The evidence over Θ* (round 9 put `tools/translate.py` in the landing; round 10 entered its hits): `freeness_over_theta`, `free_def`, `ranking_switch`, `evidence_decision`, `joint_feasibility`, `select_code`, `cite_counts`, `blind_law`, `frame`, `free_point`, `compiled_counts`, `ports_reading`.
- *The box and its margins:* `numeric_guard`, `same_place`, `exact_checked`, `margin`, `every_reading`, `margin_tr7` to `margin_tr13`, `half_bend`, `outward`, `sweep_input`, `sweep`, `box_to_translate`.
- *Decision units' anchors, which read a certified support:* `computed_unit`, `anchor_support_read`.
- *What a certificate states beyond the support* (round 14): `layout_maxima`, `certified_results`.
- *Grade 4's precedent:* `grade4_check`, `grade4_precedent`, `grade4_limit`, `grade4_rank`, `grade4_by_proof`.
- *The split decision:* `another_realization`, `feasibility_first`, `common_assignment`, `record_stage`, `record_refuses`, `refused_family`, `obstruction`.

**The search** (A2) is `docs/theory/106-measurements/search.py`. Its components are A1's landing, each as A1 names it: P §7.18, the whole section; `procedure/construct.py` and `procedure/check.py`, each whole; and Book I's `tools/record.py`, `families.json`, `productions.py`, `TRANSLATE.md`, `tools/translate.py` and `tools/bindings.py`. An entry names a component when it matches the pattern the script states (for a Book I file, its name in an entry that also says Book I). Its output at this round:
- 74 entries of `decisions.md` name a component: 37 are rows and 37 are disposed of, each with its reason in the script; none is left, none is both, and no disposition is one its own entry contradicts.
- By component: P §7.18, 44 entries (24 rows, 20 disposed); `construct.py`, 16 (10, 6); `check.py`, 26 (12, 14); `families.json`, 12 (7, 5); `productions.py`, 12 (8, 4); `TRANSLATE.md`, 12 (7, 5); `tools/translate.py`, 6 (6, 0); `tools/bindings.py`, 2 (2, 0); `tools/record.py`, 1 (1, 0).
- `docs/principles.md` names none of them.
- Most of §7.18's disposed hits are rules on templates, layouts and compiled items for a given instance, which read no parameter range; the script gives each its reason, and refuses that reason where the entry speaks of Θ (round 14). The trace review 5 entry, disposed of in round 12, is now row `boxes_tr5` (review 24 B1).
- The draft's terms are the earlier rounds' term searches, whose hits are the rows from earlier rounds.

**`proof_reach` (constraint): which obligations a written proof may discharge.** It is unchanged from round 8, which reviews 15 to 20 confirm. Its texts, whole where they bear:
- **CLAUDE.md rule 12.** "a value the procedure determines (a step's result, B, the atoms, the anchors, the selected template, a certificate's parameter set, an item's interface) is computed by the one function that implements its rule … and never typed by hand; only chosen inputs (sampled items, taught methods, reasons, sourced conventions, proofs) are written. … A check stays only as a reproduction of a construction, an independent oracle (a family's ✓), or judgment and proof that no function can decide". Under either reading, then, a proof may discharge an obligation but never types Θ or Θ′ (row `parameter_set_computed`; note 56 §1 lists "the parameter set a certificate covers" as derived).
- **Decision 2026-11-26 "The workflow is correct by construction".** "A check stays only as (a) a reproduction of a construction, (b) an independent oracle, or (c) judgment or proof no function decides".
- **Note 56 §3.** "Three kinds of check survive, each because construction is impossible for its property, not because it is easier." Its (c): "whether a cell's proof is valid: none of these is decidable by a function of the stored data … What can be constructed around them is constructed: the cell partition (P19), the replays that can refute a proof (grade 4 `prove.py`)." Its P20, "Each cell has a proof file", is **Kept** for grade 4.
- **Resolution 38 §6.** "A family certificate covers the declared parameter set Θ … For finite Θ enumerate it. For an infinite Θ, the following is a finite proof format. Each obligation must be checked in a decidable language or discharged by a checked mathematical proof."
- **P §7.18 rule 12** (`procedure/P.md`). "Enumerate a finite Θ; for an infinite Θ give finitely many cells covering Θ with a bidirectional replay correspondence per cell (§6 items 1–4). No total algorithm exists, so an incomplete search reports the uncovered cell or unproved implication as an outstanding obligation".
- **Grade 4's `TRANSLATE.md`, "By proof".** "A support too large to enumerate is certified by a written proof over finitely many cells … `prove.py` runs through the productions themselves … A replay can refute a proof but never supplies a value". The size is set just above it: "more than 2,000,000 choice paths per argument combination". `certify.py` implements it as LIMIT (row `grade4_limit`).
- **Decision 2026-11-26 "Grade 4 certificates: what the checks implement".** "`prove.py` checks the step types the proof names, per-cell constancy, bounds of at least 0.5, attained least values with a witness, and the proof's Θ′: §7.18 rule 12 and resolution §6 (a replay refutes, never sets, a value)".

Three readings fit the words.
- **§6 alone** admits any obligation, given a checked proof. Rows `computed`, `workflow_decision` and `impossible` keep a check only where no function decides. That excludes this reading under both senses of "decides" below, so it does not settle between them.
- **(P):** a proof discharges only what no function can decide at all. Rule 12's and §6's "For finite Θ enumerate it" sit on this side, and so does note 56 §3.
- **(F):** a proof discharges what lies beyond a stated feasibility bound on what a function is asked to run. Grade 4's "By proof" and note 56's P20 sit on this side. Grade 4's own LIMIT is weak support, though. `certify.py` calls it "a bound on the run, not on Θ", and its LARGER table enumerates six families past it, up to 300,000,000 choice paths (row `grade4_limit`). So whether P20's certificates are a case of (F) at all is part of the question.

The conflict lies inside adopted texts, including inside note 56 (§3 against P20). It is not text against code. Under (P), grade 4's 10 cell certificates prove by hand finite supports a function could enumerate. Under (F) they are lawful, but (F) needs a bound, and Book I states none.

**`float_bound` (constraint): restated with a scope, not a count.**
- **The certified path** is every computation a §6 obligation reads from θ:
  - the solver (row `code_solve`, `tools/solve.py`);
  - the trace (row `code_trace`, `tools/trace.py`: `pt` rounds given points to 9 places, `Trace.tool` rounds constructed points to 12);
  - the productions and the box (row `code_productions`, `productions.py`);
  - translate's evidence and places (row `code_translate`, `tools/translate.py`, with the count in `tools/bindings.py`: m and a, which rule 8 and note 91 rule 5 read).
- **What lies on it** is not listed here. Rounds 7 and 8 typed counts, and round 9 typed classes; each list was found to say more than its source computes. No file the setup reads pins the interpreter or the platform library, so no row sources an error bound for any computation on the path.
- **What is pending.** For every computation on that path: an error bound or an exact decision over a cell, on an interpreter and library the build fixes.
- **Where the inventory goes.** It is the first artefact of `float_bound`'s own construction, made there by a script and sourced to it (CLAUDE.md rule 12).

**The box errs both ways.** Review 16's check measured the box refusing declared θ at 4 of 168 declared parameter edges in 2 families, because a stated bound read the rounded figure with a fixed 1e-9 slack. The box now reads each bound on the stored figure widened by the error rounding puts into its measure, plus `FLOAT` (decision 2026-11-30 "Book I: the box reads a stated bound with the stored figure's rounding error").
- *Reject direction* (row `edge_fixed`, `edges.py` part 1): no edge has a draw the box refuses with `trace.pt`'s rounding and passes without it. At 125 of the 168 edges some draw is still left out, for other reasons, and each such draw is left out without the rounding too. This reaches only the declared parameter edges. The boundaries of stated bounds inside the parameter box (a length, an angle, the turn round a point) are covered by the fix by construction, but nothing measured them.
- *Admit direction* (row `box_slack`, `edges.py` parts 2 and 3): `param_bounds` holds for the parameter 5e-10 outside its range at all 168 edges, a slack of 1e-9 that predates the fix. A stated bound and the ratio stop pass a stored measure down to the bound less `FLOAT` and its error term (row `code_productions`), so an exact figure up to `FLOAT` plus twice that term outside can pass. At the ratio stop, a stored triangle passes while an exact triangle rounding to it is 6.5e-9 under 1/5. Before the fix a fixed 1e-9 on the rounded figure admitted the same way, less far. `FLOAT` "is not itself a derived bound" (the decision's residual).
- So the fix closed the reject direction at the edges and widened the admit direction. The admit direction goes to the split decision and to `float_bound`, with the margin readings.
- That decision names its home as the translate stage's certification, the stage the trace review 14 decision hands box findings to.
- Its rule is §7.18 rule 12 with §6's P(θ) read at θ.
- `numeric_guard` is only its nearest precedent.
- Its residual (the margin and incidence tests) is part of `float_bound`.

**What runs, and the sweep** (carried from §10.2, review 18 E1).
- Row `record_stage` is the decision that put O0 in place. Every support is "recorded as outstanding … until its cell proofs over the real ranges exist". Its "cell proofs" names a form, which bears on `proof_reach`. Whichever form lands amends that sentence.
- Row `sweep_input` makes the sweep "the input to the translate stage's certification of the parameter ranges". It is evidence, not a certificate.
- Row `sweep` counts no draw the box leaves out, so it cannot show that Θ's edges are covered. Row `edge_fixed` measures those edges directly.

### 14.3 Program index: what settles each, in order

§14.3 is the index of the decisions this note opens (CLAUDE.md rule 2). Each item reports back here.

1. **`proof_reach`.** It goes by "How to settle" step 2, recorded by a `procedure/decide.py add` entry. The entry amends:
   - CLAUDE.md rule 12;
   - the decision "Grade 4 certificates: what the checks implement";
   - grade 4's `TRANSLATE.md` "By proof";
   - note 56 §3 and P20;
   - §7.18 rule 12 and resolution 38 §6.

   It is a workflow change under CLAUDE.md rule 14, and it bears on §7.18 rule 14.
   - **Book I's bound.** If (F) is adopted, Book I's bound needs its own source. Grade 4's LIMIT is not a precedent. Its route is a measurement: the cost per cell of each form over the path in rows `code_*`, and the time the build may spend on the translate stage, which no decision states.
2. **`float_bound`.** It gets its own construction from A1. Its first artefact is the script-made inventory of the path. It lands in `productions.py`, `tools/solve.py`, `tools/trace.py`, `tools/translate.py` and `tools/bindings.py`, together with every consumer of `same_place`. It may stop at A4 without an ask, and it bears on every option except O0. Its candidate sources are a pinned interpreter and library with stated bounds, or a correctly rounded library (row `decimal_precedent`).
3. **The split decision.** Its subjects are code faults in both directions (the box's slacks and margins among them) against P(θ) failing, the order of re-selection and restriction, "mandatory" (by step 3), and a family no candidate covers (§14.1). It is taken before component 1 lands.
4. **This note** resumes at A1 once items 1 and 2 are settled, under method (a): round 15 is (b), and note 103 R2 alternates. Its landing waits on item 3.

**O0's standing (note 111 "What runs").** O0 is what runs. It fails no constraint row: each kept family's support is outstanding, and check.py names it. Its standing against the other options is not derived while A2 is open. Whether O1, O1′ or O13 certifies any family turns on `float_bound` for all three. For O1 it also turns on a cost that row `interval_cost` measured on part of the path only.

**Meanwhile** O0 runs, and no kernel file changes on this note. The box fix of row `edge_fixed` is its own decision and does not depend on this one; its admit direction (row `box_slack`) is item 3's and item 2's.
