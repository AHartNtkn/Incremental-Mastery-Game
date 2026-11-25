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
