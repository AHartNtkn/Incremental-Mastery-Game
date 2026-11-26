# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 9)

**Verdict: pass, with one correction.** DD1 is resolved. The scoring
after a wrong commit is now symmetric, it covers every wrong commit in a
test, and each worked case decodes as the rule says. One correction:
the note puts the grading on actual inputs in `blame.ts`, but the
session already grades each act on the current state. The work belongs
there, and the log then needs only the `unscored` mark (EE1). Reviewer:
the thread that wrote reviews 1 to 8, not note 79 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `eeacc63`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §2.2, "When the committed outcome is wrong", against the resolution
  of problem 38 §3 (any erroneous child return; graded, or an error
  state where a move is "unavailable or unscored");
  `content/grade4/TRANSLATE.md` §3; theory 69 §4 items 2–3;
  `productions.py` (`in_bounds` and `run` of `pv.ones`, `pv.tens`,
  `copy`, `add.fact`, `add.decide_carry`).
- `game/src/core/blame.ts` (`outcomeOf`: the AND of a unit's commit
  verdicts; success for all-right units in a failed gate; no commit
  means unobserved).
- `interfaces/src/engine/session.ts` `commit` (the verdict is
  `spec.verdict(this.state, m)`, computed before the move applies) and
  `types.ts` `LogEntry`.

## Review 8's finding

| Finding | Status | Where |
|---|---|---|
| DD1 asymmetric scoring; scoped to decisions | Resolved | §2.2, "The rule … for every context after a wrong commit in a test". Out of bounds is unscored (the converse of TRANSLATE.md §3). In bounds is graded both ways on actual inputs, so the record is unbiased. These are the two treatments the resolution of problem 38 §3 names, split by a computable predicate, `in_bounds`. Unavailable is correctly ruled out, since a refusal would leak |

The worked cases, checked against `run` and `in_bounds`:

- **Wrong "carry" on 7.** `pv.ones` and `pv.tens` on 7 are outside 10 to
  99, so both are unscored. The record shows one failure, the decision.
  Right.
- **Wrong "no carry" on 15.** `copy` on 15 gives 15, a success, and any
  other value is a failure. The trace's `pv.ones` is uncommitted and so
  unobserved. Right.
- **14 for 7 + 8.** `pv.ones` and `pv.tens` on 14 give 4 and 1, in
  bounds, so both are successes. `add.decide_carry` on 14 says "carry",
  a success if committed. `add.fact` fails and decides the item. Right.
- **Later columns** are graded on their actual inputs. The tens of
  47 + 38 after a wrong ones column now show as successes, which is the
  teacher's marking from review 8's common-sense look.

## Common-sense look

A teacher marking a test circles the first error and gives credit for
correct work on what the child wrote ("follow-through" marking). The
rule now records exactly that, and leaves out only acts that had no
right answer. 47 + 38 and 503 − 278 stay as reviews 6 and 7 found them,
shippable.

## Correction

**EE1 (where the grading on actual inputs happens).** The note asks
`blame.ts` to "grade acts after an error on their actual inputs" and the
log to "record each act's actual inputs so that blame can grade them".
The session already grades every act on the state it is made in:
`commit` computes `spec.verdict(this.state, m)` before the move applies,
and that state holds the player's actual products. So the grading on
actual inputs belongs in the item's verdict function, which today judges
against the alive method (theory 69 §4 item 2). It does not belong in
`blame.ts`, which has no productions and would need the `run`s
duplicated in the game. With that, the log needs one new field,
`unscored` (set by `in_bounds` on the actual inputs), and `blame.ts`
needs one change: skip unscored entries. Keep the owners as named, the
session tool for the verdict and the mark and the game tool for the
skip. The item's own pass or fail still comes from the family's
`success`, not from these step verdicts.

## The rule

§2.2 can be adopted, with EE1 applied when the session and game tools
take up the change.
