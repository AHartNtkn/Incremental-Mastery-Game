# Theory review: note 80, one tray or a board per type (review 2)

**Verdict: fail, two findings and two corrections.** GG1, GG3 and GG4
are resolved. GG2 is answered with a proposed rule 6 and its
n_t + r > 11 threshold, and the arithmetic is right. But the threshold
is an expected time, while rule 6 claims dominance at every commit
(HH1). Rule 6 is also symmetric, and applied as rule 11 applies it,
jointly, it gives the board to both `pv.tens` and `pv.ones`. That is the
opposite of what §3.1 and §4 report (HH2). The `sub_multi` claim is
right, and the sources do not favour the public-place route; the
answer to the coordinator's question is below. Reviewer: the thread
that wrote review 1, not note 80 (CLAUDE.md rule 3, workflow-correction.md
W8). Reviewed at `9fa233b`
([note 80](../../theory/80-response-carriers-per-item-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§2–4 against note 15 §7.18 rules 7(b)–(d), 10 and 11 (joint
  selection) with note 78's amendments; note 78 rule 2 and §4 (the
  row-start bound "stated as a bound, not a measurement"); note 78
  review 3 ("under a box with no distribution over players, dominance
  is the only comparison the declared model supports"); the resolution
  of problem 38 §3 items 2–4, read at the source; theory 69 §§3–4
  (binding is a skill wherever more than one is legal; offers from
  every legal binding).
- §3.1's algebra, recomputed. Sampled R_T of `pv.ones` and `pv.tens`.
- The families that hold `pv.ones` but no zero type.
- How each `sub.fact` in a trace with no chart gets its operands.

## Review 1's findings

| Finding | Status | Where |
|---|---|---|
| GG1 `pv.digit_up` gives 10 | Resolved | §3: it keeps its board, and the 10 in a one-digit cell goes to note 79 and the trace review |
| GG2 price the tie from the box | Answered with rule 6; its use has defects (HH1, HH2) | §3.1 |
| GG3 §2's count | Resolved | §2 |
| GG4 tray against note 78 rule 5 | Resolved | §3, "Why a tray is not a board": a cell's language, shared, like a field's keys |

## Findings

**HH1 (an expected time is not dominance). Must fix.** §3.1 takes
"(n + 1)/2 on average" inspections for the carrier and for the value,
and subtracts. That is an expected time under a uniform law over
target positions and carrier positions. The box declares no such law,
and note 78 rule 2, which rule 6 extends, is dominance for every
operator vector, because dominance is the only comparison the box
supports (note 78 review 3). Rule 6 as written asks for "faster at
every required commit of every instance". That needs a per-commit count
of inspected items, which depends on where the tray and each board sit
in the search order, a layout no rule declares.

There is a sound form with the same threshold. Take the worst case, as
note 78 §4 did:

- board build: k carriers + r detents;
- tray build: (k − n_t + 1) carriers + 10 tiles.

The difference is again n_t + r − 11. So state rule 6 on the declared
worst-case bound ("its upper bound on inspected items is lower at every
commit, for every slope of the box"), say it is a bound, not a
measurement, as note 78 §4 did, and drop the averages. Or declare a
carrier search order and count per commit. Either is fine; the
expectation is not.

**HH2 (rule 6 decides `pv.tens` for the board, and then `pv.ones`
ties). Must fix.** Rule 6 is symmetric: whichever drag is faster
dominates. For `pv.tens`, n_t + r < 11 in every family, so the **board**
is faster, and rule 6 makes the tray infeasible for `pv.tens`. That
decides the type. It does not leave it to the tie-break, as §3.1 says.

Rule 11 selects jointly, so `pv.ones` must then be compared with
`pv.tens` on its board. §3.1's premise for `pv.ones` ("wherever
`pv.ones` carries, `pv.tens` is a tray type too, and n_t ≥ 2") fails.
On the bank, 10 families hold `pv.ones` and no zero type (besides the
anchor): `add_multi`, `angle_sum`, `convert_compound`,
`larger_perimeter`, `mixed_add_sub`, `mixed_sub`, `mul_area_model`,
`mul_test`, `rect_perimeter_units` and `sum_times`. There n_t = 1 and
r = 10, so n_t + r = 11: a tie. Rule 6 needs `pv.ones` to be faster at
every commit, so it does not fire, and the tie-break gives the board.
The joint fixed point of rule 6 is therefore **boards for both**. The
anchor check in §3.1 is moot. §3.1 and §4 should report this, and the
common-sense gap ("write the 5, carry the 1" as two drags of 15) stays
open as §3.3 says.

## Corrections

**HH3 (`pv.tens`'s r).** §3.1 says "sampled r = 4". The bank's
`pv.tens` results are {1, 2}, so r = 2. Say where 4 comes from, or use
2. Either way n_t + r < 11, so HH2 holds.

**HH4 (the `sub_multi` target).** §3.2 is right that `sub.fact` keeps
its board under rule 7(d). But even if every type that computes an
answer digit took the tray, 83,600 − 8,650's leading 7 is a `copy`,
brought down by dragging the visible value. So "one gesture per answer
digit" is not reachable on this trace at all. The right target is one
carrier for the computed digits, with `copy` as the bring-down.

## Do the sources favour the public-place route?

No. They block it for most rack occurrences, and they forbid relaxing
7(d) outright.

- **Relaxing 7(d)** contradicts the resolution of problem 38 §3 item 4
  directly: "Use the same parametrized template and decoding contract
  for every occurrence of a type". So that route is out without changing
  the resolution itself.
- **A public place for `sub.fact`'s rack occurrences.** A tile-to-cell
  place decodes only because the cell is bound to one production on
  named inputs (note 79 §2.1). In a chart, the column names the inputs.
  At a rack occurrence, nothing does unless the place is labelled with
  its operation and operands. On the bank, 49 `sub.fact` steps occur in
  traces with no chart, and only 4 take both operands from one committed
  relation step (`rel.missing_part` and the like). The other 45 bind
  their operands at the `sub.fact` commit itself: 15 straight from the
  givens, and others from separate products (`cnt.parts` with
  `cnt.shaded`, `add.fact` with `frac.unit_count`, …). There a place
  labelled with the operands and the operation would do the binding,
  which theory 69 §3 says is a skill wherever more than one binding is
  legal. It would also pre-select the operation, which is the guard the
  resolution of problem 38 §3 item 3 forbids. Rule 10 forbids labelling
  a role the player must infer. So the route is open only where a
  committed step already fixed both the operation and the operands: 4 of
  49 on the bank.

The common-sense look should be revised accordingly. Review 1 weighed
the uniformity of one item's screen. Rule 7(d) gives a different
uniformity, which a teacher values too: each skill has one gesture
everywhere. `sub.fact` is "drag the two numbers onto the difference" in
a story problem and in a column alike, because in a story problem the
board choice carries a real decision, the operation. In `sub_multi`,
four digit carriers are the price of that. The one avoidable piece is
the 0–9 tray shown for a single `pv.all_zero` digit. That is
acceptable, if not ideal. The `pv.ones` and `pv.tens` question, two
boards to write 5 and carry 1 in a column that has no other use for
them, is the case §3.3 rightly keeps open for a source or an ask.

## What a passing version needs

Restate rule 6 on a declared worst-case bound or a declared search order
(HH1). Report its joint outcome: boards for `pv.tens` and `pv.ones`
(HH2). Fix r (HH3). Restate the `sub_multi` target (HH4). Add the
public-place analysis, or a pointer to this review, to §3.2.
