# 99. Ranking a one-result type where the operands can be bound more than one way

**Status:** research (Claude, grade 4 thread, 2026-11-30); open. Round 1 (reviews 1 and 2) failed it. Round 2, below, corrects its facts, adds the option it missed, and states what the decision waits on: grade 4's rank stage counting bindings (note 69 §4 rule 4), and then the evaluation of the options on that record (research-asks.md A4). Governs: note 78 §7.2 at contexts with more than one legal binding; grade 4's rank stage and record. Handed on by note 98 §7.

**The question.** Note 78 §7.2 ranks every template of a type with |R_T| = 1 under rule 8's
declared law. Once note 69 §4 rule 4 counts binding alternatives, its premise holds at some
contexts and not at others. At which contexts, or for which templates, does a |R_T| = 1 type keep
rule 8's law?

## 1. What note 78 §7.2 says

> **Where |R_T| = 1 the convention does not apply.** There, knowing the range is knowing the
> answer. For `ang.straight` the range {180} *is* the fact. A blind responder who knew it would
> have the skill, and every template's ranking e would be 0. Under rule 11's "largest least e over
> required contexts", that would give every grade 4 build a least ranking e of 0, and the criterion
> would stop separating anything. So for these types the ranking uses rule 8's declared law
> unchanged.

The exception has a reason (knowing R_T is knowing the answer), a consequence for the type (every
template's ranking e is 0), and a consequence for the build (every build's least is 0, and rule 11's
criterion separates nothing). Its "So" follows the last of these (reviews 1 V4 and 2 V3).

With bindings counted, the reason holds at a context exactly when the item accepts the one value of
R_T on every legal binding, that is, when a = b: every legal binding is an enabled step of an alive
method (note 69 §4 rule 2). A one-binding context is the common case of a = b, but not the
definition (review 1 V5). At a context with a < b, a wrong binding with the right value is a wrong
act, and rule 4's e there is 1 − a/b > 0.

## 2. What is measured, and what is not yet

- **The types.** R_T from the certificates has eleven types with one value: `ang.full_turn`,
  `ang.straight`, `dec.in_units`, `div.self`, `frac.as_whole`, `geo.side_count`, `pv.all_zero`,
  `pv.unit_product`, `pv.units_in`, `pv.zero_out` and `sub.self` (reviews 1 V1 and 2 V2).
- **Bindings per template.** Legal bindings are per template (note 69 §4 rule 1). The record's
  conventions state each template's pick law as data (`conventions.laws`, `law_grammar`; decision
  "Grade 4's productions declare their port sorts"), and the productions state their port sorts
  (`PORTS`, `SORTS`). Counted under them, the reviewers find more than one legal binding at 303 of
  312 bank occurrences of these types under `number-field` (which binds the ports), and one binding
  everywhere under `tile-to-cell` (which binds one cell).
- **Not yet counted by the tools.** Grade 4's rank stage and record count responses only, not
  bindings. That is a gap against note 69 §4 rule 4, whose last sentence covers only contexts that
  have one binding. It gives no interim in which a multi-binding context counts as one (reviews 1 V2
  and 2 V1). Closing it is grade 4's rank stage's work, and it changes e for every type, not only
  these eleven.

## 3. The options

1. **§7.2 as written:** every template of a |R_T| = 1 type ranks under rule 8's law.
2. **Per template, on §7.2's reason** (note 98 §5's condition for every |R_T|): a template with a
   required context at which a = b ranks under rule 8's law. The others keep rule 4, counted over
   (binding, response in R_T) pairs.
3. **Per template, on the reason and the build consequence together** (note 98's adopted option 4,
   round 12, 0f78cb10): a template switches to rule 8's law only when (a) it has a required context
   at which every act legal under its own law, with the value in R_T, is accepted, and (b) every
   selectable template of the type has least ranking e 0. Otherwise each template keeps rule 4.
4. **Per context** (mixing both laws inside one template's least): set aside for the reason note 98
   §4 gives.

Options 2 and 3 differ where a type's templates split. In `pv.zero_out` and `pv.all_zero`,
`tile-to-cell` has a = b everywhere, so it ranks 0 under rule 4, while `number-field` has a < b at
most contexts. Option 2 lifts `tile-to-cell` to rule 8's law (0.9 on the record). Option 3 leaves it
at 0, since `number-field` is not at 0. Whether the difference changes any selection depends on e* and on which types bind it, and
these can only be read once bindings are counted for every type: at the three bank contexts where a
card type is at 0, another product in R_T is on the display, so note 98 §6's pin at e* = 0 is not
shown to survive the count (review 1 V3).

## 4. What decides it

Note 98 now adopts option 3's rule for |R_T| ≥ 2 (round 12), which takes §7.2's reason and its
build consequence together. Applied to |R_T| = 1 it would make one rule for every type. Whether that
is right for |R_T| = 1, where §7.2 states the exception for the whole type, is not settled by the
text alone, and the cases where options 2 and 3 differ are only known once bindings are counted. The
order is therefore:

1. Grade 4's rank stage counts bindings under the recorded laws and port sorts, for every type.
2. Evaluate options 1 to 3 on that record (A4). If they give the same selection, the comparison does
   not decide anything that matters, and the note records that. If they differ, the question goes to
   the researchers as an ask built by `procedure/ask.py`, with the measured types and selections as
   its domain.

## 5. Handed on

- Note 69 §5's third bullet still lists the pick and drop law as owed, though grade 4 records it
  (review 2, handed on). That is note 69's text to update.
