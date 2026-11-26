# 77. A two-way test on one feature is one unit

**Status:** research (Claude, 2026-11-26); the proposed rule in §4 awaits an independent review before it is adopted (CLAUDE.md rule 3). Governs: the unit of a decision step whose options are the outcomes of one test (note 15 §7.15 item 13, §7.9 rule 3). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only: no subject content beyond
the grade 4 rule names used as measurements.

**The question.** A `decision` step (procedure/README.md: `kind:
"decision"`, `options`, `feature`) whose result is computed by one test of
one feature of its inputs: for example "is the column sum 10 or more?",
with options "carry" and "no carry". Is that one step type, or one per
option picked?

Grade 4 keys it by the option picked and cites §7.15 item 13
(`content/grade4/procedure/productions.py`, docstring line 7). Measured
on main, 2026-11-26: of 55 decision productions, 54 fall into 25 groups
that run the identical feature function and differ only in the option
they expect (lines 494–495 `add.decide_carry` / `add.decide_no_carry`;
`rnd.decide_up` / `_down`; `sub.decide_regroup` / `_no_regroup`; and so
on). Each is its own unit after `construct.split`, so its own lesson. The
written anchor of `add.decide_carry` shows a bare 10 and asks for
"carry"; every instance of that unit has the answer "carry".

## 1. What the texts already fix

- **§7.9 rule 3.** Steps are typed by a declared key: "for a decision,
  its goal and feature schema … Equal keys are one type." The option
  picked is not part of a decision's key.
- **§7.15 item 13.** "A choice is keyed by its goal and the option
  picked; the menu it was picked from is recorded as a distraction
  field." Its reasons are menus of cards: "adding cards does not multiply
  nodes", "a correct pick among a menu certifies the same pick among any
  sub-menu", "every card on the shelf must have a binding".
- **Note 54** places item 13 at inference sites: the menu is the
  in-palette productions that have a binding at that point and conclude a
  statement of the same kind, and the step's result is the inference's
  conclusion, not an option. It treats the README's `decision` kind as a
  separate case that does not fit item 13 ("Two kinds of choice do not
  fit it").
- **§7.18 rule 8 and C4 of note 38.** A commit must separate "a learner
  who can perform the step from one who cannot".

So the texts do not conflict once their scopes are read: item 13 governs
picks among rival productions at an inference site; §7.9 rule 3 governs
`decision` steps. Grade 4's citation applies item 13 outside its scope.

## 2. Why the option cannot be part of a decision's key

Take a decision d with feature f and options o₁ … o_k, where the correct
option is a function c(f(x)) of the inputs x. Key it by the option picked:
node N_i holds exactly the instances with c(f(x)) = o_i.

Let F be the responder who knows which node it is working on and ignores
f: on N_i it always answers o_i. F succeeds on every instance of N_i, so
on N_i's lesson and gate P_F(success) = 1. A learner who can evaluate f
also succeeds with probability 1 − s. The gate therefore does not
separate the learner who can perform the step (evaluate the test) from
one who cannot, which is the content of C4. Under §7.18 rule 8's declared
blind law (uniform on the options) g = 1/k, so rule 8's number stays
positive; it measures resistance to random guessing, not to the constant
strategy the node's own definition makes available. The defect is in the
key, not in the evidence formula.

Key d by (goal, feature) instead. Its family draws x over the support, and
wherever the support contains instances with different outcomes (it does
for every grade 4 group above, since each group's rules are all used on
the bank), P_F(success) is at most the largest outcome share, below 1.

The inference picks of item 13 do not have this defect. There each option
is a different production with its own applicability condition (its own
binding), so knowing when one card applies is not knowing when another
does, and a pick among rivals is graded only where a rival exists.

## 3. Containment and lessons

Merging the outcome nodes of one decision removes no containment edge
between different work: no outcome's execution contains another's. It
removes the order between them that the anchor construction would
otherwise impose, which was an artefact of running out of problems that
isolate one outcome. The merged unit's lesson can show both outcomes,
which is what teaching a test requires; one new unit per lesson still
holds.

## 4. Rule (proposed)

1. A `decision` step is typed by (role `choose`, goal, feature schema),
   with values erased, as §7.9 rule 3 says. The option it picks is its
   result, never part of its key.
2. §7.15 item 13's key (goal and option picked) applies to `pick` fields
   of inference, recognition and taught-construction steps (note 54 C1),
   and to nothing else.
3. A decision whose feature takes one value over its family's whole
   support is not a decision at that site; it is not emitted (as item
   13's last paragraph already says of a pick without a rival).

## 5. What applies it, and what it cannot enforce

The construction should apply rule 1 (W2, W6): `construct` keys a
decision step by its feature schema, so a subject cannot get one unit per
outcome by naming. That is a procedure-p change through
`docs/workflow-correction.md`. Until then, the grade 4 rule names are the
input to fix (grade4-tools). This note does not decide `pv.term_*`, which
is one execute production indexed by place: that is §7.9 rule 3's lattice
choice ("minimizing certification cost plus expected teaching cost"),
which the grade 4 thread is pricing.

Residual: whether two decisions with different feature functions are one
skill to a learner is a transfer question (§7.5, note 18 Q9) that no
computation on traces settles; this rule only stops one test from being
cut by its outcomes.
