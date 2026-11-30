# Theory review 15 of note 98: ranking where every in-range response is correct (round 8, reader G)

**Reviewer:** "Review note 98 round 8 (reviewer G)", one of the two
independent readers of round 8 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I read no review of
note 98 numbered 9 or later before recording this one, and did not see
the other reader's findings.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `9de3c6c8`, with the diff from `0cda4b0b`, against note 78 §7.2 and
its proposed rules 4–5, [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md)
§§1–2 and §5, note 69 §4 (which note 91 §2 cites for the item's verdict),
note 15 §7.18 rule 8 as amended, and grade 4's `tools/teacher.py`,
`tools/catalog.py` and `translation.json` at `9de3c6c8`.

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably note 78, note 91) give the rule it proposes?

## Verdict

Not accepted: two findings (T1, T2). T1 is on the rule's own trigger;
T2 is a leftover of the round 7 fix.

## Findings on the question

**T1. Where a commit has more than one legal binding, "the item accepts
every value of R_T" does not give e_h = 0, so §2 case (b), §4's 2′
parenthesis and the trigger of §5 do not follow.** This round adds that a
commit is free only "with one binding" (§2, from note 91 rule 4). So the
note now has required commits whose only reason for being required is a
second legal binding, and it states what happens at them:

- §2: "e_h = 0 exactly when every response in W_h is accepted"; case (b):
  "every legal response at h is correct, so e_h = 0 under the declared law
  too, if its commit is required";
- §4, 2′: "(If only some instances accept all of R_T, **or the commit has
  more than one binding**, the board's commit is required, its least is 0
  under either law, §2 case (b), and 2 and 2′ agree there …)".

The inputs say otherwise. Note 69 §4 rule 1: the item offers every legal
binding, each with every response of the template's language. Rule 2: an
act is correct only when its binding *and* response equal an enabled step
of an alive method. Rule 4: g and e, rule 11's included, "count the
binding alternatives as well as the responses". So at a context h where
the trace's binding accepts every value of R_T but another legal binding
is not an enabled step, a blind responder fails on the wrong binding under
rule 4's law and under rule 8's. Then e_h > 0 for every template, the
board's least is not 0 "under either law", and nothing about the type is
at zero there. §7.2's reason, "knowing the range is knowing the answer",
fails at h: knowing R_T does not tell the responder which operands to
bind.

The rule in §5 then misfires. Its trigger, "a context … whose commit is
required under that template … at which the item accepts every value of
R_T", is met at such an h if "accepts" is read on the trace's binding. The
template is switched to rule 8's law at every context, counting the
out-of-range foils rule 4 discounts. That is the outcome §4 option 2 sets
aside for templates "§7.2's reason does not reach", and 2 and 2′ do not
agree there: 2′ switches nothing, since no template is at 0. If instead
"accepts" is read over every legal binding, every claim above holds, but
the note does not say so.

The case lies in the rule's domain, not only in a hand-made input. Grade
4's `cnt.choose` takes two inputs of one sort in several families
(`choose_checked(t, [n1, n2], …)`, `catalog.py`), and its check accepts
every whole number whatever the inputs. The note already shows that
`cnt.choose` is no instance on other grounds (§1), so grade 4's outcome is
unchanged. The rule, though, is stated for every subject's types.

Fix: say in §2 and §5 that the condition is on acts, "at which every
legal binding with every value of R_T is a correct act by the item's
verdict", or equivalently that h has one legal binding. Then correct §2's
"e_h = 0 exactly when …" to count binding alternatives (note 69 §4 rule
4), and either drop "or the commit has more than one binding" from §4's 2′
parenthesis or limit it to the case where every binding is correct.

**T2. §4 option 2's parenthesis still defines a free commit without the
one-binding condition.** Option 2 reads: "A template whose commit is free
there (every instance accepts all of R_T and has no legal response
outside it) keeps rule 4". This round's fix for review 14 S1 puts "with
one binding" into §2 ("Its commit is free … only if every instance of the
commit accepts every value of R_T and the commit has one binding") and
into 2′, but not here. Read as written, the parenthesis calls a commit
with two legal bindings free, which note 91 rule 4 makes required. The fix
is to add "and has one legal binding", or to point to §2's condition
instead of restating it.

## Handed on

- None.

## Holds

- **Freeness under a template.** §§2 and 5 decide requiredness per
  template, citing note 91 §2. Note 91 §1 and rule 1 speak of "the type's
  other commits". But note 91 §2 defines freeness on "the item as
  compiled" and cites note 69 §4, whose rule 1 builds the legal bindings
  and responses from the template's pick and drop law and its language. So
  the legal responses at a commit depend on the template, and the
  per-template reading follows from the cited text.
- **Per commit over Θ** (§2's new opening). This matches note 91 §2 ("at
  every θ in the certified Θ"), rule 4 and rule 5, and §7.18 rule 8 as
  amended ("at every θ of Θ").
- **§1, `cnt.choose`.** Checked in `tools/teacher.py` `choose_checked`
  and `catalog.py`: `compare(n)` writes `frac.cmp_like` (or
  `compare_big`) steps that take `n` as an input. `dec.write` takes `n`.
  `cnt.decide_keep` takes the comparisons (`rels`), not `n`. The claim as
  amended holds.
- **§1, `fac.pick_side`.** The record at `9de3c6c8` gives R_T = {2, 3, 4}
  (`results`), so the field's 1 − 1/3 is right. The board is ineligible
  there with "e = 0 under rule 8's declared law". This is §2 case (b) by
  the check, and it is consistent with the note.
- **§2 case (b) with one binding.** At a required commit whose legal
  responses at h all lie in R_T and are all accepted, with one legal
  binding, e_h = 0 under rule 8's law. Rule 8 then discards the template,
  as stated.
- **§3** reads §7.2's condition, reason and consequence as note 78 gives
  them. It marks the extension beyond |R_T| = 1 as this note's own step.
- **§5** amends note 78 rule 4 within its own wording ("uses g under the
  blind law uniform over the template's responses in R_T"), apart from
  T1's trigger.
