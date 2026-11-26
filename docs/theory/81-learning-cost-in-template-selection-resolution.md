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

## 3. What is open

1. **Where in rule 11's order.** It could come before the drag count,
   between the drag count and evidence, or as the tie-break before
   canonical encoding. Only the last is a change no existing ranking
   feels. That is the least-change candidate, and I am working it first.
2. **How to count rules computably** from a build, so that the count is
   a construction (note 56) and not a judgment. The candidate is to count
   distinct (carrier kind, decoding) pairs plus one identification rule
   per carrier that serves exactly one step type.
3. **The per-rule cost for children.** It is needed only if the criterion
   trades against time, not if it only breaks ties. If it is needed and
   no source gives it, this becomes an ask by `procedure/ask.py`.

## 4. Status

In progress.
