# Grade 4 domain: the sample stage's record

The sample stage's document (`procedure/tasks.md` row 1): where grade 4's
sampled problems come from and which items are in scope. The skill side
never opens this folder except `statements.json` (`procedure/tasks.md`
§4); what it reads of the domain is described in
[`DOMAIN.md`](../../DOMAIN.md). The sample stage's judgment calls are in
[`LOG.md`](LOG.md).

2026-11-25. It applies
[note 39](../../../../docs/theory/39-sampling-the-domain.md) (rules S1–S5)
to the prototype's content decision of 2026-11-24 ("4th-grade math").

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
- *NAEP grade 4*: not used. The demo's scope is the part already built
  (the project lead, 12-02 16:58), so no further instrument is sampled for it.
- *Smarter Balanced*: publishes sample and practice items, not operational
  forms with a full item table.

Because of the licences, the repository stores no item text from either
source: each item is a row with its reference, and each in-scope item a
family written in our own words (S4).

## Scope (S3)

The goal is the grade 4 demo as built: asked "Should the grade 4 demo cover
all of grade 4 math?", the project lead chose "Keep the current part" (12-02 16:58):
"The grade 4 choice comes from me feeling its adequate in size. If this
was intended for real release, I would have picked the other option."
So D is the 360 rows of `items.csv` with `in_scope = yes`;
the other 129 rows stay out by his choice of goal, not by their tags. No
standard or tag decides an item's scope (note 39 S3, design A6); the
`standard` column is the source's record and nothing reads it.

S2 pools every administration under the current specifications: eight
MCAS forms and four New York releases, 442 items (489 rows once
constructed-response parts are split). [`LOG.md`](LOG.md) item 88 records how the
2018–2023 forms were added.

## What is stored (S4, S5)

- `sources.csv` (one row per source and year) and `items.csv` (source,
  year, item number, standard, type, `in_scope`, key, publisher's percent
  correct where given, `family`), written once from the publishers'
  tables. Answer options and other scoring formats are recorded on the
  item row only (S5); the family is the problem.
- `mapping.py`: each in-scope item part's family and, where the release
  shows them, its numbers; `transcribed.json`: the numbers of the items
  whose release does not show them, written from the item's description.
- `statements.py` writes `statements.json` from these, all the skill side
  reads of the domain (`procedure/tasks.md` row 2): each sampled problem's
  id, family, givens and weight. The id is the family and a digest of the
  givens, so it carries nothing of the item's source, year or number; item
  parts that pose the same problem are one problem with their weights
  summed; whether its numbers were released or transcribed stays here.
