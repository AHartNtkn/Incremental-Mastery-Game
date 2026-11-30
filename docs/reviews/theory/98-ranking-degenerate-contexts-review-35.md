# Theory review 35 of note 98: ranking evidence where every in-range response is correct (round 19, reviewer 1)

**Reviewer:** thread "Review note 98 round 19 (reviewer 1)", one of the
two independent readers of round 19 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92
C2)"). Generalist reading. I have not read the other reader's review, and
I did not open reviews 9–34. Where the note cites them, I checked the
claim against the cited source text and the stored files, not against
the review.

**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
in full at `813e30cb`.

**Checked against:**
- note 78 §6 item 2, §7.1, §7.2 (the exception paragraph is quoted
  verbatim in note 98 §3, checked word for word) and proposed rules 4–5;
- note 15 §7.18 rule 11, with amendments (i)–(vi) (the e criterion is the
  fourth after "Then, in order:", as the note says);
- note 80 rule 6, which is amendment (iv): a drag is infeasible beside
  another drag with ranking e no worse;
- note 91 §2 and §5 rules 1–5;
- note 69 §4 rules 1, 2, 4 and §5;
- note 99 at `813e30cb` (§§1–4);
- decisions of 2026-11-30: "Grade 4's record refuses a type with no
  feasible template and its families, and selects over the rest", and
  "Grade 4 counts a check type's accepted field responses over the whole
  field";
- `procedure/construct.py` (`joint_best`, `_feasible`, `_e`, `fits`);
- grade 4 at `813e30cb`: `translation.json` (`conventions.laws`,
  `law_grammar`, `candidates.types`, `types`), the same file at
  `53b6114d` and `8da3344f`, `productions.py` (`PRODUCTIONS`, `PORTS`),
  `tools/rank.py` (`r_t`), `tools/record.py` (`_route_bound`, the
  layouts it writes), `tools/catalog.py` (`OtherRectangle.solve`,
  `solve_all`), `tools/teacher.py` (`choose_checked`), and the bank,
  including `bank/anchor-cnt.choose.json`; commit `2927084`.

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notes 78, 91, 69, 80, 99, rule 11) give the rule it proposes?

## Verdict

Accepted.

## Findings on the question

None. What I checked, and what I found:

- **§1 table, recomputed.** R_T from `rank.r_t()`: `card.largest_left`
  {1–9}, `card.smallest_left` {0–8}, `fac.pick_side` {2, 3, 4},
  `cnt.choose` 138 values; eleven types have one value. The number
  field's 0.888888 is 1 − 1/9. Rule 8's 0.999999 for `fac.pick_side` is
  1 − 8/10⁷ from `accepted_runs` [[2, 9]]. The 10⁻⁷ for `cnt.choose` is
  1 − (10⁷ − 1)/10⁷ from [[1, None]]. The board for `fac.pick_side` is
  marked ineligible on the record. `card-drop` is the card types' only
  drag candidate.
- **The record's history (Z2, G2).** The candidate rows of the four
  types are byte-identical at `53b6114d`, `8da3344f` and `813e30cb`, and
  `translation.json` was last changed at `effa512`, as stated. No type
  or family carries `refused` at `813e30cb`, as §1 says.
- **The routes.** In `OtherRectangle.solve` every `fac.pick_side` is
  followed by `test.divides` or `divide` on K, and `solve_all` keeps one
  side, `dk = (big or valid)[0]`. `choose_checked` always runs
  `compare(n)`, and `cnt.decide_keep` reads the comparisons. Over the
  bank, 10 commits of the two types appear in traces. Exactly one has no
  later reader: s1 of `anchor-cnt.choose`. `record.py`'s
  `_route_bound` stops at the first read commit per type, which is the
  one-witness claim. Commit `2927084` is on main.
- **The anchor (Z1, G1).** The anchor's one method gives s1 = 33 from
  `given:in0`, `given:in1` (17, 49). By note 69 §4 rule 2 the item
  accepts only that act, while the check accepts every whole number ≥ 1.
  Note 91 §2 calls exactly that disagreement an obstruction. The binding
  claim holds too: `cnt.choose`'s port is `number*`, so `construct.fits`
  admits (17), (49), (17, 49) and (49, 17), which is more than one
  legal binding. Only (17, 49) is an alive step.
- **"No type with |R_T| ≥ 2 has an instance."** Only a check production
  can accept more than one value. On grade 4 those with numeric R_T are
  `cnt.choose`, `fac.pick_side` and `rel.arrays`. `rel.arrays` accepts
  only the asked size, and its board and field rank 0.979591. Every
  other zero-e candidate of a |R_T| ≥ 2 type on the record is either
  infeasible or ineligible, or it is `card-drop`. §1's claim, and §4's
  "options 2 and 4 coincide, switching nothing", follow.
- **Rule 11's order (§3).** `joint_best` restricts each type to its
  drags when it has a feasible one. `_feasible` reads `e_declared`, and
  the e* bottleneck is the least over types of the best e within the
  type. So a type pins e* at 0 exactly when every selectable template is
  at 0, which is §3's reading of links (ii) and (iii). The note 78 §7.2
  quote is verbatim. "So" follows the build consequence, as §3 says.
- **Note 99.** Note 99 is open, and it treats note 98's option 4 as one
  of its options for |R_T| = 1. Note 98 §5's "Types with |R_T| = 1 stay
  under note 78 §7.2 (note 99)" agrees with that: §7.2 is in force until
  note 99 decides.

### Notes (do not bear on the verdict)

- **N1.** §1 says "number-field's law binds one visible carrier per
  port". For `cnt.choose`, whose one port is `number*`, a literal "one
  carrier per port" would make the stored binding (17, 49) illegal. The
  law grammar's own text defers to `construct.fits`, under which the
  sentence's conclusion holds (see above). "One visible carrier per
  position the port's signature admits" would be exact.
- **N2.** In §1, "the field then ranks 1 − 1/3 > 0" for `fac.pick_side`
  is the response-only value (|R_T| = 3). §2 defines e over acts, so
  bindings count. The number field binds A, l and the earlier w, so with
  bindings counted W_h is larger and e is higher. The claim "> 0" holds
  either way.
- **N3 (residual, W1/W9).** §3 and §5 equate rule 11's drag-before-e
  order with "a type with a feasible drag takes one". That is
  `joint_best`'s branch when no layout requires a template. Rule 11 puts
  "fewest additional families for declared auxiliary obligations" before
  drag count. So in a subject whose layouts require templates, an entry
  template can be selected beside a feasible drag, and §5's (b) would
  leave it out. No ordinary-use input reaches this today. Every layout
  grade 4's `record.py` writes has `requires: {}` and 0 auxiliary
  families, and Book I has no translation record. It is a residual, not
  a finding.
- **N4.** Condition (a) is met by any template of the type, including one
  that cannot be selected. When (a) holds only through a field beside a
  feasible drag that sits at 0 through its own foils, the field is
  switched but never selected, so the switch changes no selection. The
  note's own definitions of the links in §3 cover this case.

## Handed on

None.
