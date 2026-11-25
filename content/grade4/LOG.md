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
   taken as a rounding test); MCAS-2024-34 (addition and subtraction of
   mixed numbers in a word problem, one answer, taken as addition);
   MCAS-2024-22 (an equivalent fraction with a given denominator).
6. **A requested form.** Grade 4 does not require lowest terms, so
   fraction answers keep the denominator their method produces. Where an
   item asks for an improper fraction (NYSTP-2026-30), the family asks for
   one; where it asks for a mixed number, the family does.
7. **"Closest to"** in NYSTP-2026-19 is the option format around an exact
   two-step subtraction; the family is the subtraction (S5).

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
13. **Grain to put to the trace review.** Productions whose grain a
    reviewer should test against "a learner does it in one step" (§7.3):
    `card.greatest`/`card.least` (choosing a card for a place under
    rounding bounds), `name.read` (reading the name of a number up to 999),
    `rnd.up`/`rnd.down`, `dec.hundredths`, `unit.factor`, `pv.combine`.
