# 4th-grade domain: where the sample problems come from

2026-11-25. The first input of the 4th-grade restart (the earlier DAG was
deleted to start over). It applies
[note 39](../../docs/theory/39-sampling-the-domain.md) (rules
S1–S5) to the prototype's content decision of 2026-11-24 ("4th-grade math"). The bank itself (procedure P step 1) is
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
- *NAEP grade 4*: left out under the earlier S3 only because its tags did
  not match the grade-4 standards the filter read. Under the current S3
  that reason is gone; whether its released grade 4 items enter is S1 and
  S2's question (is it an instrument built to sample grade 4 mathematics,
  with operational forms), not yet settled.
- *Smarter Balanced*: publishes sample and practice items, not operational
  forms with a full item table.

Because of the licences, the repository stores no item text from either
source: each item is a row with its reference, and each in-scope item a
family written in our own words (S4).

## Scope (S3)

The goal is grade 4 mathematics (Anthony, 11-24 19:55), and the pooled
grade 4 forms are instruments built to sample it, so every operational
item of every pooled form is in D (note 39 S3, rewritten 2026-12-02 under
design A6). No standard or tag decides an item's scope; the `standard`
column of `items.csv` is the source's record and nothing reads it.

S2 pools every administration under the current specifications: eight
MCAS forms and four New York releases, 442 items (489 rows once
constructed-response parts are split). `procedure/domain/items.csv` holds
the exact rows; LOG item 88 records how the 2018–2023 forms were added.

**Not yet in line.** The bank was built under the earlier S3, which kept
only the items tagged with the standards matching the old simulator's 22
topics: 360 rows are `in_scope = yes`, and 129 rows (tagged 4.G, 4.OA.A,
4.OA.C, 4.MD.A/B and some New York items) are `no`. Under the current S3
those 129 are in D and need families and traces before `in_scope` is set
for them (`procedure/check.py` requires a family and a trace for each
in-scope row).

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
