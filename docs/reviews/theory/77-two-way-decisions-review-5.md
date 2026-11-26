# Theory review: note 77, a two-way test on one feature is one unit (review 5)

**Verdict: fail, one small finding.** Review 4's S1 to S3 are answered,
and rule 3's three steps are the right construction. Steps 2 and 3 now
branch on whether a production's bounds are finite, which nothing in the
declarations lets a function decide (T1). That is the same kind of gap
as review 2 N3, and it has a small fix. Reviewer: the thread that wrote
reviews 1 to 4, not note 77 (CLAUDE.md rule 3, workflow-correction.md
W8). Reviewed at `606d440`
([note 77](../../theory/77-two-way-decisions-are-one-unit-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- Rule 3 steps 1–3 and rule 4 against note 15 §7.3 step 4, §7.15 items 5
  and 13, §7.18 rule 12; note 38 C4; note 56; `procedure/construct.py`
  (`parse_token`, `port_table`: the port declaration as data);
  `content/grade4/procedure/productions.py` (`SORTS`, `PORTS`, the
  `in_bounds` predicates of `cnt.decide_keep` and
  `card.decide_places_free`).
- The two units' run over their bounds, by hand from the source.

## Review 4's findings

| Finding | Status | Where |
|---|---|---|
| S1 one outcome on the whole bank | Answered, except T1 | Steps 2 and 3. Checked: `cnt.decide_keep` (one or two signs) and `card.decide_places_free` (one sign) give both outcomes of their `run` over their `in_bounds`, so step 2 does give them a separating anchor |
| S2 step-1 count | Resolved | 4 pass, 6 move on |
| S3 proof certificates | Resolved | Step 1 applies where Θ is enumerated or the cells state the atoms; otherwise the construction moves on |

## Common-sense look

Unchanged from review 4: one lesson for carry and no carry, showing both
cases, is what a careful teacher does. Step 3 (a decision the whole
sampled domain answers one way is committed but is not its own lesson)
is also what a teacher does: no one gives a lesson on a choice that never
goes the other way.

## Finding

**T1 (finite bounds are not a declared, computable property). Must
fix.** Step 2 adds "every input within the production's bounds when
those bounds are finite", and step 3 applies "where the bounds are not
finite". A production's bounds are its `in_bounds` predicate, and no
function decides whether a predicate admits finitely many inputs, or
lists them. The port declaration does not say it either: both units
declare their ports as `word` and `word*` (any word, any number of them),
and grade 4 declares no `REFINE`. So, as written, `construct` cannot tell
which step applies, and cannot enumerate step 2's extra inputs. Make the
branch read a declaration, for example: a production may declare a
finite input domain as data (a list of input tuples, or ports whose
tokens are refined to listed values with bounded repetition, which
`parse_token` already parses), and `construct` refuses a declared domain
on which `in_bounds` or `run` fails. Step 2 uses the declared domain when
there is one; step 3 applies when there is none and the bank shows one
outcome. Then both steps compute on what is stored, as the note says, and
grade 4 declares the two units' sign domains as a chosen input.

## The rule after the fix

With T1, rules 1 to 5 can be adopted.
