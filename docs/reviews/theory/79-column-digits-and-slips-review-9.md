# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 9)

**Verdict: pass, with one correction.** DD1 is resolved. The scoring
after a wrong commit is now symmetric, it covers every wrong commit in a
test, and each worked case decodes as the rule says. The tools paragraph
now puts the grading in the session, where it belongs. Its last
addition, a table of bounds and `run` over "finite" inputs, is finite
only where every input reaches the act by a drag. Where a typed product
feeds a later act, the inputs are a field's language, and the table
cannot be listed (EE1). That concerns how the tools get the predicate,
not the rule, and the note's fallback is safe until then. Reviewer: the
thread that wrote reviews 1 to 8, not note 79 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `a3a1077`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)),
which adds two commits to `eeacc63` (the session grades and sets
`unscored`; the bounds table). No tool records reviews of theory notes,
so this file is the record.

## What was checked against what

- §2.2, "When the committed outcome is wrong", against the resolution
  of problem 38 §3 (any erroneous child return; graded, or an error
  state where a move is "unavailable or unscored");
  `content/grade4/TRANSLATE.md` §3 and its field templates; theory 69
  §4 items 2–3; `productions.py` (`in_bounds` and `run` of `pv.ones`,
  `pv.tens`, `copy`, `add.fact`, `add.decide_carry`).
- `game/src/core/blame.ts` (`outcomeOf`: the AND of a unit's commit
  verdicts; success for all-right units in a failed gate; no commit
  means unobserved).
- `interfaces/src/engine/session.ts` `commit` (the verdict is
  `spec.verdict(this.state, m)`, computed on the state the act is made
  in) and `types.ts` `LogEntry`.
- By script on the bank: every step input that is the product of a type
  whose mode is entry (`translation.json`), by template.

## Review 8's finding

| Finding | Status | Where |
|---|---|---|
| DD1 asymmetric scoring; scoped to decisions | Resolved | §2.2, "The rule … for every context after a wrong commit in a test". Out of bounds is unscored (the converse of TRANSLATE.md §3). In bounds is graded both ways on the actual inputs, so the record is unbiased. These are the two treatments the resolution of problem 38 §3 names, split by a computable predicate, `in_bounds`. "Unavailable" is rightly ruled out, because a refusal would leak |

The worked cases, checked against `run` and `in_bounds`:

- **Wrong "carry" on 7.** `pv.ones` and `pv.tens` on 7 are outside 10
  to 99, so both are unscored. The record shows one failure, the
  decision. Right.
- **Wrong "no carry" on 15.** `copy` on 15 gives 15, a success, and any
  other value is a failure. The trace's `pv.ones` is never committed,
  so it is unobserved. Right.
- **14 for 7 + 8.** `pv.ones` and `pv.tens` on 14 give 4 and 1, in
  bounds, so both are successes. `add.decide_carry` on 14 says "carry",
  a success if committed. `add.fact` fails and decides the item. Right.
- **Later columns** are graded on their actual inputs. The tens of
  47 + 38 after a wrong ones column now show as successes, which is the
  teacher's marking from review 8's common-sense look.

**The tools.** The session grades each act on its actual inputs and
sets `unscored`. `blame.ts` only skips those entries, and it already
ANDs verdicts and credits units that were right throughout a failed
gate. That is the minimal change, and it is owned by the session and
game tools as the note says. The fallback holds: until the compiler
offers every legal binding (theory 69 §4), an act's inputs are the trace
step's, so `unscored` is false and nothing changes.

## Common-sense look

A teacher marking a test circles the first error and gives credit for
correct work on what the child wrote ("follow-through" marking). The
rule now records exactly that, and leaves out only acts that had no
right answer. 47 + 38 and 503 − 278 stay as reviews 6 and 7 found them,
shippable.

## Correction

**EE1 (the bounds table is finite only for drag-carried inputs).** The
note says "on an item the inputs an act can take are finite: given
values, and the values of the item's trays and boards, which are R_T
sets". So the record stage tabulates `in_bounds` and `run` over them.
That leaves out typed products. A field accepts anything its registered
language expresses (the resolution of problem 38 §3), and a number-field
accepts any number. Once offers come from every legal binding, a wrong
typed value is a visible product that a later act can bind. On the bank,
products of entry-mode types are inputs of later steps 1,939 times in 79
families, not counting `pv.split`'s chart-field. By template: relation-
field 823, number-field 725, count-unit-field 162, pair-field 134,
fraction-field 67, others 28. The most common consumers are `pv.split`
227, `ans.state` 147, `add.fact` 126 and `mul.fact` 123. For those
inputs no finite table decides `in_bounds`, and an input missing from
the table cannot be defaulted either way: an in-bounds wrong value would
be wrongly unscored, and an out-of-bounds one wrongly graded. Say that
the table covers drag-carried inputs only. For an act that can bind a
typed product, the session needs `in_bounds` and `run` as code, for
example generated from `productions.py` for the item compiler (a
grade4-tools and item-compiler change). The other option is a declared
bound on each field's language (rule 6) that makes the table finite.
Until one exists, those acts keep the note's fallback.

## The rule

§2.2 can be adopted, with EE1 applied when the session, game, record and
compiler tools take up the change.
