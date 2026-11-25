# Grade 4 restart: log of judgment calls

Every call the procedure left to the builder, with its reason, so a
reviewer can check it against the governing documents. Numbered for
reference; nothing here is a rule beyond this subject.

## Sample (P step 1)

1. **Sources and scope** are in [`DOMAIN.md`](DOMAIN.md) (note 39 S1–S3).
   The item table is `procedure/domain/items.csv`: 214 items, 154 in
   scope (86 Massachusetts, 68 New York). It stores no item text (licences).
2. **A stem that quantifies over its answer options** ("which comparison is
   true?", "which number rounds to 17,000?") samples a test of one
   statement. Its family is that test on one candidate, and the candidate
   stored is the first option the key marks correct (S5: the options are
   the publisher's scoring format, not the problem). Where the options are
   needed to state the problem at all ("which decimal is closest to x?"),
   the candidates are givens of the family (`dec_closest`).
3. **A constructed-response item that asks several things** is one item
   with several parts. Each part is a row of `items.csv` with its own
   family, and the item's weight 1 is split equally among its parts, so
   the item still counts once in D.
4. **Instances.** New York's released items keep their own numbers.
   Massachusetts' released items keep theirs where the release shows them
   legibly; the rest of Massachusetts' items are described, not released,
   and their instances are generated from the family and the description
   (S2), seeded by the item key so the bank is reproducible. Each bank
   problem records which (`numbers`). Where a description or key fixes a
   number (a quotient and remainder from the key, a total angle), the draw
   respects it (`params` on the bank problem).
5. **Description bleed.** The Massachusetts item tables wrap descriptions
   across rows. Where an item's description had to be reassembled, the
   family was chosen from the reassembled text. The calls that were not
   clear-cut: MCAS-2024-7d ("critique an estimate based on place value",
   taken as a rounding test); ~~MCAS-2024-34 (addition and subtraction of
   mixed numbers in a word problem, one answer, taken as addition)~~
   MCAS-2024-34 is `mixed_add_sub`, both operations (trace review 1,
   finding 31); MCAS-2024-22 (an equivalent fraction with a given
   denominator).
6. **A requested form.** Grade 4 does not require lowest terms, so
   fraction answers keep the denominator their method produces. Where an
   item asks for an improper fraction (NYSTP-2026-30), the family asks for
   one; where it asks for a mixed number, the family does.
7. ~~**"Closest to"** in NYSTP-2026-19 is the option format around an exact
   two-step subtraction; the family is the subtraction (S5).~~ Superseded:
   the item's standard (NY-4.OA.3b) is assessing reasonableness by
   estimation, so the family is `estimate_left` (round each amount to the
   nearest ten, then subtract), the estimate the item scores (trace review
   1, finding 34).

## Trace (P step 2)

8. **Base (note 43).** B = G: the only productions a gesture performs
   directly are moving a value unchanged (`copy`) and placing values in the
   answer slots (`ans.state`). Every other production, the number facts
   included, is a unit and needs an instructional account.
9. **Flat traces.** Each family's method is written step by step with one
   registered production per step (§7.16 rule 12). Methods shared across
   families (column addition, long division, common denominators) are
   functions in `tools/teacher.py` that write their steps into the caller's
   trace; no call steps are used, so every step of every method is on the
   trace it belongs to.
10. **Cells of a displayed value.** A digit in a place-value chart, a
    numerator, the nth number in a list are read with `#k` (one component
    of a displayed value). That is a free reading under §7.16 rule 9 (the
    value is literally displayed); `procedure/check.py` supports it.
11. **Givens fixed by a family.** A story's relation (share equally, take
    away, equal groups…), the quantity asked for (area, perimeter) and a
    named shape are givens of every problem of the family, displayed with
    it, and declared under `fixed` in `families.json`. The decision that
    reads the relation and picks the operation is a step (`op.*`, one
    production per option picked, §7.15 item 13).
12. **Decisions** are computed when the trace is written (§7.16 rule 10):
    each records its options and the feature that settles it, and its
    production recomputes the option from the inputs, so a wrong pick fails
    the step check.
13. ~~**Grain to put to the trace review.** Productions whose grain a
    reviewer should test against "a learner does it in one step" (§7.3):
    `card.greatest`/`card.least` (choosing a card for a place under
    rounding bounds), `name.read` (reading the name of a number up to 999),
    `rnd.up`/`rnd.down`, `dec.hundredths`, `unit.factor`, `pv.combine`.~~ Reviewed in [trace review 1](reviews/trace-review-1.md): the card
    choices, `rnd.up`, `dec.hundredths` and `pv.combine` were too coarse and
    are replaced; `name.read` stands (one step for a name up to 999, inner
    zeros included: reading "eight hundred one" as 801 is the recall the
    item tests); `unit.factor` stands (one recalled fact).
14. **Stories** are displayed as sentences. Each sentence is a given with
    its text and the situation its text describes; recognising the
    operation is a decision whose input is the sentence (`op.*`, keyed by
    the option picked). The situation types follow the problem structures
    of the standards: join, take away, missing part (part–whole with the
    part unknown), equal groups (total unknown), share equally, how many
    groups, missing factor (area ÷ side), area, perimeter; and a leftover
    sentence says what to do with a remainder.
15. **Pictures** are displayed objects: a shape cut into equal parts is
    [parts, shaded], a scale is {intervals, level} beside its labelled top
    mark, a number line is {intervals} between its labels, a protractor
    reading is [inner, outer] where the ray crosses, a pair of rays is
    their two directions. What is counted or read off them is a step.
16. **Methods.** Multiplication is partial products and division is
    partial quotients, place by place (4.NBT.5, 4.NBT.6); addition and
    subtraction are the column methods (4.NBT.4). A step is a fact only
    inside the facts: `add.fact` (one addend at most 9, sum at most 19),
    `sub.fact`, `mul.fact` (one-digit factors), `div.fact` (exact, quotient
    at most 10), `test.divides` (n at most 10k).
17. **Factor search.** Each number k from 2 on is divided into n; the
    search stops when k passes its quotient, because any pair from there
    on has its smaller member already tried. This is the grade 4 rule
    (stop at the partner of a pair found) stated for every quotient, so it
    needs no product k × k that the trace would not show.
18. **Ordering four numbers** (`order_whole`, `order_units`) is insertion:
    each new number is compared with the placed ones from the greatest
    down, and where it goes is a decision. Lining all four up by place is
    a second admissible method; it is not traced because the bank has one
    item of each family and the insertion trace already uses every step
    type the place-by-place method would (place counts, digit comparisons,
    the stop-or-go-on decision), so it adds no unit (§7.16 rule 11 asks for
    a trace per admitted method; this is recorded as an open gap for the
    second review).
19. **Equation form.** `equation_div` traces the division form
    (total ÷ each = letter). The multiplication form (each × letter = total)
    is the same equation solved the same way; it is not traced, for the
    reason in item 18 (open gap for the second review).
20. **The letter** in NYSTP-2026-41 is stored as `n`; the release's own
    letter was not recorded in the item table. Any letter is the same task.
21. **Several right answers.** Where a family's problem admits several
    answers (`round_cards` with "any", `other_rectangle`), each answer has
    its own trace, named by the answer.
22. **MCAS-2026-6** is generated with two ticks per third (n = 5, d = 3),
    so the equivalence its standard (4.NF.A.1) samples is on the trace.
23. **No wholes.** A mixed-number answer with 0 wholes is written as the
    fraction alone.

## Split and anchor (P steps 3 and 4)

24. **Atoms.** Every non-base step type is its own atom: each is an
    execution, inference, recognition or a decision keyed by its option,
    and each has a single-step problem that separates it (§7.15 items
    9–10, 13), so nothing is merged and no stopping certificate is needed.
25. **Anchors written where missing** (§7.3 step 4) are single-step
    problems `anchor-<rule>` with the inputs that step had on the first
    trace that needed it. They carry no weight in D.
