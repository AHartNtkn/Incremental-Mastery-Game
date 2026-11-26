# 77. A two-way test on one feature is one unit

**Status:** adopted rule (decision 2026-11-26 "A computed decision is one unit, keyed by its feature"), after [review 1](../reviews/theory/77-two-way-decisions-review-1.md) (F1–F7), [review 2](../reviews/theory/77-two-way-decisions-review-2.md) (N1–N5), [review 3](../reviews/theory/77-two-way-decisions-review-3.md) (O1), [review 4](../reviews/theory/77-two-way-decisions-review-4.md) (S1–S3) and [review 5](../reviews/theory/77-two-way-decisions-review-5.md) (T1) and [review 6](../reviews/theory/77-two-way-decisions-review-6.md) (pass). It limits note 15 §7.15 item 13. Governs: the unit of a decision step whose correct option is a function of its inputs (note 15 §7.9 rule 3, §7.15 item 13).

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
Measured on main, 2026-11-26 (reviews 1 and 2 reproduce these): 57
decision productions are registered and 56 are used on the bank and are
atoms in `split.json`. Grouped by identical feature-function source text,
with the four `card.decide_*_binds/free` productions split into two pairs
by their differing bounds, 54 of the 56 fall into 26 groups (24 pairs and
two triples), each group differing only in `picks`. Each member is its own unit, so its own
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

What the key alone gives is narrower (review 2 N1). It removes the
node that is vacuous **by construction**: under the outcome key no anchor
of the first-placed outcome can ever contain its sibling, since an anchor
holds only earlier atoms. It does not by itself make every anchor
separate. Simulated under the proposed key with the anchor construction
unchanged (review 2), of 27 merged units 13 get a written single-step
anchor, where F passes with certainty; 10 are anchored on a sampled
problem whose trace shows one outcome; 4 show both. So separation at the
lesson also needs a rule on what a decision unit's anchor contains:
rule 3 below.

## 3. This is typing, not merging

The change types steps by §7.9 rule 3's key: equal keys are one type. It
is not a merge of atoms by co-occurrence, which §7.15 item 9 and §7.17
item 2 restrict and which would need a separation certificate (review 1
F7). No containment edge is lost: no outcome's execution contains
another's. The order between outcome nodes that the anchor construction
imposed goes away, and it was an artefact of the split. One new unit per
lesson still holds, and under rule 3 the unit's lesson must show every
outcome.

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
3. **A decision unit's anchor separates, by construction** (construction
   from review 3 O1). For a unit typed by rule 1, `anchor_order`:
   1. takes a sampled (problem, method) row as the unit's anchor only if
      its family's certified support (§7.18 rule 12), restricted to the
      parameters where the trace's atoms are the unit plus earlier ones,
      still gives every option the unit's `run` returns on the bank;
      otherwise it moves on to the next row. This step applies where the
      certificate enumerates Θ, or where a proof's cells state the
      trace's atoms; for a family certified by proof without that, no
      function computes the restriction, so the construction moves on to
      the next row (review 4 S3);
   2. where no sampled row qualifies, writes the family
      `step:<production>` whose Θ is the set of input tuples the decision
      takes on the bank's traces, together with the production's
      **declared input domain** when it has one (below). That set is
      finite and computed from what is stored;
   3. where the production declares no input domain and the bank shows the
      decision with one outcome only, the decision is constant on the
      sampled domain: it stays on the trace and is committed (rule 4), but
      it is not a unit, as §7.15 item 13 treats a choice no admissible
      state can give a rival. (Review 4 S1. Step 3 is chosen over dropping
      units with a declared domain because there the test can vary on
      admissible inputs, which is what C4 asks the anchor to show.)

   **The declared input domain (review 5 T1).** Whether an `in_bounds`
   predicate admits finitely many inputs is not decidable, and the port
   declarations do not say it (grade 4's two one-outcome units declare
   `word` and `word*`, with no `REFINE`). So the branch between steps 2
   and 3 reads a declaration, not the predicate. A `choose` production
   with a `run` may declare `domain`, a finite list of input tuples, as
   data: a chosen input, like its options. `construct` refuses a
   declaration with any tuple on which `in_bounds` is false or `run`
   raises, and refuses one whose tuples' `run` values omit an outcome the
   bank shows. Step 2 adds the declared tuples; step 3 applies only to a
   production with no `domain`. (Procedure-p review 5 F1: by rule 4,
   `construct` also refuses a declared domain that, with the bank, gives
   the decision one outcome only, since no anchor over it can separate;
   decision 2026-11-26 "A declared decision domain must give two outcomes".) Grade 4 declares the sign domains of
   `cnt.decide_keep` (one or two signs) and `card.decide_places_free`
   (one sign); review 5 checked by hand that their `run` gives both
   outcomes there, so both keep a separating anchor. A production whose
   test can vary but which declares no domain falls under step 3; that is
   what the construction cannot enforce, and the trace review catches it
   (§5 residual).
      This amends, for these units only, the 2026-11-26 decision that a
      written anchor has a one-instance Θ.

   These steps compute on what is stored, so the property is made by
   construction (note 56). Measured (review 4 S2): of the 10 sampled
   one-outcome anchors under the proposed key, 4 pass step 1
   (`sub_then_div`, `dec_closest`, `estimate_total`, `factors`) and 6 move
   on, ending at step 2 unless a later row qualifies. The restricted support in
   step 1 is a Θ′ in rule 12's sense, and its lost cases are recorded
   there. `anchor_order` is in `procedure/construct.py`, the kernel file
   the procedure-p change licenses.
4. **Constant outcome is not evidence; the step stays.** A decision step
   stays on the stored trace and is committed wherever the method takes
   it (§7.16 rule 5, §7.17 item 4). An item whose Θ gives that decision
   one outcome is not evidence for the decision unit and cannot be its
   gate (C4). This replaces review 1's "not emitted" wording, which item
   13's last paragraph does not support: a computed decision's options
   are always on its menu (review 2 N2).
5. On adoption, §7.15 item 13 gets a pointer to this note limiting it as
   in 2, and §7.17 records the reading.

## 5. What computes the key (note 56)

The key stays the production id, which `construct` already uses. What
changes is what a decision production may be:

- a `choose` production with a `run` declares no `picks`; its check is
  `result == run(inputs)`, so one production stands for the whole test;
- `construct` refuses a `choose` production that has both a `run` and a
  `picks`. This is a syntactic test and needs no enumeration of the
  bounds, several of which are unbounded (review 2 N3).
- `construct` refuses a declared `domain` that `in_bounds` or `run`
  fails on, or that omits an outcome the bank shows (rule 3, review 5
  T1). This is a finite check on stored data.

So one production per test is the only form that passes (W2, W6). The
refusal is a procedure-p change through `docs/workflow-correction.md`,
and the grade 4 productions are the inputs that then change
(grade4-tools). Method choices have no `run` that computes the answer,
so the refusal does not touch them.

This note does not decide `pv.term_*`, one execute production indexed by
place. That is §7.9 rule 3's lattice choice ("minimizing certification
cost plus expected teaching cost"), which the grade 4 thread is pricing.

Residual (what the construction cannot enforce, workflow-correction.md
step 7): rule 1's scope is read off the syntactic form "a `choose`
production with a `run`". A subject author can write a computed decision
as a `check` with a condition, as method choices are written, and it then
falls outside rule 1; no function decides whether a `check` admits exactly
one option per input on an unbounded domain. The trace review catches
that (review 2 N5).

Also residual: whether two decisions with different features are one skill to
a learner is a transfer question (§7.5, note 18 Q9) that no computation
on traces settles. This rule only stops one test from being cut up by its
outcomes.
