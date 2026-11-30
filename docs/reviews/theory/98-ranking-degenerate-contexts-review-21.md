# Theory review: note 98, ranking degenerate contexts (review 21, round 11, reviewer N)

**Verdict: fail.** One finding, X1. §5's rule holds as worded, but §2
and §3 treat the range condition as a property of the context. Under
note 69 §4 rule 1 it belongs to the template, and grade 4's record shows
the templates differ there.

- **Reviewer:** "Review note 98 round 11 (reviewer N)", one of the two
  independent readers of round 11 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). I read no review
  of note 98 numbered 9 to 20, and I did not see the other reader's
  findings.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `32c2c781`, in full. Main has not changed it since (checked at
  `7422ca5`).
- **Procedure:** a theory review answers its declared question (decision
  2026-11-26 "A review answers its declared question; other findings are
  handed on to their stage"). It fails only on a defect shown on the
  stored work or on an input in a governing note's domain (decision
  2026-11-26 "Review findings are measured defects…", W1). Review runs
  until a round is clean, and a round passes only if both readers report
  nothing (decisions 2026-11-30).

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably notes 78, 91, 69 and 99) give the rule it proposes?

## Verdict

Not accepted (X1).

## Findings on the question

- **X1. Legal bindings belong to a template, so the range condition holds
  per template, not per context. §2 and §3 state it per context.**
  - Note 69 §4 rule 1 says: "A binding is legal when **the template's**
    pick and drop law and the ports' declared sorts allow it." The set of
    legal bindings at a context h therefore depends on the template.
  - Grade 4's record at `32c2c781` already states these laws as data
    (`translation.json`, `conventions.laws`), and they differ:
    `number-field` and `number-board` pick with `binds: ports` from any
    visible carrier, while `tile-to-cell` and `card-drop` pick with
    `binds: one` from the tray or from unplaced cards. Note 99 (at
    `7422ca5`, §2) counts the effect on the bank's one-value types: more
    than one legal binding at 303 of 312 occurrences under `number-field`,
    and one binding everywhere under `tile-to-cell`. So the same h meets
    the range condition under one template of `pv.zero_out` and fails it
    under another.
  - Note 98 states the condition without naming a template: "every act
    (b, v), b a legal binding at h" (§2). It then draws conclusions that
    need the condition to hold for every template at once:
    - §2, second bullet: "At a context h meeting the range condition,
      W_h is all accepted **for every template**, and every template
      under which h's commit is required ranks 0 at h."
    - §3: "(i) holds at a context meeting the range condition, **for each
      template** under which its commit is required."

    Neither follows. A template whose law admits a second binding at h
    has a wrong act in W_h, so its e_h > 0.
  - §5's rule survives, because its condition (a) is per template ("some
    template of the type has a context … whose commit is required under
    that template … at which the item accepts every value of R_T on every
    legal binding"). §4 option 4 switches "the templates that have such a
    context". The defect is in the argument that leads there. §3's
    reading of link (i) is the step that licenses option 4, and as
    written it rests on a claim the cited rule contradicts. The case
    analysis of §2 (cases (a) and (b)) inherits the same reading.
  - Fix: define the range condition for a pair (template, context), with
    "legal binding" read under that template's law (note 69 §4 rule 1),
    and restate §2's second bullet and §3's (i) for the templates that
    meet it at h. §5 can then say "legal binding under that template".

## Checked and holding

- **§1's table and figures** match `translation.json` at `32c2c781`: card-drop 0 and 0.5, number-field
  0.888888 and 0.999999 for the card types; `fac.pick_side` field 0 and
  0.999999, board ineligible at 0; `cnt.choose` field 0 and 0.999956.
  R_T of `fac.pick_side` is {2, 3, 4}, so "1 − 1/3" holds with one
  binding. 10⁻⁷ and 1 − 8/10⁷ follow from the check's accepted runs over
  the field's 10⁷ responses. Eleven types have |R_T| = 1 on the record.
  The traces back the stored route's single side (`catalog.py:1977`) and
  `choose_checked` (`compare(n)` writes the relations that
  `cnt.decide_keep` reads).
- **"The item's verdict … can remove a zero … but never create one."**
  This follows: fewer accepted acts in W_h can only raise e_h.
- **§3's quotation of note 78 §7.2** is verbatim, and its three links are
  a fair reading of the paragraph. The rule 11 order (drag count before
  e; e is the fourth criterion after feasibility) matches note 15 §7.18
  rule 11, so §6's "card-drop is their only drag" and the tie of every
  build follow on the record as it now counts.
- **Note 91** (§2, rules 4 and 5) gives freeness per commit over Θ, with
  one binding. Note 98's use of it is faithful, and its §4 note on the
  difference is correct.
- **§4 option 4 against options 2, 3 and 5**, given X1's fix, is a
  consistent application of the three links: (b) is exactly the
  condition for the type to pin every build. The claim that options 2–4
  coincide on grade 4's record holds. No |R_T| ≥ 2 type other than
  `cnt.choose` and `fac.pick_side` has a zero among its eligible
  candidates, and §1 reads both of those by the item's verdict.
- **Note 99.** At `32c2c781`, note 99 proposed a rule "for every type"
  that drops note 98's condition (b), and it cited note 98 §4 option 2
  as support, an option that note 98 now rejects. That contradicted
  note 98 §5's "Types with |R_T| = 1 stay under note 78 §7.2 (note 99)".
  Note 99's round 2 (`7422ca5`) withdrew that rule: note 99 is open, and
  it leaves |R_T| = 1 under §7.2 until bindings are counted. So the
  pointer now holds, and I record no finding for it.

## Handed on

- `note 99`: its §3 options for |R_T| = 1 (2: per template; 3: per type,
  "every one of its templates has such a context") do not include note
  98's option 4 form, a per-template switch conditioned on every
  selectable template being at 0. Its §4 also describes note 98 §4 as
  choosing "the per-template reading". If note 98's derivation from
  §7.2's three links is sound, it bears on note 99's "nothing in the text
  decides between options 2 and 3".
- `note 98 §6` (residual, not a finding on the record): note 99 §3
  reports that bindings, once counted, may lift card-drop above 0 at the
  three card-type contexts. So §6's "rule 11's fourth criterion still
  ties every grade 4 build" holds only for the record as it counts today,
  and §7's first item should say so once that count exists.
- `note 98 §1` (optional): the grade 4 record's refusal of `cnt.choose`
  and `fac.pick_side` is now a decision on main (2026-11-30 "Grade 4's
  record refuses a type with no feasible template and its families…").
  It can be cited in place of the thread's message, though
  `translation.json` has not yet been rerun.
