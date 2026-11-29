# 91. Commits where every response is right: route choices, not required contexts

**Status:** research (Claude, 2026-11-29, thread "Build teaching interfaces for each skill"); proposed rule, for review. Governs: note 15 §7.18 rules 8-9 ("required commit context"); note 72 §5 second open item; the translate stage's selection over e. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** §7.18 rule 8 discards a template assignment with
e_h ≤ 0 at some required commit context h. Rule 9 asks e > 0 "where
required". Neither says which contexts are required. A translate stage
meets commits where every response the player can give is right:

- a decision between methods where every option is a stored method of
  the problem (note 69 §4 rule 2 makes any enabled step of an alive
  method correct), with one legal binding of its inputs;
- a base gesture that places a point anywhere (its production accepts
  every place).

At such a commit a ≥ m under every template, so e ≤ 0 under every
template, and rule 8 as read literally refuses every family that has
one. Measured on the first subject's types record (tool review 3, R3-1):
the method decision has e ≤ 0 at 18 of its 19 commits, in 8 problems of
8 families; the free point at 1 commit. Note 72 §5 left the same
question open: whether a plan decision whose options all apply is a unit
a gate must certify, since "a pick recognises nothing that varies".

**Inputs.** Note 15 §7.15 item 5 (a correct pick grades recognising that
the selected option applies within the menu; a unit no gate's route
calls is not a DAG node); §7.18 rules 7(c), 8, 9, 10; note 69 §4 rules 1,
2, 4 (offers are every legal binding; correctness is an enabled step of
an alive method; counts include bindings) and §5 (trace-restricted
items); note 72 §5; CLAUDE.md binding rule 8 (the interface never
performs a step that is a skill).

## 1. What the evidence measure says at such a commit

e_h = P_able(success | h) − P_blind(success | h). If every legal
response at h is correct, then P_blind = 1 = P_able, so e_h = 0 for every
template, every layout and every response law. No instrument can make
the commit discriminate, because the set of correct responses is the
whole response set: the defect is in the step, not in the template. Rule
8's purpose is to choose between templates by how well each separates
able from blind. At h every template ties at 0, so h cannot inform that
choice, and refusing the family on h refuses it for a property no
translation can change.

## 2. What the pick grades there

By §7.15 item 5 a correct pick grades one thing: recognising that the
selected option applies. When every option applies at every θ of the
certified Θ, "the selected option applies" is true of every pick, so
the pick grades nothing. That is note 72 §5's observation, and it
answers the question there: such a pick is not a recognition a gate can
certify. By §7.15 item 5's last sentence, a unit that no gate's route
calls is not a DAG node, so the occurrence at h contributes no unit.

## 3. The commit is still the player's

Binding rule 8 forbids the interface performing a step that is a skill.
The step at h is not a skill exercised there (§2), but it is still where
the route is chosen: what the player commits next depends on it (note
69 §4 rule 2: correctness follows the method the player has entered). So
the interface still offers it, the player still commits it, and nothing
is shown that §7.18 rule 7(c) forbids. It is a route choice: committed,
never scored, never a cause of a lapse.

## 4. Rule

**A free commit** is a commit context h at which every legal response
of the step is correct at every θ in the certified Θ: for a decision,
every option is an alive method there and the inputs have one legal
binding; for a gesture, every reachable place makes the step. This is a
property of the step's response set, fixed before any template is
chosen.

1. A free commit is not a required commit context of §7.18 rules 8 and
   9. The selection computes e over the type's other commits only, and
   records the free commits (every site, with their count) beside it.
2. The free commit keeps its template's display and gesture, so the
   player commits the route. It is unscored: no success or failure is
   recorded for the unit at h, and it is never a gate's assessed act.
3. A step occurrence at a free commit is not an occurrence of the
   step's unit for the DAG and gates (§7.15 item 5). Where a step type's
   every occurrence is free, it has no unit at all. A type with some
   non-free commits keeps its unit, assessed at those.
4. A commit with more than one legal binding of its inputs, or with an
   option that is not alive somewhere in Θ, is not free: there the
   binding or the option is graded, and rule 8 applies unchanged.
5. The record stage certifies freeness over Θ, not only at the bank's
   instance: an option that is alive at the sampled θ but not on all of
   Θ makes the commit required, and e is then taken over Θ.

## 5. What this does not settle

- Whether the split (`construct.split`, procedure-p's tool) should drop
  the unit label at free commits. Rule 3 says the occurrence carries no
  unit; carrying that into the split is that tool's builder's change,
  reported to them, not made here.
- Whether a free decision should be shown at all when its options lead
  to the same next commits. That is a display question for the item
  compiler under rule 7(c), not an evidence question.
