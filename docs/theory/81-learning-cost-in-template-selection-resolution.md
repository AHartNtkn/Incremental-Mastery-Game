# 81. Learning cost in template selection: time before practice

**Status:** adopted rule (decision 2026-11-26 "Template selection breaks remaining ties by the fewest response carriers in the build", after [review 1](../reviews/theory/81-learning-cost-review-1.md) and [review 2](../reviews/theory/81-learning-cost-review-2.md)). Governs: whether and where note 15 §7.18 rule 11 counts the interface rules a player must learn (notes 78 §6, 79 §6, 80 §3.3).

2026-11-26. Claude's research. Procedure only. Opened from note 80
§3.3. Notes 78 §6 item 4 and 79 §6 point here for time before practice.

**The question.** Rule 11 ranks templates by drag count, then evidence,
then medium commits, visible sentences and certification cost. None of
these prices what a player must learn about the interface itself before
practice runs at the durations box's speed. Should rule 11 count it, and
where in its order? The case that needs it is note 80 §3.3. Tray and
board tie for `pv.ones`, and the board wins for `pv.tens`, so "write the
5, carry the 1" is two drags of 15 onto two boards.

## 1. Inputs

- **The binding objective.** The course is planned in study minutes
  (note 15 §7.6 Proposition 8; note 44, the durations stage). Time spent
  learning an interface rule is study time, so it belongs in the same
  objective as commit time. That is the reason a learning-cost term
  could enter rule 11, not a new objective.
- **A source that prices it.** Cognitive complexity theory: training
  time grows roughly linearly with the number of new production rules a
  user must learn, and rules shared with methods already known transfer
  (Bovair, Kieras & Polson 1990, *Human-Computer Interaction* 5(1);
  Kieras & Polson 1985, *International Journal of Man-Machine Studies*
  22). Its subjects were adults learning a text editor. Whether its per-
  rule cost holds for 9- to 10-year-olds is not given.
- **What counts as an interface rule.** Knowledge a template demands
  that no trace step contains: which board belongs to which step type,
  or how a carrier is used. Knowledge the trace's reasons name, such as
  where a digit is written, is the skill itself and is not counted.

## 2. Working: the carry case

- **Board build:** one generic board method, already used by every
  board type, plus one identification rule per board type ("the ones
  digit goes on this board, the carry on that one"). Two new rules for
  `pv.ones` and `pv.tens`.
- **Tray build:** one tray method, shared by every tray type in the
  family. The cell choice is the written method's own knowledge. That is
  one new rule, or none where a zero type already brought the tray in.

So the tray costs fewer interface rules wherever it serves two or more
types, which covers every family where `pv.ones` carries. If rule 11
counted interface rules, the tray would win the carry case.

## 3. Where in rule 11, and what is counted

**The ask trail.** The construction for tray against board stops at its
A4 exit, a tie under the binding objective
(`docs/ask-drafts/carrier-per-act.json`). So the pending decision is the
objective itself, and that is this note.

**Placement: the last criterion before the canonical tie-break.** The
source gives a direction (fewer new rules, less training time) for
adults with text editors, not a cost per rule for these players. A
criterion that trades against time or evidence would need that cost. A
criterion placed after every existing one needs only the direction,
because it acts only where the build is otherwise tied. Today those ties
are settled by the canonical encoding, which "orders encodings, not
players" (note 78 §7). So the criterion changes no ranking that any
existing criterion makes, and it replaces an arbitrary order with one
grounded in study time. It is the least-change placement, and the only
one the source supports.

**What is counted, computably (review 1 JJ1).** The source counts rules
a learner must acquire, and a rule learned once is not learned again in
the next family. A player learns one identification rule per response
carrier: which board, tray, option set or field takes which act. A
carrier shared by several step types is one rule, and so is a carrier
that appears in many families. A carrier's place on the method's own
object (a chart cell) is the skill's knowledge, not an interface rule. So
the count is over the whole build:

> **C** = the number of distinct response carriers in the selected
> build, each board, tray, option set and field counted once, however
> many families show it.

It is read off the build record (note 56). An earlier draft counted the
carriers on one family's screen and took the maximum over families. That
measures screen clutter, which the source does not speak to, and it
counts a board learned once in every family that shows it. It is
withdrawn.

**The carry case.** Rule 6 keeps `pv.tens` on its board, so the
comparison is between:

- (a) boards for `pv.ones` and `pv.tens`: two identification rules, one
  for each board;
- (b) the tray for `pv.ones` and the board for `pv.tens`: one rule, the
  `pv.tens` board. The tray is in the build anyway, because the zero
  types take it in 12 families (note 80 §3), so `pv.ones` joining it adds
  no carrier.

C is smaller for (b), so the criterion separates the two builds that
rule 6 leaves tied, and **`pv.ones` takes the tray**. On a single
family's screen the two can look alike (in `add_multi` both show 4
carriers), but that per-family claim is not what C counts (review 1 JJ2).

In 47 + 38 the child drops a 5 tile into the answer cell and drags 15
onto the two-detent carry board. That is half of what a teacher would
draw. The carry stays a board because rule 6 prices its two-detent
search as faster, a time advantage the box does price.

## 4. Result

1. **Rule 7.** As the last criterion of rule 11, before the
   canonical tie-break: the smallest C, the number of distinct response
   carriers in the whole build.
2. **The carry case under it:** `pv.ones` on the tray, `pv.tens` on its
   board.
3. **An optional ask (review 1 JJ3).** A learning time per rule for 9- to
   10-year-olds is needed only to place the criterion above rule 6, so
   that learning cost could outweigh `pv.tens`'s commit-time advantage
   and put the carry digit on the tray too. It is optional. It makes
   sense only if the project wants that. I started it with
   `procedure/ask.py` (`docs/ask-drafts/carry-learning-cost.json`), and
   it exits at A2. Its operating point is the number of carrying-column
   commits over the grade 4 course. That number is computed from the
   course plan, not asked, and the DAG and durations stages that give it
   have not run. Per carrying column, the tray build would inspect 6 more
   items (−1 for `pv.ones`, +7 for `pv.tens`), 0.12 to 0.6 s at the
   declared slopes. So the one unknown would be the per-rule learning
   time. The tie-break trail for (a) against (b) is
   `docs/ask-drafts/carrier-per-act.json`, relabelled to the options A4
   compared.
4. **Where else rule 7 acts.** Any tie the existing criteria leave
   between builds with different carrier counts.

## 5. Status

Adopted 2026-11-26 after review 2: rule 7, counted over the build (§3),
and the carry case under it, with `pv.ones` on the tray (§4). The
pointer is under note 15 §7.18 rule 11 (vi). The optional ask stays at
its A2 exit until the course plan can count carrying columns. (2026-11-30:
the draft was rebuilt under note 105's A1 and A2, as note 105 §7 asks. Its
status quo is now what runs, `pv.ones` on the tray and `pv.tens` on its
board; the one component is `pv.tens`'s carrier; A2 accounts for the 11
governing units of its task row and stops, with its A2 artefact saved, on the
operating-point row, whose source, the dag and durations stages, has not
run.)
