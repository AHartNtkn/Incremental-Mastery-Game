# 77. A two-way test on one feature is one unit

**Status:** research (Claude, 2026-11-26); revised after [review 1](../reviews/theory/77-two-way-decisions-review-1.md) (fail as written, core result holds: F1–F7). The proposed rule in §4 awaits re-review before it is adopted (CLAUDE.md rule 3). Governs: the unit of a decision step whose correct option is a function of its inputs (note 15 §7.9 rule 3, §7.15 item 13). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only: no subject content beyond
the grade 4 rule names used as measurements.

**The question.** A `decision` step (procedure/README.md: `kind:
"decision"`, `options`, `feature`) whose correct option is computed from
its inputs by one test: for example "is the column sum 10 or more?",
with options "carry" and "no carry". Is that one step type, or one per
option picked?

Grade 4 keys it by the option picked and cites §7.15 item 13
(`content/grade4/procedure/productions.py`, docstring line 7). A decision
production there is `_decision(fn, picks, …)`: `fn` computes the option
from the inputs and `picks` is the one option that production accepts.
Measured on main, 2026-11-26 (review 1 F6 reproduces these): 57 decision
productions are registered and 56 are used on the bank and are atoms in
`split.json`. Grouped by identical feature-function source text, with
the four `card.decide_*_binds/free` productions split into two pairs by
their differing bounds, 54 of the 56 fall into 25 groups, each group
differing only in `picks`. Each member is its own unit, so its own
lesson.

## 1. What the texts fix, and where they pull apart

- **§7.9 rule 3.** Steps are typed by a declared key: "for a decision,
  its goal and feature schema … Equal keys are one type." The option
  picked is not in it.
- **§7.15 item 13.** "A choice is keyed by its goal and the option
  picked; the menu it was picked from is recorded as a distraction
  field, not part of the key, so adding cards does not multiply nodes."
- **§7.15 item 5.** The menu class is part of a choice's key.
- **§7.11 item 3.** Choosing a plan "is one decision, and its key is its
  canonical definition": a choice of method is keyed by the method
  chosen.
- **§7.18 rule 8 and note 38 C4.** A commit must separate "a learner who
  can perform the step from one who cannot".

Item 13 and rule 3 disagree on whether the option picked is in a
choice's key. Item 13's text is wider than inference sites: its clause
"Where the commit is the selected inference itself, …" shows it was
written to cover choices whose commit is not the inference too. So the
conflict is real and has to be settled from the results (CLAUDE.md,
settling an open question, step 2), not by reading item 13 narrowly.

## 2. Item 13's reasons hold for some choices and fail for others

Item 13's reasons are about menus of productions, each with its own
binding:

- adding cards to a menu must not multiply nodes;
- a correct pick among a menu certifies the same pick among any
  sub-menu, because extra options only add foils;
- every card on the shelf must have a binding.

They presuppose that each option has **its own applicability
condition**, so knowing when one card applies is separate knowledge from
knowing when another does. That is true of picks among rival productions
at an inference site, and of choices among methods (§7.11 item 3), where
several options can be admitted at once.

It is false for a decision whose correct option is a function c(f(x)) of
one feature f of the inputs. There the options' conditions partition one
test: knowing when to carry is knowing when not to.

**The constant responder.** Key such a decision by the option picked:
node N_i holds exactly the instances with c(f(x)) = o_i. Let F be the
responder who ignores f and answers o_i on N_i. On any item whose
instances of the decision all have outcome o_i, F never fails, while a
learner who can evaluate f succeeds with probability 1 − s. Such an item
does not separate the two, against C4. Rule 8's blind law (uniform on the
options) still reports e = 1 − 1/k there, so rule 8's number does not
catch it. The defect is in the key.

When F wins, measured (review 1 F5): of the 55 grouped units with an
anchor, 41 anchors contain no instance of a sibling outcome, so F passes
those units' lessons. In the other 14 (for example `pv.decide_no_term`
at MCAS-2024-7b), the anchor does test the feature, but under the
later-taught outcome's node. The first-taught outcome's node is the
vacuous one.

Keyed by (goal, feature schema, option set), the family draws x over its
support, and wherever the support has instances with different outcomes
(it does for every group above, since every member is used on the bank),
F succeeds at most at the largest outcome share.

## 3. This is typing, not merging

The change types steps by §7.9 rule 3's key: equal keys are one type. It
is not a merge of atoms by co-occurrence, which §7.15 item 9 and §7.17
item 2 restrict and which would need a separation certificate (review 1
F7). No containment edge is lost: no outcome's execution contains
another's. The order between outcome nodes that the anchor construction
imposed goes away, and it was an artefact of the split. One new unit per
lesson still holds, and the unit's lesson can show both outcomes.

## 4. Rule (proposed)

1. **Scope.** A `decision` step whose production computes its correct
   option from its inputs (a `choose` production with a `run`) is typed
   by (role `choose`, goal, feature, option set): §7.9 rule 3's key with
   the menu class of §7.15 item 5. The option picked is its result, not
   part of its key.
2. **Unchanged.** §7.15 item 13's key (goal and option picked) stays for
   picks among rival productions (note 54 C1 `pick` fields) and for
   choices among admitted methods (§7.11 item 3, note 54 C4), where
   options have separate applicability conditions or several are
   correct.
3. **No rival, no decision.** A decision whose feature takes one value
   over its family's whole support is not emitted at that site (as item
   13's last paragraph says of a pick without a rival).
4. On adoption, §7.15 item 13 gets a pointer to this note limiting it as
   in 2, and §7.17 records the reading.

## 5. What computes the key (note 56)

The key stays the production id, which `construct` already uses. What
changes is what a decision production may be:

- a `choose` production with a `run` accepts whatever its `run` returns
  over its declared bounds, so one production stands for the whole test;
- `construct` refuses a `choose` production whose accepted options are a
  proper subset of the options its `run` returns over its declared
  bounds. Grade 4's bounds are finite, so this is decidable by
  enumeration, and it is exactly the condition that produced the 25
  groups.

So one production per test is the only form that passes (W2, W6). The
refusal is a procedure-p change through `docs/workflow-correction.md`,
and the grade 4 productions are the inputs that then change
(grade4-tools). Method choices have no `run` that computes the answer,
so the refusal does not touch them.

This note does not decide `pv.term_*`, one execute production indexed by
place. That is §7.9 rule 3's lattice choice ("minimizing certification
cost plus expected teaching cost"), which the grade 4 thread is pricing.

Residual: whether two decisions with different features are one skill to
a learner is a transfer question (§7.5, note 18 Q9) that no computation
on traces settles. This rule only stops one test from being cut up by its
outcomes.
