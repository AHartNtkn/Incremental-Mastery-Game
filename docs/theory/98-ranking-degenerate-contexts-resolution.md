# 98. Ranking evidence where every in-range response is correct

**Status:** research (Claude, 2026-11-30); proposed rule, round 19 of its theory review (two independent reviewers, decision 2026-11-30 "Two independent reviewers read each review round of a theory note"). Rounds 1–18 failed; their findings, in [reviews 1–34](../reviews/theory/98-ranking-degenerate-contexts-review-1.md) (one file per review, numbered 1 to 34), are answered in the text where they are cited. Round 18 failed on [review 33](../reviews/theory/98-ranking-degenerate-contexts-review-33.md) Z1 (the anchor read by the check, not the item's verdict) and Z2 (the record file's history) and [review 34](../reviews/theory/98-ranking-degenerate-contexts-review-34.md) G1 (the anchor's bindings) and G2 (the same history); this revision answers them. Round 17: [review 31](../reviews/theory/98-ranking-degenerate-contexts-review-31.md) passed (its notes N1, N2 taken), [review 32](../reviews/theory/98-ranking-degenerate-contexts-review-32.md) failed on P1 (link (iii) read in rule 11's order: drag before e) and P2 (the cnt.choose anchor), answered. Round 16 failed on [review 29](../reviews/theory/98-ranking-degenerate-contexts-review-29.md) W1 and [review 30](../reviews/theory/98-ranking-degenerate-contexts-review-30.md) W1, W2 (the stored record does not yet refuse the two types; the stage that writes e), with its notes N1, N2 taken, answered. Governs: note 78 rule 4; note 15 §7.18 rule 11 (largest least e). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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
The record decision cited below takes the obstruction branch for both types (review 30, W1). The item's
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
number is correct at each context (rule 8's e about 1 − 10⁻⁷, ranking e above
0, no zero) or item and production disagree, an obstruction (note 69
§5); note 91 cannot apply, since a later step reads the result. The
grade 4 thread reports (decision 2026-11-30 "Grade 4's record refuses a
type with no feasible template and its families, and selects over the
rest", `tools/record.py`; review 24, O3) that a type is refused "where its check accepts more than one value at a
commit whose product a later step reads"; `record.py` records one such
commit per type as its witness, and computes one for both types. That a
later step reads the product at every bank commit follows from the
routes themselves: `choose_checked` always runs `compare(n)`, and in
`OtherRectangle.solve` every `pick_side` is followed by `test.divides` or
`divide`, which read K (review 26, QQ1). The anchor `anchor-cnt.choose`
is the exception: its only step s1 gives 33 and nothing reads it (review
32, P2). The check accepts every value there, but the item's verdict
does not: an act that is production-correct but on no alive method is
wrong (note 69 §4 rule 2), and the anchor's one stored method has
s1 = 33, so the item accepts 33 only. Item and check disagree there too,
the obstruction of note 91 §2, and the anchor is no instance of the
exception (review 33, Z1). It would fail the range condition on bindings
as well: number-field's law binds one visible carrier per port, and the
anchor's givens 17 and 49 give more than one legal binding, of which only
the stored one is on an alive method (review 34, G1). That
record is not yet written (grade 4's `translation.json` has no `refused`
entry at 8da3344f); the argument above does not rest on it, since either
outcome of the measurement leaves no context accepting every value of R_T.
Neither type is an instance of this note's exception. On grade 4's record, then, §5's exception reaches no type: it is
stated for |R_T| ≥ 2 and no such type has an instance, and the types with
|R_T| = 1 (review 5 counts eleven) are note 78's own case, which §5
extends.

## 2. The two kinds of zero

**Terms.** A context h is one instance of a commit, as the rank stage
computes context by context (grade 4's `tools/rank.py`). The player's
alternatives at h are acts (b, r): a legal binding b of the step's inputs
and a response r of the template; g and e count both (note 69 §4 rules
1, 2 and 4). Whether a commit is required is decided per commit over its
certified Θ, not per instance: it is free under a template only when at
every θ ∈ Θ every legal act is correct by the item's verdict and the
commit has one legal binding (note 91 §2, its rules 4 and 5; §7.18 rule 8
as amended). A template's least e runs over every instance of its
required commits. Rule 4's ranking law at h is uniform on W_h, the
template's acts at h whose response lies in R_T; e_h = 0 exactly when
every act in W_h is accepted.

**The range condition.** It belongs to a template and a context, not to
a context alone, since legal bindings come from the template's pick and
drop law (note 69 §4 rule 1; grade 4's `conventions.laws`: number-field
and number-board bind ports from any carrier, tile-to-cell and card-drop
from one; review 21, X1). A template T meets it at h when, on every
binding b legal at h under T's law, the item's verdict accepts every
v ∈ R_T as the step's result, whether or not T can produce v on b (review
15, T1). It is a property of the item on T's bindings, not of T's acts:
card-drop at cards {0, 5} does not meet it, since the item accepts 5 and
not every value of R_T (review 24, O2). With one
legal binding this is every value of R_T. With more, it also asks that
every value be accepted on each other binding; a binding on which no
alive step takes the act fails it (note 69 §4 rule 2). Whether two
bindings can both be alive steps at a stored instance is not measured
here (review 19's residual, handed to note 99).

A zero of e_h happens in two different ways.

- **The template's zero (card types).** With cards {0, 5} and
  R_T = {1, …, 9}, card-drop's only other response, 0, lies outside R_T,
  so W_h = {5}. The number field at the same context still ranks
  1 − 1/9. The zero is card-drop's: its only foil is one "no guesser who
  knows the question would pick" (note 78 §6 item 2), which is exactly
  what rule 4 was adopted to discount. Rule 4 computes what it is meant
  to here.
- **The range's zero.** If T meets the range condition at h, W_h is all
  accepted for T, and if h's commit is required under T, T ranks 0 at h
  under rule 4. Another template of the same type may not meet it at h,
  through a binding its law allows and T's does not. Under rule 8's
  declared law two cases differ. (a) A template with a legal act at h
  whose response lies outside R_T: the declared law separates at h, and
  the zero is rule 4's alone. (b) A template whose legal responses at h
  all lie in R_T (a number board whose detents are R_T, note 78 rule 5):
  every legal act at h is correct, so e_h = 0 under the declared law
  too; its least is 0 under either law, and rule 8's feasibility refuses
  it (review 13, S1). Its commit is free, and h unranked, only if it meets
  the range condition at every instance and the commit has one binding
  (review 11, Q1; review 14, S1).

With |R_T| = 1 a template meets the range condition at every context
where its law gives one legal binding; where it gives more, it may not (reviews 17 and 18, U1; note 99).
On grade 4's record no type with |R_T| ≥ 2 has a template meeting it at
any context once
"accepted" is the item's verdict (§1: `fac.pick_side` and `cnt.choose`
are not instances).

## 3. What note 78 says, and which zeros it covers

Note 78 §7.2's exception paragraph, in full (review 22, Y2):

> **Where |R_T| = 1 the convention does not apply.** There, knowing the
> range is knowing the answer. For `ang.straight` the range {180} *is* the
> fact. A blind responder who knew it would have the skill, and every
> template's ranking e would be 0. Under rule 11's "largest least e over
> required contexts", that would give every grade 4 build a least ranking
> e of 0, and the criterion would stop separating anything. So for these
> types the ranking uses rule 8's declared law unchanged. That is today's
> rule, under which their e is positive.

The exception's stated condition is |R_T| = 1. Its argument has three
links (review 19, V1): (i) knowing R_T is knowing the answer; (ii) so
every template's ranking e is 0; (iii) so, under rule 11's maximin over
types, every build's least ranking e is 0 and the criterion stops
separating. "So" switches the law on (iii). Extending the exception
beyond |R_T| = 1 is this note's step, derived from that argument, not
note 78's text (review 12, R2). Whether |R_T| = 1 itself meets (i) and
(ii) at contexts with more than one binding is note 99's question.

With |R_T| ≥ 2, (i) holds for a template at a context where that
template meets the range condition and the commit is required under it
(§2). (iii) is about the builds rule 11 compares, so it is read in rule
11's order (review 32, P1): rule 11 ranks drag count before e, and
`construct.joint_best` keeps only a type's drag templates when it has a
feasible one. Call a template *selectable* for the type when rule 11 can
select it: with a feasible drag template, the type's feasible eligible
drag templates; otherwise its feasible eligible templates. (ii) and
(iii) hold for the type exactly when every selectable template has least
ranking e 0; then the type pins every build's minimum at 0, as §7.2
says. If some selectable template stays positive (a feasible board, free
at that commit by §2 case (b)'s free branch, beside a number field the
range condition reaches), the type does not pin the builds, (iii) fails,
and the field's zero is what rule 4 reports: a responder who knows R_T
is correct there, which is what rule 4 measures, the same standing as
card-drop's zero. Conversely, a tray (one binding) meeting the range
condition, with the board infeasible and the field positive on its
other bindings, is the type's only selectable template, and all three
links hold. The card types meet (ii) and (iii) in this order, since
card-drop is their only drag and is at 0, but not (i): no context makes
knowing R_T knowing the answer, and card-drop's zero is rule 4's verdict
on that template (round 1, F1/K2).

## 4. The options, evaluated

1. **Status quo.** A type whose every selectable template is at 0, some
   through a required context at which it meets the range condition, pins every build at 0:
   the case §7.2 rejects. The card types rank 0 on card-drop.
2. **Reason alone, per template** (a template with a required context
   at which it meets the range condition ranks under rule 8's law). Switches the
   field beside a positive feasible board, where (iii) fails: it overrides rule
   4's verdict with no link of §7.2 behind the override (review 19, V1).
3. **Consequence alone** (2′ of earlier rounds: a type at which every
   selectable template's least ranking e is 0, however each zero
   arises). Switches a type whose templates are each at 0 through their
   own foils, as card-drop is, where (i) fails: no context makes knowing
   R_T knowing the answer, and each zero is rule 4's verdict on that
   template, which F1 showed is what rule 4 is for.
4. **Reason and consequence together** (2″, review 19): when (a) some
   template of the type has a required context at which it meets the
   range condition and (b) every selectable template's (§3, in rule 11's order) least
   ranking e is 0,
   the templates that have such a context rank under rule 8's law; the
   type's other templates keep rule 4. This follows all three links of
   §7.2 and switches nothing where one fails. The switch stays per
   template: a template with no such context is at 0 through its own
   foils, rule 4's verdict, and switching it would count at its commits
   the out-of-range foils rule 4 discounts (review 11, Q1). A template of
   §2's case (b) is switched and stays at 0, since its least is 0 under
   either law (review 13, S1). One law per template, so no template's
   minimum mixes laws; the minimum over types already compares rule 8's
   law with rule 4's across types, as §7.2 does.
5. **Per-context exception** (rule 8's law at each context where every
   act in W_h is correct). Lifts card-drop to its declared 0.5 by
   counting the very foil rule 4 discounts, and mixes two laws inside one
   template's minimum. Set aside for those two reasons.
6. **Leximin over types**, or **dropping a type from the minimum.** Set
   aside in round 1 (neither is supported by note 78 or §7.18).

Option 4 is §7.2's argument applied where each of its links holds;
options 2 and 3 each switch where one link fails, overriding rule 4's
verdict; options 5 and 6 add to or depart from the text. Separated so,
no well-defined question is left for the researchers on this note's
question (research-asks.md A4: the derivation decides). On grade 4's
record options 2 and 4 coincide, switching nothing: no template of a
type with |R_T| ≥ 2 meets the range condition at any context (§1).
Option 3 would switch the card types, whose only selectable template,
card-drop, is at 0, lifting it to its declared 0.5 by the foil rule 4
discounts; that is the override for which it is set aside. And
`cnt.choose` and `fac.pick_side` leave none of the options anything to
switch by §1's two branches: either one value is correct by the item's
verdict and the field ranks above 0, or the type is an obstruction that
`record.py` (at 2927084) refuses, and a refused type is not ranked. The
stored record (53b6114d; `translation.json` changed at effa5120, but the rows read here are the same through 8da3344f; reviews 31 N2, 33 Z2) predates
that and still ranks both fields at 0; on it option 3 would switch them too,
which is why the record is read by the item's verdict here (reviews 25
N1, 28 N1, 29 W1).

This differs from note 91: a free commit (§2) carries no evidence under
any law. A commit with a context at which a template meets the range condition
but has a legal act whose response lies outside R_T is required, and the declared
law separates at that context.

## 5. Rule

**Note 78 rule 4, amended.** For a type with |R_T| ≥ 2, rule 11's
"largest least e" uses g under the blind law uniform over the template's
acts whose response lies in R_T, except when both (a) some template of
the type has a context (an instance of a commit, §2), whose commit is
required under that template (note 91 §2), at which the item accepts
every value of R_T on every binding legal under that template's law (§2;
by the item's verdict, note 91 §2), and (b) every template selectable for the type in rule 11's order (§3: with
a feasible drag template, its drag templates; eligible, and feasible
under rule 8; eligibility read, where note 80
rule 6 (§7.18 rule 11, amendment (iv)) compares ranking e, under rule 4's law before any switch,
since (b) asks whether that law pins every build; review 26) has least
ranking e 0 under this
law. Then each template that has such a context is ranked under rule 8's
declared law at every context, as a type with |R_T| = 1 is under note 78
§7.2; the type's other templates keep rule 4. The selection then reads
the switched e (review 30, N2). Rule 8's feasibility is unchanged. Types with |R_T| = 1 stay under note 78 §7.2 (note 99).

## 6. How it is applied, and what it changes on grade 4

The ranking e of each context is computed by the subject's rank stage
(grade 4: `tools/rank.py`); the e that `procedure/construct.py` reads is
written by the record stage (grade 4: `tools/record.py`), which is where
conditions (a) and (b) of §5 will be evaluated, once it counts bindings
(note 99 §2; reviews 30 W2, 31 N1).
`procedure/construct.py` is unchanged.

On grade 4's record the rule changes nothing beyond the |R_T| = 1 types
note 78 already covers (§1). It does not change e* either. On the record as it counts today, which
counts responses only, the card types keep card-drop's 0 (drag is ranked
before e and card-drop is their only drag), so rule 11's fourth criterion
ties every grade 4 build, by rule 4's verdict on card-drop. Whether the tie
holds with bindings counted depends on card-drop's pick law, and three
reviewers read that law three ways with three different counts (reviews
22 Y1, 23 Z1, 24 O1); it is measured on the record that counts bindings
(note 99), and this note makes no claim about it. Either way the rule of §5 does not reach the card types: no template of
theirs meets the range condition (§2), so condition (a) fails, although
(b) holds for them in rule 11's order (§3).

## 7. What this leaves open

- **A minimum pinned by one template's honest zero.** With the card types
  at 0 (on the response-only record; with bindings counted it is
  measured on note 99's record, §6), rule 11's "largest minimum of e" separates no grade 4 build. That
  follows from rule 11's order as written (drag count before e; a maximin
  over types), not from a misapplied convention, so it is not this note's
  question. Whether it decides anything that matters (which templates
  would change if e were compared otherwise) is measured once grade 4's
  record reruns; if it does, it is a question about rule 11's order for
  the researchers (research-asks.md), not for this note.
- **Note 78 §7.2 at contexts with more than one binding.** §7.2's
  "every template's ranking e would be 0" holds only at contexts meeting
  the range condition once note 69 §4 rule 4 counts bindings (reviews 17
  and 18, U1: on grade 4's traces, of 96 occurrences of `sub.self`,
  `div.self` and `frac.as_whole`, one has no other numeric carrier), and
  whether two bindings can both be alive steps is unmeasured (review 19).
  Both are [note 99](99-ranking-one-result-many-bindings-resolution.md)'s.
- **`cnt.choose` and `fac.pick_side`** (§1): by the grade 4 thread's
  report, obstructions under note 69 §5 that its record will refuse under
  rule 7(d) (not yet on main); either way not this note's.
