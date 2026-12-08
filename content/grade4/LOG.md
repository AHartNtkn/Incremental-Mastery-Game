# Grade 4 restart: log of judgment calls

Every call the procedure left to the builder, with its reason, so a
reviewer can check it against the governing documents. Numbered for
reference; nothing here is a rule beyond this subject.

## Sample (P step 1)

1. **Sources and scope** are the sample stage's (`procedure/domain/README.md`
   and `procedure/domain/LOG.md`, which this side does not open). What
   this side reads of the sample is `procedure/domain/statements.json`
   ([`DOMAIN.md`](DOMAIN.md)).
2. **A stem that quantifies over its answer options** ("which comparison is
   true?", "which number rounds to 17,000?") samples a test of one
   statement. Its family is that test on one candidate, and the candidate
   stored is the first option the key marks correct (S5: the options are
   the source's scoring format, not the problem). Where the options are
   needed to state the problem at all ("which decimal is closest to x?"),
   the candidates are givens of the family (`dec_closest`).
3. **A constructed-response item that asks several things** is one item
   with several parts. Each part is a row of `items.csv` with its own
   family, and the item's weight 1 is split equally among its parts, so
   the item still counts once in D.
4. **Instances.** Each sampled problem's numbers are the item's own where
   its source shows them, and otherwise written from the item by the
   sample stage (its record says which). Where a family fixes a number
   from the item (a quotient and remainder, a total angle), the bank
   problem records it (`params`).
5. **Families chosen from an item's description** are the sample
   stage's calls (its log). Two were corrected by review:
   mixed_add_sub.fdf5f89c is `mixed_add_sub`, both operations (trace review 1,
   finding 31).
6. **A requested form.** Grade 4 does not require lowest terms, so
   fraction answers keep the denominator their method produces. Where an
   item asks for an improper fraction (frac_from_model.9221e487), the family asks for
   one; where it asks for a mixed number, the family does.
7. Superseded by item 59.

## Trace (P step 2)

8. **Base (P "Where the graph starts").** The only productions no grade 4
   player could plausibly fail are moving a value unchanged (`copy`) and
   placing an answer already reached in the answer slots (`ans.state`).
   Every other production, the number facts included, is a unit and needs
   an instructional account.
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
13. **Grain** (trace review 1). The card
    choices, `rnd.up`, `dec.hundredths` and `pv.combine` were too coarse and
    are replaced; `name.read` stands (one step for a name up to 999, inner
    zeros included: reading "eight hundred one" as 801 is the recall the
    item tests); `unit.factor` stands (one recalled fact).
14. *Superseded by item 27 (trace review 2, A1–A3).*
15. **Pictures** are displayed objects: a shape cut into equal parts is
    [parts, shaded], a scale is {intervals, level} beside its labelled top
    mark, a number line is {intervals} between its labels, a protractor
    reading is [inner, outer] where the ray crosses, a pair of rays is
    their two directions. What is counted or read off them is a step.
16. **Methods.** Multiplication is partial products and division is
    partial quotients, place by place; addition and
    subtraction are the column methods. A step is a fact only
    inside the facts: `add.fact` (one addend at most 9, sum at most 19),
    `sub.fact`, `mul.fact` (one-digit factors), `div.fact` (exact, quotient
    at most 10), `test.divides` (n at most 10k).
17. *Not sound (trace review 2, A6): superseded by item 29.*
18. *Not sound (trace review 2, item 20): superseded by item 34.*
19. *Not sound (trace review 2, A4): superseded by item 28.*
20. **The letter** in equation_div.7fae34d4 is stored as `n`. Any letter is the same task.
21. *Superseded for `other_rectangle` by item 39, and for ranges and `round_cards` by item 41.*
22. **frac_plot.10885a5e** is generated with two ticks per third (n = 5, d = 3),
    so its trace places 5/3 by sharing one whole's ticks among its three
    parts first (two ticks per third), the route that problems with one
    tick per part never take.
23. **No wholes.** A mixed-number answer with 0 wholes is written as the
    fraction alone.

## Split and anchor (P steps 3 and 4)

24. **Atoms.** Every non-base step type is its own atom: each is an
    execution, inference, recognition, a decision keyed by its option, or
    a where-step (the choice of a step's inputs, item 90). Each has a
    problem that separates it (§7.15 items 9–10, 13): a one-step skill's
    holds that step alone, and a where-step's holds the choice and the
    one step it is made for, every earlier result on the page. Nothing is
    merged and no stopping certificate is needed.
25. **Anchors written where missing** (§7.3 step 4): `anchor-<rule>`
    poses one step with the inputs it had on the first trace that needed
    it; `anchor-aux-…` poses a where-step on the work it came from, the
    earlier steps done (item 92 says which occurrence). They carry no
    weight in D.

## Trace rework after review 2 (P step 2)

The findings and their dispositions are in
reviews/trace-review-2.md. The rules adopted:

26. **The answer step.** When the answer is the one value the last step
    produced, that step's output place is the answer place and no
    `ans.state` step is written: a commit with one possible response has
    e = 1 − a/m = 0 (§7.18), so it would carry no evidence. `ans.state`
    remains where the answer is several values or a value produced
    earlier. Each stored trace names its answer (`answer`).
27. *Not sound (trace review 3, S1): superseded by item 38.*
28. **Missing factors and parts** (replaces item 19). Where the unknown is
    a factor or an addend, the operation that computes it is always the
    inverse one; the direct one (`k × ? = total`, `k + ? = total`) is a
    second admitted method when the unknown is a recalled fact
    (`mul.missing_fact`, `add.missing_fact`, within the bounds of
    `div.fact` and `add.fact`). Both are traced (§7.16 rule 11; `taught:
    … by ×`). An equation is written in the form the method uses:
    `total ÷ k = n` (`eq.write`) or `k × n = total` (`eq.write_missing`; keys renamed per form in item 58);
    the checker accepts both. *Amended by item 38: the method is now its own decision step (`meth.*`).*
29. **Factor search** (replaces item 17). 1 and n first; then 2, 3, … in
    turn. Before each number, decide whether to try it: stop when it
    reaches the partner of the last pair found, or when the times tables
    are done (10). The second clause is exact for n ≤ 99: a factor pair
    with both members 10 or more has a product of at least 100. A number
    tried is tested (item 30); the test's answer decides whether a pair is
    written (`fac.decide_pair` / `fac.decide_go_on`), and the partner is
    the missing-factor fact or the quotient already found. The prime test
    stops at the first factor other than 1.
30. **Divisibility**: a fact when n is in k's facts (n ≤ 10k);
    beyond the facts, 2, 5 and 10 by the ones digit (`test.even`,
    `test.ends_0_or_5`, `test.ends_0`); any other k by dividing and
    looking at what is left. For 2, 5 and 10 beyond the facts both the
    ones-digit test and dividing are written, and the skill bag keeps the
    one the problems need (item 89; `dag.py` `choose_methods`).
31. **Columns.** A 0 or missing digit is an empty place: the other digit
    comes down (`copy`) and there is no carry or regroup decision, because
    no state of such a column can give the other option (§7.15 item 13).
    Every addition and subtraction writes its answer in a new row, so every
    digit brought down is a `copy`. A subtraction fact is an addition fact read backwards (`sub.fact`
    now has the bounds of `add.fact`, replacing item 16's), and a number
    minus itself is 0 (`sub.self`).
32. **Multiplication** (amends item 16). Both factors one digit: a fact.
    1 × a number: that number (`mul.one`). A number times 10, 100 or 1,000:
    its digits move up (`pv.times_pow10`). Otherwise partial products:
    each product of two used places is a fact, and
    where both places are above the ones, which place it lands in is its
    own step (`pv.unit_product`: tens × tens make hundreds) before it is
    written as a number. *Amended by item 42: no use/skip decision for a 0 place.*
33. **Division** (amends item 16): place by place, the units of a place
    (with what was left from the place above, `pv.count_units`) make
    groups of the divisor; what they use up is taken away within the
    place, and what is left joins the next place. A place with 0 units has
    no decision. The quotient is read off the chart only where a later
    step uses it. The last remainder is a product of the division even
    when the caller needs only the quotient: the learner finishes the
    division and sees 0.
34. **Ordering** (replaces item 18). Two methods, both traced for
    `order_whole`: lining up (count places, order by place count, then the
    tied numbers by the digits of each place from the highest:
    `ord.by_places`, `ord.by_digit`, with a decision whether ties remain),
    and insertion. Every number is placed by a step. `order_units` has
    only insertion: units have no digits to line up.
35. **Number cards** (`round_cards`). The range is from target − unit/2 to
    target + unit/2 − 1. Cards are placed from the highest place: while
    the number matches the least number's digits so far, a card must be at
    least that number's digit in its place; while it matches the
    greatest's, at most that digit. If no card fits a place, the card
    before comes back out and the next is tried. The order of trying is
    largest first for the greatest number, smallest first for the least,
    and free for "any number", so for "any" there is one trace per number
    it can be. The generator keeps the range within 4-digit numbers.
36. **Other rules from review 2.** Decimals are compared as counts of one
    unit (tenths turned into hundredths). A number line is read in the
    number's unit: the labels counted in that unit, one tick's worth found
    by dividing, then the ticks counted. A distance is taken in the order
    the comparison decides (`dist.decide_*`). A digit's value takes the
    place found as its input (`pv.digit_value`). Every shape's parts are
    counted and checked equal; that the shapes are equal wholes is a given
    of the picture. Comparing place counts and comparing wholes of mixed
    numbers have their own decisions (`cmp.decide_more_places`,
    `mix.decide_wholes_*`), apart from the digit-by-digit ones. A check
    whose result licenses the answer (that the number found lies between,
    that the parts match, that the rectangle is a different one) stays a
    step though no later step takes it as input. Anchors' reasons are
    rewritten from their own inputs (amended by item 44).
37. **mul_then_group.26ff2880** (review 2, C21). The item is credited for
    the exact answer, found by computing the total, dividing and
    interpreting the remainder (the sample stage's record). The family keeps its exact answer. A drawing with repeated addition
    is credited too; the trace
    follows multiply then divide and that route is refused (§7.16 rule
    11).

## Trace rework after review 3 (P step 2)

Review 3 (reviews/trace-review-3.md) found
that the bank does not pass. These rules answer it.

38. **Stories** (replaces item 27). Reading a clause is one recognition, keyed by situation (item 45). The step places the known quantities in the
    relation (note 43 Q1): factors or parts in any order, and for a
    missing factor or part the total first. Where two methods find the
    unknown (item 28: dividing or recalling the times fact; subtracting or
    recalling the addition fact), the choice is a decision keyed by the
    option picked (`meth.divide`, `meth.recall_factor`, `meth.subtract`,
    `meth.recall_part`). Where only the operation applies, there is no
    choice step: a choice with no rival is not a unit (§7.15 item 13). A
    rectangle's perimeter clause first takes "two sides of l and two of
    w" (`geo.rect_sides`), as the square takes `geo.side_count`. Reason
    for the change: with `op.*` keyed by the operation, × and ÷ both
    passed in a missing-factor clause, and `op.mul` covered two patterns.
39. **A different rectangle** (replaces item 21 for `other_rectangle`).
    Three taught routes: 1 by the area (`fac.one`); a times fact with
    that product, recalled (`fac.recall_pair`, both factors at most 10);
    or a side chosen and the area divided by it (`fac.pick_side`, then
    the quotient), for pairs beyond the facts. Each is checked against
    the sides shown. One trace per pair.
40. **Two taught methods, both traced** (§7.16 rule 11). Comparing two
    fractions: over a common denominator, which is written (4 × 5 = 20),
    always; against one half (`frac.meth_half`, `frac.via_benchmark`) when
    that settles it (the fractions fall on different sides of one half,
    or both are one half). Adding or subtracting mixed numbers:
    wholes and parts separately, or each turned into parts first
    (`mix.meth_wholes`, `mix.meth_convert`); this covers `mixed_sub`,
    `mixed_add_sub` and `mixed_sum_test`. The choice is a decision step
    in each case.
41. **Any number in a range** (replaces item 21 for ranges and amends
    item 35). Two routes: one past the bound (`cnt.next`, `cnt.prev`), or
    a number chosen and checked against both bounds (`cnt.choose`); the
    choice is a decision (`cnt.meth_*`). For `round_cards` with "any",
    besides one trace per number, one trace tries the cards in the order
    shown and backs up where a card does not fit, so the decisions
    `card.decide_too_small` and `card.decide_too_big` are on a stored
    trace.
42. **Trivial operands** (completes item 32 and review 2's A9). A number
    times 1 or 1 times a number, anywhere, is `mul.one`; a number divided
    by 1 is `div.one`, by itself `div.self`, and a number minus itself is
    `sub.self` at any size, digits included (one rule, not a size bound).
    Dividing by 10 reads the tens as the groups and the ones digit as
    what is left. A partial product is made only for a place that holds a
    digit other than 0, with no decision (as a 0 column in adding). Adding
    numbers whose digits fill different places (60,000 + 300 + 80 + 1)
    writes each digit in its place in one step (`pv.combine`).
43. **Mixed answers.** Wholes with no parts over are a whole number (2,
    not 2 0/3), as item 23 drops 0 wholes; the checker agrees.
44. **Wording.** Inside a division, column subtraction names the places of
    the dividend's chart (30 hundreds − 28 hundreds). One of a unit is
    singular (1 ten, 1 is left over). Fraction parts are named in words up
    to 99ths (twentieths). Anchor reasons keep the source step's reason
    where everything it names is on the anchor; otherwise they are
    written from the anchor's inputs. Method names on traces name the
    quantities, so no two traces of a problem share one.

## Trace rework after review 4 (P step 2)

Review 4 (reviews/trace-review-4.md) found
that the bank does not pass. These rules answer it.

45. **Story recognitions keyed by situation** (amends item 38). Each
    situation is its own recognition, `rel.<situation>`: equal groups
    (total sought), area, join, perimeter, take away, missing part, equal
    sharing, groups of a given size, a rectangle's side from its area, and
    a square's side from its perimeter. A rectangle's area as length ×
    width and its perimeter as the sum of its sides are different
    knowledge from equal groups and joining, and a one-step problem
    separates each (§7.15 items 9 and 10, §7.17 item 2); keying by the
    unknown's slot alone merged them. The situation's pattern (product,
    sum, factor, part) still fixes how the known quantities are placed and
    which methods apply. A clause's step takes the earlier clauses that
    set its scene as inputs, so the quantities it places are on its inputs.
46. **Perimeter: two taught methods** (§7.16 rule 11): add the
    four sides, or add a length and a width and double the sum
    (`meth.add_sides`, `meth.double_sum`). Both are traced. **Comparing
    fractions with the same numerator** by the sizes of the parts
    (`frac.meth_numerators`, `frac.via_numerators`) is a third traced
    method where it applies. `mixed_missing` has both mixed-number methods
    (item 40).
47. **Adding several numbers** (amends item 31). Numbers filling different
    places are combined (item 42). One-digit numbers are added in turn in
    the head. Otherwise the numbers are stacked once and each column is
    added in one pass: its digits in turn, then what was carried in; a
    digit added to a column sum past 19 is `add.digit_on` (adding a digit
    within 100, a grade 2 skill), and the carry can be more than 1.
48. **Number cards** (amends item 35). For the greatest (least) number,
    the card tried next is the largest (smallest) not yet tried in that
    place, a step where more than one is left (`card.largest_left`,
    `card.smallest_left`). After a card is placed, whether each bound
    still limits the places below is a decision (`card.decide_*_binds`,
    `card.decide_*_free`): a bound binds only while the digits so far
    equal its digits.
49. **Small rules from review 4.** Dividing by 10 with something over
    counts the tens (`pv.tens_count`) and leaves the ones digit; an exact
    multiple of 10 divided by 10 is `pv.div10`. A count on a number line
    whose tick is worth one unit is counted, not divided. A number is
    prime when the factors written are only 1 and itself
    (`fac.is_prime`), not by counting failed tests. A chosen number (a
    side, a number in a range) is checked and kept or replaced by a
    decision (`fac.decide_pair`/`go_on`, `cnt.decide_keep`/`try_again`). Anchor reasons
    are written per step type from what the anchor shows.

## Trace rework after review 5 (P step 2)

Review 5 (reviews/trace-review-5.md) found
one severe and three medium findings.

50. **Choices of route are always steps** (amends item 39). A different
    rectangle's route is a decision keyed by the option picked
    (`rect.meth_one`, `rect.meth_recall`, `rect.meth_divide`); recalling a
    fact is an option only when the area has another pair in the times
    tables. **Creating common numerators** joins item 46's
    part-size method: where one numerator is a multiple of the other, the
    fraction with the smaller one is scaled to match, then the sizes of
    the parts decide (item 70: where neither is a
    multiple, each is scaled by the other's numerator). **Doubling** in the perimeter formula is adding the
    sum to itself at every size (one method, not a size bound). **A goal
    minus what is done** ("wants to read 750 pages … how many are left")
    is a missing part, like "needs … has …"; take away is for an amount
    removed from what is there.
51. **Smaller rules from review 5.** A plain fraction (m = 1 in
    `whole_times_test`) and a count of 1 are not multiplied. One whole in
    the parts of a mixed number is `frac.whole_as` wherever it is
    written. A square's sides are one check. whole_times_test.a994be7d's key marks true
    statements, so its instance is drawn true (`holds`); whole_times_test.173ddda0's
    stem asks which equation is not true and its key marks 5 × 3/4 =
    15/20, so the stored statement is false. **Kept, with reasons:**
    whole numbers are compared two digits at once (`cmp.digits`) and
    otherwise place by place, one way for every size (item 89: the
    earlier one-step comparison up to 1,000 had no reason of its own); whether k divides n
    is recalled within the facts and found by dividing beyond them (item
    30); closest_left.fd7cf8e9 rounds every number its story gives, as its item
    does. **Refused** (§7.16 rule 11): comparing decimals place by place;
    the bank compares them as counts of one unit (item 36; its reason is item 77's).

## Trace rework after review 6 (P step 2)

Review 6 (reviews/trace-review-6.md) found no
severe findings and three medium ones.

52. **More second methods** (§7.16 rule 11). A whole less several known
    parts: take each away in turn, or add the known parts and take their
    sum away (`meth.subtract_each`, `meth.add_known_first`). Two kinds
    bought in the same number: multiply each and add, or add the prices
    and multiply once (`meth.each_then_add`, `meth.combine_first`, with
    `rel.same_count` reading the two clauses as groups of one of each,
    with the distributive property). The generator draws two
    different prices. **Part sizes after creating common numerators**
    (amends item 50): the part-size step decides every case, equal parts
    included, so "equal" follows from the parts being the same size.
53. **Smaller rules from review 6.** A level one interval up is that
    interval's worth, with no multiplication. Counting ticks worth one
    unit takes the tick's worth as an input. Every earlier clause of a
    story is an input of a clause's steps. A 0 left at the front of a
    difference is not written. **Kept, with reasons:** sums inside the
    "turn into parts" routes use the same addition rule as everywhere
    (item 47: a fact, or columns); one-digit division within a place is
    the same `divide` method at every size (a dividend under ten groups
    of the divisor has one place to divide); the expanded-form family
    fills two answer boxes and then submits the three answers as one
    record; `mul_area_model`'s model shows how the factors split, and
    its parts are the partial products the trace computes; a common
    denominator need not be the least: any common denominator gives the
    same comparison or sum, an attempt is judged by its end state, and
    finding the least would add a step no problem needs.

## Trace rework after review 7 (P step 2)

Review 7 (reviews/trace-review-7.md) found
one severe and one medium finding.

54. **Every choice of method is a step, in every family** (extends item
    50). `order_whole` chooses lining up or inserting (`ord.meth_line_up`,
    `ord.meth_insert`). Item 52's two methods for a whole less several
    known parts apply to `frac_from_whole` as well. The same number of
    times several amounts (`sum_times`): add them and multiply once, or
    multiply each and add (`meth.sum_first`, `meth.times_each`).
55. **The facts that license a result are its inputs.** The part-size
    comparison takes both numerators and both denominators
    (`frac.via_numerators`, which requires the numerators equal); a level
    one interval up takes the level count and the interval's worth
    (`scale.one_interval`); a column whose digits are all 0 takes them
    all (`pv.all_zero`). The one-half method's feature names the case
    where one fraction is exactly one half. **Kept:** comparing a found
    relation with the one asked about stays keyed by the relation sought
    (§7.15 item 10); doubling a sum reads each digit of the one row twice,
    which is sound and is what adding a number to itself records.

## Trace rework after review 8 (P step 2)

Review 8 (reviews/trace-review-8.md) found
two medium findings and five low ones.

56. **Word problems and pictures are read, never given as bare numbers**
    (extends items 15 and 45). An item whose description is a word
    problem is a story family: its clauses carry the instance's numbers
    and each is read by its `rel.*` recognition (`whole_times_story`,
    `whole_times_mixed`, `mixed_missing`, `frac_from_whole_story`,
    `frac_add_story`). An item that shows fraction models gives the models,
    and the parts and shaded parts are counted off them (`frac_sub_like`,
    `equiv_numerator_model`, `equiv_test_model`). A whole in a story is
    written as parts (`frac.whole_as`) before the missing part is found.
    larger_perimeter.43f0e847's shape B is a square given by its area: its side is the
    number that times itself makes the area (`rel.square_area`,
    `mul.square_fact`), and its four sides are equal. In the times-each
    route of `sum_times` the days clause is read once per amount, since
    that route multiplies each amount by the days.
57. **Facts that license a result are its inputs, everywhere** (extends
    item 55). A digit written unchanged takes the 0s in its column
    (`pv.bring_down`; with nothing else in the column it is a `copy`); two
    fractions over one denominator are compared with that denominator as
    an input (`frac.cmp_like`); a number written into its spot in an order
    takes the comparisons or orderings that put it there (`ord.place`; the
    first number inserted, with nothing to compare, is a `copy`). A shown
    term × 1 is `mul.one` (item 42). A partial product's reason names the
    place of the factor that holds it. **Kept:** a regroup check on a top
    digit of 9 and a card check against a bound of 0 or 9 stay steps: the
    learner makes the same check in every column or place, and skipping it
    would need its own recognition that the rival cannot happen, which is
    a decision in itself (unlike a 0 below, which leaves nothing to
    subtract, item 31).

## Trace rework after review 9 (P step 2)

Review 9 (reviews/trace-review-9.md) found
one severe and five medium findings. Three items were checked against
their source by the sample stage; only the facts used are recorded here.

58. **What the item shows decides what is read** (extends item 56).
    A straight angle that is named, not measured, is recognised as 180°
    (`ang.straight`; angle_equation_straight.a92e86c7, whose item asks for the equation). An
    item that asks for an equation has it written, one key per form
    (`eq.write_difference`, `eq.write_missing_addend`,
    `eq.write_quotient`, `eq.write_missing_factor`, `eq.write_product`;
    `eq.write`/`eq.write_missing` are gone): for a missing part either
    form is correct, so the form is a decision (`eq.decide_difference`,
    `eq.decide_addend`; angle_equation.b64b7c04, angle_equation_solve.0f9f17e3, angle_equation_straight.a92e86c7); a
    two-step story whose options are equations writes the product found
    and then the share (equations_mul_div.c56f8d8c). An item shown as an equation is a
    clause that is the equation, read as one (`rel.equation_addend`;
    th_missing.62c7be0d, th_missing.ff9670fe, mixed_missing_eq.50f7a3bb). Items that show fraction
    or decimal models give the models (`frac_compare_model`,
    `frac_compare_model_write`, `equiv_test_model`, `dec_less_model` with
    `dec.read_model`). Items that ask for the unit of a perimeter or area
    give it (`unit.perimeter`, `unit.area`). Generated instances follow
    their descriptions (a unit fraction in model_product_test.2a1445c5, fractions
    greater than 1 in equiv_test.f740124d).
59. **closest_left.fd7cf8e9** (replaces item 7 and the item 57 sentence on it).
    The item gives four options, 250, 300, 350 and 400, which
    are needed to state it, so they are givens (item 2's second case):
    `closest_left` finds what is left and keeps the nearest option
    (`cmp.decide_take`/`keep`). Working it out exactly always settles it;
    rounding each amount to the nearest ten first is a second method
    where it picks the same option (here 340, nearest 350), and refused
    where it would not (`est.meth_exact`, `est.meth_round`). Item 62 withdraws the rounding method: the story no longer states a rounding.
60. **Perimeter** (amends item 46). A rectangle's perimeter has three
    traced methods: add the four sides, double a length plus a width, and
    double each side and add (`meth.twice_each`, 2 × l + 2 × w, where
    doubling is adding a number to itself as in item 55). A square's is
    4 × its side: the square's 4 equal sides are `geo.side_count`, the
    one key for that recognition, and `rel.square_perimeter` reads the
    clause; adding a square's four equal sides is refused (§7.16 rule 11; its reason is item 63's).
61. **Smaller rules from review 9.** Trading a whole writes it as parts
    (`frac.whole_as`, item 51). Decimal counts are compared with their
    shared unit as an input (`frac.cmp_like`), as fractions are. A card
    goes in its place by `card.put`, which takes the checks made there
    and the decisions that freed the bounds. **Kept:** `other_rectangle`
    checks that the new sides differ from both old ones (one check when
    they are equal); both perimeters are found and compared (item 67). `pv.place_ratio` stays one step: the
    digits are the same and the learner reads how far they moved.

## Trace rework after review 10 (P step 2)

Review 10 (reviews/trace-review-10.md) found
three severe and three medium findings.

62. **Equations, all of them** (extends item 58). An item that asks for an
    equation for a sum of fractions writes it with its sum
    (`eq.write_frac_sum`; frac_add_equation.c91f89bd). For a missing factor the
    equation's form (`total ÷ k = x` or `k × x = total`) is a decision of
    its own (`eq.decide_quotient`, `eq.decide_factor`), made after the
    relation is read and before it is solved, so every form meets every
    solving method (equation_div.7fae34d4, equation_div.737cf918, equations_mul_div.c56f8d8c); the
    method keys (`meth.divide`, `meth.recall_factor`) record only how the
    unknown is found. equation_div.7fae34d4 uses the item's letter, b. "Which
    fraction can be added to 4/12 to make 1 whole?" is its own reading
    (`rel.add_to_make`), after writing the whole as parts, with both of
    item 28's routes (`meth.subtract`, `meth.recall_part` with
    `add.missing_fact`; to_whole.da2b7b3c, family `to_whole`). **Closest
    option:** rounding first is withdrawn as a method (item 59): whether it
    picks the right option cannot be read at the choice, only checked
    after, so it is refused and the exact route is the one traced.
    **Expressions in hundredths:** an item that asks for the equivalent
    expression answers with it (`th_expr`, th_expr.361d2adc; `th_expr_model`,
    which reads the two models, th_expr_model.47a4af3e). "Which model shows the
    product" is a test of the keyed model (item 2; `model_product_test`,
    model_product_test.2a1445c5).
63. **Smaller rules from review 10.** Counts of tenths or hundredths are
    compared with their unit as an input everywhere (`frac.cmp_like`).
    A sum of fractions with whole terms (6/6) has a wholes-first route that
    reads each as 1 whole (`frac.as_whole`; mixed_sum_test.d17f4ccb). **Reason for
    refusing to add a square's four sides** (item 60): the square's sides
    are one length four times, so their sum is 4 × side by the meaning of
    multiplication as equal groups; the rectangle, whose sides differ,
    keeps the adding route. Adding the four sides is still a valid route a
    player may take (any valid derivation passes); which written method
    the bag keeps is note 144's choice. **Kept:** a one-place quotient below ten groups stays one
    `div.qdigit` (review 6 L-5); the order of trying cards for "any" is
    free (item 35), so a card tried is not a step.

## Trace rework after review 11 (P step 2)

Review 11 (reviews/trace-review-11.md) found
two severe and four medium findings.

64. **A fraction is read as parts of a unit fraction, and a count of parts
    is named as a fraction**. Wherever fractions are
    worked as counts (adding, taking away, multiplying by a whole number,
    testing a sum), each is first read as n parts of size 1/d
    (`frac.unit_count`), and a count found is named as a fraction with
    the same unit (`frac.of_parts`: the parts keep their size). Where
    several fractions over one denominator are worked together, that their
    parts are the same size is decided first (`frac.decide_same`), as in
    comparing. Tenths and hundredths decide to convert before converting
    (`frac.decide_scale_one`; `th_expr`, `th_expr_model`, `th_missing`).
    Creating common numerators has its own decision
    (`frac.decide_num_same`, `frac.decide_num_scale`).
65. **Smaller rules from review 11.** One item asks two things and is
    two parts (item 3): the fractions the models show (`fracs_from_models`)
    and their comparison (`frac_compare_model`), each weight 0.5; the
    "reason about the size" it asks for is the comparison's traced method.
    Dividing by ten takes the 10 where it is a value shown (`pv.div10`).
    (withdrawn by item 66: the route is traced) **Kept:** division is traced place by place, which is partial quotients with
    place-value chunks (item 16), and other chunk sizes are refused for
    one-digit divisors (open: a chunk other than a place value is a free
    choice among many, and whether such a method needs fewer units than
    place-value chunks has not been written out; item 89).

## Trace rework after review 12 (P step 2)

Review: `reviews/trace-review-12.md`.

66. **Every comparison route a learner can take is traced or refused**
    (§7.16 rule 11; withdraws the item 65 reason). Comparing two
    fractions now offers, besides a common denominator and common
    numerators: one half and **one whole** as benchmarks where the
    fractions fall on different sides or both are on the benchmark
    (`frac.meth_one`; each placed against 1 by `cmp.whole` of its parts
    with the parts of a whole; the order read by `frac.via_benchmark`, the
    same inference as for one half), and **what each is short of a whole**
    where both are short by the same number of parts
    (`frac.meth_gap`; the two gaps by subtraction, the missing pieces
    compared by `frac.via_numerators`, and the order of the fractions as
    the reverse, `frac.via_gap`). A gap route with unequal gaps is
    refused: comparing the missing pieces is then itself a comparison of
    two fractions with different numerators and denominators, so the
    route does not shorten anything.
    Each method is a choice keyed by the option picked (§7.15 item 13).
67. **The different perimeter is found** (other_rectangle.9d84c0cf; supersedes the
    reasons kept in items 61, 63 and 65). After the new sides are checked
    to differ, both rectangles' perimeters are found by one of the three
    taught methods (item 60), chosen once for both, from their four sides
    (`geo.rect_sides`, which now also reads a length and width already
    found), and compared (`test.equal`). Every method is a trace.
68. **Item 64 applies wherever fractions are worked as counts** (review 12
    M-1, L-1). The mixed-number families read each fraction as parts of a
    unit fraction after the method is chosen (`frac.unit_count`, with
    `frac.decide_same` first when there are several), including a target
    in `mixed_sum_test`. The fraction in any mixed-number answer is named
    by `frac.of_parts` before it is written; the answer value is then
    `[wholes, [n, d]]`. The same holds for a fraction read off models
    (`model_product`, `mixed_from_model`) and for a turn of n one-degree
    turns (`circle_fraction`: n/360). `th_missing` decides that its
    hundredths are the same size before subtracting them. Shapes cut into
    the same number of parts are decided the same size by
    `frac.decide_same`, the one key for that recognition, no longer by
    `test.equal`. Two word problems become stories (item 56):
    mixed_add_sub.fdf5f89c reads a join clause and a take-away clause
    (`mixed_add_sub`), and factors_story.8df482e0 reads equal rows with none left
    over as a factor pair (`factors_story`, `rel.arrays`; the context is the one the
    sampled problem names).
69. **Why the ones digit is sometimes a step** (restates the item 65
    reason, which did not describe the bank). In expanded form each place's
    term is `pv.term` with the chart's column as its place input (item 92),
    and in the ones that term is the digit itself: a commit with one possible response carries no evidence
    (item 26), so the digit is written as it is. A ones digit used as a
    number elsewhere (a sum, a card) is the digit. **Kept:** the method
    choice in `meth.each_then_add` / `meth.combine_first` reads the
    displayed clauses before the counts are placed (review 12 L-3): the
    clauses are on screen (§7.16 rule 9), and the deciding feature is in
    them.

## Trace rework after review 13 (P step 2)

Review: `reviews/trace-review-13.md`.

70. **Taught routes added, one key per recognition** (review 13 S-1, M-3,
    M-4). *Common numerators*: equal counts of parts are ordered by the size of
    the parts, so comparing by common numerators is a valid method whenever
    both numerators are at least 1, and it needs no multiple condition, so where neither numerator
    is a multiple of the other, each fraction is scaled by the other's
    numerator (`frac.decide_num_scale_both`, the rival of "already the
    same" and "scale one fraction"); the part-size route is offered
    whenever both numerators are at least 1 and the denominators
    differ (item 73). *A digit's value*: one
    schema of two inputs, the count and the place, `pv.term` (item 92
    replaced the per-place keys: the place is an input, not a constant of
    the schema). `pv.digit_value` is gone. In the ones the digit is its value (item 69). *Rounding*: comparing the number with the halfway number between the two
    multiples decides the rounding, so it is a valid method, so `round_to` offers it beside the next-digit rule
    (`rnd.meth_digit`, `rnd.meth_halfway`): the multiple below, half a
    unit added, the number compared with that (`compare_big`), then up
    (`rnd.decide_up_half`, adding one unit) or down
    (`rnd.decide_down_half`).
71. **Relations read from figures and found quantities are steps**
    (review 13 S-2; extends items 38, 45 and 57). A relation behind an
    operation is read by the same `rel.*` key as from a clause, its
    quantities as inputs: a part of a full turn is the 360 degrees shared
    equally (`turn_degrees`), q large units are q equal groups of the
    factor (every conversion, `unit_times`), a tick's or interval's worth
    is the span shared equally among the intervals and the ticks to a
    number are how many groups of it (`dec_plot`, `frac_plot`,
    `scale_read`), and a count of units in a larger unit is how many
    groups (`regroup_units`, whose place-value fact no longer states the
    answer, review 13 L-4). Where a missing factor is a known fact, the
    recall method is offered as for a clause.
72. **Smaller rules from review 13.** A whole written as parts is always
    `frac.whole_as`, then w of them by multiplying (`to_improper`; item
    51, review 13 M-2). In `other_rectangle` the perimeter method is
    chosen once, a step only for the first rectangle (review 13 M-1); the
    given rectangle is drawn with sides that differ, since the item names
    its rectangles by a length and a width (item 73).
    A shape fully shaded is 1 whole by `frac.as_whole`, the one key for
    n/n (review 13 L-1). The refusal of the unequal-gap route rests on its
    first reason alone (item 66; review 13 L-2). Anchor reasons for
    `frac.decide_same`, `cmp.decide_take`, `fac.decide_go_on` and the
    rounding methods are written from their inputs (item 49).

## Trace rework after review 14 (P step 2)

Review: `reviews/trace-review-14.md`.

73. **Smaller rules from review 14.** *A missing factor within the facts*
    is found by dividing or by recalling the times fact wherever it
    occurs (items 28, 38), not only after a clause: a scale factor, a
    width, a numerator's scale. The choice is `meth.divide` /
    `meth.recall_factor` with the two quantities as inputs where no
    relation was read; where a relation was read, its choice stands and
    the quotient does not choose again. *Common numerators* are offered
    only when the denominators differ: with the parts already the same
    size, scaling the numerators shortens nothing (the reason item 66
    gives for the unequal-gap route), so that route is refused.
    *A count of a place's units* is that place's term key everywhere
    (`from_units`; item 70); `pv.times_pow10` stays for a product shown
    as "× 10,000" and for unit conversions. *Halfway rounding* compares
    numbers below 1,000 in one step (`cmp.whole`, item 51). *add_missing.e694eadf*
    names an addend and a sum and no context, so it is an equation read
    by `rel.equation_addend` (item 58), not an invented story. The
    `other_rectangle` comment and item 72 now say what the item's
    description says: its rectangles are named by a length and a width,
    and part c gives the rectangle by its area and length, as part b.
    The anchor reason for `frac.meth_numerators` fits a scale-both case.

## Trace rework after review 15 (P step 2)

Review: `reviews/trace-review-15.md`.

74. **Rules from review 15.** *Every route of `other_rectangle` is traced at
    every instance* (S-1): choosing a side and dividing always applies,
    so it has a trace whatever the area (the first side whose partner is
    beyond the facts, or else the first other side), with a side that
    leaves some over first in one more trace (item 49); within the facts
    the side is tested by recall (`test.divides`) and the quotient is a
    fact. Each route is run through every method choice inside it (the
    width, the perimeters). *The divide-or-recall choice* (item 73) comes
    before ÷ 10 too (`pv.div10`, M-2). It is not offered for ÷ 1 or a
    number divided by itself (`div.one`, `div.self`): recalling
    "1 × ? = a" or "a × ? = a" asks the same recognition those keys
    already are, so there is no second method (item 42). In the factor
    search the partner is recalled from the fact `test.divides` just
    recalled (L-5): that fact names both factors, so there is nothing to
    divide; item 73's "wherever it occurs" means wherever a missing
    factor is not already named by a recalled fact. *A count of a place's
    units* is its term key in tens × tens partial products too, with the
    place found (`pv.unit_product`) as an input (M-3). *Whole number
    times a fraction by repeated addition is refused* (M-4), for the
    reason item 63 refuses adding a square's sides: k × n/d means k equal
    groups of n parts of size 1/d, so the
    parts are counted by k × n; the bank multiplies, and the interface
    takes the multiplication. *Smaller:* a row added to itself keeps its
    twin as a 0 in a column (`pv.all_zero`, items 31, 55); rounding
    traces are named by the number rounded (item 44); reasons agree in
    number; the `pv.place_ratio` anchor reason is written from its inputs.

## Trace rework after review 16 (P step 2)

Review: `reviews/trace-review-16.md`.

75. **Rules from review 16.** *No recall choice before ÷ 1 or a number by
    itself* (M-1): the bound of a recalled missing factor (`_missing_mul`)
    now leaves out k = 1 and k = total, so neither a relation read nor a
    quotient offers the choice there (item 74). `th_missing` finds its
    tenths through the quotient, so its ÷ 10 gets the choice. Where the
    count is exactly the units that make one larger unit, the answer is 1
    by `div.self` (the relation is read, item 76). *The divide
    route of `other_rectangle` within the facts* recalls the partner from
    the fact it tested (`partner`, as the factor search does; M-2).
    *Tenths as hundredths* (M-3): an equivalent fraction from tenths to
    hundredths has two methods, finding the scale or "each tenth is ten
    hundredths", chosen by `frac.meth_find_scale` /
    `frac.meth_tenths`. *Test items are drawn true* (L-1; items 2, 51):
    frac_compare_test.7c5d51ff, decimal_test.a39f42cb and div_place_test.93ce87c5 now take `holds`. The
    common numerator of the scale-both route is written once (L-2).
    **Kept:** doubling to compare with one half stays `mul.double` (M-4,
    judgment): whether it is the same recognition as a times fact or as
    adding a number to itself is not decidable from the bank (note 15
    §7.8 table), and over-splitting is harmless for the units (Theorem
    2a). In a digit-ratio item the place found for a ones digit is not an
    input of the ratio (L-3): it selects the cell read, and the ones
    digit is its own value (item 69). Heavy but sound routes stay (L-4):
    the closest option worked by its distances (item 62), adding shaded
    parts where the item asks for a sum, and a missing addend beyond the
    facts by subtraction.

## Trace rework after review 17 (P step 2)

Review: `reviews/trace-review-17.md`.

76. **Rules from review 17.** *Tenths as hundredths* (item 75) is one
    helper wherever a count of tenths is written as hundredths
    (`th_expr`, `th_expr_model`, the decimal comparisons, and
    `equiv_numerator` from tenths to hundredths): the choice
    `frac.meth_find_scale` / `frac.meth_tenths` is posed each time (M-1).
    *Amounts used up from a whole are taken away* (item 50; M-2):
    `frac_from_whole_story` reads its clause as `rel.take_away`, as
    mixed_add_sub.fdf5f89c does. *Test items drawn true* (item 75) include
    straight_test.4ed15c43 (`straight_test`, L-1). *A count of units in a larger
    unit is read as how many groups* even when the count makes exactly
    one (regroup_units.6a8fff74, item 71; L-2): the relation step stays and the
    quotient is `div.self`, with no method choice (item 75). **Kept:**
    "choose a side and divide" within the facts tests the side and
    recalls its partner (L-3): dividing within the facts is recalling the
    fact (`div.fact` is a recalled fact, item 28), so the route differs
    from "recall a times fact" in what is chosen first (a side, then its
    test), which is the option's point; the label stays the item 39
    wording. The product of the denominators stays a taught
    common denominator where neither is a multiple of the other (L-5;
    item 53): any common denominator gives an equal fraction, so the least
    is not required.

## Trace rework after review 18 (P step 2)

Review: `reviews/trace-review-18.md`.

77. **Rules from review 18.** *A missing part found within the facts poses
    subtract-or-recall wherever it is found* (M-2; withdraws the item 76
    reason). Subtraction is an unknown-addend problem as division is an
    unknown-factor problem, so a missing part is treated as item 73 treats a missing factor:
    the two keys stay apart (whether they are one recognition is not
    decidable from the bank, note 15 §7.8 table, and over-splitting is
    harmless, Theorem 2a), and the choice is posed wherever a missing
    part is found, not only after a clause: what each fraction is short
    of a whole, the counts of a mixed-number missing part (both routes),
    and the rest after adding the known parts of a missing-part clause
    (`missing_part_fact`). An amount left after taking away stays a
    subtraction. *Hundredths as tenths* (M-1): item 76's two methods run
    in reverse in `th_missing` (find the scale, 100 ÷ 10, and divide by
    it; or ten hundredths make a tenth). *A 0 left over is an input*
    (L-4; item 57): when nothing is left from the place above, the next
    place's count is `pv.count_units` of that 0 and the digit, so a
    remainder of 0 in the ones is produced by a step. *Place-by-place
    comparison of decimals is refused* (L-1; replaces the item 51
    reason): once both decimals are counts of one unit, comparing those
    counts goes place by place (`teacher.compare`), which is the same
    comparison, so no second method is written (item 89). **Kept:**
    the product of the denominators (L-2, item 76; judgment); a stated
    relation is checked by `test.relation` (L-5; item 92). L-3 (adding up a mixed missing addend) is answered by
    this item: recalling each count's addition fact is now traced.

## Trace rework after review 19 (P step 2)

Review: `reviews/trace-review-19.md`.

78. **Rules from review 19.** *Hundredths as tenths has its own key*
    (S-1): "ten hundredths make a tenth" is `pv.tenths_of`, the reverse
    of `pv.times10` ("each tenth is ten hundredths"), so each direction's
    tenths route is a recognition of its own, as the find-scale routes
    are (÷ and × by the scale). *No recall choice for + 0 or a number
    from itself* (M-1): `_missing_add` leaves out k = 0 and k = total,
    as `_missing_mul` leaves out × 1 and a number by itself (item 74).
    *A square found as the answer of `other_rectangle`* (M-2; settles
    items 63 and 67, superseding the item 72 sentence): a square's
    perimeter is 4 × its side wherever a square occurs (item 63), so a
    square answer is recognised by `geo.is_square`, then `geo.side_count`, and its perimeter is `rel.square_perimeter`, a product (item 79); the method chosen for the comparison applies to the given
    rectangle, which is never a square. *A whole written as parts is
    written once per denominator* in the "turn each into parts" routes
    and reused (L-2). **Kept:** a distance on a number line from its
    start (dec_plot.0a83b502 s13) is a difference found by subtracting, not a
    missing part (L-1, judgment): the learner takes the start away from
    the number, as item 36 traces it. A one-digit difference is its ones
    digit, with nothing to compose (L-3): a commit with one possible
    response carries no evidence (item 26), so `as_number` writes no step
    for it.

## Trace rework after review 20 (P step 2)

Review: `reviews/trace-review-20.md`.

79. **Rules from review 20.** *A rectangle found to be a square is its own
    recognition* (S-1): `geo.is_square` takes the length and width and,
    when they are equal, names the shape a square; `geo.side_count` stays
    the recall of a named shape's sides ("a square has 4 sides") and takes
    that name, as it does where an item names a square. The perimeter
    method's feature says it works for a rectangle, not "for both" (L-1).
    A whole written as parts is one helper (`whole_as`), once per
    denominator, in `mixed_sum_test` too (L-2). Instances follow their
    item descriptions: angle_measure.d88a9941 reads an obtuse angle, dec_plot.596af91b
    is a zoomed line from one tenth to the next (L-3, L-4). **Kept:**
    a number written into its place in an insertion is a new written
    number, charted when it is next compared (L-5, judgment; item 57).

## Trace rework after review 21 (P step 2)

Review: `reviews/trace-review-21.md`. The
review passed the bank; its Low findings were fixed before Split.

80. **Rules from review 21.** *A decimal already written in the unit it
    is counted in is read, not rescaled* (L-1): number-line labels in the
    number's own unit use `dec.read`; `dec.in_units` is bounded to a
    rescaling (1 is 10 tenths), so one recognition has one key (§7.15
    items 9, 10). *A chart a subtraction regrouped is written afresh at
    its next use* (L-2): the crossed-out digits are not reread. *Wholes
    first is refused in `frac_sum_test`* (L-3, §7.16 rule 11): the target
    is counted in parts, so a whole taken as 1 would be turned back into
    parts before the test, and the route saves nothing.

## Translation (P step 4): what it changed in the traces

Translation counts, at every commit, the responses the player could give
(note 15 §7.18 rule 8). A commit where every possible response is right
carries no evidence under any template, which LOG item 26 already
excluded for one-part answers. Three trace steps had that property; they
are no longer steps, and each change was made before the translation was
recorded.

81. **Forced placements are not steps** (§7.18 rule 8; LOG item 26). *The
    first item of an insertion starts the row as it stands*: any item can
    start it, so the placing has no wrong response. *The last card of a
    card puzzle goes in the last place with no step*: it is the only card
    left. The checks that let it go there stay. *Lining up reads which
    number comes next off the rankings* with its own key, `ord.next`. That
    is an inference from the rankings, and it differs from inserting a
    number among those already placed (`ord.place`, chosen by
    comparisons; §7.15 items 9, 10). The last number left is not a step.
    The answer statement's gesture is writing the parts in the answer
    boxes, one commit (the base keeps it, LOG item 26). `ans.state` occurs for answers of two or more parts and also for a
    one-part answer produced earlier in the trace (LOG item 26; review 22
    L-4). Its slot-fill is ineligible because one template serves every
    occurrence (rule 7d) and the multi-part answers need a field.

82. **What the parameter certificates found** (§7.18 rule 12). The
    certificates run every family's solver over the whole support of its
    draw. They found instances outside the bank where a trace could not
    be written, and each was fixed at its cause:
    - *A model is cut into at most 12 parts*: `equiv_numerator_model`
      drew models of up to 18 parts, beyond `cnt.parts`. Its draw is now
      bounded as `equiv_test_model`'s is.
    - *Mixed-number subtraction has a fraction to work*: two whole
      numbers (both remainders 0) are not a mixed-number problem, and the
      draws of `mixed_sub`, `mixed_missing` and `mixed_missing_eq` no
      longer make them.
    - *Another rectangle has no side of 1*: a side k with A ÷ k = 1 is
      the first route (1 by the area), not a second rectangle, so it is
      not offered twice. The recalled-fact route likewise needs both
      sides from 2 to 10.
    - *The half benchmark is offered only where each numerator can be
      doubled from memory* (`mul.double`'s bound, 12). Past that, the
      common denominator, which always works, compares the fractions.
    - *A number with one nonzero digit is its own expanded form*: a
      one-part answer (item 26), so the checker takes the number itself.
    - *Comparing place by place has no decision at the ones*: no place is
      left after it, so there is no choice to make (§7.15 item 13). The
      decision `cmp.decide_settled` now says only that the digits differ.
    - *A bound with more places than the cards can fill limits no place*:
      in `round_cards`, when the greatest number in the range has more
      places than there are cards, the trace counts the cards against
      those places and records that the upper bound no longer binds
      (`card.decide_high_free`) before placing the cards.

    Each family is certified over its whole support: by enumeration
    (`tools/certify.py`), or by proof over cells
    (`proofs/`, `tools/prove.py`) where the support is
    too large to enumerate.

83. **Θ contains every sampled problem** (§7.18 rule 12; note 15 §7.2).
    A family's Θ is the support of its draw over its parameters, and
    its parameters are the draw's arguments:
    - an argument whose default is None only pins a source's numbers
      inside the support;
    - any other argument is a parameter and is declared:
      `equiv_test` over 1, `model_product(_test)` unit fractions, and
      `from_words` 4 or 5 digits;
    - a declared range of a given describes the givens (`ranges`), and the
      certificate compares it with the support.

    The sampled problems estimate the target distribution, so each must
    be an instance of Θ. The certificates now check that each one is.
    That found draws narrower than the problems they sample. Each was
    widened to its declared range or to the sampled problem:

    | Family | Change | Sampled problem it now contains |
    |---|---|---|
    | `angle_sum` | the whole is drawn first, then cut | a pinned 142° in three parts |
    | `equiv_test` | denominators 2–12, not only multiples | 5/10 against 3/6 |
    | `frac_compare_test` | denominators 2–12 | 5/12 against 4/8 |
    | `frac_compare_half` | denominators 3–12 | 3/5 against 4/10 |
    | `closest_left` | each part up to half the goal | 252 and 155 of 750 |
    | angle families | a known part up to 10° short of the whole | 90° of 135° |
    | `angle_measure` | any whole degree | 22° |
    | decimal comparisons | a whole part from 0 to 9 | 1.32 against 1.23 |
    | `equation_div` | the letter b, besides n | b |
    | `equiv_numerator` | the declared denominators | 3/10 in hundredths |
    | `equiv_test_model` | models of up to 12 parts | 2/3 on 12 parts |
    | `frac_from_whole(_story)` | parts taken up to what leaves some of the whole | 5/8 and 1/8; 3/8 and 4/8 |
    | `mixed_sum_test` | 2 to 6 fractions, as declared | six sixths-fractions |
    | `mul_test` | a false statement off by 1, 10, 50 or 100 either way | a product off by 50 |
    | `prime_test` | n from 2, as declared | 7 |
    | `whole_times_test` | k up to 30 with k × a_n ≤ 81, as declared; a false statement may multiply the denominator too | 28 × 1/6; 5 × 3/4 against 15/20 |
    | `compare_whole_test`, `words_compare_test` | any two different numbers of the same number of digits, the place where they first differ drawn first | 369,254 against 368,459; 13,831 against 13,084 |

    Three descriptions overstated their draws and were corrected:
    `factors` n is 12 to 60, `div_place_test` a is at most 90,000, and
    `between_units` low is 1,500 to 8,900. After the wider draws, four
    more were set to their supports: `whole_times_test` a_d 3 to 12 and
    m 1 to 82, `mixed_missing_eq` d 3 to 10, `multiple_factor_test` m 4
    to 9 and b 24 to 60, and `other_rectangle` A 6 to 72.

    Those two supports are too large to enumerate and are certified by
    proof (`proofs/`). A sampled
    bank problem written from its item's description of a widened family is drawn again from the new draw.

    The wider draws reached three solver gaps, fixed at their causes:
    - *Comparing by the sizes of the parts* is offered with one numerator
      a multiple of the other only when the scale is found by dividing by
      at most 10. The learner divides by one digit (or 10). Past that, the
      common denominator compares them.
    - *The nearest option*: an option past 1,000 is compared place by
      place (item 51 bounds one-step comparisons at 1,000). An option
      equal to the number is not above it, so its distance is taken from
      the number, 0.
    - *Each choice of method is its own*: a trace that compares twice
      (`between_test`) chooses a method for each comparison. The choice
      made for the first was being forced on the second, where it need
      not apply.

## Translation rework after review 22 (P step 4)

Review: `reviews/trace-review-22.md`. It
failed the translation. Each finding was fixed at its cause.

84. **Response to review 22.**
    - *H-1, H-2 (Θ omits draw arguments; sampled problems outside it).*
      Θ is the support of the draw over its arguments, and every argument
      is either declared or a pin (LOG item 83). Every sampled problem
      must be an instance of Θ, and the certificates check it (TRANSLATE
      §4). The draws that were narrower were widened (LOG item 83).
    - *M-1 (the checker is under-tested; e ≤ 0 is not flagged).* Each
      certified instance must have its checker refuse at least one wrong
      answer near the right one. An e ≤ 0 is not a family failure:
      §7.18 rule 8 discards that template for that type, and the record
      uses the certified least, so the selection sees it. Route
      correspondence is gates G10 and G16, not the certificate; the
      certificate no longer claims it.
    - *M-2 (`ord.next` check vacuous).* `ord.next` and `ord.place` now
      check their inputs: `ord.next` that the number is below every
      number still left, `ord.place` that the comparisons place it.
    - *M-3 (`other_rectangle` divide route).* The routes offered are
      exactly the routes a trace takes for the instance; with one route
      there is no method step.
    - *M-4 (`name.periods` gap-drop with m = 1).* Kept, and the review's
      consequence is right: the certified least e of the gap-drop is 0,
      so rule 8 discards it for `name.periods`, and the record shows it.
      This is not item 81's case. Item 81 removes a step that has no
      wrong response under any gesture. Here the step (which words make
      the thousands period) is a real decision; only one template makes
      it forced for two-word names. A forced template is rule 8's case.
    - *M-5 (`prove.py` exactness and type set rest on sampling).* Each
      proof names its step types and any witnesses; the replays must
      reach exactly those types; a pair the proof does not bound must
      have the same least e in every replay of a cell; every bound is at
      least 0.5 (`proofs/README.md`).
    - *L-1 (tables narrower than claimed).* The tables were widened to
      the claims: 14,121 tuples, all accepted by the productions.
    - *L-2 (rounding).* e is floored to six places.
    - *L-3 (wrong feature).* The round-cards decision has its own key,
      `card.decide_places_free`, with its feature.
    - *L-4 (`ans.state` premise).* Corrected in item 81 and in the
      recorded reason.
    - *L-5 (restrictions).* A deliberate correction that loses part of a
      source's support is recorded as `restricted`, with what is lost and
      its mass (`mixed_sub`, `mixed_missing`, `equiv_numerator_model`).
    - *L-6 (a half benchmark withdrawn by a production bound).* Accepted
      as the review allows: the bound follows item 51.
    - *L-7.* Comments, wording, the ones-place decision in place-by-place
      comparison and the digest used for membership were fixed.

85. **Only irredundant methods are stored** (§7.16 rule 11; note 36 §1;
    note 56 §5 item 8). A route is irredundant: no proper part of its
    commits succeeds (note 36). Rule 11 asks that every stored trace be
    matched by a route. Compiling the bank found six problems with a
    method that contains every step of another: a first try above the
    range, then the number that is inside (three problems); a side that
    leaves some over, then a side that divides (one); and the cards tried
    in the order shown, meeting cards that do not fit (two). Dropping the
    failed try leaves the other method, which succeeds, so none of these
    is a route, and no item can pose them. They are not lesson variations
    either: a lesson poses an item, and the item's routes are its methods.
    So they are removed at their causes: the generators of the first two
    no longer write them, and every family's methods are now filtered to
    the irredundant ones (`catalog._admitted`, with the compiler's step
    ids). Item 49's rule that one route per family first chooses one that
    fails is struck. Two step types occurred only in those methods and are
    gone from the bank (`cnt.decide_try_again`, `card.decide_too_small`):
    211 atoms, 131 anchored by sampled problems. Review 23 H-1: `card.decide_too_small` still occurs in Θ, at instances now
    outside the bank until item 87 extends it. Where the order shown is irredundant
    (it does not contain a direct placement), it stays.

## Translation rework after review 23 (P step 4)

Review: `reviews/trace-review-23.md`. It
failed the translation on two high findings and two medium ones.

86. **Response to review 23.**
    - *H-1 (step types in Θ that no sampled problem shows).* Superseded by item 87: the bank is extended, the support is not
      narrowed. A step type
      gets a unit only from the sampled problems' worked solutions
      (rule 4 of `CLAUDE.md`; §7.3), and a template only from a unit's
      occurrences (§7.18 rule 7d). An instance whose worked solution uses
      another type cannot be posed. It is outside the item support Θ′,
      the instances where every predicate of the template holds
      (resolution §6, "Restriction of Θ"). The certificates now compute
      Θ′ and record the restricted scope, its lost cases and its mass
      under the draw's own distribution (each choice path's probability;
      draws no longer call `random()`, whose thresholds a path cannot
      know). `closest_left` is certified by proof, so its proof states
      Θ′ (no option above 1,000) and computes the lost mass exactly.
      Five families lose the instances that test 5 by the last digit,
      `round_cards` loses its tries of a card too small and its
      places-free decision (a third of its mass), and `closest_left` its
      option 1,050. `between_test`'s order coin now has ten branches, so
      its support is enumerated with a larger limit. The
      generated `dec_plot` problem was drawn again after the coin of
      its draw changed from `random()` to `randint`, and the new draw
      shows `dec.in_units` (212 atoms).
    - *H-2 (routes that skip a step still succeed).* Rule 1 of §7.18
      defines ✓_G as decoding the final response and checking the
      source claim *including required scored work*. The player commits
      every step (decision 2026-11-24): every step of the method is
      scored work. So a route succeeds when it completes a stored
      method with the answer accepted, and a route is irredundant when
      it contains no other method's steps (note 36 over this ✓_G),
      which is what `_admitted` and the compiler test. The record now
      states each family's success predicate (`success`). A failed try
      that the method itself prescribes (trying the cards from the
      largest down) is part of that method, and the item poses it.
    - *M-1 (`ord.place` cannot fail).* Its inputs are the item, the row
      so far and the comparisons; its result is the gap, counted from
      the row's start; it refuses comparisons that do not place the
      item, or that are false for whole numbers (`P._place_gap`).
    - *M-2 (changes without decision entries).* Recorded in
      the decisions log (removed 2026-12-08; see git history), 2026-11-26, "Grade 4 certificates: what the
      checks implement".
    - *L-1 (field counts).* `name.periods`' word-field's language is the
      name's own words; `ord.place`'s field writes the gap's number;
      `card.put` counts the cards shown and not yet placed, not the
      words of its reason. Its written single-step anchor shows one card,
      so the card-drop has no wrong response there (e = 0, rule 8) and
      `card.put` takes a number-field. The selection follows from the
      anchor as written by `construct.anchor_order`, which poses a step
      on its inputs alone.
    - *L-2 (exact values from replays).* A pair the proof says is fixed
      by the cell is evaluated at the cell's representative by the same
      count law, and every other replay must agree; the README says so.
    - *L-3 (declared ranges narrowed).* A declared range of a given is a
      description of the draw's support, not a parameter, and the
      sampled problems are all inside the support; a description that
      differs from the support is corrected to it. Restrictions of the
      source family are recorded only where a draw deliberately loses
      part of it (item 82).
    - *L-4 (`certified` while routes are pending).* The record says what
      the certificate covers: rule 12's items, with route conformance
      left to gates G10 and G16 at step 6.

## Translation rework after review 24 (P step 4)

Review: `reviews/trace-review-24.md`. It
failed the translation on one high finding and three medium ones.

87. **Response to review 24.**
    - *H-1 (the support narrowed instead of the bank extended).* Σ_D is
      the union of τ(q) over the whole support of D (note 15 §7.3), and
      step 1 draws the bank from D "extended by a generator". A step type
      the support uses and the items' problems do not show is therefore
      a gap in the bank. `tools/extend.py` runs the family's own draw from
      a fixed seed until an instance shows the type, and `tools/build.py`
      writes it into the bank as a generated problem
      (`domain/extend.json`). The certificates now fail on any such type
      and name the fix. Item 86's item support Θ′ is withdrawn.
    - *M-1 (the success predicate recorded only in the LOG).* Note 15
      §7.17 item 4 states the reading and the decisions log (removed 2026-12-08; see git history) records it.
    - *M-2 (decisions committed after the steps they settle).* The step
      written right after a decision, when it does not consume the
      decision's result, records the decision in `after`; the item
      compiler offers it only after the decision.
    - *M-3 (`card.put` cannot fail; a typed field).* `card.put` takes the
      cards not yet placed as inputs and gives the card and its place; its
      check refuses a card that is not among them or decisions that do not
      free the place. Its written anchor shows the cards, so the
      card-drop has evidence again.
    - *L-1.* `TRANSLATE.md` §4 is brought up to date.
    - *L-2.* The shadowed `in_scope` is gone with Θ′.
    - *L-3 (`ord.place` checks comparisons only for whole numbers).*
      It now checks them for any item it can read as a number: a whole
      number, a decimal or a fraction.
    - *L-4.* Restrictions are now only the three deliberate corrections
      of item 82, whose masses are stated in the catalogue.

## Every form under the current specifications (P step 1, 2026-12-02)

88. **The sample pools every administration under the current
    specifications** (note 39 S2; which forms were added is the sample
    stage's record). The bank holds 405 problems in 126 families (from 218
    in 108).
    - *Items mapped to families already built* (LOG item 4). Parts that
      ask the player to explain, critique or name a reason are folded into
      the part whose answer they justify, as before. Related-fact items are
      the quotient they ask for; a place where two decimals differ is their
      comparison (a place-by-place comparison step was refused in LOG
      items 51 and 77); a term asked for its definition is the family whose
      items use the term.
    - *New families* (`tools/catalog.py`, "families of the items added
      by the pooled sample"): compare_whole, compare_sum_group, add_then_div, add_sub_story, to_improper,
      to_mixed, mixed_add, mixed_add_story, hours_fraction, order_lengths,
      dec_order, order_fractions, from_expanded, whole_times_missing,
      equation_product, whole_minus_times, circle_degrees. Each takes its
      parameter ranges from its items
      (LOG item 83: Θ contains every sampled problem). A square's area
      is rect_area_units with equal sides: a family of its own
      made a containment cycle with rect_area_units in the DAG (§7.13
      item 2), since each executes the other's whole contract.
    - *Draws widened* where a new item falls outside its family's Θ
      (item 83): add_missing (3- or 4-digit sums), mul_1digit (2- to
      5-digit factors), div_word (3- or 4-digit dividends), round_test
      (to the nearest 10), from_words (4 to 6 digits), angle_missing,
      rect_area_units, decimal_test (0.3 written for 30/100),
      frac_compare_test (=), convert (yards), convert_compound (minutes
      and seconds), mul_then_group (a leftover dropped).
    - *Productions*: unit.factor and the conversion checker know yd→ft,
      ft→in and min→s; `eq.write_total` writes a product equation with its
      unknown total; fifteen checkers for the new families; port
      signatures for ord.place, rel.take_away, rel.join and
      rel.how_many_groups with clause inputs.
    - *Two fixes the new families showed.* An answer that is a relation
      sign, stated after the comparison's last decision, had no wrong
      response for the record to list; `tools/record.py` now offers the
      other two signs. In hours_fraction a quotient read off the division
      was added in place-value columns its digits do not occupy (note 79
      §1), which left `pv.all_zero` with an occurrence outside the chart;
      the sum now writes the part into the chart. whole_times_missing's
      prompt wrote its unknown as "?", which split it into three sentences
      (G11); it is written "□", as the other equations' unknowns are.
      circle_degrees has one possible problem, the bank's: `tools/pool.py`
      stopped with an error when no draw gave a problem not yet posed, and
      its worker pool then hung. A support the bank's problems exhaust now
      ends the pool with no further seeds, as an exhausted support does
      after some; a draw that gives nothing at all is still an error.
    - *What did not widen.* Note 128 §4's twelve steps are unchanged:
      none of the new items is solved through `other_rectangle`, and the
      others' inputs are fixed by their meaning (`pv.all_zero` reads only
      zeros, `pv.half_unit` a place's unit, `test.zero` a remainder under
      the divisor). The written anchor of `pv.term_thousands` now comes
      from digit_ratio.b6577297 (the first use in bank order, §7.3 step 4), whose
      form takes a digit and its place. Its pool had kept only tuples of
      that form, and fell from 30 to 8. The pool's tuples were restricted
      to the anchor's own arity (`tools/instances.py`), which note 77 rule
      3's Θ, every input tuple the bank shows, does not do; the pool now
      takes every form, each instance written in its own form. 30 written
      anchors' steps occur in more than one form; `pv.term_thousands` is
      back to 30, and 232 of 300 families hold 30 problems.

89. **The skill bag after an independent review** (2026-12-06; decision
    "Grade 4's skill bag rebuilt after an independent review").
    - *Method choices no learner can get wrong are not written*
      (`tools/build.py` `free_choices`, note 140): a pick among methods is
      kept only where the option it takes could be wrong. Every grade 4
      method choice offered only methods that work, so none is kept; the
      traces part at their first differing step.
    - *One schema, one step type* (P §7.3 "Ingredients"; replaces item 28's
      second method). Recalling `k × ? = total` takes the same inputs to the
      same result as `total ÷ k`, so it is `div.fact`; `k + ? = total` is
      `sub.fact`. An equation for a missing factor or part is one step in
      either form (`eq.write_quotient`, `eq.write_difference` accept both).
    - *No stated-method gates.* The 28 `@stated` realizations are removed:
      the stated method could not be checked at the end state. The bag
      keeps the methods that let every problem be solved with the fewest
      units, then steps (`dag.py` `choose_methods`, note 144); units only
      other methods use are not skills (dag.json's notes list them). No
      method is a skill (ruling 10; item 92).
    - *A relation read from quantities is its own step type.* `rel.*` and
      `geo.rect_sides` read a clause; the same names were also used for
      two numbers already found (units converted, a part of a turn, a
      tick's worth), where the check accepted any relation name. Those are
      now `qty.groups_total`, `qty.share`, `qty.how_many` and
      `geo.rect_sides_from` (`productions.py` `QTY_RELATION`; one schema,
      one type), and the clause steps' anchors pose a clause.
    - *No grain set by a standard.* `cmp.whole` (any two numbers up to
      1,000 in one step, kept because a grade 2 standard covers them) is
      removed: two digits are `cmp.digits`, anything larger goes by
      places (`teacher.compare`). Two standards citations in
      `productions.py` comments are removed. `tools/build.py` keeps one
      copy of a worked solution reached by unwritten choices and names
      the rest uniquely; `check.py` checks the published DAG only at the
      translate stage, since the units stage runs before the DAG is
      rebuilt.
    - *One step type per function on one kind of premise* (second
      review). `productions.canonical` names each step: a number times 1
      is `mul.one`, less itself `sub.self`, shared into itself or by 1
      `div.self` / `div.one`, an exact share `div.fact` (`div.qdigit`
      keeps the cases with some left), 0s added or taken
      `pv.bring_down` / `pv.all_zero`, a teen or more plus a digit
      `add.digit_on` (or `pv.combine` when the places differ), ÷ 10
      `pv.div10`; `pv.count_units` is `pv.compose`, `pv.tens` is
      `pv.tens_count`, `pv.tenths_of` is `pv.div10`, `sub.lend` is
      `cnt.prev`. The fact productions' bounds exclude those cases.
    - *Answers read off the row.* An order built by placing is wired to
      the placements that built it (`ans.state` waits on each
      `ord.place`).
    - *Where rounding applies is a step* (`pv.place_of_unit`: the place a
      unit names), P §7.15 item 6.
    - *No method from a source's wording.* frac_compare_half's source
      asks for "comparing each with 1/2"; its problems are written with
      every comparison method, and the bag keeps one.
    - `fac.is_prime` no longer calls 1 prime; anchors of
      `add.digit_on`, `ang.read`, `dec.read_model`, `eq.write_*`,
      `frac.whole_as`, `line.count_on`, `logic.and` and `unit.*` give
      reasons in the learner's terms; three family method texts no longer
      point at LOG items or name dropped routes; every node has a
      distinct title. The `@gate` realization of mixed_sum_test with no whole
      is removed: it was frac_sum_test.
    - *What crosses to the problem side.* A written anchor's family no
      longer carries `theta` (the bank's input tuples) in `families.json`.

90. **Where-steps** (2026-12-07; note 151 §4–5). Choosing a step's
    inputs is a skill of its own (ruling 10: the step a combination needs
    beyond its parts). The solution writer records it on every step whose
    inputs are not all whole givens: inside a taught method (`@taught` in
    `tools/teacher.py`) keyed by the method and its inputs as the
    method's text writes them; outside every method by the operation the
    choice is for (item 92 has the rules). Each is anchored by the step
    on the sampled work it came from, the earlier steps done (item 92
    gives the counts).

91. **The third independent review of the bag** (2026-12-07). Nine findings;
    what was done with each:
    - *Steps passable by copying an input.* A step whose result is its
      input on its whole domain, of the same sort and written nowhere new,
      is a reading (P §7.16 rule 9); a step that holds only on a law's
      special premise (× 1, + 0, a number less itself, same-size parts
      compared as their counts) is a step, since the premise is what the
      learner must know:
      a numerator read as a count of parts (`frac.unit_count`), counting
      ticks on to a count already found (`line.count_on`), one interval up
      a scale (`scale.one_interval`) and an angle's degrees read from its
      count of one-degree angles (`ang.count_degrees`) are no longer steps;
      their consumers take the value shown (P §7.16 rule 9 states the
      rule: the same value of the same sort, nowhere new). Writing a count
      of parts over their size (`frac.of_parts`) writes a fraction, another
      sort, and can be written upside down (4/3 for 3 fourths), so it is a
      unit (item 8).
      A whole as parts (`frac.whole_as`) gives the fraction d/d, not the
      d it is read from. A relation step (`rel.*`, and one read from two
      quantities, `qty.*`) gives the operation that finds its unknown
      before its quantities, since the quantities alone are the numbers
      copied out (`productions._matches`).
    - *Types re-typed by value bounds.* `productions.canonical` reads off
      values only a law's special premise and whether an addend is one
      digit; every other step keeps the move its writer named. "Each
      tenth is ten hundredths" and "ten hundredths make a tenth" are
      their own types (`pv.tenths_as_hundredths`,
      `pv.hundredths_as_tenths`, item 78); a count of tens as a number is
      `pv.term_tens`; `pv.times10` is gone.
    - *Nodes titled from families and anchored by sampled problems.* Every
      one-step atom's anchor poses its step alone, on the inputs it had on
      the sampled work it came from (`construct.anchor_order`, note 147
      C5), and a where-step's anchor is its step on that work with the
      earlier steps done (item 90). Both stay on the skill side: what
      crosses is the step's definition, never the anchor (`skills.json`;
      twelfth review: "written for its step" read as new inputs). A node is titled by its step's name.
    - *A declared family equivalence with a false reason.* Removed:
      under ruling 10 no family is a node.
    - *A sampled trace's chart crossing as a step's layout.* Grade 4 has
      no definitions hook; a step posed alone is laid out from its own
      inputs (note 79 §2.1).
    - *Typed bounds.* A division fact and a factor check are the inverse
      of the multiplication facts, whose factors are digits (divisor and
      quotient at most 9); a double is a fact when its number is a digit;
      dividing by ten has the subject's number range; the solution writer
      takes each fact's bounds from the production
      (`teacher.quotient`, `partner`, `divides`). A mixed number keeps
      its parts because no step of the method changes their size.
    - *Reasons that state only the arithmetic.* Facts in the shared
      helpers say what they combine (`add_any`, `sub_any`, `sub_many`,
      `add_many`, `multiply` and its partial products).
    - *`test.is_*` beside `test.relation`.* One step: item 92.
    - *No edges.* The where-steps are note 151's; the edges are read off
      every use of a skill (item 92, eleventh review). *All nodes
      provisional*: open, not accepted. No route search over the step
      library is built (`dag.py` ROUTES_SEARCHED), so each edge holds on
      the bank's methods only, and a method the solver does not write
      could remove one.

92. **The fourth to fifteenth independent reviews of the bag** (2026-12-07).
    What was done with each finding:
    - *Where-steps split by the values, by the code, or by the
      operation.* A choice a taught method makes is keyed by the method
      and its inputs as the method's text writes them,
      `aux:<method>:<inputs>` (note 151 §4 (a), replacing the layout
      positions of the fourth to eighth reviews: a set of positions could
      not say "this column" against "the next to the left", the operation
      added to the key for that split one choice wherever two steps take
      the same inputs, and positions named by the solver's functions
      split one rule by how the code was divided). A loop that goes round
      again makes the same call, the values never enter, and two steps
      the text sends the same inputs are one choice (the regroup decision
      and the subtraction; the carry decision, the ones kept and the tens
      carried). An operation whose form the values pick (compare, add,
      subtract, multiply, an exact quotient, a divisibility test;
      `@helper`) is one choice per call, whatever form the values give
      it; a family's text calls it so too (a count times its unit is a
      multiplication whether the unit is 1 or a thousand; a unit in a
      larger one, or a digit's value in two places, is an exact
      quotient). Names a method treats alike are declared as an exchange
      (`swap`), column adding and subtracting are one layout, and a row of
      digits read as one number is one rule in any method (`any:row`), in
      or out of a method. A choice no method makes is keyed by its
      operation (note 151 §4 (b)): a family is no taught method, and its
      inputs are the quantities the relation read from the story names,
      by one rule for every family. No choice is recorded where nothing
      can be chosen wrong: inputs that are all the givens (or, in a
      method, all its parameters), each whole; some of a method's
      parameters where every other way to take that many is the mirror;
      members of one list it is given; the result of the step just
      written; a step done on every part of a given in turn (every order
      passes, note 140). Inputs that are some of the givens, each whole
      (the cross product of two fractions' terms), are a choice (note 151
      §1; ninth review). A where-step's anchor is an occurrence that does
      the operation the choice is made for most often on the traces
      (tenth review: `divide:a` was anchored on a minority use), then one
      that does it in its own form, then one the method reached after
      making the same choice before (a later column), so wrong inputs are
      on the page; `skills.json` defines it by its key and
      the operation its anchor does (ninth review: the definitions had
      dropped it). Each choice has words in `names.json`, and its title is
      made from them (ninth review: titles called a column's sum "a
      digit").
    - *One move under two names.* `card.decide_low_binds` and
      `card.decide_high_binds` are one decision, `card.decide_binds`.
      `test.is_equal`, `test.is_less` and `test.is_greater` checked a
      relation the question states, so they are `test.relation` with the
      stated relation as a given (`stated`), replacing items 77 and 91's
      reason. A digit's value at a place is one step of two inputs, the
      count and the place, `pv.term`, whether the place is fixed or a
      step found it (replacing item 70's per-place terms): the place is
      an input (`place:k`), not part of the schema. "n thousand" is
      `name.thousand`. Counting
      back by one (`cnt.prev`) is one schema whatever the number's size
      (P §7.3).
    - *A multiplicative comparison read as equal groups.* "k times as
      many as a" is its own recognition, `rel.times_as_many`.
    - *A choice made silently.* Which fraction to rescale to a common
      denominator is a decision, `frac.decide_scale_first`, and which to
      scale to a common numerator is `frac.decide_num_scale_first`. The
      three-way choices of `frac.decide_same` and `frac.decide_num_same`
      have a feature that settles all three options.
    - *A where-step's definition carries no rule* (eighth review). The key
      names the taught method and its inputs as its text writes them, and
      the method's text crosses as code (procedure/tasks.md §3); the
      anchor poses the choice and its checker holds the rule on its
      instance.
    - *Every where-step has only its operation as a prerequisite* (eighth
      review). Replaced (eleventh and twelfth reviews): a choice a taught
      method's text fixes, like every skill, comes after what every use
      of it in the subject's solutions involves (note 156 §5).
    - *A containment cycle.* Multiplying tens by ones is the task of
      multiplying by one digit (`checkers.SAME_TASK`).
    - *Assumed structure.* `card.put`'s place is counted from the ones,
      for any number of cards; `geo.name_angle` is `geo.name_figure`.
    - *Sampled material on the problem side.* The families' checkers are
      in `checkers.py`, the families in `tools/catalog.py` (the ordering
      methods moved to `tools/teacher.py`), both excluded from the
      problem side (procedure/tasks.md §4); `names.json` holds no family,
      and `dag.json`'s notes count families without naming them. The
      digests in `skills.json` can be enumerated for small givens. Kept:
      any test that refuses a sampled problem answers whether a candidate
      is one, so enumerating candidates against it recovers small givens
      whatever form it takes (a digest, a yes-or-no tool); the digest is
      the least the problem side needs, and the brief forbids the
      enumeration (tasks.md §4).
    - *Problems added to the bank by hand* (ninth review). The gate
      realizations are gone: they were written for families as nodes,
      and no family is a node (ruling 10). Two problems drawn to show a
      step type that sampled problems now show are gone. Six stay, each
      showing a step type the family's support uses and no sampled
      problem shows (item 87: the bank is D extended by a generator, §7.3
      step 1). No generator is built for the families yet, so their
      givens are written in `extend.json`, and `tools/build.py` says so
      on each (eleventh review: the label said "drawn"). Five show
      `test.ends_0_or_5`, which the bag does not teach (another method of
      each problem needs fewer units); they stay because the method is in
      the families' support, and the choice between methods is the bag's
      to make on every method the support uses (note 144 §4).
    - *Reasons and titles.* Every one-step anchor's reason is in the
      learner's terms; a where-step's title names its method and the
      choice, from `names.json`'s `methods`.
    - *Steps passable by copying an input* (× 1, + 0, the same-size
      comparison, a number by itself). Kept: each holds only on a law's
      special premise (P §7.16 rule 9; item 91). That a problem of such a
      step can be passed by copying is the problem side's to rule out
      (its guess bound), not a reason to drop the skill.
    - *No node is a whole method.* Kept: a whole problem is a problem of
      the domain, and a combination is a skill only for the step it
      needs beyond its parts (ruling 10); in a taught method that is the
      choice of inputs, which the where-steps are.
    - *Tenth review.* A row read as one number outside every method was
      keyed by its operation; it is `any:row` wherever it is read. The
      two column methods brought a lone digit down by different text;
      they now make one call, one choice. Partial products took the
      factors in a fixed order; its names are an exchange (`swap`), so a
      digit of either factor is one choice. Kept, with reasons: a
      family's choices are pooled by operation (a family is no taught
      method; what varies between families is the relation the story
      names, which the `rel.*` recognitions are); a key depends on how
      the givens are laid out (note 151 §1: the layout is the problem's,
      and a choice is of what the page shows); the methods taught are the
      solver's (its text is the stated method, note 144 §4). Anchor
      reasons read mixed amounts as wholes and parts, and nine more
      one-step anchors give their reason in the learner's terms;
      `div.fact`, `sub.self` and `dec.in_units` are retitled.
    - *Eleventh review.* The edges were read off the problems written
      to pose each skill, which supply the work before it, so the graph
      depended on how a skill is presented (depth 1, against the locked
      "independent of how any skill is presented" and P §7.9 item 1 as
      §7.13 restricts it). `procedure/dag.py` now reads every
      skill's edges off its uses in the solutions of the problems that
      cover the subject (note 156 §5, fifteenth review: "Edges come from
      the same solutions"); the earlier choices on the steps a use reads
      count, and what the anchor poses beyond its skill is held before it
      is posed, not an edge. A choice no learner can get wrong is not
      written: every way to take its inputs from the page that the
      operation applies to gives the method's result (`tools/build.py`
      `no_rival`; the one picture on the page, a digit that becomes 0
      whichever is taken, the terms of a number in any order). A chart of
      a number is that number, so counting the places of one of two
      numbers compared is no choice however the chart came to be written.
      Which ways to take the inputs count as wrong is judged as the end
      state judges them: inputs the operation applies to that give
      another result (`productions.where_ok`); a where-step's checker
      compares the result. "Take one from" covers the places
      looked at on the way. *Twelfth review:* reading the ones digit to
      test 2, 5 or 10 is a taught method (`by_ones_digit`), so which digit
      is read is a choice (the method is not taught: another method of
      each problem needs fewer units); a where-step's anchor is, among the
      occurrences above, the one where the fewest other ways to take the
      inputs pass its checker (`split_anchor.passing`); either factor 1 is
      `mul.one`. *Sixteenth review:* a where-step's anchor is first the
      occurrence where the fewest other ways to take its inputs pass; the
      reason of the places decision says what each sign shows. The edge
      rule is open with the project lead (which problems "always" ranges
      over; note 156 §5 gives the reading in force). *Fourteenth review:* A choice is dropped only
      where no page that makes it leaves a rival (R2: the values never
      enter). Anchors are written so their operation is placed before
      them; one taken from a problem written to extend the bank says so;
      equation checkers accept every correct form (`productions.sum_forms`, `prod_forms`, shared by the step and family checkers since the sixteenth review), and a tie for closest
      passes either; "the story says" for a relation read. Kept: the
      method choice of two denominators (`common_scale:a_d,c_d`) beside
      the decision's choice outside every method (`aux:frac.decide_same`):
      one is the method's text, the other completes what the decision
      needs wherever it is made (note 151 §4 (a), (b)). *Thirteenth review:* a part of the result just written is
      chosen among its parts, so it is a where-step (the ones digit of a
      chart just written, one period of a number); `eq.write_*` accept
      the factors or addends in either order (`accepts`); × 0 and 0 ÷ k
      are their laws' own types (`mul.zero`, `div.zero`); a number ÷ 10
      with no 10 shown is `pv.tens_count`, and a power of ten in a smaller
      one is `pv.units_in` whichever name the text wrote; `chart.py` reads
      the current names; three titles. Kept: `pv.times_pow10` (a count
      times a place value a step found) beside `pv.term` (a count in the
      place it is written under): the place is a number in one and a
      heading in the other. A result-judged choice still passes some wrong
      inputs that give the same result (a comparison has three results);
      grouping problems until a guess passes at most MAX_GUESS is the
      problem side's (design A5), and the anchor is not posed. Titles of an operation's choice say "what to use";
      nine anchors' reasons now say what they show.
    The bag, on 364 problems: 223 skills (120 one-step, 103 where-steps,
    59 of them `aux:<operation>`) and 238 edges, 9 deep. Two unit sets
    of 223 tie on units; steps pick one (5,561 steps over the bank
    against 5,570; note 144 §4). Titles say what a skill covers (`sub.fact` is subtracting
    within the facts, not two digits; an operation called in any form is
    named generally, "multiply", from `names.json` `ops`).

93. **The route search on the bag** (2026-12-07; note 158, P §7.15 item 12).
    Its first run certified 127 of 223 nodes and reported 66 shortcuts and
    12 unsearched gates. Two were records: `teacher.partner` recorded a
    choice of operands where it read a quotient already found (it divides
    nothing there), and a division done by moving digits was not counted
    as a form of the division the choice was for. The 12 recognitions now
    list their results (`options`), and a yes or no no longer passes as the
    number 1 (`productions.same`). A shortcut is a route that passes every
    instance of the skill (its stored applications and declared domain)
    and is not the skill itself; a route that passes only some is held by
    the posing's group (note 136) and reported as `partial`, and one whose
    answer is made by moves from givens or held parts on every instance, or
    is one value on all of them (note 135), is the skill repeated (note 158
    §3, as the search's owner settled it). The anchor chooser
    (`tools/split_anchor.py`) takes, for every skill, the first stored
    occurrence in its order of preference whose anchor the search finds no
    shortcut for, under the units used with the skill and those the anchor
    does beyond it. Pictures given as lists showed their counts as numbers
    on the page; they are drawn now (`catalog.draw`: a shape is
    {parts, shaded}, a protractor reading {inner, outer}, two rays
    {rays}), with the productions and checkers that read them. Now 176
    nodes are certified, 27 searches stop at the limit, and 20 gates have a
    shortcut (`procedure/routes.json`, note 158 §4), all where-steps and
    picks judged on their own problem alone until their other occurrences
    are instances (note 158 §5).
    The bag is unchanged: 223 skills, 238 edges.
