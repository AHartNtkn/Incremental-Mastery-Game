# Theory review: note 77, a two-way test on one feature is one unit (review 1)

**Verdict: fail as written; the core result holds.** Reviewer: the
"Review skill-per-decision and drag-speed rules" thread, which did not
write note 77 (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at
`379a2fd` ([note 77](../../theory/77-two-way-decisions-are-one-unit-resolution.md)).
No tool records reviews of theory notes (`pipeline.py review` binds to a
pipeline's outputs and none produces a note), so this file is the record,
as for note 75.

The note may be adopted once F1 to F3 are answered in the note. F4 to F7
are corrections that change no rule's direction.

## What was checked against what

- §§1–4 against note 15 §7.9 rule 3, §7.11 item 3, §7.12 item 3, §7.15
  items 5, 9 and 13, §7.17 item 2, §7.18 rule 8; note 38 C4; note 54
  (C1–C4 and its opening); note 56 (construct, don't check);
  `procedure/README.md` (step format).
- The measurements against `content/grade4/procedure/productions.py`,
  the bank (268 items), `split.json` and `anchors.json` on main, by
  script (parsing the `_decision` entries and grouping by their feature
  function's source text; walking every trace and call expansion).

## What holds

**The key.** §7.9 rule 3 types a decision by "its goal and feature
schema"; the option picked is not in it, and "equal keys are one type".
The grade 4 traces confirm the pairs share everything rule 3 keys on:
every `add.decide_carry` and `add.decide_no_carry` step in the bank has
options `["carry", "no carry"]` and the feature text "the sum in this
column is 10 or more" (53 and 101 occurrences), and the two productions
run the same function. They are separate atoms in `split.json` only
because `construct` keys a step by its rule id.

**The constant responder.** The §2 argument is right: on a node keyed by
outcome, a responder that ignores the feature and answers the node's
option is never wrong on that node's instances, while rule 8's blind law
(uniform on options) still reports e = 1 − 1/k. C4 asks for separation of
a learner who can do the step from one who cannot; the outcome key makes
that impossible on any item whose instances of the decision all have one
outcome. The anchors confirm it in practice (F5): the written anchor
`anchor-add.decide_carry` is one step, input 10, answer "carry".

**Measurement (corrected in F6).** 54 decision productions fall into 25
groups with the same feature function, each group differing only in the
option accepted, every member used on the bank. The claim stands.

## Findings

**F1 (the scope argument misreads note 54). Must fix.** §1 says note 54
"treats the README's `decision` kind as a separate case that does not fit
item 13 ('Two kinds of choice do not fit it')". Note 54 says the opposite
direction: two kinds of choice (an inference-site pick and a choice of
method) do not fit the README's `decision` *format*. It says nothing
about decisions falling outside item 13. The scope conclusion ("item 13
governs picks among rival productions at an inference site") has to rest
on item 13's own text, and that text is mixed: its apparatus (cards, a
shelf, bindings, rivals that "conclude a statement of the same kind") is
inference-site language, but its sub-clause "Where the commit is the
selected inference itself, …" shows it was written to cover choices whose
commit is *not* the inference too. State the scope argument from item
13's reasons (menus of productions with bindings; monotonicity under added
cards), say where item 13's text is wider than that, and record the
reading where the conflict lives (CLAUDE.md, settling an open question,
step 2), as §7.17 does.

**F2 (rule 1 also re-keys choices of method). Must fix.** Rule 1 types
*every* `decision` step by (choose, goal, feature schema). Note 54 C4 and
the README make a choice of method a `decision` too, and §7.11 item 3 says
of a plan "choosing it is one decision, and its key is its canonical
definition", which keys it by the plan chosen. §2's derivation assumes
the correct option is a function c(f(x)) of the inputs; for a choice
among admitted methods it is not (each trace's own method is accepted,
e.g. `rnd.meth_digit` and `rnd.meth_halfway`). Either restrict rule 1 to
decisions whose correct option is a function of the inputs (the note's
own question) or derive what happens to method choices and reconcile
with §7.11 item 3.

**F3 (the key is not constructible as written). Must fix.** Note 56
requires a key the procedure determines to be computed by one function.
A stored `decision` step has `options` and a free-text `feature`; it has
no goal field and no feature *schema*. §5 says `construct` should "key a
decision step by its feature schema" without saying what object that is.
The note should name the construction, e.g.: the key stays the production
id, a decision production's `run` computes the option from its inputs,
and `construct` refuses a decision production whose `run` can return only
one option over its declared bounds (decidable on the finite bounds
grade 4 declares, and it is the condition that produced the 25 groups).
That makes one production per test the only way through, which is what
§5 promises and W6 asks for.

**F4 (options and menu class).** Rule 1 leaves out the option set. §7.15
item 5 says "the menu class is part of the choice's key". Say whether the
option set (e.g. the three options of `frac.decide_same` /
`_scale_one` / `_scale_both`) is part of the feature schema; otherwise
two tests on one feature with different option sets would share a key.

**F5 (state when the constant responder wins).** §2 says P_F(success) = 1
on N_i's "lesson and gate". That holds only for items whose instances of
the decision all have one outcome. Measured: of the 55 grouped units with
an anchor, 41 anchors contain no instance of a sibling outcome (F wins
them), and 14 contain one (e.g. `pv.decide_no_term` at MCAS-2024-7b with
four "term" decisions), where the outcome-keyed design does test the
feature, but under the later outcome's node. State the condition; it
strengthens the case, since the first outcome's node is then the vacuous
one.

**F6 (counts).** "Of 55 decision productions, 54 fall into 25 groups"
does not reproduce. There are 57 registered decision productions with a
feature function (`run`), 56 used on the bank and present in `split.json`
(`cnt.decide_try_again` is unused), and 54 of those fall into 25 groups
whose members are all used (`card.decide_places_free` has no sibling;
`cnt.decide_keep`'s sibling is unused). Write 56 (or 57 registered) and
say how the groups were formed (same feature function; the
`card.decide_*_binds/free` four share one function text but split into
two pairs by their bounds, so "25 groups" depends on that choice).

**F7 (merging).** §3 calls the change "merging". Say it is typing under
§7.9 rule 3 (equal keys are one type), not the merge of atoms by
co-occurrence that §7.17 item 2 and §7.15 item 9 restrict; otherwise a
reader following §7.17 item 2 would demand a separation certificate.

## The rule after the fixes

With F1 to F3 answered, rule 1 (restricted as F2 says, constructed as F3
says) follows from §7.9 rule 3 and C4, and rule 3 restates item 13's last
paragraph. Rule 2 is a reading of item 13's scope and must carry the
argument F1 asks for.
