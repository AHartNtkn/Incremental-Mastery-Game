# 156. Which edges does a skill have when its gate supplies earlier work?

**Status:** research (Claude, 2026-12-07); in progress. Governs: procedure/dag.py edges read off uses (C5); P §7.13 item 2. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** P (locked) says A comes before B "when doing B always involves doing A", and
that the graph is "independent of how any skill is presented". Every grade 4 skill is posed by a
written anchor that supplies the work before it (a single step on given inputs; a choice on a page
whose earlier results are given). Read off those anchors, the graph has depth 1: a where-step comes
after its operation and nothing else has an edge (eleventh review). Read off every use of the skill
on the bank's whole problems, intersecting what each use reads back to the givens, it has depth 6,
but a skill used in one or two families inherits what those families did upstream (twelfth review:
`aux:logic.and` after eight skills from one family). Neither is "always involves" over the subject.

## 1. The problem

Let D be the subject's problem distribution and, for a skill B, let Use(B) be the set of pairs (q, s)
with q in the support of D, solved by its taught method, and s a step of that solution of B's unit.
For a use, let Inv(q, s) be the units of the steps whose products s reads, closed backwards to the
givens (and through the decisions s follows). The edge set the locked text asks for is

    E = { (A, B) : A in Inv(q, s) for every (q, s) in Use(B) }.

The bank gives a finite sample U_n(B) of Use(B), and the intersection over U_n(B) is a superset of
the true intersection. Wanted: a rule, computable from the stored worked solutions and the methods'
text (the solver's code), that returns E exactly, or a subset of E with a stated guarantee, without
treating a coincidence of a small sample as "always".

## 2. What is settled here

(a) **A choice a taught method's text fixes** (`aux:<method>:<inputs>`). Its uses are the executions
of that call site in that method, whatever problem called the method; Inv is fixed by the method's
dataflow up to the call (what its arguments are computed from in the text), not by the problem
around it, except for what the method's own parameters were given. The bank intersection over the
method's executions is used now (`procedure/dag.py` `involves`, restricted to these units). It is
exact once every path through the method's text to that call is executed in the bank; a static
reading of the text's dataflow would make it exact by construction.

(b) **Every other unit** (one-step skills, choices keyed by their operation). Its inputs can be any
value of their sort that some problem of D states or computes, so for most B some use reads only
givens and Inv is empty: E holds no edge into B beyond, for a choice, the operation it is made on.
This is what the graph keeps now. Whether D contains such a use for every B is not shown: a skill
whose inputs only ever arise inside one method (a column sum to carry from) may have none.

## 3. Open

Is there a use of each one-step skill in D whose inputs are all stated (so no edge enters it), and if
not, how is Inv computed from the methods' text instead of the bank? The answer decides whether
one-step skills like the carry decision come after the operation that produces their input.
