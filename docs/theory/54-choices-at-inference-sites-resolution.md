# Recording a choice whose commit is the inference itself

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

2026-11-26. Claude's research. Procedure only: no subject content. It settles
how a stored worked solution records the choices of note 15 §7.12 item 3,
§7.15 item 13 and §7.11 item 3. The step format of `procedure/README.md`
has a `decision` kind whose result is one of its options. Two kinds of
choice do not fit it.

- **A pick at an inference site.** §7.15 item 13: the menu is the
  in-palette cards that have a binding at that point and conclude a
  statement of the same kind; where one has a rival, the pick is graded,
  and "where the commit is the selected inference itself", the choice is
  its own unit, keyed by its goal and the option picked, with the menu as a
  distraction field. The step's result is the inference's conclusion, not
  an option.
- **A choice of method.** §7.11 item 3: choosing a plan is one decision.
  §7.12 item 3: emit the choice and keep one trace per admitted method.
  The traces part at a step, but what the learner selects is the method,
  and nothing on either trace says so.

## Result

**C1. A pick is a field of the inference step.** An inference (or
recognition, or taught construction) step whose menu has at least two
options carries `pick: {goal, menu}`. `goal` is the kind of statement the
step concludes, written by the subject's own kind function (relation and
magnitude types). (Clarified by [note 58](58-goal-of-the-last-step-resolution.md):
the kinds of what the step's readers read, and for the last step what the
item's check reads.) `menu` lists the production ids in the declared palette
that have a binding on what the learner has at that point and conclude a
statement of that kind; the step's own rule is in it. A step without a
rival has no `pick` (§7.15 item 13, last paragraph). The step is still
checked as an inference: its rule runs on its inputs.

**C2. The pick's unit is its key.** The choice is the step type
`pick:<goal>:<rule>`, a step type of its own beside the inference's rule
(Split sees both; §7.15 item 13 makes the inference a predecessor and the
choice the new unit). The menu is not part of the key.

**C3. The menu is computed, not written.** It is computed when the trace
is written, from the item's declared palette and mask (§7.16 rule 10) and
the values accessible at the step: the givens, the results of earlier
steps (each fact of a conjunction counted), and inside a scope only what
the scope makes accessible (note 51 N1). A subject declares the palette
per family. If the computation cannot finish (an enumeration bound is
hit), the step carries `pick: {goal, menu, complete: false}` and the trace
reports an outstanding obligation instead of a menu.

**C4. A choice of method is a decision step at the start of each trace
that parts.** Every trace of a problem with several admitted methods
begins with the same decision step (rule: the subject's registered plan
production, role `choose`): `options` are the methods' names, `feature`
is what the learner sees that makes each available, and the result is the
trace's own method. When the methods part later, the decision stands at
the first step where they differ, with the same options.

*Why.* C1 records what §7.15 item 13 describes: one commit that is both the
selection of a rule and the inference it performs. Putting the menu on the
inference step keeps rule 2's check unchanged (the result is still the
rule's conclusion) and keeps the choice visible for Split. C2 is the key
item 13 gives, and it makes hand-written and realized picks of the same
option one node. C3 is §7.16 rule 10: decisions are fixed with the trace
from the declared palette, never from a built interface; an incomplete
computation is reported, as note 37 Q4 does for incomplete searches. C4
gives the plan choice of §7.11 item 3 a step on every trace that makes it,
so conformance (§7.16 rule 5) can match the decision event to each route.

## What this changes

`procedure/README.md` (step format); `procedure/check.py` checks the form
of `pick` (at least two options, the step's rule among them, a goal) and
counts `pick:<goal>:<rule>` among the problem's step types.
