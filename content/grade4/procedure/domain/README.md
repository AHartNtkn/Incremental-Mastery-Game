# Grade 4 sample: sources and scope

This folder is the collecting job's record (procedure/tasks.md, job 1). The skill side reads only `statements.json` from it (see `../../DOMAIN.md`).

**Sources.** Two state end-of-grade tests that publish released items and a table of every item with its standard each year: Massachusetts MCAS grade 4 mathematics (2018, 2019 and 2021–2026; 2018 and 2019 read from Rhode Island's release of the same forms) and the New York State Testing Program grade 4 mathematics (2023–2026). Neither source grants reproduction, so no item text is stored: each item is a row with its reference, and each item in scope is a family written in our own words.

**Scope.** The demo covers part of grade 4 (design.md, "The demo and the release"). The items in scope are the rows of `items.csv` marked `in_scope = yes`. No standard or tag decides scope; the `standard` column is the source's record and nothing reads it.

**Files.**

- `sources.csv`, one row per source and year, and `items.csv`, one row per item part: source, year, item number, standard, type, scope, key, percent correct where given, and family. Answer options and other scoring formats stay on the item row; the family is the problem.
- `mapping.py`: each item part's family and, where the release shows them, its numbers. `transcribed.json`: the numbers of items whose release doesn't show them, written from the item's description.
- `statements.py` writes `statements.json`: each problem's id, family, numbers and weight. The id is the family and a digest of the numbers, so it carries nothing of the item's source, year or number. Item parts that pose the same problem are one problem with their weights summed.
