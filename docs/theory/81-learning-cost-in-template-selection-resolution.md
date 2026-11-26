# 81. Learning cost in template selection: time before practice

**Status:** research (Claude, 2026-11-26); in progress. Governs: whether and where note 15 §7.18 rule 11 counts the interface rules a player must learn (notes 78 §6, 79 §6, 80 §3.3). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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

**What is counted, computably.** A player learns one identification rule
for each response carrier on an item's screen: which board, tray, option
set or field takes which act. A carrier shared by several step types is
one rule. A carrier's place on the method's own object (a chart cell) is
the skill's knowledge, not an interface rule, and is not counted. So the
count is:

> **C(f)** = the number of distinct response carriers in family f's
> selected layout: each board, each tray, each option set, each field.

It is read off the build record, which already lists the carriers per
family (the canvas report, note 80 FF3), so it is a construction (note
56). The criterion has the same form as rule 11's other per-family
counts: the **smallest maximum over families of C(f)**.

**The carry case.** In `add_multi` the board build shows the `add.fact`
board, the `pv.ones` board, the `pv.tens` board and the carry decision's
options: C = 4. The tray build shows the `add.fact` board, one tray (for
`pv.ones` and `pv.tens`) and the options: C = 3. The two builds are tied
up to this criterion only if `pv.tens` can take the tray, and rule 6
(note 80) makes the tray infeasible for `pv.tens`. So the joint
comparison is between:

- (a) boards for both, C = 4;
- (b) tray for `pv.ones` and board for `pv.tens`, C = 4 (`add.fact`
  board, tray, `pv.tens` board, options).

These tie again. The criterion does not reach the carry case while rule
6 holds `pv.tens` on its board. Rule 6 gives the board to `pv.tens`
because, at r = 2, its two-detent board is searched faster than a ten-
tile tray. That is a time term the box prices, and it outranks a
learning term the box does not.

## 4. Result

1. **Proposed rule 7.** As the last criterion of rule 11, before the
   canonical tie-break: the smallest maximum over families of C(f), the
   number of distinct response carriers in a family's selected layout.
2. **The carry case is not changed by it.** Rule 6 keeps `pv.tens` on
   its board, and then `pv.ones` ties at C = 4 either way. "Write the 5,
   carry the 1" stays as two boards. That follows from the time
   advantage of a two-detent carry board, which the durations box
   prices. Overriding it would need a learning cost per rule for
   children, set against the commit time saved. No repo source gives
   that cost.
3. **Whether to ask for that cost.** It would be an ask with an objective
   (study minutes), a model (the durations box plus a per-rule learning
   time), and one unknown, the per-rule learning time for 9- to 10-year-
   olds. Its cut is derived from rule 6's time difference, (11 − n_t − r)
   inspected items times the slope per commit, against one rule's
   learning time spread over the commits of a course. I started it
   with `procedure/ask.py` (`docs/ask-drafts/carry-learning-cost.json`).
   It exits at A2. The operating point, the number of carrying-column
   commits a player makes over the grade 4 course, has no source. It
   comes from the course the planner runs on the grade 4 DAG, and the
   DAG and durations stages have not run. Per commit, the tray build
   inspects 6 more items in a carrying column (−1 for `pv.ones`, +7 for
   `pv.tens`), 0.12 to 0.6 s at the declared slopes. Against one fewer
   rule to learn, the break-even is that rule's learning time divided by
   that loss, so the decision turns on the course's count. The ask
   resumes at A2 once the planner can count it.
4. **Where rule 7 does act.** Any tie the existing criteria leave between
   builds with different carrier counts, for example a tray against
   boards for types with r = 10 that share a family's tray.

## 5. Status

Ready for review: proposed rule 7 and its placement (§3), and the carry
case's outcome under it (§4).
