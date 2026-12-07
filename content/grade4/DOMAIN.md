# 4th-grade domain: what the skill side reads

D is grade 4 mathematics in the part the demo covers: asked "Should the
grade 4 demo cover all of grade 4 math?", the project lead chose "Keep the
current part" (12-02 16:58): "The grade 4 choice comes from me feeling its
adequate in size. If this was intended for real release, I would have
picked the other option." The sample stage (`procedure/tasks.md` row 1)
samples D and writes all of it that the skill side reads into
`procedure/domain/statements.json`; its sources, scope and calls are its
own record (`procedure/domain/README.md` and `LOG.md` there), which the
skill side never opens (`procedure/tasks.md` row 2).

## What `statements.json` holds

One entry per sampled problem: `id` (its family and a digest of its
givens), `family`, `givens` (the problem's numbers and the other inputs
its family declares) and `weight` (the item parts that pose it, an item of
several parts sharing its one part among them, note 39 S4). The weights
are D's frequencies. Nothing in an entry, its id or the order of the file
says where a problem was found.

## The families (S4, S5)

`procedure/families.json` holds each family's id, givens, requested result
and checker, in our own words, with `procedure/families.md` as its prose
companion; both are written by `procedure/tools/build.py` from the taught
methods (`procedure/tools/catalog.py`). A family is the problem, never a
source's format.

The base (the step types a 4th grader already performs reliably, note 15
§7.3) is declared in `procedure/productions.py`.
