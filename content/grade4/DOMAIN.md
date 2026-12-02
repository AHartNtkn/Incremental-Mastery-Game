# 4th-grade domain: where the sample problems come from

2026-11-25. The first input of the 4th-grade restart (the earlier DAG was
deleted to start over). It applies
[note 39](../../docs/theory/39-sampling-the-domain.md) (rules
S1–S5) to the prototype's content decision of 2026-11-24 ("4th-grade math,
the simulator's toy-graph slice"). The bank itself (procedure P step 1) is
pending. Translation of its sampled families follows the
[resolution of problem 38](../../docs/theory/archive/38-hands-on-task-answer.md).

## Sources (S1, S2)

Two state end-of-grade tests that publish, every year, released items and
a table of every operational item with its standard. Both are aligned to
frameworks built on the Common Core grade-4 standards, so their tags use
the same numbering.

| Source | Administrations | What each year gives | Licence |
|---|---|---|---|
| Massachusetts MCAS, grade 4 mathematics ([releases](https://www.doe.mass.edu/mcas/release.html)) | 2018, 2019, 2021–2026 (Massachusetts Curriculum Framework, 2017; no test in 2020). 2018 and 2019 are read from Rhode Island's release of the same form (RICAS), since Massachusetts no longer posts them | All 40 operational items: reporting category, standard, item type, one-line description; about half released in full with answer keys | "Permission is hereby granted to copy for non-commercial educational purposes" (from each release document) |
| New York State Testing Program, grade 4 mathematics ([releases](https://www.nysedregents.org/ei/ei-math.html)) | 2023–2026 (Next Generation Learning Standards, first tested in 2023) | Released items (about 28 to 38 a year) with a map: type, key, credits, standard, and the share of students who answered correctly | Copyright NYSED; no general reproduction grant found |

Considered and not used as the sample:

- *Curricula and textbooks* (open ones included): practice material, so a
  biased estimator of the target (S1). They can still be read for nothing:
  traces are written in P step 2, not taken from a book.
- *NAEP grade 4*: a national survey whose framework is not written to one
  grade's standards; its items are tagged to its own objectives, not to
  the grade-4 standards, so the slice filter (S3) has nothing to filter on.
- *Smarter Balanced*: publishes sample and practice items, not operational
  forms with a full item table.

Because of the licences, the repository stores no item text from either
source: each item is a row with its reference, and each in-scope item a
family written in our own words (S4).

## Scope (S3)

The slice is the 22 topics of `sim/mastery_sim.py`. Written once as
publishers' tags (grade-4 standards), whole standards only:

| Slice topics | Standards kept |
|---|---|
| place_value | 4.NBT.1, 4.NBT.2 |
| rounding | 4.NBT.3 |
| add_multi, sub_multi | 4.NBT.4 |
| mult_1digit, mult_2digit | 4.NBT.5 |
| div_remainder, long_division | 4.NBT.6 |
| factors | 4.OA.4 |
| word_problems | 4.OA.3 |
| equiv_fractions, compare_frac | 4.NF.1, 4.NF.2 |
| add_frac_like, mixed_numbers | 4.NF.3 |
| frac_times_whole | 4.NF.4 |
| decimals, compare_dec | 4.NF.5, 4.NF.6, 4.NF.7 |
| area_perimeter | 4.MD.3 |
| angles | 4.MD.5, 4.MD.6, 4.MD.7 |
| unit_conversion | 4.MD.1 |
| mult_facts, div_facts | none: these are grade-3 standards, and no grade-4 item is a bare fact. They enter D only as steps inside the items above |

Dropped: 4.OA.1, 4.OA.2, 4.OA.5, 4.MD.2, 4.MD.4, 4.G.1–3.

Two consequences of keeping whole standards, both required by S3:
4.NBT.2 brings in expanded form and number names, and 4.OA.4 brings in
prime and composite numbers. The deleted run had left those out by name.

S2 pools every administration under the current specifications: eight
MCAS forms and four New York releases, 442 items, of which 313 fall in
the slice (360 rows once constructed-response parts are split, LOG item
3). `procedure/domain/items.csv` holds the exact rows; LOG item 88 records
how the 2018–2023 forms were added.

## What the bank will store (S4, S5)

`content/grade4/procedure/domain/` (when P step 1 runs), in the layout
`procedure/check.py` checks (see `procedure/README.md`): `sources.csv` (one
row per source and year), `items.csv` (source, year, item number, standard,
type, `in_scope`, key, publisher's percent correct where given, `family`)
and `families.json` (each family's id, givens, requested result, parameter
ranges and generator constraints, and checker, in our own words), with
`families.md` as its prose companion. Answer options and other scoring
formats are recorded on the item row only (S5); the family is the problem.

The base (the step types a 4th grader already performs reliably, note 15
§7.3) is a separate input, still to be declared for the restart.
