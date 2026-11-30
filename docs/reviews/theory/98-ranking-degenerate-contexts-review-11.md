# Theory review: note 98, ranking degenerate contexts (review 11, round 6, reader C)

**Verdict: fail.** One finding, Q1. The round 6 change itself (the
obstruction record cited as the grade 4 thread's report, not on main)
checks.

- **Reviewer:** "Review note 98 round 6 (reviewer C)", one of the two
  independent readers of round 6 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). I read no review of
  note 98 numbered 9 or later, and did not see the other reader's
  findings.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `5704c6cf`, in full, with the diff from `27a89b68` (the status line,
  §1's report paragraph, §7's second item).

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably note 78, note 91) give the rule it proposes?

## Verdict

Not accepted.

## Findings on the question

- **Q1. "Every template's ranking e is then 0" does not follow once the
  context need be required under only one template.**
  - §2 (second bullet), §3 and §4 option 2 say that at a context where the
    item accepts every value of R_T, every template's ranking e is 0
    ("since rule 4's e is a least over contexts"). Option 2 rests on it:
    it is offered as holding both §7.2's reason and §7.2's stated
    consequence, against 2′, which "would override" rule 4's verdicts.
  - Rule 11's e is the least over *required* contexts (the note's own
    question; note 91 §5 rule 1: "the selection takes e over the type's
    other commits"). A context is required or free per template: free when
    every legal response is a correct act that continues a route (note 91
    §2). The note uses this itself in §4's last paragraph and in §5
    ("required under at least one of its templates", added for round 4's
    N1).
  - So at such a context h, a template whose legal responses at h all lie
    in R_T has h free, and h is not in that template's least. A number
    board is such a template whenever it is feasible: its detents are R_T
    (note 78 rule 5). Its ranking e is the least over its other required
    contexts, which can be positive. What follows is only that every
    template under which h is required ranks 0.
  - This matters to the option comparison. §5 moves the whole type to
    rule 8's law, including a template free at h. Where that template's
    responses are R_T at every context (the board), the two laws coincide
    and nothing changes. Where its responses vary by context (a card-drop
    whose cards all lie in R_T at h but not elsewhere), rule 8's law counts
    at its other contexts the out-of-range foils that rule 4 discounts.
    That is the override §4 holds against 2′ and option 3, on a template
    that §7.2's reason does not reach. §4's "2′ would override those
    verdicts; 2 does not" is therefore not established for such a type.
  - No grade 4 type is affected: on the record at `53b6114d` no type with
    |R_T| ≥ 2 has a zero beyond the four §1 lists, and §1 removes the two
    entry types. The defect is in the general rule's derivation, not in
    §6's measured effect.
  - To fix: state the consequence only for templates under which the
    context is required, and either show that §5's whole-type switch never
    overrides rule 4 on a template free at h, or narrow §5 to what the
    reason supports.

## Handed on

None.

## What was checked and holds

- **The round 6 change.** Grade 4's `translation.json` has no `refused`
  entry at `056c32e3`, at `5704c6cf`, or at `origin/main` when this review
  was written (`9f4d8a8`). §1 says the obstruction is reported and not on
  main, and its argument does not rest on that record. Either way the item
  accepts one value per context, and |R_T| ≥ 2 (`fac.pick_side` {2, 3, 4};
  `cnt.choose` has 138 values), so neither type has a context accepting
  every value of R_T. §7's second item matches.
- **§1's table and figures against the record at `53b6114d`.** Card types
  card-drop 0, number field 0.888888, declared 0.5. `fac.pick_side` board
  ineligible and field 0. `cnt.choose` field 0. Field 1 − 1/3 with
  |R_T| = 3. Rule 8's 1 − 8/10⁷ is from the check accepting 2 to 9
  (`productions.py`). The eleven |R_T| = 1 types are counted.
- **The stored routes.** `OtherRectangle.solve_all` stores one divide
  route with `dk = (big or valid)[0]`. `solve` can try sides that do not
  divide, but `solve_all` never stores them ("not a route", LOG item 85).
  So by the item's verdict one side is correct. `choose_checked` stores
  one `inside` value. `cnt.decide_keep` reads the comparisons, which
  read the chosen number, so a later step depends on it as §1 says.
- **Quotations.** Note 78 §7.2's text and rule 4 are quoted accurately.
  Note 91 §2's "item's verdict" (a correct act that continues a stored
  method) is what §1 applies.
