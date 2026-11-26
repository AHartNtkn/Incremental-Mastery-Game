# Theory review: note 77, a two-way test on one feature is one unit (review 6)

**Verdict: pass.** Review 5's T1 is answered. Rule 3 now chooses between
steps 2 and 3 by reading a declaration (a `choose` production's optional
`domain`, a finite list of input tuples), not by asking whether a
predicate is finite. `construct` refuses a declared domain that
`in_bounds` or `run` fails on, or that leaves out an outcome the bank
shows. That check runs on stored data and always finishes. The note can
be adopted: rules 1 to 5 as written, with §7.15 item 13's pointer and
§7.17's record (rule 5). Reviewer: the thread that wrote reviews 1 to 5,
not note 77 (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at
`028f9fa`
([note 77](../../theory/77-two-way-decisions-are-one-unit-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked

- Rule 3 (steps 1 to 3 and the declared domain) and the §5 refusals,
  against note 15 §7.3 step 4, §7.15 items 5 and 13, §7.18 rule 12, note
  38 C4, note 56, and `procedure/construct.py` (`parse_token`,
  `port_table`).
- The two units that show one outcome on the bank:
  - `cnt.decide_keep`, declared domain of one or two signs from
    {<, =, >}: 12 tuples, all in its `in_bounds`. Its `run` gives "keep
    it" on (<) and (>, <), and "try another" on the rest.
  - `card.decide_places_free`, declared domain {<, =, >}: "no longer
    binds" on <, "still binds" otherwise.

  So both units get a separating anchor under step 2.

## Common-sense look

A designer would ship this. Carry and no carry are taught as one lesson
that shows both cases. The lesson's anchor makes the learner meet both.
A decision that the whole domain answers one way is not given a lesson
of its own.

## What adoption leaves to others

- The `construct` refusals and `anchor_order`'s steps 1 to 3 are a
  procedure-p change, made through `docs/workflow-correction.md` with a
  decision that licenses `procedure/construct.py`.
- Grade 4's changes are inputs for grade4-tools: drop `picks` from the
  decision productions, merge each group into one production, and
  declare the two sign domains.
- The residual stands as the note states it. A computed decision written
  as a `check` falls outside rule 1, and only the trace review catches
  it.
