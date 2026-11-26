# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 7)

**Verdict: fail, one finding.** BB2 is resolved. The rows are now a
construction over Θ, the note's bank counts reproduce exactly, and
503 − 278 now looks the way a careful designer would draw it. BB1's
first half is resolved: the cell follows the committed outcome. The new
paragraph on erroneous test contexts grades every later act as wrong.
The game's blame rule turns each wrong commit into a failure for its own
unit, so one wrong carry decision is booked as failures of `pv.ones` and
`pv.tens` (or of `copy`), skills the child did not get wrong (CC1). One
correction (CC2). Reviewer: the thread that wrote reviews 1 to 6, not
note 79 (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at
`239d2ad`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §2.2 against note 15 §7.18 rules 7(c), 10 and 12; the resolution of
  problem 38 §3 (contexts "reached with an erroneous child return";
  "distinguish where a response is to be graded from an error state in
  which the move is unavailable or unscored"); theory 69 §4 items 2–3;
  `content/grade4/TRANSLATE.md` §3; `productions.py` (`pv.ones`,
  `pv.tens`: `in_bounds` 10 to 99).
- How a test's log becomes evidence: `interfaces/src/engine/session.ts`
  (every commit is logged with its unit and verdict) and
  `game/src/core/blame.ts` (`outcomeOf`, the provisional rule for the
  decision of 2026-11-24 "blame is attributed per skill through the call
  tree").
- By script on the bank at `239d2ad`: each board-type product with a
  computed place, keyed by (family, column, production, ordinal), and
  whether `pv.compose` reads it at every occurrence.
- 503 − 278 solved by `catalog.FAMILIES['sub_multi'].solve_all`.

## Review 6's findings

| Finding | Status | Where |
|---|---|---|
| BB1 the cell follows the trace after a wrong decision | Resolved for the display: the cell takes the committed outcome's gesture, and following the trace is ruled out by 7(c). The decoding added for erroneous contexts has its own defect (CC1) | §2.2, "When the committed outcome is wrong" |
| BB2 rows by production force needless working cells | Resolved | §2.2, "Rows computed over Θ". Reproduced: 503 board commits are read by `pv.compose`, 442 have a place, 374 under keys read at every occurrence, 68 under keys read only sometimes. The largest "sometimes" groups are the ones the note names (`other_rectangle` 16, `estimate_total` 12 plus 8 of other types, `closest_left` `sub.fact` 8). No `sub.fact` key in `sub_multi`, `add_missing`, `angle_equation_solve`, `dec_closest` or `dec_plot` is read only sometimes |

## Common-sense look, 503 − 278

The taught trace is: split both numbers; "regroup" in the ones; look
left past the 0; take one from the hundreds (5 → 4); the tens become 10,
then lend on (10 → 9); the ones become 13; then 13 − 8, 9 − 7 and 4 − 2,
read off as 225. Under the revised rows, every `sub.fact` key in
`sub_multi` is read by `pv.compose`, so the three differences go
straight to the answer row. There is no working cell and no bring-down.
The regroup row shows 4 over the hundreds, 10 then 9 over the tens and
13 over the ones, from the 0–19 tray. That is the page a child writes by
hand: crossings-out above, differences below. The three needless copies
that failed review 6's look are gone. **Shippable.**

47 + 38 is unchanged and still shippable. The tens sum 8 stays in the
working row and is brought down, because in `add_multi` a column's sum
is read by `pv.compose` only when the column does not carry.

## Findings

**CC1 (later acts in a wrong-outcome test are blamed on the wrong
units). Must fix.** The note decodes acts after a wrong decision as
wrong products: a tile on the answer cell after a wrong "carry" on 7 is
`pv.ones` on 7, "accepted … and decodes to a wrong product"; the tile on
the carry cell is `pv.tens` on 7, "decoded the same way"; and dragging
15 down after a wrong "no carry" is a `copy` act that "fails". The note
says these "add failures to their own steps' records but cannot change
the item's verdict". The verdict is right, but the records do matter.
`blame.ts` turns a failed test into per-unit outcomes: "failure on each
unit that committed a wrong move". So a child who misjudges one carry
and then writes 7 and carries 0, which is exactly right for 7, is
recorded as failing `pv.ones` and `pv.tens` as well as the decision. The
memory model then schedules review of two skills the child showed no
error in. Three things are wrong:

1. **There is nothing to be right about.** On 7, `pv.ones` and `pv.tens`
   are out of bounds, so no response is correct. TRANSLATE.md §3 drops
   a commit where every response is right because it carries no
   evidence. A commit where no response is right carries none either.
2. **The resolution of problem 38 §3 asks for the distinction this
   skips:** a context reached with an erroneous child return is either
   graded, or an error state in which the move is "unavailable or
   unscored". The note picks "available" (a refusal would leak, which is
   right) but never picks "unscored". Available and unscored is the
   option that neither leaks nor misattributes.
3. **Theory 69 §4 item 2 is not the governing case.** "Production-correct
   but on no alive method is wrong" is T3's untraced method: the player
   chose another route. Here the route died because of an earlier wrong
   child return, which is the case the resolution of problem 38 §3 names.
   Dragging 15 down is `copy` done right on what the player was given.

The fix is to say which acts in a wrong-outcome context are scored. One
computable form: after a committed wrong outcome, an act is logged and
counts toward the item, but it is unscored for its unit when its inputs
are out of its production's bounds or when it is production-correct on
its actual inputs. Only a production-wrong act in bounds is a unit
failure. The decision unit carries the item's failure. If this needs the
log to mark entries as unscored, name it as a change to `session.ts` and
`blame.ts` for their owners. Separately, the trace's `pv.ones` step is
never committed in the wrong "no carry" case, so `blame.ts` treats it as
unobserved, not failed. "The answer digit's step fails" should say which
commit fails, if any.

**CC2 (who records the rows, and which working products need `copy`).
Correction.**
- The rows are "a construction, like the counts below". But only the
  counts bullet says who computes them: certify for an enumerated
  certificate, the proof's cells for a proof certificate, a grade4-tools
  change. Say the same for the row of each key, since a proof
  certificate's replay has to refuse an instance whose product lands in
  a row the cells did not state.
- "Otherwise the working row … only for these is `copy` … the missing
  step" puts in the working row the keys `pv.compose` never reads
  (`round_cards`' `sub.fact`, 0 of 10 read, and the remainders in the
  division families). Those are not answer digits, so they need no
  `copy`. The missing `copy` belongs to an occurrence `pv.compose`
  reads, under a key it reads only sometimes.

## The rule after the fix

With CC1 settled, §2.2's rows, counts, gestures and leak argument can be
adopted.
