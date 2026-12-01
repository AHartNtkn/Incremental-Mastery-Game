# Build log: judgment calls

Each entry records what came up while writing `traces.py` and running
`build.py`, then the general procedure question it raises. The questions are
stated without Euclid and need no learner data; they are collected,
subject-free, in [theory note 24](../../docs/theory/archive/24-open-problem-procedure-inputs.md).

## 1. The format choice decides whether there is a DAG at all

`report.md` shows the three format families side by side on the same traces.
With whole problems only, 22 atoms and 28 requirement edges, but 4 of the
atom merges (for instance a construction tool merged with the decision to use
it) only reflect that batch 1 has few problems. With prefix supply, 27 atoms
and 26 edges, oriented from later steps to earlier ones. With free supply,
which the declarations admit, 27 atoms and **no edges**.

So under the declared formats, the requirement order is empty and every edge
of the shipped DAG has to come from §7.9 item 2: anchor contexts and a gate
prior. Item 2 says how to choose given a prior, not where the prior comes
from. Writing one, I found myself reaching for "you need to know what SAS
says before you choose between SAS and SSS", which is a gate claim about
learning, not a requirement. Nothing in the procedure checks it.
→ note 24, Q1 (pre-data gate prior), Q2 (the flat-DAG optimum).

## 2. A decision step has no natural "conclusion"

The typing key needs a typed conclusion. Infer and execute steps have one
(seg_eq, circle). A choose step outputs a selection among rules, and a
recognize step outputs a located configuration. I wrote `ang_eq|seg_eq` and
`tri_pair`, which are ad hoc: a different writer would get different keys.
→ note 24, Q3.

## 3. The schema field is free text

Keys differ on the rule/schema field ("SAS: remaining angles equal" against
"SSS: corresponding angles equal"). That is right, but equality of keys now
depends on how the schema is worded, which brings naming back in. Two
wordings of one rule would give two types; one wording for two rules would
merge them. → note 24, Q3.

## 4. Which route a stage teaches, and when tools unlock

`copy-segment-to-point` has a route that uses the equilateral-triangle tool
and one that does the construction inline. §7.9 item 6 says to plan on the
state graph with each tool's unlock rule, but who sets the unlock rule? An
early unlock makes later traces short and removes inline practice; a late
one makes them long. Nothing prices this choice. → note 24, Q4.

## 5. "New riders" has no distribution yet

D now includes riders nobody has written. Batch 1 has three hand-picked
riders, which is not a sample from anything. §7.9 item 7 says a finite
skill set covers new problems only with a generator whose signature space
is provably finite. No rider generator for this subject exists. Writing one
means choosing which configurations and goals are in scope, and that choice
is D. → note 24, Q5.

## 6. Search steps need a search model before any data

The second route for `isosceles-base-angles` starts with a proof idea
("extend the equal sides and build congruent pairs") chosen because no
congruent pair is visible. That is a search heuristic. §7.9 item 7 gives the
response law with a search-success term K_b, but K_b depends on a learner
search policy that is not specified, so the pass ceiling and budget for
rider items can't be computed. → note 24, Q6.

## 7. Recognition in a crowded figure

`sas-in-clutter` and `perp-bisector-equidistant` use the same recognize type
as an uncluttered figure would. Item 10 says asymmetric transfer needs a
practice/probe split, but before data the question is simpler: one type, or
one per clutter level? → note 24, Q7.

## 8. Repeated uses are invisible to the script

`build.py` counts each type once per route (sets), but item 8 needs the
number of uses for the pass ceiling. The extension route uses SAS three
times. Fixed in the next batch: rows will carry counts.

## Status of items 1–8 after note 26 (§7.10)

- Items 2 and 3 (keys): resolved. `traces.py` v2 publishes a registry of
  productions with stable ids and typed templates; keys are computed from
  templates, never captions, and `build.py` asserts no two productions share
  a key.
- Item 1 (gate prior): §7.10 items 1–2 apply; see items 9–10 below for what
  applying them exposed.
- Item 4 (unlocks): §7.10 item 4 gives the rule; its inputs are circular
  (item 12).
- Item 5 (rider distribution): §7.10 item 5 gives the constructor-grammar
  method; declaring configuration types is the next batch.
- Item 6 (search): §7.10 item 6's breadth-first default; to be applied when
  rider items get budgets.
- Item 7 (distraction): §7.10 item 7; `sas-in-clutter` now carries a
  `distraction` field.
- Item 8 (repeated uses): fixed; `report.md` lists repeats per route.

## 9. The candidate gate set is not given, and its natural version has cycles

§7.10 item 1 decides each candidate gate by comparing two costs, but says
nothing about which pairs are candidates. The trace-derived candidate, "a
produces a type that b consumes", gives 57 candidates on 27 step types, and
21 pairs lie on cycles: equality reasoning both produces and consumes
segment and angle equalities. Dropping every cycle edge leaves 28 edges and
a frontier width of 19 of 27. Which edge of a cycle to drop is a new choice
with no rule. → procedure question G1 below.

## 10. With a wide frontier, a spurious edge costs almost nothing

The isolated-edge rule includes an edge iff d ≤ f. In this game d is the
delay a false edge causes. With 19 or more of 27 skills open at once, a
spurious edge rarely delays anything the player wants, so d ≈ 0 and the
rule includes every candidate, leaving the DAG decided entirely by the
candidate set and the cycle-breaking choice. But d itself depends on the
design (it is small only because the design is wide). → G2.

## 11. A choice can select a rule or one of its conclusions

`ch.sas` selects "SAS", whose registry entries are two productions (third
side, remaining angles). §7.10 item 3 says a choice's output is one selected
production. Selecting the theorem and selecting the conclusion are two
decisions or one; the signature doesn't say. I recorded the family
(`inf.sas_*`) as a stopgap. → G3.

## 12. Plans are not productions

The four "grounds unrecorded" choices (proof ideas) select plans: a fixed
sequence of other productions. The registry has no way to type a plan as
an output, so their keys use placeholder ids (`plan.*`). → G3.

## 13. Unlock timing and the curriculum depend on each other

§7.10 item 4 needs, for each opportunity t, the inline uses displaced and
the practice lost. Those depend on the schedule, which depends on the DAG,
which depends on which tools are unlocked when (tools change traces, so
candidate gates and widths). → G4.

## General procedure questions from items 9–13 (posed in theory note 27)

Stated without subject content.

- **G1.** Give a rule for the candidate gate set from traces (for example
  data flow between productions), and for breaking its cycles, with the
  loss of the rule against the best acyclic choice.
- **G2.** When the false-edge cost d depends on the design's own frontier
  width, give the fixed point or joint optimization that replaces the
  isolated-edge rule, and say whether "include every acyclic candidate" is
  ever optimal.
- **G3.** Extend the signature to (a) choices that select a rule and then
  one of its conclusions, and (b) plans, sequences of productions selected
  as one decision, so their keys are canonical.
- **G4.** Give a joint procedure for unlock dates and the DAG when each
  depends on the other, and whether alternating the two optimizations
  converges.

## Batch 2 and the rider generator

Batch 2 adds parallels, angle sums and areas: 19 problems, 40 step types in
all. The data-flow candidate gates grow to 128, with 51 pairs on cycles;
the acyclic remainder has frontier width 28 of 40. `generator.py` is the
§7.10 item 5 rider grammar: 16 constructors over 9 (configuration, goal)
sorts, 5 of them recursive, emitting 22 step types. The coverage bound at
ε = 0.02, δ = 0.01 is 381 draws, and the seeded sample of 381 sees every
type.

## 14. A derivation tree is not yet a figure

The generator's riders are typed derivation trees (the abstract target the
rule allows). A real rider is a figure, and the figure for a composed tree
can admit a shorter route the tree didn't intend (for example a pair whose
third side turns out to be visibly marked, so SSS applies at once). Then
the trace is wrong for that item. Instantiating a tree as a figure needs a
check that the intended route is the one the item forces, under the
§7.10 item 6 search default and a budget. → G5.

## 15. The constructor list is now the target, and I wrote it by hand

Rule 5 makes the generator's constructors the definition of "new riders".
I chose 16 by judgment: which configurations, which goals, which
compositions. That is now the single most consequential choice in the
build, and nothing checks it. A systematic alternative: derive the
composition constructors from the registry's data flow (a child sort
whose goal is an input type of the parent's finishing production), so the
grammar follows from the productions instead of from me. → G6.

## 16. Legality has to live in the grammar too

Proving "parallelograms on the same base are equal" must not cite that
result. `traces.py` now has a per-problem `forbid` list. The generator has
no such check, so a generated area rider could in principle use the result
it proves; with the current constructors it doesn't, by luck of how I wrote
them. → G7.

## More general procedure questions (posed in theory note 27)

- **G5.** For an abstract derivation target, give a procedure that
  instantiates each tree as a concrete item whose forced route (under the
  default search and a budget) is exactly the tree's trace, or reports that
  none exists.
- **G6.** Give a rule that derives a generator's constructors from the
  production registry (for example from data flow between productions), and
  compare its decision vocabulary and coverage with a hand-written grammar.
- **G7.** State the legality constraint (a proof of a result may not use it,
  or anything whose justification needs it) as a property of the grammar,
  and give the check.

## Batch 3, the construction checker, and riders as figures

Batch 3 adds inequalities and proof by contradiction: 24 problems, 51 step
types, 147 candidate gates (53 cycle pairs), frontier width 35 of 51.
`constructions.py` replays construction programs with the exact branch
semantics of §7.9 item 9 on 6,905 fresh givens each (failure rate below
0.001 at 99.9% confidence when none fail). `figures.py` realizes the
congruence leaves of the rider grammar as figures and checks route forcing
with the §7.10 item 6 breadth-first default.

## 17. Contradiction steps multiply by sort

Writing the indirect proof that equal base angles give equal sides, the
contradiction is "a part equals the whole" in areas. Elsewhere it is in
lengths or angles. Under the typed keys of §7.10 item 3 these are separate
step types (their inputs differ), so "derive a contradiction" becomes one
skill per predicate sort, and so do "assume the negation" and "discharge"
if their goal types are kept. Whether the scope steps should key on the
goal's sort is not specified. → G8.

## 18. A construction item does not fix its trace

The checker accepts any valid program. It certified a bisection that takes
both intersection points from the same side (two pairs of equal-radius
circles), which looks wrong and is correct, and rejected a bisection with
unequal radii on all 6,905 replays. So a construction item's trace depends
on the method the learner picks, and the procedure needs either a
method-forcing budget (§7.9 item 4) or the disjunctive gate rules of note
20 R3 for every construction item. Nothing says which by default. → G9.

## 19. Ties between routes are common and sometimes unavoidable

The four minimal congruence leaves force their intended rule. One extra
mark (a third side marked in an SAS rider) creates a tie with SSS. Worse, a
triangle read against itself in another vertex order always has its common
side for free, so the self-congruence rider for isosceles base angles has
SAS and SSS routes of equal length on every figure: no marking forces
SAS. The item can test "some congruence applies", never "SAS applies".
→ G8.

## 20. Composite riders are not realized yet

`figures.py` covers single congruences. A composite rider shares elements
between its sub-figures, and shared elements can open shortcuts the tree
didn't intend. The same route-forcing check applies, but on a joint figure,
which needs a figure grammar alongside the derivation grammar.

## More general procedure questions (posed in theory note 27)

- **G8.** When a generated item's shortest routes tie between two rules,
  give the rule for what the item may gate: drop it, treat it as a
  disjunctive gate, or add a budget that separates them. Also say whether
  scope and contradiction steps key on the sort of the goal.
- **G9.** For items whose checker accepts any valid answer (constructions,
  proofs), give the default for which method's trace defines the item's
  atoms before any learner data: the shortest, all of them, or a forced one.

## After note 28 (§7.11)

`derived_grammar.py` derives the rider grammar from the registry (§7.11
item 6) and checks legality with a declared justification graph (item 7).
`figures.py` now reports what each tied item certifies (item 8). Scope steps
were already generic across sorts, as item 8 requires.

## 21. The best DAG is exponential to compute at this size

Item 1's exact methods enumerate DAGs or run a recursion over subsets of
atoms: 2^51 states for 51 step types, and Book I will have hundreds. No
tractable version with a guarantee exists yet. → theory note 29, H1.

## 22. Without a delay model, the rule publishes a total order

With no gate data the worst-case weight is w = f − d for every ordered
pair. Since a false edge in a wide design costs almost nothing, every pair
has w > 0, and the best DAG takes every forward pair of some order: a total
order, one skill open at a time. Item 2 fixes this only once d_e(x, w) is
computed from a play law in the design being priced, and the procedure has
no default play law. → H2.

## 23. The derived grammar emits a decision only where the registry attaches one

Derived from the registry, the grammar emits 42 step types to the hand
grammar's 22. The hand grammar's only extras are the two plan choices
(plans are not yet registered as composites, item 3). But 24 of the 32
derived constructors emit no decision at all, because the registry attaches
choices and recognitions to only 8 productions. In a real rider, using
"equals from equals" needs a decision to decompose. Whether a step needs a
decision depends on what else could apply at that point. → H3.

## 24. Legality needs result identities, and generated items need an obligation

The first legality run flagged a violation that was mine: I had treated
the production "substitute equal angles into a sum" as the result "angles of
a triangle sum to two right angles". Note 28 says to cite result identities,
not productions; with a separate result map the hand grammar is legal. But
for a generated item, which result is it proving? A sort like
(triangle, angle sum) is coarser than any one result's statement. → H4.

## 25. A plan's key changes when a tool unlocks

Plans are now registered composites (`PLANS` in `traces.py`), and the
build checks every route against its plan's definition. One route fails:
the inline route of copy-segment-to-point carries out the same proof idea
as the tool route, but with the equilateral-triangle tool expanded into its
circles and joins. Under §7.11 item 3 a different body is a different plan
definition, so the same proof idea gets two keys depending on whether the
tool is unlocked. But §7.11 item 4 (from note 28 G4) needs atom identities
that are stable across the palettes a player can reach. The two rules
conflict for any plan that uses a derived move. Typed ports and wiring are
also not yet declared for the plans; each key is its ordered reference
list. → theory note 29, H5.

## 26. The composite rider cannot be forced on any figure

`figure_engine.py` runs breadth-first forward chaining (SAS, SSS, ASA,
equal supplements, transitivity; one rule per step) on concrete figures.
The composite rider: SAS on ABE, ADE gives BE = DE; SSS on BEC, DEC then
gives angle BEC = DEC. The marks AB = AD and angle BAE = DAE make B and D
mirror images in line AE, and BC = DC then puts C on that line. So every
valid figure has A, E, C collinear, and only C's place on the line varies:

- E between A and C: an equal-supplements route ties SSS at 2 steps;
- C between A and E, or beyond A: the goal angle is the child's own angle,
  so SAS alone finishes in 1 step.

No figure makes SAS-then-SSS the unique shortest route. The gadget
construction of §7.11 item 5 needs givens that can be set independently;
in geometry they cannot. → theory note 30, J1.

## 27. Whether a visible straight line counts as a given decides the tie

Drawn identically, the E-between case forces the intended route when AE
and EC are treated as two segments, and ties it when the straight angle at
E is a readable fact. The base declaration says the player reads marked
equalities; it says nothing about unmarked relations the display shows
(straightness, betweenness). → theory note 30, J2.

The engine also pairs a triangle with itself under a non-identity
matching: the isosceles base-angle leaf finishes in 1 step with SAS and
SSS tied, as `figures.py` found symbolically.

## 28. The two-distance test: no reading declaration and no palette mask forces the composite

`figure_engine.py` now runs the §7.12 item 6 test: one charged move per
rule application, with a monitor for "the parent SSS consumed the child
SAS's BE = DE". Results per cell:

- E between A and C, with points on a drawn line readable (the drag
  interface's base): d₊ = d₋ = 2. The cheapest bypass is SAS on ABC/ADC
  then SAS on BCE/DCE. Masking the supplements rule and ASA does not help,
  because the bypass uses only SAS, which the child step needs too.
- The same figure with A-E and E-C read as separate segments: d₊ = 2,
  d₋ = ∞, so it is forced. But §7.12 item 8 makes readings global, so
  this is not available for one item; it would need a different format
  for the whole DAG.
- C anywhere else on the line: d₊ = ∞, d₋ = 1.

The earlier round-based table counted saturation rounds, which §7.12 item
6 forbids as a move count. Under the base declaration the combination atom
"use a congruence result as an input to another congruence" has no forcing
item here. The remaining remedies (§7.12 item 7) are merging it, keeping
the tied item with a disjunctive certificate, or dropping it, and pricing
them needs a repair price for the same downstream target.

## 29. Expanding tool bodies removes the plan mismatch

With `tool.equilateral` registered as transparent (its body spliced in at
each call), the copy-segment-to-point tool route and inline route have the
same expanded plan body, and the build reports no mismatches. The inline
route still has an extra decision (where to put the circles' centres); that
is part of the decision record, not the plan's identity, as §7.12 item 5
says.

## 30. Under the default prior, the DAG is a chain in arbitrary order

`choose_dag.py` applies §7.12 item 2. Anchors are single-decision probes;
a probe at a later position supplies the earlier steps, so it needs one
reading atom per supplied type. 21 of 51 step types have a base-only
anchor; the cheapest anchors force 101 ordered pairs among 87 atoms. With
equal six-minute blocks and λ = 1, the closed-form thresholds are: flat
only if f ≤ 0.07 minutes, total order once f ≥ 3. The prefix design
matches the total order to within one pair for f ≥ 0.5. Every linear
extension of the 101 forced pairs ties, so the published order is just the
tie rule. The subject only enters through the anchors. Since the DAG must be fixed
from content alone and never from data (decision 2026-11-25), this is a
gap in the procedure, not a placeholder awaiting data. → theory note 33,
K1–K3.

## 31. Decisions read from the menu

At the type level, 24 of 32 productions share their output sort with
another, so a blank-proof picker can offer a choice there (binding checks
can only shrink that). 18 of the 24 productions that had no attached
decision now get one. Six never emit a choice. One annotation is wrong in
kind: the circle step's attached choice is a choice of centre and radius
(a binding), which §7.12 item 3 counts as recognition, not a menu choice.

## 32. The arbitrary chain came from my format declaration

The chain result (item 30) came from declaring partly worked problems and
single-decision probes as gate formats. Decision 2026-11-24 says supplied
work appears only in lessons' worked examples, never in gate or target
problems. With gates as whole problems, the edges are containment in
execution, read off each problem's call tree (note 15 §7.13).
`containment.py` gives 24 nodes, 31 containment edges (24 covering),
longest chain 4, width 13, 11 sources. Some edges come from merging: a
step with no problem of its own joins the smallest problem that executes
it, so a later problem using that step depends on the whole host. Two
alternative routes for the isosceles base angles leave it with only one
incoming edge. → theory note 33, L1–L3.

## 33. Containment under §7.14: dedicated gates, validated calls, one unavailable lesson

`containment.py` now applies notes 34–35. It generates a dedicated gate
for each execute or infer production: the production's inputs are given,
and its output is the goal. Choice, recognition and scope steps stay local
work, because the drag interface has no standalone whole task for them (a
declaration). An occurrence counts as a call only if it fulfils the called
node's whole contract. Result: 46 nodes (24 authored + 22 generated), 45
covering edges, longest chain 4, width 30. 17 edges from the earlier host
merge are not certified by the call test and are gone
(`containment_hostmerge.py` keeps the old build for comparison).

The lesson availability test (§7.14 item 4) flags one node:
which-congruence. Its two routes call SAS or SSS but share nothing, so
containment gives it no prerequisites, yet neither route is doable at the
empty set. This is the case Anthony's familiarity question found by hand,
and the procedure now catches it. Under the DAG contract (no OR edges), the
fixes are a different realization (for example a gate with one item of
each kind, so every success calls both), or not shipping this gate. The
same test is the general rule: a gate whose alternative routes share
nothing cannot open before some route is doable.

Recognition and choice steps (`rec.sas` 6 occurrences, `ch.sas` 6,
`rec.alt` 5) are the largest local work. Whether the interface can pose
"find the triangles that match SAS" as a scored whole task decides
whether they become nodes with edges; it is a declaration, not settled.

## 34. Only containment edges: the congruence-test choice, recognition gates, a masked gate

Decision 2026-11-25: only containment edges exist. An apparent familiarity
edge means a graded step is missing from the trace.

- **Choosing the congruence test.** Choosing SAS correctly among
  {SAS, SSS} grades both applicability checks, SAS positive and SSS
  negative, so both are now on each route, and the gate's scored claim is
  the choice. Applying the chosen test is a separate skill.
- **Recognition steps are nodes.** Menus include wrong options, so
  recognising whether a rule's data are present is graded and gets a
  dedicated gate. Only choice and scope steps remain local work.
- **Isosceles base angles.** With recognition gates, the self-congruence
  and extension routes share only SAS, and lesson availability failed:
  neither route was doable when the gate opened. The gate now masks the
  cut-off tool (an item-local palette mask, §7.12 item 7), which leaves
  the self-congruence route. The extension route stays as practice.

Result: 52 nodes, 63 covering edges, longest chain 4, width 34, and every
lesson passes availability. 22 edges from the old host merge are not
certified.

## 35. Independent review: decisions

A fresh reviewer checked the DAG at 578fd18 against the standards
(`/mnt/project-files/reviews/euclid-dag-independent-review.md`). Decisions:

| # | Recommendation | Decision |
|---|---|---|
| P1 | Lessons bundle new units; standards allow it | Adopted. §7.15 item 1 replaces the "teaching home"; the build counts new units per node. New `indirect-proof` gate (scope steps and contradiction, with a mastered inference inside); `equal-angles-equal-sides` now introduces nothing new beyond the combination. |
| P2 | Choice steps can have gates | Adopted, role-neutral (§7.15 item 3). `which-congruence` became `choose-sas-test`, `choose-sss-test` and `choose-asa-test`, each the dedicated gate of its choice, so the congruence choice now has edges into every rider that makes it. |
| P3 | Items vs routes | Adopted in the standard and the build (union over items of the per-item intersection). Not used for the test choice: one gate with SAS and SSS items would introduce two units, so it is split instead. |
| P4 | Inline equilateral not counted as a call | Adopted: calls matched by contract (§7.15 item 4). |
| P5 | Cut-off mapped to the wrong node | Adopted: `cut-off-from-greater` (calls copy-segment-to-point), with `tool.copy` and the cut-off body registered. |
| P6 | Parallel tool undefined | Adopted: `copy-angle` and `parallel-through-point` as constructions. |
| P7 | Generated gates unrealized | Adopted as reporting: generated gates and their edges are marked provisional (42 of 68 covering edges). Realizing them is the next work item. |
| P8 | Recognition inconsistent, menus undeclared | Adapted: declared menu for the congruence choice, negative judgments as separate Boolean keys (`jdg.*`) emitted at every site offering it. Premise-location recognition for every inference waits on P7, because which recognition a gate grades depends on its realized figure. |
| P9 | Intersection marking missing | Adopted as a base declaration: marking a crossing is a player gesture of the drag interface, performed by the player and not taught. |
| P10 | Postulate operations as nodes | Adopted: joining, circles and extending are base (performed, not taught). |
| P11 | Width 30+ with no cap or grouping | Deferred until the generated gates are realized, since realization will change the width. |
| P12 | Smaller items | Adopted: move cap for the masked isosceles gate recorded and checked (d₊ = 5 ≤ b = 5 < d₋ = 20); `inf.contra` now decided by the gate test (generated, provisional); README count fixed. |

Result: 53 nodes (30 authored, 23 generated), 68 covering edges, longest
chain 6, width 30. Every node passes lesson availability and the one-new-
unit check. Nine authored riders teach only a combination of earlier
skills; their gates' claims are that combination.

## 36. First realized gates from the interfaces thread

The interfaces thread enumerated the real drag interface for three gates
(`derived/routes.json`); `containment.py` now replaces hand routes with
realized ones where enumeration finished. Changes: the mark-a-crossing
move is base; a plan choice the interface never poses is dropped from the
traces (§7.15 item 8); executions, inferences and recognitions are no
longer merged by co-occurrence (§7.15 item 9). Result: 56 nodes, 71
covering edges, longest chain 6, width 32; 3 gates realized, 24 generated
gates still provisional (43 covering edges). One authored gate could not
be enumerated within 400k states; its routes stay hand-written and its
edges provisional.

## 37. Engine menu events, and no plan choices

The engine now emits a choice and negative judgments from the actual menu
at each commit. The build keys each choice by the selected rule and the
menu class, and each negative judgment as a Boolean recognition, each with
a generated gate (provisional until realized). The interface poses no plan
choice anywhere, so plan choices are dropped from all traces (§7.15 item
8); 20 authored nodes now teach only the combination of their calls.
Result: 58 nodes, 75 covering edges, longest chain 5, width 34; 3 gates
realized, 26 generated gates provisional (45 covering edges).

Menu events can depend on the order a player makes independent moves.
Each order is a separate route, so an event that appears on only some
orders is not an edge (containment intersects over routes), and the
one-new-unit check uses a witness route.

## 38. Interfaces round 3: tool statement move, order-dependent menus, the lost edge

- The tool's statement move now belongs to the tool's node, so it counts
  as a call of that node, not as new work.
- A menu choice that appears on only some orders of the same moves is not
  certified, and does not fail the gate (note 15 §7.15 item 11). The shelf
  rule stays as it is.
- One edge into the length-copying gate had dropped out. Its by-hand
  route performed another node's whole contract, but contract matching on
  the hand trace stopped working once the realized routes carried decision
  events. The hand trace now writes that stretch as an explicit inline
  call, since hand traces carry no wiring; the edge is back. Once the
  interface certifies that gate's routes, they replace the hand trace.
- DAG: 58 nodes, 73 covering edges, longest chain 6, width 34; 3 gates
  realized, 26 provisional (45 covering edges).

## 39. A pick does not grade the rejected options

The interfaces reviewer pointed out that a player who knows when the right
rule applies can reject the others by complement. So a pick from a menu
grades the choice (keyed with its menu class), not a negative judgment of
each other option. This reverses the earlier rule (§7.15 item 5, revised).
The negative-judgment units added to the test-choice gates are gone; the
realized explicit-judgment gate stays in the derived routes but is no DAG
node, because no gate's route calls it. With 8 more gates realized by the
interface: 54 nodes, 66 covering edges, longest chain 7, width 29; 10
gates realized, 15 of 24 generated gates still provisional (29 covering
edges). Every node passes lesson availability and one-new-unit.

## 40. Pre-keyed choices; foils are not prerequisites

The engine now emits each pick already keyed with its menu class; the
build accepts that token as is (it was double-wrapping it, which cut the
choice gate off from its caller). Menu options shown only as foils are not
prerequisites of a choice gate (§7.15 item 10), because a pick grades
recognising the selected option, not knowing the others. DAG: 54 nodes, 66
covering edges, longest chain 7, width 29; 13 gates realized, 12 of 24
generated gates still provisional (18 covering edges).

## 41. Choice nodes per pick; leftover judgment gates

Engine choice tokens carry their whole menu, so a key that includes the
menu would multiply nodes every time a card is added. The key is now the
pick alone, and the menu is a distraction field. The gate is built at the
union of its callers' menus, under a declared monotonicity: more options
only add foils (§7.15 item 13). The three explicit-judgment gates realized
for the test choices predate the revised item 5. Nothing calls them, so
they are not nodes. DAG: 54 nodes, 66 covering edges, longest chain 7,
width 29; 18 gates realized, 7 of 24 generated gates still provisional
(9 covering edges).

## 42. Every generated gate realized

Batch 5 from the interfaces thread realizes the last seven generated
gates. All 24 generated single-step gates now have realized, exhaustively
enumerated items. 29 of 30 authored gates still run on hand-written routes,
so the edges into them are not yet certified by the interface. DAG
unchanged in shape: 54 nodes, 66 covering edges, longest chain 7, width 29.
Every node passes lesson availability and one-new-unit.

## 43. Authored batch A realized

Rebuilt on authored batch A (interfaces thread, 2ca28ad). Six authored
problems are now realized by exhaustive enumeration, and one new choice gate
was realized, at the full menu its only caller presents. No id or menu
handling changes were needed. DAG: 55 nodes (30 authored + 25 generated),
67 covering edges, longest chain 7, width 29. Authored gates on hand routes:
23 of 30, with 61 of 67 covering edges ending at one. Every node passes
lesson availability and one-new-unit; no choice gate is short-menu.

## 44. Authored batch B realized; choices keyed by selected rule

Rebuilt on batch B (4b3485c). Seven more authored problems are realized. The
three problems written as dedicated gates for congruence choices now also
grade a recognition and an inference on their realized routes, so they are
no longer single-unit. Each choice now gets a generated single-choice gate
instead, and the three problems are kept as practice, not nodes (note 15
§7.15 item 13, extended). Hand-route choices are keyed by the rule they
select, so they share a node with the engine's choice tokens. That gives
five generated choice gates awaiting realization at the four-card menu. One
of them selects a rule that is not on that menu, so its menu has to come
from its callers when they are realized. DAG: 57 nodes (27 authored + 30
generated), 67 covering edges, longest chain 7, width 32. Provisional: 5 of
30 generated gates, 7 covering edges starting at one. Authored gates on
hand routes: 16 of 27. Every node passes lesson availability and
one-new-unit; no choice gate is short-menu.

## 45. Choice gates grade the recognition and inference too

Revised item 44 after the interfaces thread's report. On a full shelf every
foil card needs a binding, and those bindings give the picked rule several
bindings, so a choice gate always grades a recognition. Because the commit
is the inference, it always grades the inference too. A choice's minimal
gate is therefore pick, recognition and inference, all of which except the
pick are realized predecessors. The three choice-test problems have exactly
that shape, so they are again the nodes for their choices, and nothing is
retired to practice. A choice whose only authored hosts are larger problems
gets a generated gate (note 15 §7.15 item 13). DAG: 57 nodes (30 authored +
27 generated), 66 covering edges, longest chain 7, width 29. Provisional:
2 generated choice gates, 3 covering edges. Authored gates on hand routes:
16 of 30. Every node passes lesson availability and one-new-unit.

## 46. Authored batch C realized

Rebuilt on batch C (4fc036a). Five more gates are realized, including the
last congruence choice test, which I registered as an authored problem, and
a new generated choice gate. Declared figure shapes remove the recognition
from three generated inference gates; the cluttered problems still grade
it. DAG: 58 nodes (31 authored + 27 generated), 70 covering edges, longest
chain 7, width 29. Provisional: 1 generated choice gate, 2 covering edges.
Authored gates on hand routes: 13 of 31. Every node passes lesson
availability and one-new-unit; no choice gate is short-menu.

## 47. Picks need a rival

The interfaces thread's batch C review fixes (9fc55b1) emit a choice event
only when another bindable card on the menu concludes the same kind of
statement. Folded into note 15 §7.15 item 13 with the narrowed palette
exemption. routes.json was not regenerated with this commit, so the DAG is
unchanged until the batch D gate run. Then one realized choice gate drops
out as a node, and the next rebuild needs `inf.common` registered in
traces.py.

## 48. Authored batch D realized

Rebuilt on batch D (d726501, 31b994c). Compact tool citations count as calls
to the tool's provider, which the builder already did through PROVIDES. The
new common-side inference has a realized generated gate. One realized
choice gate lost its only rival and dropped out as a node. One realized
inference gate is now called by no gate, because its only caller is a
single-unit authored problem that is that unit's gate. I added the
common-side step to one hand route that is not yet exhausted, a trace
deficiency the realized partial run exposed. DAG: 56 nodes (31 authored +
25 generated), 68 covering edges, longest chain 7, width 29. Provisional:
1 generated choice gate, 2 covering edges. Authored gates on hand routes:
11 of 31. Every node passes lesson availability and one-new-unit.

## 49. Blocked until rebuilt under procedure P

The audit of 2026-11-25 (`docs/audit-research-vs-workflow.md`) found this
build in the state the deleted 4th-grade build was in: `traces.py` routes
are unit-id lists, not the stored worked solutions §7.16 requires, and the
units were declared, not produced by procedure P. The DAG builders now call
`procedure/guard.py` and refuse to run, and the interface gates fail gate P
and G10, until `content/euclid-book1/procedure/` (domain, bank of
step-checked worked solutions, split, anchors) passes `procedure/check.py`.
The existing files stay as the record of the trial; nothing new is built on
them.
