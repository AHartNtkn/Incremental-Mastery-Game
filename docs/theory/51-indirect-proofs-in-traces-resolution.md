# Indirect proofs in stored traces

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

2026-11-26. Procedure only: no subject content. Settles how a worked
solution that argues by contradiction is stored so that every step is
checked (note 15 §7.16 rules 1, 2, 8, 12). Under the decision of
2026-11-25 this is a research question, not a convention to pick. It arose
when a sampled problem asked for a proof "after the manner of" an indirect
proof; the application is beside the content.

## The question

A stored trace is a list of steps, each a registered production applied to
earlier results; the check reruns each production on the recorded inputs
(§7.16 rule 2). Some productions read the figure: they take points with
positions and test where the points lie (recognitions). An indirect proof
supposes the contrary of what is to be shown, reasons from the supposition
to two results that cannot both hold, and concludes the contrary is false.
Two things break.

1. Inside the supposition no figure makes every fact true, because the
   supposition contradicts the givens. A recognition run on the given
   figure answers for the given figure, not the supposed one, and some
   constructions inside the argument do not exist in the given figure at
   all (a point cut off on the greater of two lines that are in fact
   equal).
2. The trace has no step kind whose result is a negation earned by a
   contradiction, and none that turns negations into the requested result.

## Result

**N1. A supposition is a scope.** A step of kind `suppose` carries
`supposed` (the fact supposed), `figure` (named points with positions, at
which the supposed fact and every recognition used inside hold) and
`expansion` (the steps of the argument). Inside the expansion, `arg:0` is
the supposed fact, `arg:k` for k ≥ 1 is the step's k-th input (facts
carried in from outside: the givens and earlier results the argument
uses), and `fig:<name>` is a point of the scope's figure. Nothing else
from outside the scope may be an input: a fact or point the argument uses
must be carried in through the step's inputs.

**N2. A scope ends in a contradiction.** The expansion's last step is a
production of role `infer` registered as a contradiction rule: it takes
two facts and accepts them only when the subject's rules make them
incompatible (a whole equal to its part, a quantity greater than and equal
to another). Its result is the mark `["absurd"]`.

**N3. The scope's result is the negation of the supposed fact.** The step's
result is `["not", supposed]`. Turning negations into a positive result is
an ordinary production of the subject (for magnitudes: neither greater nor
less, therefore equal), checked like any other step.

**N4. What is checked.** Every step in the expansion is rerun by its
production on its recorded inputs, with recognitions reading the scope's
figure. The check fails when the last step is not a contradiction rule,
when the result is not the negation of `supposed`, or when an expansion
step names an input other than `arg:`, `fig:`, or an earlier step of the
same expansion. Numeric truth of facts in a drawn figure is not a rule of
procedure P (it is a builder's guard) and is not applied inside a scope.

*Why.* §7.16 rule 2 asks that each step follow from its inputs by its
production. The productions are rules of inference and recognition, and
an indirect proof uses the same rules; what differs is that its premises
include a fact that is false. Making the supposition an explicit input
(`arg:0`) keeps every step's dependence visible, so the check is the same
check. The scope's figure is required because recognitions are about
positions, and the argument's recognitions are about the figure as
supposed: the text of such proofs draws that figure. Restricting inputs to
what is carried in keeps facts of the real figure from leaking into the
supposed one except as premises the argument names, which is what the
proof itself does when it cites a hypothesis. The result is a negation
rather than the requested fact because the contradiction refutes exactly
the supposition; getting from refuted cases to the result (for example,
refuting both "greater" and "less") is a further inference with its own
rule, and the trace should show it, since a learner must take that step.
Rule 8 (calls) already treats an expansion as a checked sub-trace with its
own inputs; N1 reuses that machinery with one more kind of input.

## What this changes

`procedure/check.py` accepts steps of kind `suppose` under N1–N4 and
`procedure/README.md` documents the kind. A subject that needs indirect
proofs registers its contradiction rules (with `contradiction=True`) and
its rules for combining negations. Interfaces for such a step must show
the supposed figure; that belongs to translation (§7.18) and is not
settled here.
