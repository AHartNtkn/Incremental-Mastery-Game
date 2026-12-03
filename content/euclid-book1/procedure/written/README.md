# Problems written by hand

Every stored Book I problem is a sampled exam item (its figure, which the
source does not give, chosen by hand in `tools/bank_params.json`) or a problem
written here by hand, one at a time, as a problem of its family's skill, with
a line saying why it is in the set (CLAUDE.md ruling 3; decision 2026-12-03
"No stored problem is made by a program"). Nothing in this folder is written
by a program.

- `<family>.json`: `[{"params": {...}, "why": "..."}]`, the family's pool,
  the problems the game poses for the skill (sampled problems are examined
  only to find skills and are never posed, P §7.18 rule 12): the figure the writer chose, in the family's
  declared parameters (`domain/families.json`), and why it is in the set
  (for example, a case of the figure the others do not show). `tools/pool.py`
  writes its worked solutions with the family's solver and checks them as the
  bank's are; a problem it refuses is rewritten by hand.

A pool holding fewer than 30 written problems is reported short by `tools/pool.py`;
it is filled by writing problems here, never by a program.
