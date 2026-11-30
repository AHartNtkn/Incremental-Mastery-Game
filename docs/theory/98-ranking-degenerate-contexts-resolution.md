# 98. Ranking evidence where every in-range response is correct

**Status:** research (Claude, 2026-11-30); proposed rule, awaiting its theory review (two independent reviewers, decision 2026-11-30 "Two independent reviewers read each review round of a theory note"). Governs: note 78 rule 4; note 15 §7.18 rule 11 (largest least e). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 78 rule 4 ranks a template, for rule 11's "largest
minimum of e over required contexts", under a blind responder uniform on
the template's responses that lie in the type's result set R_T. At some
contexts every such response is correct, so the ranking e there is 0 for
every template. Should rule 11 rank on that 0, or does note 78's own
exception for |R_T| = 1 cover these contexts?

## 1. What was measured

Grade 4's record at 53b6114d (the grade 4 thread's measurement, checked
here on `content/grade4/procedure/translation.json`):

- 190 step types. Four have a best ranking e of 0 in their preferred mode:
  `card.largest_left`, `card.smallest_left` (drag, card-drop: e 0, e_declared
  0.5), `cnt.choose` and `fac.pick_side` (entry, number-field: e 0,
  e_declared 0.999956 and 0.999999).
- So e* = min over types of the best e = 0. Every feasible candidate of
  every type ties on rule 11's fourth criterion, which then separates
  nothing for the whole build; the remaining criteria (here C and the
  code, after procedure-p 09f8e81f made that search exact) choose alone.

## 2. Where the zero comes from

Rule 4's ranking law at a context h is uniform on W_h, the template's
responses at h that lie in R_T, and g_h = |accepted ∩ W_h| / |W_h|. Then
e_h = 0 exactly when every response in W_h is accepted.

- Card-drop: the cards {0, 5} with R_T = {1, …, 9} give W_h = {5}, the
  answer.
- Number-field: the field's responses are R_T itself
  (`content/grade4/procedure/tools/translate.py`, `rank = 1 − max accepted
  / |R_T|`), so e_h = 0 where every value of R_T is accepted at h.

Rule 8's declared law at the same contexts is positive (the e_declared
values above), so the zero is the ranking convention's, not the item's.

## 3. What note 78 says about it

Note 78 §7.2 declares the convention ("the restriction is a choice,
stated as one") and gives one exception:

> **Where |R_T| = 1 the convention does not apply.** There, knowing the
> range is knowing the answer. … A blind responder who knew it would have
> the skill, and every template's ranking e would be 0. Under rule 11's
> "largest least e over required contexts", that would give every grade 4
> build a least ranking e of 0, and the criterion would stop separating
> anything. So for these types the ranking uses rule 8's declared law
> unchanged.

The stated reason is a property of the guess, not of the count |R_T|:
the convention's blind responder, by knowing R_T, knows the answer. At a
context where every response in W_h is correct, knowing R_T is knowing
the answer at h, which is that reason, at h. |R_T| = 1 is the case where
it holds at every context of the type. The consequence §7.2 gives for
rejecting the convention there, "the criterion would stop separating
anything", is what §1 measures. The text therefore covers these contexts;
it was written at the type level because |R_T| = 1 was the case in view.

## 4. The options, evaluated

1. **Status quo** (rank on 0). e* = 0, the fourth criterion is vacuous for
   all 190 types, which is the outcome §7.2 rejects.
2. **Per-context exception** (rule 8's declared law at a context where
   every response in W_h is correct; rule 4's law elsewhere). The four
   types' ranking e is then taken over contexts at which it is positive
   under one law or the other; rule 8 already guarantees e_declared > 0 at
   every required context of a feasible candidate, so e* > 0 again and
   the criterion separates. This is §7.2's reason applied where it holds.
3. **Leximin over types** (compare the sorted vector of type minima).
   Changes rule 11's "largest minimum" itself for every subject; nothing
   in note 78 or §7.18 supports it, and it would still rank on the zeros.
4. **Leave the type out of the minimum.** Note 78 kept |R_T| = 1 types in
   the criterion under the declared law rather than dropping them; this
   would depart from that.

Option 2 is the one the text gives; the others either keep the rejected
outcome (1, 3) or depart from §7.2's handling (4). No well-defined
question is left for the researchers (research-asks.md A4: the
derivation decides).

This differs from note 91. A free commit (note 91) is one where every
*legal* response is correct, under the declared law; it carries no
evidence under any law and is not required. Here only the in-range
responses are all correct; the declared law still separates, so the
context stays required and is ranked by that law.

## 5. Rule

**Note 78 rule 4, amended.** For a type with |R_T| ≥ 2, rule 11's
"largest least e" uses g under the blind law uniform over the template's
responses in R_T, except at a context where every such response is
accepted: there it uses rule 8's declared law. For |R_T| = 1 it uses rule
8's declared law (the case where the exception holds at every context).
Rule 8's feasibility is unchanged.

## 6. How it is applied

The ranking e is computed by the subject's rank stage (grade 4:
`content/grade4/procedure/tools/translate.py` and `tools/rank.py`, the
grade 4 thread's tools). `procedure/construct.py` reads `e` and is
unchanged. Until the rank stage applies §5, grade 4's selection is
decided with a vacuous fourth criterion.

## 7. What this leaves open

The effect on grade 4's selection is measured when the rank stage
reruns: how many types change template once e* is positive.
