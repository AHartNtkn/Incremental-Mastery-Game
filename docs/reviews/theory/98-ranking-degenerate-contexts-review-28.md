# Theory review 28 of note 98: ranking where every in-range response is correct (round 15, reader S)

**Reviewer:** "Review note 98 round 15 (reviewer S)", one of the two
independent readers of round 15 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I read no review of
note 98 numbered 9 or later. Independence disclosure: when I fetched
`origin/main` to take the next free number, after my findings below were
written down, `git log` showed the commit subject of the other reader's
review 27 (3a46480). I did not open that file. Its subject names one
finding I had already recorded (F1 below) and one I had not (a `>` at
the start of a §1 line). I do not take the second as mine, so that the
pair still measures detection independently (M10).
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `ebf024e3`, against note 78 (§6, §7.1, §7.2, rules 2, 4, 5), note 91
(§2, rule 4), note 69 (§4 rules 1, 2, 4; §5), note 99, note 80 (rule 6),
note 15 §7.18 rule 11 and its amendments, the decision 2026-11-30 "Grade
4's record refuses a type with no feasible template and its families,
and selects over the rest", and grade 4's record and tools
(`translation.json` at `53b6114d` and at `ebf024e3`, `productions.py`,
`tools/translate.py`, `tools/catalog.py`, `tools/teacher.py`,
`tools/record.py`, `tools/rank.py`, `conventions.laws`).
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites (notably notes 78, 91, 69, 99) give the rule it
proposes?
**Verdict:** fail (F1, minor). The argument and the rule stand; one
citation in the rule does not resolve.

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably notes 78, 91, 69, 99) give the rule it proposes?

## Verdict

Not accepted, on F1 alone.

## Findings on the question

**F1. §5 cites "note 80 rule (iv)", which note 80 does not have.** §5's
(b) reads eligibility "where note 80 rule (iv) compares ranking e" under
rule 4's law. Note 80 states that criterion as **Rule 6** (§3.1, "Rule 6
(proposed)"; adopted as "(2) Rule 6" in the decision 2026-11-26 "A chart
cell's tray offers its digits, and a faster drag of equal evidence
dominates"), and grade 4's code calls it "Note 80 rule 6"
(`tools/record.py`, `_rule6`). The label "(iv)" belongs to the list of
amendments under note 15 §7.18 rule 11 ("*Amended by note 80 … (iv) a
drag template is infeasible where …*"). `grep "(iv)"` over note 80 finds
nothing. A reader following the citation to note 80 finds no rule (iv),
so the text cited does not, as cited, give the clause it supports. The
substance is right: note 80's Rule 6 does compare ranking e ("ranking e
at least A's"), so the clause needs the reference, not a new argument.
Fix: "note 80 rule 6 (note 15 §7.18 rule 11, amendment (iv))".

## Checked and holding

- **§1's table** against `translation.json` at `53b6114d` (candidates
  unchanged at `ebf024e3`): card-drop 0 / declared 0.5 and number-field
  0.888888 (= 1 − 1/9, R_T = {1, …, 9} for `card.largest_left`,
  {0, …, 8} for `card.smallest_left`); `fac.pick_side` field 0 / 0.999999,
  its board ineligible; `cnt.choose` field 0 / 0.999956, no other
  template. Across every type, the eligible and rule-8-feasible
  templates at ranking e 0 are exactly these four types' plus
  `name.periods`' gap-drop, which has no R_T (word responses) and is
  rule-8-infeasible (declared 0). So the table is complete for the
  question it is used on.
- **"Accepted" is the item's verdict.** `productions.py`: `fac.pick_side`'s
  check accepts every whole number 2 to 9; `cnt.choose`'s every whole
  number ≥ 1. `OtherRectangle.solve_all` takes one side,
  `dk = (big or valid)[0]`, and in `solve` every `fac.pick_side` is
  followed by `test.divides` on [A, K] or `divide(t, A, K, …)`, both
  reading K. `choose_checked` always calls `compare(n)`, and every
  caller's `compare` reads n (`frac.cmp_like` in the three decimal
  families, `compare_big` in the mass family); `cnt.decide_keep` reads
  the comparisons. The subset argument (the item's verdict accepts a
  subset of the check's, so it can remove a zero, never make one) is
  sound, and 1 − 1/3 is right for R_T = {2, 3, 4}.
- **The record decision** is quoted accurately; the sentence it comes
  from makes every template ineligible, which with the decision's first
  sentence refuses the type, as the note says. `record.py`'s
  `_route_bound` breaks at the first witness commit per type. The stored
  `translation.json` still has no `refused` entry, as §1 says.
- **Note 78 §7.2** is quoted in full and verbatim. The reading of its
  three links and the "So" is fair, and §3 states plainly that going
  beyond |R_T| = 1 is the note's own step.
- **Note 91.** §2's freeness (every legal act correct by the item's
  verdict at every θ, one legal binding) matches note 91 §2 and rule 4,
  with "a stored method goes on" folded into "correct" as §1 defines it.
- **Note 69 §4.** Rules 1, 2 and 4 say what §2 uses them for. The laws
  in `conventions.laws` match §2: number-field and number-board pick
  `binds: ports` from `any`; tile-to-cell and card-drop pick `binds: one`.
- **§2 case (b)** is consistent: a board and a field share the ports
  binding law, so at one context the board can be free while the field
  is required and meets the range condition, which is §3's "board free
  at that commit beside a number field". Rule 8's feasibility is taken
  over required commits only (`construct.py`, note 91 rule 1), so a board
  with a required context of case (b) is refused, as §2 says.
- **§6.** Rule 11's order puts "most distinct original target types
  assigned a drag" before "largest minimum of e_h", so card-drop is the
  card types' template in every build that leads, and the fourth
  criterion ties on its 0 under the response-only count, as stated.
- **Counts.** Eleven types have |R_T| = 1 on the record (the same list
  as note 99 §2). The bank's traces hold 96 occurrences of `sub.self`
  (88), `div.self` (4) and `frac.as_whole` (4), as §7 says.
- **Note 99** is open and says what §§5–7 hand to it; its option 3 is
  this note's option 4.

## Notes (not defects)

- **N1. §4's reason for options 2–4 coinciding names only condition
  (a).** Option 3 has no condition (a), so "condition (a) fails for every
  such type" does not by itself cover it. The conclusion still holds from
  the note's own text: the card types fail (b) (§6, number-field
  0.888888), and for `cnt.choose` and `fac.pick_side` both branches of
  §1 leave option 3 nothing to switch (one accepted value gives a
  positive field; an obstruction is refused). A clause saying so would
  make the sentence carry option 3 too.
- **N2 (residual).** §5's (b) fixes the law for the one feasibility
  criterion that compares ranking e explicitly (F1's). Note 78 rule 2
  (§7.18 rule 11, amendment (i)) also compares "e" between an entry
  template and a drag, without saying which law. On grade 4 it removes
  no drag (note 78 §5, no sourced L_min), so nothing measured depends on
  it; if a sourced L_min ever makes rule 2 bite on a type with
  |R_T| ≥ 2, the law it reads should be fixed the same way.

## Handed on

- `grade4-tools`: the stored `translation.json` predates `record.py`'s
  route-bound refusal (`cnt.choose` and `fac.pick_side` still carry an
  eligible field with ranking e 0); the record stage's rerun writes it.
