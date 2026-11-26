# Theory review: note 81, learning cost in template selection (review 1)

**Verdict: fail, one finding and two corrections.** The placement is
right. A criterion placed after every existing one, just before the
canonical tie-break, needs only the source's direction, and it changes
no ranking an existing criterion makes. But C(f), the carriers on one
family's screen, maximised over families, is not what the source
counts. Cognitive complexity theory prices the new rules a learner must
acquire, with rules already known transferring. Counted that way, over
the course, the carry case separates and `pv.ones` takes the tray (JJ1).
The "4 carriers either way" claim holds for `add_multi`, but the
criterion is a maximum over families, and the argument should be made
there (JJ2). The per-rule cost for children is the one unknown only for
moving the criterion above rule 6, not for settling the carry case
(JJ3). Reviewer: the thread that reviewed notes 78 to 80, not note 81
(CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at `42b9203`
([note 81](../../theory/81-learning-cost-in-template-selection-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§1–4 against note 15 §7.18 rule 11 (lexicographic order; per-family
  counts as "smallest maximum"); note 80 §3.1 (rule 6, the joint
  outcome) and §3 (the tray's 0–9 language); note 78 §7 (the tie-break
  "orders encodings, not players"); note 56 (counts are constructions).
- The source as the note states it: Bovair, Kieras & Polson (1990), and
  Kieras & Polson (1985). Training time grows with the number of new
  production rules to learn, and rules shared with what is already known
  transfer, so they cost little or nothing again.
- `docs/ask-drafts/carrier-per-act.json` (A1 to A4; A4 verdict
  `infinite_or_tie`), now committed, which answers note 80 review 3 II1.
- The bank families holding `pv.ones`, with and without a zero type.

## Placement

Right, and for the reason given. Rule 11 is lexicographic, so a last
criterion only breaks ties the others leave, and it needs only an
ordinal claim: fewer new rules, less training time. The source gives
that direction. Any higher placement trades against time or evidence,
and that needs a cost per rule, which the source does not give for these
players. It replaces an order on encodings with an order grounded in
study time, so the change is the smallest one possible.

## Finding

**JJ1 (the count should be the rules a learner must acquire, over the
course, not one screen's carriers). Must fix.** In §1 the note defines
an interface rule as knowledge a template demands that no trace step
contains, and in §2 it counts "one new rule, or none where a zero type
already brought the tray in". That is the source's count: a rule
learned once is not learned again in the next family. C(f) then counts
something else: the carriers drawn on one family's screen, maximised
over families. A board that appears in 16 families is one rule, learned
once, but it counts in all 16 screens. A rule a family saves counts only
if that family is the maximum. So C(f) measures screen clutter, which
the source does not speak to, and misses the learning it does speak to.

Counted as the source counts, over the course:

- (a) boards for `pv.ones` and `pv.tens`: two identification rules, the
  `pv.ones` board and the `pv.tens` board;
- (b) the tray for `pv.ones`, and the board for `pv.tens`: one rule, the
  `pv.tens` board. The tray is learned anyway, because the zero types
  take it in 12 families (note 80 §3), and `pv.ones` joining it adds no
  carrier to learn. Which cell is the skill's own knowledge (§1).

So (b) has fewer new rules, and the criterion separates the two builds
that rule 6 leaves tied. `pv.ones` takes the tray. §4 item 2 ("the carry
case is not changed") follows from C(f), not from the source.

A computable form, from the build record like C(f): the number of
distinct response carriers in the whole build, counting each board,
tray, option set and field once, however many families show it. It is
smallest for (b).

Common sense on the result: in 47 + 38 the child drops a 5 tile into the
answer cell and drags 15 onto the two-detent carry board. That is half
of what a teacher would draw. The other half, the carry, stays a board
because rule 6 prices its two-detent search as faster, a time advantage
the box does price. It is better than two boards, and every remaining
difference has a stated reason.

## Corrections

**JJ2 (where "4 either way" is argued).** In `add_multi`, (a) and (b)
both show 4 carriers. That is right: the tray replaces the `pv.ones`
board there. But the criterion as proposed is the maximum over families,
and §3 argues from one family. Of the 16 families holding `pv.ones` on
the bank, 5 also hold a zero type. There the tray is already on screen,
and (b) shows one carrier fewer. Whether C's maximum moves depends on
whether the largest family is one of those. The largest by boards,
`mixed_sub`, is not. Under JJ1's count this no longer matters, but as
written the claim needs the maximum family, not `add_multi`.

**JJ3 (when a per-rule cost is needed, and the trail's labels).**
- A per-rule learning time for 9- to 10-year-olds is needed only to
  place the criterion above rule 6, that is, to let learning cost
  outweigh `pv.tens`'s commit-time advantage. With JJ1, the carry case
  is settled at the last position without it. So §4 item 3's ask is
  optional, and it makes sense only if the project wants the carry digit
  on the tray too. Its cut also needs the number of `pv.tens` commits
  over a course, which comes from the course plan, not from outside.
  That is a computed input, so per-rule time is still the one unknown.
- The committed draft's A1 options read "tray for `pv.ones` and
  `pv.tens`" against "board for `pv.ones` and `pv.tens`". Under A2's
  objective, rule 6 makes the first infeasible for `pv.tens`, so those
  two options are separated, not tied. A4's derivation in fact compares
  (a) with (b) above. Relabel A1's first option "tray for `pv.ones`,
  board for `pv.tens`" with `ask.py set`, so the trail says what was
  evaluated.

## What a passing version needs

Count new interface rules over the build, as the source does, not one
screen's carriers per family, and report the carry case under that
count: `pv.ones` on the tray, `pv.tens` on its board (JJ1). Argue any
per-family claim at the maximum family (JJ2). Mark the per-rule ask as
optional, and relabel the draft's A1 option (JJ3).
