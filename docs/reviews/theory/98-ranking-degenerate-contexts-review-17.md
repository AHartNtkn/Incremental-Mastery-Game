# Theory review 17 of note 98 (round 9, reader I)

**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md) at 43341162, with the changes since 9de3c6c8 (the round 9 revision answering reviews 15 and 16). Read blind: reviews 9 to 16 were not read, and the other reader of this round was not consulted (decision 2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92 C2)"). Generalist reading (note 97: GG stands).

**Governing texts checked against:** note 78 §7.1, §7.2 and rules 4–5; note 91 §2 and §5 rules 1–5; note 69 §4 rules 1, 2 and 4 and §5; note 15 §7.18 rule 8 as amended by note 91; decisions 2026-11-26 "A review answers its declared question" (form), "Review findings are measured defects" (W1); grade 4's record (`content/grade4/procedure/translation.json` at 53b6114d and at main), `productions.py`, `tools/translate.py` (`laws`), and the bank traces.

## Question

Do the note's claims follow from its inputs, and does the text it cites (notably notes 78, 91 and 69) give the rule it proposes?

## Verdict

Not accepted.

## Findings on the question

- **U1. Since round 9 counts bindings, the note's account of |R_T| = 1 is false at stored contexts, so option 2 is no longer "§7.2 as written" there.** The round 9 revision (answering review 15 T1) defines the condition on acts (note 69 §4 rules 1, 2 and 4): "the item accepts every value of R_T at h" means every act (b, v) with b a legal binding and v ∈ R_T is accepted, and "with more [than one legal binding], a wrong binding fails under both laws and the condition fails with it" (§2). Three sentences still describe |R_T| = 1 as if bindings did not count:
  - §2, end: "|R_T| = 1 is the case where every context accepts all of R_T."
  - §3: "With |R_T| = 1 that reason holds at every context, and the consequence holds for every template that has a required context."
  - §4 option 2: "With |R_T| = 1 this is §7.2 as written: every template with a required context switches."

  Measured: `sub.self` has R_T = {0} (`translation.json` `results`, one of the eleven |R_T| = 1 types) and two number ports (`productions.py` PORTS `[["number","number"]]`). Its template is the number field, whose law is `pick.binds: ports, state: any` (`tools/translate.py` `laws`): one visible carrier of the port's sort per port. At `GEN-stated-mixed_sub` step s7 (inputs s3, s4, both 5; one stored trace) the item also shows given d = 9, given w2 = 2 and the product of s6 (3), so (d, s6) with response 0 is a legal act. It equals no enabled step of an alive method, so it is wrong by the item's verdict (note 69 §4 rule 2). By the note's own §2 definition this context does not accept every value of R_T, and under rule 4 counted on acts (§2: "g and e count both") W_h holds a wrong act, so e_h > 0: the "consequence" (ranking e 0) does not hold there. The bank's `sub.self`, `div.self` and `frac.as_whole` steps nearly all occur with several other numbers on display (of 96 occurrences on the stored traces, all but `NYSTP-2026-37` s3 show at least one numeric given or earlier product besides the step's own inputs, so a binding through it is legal and wrong). So option 2's condition, applied at |R_T| = 1, would switch a template only where some required context has every legal binding correct, which is not §7.2's "every template" switch.

  Why it bears on the question: §3 derives the extension from §7.2's reason "holding at every context" at |R_T| = 1 and carrying it to single contexts at |R_T| ≥ 2, and §4 offers option 2's agreement with §7.2 at |R_T| = 1 as its support. With bindings counted, §7.2's reason ("knowing the range is knowing the answer") holds at a context only when every legal binding is correct, at |R_T| = 1 as at |R_T| ≥ 2. The rule in §5 is stated for |R_T| ≥ 2 and so does not itself misstate note 78, but the three sentences above are false and the claimed identity with §7.2 at |R_T| = 1 does not follow. A fix that keeps §5 would say that note 78 rule 4 switches every |R_T| = 1 template by its stated condition (|R_T| = 1), whatever the bindings, while §7.2's reason holds there only at contexts whose every legal binding is correct, and drop the "this is §7.2 as written" claim or restate it for one-binding contexts.

Checked and found to hold: the act-level definition in §2 against note 69 §4 rules 1, 2, 4; §2 case (b) and the 2′ parenthesis under that definition; the free-commit definitions in §2 and §4 (one binding, route continues, note 91 §2 and rule 4; an option not alive somewhere in Θ is a legal response that is not correct, so it is covered); §1's eleven |R_T| = 1 types and the `fac.pick_side` and `cnt.choose` record values at 53b6114d (candidates: board ineligible at declared e 0; field e 0.0, e_declared 0.999999); §6's e* argument from rule 11's order.

## Handed on

- note 78 (§7.2 and rule 4, the rank stage `tools/rank.py` and the record's ranking): §7.2 states that at |R_T| = 1 "every template's ranking e would be 0", which holds only at one-binding contexts once note 69 §4 rule 4 counts bindings in g and e. The record's field e (0.999999 for `sub.self`, 1 − 1/10⁷) is computed over responses only. Whether the |R_T| = 1 exception is still needed for multi-binding types, and how bindings enter the ranking and declared e, is note 78's and the rank stage's, not this note's question.
