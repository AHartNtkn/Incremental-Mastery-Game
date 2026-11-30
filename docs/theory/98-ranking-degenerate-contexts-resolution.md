# 98. Ranking evidence where every in-range response is correct

**Status:** research (Claude, 2026-11-30); proposed rule, round 10 of its theory review (two independent reviewers, decision 2026-11-30 "Two independent reviewers read each review round of a theory note"). Round 1 failed ([review 1](../reviews/theory/98-ranking-degenerate-contexts-review-1.md) F1, F2; [review 2](../reviews/theory/98-ranking-degenerate-contexts-review-2.md) K1, K2); round 2 failed on [review 4](../reviews/theory/98-ranking-degenerate-contexts-review-4.md) L1, L2; round 3 failed on [review 5](../reviews/theory/98-ranking-degenerate-contexts-review-5.md) M1 (this status line) and [review 6](../reviews/theory/98-ranking-degenerate-contexts-review-6.md) M1, M2 ("accepted" is the item's verdict, note 91 §2); round 4 failed on [review 8](../reviews/theory/98-ranking-degenerate-contexts-review-8.md) N1 (under which template a context is required) and [review 7](../reviews/theory/98-ranking-degenerate-contexts-review-7.md) N1 (cnt.choose by the item's verdict); round 5 failed on [review 9](../reviews/theory/98-ranking-degenerate-contexts-review-9.md) and [review 10](../reviews/theory/98-ranking-degenerate-contexts-review-10.md) P1 (a grade 4 record cited that is not on main); round 6 failed on [review 11](../reviews/theory/98-ranking-degenerate-contexts-review-11.md) Q1 (a context is free under a template whose responses there all lie in R_T, so the exception is per template) and [review 12](../reviews/theory/98-ranking-degenerate-contexts-review-12.md) R1–R3 (the same point in §§2, 4; §3's stated condition; the table's cnt.choose cell); round 7 failed on [review 13](../reviews/theory/98-ranking-degenerate-contexts-review-13.md) S1 and [review 14](../reviews/theory/98-ranking-degenerate-contexts-review-14.md) S1 (a commit is free per commit over Θ with one binding, not per instance) and S2 (which steps read cnt.choose's result); round 8 failed on [review 15](../reviews/theory/98-ranking-degenerate-contexts-review-15.md) T1 (bindings count in e_h, so the condition is on acts) and T2, and on [review 16](../reviews/theory/98-ranking-degenerate-contexts-review-16.md) T1 (§4's two definitions of a free commit without one binding); round 9 failed on [review 17](../reviews/theory/98-ranking-degenerate-contexts-review-17.md) U1 and [review 18](../reviews/theory/98-ranking-degenerate-contexts-review-18.md) U1 (|R_T| = 1 read without bindings); this revision answers them. Governs: note 78 rule 4; note 15 §7.18 rule 11 (largest least e). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 78 rule 4 ranks a template, for rule 11's "largest
minimum of e over required contexts", under a blind responder uniform on
the template's responses that lie in the type's result set R_T. Some
grade 4 types have a ranking e of 0 in their preferred mode, which makes
e* = 0 and rule 11's fourth criterion tie every build. Which of those
zeros does note 78's own exception for |R_T| = 1 cover, and which are
what rule 4 means to compute?

## 1. What was measured

Grade 4's record at 53b6114d (`content/grade4/procedure/translation.json`),
with each value recomputed rather than read off the record (round 1,
F2/K1). The table gives each value recomputed from the type's check
(`productions.py`), which matches the record except where both are given
(review 12, R3); the paragraphs below read "accepted" as the item's
verdict (note 91 §2), which decides:

| type | preferred mode | ranking e there | other templates | rule 8 (declared) |
|---|---|---|---|---|
| `card.largest_left`, `card.smallest_left` | drag, card-drop | 0 | number-field 0.888888 | card-drop 0.5 |
| `fac.pick_side` | entry, number-field | 0 on the record, by the check; see below | board ineligible | 0.999999 (1 − 8/10⁷), by the check |
| `cnt.choose` | entry, number-field | 0 on the record, by the check; see below | none | record 0.999956; recomputed from the check, 10⁻⁷, floored to 0 |

`cnt.choose` and `fac.pick_side` are settled by the item's verdict below,
not by their checks (review 7, N1).

**"Accepted" is the item's verdict, not the check's** (note 91 §2,
adopted: a response is correct only if a stored method goes on from it;
review 6, M1). The record's zero for `fac.pick_side` counts the
production's check, which accepts every whole number 2 to 9 at every
input (`tools/translate.py`, `_accepted`). But later steps read its
result, and the stored route takes one side per instance (grade 4's
`catalog.py`, `OtherRectangle.solve_all`: `dk = (big or valid)[0]`). By
the item's verdict the correct response at a context is that one side:
the field then ranks 1 − 1/3 > 0 and there is no zero, or item and
production disagree, which note 91 §2 calls an obstruction (note 69 §5).
Which of the two holds is the grade 4 thread's to measure. The item's
verdict accepts a subset of what the check accepts, so reading by it can
remove a zero the record shows but never create one: the check-based
record bounds the instances from above (review 8). Either way no
context of `fac.pick_side` accepts every value of R_T, so **it is not an
instance of the exception**.

`cnt.choose` is in the same position. Its check accepts every whole
number ≥ 1 whatever the inputs, but the stored route keeps one chosen
number per instance (grade 4's `tools/teacher.py`, `choose_checked`) and
later steps read it: the comparisons `compare(n)` writes (for example
`frac.cmp_like`, `catalog.py`) and `dec.write`; `cnt.decide_keep` reads
those comparisons, not n (review 14, S2). So by the item's verdict either one
number is correct at each context (rule 8's e about 1 − 10⁻⁷, ranking e
> 0, no zero) or item and production disagree, an obstruction (note 69
§5); note 91 cannot apply, since a later step reads the result. The
grade 4 thread reports (its message to this thread, 2026-11-30 07:42 UTC)
that it has measured both types: at every sampled commit a later step
reads the product while the check accepts more than one value, so it
records both as note 69 §5 obstructions refused under rule 7(d). That
record is not yet on main (grade 4's `translation.json` has no `refused`
entry at 056c32e3); the argument above does not rest on it, since either
outcome of the measurement leaves no context accepting every value of R_T.
Neither type is an instance of this note's exception. On grade 4's record, then, §5's exception reaches no type: it is
stated for |R_T| ≥ 2 and no such type has an instance, and the types with
|R_T| = 1 (review 5 counts eleven) are note 78's own case, which §5
extends.

## 2. The two kinds of zero

A context h is one instance of a commit, as the rank stage computes
context by context (grade 4's `tools/rank.py`). Whether a commit is
required is decided per commit over its certified Θ, not per instance:
it is free under a template only when at every θ ∈ Θ every legal
response is correct and the route continues from it, with one binding
(note 91 §2, its rule 4: a commit with more than one legal binding is
required; rule 5; §7.18 rule 8 as amended), and a
template's least e runs over every instance of its required commits.
The player's alternatives at h are acts (b, r): a legal binding b of the
step's inputs and a response r of the template, and g and e count both
(note 69 §4 rules 1, 2 and 4). Rule 4's ranking law at h is uniform on
W_h, the template's acts at h whose response lies in R_T; e_h = 0 exactly
when every act in W_h is accepted. Throughout, "the item accepts every
value of R_T at h" means on every legal binding: every act (b, v) with b
a legal binding at h and v ∈ R_T is accepted (by the item's verdict). With
one legal binding this is every value of R_T; with more, a wrong binding
fails under both laws and the condition fails with it (review 15, T1).
A zero of e_h happens in two different ways.

- **The template's zero (card types).** With cards {0, 5} and
  R_T = {1, …, 9}, card-drop's only other response, 0, lies outside R_T,
  so W_h = {5}. The number field at the same context still ranks
  1 − 1/9. The zero is card-drop's: its only foil is one "no guesser who
  knows the question would pick" (note 78 §6 item 2), which is exactly
  what rule 4 was adopted to discount. Rule 4 computes what it is meant
  to here.
- **The range's zero.** At a context h where the item accepts every
  value of R_T, W_h is all accepted for every template, whatever its
  responses, and every template whose commit is required ranks 0 at
  h under rule 4. Two cases then differ under rule 8's declared law. (a)
  A template with a legal response at h outside R_T: the declared law
  separates at h, and the zero is rule 4's alone. (b) A template whose
  legal responses at h all lie in R_T (a number board whose detents are
  R_T, note 78 rule 5): every legal act at h is correct, so e_h = 0
  under the declared law too, if its commit is required; its least is 0
  under either law, and rule 8's feasibility refuses it (review 13, S1).
  Its commit is free, and h unranked, only if every instance of the
  commit accepts every value of R_T and the commit has one binding
  (review 11, Q1; review 14, S1).
  With |R_T| = 1 every context with one legal binding accepts all of
  R_T; a context with more than one legal binding does not, since a
  wrong binding fails (review 17, U1). On grade 4's record no type with
  |R_T| ≥ 2 has such a context once "accepted" is the item's verdict
  (§1: `fac.pick_side` and `cnt.choose` are not instances).

## 3. What note 78 says, and which zeros it covers

Note 78 §7.2:

> **Where |R_T| = 1 the convention does not apply.** There, knowing the
> range is knowing the answer. … A blind responder who knew it would have
> the skill, and every template's ranking e would be 0. … So for these
> types the ranking uses rule 8's declared law unchanged.

The exception's stated condition is |R_T| = 1; its stated reason is that
knowing R_T is then knowing the answer, and its stated consequence is
that the ranking e is then 0. Extending it beyond |R_T| = 1 is this
note's step, derived from that reason (§4), not note 78's text (review
12, R2). With
|R_T| = 1 that reason holds at every context with one legal binding,
and there the consequence holds for every template whose commit is
required. At a context with more than one legal binding a wrong binding
fails, so rule 4's e_h can be above 0 there (review 17, U1); §7.2 ranks
the whole type under rule 8's law all the same, and this note leaves
that as note 78 states it (§7). A context at which the item accepts every value of R_T
with |R_T| ≥ 2 gives the same reason at that context, and its consequence
holds for every template under which that context's commit is required
(§2); under a template whose commit is free, the context is not ranked
at all.
None is on grade 4's record (§1). The card types are not covered: the
number field separates there, no context makes knowing R_T knowing the
answer, and the card-drop's zero is rule 4's verdict on that
template (round 1, F1/K2).

## 4. The options, evaluated

1. **Status quo.** A template with a required context accepting all of
   R_T would rank 0, the case §7.2 rejects; the card types rank 0 on
   card-drop.
2. **Template-level exception, on §7.2's reason** (a template with a
   context, required under it, at which every value of R_T is accepted
   ranks under rule 8's law at every context). At such a context knowing
   R_T is knowing an accepted answer, §7.2's reason; and since rule 4's e
   is a least over required contexts, that template's ranking e is then
   0, §7.2's stated consequence (review 4, L1: one such context suffices,
   not every context). A template whose commit is free there (§2's definition: at every
   instance every legal act is accepted, with one binding, note 91 §2 and
   its rule 4; review 15, T2; review 16, T1) keeps
   rule 4, since for it the context is not ranked; switching it too would
   count, at its other commits, the out-of-range foils rule 4 discounts,
   on a template §7.2's reason does not reach (review 11, Q1). A template
   of §2's case (b) is switched, and the switch changes nothing for it:
   its least is 0 under either law (review 13, S1). With |R_T| = 1 this switches every template
   with a required one-binding context, which is narrower than §7.2 as
   written (the whole type; review 17, U1); §5 leaves |R_T| = 1 to §7.2
   and applies only to |R_T| ≥ 2. Leaves the card types to
   rule 4. One law per template, so no template's minimum mixes laws;
   the minimum over types already compares rule 8's law with rule 4's
   across types, as §7.2 does.
2′. **Exception on §7.2's consequence alone** (a type at which every
   template's least ranking e is 0, however each zero arises). This
   differs from 2 both ways. It drops a case 2 covers: a type with a
   number board whose detents are R_T and a number field, at a commit
   with one binding every instance of which accepts all of R_T, has that commit free under
   the board, whose least can stay positive, so 2′ leaves the field at 0
   where 2 switches it (review 12, R1). (If only some instances accept
   all of R_T, or the commit has more than one binding, the board's
   commit is required, its least is 0 under
   either law, §2 case (b), and 2 and 2′ agree there; review 13, S1; review 14, S1.) And it adds the case where each template is at 0
   at its own context through its own foils, as card-drop is (§2). There no context makes
   knowing R_T knowing the answer, so §7.2's reason does not hold, and
   each zero is rule 4's verdict on that template, which F1 showed is
   what rule 4 is for. 2′ would override those verdicts; 2 does not.
3. **Per-context exception** (round 1's option 2: rule 8's law at each
   context where every response in W_h is correct). Lifts card-drop to its
   declared 0.5 by counting the very foil rule 4 discounts, and mixes two
   laws inside one template's minimum. Set aside for those two reasons.
4. **Leximin over types**, or **dropping a type from the minimum.** Set
   aside in round 1 for the reasons given there (neither is supported by
   note 78 or §7.18), and both readers agreed.

Option 2 is §7.2's reason applied where it holds, to the templates its
consequence reaches. 2′ holds on §7.2's
consequence where its reason does not, and misses a template its reason
reaches; where it adds, it overrides rule 4 at the very
foils rule 4 was adopted to discount; options 3 and 4 add to or depart
from the text. Separated so, no well-defined question is left for the
researchers on this note's question (research-asks.md A4: the derivation
decides). On grade 4's record, 2 and 2′ coincide beyond |R_T| = 1: no
type has every eligible template at 0 once `cnt.choose` and
`fac.pick_side` are read by the item's verdict (§1).

This differs from note 91: a free commit (§2's definition: at every θ
every legal act is correct by the item's verdict, with one binding) carries
no evidence under any law (review 16, T1). A commit with a context that accepts every value of
R_T but rejects some legal response (outside R_T) is required, and the
declared law separates at that context.

## 5. Rule

**Note 78 rule 4, amended.** For a type with |R_T| ≥ 2, rule 11's
"largest least e" uses g under the blind law uniform over the template's
responses in R_T, except for a template that has a context (an instance
of a commit, §2) whose commit is required
under that template (note 91 §2), at which the item accepts every value
of R_T on every legal binding (§2; accepted by the item's verdict, note
91 §2): that template, like
a template of a type with |R_T| = 1, is ranked under rule 8's declared
law at every context. The type's other templates keep rule 4. Rule 8's
feasibility is unchanged.

## 6. How it is applied, and what it changes on grade 4

The ranking e is computed by the subject's rank stage (grade 4:
`content/grade4/procedure/tools/translate.py` and `tools/rank.py`).
`procedure/construct.py` reads `e` and is unchanged.

On grade 4's record the rule changes nothing beyond the |R_T| = 1 types
note 78 already covers (§1). It does not change e* either: the card types keep card-drop's 0 (drag is ranked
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
- **Note 78 §7.2 at contexts with more than one binding.** §7.2's
  "every template's ranking e would be 0" holds only at contexts with one
  legal binding once note 69 §4 rule 4 counts bindings (reviews 17 and 18, U1:
  on grade 4's traces, of 96 occurrences of `sub.self`, `div.self` and
  `frac.as_whole`, one has no other numeric carrier). Whether |R_T| = 1
  types keep rule 8's law at the others is a question about note 78's
  rule and the rank stage, not this note's; it is handed to them.
- **`cnt.choose` and `fac.pick_side`** (§1): by the grade 4 thread's
  report, obstructions under note 69 §5 that its record will refuse under
  rule 7(d) (not yet on main); either way not this note's.
