# 99. Ranking a one-result type where the operands can be bound more than one way

**Status:** resolution (Claude, grade 4 thread, 2026-11-30); proposed rule, awaiting its two-reviewer theory review (decision "Two independent reviewers read each review round of a theory note"). Governs: note 78 §7.2 at contexts with more than one legal binding; grade 4's rank stage and record. Handed on by note 98 §7 (its reviews 17 and 18, U1).

**The question.** Note 78 §7.2 ranks every template of a type with |R_T| = 1 under rule 8's
declared law, because "knowing the range is knowing the answer … every template's ranking e would
be 0". Once note 69 §4 rule 4 counts binding alternatives, that premise holds only at a context
with one legal binding: where the operands can be bound more than one way, a blind responder who
knows the one value of R_T still has to bind the right operands, and rule 4's e at that context is
above 0. Does a |R_T| = 1 type keep rule 8's law at those contexts?

## 1. What is measured

On grade 4's traces, `sub.self`, `div.self` and `frac.as_whole` have |R_T| = 1 (results {0}, {1}
and the one whole). Of their 96 occurrences, 95 have another numeric carrier on the display, so
more than one binding of the ports is legal there; one has no other carrier (note 98 reviews 17
and 18, U1).

Grade 4's evidence does not yet count bindings at all. Its candidates count the responses at each
commit, and the drag templates' pick law is still prose ("the step's input carriers, as one
group"). Note 69 §5 lists the pick and drop law as data as an input the translate stage owes;
until it exists, every context counts as note 69 §4 rule 4's last sentence says ("a context whose
only legal binding is the trace step's counts as it does now").

## 2. The options

1. **Status quo, §7.2 as written.** Every template of a |R_T| = 1 type is ranked under rule 8's
   law at every context, whatever the bindings.
2. **§7.2's reason applied where it holds, per template** (note 98 §5's rule with "|R_T| ≥ 2"
   dropped). A template that has a context, required under it, at which the item accepts every
   value of R_T on every legal binding is ranked under rule 8's law at every context. Every other
   template keeps rule 4's law, uniform over (binding, response in R_T) pairs.
3. **Per context** (rule 8's law at the one-binding contexts, rule 4's at the others, inside one
   template's least).

Evaluated:

- Option 3 mixes two laws inside one template's minimum. Note 98 §4 set it aside for that reason,
  and nothing here differs.
- Option 1 keeps the exception where its reason fails. At a context with b ≥ 2 legal bindings and
  |R_T| = 1, the item accepts the value only on the trace's binding (note 69 §4 rule 2). A wrong
  binding with the right value is a wrong act. So knowing R_T is not knowing the answer, and rule 4's
  e there is 1 − a/b > 0, with a the bindings that are an enabled step of an alive method. §7.2's
  stated consequence ("every template's ranking e would be 0") then fails for a template all of
  whose required contexts have b ≥ 2, and nothing in note 78 ranks such a template by rule 8's law
  except the premise that fails.
- Option 2 keeps the exception exactly where its reason holds. At a required one-binding context of
  a |R_T| = 1 type, the item accepts the one value on the one binding, so knowing R_T is knowing the
  answer. That template's least under rule 4 is then 0, §7.2's consequence, and it is ranked under
  rule 8's law at every context, as note 98 §4 option 2 argues for |R_T| ≥ 2 (one such context
  suffices). A template without such a context keeps rule 4, which counts only functional foils:
  here, the wrong bindings.

Option 2 is note 78's own reason applied to the cases it reaches, and it makes one rule for every
|R_T| (note 98 §5's condition, "the item accepts every value of R_T on every legal binding", already
covers |R_T| = 1 once bindings are counted). The derivation decides, so no question is left for
the researchers (research-asks.md A4).

## 3. Rule

**Note 78 rule 4 and §7.2, amended (with note 98 §5).** For every type, rule 11's "largest least e"
uses g under the blind law uniform over the template's (binding, response) pairs with the response
in R_T, except for a template that has a context, required under it (note 91 §2), at which the item
accepts every value of R_T on every legal binding. That template is ranked under rule 8's declared
law at every context. A type with |R_T| = 1 is no longer an exception of its own: its templates
fall under the exception exactly when they have a required one-binding context. Rule 8's
feasibility is unchanged.

## 4. How it is applied, and what it changes on grade 4

The rank stage applies it (grade 4: `tools/rank.py` and `tools/record.py`), and only once bindings
are counted (note 69 §4 rule 4). That needs the pick and drop law as data and the legal bindings
from the productions' port sorts (note 69 §5). Until then every grade 4 context counts as one
binding, and the rule gives §7.2's result unchanged: every template of a |R_T| = 1 type has a
required one-binding context, so it is ranked under rule 8's law.

Once bindings are counted, the rule would rank the templates of `sub.self`, `div.self` and
`frac.as_whole` under rule 4 unless they have the one one-binding occurrence. It does not change
grade 4's selection. Rule 11's fourth criterion is pinned at e* = 0 by the card types' card-drop
(note 98 §6), so no build is separated by e, and these types' ranking e does not enter any
comparison that decides.

## 5. What this leaves open

- **Counting bindings in grade 4's evidence** (note 69 §4 rule 4, §5): the pick and drop law as
  data, and m and a over bindings for every type, not only these three. This is grade 4's
  translate stage's owed work, and the rule above takes effect with it.
- Whether rule 11's maximin should be compared otherwise when one template's honest zero pins it
  (note 98 §7, first item) is not this note's question.
