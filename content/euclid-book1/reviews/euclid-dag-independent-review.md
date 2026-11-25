# Independent review of the Euclid Book I trial DAG

> Copied into the repo on 2026-11-25 from the project folder (`reviews/`). Subject content: kept beside the Book I content, not in `docs/` (decision 2026-11-25). Decisions on each finding are in `../LOG.md` item 35; P11 (width cap and topic grouping) is still deferred.

Reviewer: fresh thread, read-only. Repo state reviewed: `main` at 578fd18.
Sources read: `docs/decisions.md`, note 15 §7.9–7.14, brainstorm 07, `content/euclid-book1/{traces.py, containment.py, containment_report.md, README.md, LOG.md}`. `containment.py` re-run: output matches the committed report.

Standards applied: containment edges only (§7.13, decision 2026-11-25); recognition is its own graded skill; no skill step automated by the interface (decision 2026-11-24, brainstorm 07 §1); DAG fixed from content; Euclid's order/citations never evidence; and (Anthony, 2026-11-25) **a lesson must not bundle several skills into one sitting**.

Recommendations are in priority order. "Edge" means a containment edge.

---

## P1. Lessons bundle several new units, and the standards allow it (violates Anthony's no-bundling rule)

**Evidence.** `containment.py:9-11, 24-26` declares choice (`ch.*`), scope (`scope.*`) and `inf.contra` steps as *local work* with no node. A local step has no lesson of its own, so it is first taught inside whichever node's lesson happens to contain it. Counting local steps per authored problem (from `traces.py`):

- `equal-angles-equal-sides` (`traces.py:136-138`): `ch.indirect`, `scope.assume_not`, `scope.close_contra`, `inf.contra`, plus `ch.sas` if not met earlier. That is 4–5 new units in one lesson.
- `which-congruence` (`traces.py:101-106`): introduces both `ch.sas` and `ch.sss` in one sitting.
- `parallelograms-same-base` (`traces.py:128-129`): `ch.decompose` plus `ch.sas`.
- `copy-segment-to-point` inline route: `ch.transfer_len` plus `ch.circle_locus`.
- `ch.sas` occurs in 6 problems and has no assigned teaching home; which lesson introduces it depends on the order the player picks, so in several orders it arrives alongside another new unit.

**The standards themselves permit this.** §7.13 item 1 and §7.14 item 3 give a gate-less step a "teaching home in the smallest gate that executes it", i.e. it is taught in the host's lesson together with the host's own new content. That conflicts with §7.9 items 5 and 10 ("a stage teaches u only if its practice exercises exactly one new unit") and with Anthony's rule.

**Recommendation.**
1. Amend §7.14 item 3: a step with no dedicated gate may not be co-introduced. Either (a) find/realize a dedicated whole gate for it (see P2: most of these have one), or (b) if truly none exists, the host lesson may introduce it only when it is the host's *only* new unit, i.e. every other unit of the host is a predecessor. Otherwise the host must be split or the step merged into a coarser atom whose own lesson is single-unit (§7.12 item 7 remedies).
2. Add a build check: for every node, count units (nodes and local steps) on its lesson route that are not taught at its predecessors; fail if > 1. Publish the count per node.
3. Split `equal-angles-equal-sides`: indirect-proof scope (assume the negation, derive a contradiction, discharge) needs its own node(s) with a whole gate (e.g. a short indirect proof with only previously mastered inferences inside), which then becomes a containment predecessor of every indirect-proof rider.

## P2. "Choice steps have no standalone gate" is false; it hides real edges

**Evidence.** `containment.py:9-11` declares choice and scope steps have no whole task. But `which-congruence` (`traces.py:101-106`) *is* a whole, unsupplied task whose scored claim is the choice of congruence test (LOG §34). §7.14 item 3's test is role-neutral: x has a dedicated gate iff some unsupplied whole item has a success, every success executes x, and the work lies within x and its frozen context. An SAS-only realization of which-congruence satisfies it for `ch.sas`; an SSS-only realization for `ch.sss`. Likewise, "assume the negation and close" can be posed as a whole short task.

**Consequence.** If the riders' congruence choice is the same decision (same menu, same key under §7.10 item 3 / §7.11 item 3), these edges are missing: the `ch.sas` gate → `sas-in-clutter`, `isosceles-base-angles`, `perp-bisector-equidistant`, `parallelograms-same-base`, `equal-angles-equal-sides`; the `ch.sss` gate → `isosceles-median-perpendicular`; the `ch.asa` gate → `parallelogram-opposite-sides`. Today the DAG lets those riders open before the player has shown they can choose the test.

**Recommendation.** Apply §7.14 item 3 to every role, not just execute/infer/recognize. Remove the blanket declaration; decide gate existence per step by the item 3 test. This also resolves most of P1.

## P3. Routes and instance variants are conflated (intersection where union is right)

**Evidence.** `which-congruence`'s two "routes" `sas` and `sss` (`traces.py:105-106`) are not alternative solutions of one item. They are two different items (an SAS instance and an SSS instance). `containment.py:43-44` intersects calls over routes, so the gate certifies neither `ch.sas` nor `ch.sss` (they appear in the report only as local work). LOG §33 noted the same symptom ("its two routes … share nothing") and fixed it by adding the negative recognitions to both routes, not by fixing the model.

**Recommendation.** Give the trace format two levels: a gate is a *set of items* (variants), each item has *routes*. Certification = ∪ over items of (∩ over that item's routes). The standards should say this explicitly. §7.11 item 8 and §7.14 item 2 only define the per-item intersection, so this is a gap in the standards too.

## P4. Missing edge: `equilateral-on-segment` → `copy-segment-to-point`

**Evidence.** `copy-segment-to-point` has two routes (`traces.py:87-92`). `with-tool` calls `tool.equilateral`; `inline` performs exactly `TOOL_BODIES["tool.equilateral"]` (`traces.py:164`) plus `ch.circle_locus`, i.e. it constructs and justifies an equilateral triangle on the segment. That fulfils the whole contract of `equilateral-on-segment`, so under §7.14 item 3 it *is* a call of that node. `containment.py:31-38` recognises a call only when the opaque token `tool.equilateral` appears, so the report lists `equilateral-on-segment` as "called on only some routes" and the edge is absent (no edge into `copy-segment-to-point` from it in `containment_report.md`).

**Recommendation.** Calls must be recognised by contract, not by token: if a contiguous sub-trace of a route matches a tool node's registered body (with its choice), count it as a call of that node. Then rerun. Add a regression check that every route's call set is unchanged when transparent tools are expanded *or* contracted.

## P5. `tool.cut` is mapped to the wrong node, and the cut-off skill has no home

**Evidence.** `containment.py:22` maps `tool.cut` ("cut off from the greater a part equal to the less", `traces.py:26`) to `copy-segment-to-point`. The cut-off is a different whole task: it is the copy plus a circle about the endpoint, a radii inference and a transitivity step. No problem in the bank gates it, and `tool.cut` is not in `TOOL_BODIES`, so it is opaque. Every use (`bisect-angle`, `equal-angles-equal-sides`, `triangle-inequality`, and the masked isosceles route) is credited to `copy-segment-to-point`, which does not fulfil the cut-off's contract (§7.14 item 3: "only if it fulfils the home's whole contract").

**Also a one-home-interface violation (brainstorm 07 §2):** a unit used in four problems has no home interface or lesson.

**Recommendation.** Add a `cut-off-from-greater` problem with its route (calling `copy-segment-to-point`), register its body in `TOOL_BODIES`, and map `tool.cut` to it. Expected new chain: `copy-segment-to-point` → `cut-off` → {`bisect-angle`, `equal-angles-equal-sides`, `triangle-inequality`}.

## P6. `tool.parallel` is an unexamined opaque leaf

**Evidence.** `tool.parallel` (`traces.py:54`) has no providing problem. `containment.py` therefore makes it a source node `gate:tool.parallel` → `triangle-angle-sum`. What the player does in that gate is undefined. Constructing a parallel needs angle copying, which is not in the bank. If the interface draws the parallel in one gesture, it computes a construction that is a skill (it involves `inf.alt_par`, which *is* a node). That is the automation the 2026-11-24 rule forbids.

**Recommendation.** Either add the parallel-through-a-point construction (and the angle-copy problem it needs) as nodes, or explicitly declare a "draw parallel" primitive as base in the README declarations table with the reason. Do not leave it implicit.

## P7. The 28 generated gates are asserted, not realized

**Evidence.** `containment.py:3-6, 41-42` creates a gate for every execute/infer/recognize production with the single-step route `[x]`. §7.14 item 1 requires keeping only candidates that "replay as whole tasks, have a success and certify their claim on every scored success", and §7.14 item 3 requires every success's work to lie within x. No realization exists for any generated gate. The problem is concrete for inference gates: `gate:inf.par_alt` must present a parallel pair and ask for an equal angle, but locating the alternate angle among the figure's angles *is* `rec.alt`. Either the gate also grades `rec.alt` (then it is not dedicated, and its node is really `alternate-angles-from-parallel`), or the figure has a single candidate and the gate is degenerate. The same applies to `inf.straight`, `inf.ext_gt`, `inf.sas_*` and others.

**Recommendation.** For every generated gate, write one concrete realization (figure, menu, answer) and run the §7.14 item 3 test (plus the two-distance test where a shortcut is possible). Drop or merge gates that fail. Until then the 28 gate nodes, and the 50 of 63 covering edges that start at them, are provisional.

## P8. Recognition is applied inconsistently; menus are never declared

**Evidence.** Only congruence, alternate angles, exterior angle and self-matching have `rec.*` steps (`traces.py:41-44, 62-63, 74`). Inferences such as `inf.straight`, `inf.radii`, `inf.sub_seg`, `inf.whole_gt` and `inf.sub_sum` need their premises located in the figure too (e.g. `vertical-angles` route `traces.py:107` has no recognition of which angles lie on a line). §7.12 item 3 says to emit a recognition "where the learner must locate or classify among display candidates" and to compute the menu at each action site. No problem declares its menu, so neither the choice nor the recognition steps can be checked. Also, `which-congruence`'s negative SSS check reuses `rec.sss` (output `tri_pair`, "find two triangles") although judging that a test does *not* apply has a different answer kind. By §7.10 item 3 (recognition key includes answer kind) that is a different key.

**Recommendation.** (a) Add a declared menu per action site to each problem. (b) Emit `rec.*` (and its key) from the menu/realization by §7.12 item 3, for every inference, not by hand for some. (c) Split "locate the parts matching R" and "judge whether R applies" into separate keys, or record a declaration why they are one skill. Then apply the same negative checks at every site that offers the same menu (riders with `ch.sas` currently omit `rec.sss` / `rec.asa` negatives, unlike `which-congruence`). That adds edges such as `gate:rec.sss` → the SAS riders.

## P9. Intersection marking is missing from the registry, so the interface would automate it

**Evidence.** Brainstorm 07 §6: "Marking an intersection is a player move: choose the two curves and which crossing." The registry has no such production, and the construction traces (`equilateral-on-segment`, `copy-segment-to-point`, `bisect-angle`, `bisect-segment`) never record it. By default it is therefore floor, i.e. computed by the interface. The branch choice ("which crossing") is also a decision (§7.9 item 9 records it by orientation).

**Recommendation.** Add `op.intersect` (execute: two curves → point, with branch) to the registry and the traces, or record an explicit base declaration that locating a crossing is base. The same audit applies to "conclude the triangle is equilateral" from three equalities, which no trace records.

## P10. Granularity at the bottom: postulate operations as nodes

**Evidence.** `gate:op.join`, `gate:op.circle`, `gate:op.extend` are nodes with lessons (`containment_report.md`, level 1). The README base is "operating the drag interface". Executing a postulate (a straightedge or compass drag between given points) is that. *Where* to apply it is already a separate step (`ch.*` plans).

**Recommendation.** Declare `op.*` execution base (keep the steps in traces as player moves; base ≠ automated, brainstorm 07 §1), unless a realized gate shows non-trivial content. That removes three trivial lessons and 6 near-vacuous covering edges. Conversely, see P5/P6/P9 for places that are too coarse.

## P11. Frontier width 34 with no width cap or grouping step

**Evidence.** `containment_report.md`: 34 sources, width 34, longest chain 4. §7.10 item 2 and §7.13 item 3 put the width cap k and topic grouping among the open choices that pricing should settle. The build declares neither.

**Recommendation.** Declare k and a grouping into topics (buildings), priced by §7.14 item 5. Grouping must respect P1 (no sitting introduces more than one unit). Note that much of the width will fall once P2/P4/P5/P8 add edges and P10 removes trivial sources.

## P12. Smaller items

- `isosceles-base-angles` gate mask (`traces.py:108-115`) relies on "a move cap below the inline length of the cut-off" that is not recorded anywhere. Record the budget and check d₊ ≤ b < d₋ (§7.12 item 6) in the build.
- `inf.contra` is declared local by fiat (`containment.py:11, 24`) rather than by the §7.14 item 3 test. Fold it into P1/P2.
- README status says "46 nodes (24 authored problems and 28 dedicated gates…)". 24 + 28 = 52, as the report says. Fix the README.
- Lesson availability (`containment.py:75`) checks only node calls. Once local steps exist, it should also check P1's one-new-unit condition.

---

## Where the standards are ambiguous (for the decision thread)

1. **Teaching homes vs one unit per sitting.** §7.13 item 1 / §7.14 item 3 vs §7.9 items 5, 10 and Anthony's rule (P1).
2. **Items vs routes.** No rule says how a gate made of several items certifies (P3).
3. **Contract-matching of inline work.** §7.14 item 3 implies inline execution of a tool's whole contract is a call, but it does not say how to detect it (P4).
4. **Which roles can have dedicated gates.** The text is role-neutral; the build restricts it by declaration (P2).
5. **Negative applicability checks.** §7.13 item 5 puts them on the trace but does not say whether they share a key with the positive locate step (P8).
6. **Base for postulate operations and intersections** is not stated (P9, P10).
