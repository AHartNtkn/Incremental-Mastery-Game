# 140. A choice among admitted methods is not a step

**Status:** resolution (Claude, 2026-12-03), built. Amends
[note 54](54-choices-at-inference-sites.md) C4. Governs: the plan
decision of a stored worked solution
(content/euclid-book1/procedure/tools/solve.py `solver`).

**The question.** Note 54 C4 starts every trace of a problem with several
admitted methods with one decision step: its options are the methods'
names, its result the trace's own method. Every option is then a method
the problem admits, and since an attempt passes on any valid derivation
(decision 2026-12-01 "Items are playgrounds"), every option is right. On
Book I seven items fail G8 ("no committable wrong option") and G14 ("all
responses are right, so it tests nothing") on that step, and the step's
written anchor poses it alone on no figure, where one of three options is
accepted only because one trace is stored. Is the step a step?

## Result

P §7.11 item 3 counts decisions "by the choice sites the learner must
resolve in the authored task". A choice in which every option leads to a
passing derivation resolves nothing: no option is wrong, so there is no
response to grade (P §7.18 rule 9: a commit where every response is right
tests nothing), and the remedy rule 9 gives, redesigning the drag so a
guess is likely wrong, has nothing to work on, because no guess is wrong.
What the player does choose, the method, is shown by the steps they take:
the stored traces part at their first differing step, and conformance
already matches a route to the method its acts realize.

**Rule.** A choice of method is recorded as a decision step only where one
of its options is not a method the problem stores a trace for (an option
that fails on this figure, which a learner can pick wrongly). Where every
option is a stored method, the step is not written; each trace starts
with its own first step. So the plan is never a unit of its own on a
problem whose methods all work, and no written anchor poses it.

C4's two reasons are kept where they apply: Split sees a real method
choice as a step, and conformance matches the routes by their acts. On
Book I every plan step listed only stored methods, so all are dropped and
the `plan` anchor goes; grade 4's method choices are dropped too: at every
menu over its bank each option offered works (`tools/build.py`
`free_choices`), so none is a step and no `meth.*` unit is in its DAG.
