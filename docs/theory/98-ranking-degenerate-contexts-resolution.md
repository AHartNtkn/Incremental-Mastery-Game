# 98. Ranking evidence where every in-range response is correct

**Status:** research (Claude, 2026-11-30); proposed rule, round 2 of its theory review (two independent reviewers, decision 2026-11-30 "Two independent reviewers read each review round of a theory note"). Round 1 failed ([review 1](../reviews/theory/98-ranking-degenerate-contexts-review-1.md) F1, F2; [review 2](../reviews/theory/98-ranking-degenerate-contexts-review-2.md) K1, K2); this revision answers both. Governs: note 78 rule 4; note 15 §7.18 rule 11 (largest least e). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 78 rule 4 ranks a template, for rule 11's "largest
minimum of e over required contexts", under a blind responder uniform on
the template's responses that lie in the type's result set R_T. Some
grade 4 types have a ranking e of 0 in their preferred mode, which makes
e* = 0 and rule 11's fourth criterion tie every build. Which of those
zeros does note 78's own exception for |R_T| = 1 cover, and which are
what rule 4 means to compute?

## 1. What was measured

Grade 4's record at 53b6114d (`content/grade4/procedure/translation.json`),
with each value recomputed from the type's check (`productions.py`)
rather than read off the record (round 1, F2/K1):

| type | preferred mode | ranking e there | other templates | rule 8 (declared) |
|---|---|---|---|---|
| `card.largest_left`, `card.smallest_left` | drag, card-drop | 0 | number-field 0.888888 | card-drop 0.5 |
| `fac.pick_side` | entry, number-field | 0 | board ineligible | 0.999999 (1 − 8/10⁷) |
| `cnt.choose` | entry, number-field | 0 | none | 10⁻⁷, floored to 0 |

`cnt.choose`'s check accepts every whole number ≥ 1 whatever the inputs,
so the field accepts 9,999,999 of its 10⁷ responses: e_declared is 10⁻⁷
and the type is infeasible under rule 8. The record's 0.999956 counts
accepted values over the 435 board cells and reuses that count for the
field (`tools/translate.py` lines 309–313), a grade 4 tool defect handed
to grade 4's builder by review 1. **`cnt.choose` is therefore not an
instance of this note's question**: its zero is the item's under every
law, and it belongs to rule 8 (an obstruction, or note 91 if no legal
response is rejected).

## 2. The two kinds of zero

Rule 4's ranking law at a context h is uniform on W_h, the template's
responses at h that lie in R_T; e_h = 0 exactly when every response in
W_h is accepted. That happens in two different ways.

- **The template's zero (card types).** With cards {0, 5} and
  R_T = {1, …, 9}, card-drop's only other response, 0, lies outside R_T,
  so W_h = {5}. The number field at the same context still ranks
  1 − 1/9. The zero is card-drop's: its only foil is one "no guesser who
  knows the question would pick" (note 78 §6 item 2), which is exactly
  what rule 4 was adopted to discount. Rule 4 computes what it is meant
  to here.
- **Every template's zero (fac.pick_side).** The check accepts every whole
  number 2 to 9 at every input and R_T = {2, 3, 4}, so every value of R_T
  is accepted at every context. Then W_h ⊆ R_T is all accepted for every
  template, whatever its responses: every template's ranking e is 0.

## 3. What note 78 says, and which zeros it covers

Note 78 §7.2:

> **Where |R_T| = 1 the convention does not apply.** There, knowing the
> range is knowing the answer. … A blind responder who knew it would have
> the skill, and every template's ranking e would be 0. … So for these
> types the ranking uses rule 8's declared law unchanged.

The exception's stated condition is a property of the type: knowing R_T
is knowing an accepted answer, so that every template's ranking e is 0.
|R_T| = 1 is one case of it. `fac.pick_side` is another: every value of
R_T is accepted at every context, so a blind responder who knew R_T would
answer correctly with any template. The card types are not covered: the
number field separates there, so it is false that every template's
ranking e is 0, and the card-drop's zero is rule 4's verdict on that
template (round 1, F1/K2).

## 4. The options, evaluated

1. **Status quo.** `fac.pick_side` ranks 0 under every template, the case
   §7.2 rejects; the card types rank 0 on card-drop.
2. **Type-level exception** (§7.2's condition read as stated: a type at
   which every template's ranking e is 0, because every value of R_T is
   accepted at every context, ranks under rule 8's law, the whole type).
   Covers |R_T| = 1 and `fac.pick_side`; leaves the card types to rule 4.
   One law per type, as §7.2 does, so no minimum mixes laws.
3. **Per-context exception** (round 1's option 2: rule 8's law at each
   context where every response in W_h is correct). Lifts card-drop to its
   declared 0.5 by counting the very foil rule 4 discounts, and mixes two
   laws inside one template's minimum. Both readers showed §7.2 does not
   give it (F1, K2). Set aside.
4. **Leximin over types**, or **dropping a type from the minimum.** Set
   aside in round 1 for the reasons given there (neither is supported by
   note 78 or §7.18), and both readers agreed.

Option 2 is §7.2's condition applied where it holds, with nothing added;
options 3 and 4 add to or depart from the text. No well-defined question
is left for the researchers on this note's question (research-asks.md A4:
the derivation decides).

This differs from note 91: a free commit is one where every *legal*
response is correct under the declared law, and carries no evidence
under any law. `fac.pick_side`'s field rejects 0, 1 and every value above
9, so its commits are required and the declared law separates.

## 5. Rule

**Note 78 rule 4, amended.** For a type with |R_T| ≥ 2, rule 11's
"largest least e" uses g under the blind law uniform over the template's
responses in R_T, except for a type at which every value of R_T is
accepted at every required context: that type, like a type with
|R_T| = 1, is ranked under rule 8's declared law. Rule 8's feasibility is
unchanged.

## 6. How it is applied, and what it changes on grade 4

The ranking e is computed by the subject's rank stage (grade 4:
`content/grade4/procedure/tools/translate.py` and `tools/rank.py`).
`procedure/construct.py` reads `e` and is unchanged.

On grade 4 the rule lifts `fac.pick_side`'s number field to 0.999999. It
does not change e*: the card types keep card-drop's 0 (drag is ranked
before e and card-drop is their only drag), so rule 11's fourth criterion
still ties every grade 4 build, by rule 4's verdict on card-drop.

## 7. What this leaves open

- **A minimum pinned by one template's honest zero.** With the card types
  at 0, rule 11's "largest minimum of e" separates no grade 4 build. That
  follows from rule 11's order as written (drag count before e; a maximin
  over types), not from a misapplied convention, so it is not this note's
  question. Whether it decides anything that matters (which templates
  would change if e were compared otherwise) is measured once grade 4's
  record reruns; if it does, it is a question about rule 11's order for
  the researchers (research-asks.md), not for this note.
- **`cnt.choose`** (§1): rule 8 or note 91, once grade 4's translate stage
  counts the field's accepted responses over its own language.
