# 4th-grade DAG: judgment calls

Each item is a choice the procedure left to the builder, with the reason
and what a rebuild should revisit. Numbered so later items can refer back.

## 2026-11-25, v1 (hand traces)

1. **Grain: units are the commits of the column and fraction interfaces,
   not the 22 slice topics.** One new unit per lesson (decision
   2026-11-25) splits most topics: adding without carrying and carrying
   are different commits (write a column digit; write a carry), and a
   carry-free addition is a whole problem, so each gets a gate. 22 topics
   became 41 nodes; `dag.json` keeps the topic of each node so the game
   can group them.

2. **Operands arrive in a line; setting up the chart is the player's
   work.** This is what makes `pv.place` (put a number's digits in their
   columns) a graded step of every column computation, and so an edge into
   them. If a later format presents operands already aligned, those edges
   disappear for that format. Chosen because the 4th-grade task (add,
   subtract, multiply multi-digit numbers written horizontally) includes
   the setup, and misaligned setup is a real error the gate should catch.

3. **Holes are compact and count as calls.** A column product's value
   needs a times-table fact, so the commit is preceded on the trace by a
   `mul.fact` commit (the fact can be typed in a scratch cell or entered
   directly; either way the commit cannot be right without it). This is
   brainstorm 07's call tree written flat. It is the only reason facts are
   prerequisites of column multiplication, quotients, equivalent fractions
   and area.

4. **Smallest gate per unit; composition nodes for the real targets.**
   The rules pick the least feasible item family that certifies a unit
   (§7.14 items 1 and 5: fewest strict pairs). For `mul.col` that is
   multiplication with no regrouping; for `mul.2d` it is 2-digit by
   2-digit with no regrouping anywhere. Those are not the 4th-grade
   targets, so the target tasks get composition nodes whose gate is the
   target (`mul.1d`, `mul.2d_full`, `mix.regroup`) and which introduce no
   new unit (§7.15 item 1 allows this when the scored claim is the
   combination). Without this, regrouping inside multiplication would be
   either an unmet target or, if added to the unit's gate, a lesson whose
   items sometimes need an unmastered step. Also: a generator may only
   draw instances whose routes are the item's routes (otherwise a lesson
   could open on an item needing a unit not yet mastered), so each item's
   params state the constraint (`carries: 0`, `carries: [1, 3]`).

5. **A unit's commit anywhere is a call of that unit's node.** This is
   how `containment.py` for Book I counts calls, and it is what links the
   carry in multiplication to the carry lesson. It over-approximates in
   two places, because the published order then puts the node's own
   predecessors before the caller even though the caller does not execute
   them: `mul.1d` executes `add.carry` but not `add.col` (it writes
   column products with `mul.col`), and `dec.compare` executes
   `pv.compare` but not `pv.place` (it places decimals with `dec.place`).
   §7.13 item 1 says such a use should count as a call only with a witness
   for the host's whole skill. Kept the Book I convention for now because
   both carry and comparison really are the same step in both places, and
   the alternative makes the same unit new at two nodes. Open question
   for the Euclid thread's next procedure revision (procedure-level, no
   content in it).

6. **No menus are posed, so no choice or recognition units.** The
   arithmetic interfaces ask for results, never for a rule picked from a
   shelf. Where a 4th grader decides something (add or subtract the angle
   parts; which fraction to rewrite), the decision shows only through the
   moves made, which §7.15 item 8 makes part of the node's own unit, not a
   separate step. If an interface later poses such a menu (for example an
   operation picker in multi-step problems), it adds choice units.

7. **Base is the grade-3 floor.** Adding and subtracting within 100 is
   base, so single-column sums, remainders below 100, angle parts below
   100 and perimeters below 100 call nothing. Consequences that differ
   from the toy graph: subtraction does not need addition, a remainder does
   not need column subtraction, and adding angles needs nothing. Raising
   the angle and perimeter numbers above 100 in their gates would add
   column-arithmetic edges, but the smallest gate (item 4) keeps them
   within 100.

8. **Comparisons with the toy graph.** Many toy edges are not containment:
   division facts do not execute multiplication facts (a quotient is
   recalled, not computed from a product); factor pairs are not used by
   equivalent fractions (scaling by a given denominator needs one quotient
   and one product, not a factor list); decimals to hundredths are
   notation, not equivalent fractions; area with one-digit sides is a fact,
   not column multiplication. Each would need a graded step in the gate,
   and none of these gates grades one, so by the decision of 2026-11-25
   the edge is not real (or the lesson should not lean on it). Two pairs
   are new: adding tenths and hundredths needs adding like fractions, and
   a missing side needs a division fact.

9. **`word_problems` is "multi-step" (brainstorm 05).** Its node
   `ms.chain` is a bare two-step chain, (a × b) ÷ c with remainder, so it
   tests chaining a result into the next operation without a reading
   load. Composition-only.

10. **Left out of the slice on purpose:** prime and composite, expanded
    form, number names, simplest form (needs common factors, grade 6 in the
    standards), line plots, symmetry and shape classification. They are not
    in the 22 topics. Adding any of them is a registry change and a rebuild.

## 2026-11-25, v2 (all 43 gate items realized)

11. **One slot workspace for every format.** `interfaces/src/grade4/kit.ts`
    lays each task out as named slots, each owned by one unit and filled
    only by a player commit; a slot's right value is recomputed from what
    the player actually wrote (forward recursion). Planners per format are
    in `numeric.ts` and `other.ts`. The route enumeration runs the real
    module code (offers, oracle, apply, grade) on 25 seeds per item; every
    seed must give the same unit set, which is how the generators'
    constraints are checked (two generators failed this and were fixed:
    a padded zero column counted as a carry, and multiplication rows
    without carries were drawn for a node that needs one).

12. **What "certified" means here, and what it does not.** In these
    interfaces every instance has one layout, so the enumeration finds one
    route per instance (frac.compare's common denominator is the exception:
    any common multiple is accepted, and the routes agree on units). What
    the enumeration certifies is that the gates pass, the generators stay
    inside the item, and the units executed match the hand traces. The
    compact holes (a fact inside a column product, a carry coming in, a
    borrow, the tenths-to-hundredths rewrite inside 3/10 + 4/100) are
    declared per slot from the arithmetic; they are content analysis, not
    something the search observes. A player who does a step mentally in a
    way the hole does not name (adding 3/4 and 5/8 against 1/2 instead of
    a common denominator) is outside the format, which is why the compare
    format asks for the common denominator as its own commit.

13. **Formats that require written work.** Long division grades the
    quotient digit over every column, each remainder and each bring-down;
    fraction comparison grades the common denominator and the rewritten
    numerators. That is what makes those steps graded, and so what makes
    their edges. A format that graded only the final answer would leave
    the method unforced (two routes, mental or written) and the edges
    would fall to what every route shares.

14. **Widgets.** `dag.json` items now name the realized widget (place,
    compare, round, add, sub, mul, fact, longdiv, chain, equiv,
    frac_compare, frac_op, dec_add, mixed, dec_write, dec_place,
    dec_compare, factor_list, rect, protractor, convert); the game picks a
    view by it.

## 2026-11-25, v3 pending: rebuild under note 15 §7.16

15. **The traces here are not worked solutions.** `traces.py` routes are
    lists of graded unit ids, the interfaces were built to reproduce them,
    and the guides were read off the interfaces, so every guide states only
    answers ("Write 66."). Note 15 §7.16 (2026-11-25) makes the stored,
    step-checked worked solution the primary artefact and adds the trace
    conformance gate (brainstorm 08, G10). Everything in this directory and
    in `interfaces/src/grade4/` is to be rebuilt from worked solutions;
    until then the DAG stands but its guides do not meet the procedure.

16. **The units were not derived by procedure P.** Under the decision of
    2026-11-25 "Research, procedures and decisions are binding", the
    governing procedure must produce the work; here that is note 15 §7.3
    (procedure P), which gets units from worked solutions.
    The 35 units in `traces.py` were declared per slice topic, from topic
    names and standards, and the hand traces were written to match them.
    So the v3 rebuild does not keep this unit list: it writes the worked
    solutions first, runs P on them to get the units, and only then
    derives interfaces, gates and edges. The passing gate and enumeration
    checks of v2 certify the hand list, not a run of the procedure. On
    hold until Anthony settles the procedure (§7.16 under review).
