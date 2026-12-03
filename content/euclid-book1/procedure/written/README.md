# The game's Book I problems

Each skill's problems are a finite, complete set that we have looked at,
one by one, before release (P.md "A skill's problems"). How a set is made is up to
us; any tool may help. Sampled exam items (`bank/`) are examined only to find
skills and are never posed (P §7.18 rule 12).

- `<family>.json`: `[{"params": {...}, "why": "..."}]`, the problems the game
  poses for the family's skill: the figure, in the family's declared
  parameters (`domain/families.json`), and why it is in the set (for
  example, a case of the figure the others do not show). `tools/pool.py`
  writes their worked solutions with the family's solver and checks them as
  the bank's are; a problem it refuses is replaced.

A pool holding fewer than POOL_PROBLEMS problems is reported short by `tools/pool.py`.
