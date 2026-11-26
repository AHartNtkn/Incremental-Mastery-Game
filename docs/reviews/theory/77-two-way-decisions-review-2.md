# Theory review: note 77, a two-way test on one feature is one unit (review 2)

**Verdict: fail.** The typing result (§§1–3, rule 1's key) holds, and
review 1's F1, F2, F4, F5 and F7 are resolved. But the rule does not
deliver the separation it is derived from: with the anchor construction
unchanged, most merged units are still anchored on items that show one
outcome (N1), rule 3 removes the decision from those anchors (N2), and
the construction §5 names is not computable on grade 4's declared bounds
(N3, the rest of review 1 F3). Reviewer: a thread that wrote neither note
77 nor review 1 (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed
at `206749e`
([note 77](../../theory/77-two-way-decisions-are-one-unit-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

N1 to N3 must be answered before adoption; N4 and N5 are corrections.

## What was checked against what

- The note against note 15 §7.9 rule 3, §7.11 item 3, §7.15 items 5, 9
  and 13, §7.16 rule 5, §7.17 items 2 and 4, §7.18 rule 8; note 38 C4;
  note 54 (C1–C4); note 56 (construct, don't check); `procedure/construct.py`
  (`step_types`, `split`, `anchor_order`); the decision of 2026-11-26
  "Grade 4's record covers the anchors…" (written anchors have a
  one-instance Θ).
- The measurements by script on main at `206749e`:
  `content/grade4/procedure/productions.py` loaded through
  `tools/teacher.py`, the 268 bank problems, `split.json`, `anchors.json`,
  `domain/families.json`. Groups were formed two ways (identical feature
  function code and closure; identical first-argument text of
  `_decision`), with the `card.decide_*_binds/free` four split by bounds
  as the note says. Both give the same groups.
- The proposed key simulated: every grouped production renamed to one
  type per group in the sampled bank's traces, then
  `construct.split` and `construct.anchor_order` run unchanged, with a
  stub that writes a single-step anchor where one is missing (as
  `split_anchor.py` does).

## Review 1's findings

| Finding | Status | Where |
|---|---|---|
| F1 note 54 misread; scope from item 13's own text | Resolved | §1 argues from item 13's text and its clause on inference commits; §2 from item 13's reasons; rule 4 records the reading in §7.17 |
| F2 rule 1 re-keyed method choices | Resolved | Rule 1 is scoped to `choose` productions with a `run`. Checked: every grade 4 method choice (`*.meth_*`, `meth.*`) has a `check` and no `run`, so the scope separates them on this subject |
| F3 key not constructible | Partly | The key stays the production id, which `construct` uses. The refusal §5 adds is not computable as stated (N3) |
| F4 option set | Resolved | Rule 1's key includes the option set (§7.15 item 5's menu class) |
| F5 when the constant responder wins | Resolved | Reproduced: 55 grouped units have an anchor; 41 anchors contain no sibling outcome, 14 do, each under the later-placed node (an anchor holds only earlier atoms, so the first-placed outcome's anchor can never hold its sibling) |
| F6 counts | Partly | 57 registered, 56 used (`cnt.decide_try_again` unused) and 54 grouped reproduce. The group count is 26, not 25 (N4) |
| F7 typing, not merging | Resolved | §3 |

## What holds

- §7.9 rule 3 types a decision by its goal and feature schema, and equal
  keys are one type; the option picked is not in the key. The grouped
  pairs share options, feature text and feature function. That a
  constant responder F is never wrong on a node keyed by outcome, on any
  item whose instances of that decision share one outcome, is right, and
  rule 8's blind law does not see it.
- Rule 2 (item 13's key kept for picks and method choices) agrees with
  note 54 C1, C2 and C4 and §7.11 item 3.
- §3: no containment edge is lost; this is typing under rule 3, not a
  co-occurrence merge.

## Findings

**N1 (the rule does not reach C4 at the lesson). Must fix.** §2 ends:
keyed by (goal, feature, option set), "the family draws x over its
support, and wherever the support has instances with different outcomes
(it does for every group above, since every member is used on the bank),
F succeeds at most at the largest outcome share". The support that has
both outcomes is the type's support over the bank. A unit is taught and
gated on its anchor (§7.3 step 4), which `anchor_order` picks as one bank
problem, and a written anchor is a single step with a one-instance Θ
(decision of 2026-11-26). Simulated under the proposed key: of the 27
merged units (the 26 groups plus `cnt.decide_keep`), 13 get a written
single-step anchor, where F passes with certainty; 10 are anchored on a
sampled problem whose trace shows one outcome, where F passes unless that
family's Θ varies the outcome at that site; 4 (`pv.decide_*`,
`cmp.decide_next_place/settled`, both `card.decide_*_binds/free` pairs)
show both. Under the outcome key the vacuous anchors were 41 of 55; under
the proposed key they are at least 13 and at most 23 of 27. So the defect
is not only in the key, as §2 says; it is also in what a decision unit's
anchor must contain, and §3's "the unit's lesson can show both outcomes"
needs to be "must". Add the rule that makes it so (for example: the
anchor of a computed decision is a family over the decision's inputs
whose certified support gives every outcome its `run` returns on the
bank, and a written anchor for such a unit is that family, not one
instance), or narrow §2's claim to what rule 1 alone gives: it removes
the node that is vacuous by construction, not vacuous anchors.

**N2 (rule 3 strips the decision from its own anchors, and is not item
13's rule). Must fix.** Rule 3: a decision "whose feature takes one value
over its family's whole support is not emitted at that site (as item
13's last paragraph says of a pick without a rival)". Three problems.
(a) Every written anchor has a one-instance Θ, so rule 3 removes the
decision from each written decision anchor (on main, the 24 bank
problems with decision steps whose family is one point are exactly the
24 written decision anchors), and `anchor_order` refuses a
written anchor that does not contain its atom. Rules 1 and 3 together
leave the 13 units of N1 with no anchor the construction accepts.
(b) Item 13's last paragraph is about the menu at a state: no other card
has a binding there. A computed decision's options are always on its
menu, so by item 13 it always has a rival. Constancy over a family's Θ
is a different condition, and the learner facing one item cannot see Θ.
(c) The decision is a step of the stored method; §7.16 rule 5 and §7.17
item 4 make every step scored work, committed before the step it
settles. Not emitting it changes the trace from the family's parameter
set, and "that site" is not defined across θ when the trace's shape
varies with θ (columns, places). If the intent is C4 (a commit whose
outcome is constant across the item's Θ does not separate), state that
directly: the commit stays on the trace and is committed, but the item is
not evidence for the decision unit and cannot be its gate. That also
feeds N1.

**N3 (the refusal in §5 is not a computation). Must fix.** §5: `construct`
refuses a `choose` production whose accepted options are a proper subset
of what its `run` returns over its declared bounds; "Grade 4's bounds are
finite, so this is decidable by enumeration". A production's bounds are
an `in_bounds` predicate, not an enumerated set, and 8 of the 26 groups
have unbounded domains: `ord.decide_*` (any list), `div.decide_*`
(dividend unbounded), `rem.decide_*`, `frac.decide_*` and
`frac.decide_num_*` (any positive integers), `mix.decide_trade/no_trade`,
`mix.decide_make_whole/keep`, `fac.decide_try/stop` (first input
unbounded). Review 1's suggested wording had the same error. A
construction that needs no enumeration does what §5 wants: a `choose`
production with a `run` declares no `picks`, and its check is
`result == run(inputs)`; `construct` refuses a `choose` production that
has both. Then one production per test is the only form that passes,
syntactically (W2, W6).

**N4 (count). Correction.** 54 used productions fall into 26 groups, not
25: 24 pairs and two triples (`frac.decide_same/scale_one/scale_both`
with `_scale`, and `frac.decide_num_same/num_scale/num_scale_both` with
`_num_scale`). The note attributes 25 to review 1 F6, which had it
wrong. Nothing else in the note depends on the number.

**N5 (say what the scope cannot enforce). Correction.** Rule 1's scope
is the semantic condition "the correct option is a function of the
inputs", read off the syntactic form "a `choose` production with a
`run`". A subject author can write such a decision as a `check` with a
condition, as the method choices are written, and it falls outside rule
1. No function decides whether a `check` admits exactly one option per
input on an unbounded domain, so state this as what the construction
cannot enforce (workflow-correction.md step 7) and leave it to the trace
review.

## The rule after the fixes

With N1 and N2 answered, rule 1 secures what §2 derives: the decision
unit's anchor separates a learner who evaluates the feature from one who
does not. With N3, the key is produced by construction. The residual on
transfer between different features stands as written.
