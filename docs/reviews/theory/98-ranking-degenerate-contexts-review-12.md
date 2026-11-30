# Theory review 12 of note 98: ranking where every in-range response is correct (round 6, reviewer D)

**Reviewer:** "Review note 98 round 6 (reviewer D)", one of the two
independent readers of round 6. I read no review of note 98 numbered 9
or later before recording this one, and did not see the other reader's.
It is numbered 12 so that it does not take the other reader's number.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `5704c6cf`, re-read in full (decision 2026-11-30 "Reviews run until
clean"), with the diff from `27a89b68`. Read against note 78 §7.2 and
rule 4, [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md)
§2 and rule 1, note 15 §7.18 rule 11, grade 4's `catalog.py`,
`teacher.py`, `productions.py`, `tools/translate.py` and `tools/certify.py`,
and `translation.json` at `53b6114d` and `056c32e3`.
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites (notably note 78, note 91) give the rule it
proposes?
**Verdict:** fail, three findings (R1, R2, R3). The rule of §5 and its
outcome on grade 4 stand; the findings are claims in §§1–4 that do not
follow from, or misstate, the cited text and record.

## Round 5's change

- **P1, answered.** §1 and §7 now cite the obstruction record as the
  grade 4 thread's report and say it is not on main. Checked:
  `translation.json` at `056c32e3` (and at `5704c6cf`) has no `refused`
  key at the top or in any family. The claim that the argument does not
  rest on it holds: by the item's verdict either one value is correct per
  context (`OtherRectangle.solve_all` keeps one `dk`; `choose_checked`
  keeps one `inside`, which later comparison steps and `cnt.decide_keep`
  read), or the item disagrees with the production and is not built, and
  in neither case does a context accept every value of R_T
  (`fac.pick_side`'s certified results are 2 to 4, so |R_T| = 3 and the
  field's 1 − 1/3 checks).

## Findings

**R1. §2 and §4 still say every template's ranking e is 0 at such a
context, which note 91 §2 and §5's own trigger make false, and so 2′ is
not a superset of 2.** Round 4 fixed §5 to "a context, required under at
least one of its templates", because note 91 §2 makes requiredness a
property of the item as compiled: where every legal response of a template
lies in R_T (a number board whose detents are R_T, note 78 rule 5) and the
item accepts all of R_T at every θ of that commit, the commit is free
under that template (note 91 §2, rule 1) and leaves its minimum, while a
number field, whose language reaches outside R_T, keeps it required. The
text around the rule was not brought into line:

- §2, "every template's zero": "every template's ranking e is 0". e_h
  is 0 at that context for every template, but a template's ranking e is
  its least over its *required* contexts (rule 11; note 91 rule 1), so
  the board's can be positive.
- §4, option 2: "since rule 4's e is a least over contexts, every
  template's ranking e is then 0, §7.2's stated consequence". The same
  step; it holds only for the templates under which the context is
  required.
- §4, option 2′: "This adds the case where …". 2′ fires only when every
  template's least is 0, so a board-and-field type as above is covered by
  2 (required under the field) and not by 2′ (the board's least is over
  other contexts). 2′ both adds and drops cases.

None of this changes the choice of 2, which rests on §7.2's reason
holding at the context whatever template is shown; the dropped case is
one more where 2′ would leave the field at 0, the outcome §7.2 rejects.
There is no grade 4 instance, so §6 is unaffected. The fix is in the
three sentences: e_h is 0 there for every template, and the least is 0
under every template that requires the context; and 2′ differs from 2 in
both directions.

**R2. §3 attributes to note 78 a condition it does not state.** §3:
"The exception's stated condition is a property of the type: knowing R_T
is knowing an accepted answer, so that every template's ranking e is 0."
Note 78 §7.2's stated condition is "|R_T| = 1" ("Where |R_T| = 1 the
convention does not apply"); "knowing the range is knowing the answer"
is its reason, and "every template's ranking e would be 0" its
consequence; rule 4 as adopted reads "For |R_T| = 1 it uses rule 8's
declared law". So the cited text gives the rule only for |R_T| = 1, and
§5 is an extension derived from §7.2's reason, which §4 says correctly
("§7.2's reason applied where it holds"). On the declared question's
second half, §3 as written claims the text gives more than it does. The
fix is to call the condition |R_T| = 1 and the generalisation this
note's, from the reason.

**R3. §1 says the table shows what the record computed, but one cell is
the recomputed value that differs from the record.** Added in round 5:
"The table shows what the record computed, from each type's check". For
`cnt.choose` the table's rule 8 column gives "10⁻⁷, floored to 0, by the
check"; the record at `53b6114d` has `e_declared` 0.999956
(`candidates.types["cnt.choose"]`), because `translate.py`'s
`candidates` counts the check's accepted values only below the board's
size, not over the field's 10⁷ responses (review 1, F2). The 10⁻⁷ is the
value recomputed from the check, as §1's first sentence says ("each
value recomputed rather than read off the record"), so the two sentences
contradict each other on that cell. The fix is to say the table gives
each value recomputed from the check, and that the record's own
`e_declared` for `cnt.choose` is 0.999956.

## Holds

- The `fac.pick_side` and `cnt.choose` analyses by the item's verdict,
  the bound "the item's verdict can remove a zero, never create one",
  and their conclusion that neither is an instance.
- The card types' zero as rule 4's verdict on card-drop (number field
  0.888888, card-drop declared 0.5, as recorded).
- Options 3 and 4 set aside on the stated grounds, and the note 91
  paragraph of §4 for templates with a legal response outside R_T.
- §5's rule as now worded, and §6: on grade 4 it changes nothing beyond
  the eleven |R_T| = 1 types, and e* stays 0 through card-drop since a
  drag is counted before e (note 15 §7.18 rule 11's order among feasible
  tuples: auxiliary families, drags, fields, then e).
- §7 leaves rule 11's order as a question for the researchers if it
  turns out to matter, not settled here.

## Handed on

Nothing.
