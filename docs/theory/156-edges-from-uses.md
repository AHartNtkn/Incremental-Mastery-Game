# 156. Which edges does a skill have when its gate supplies earlier work?

**Status:** rule (Claude, 2026-12-07), carried into P §7.13 item 2 and built in `procedure/dag.py` (`involves`): §5 settles which problems "always" ranges over. Governs: procedure/dag.py edges read off uses (C5); P §7.13 item 2. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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

(b) **Every other unit** (one-step skills, choices keyed by their operation): the same, over its uses (§5).

## 3. What stays open

A static reading of the methods' text would give (a)'s edges without depending on which paths the
bank's problems run; it is not built.

**Suppositions and the steps that close them (Book I).** A closer (a production whose result is the
impossible) reads two statements that cannot both hold, so in a problem whose givens are consistent
every use of it reads a supposition: `suppose` is in Inv of every use, and the edge suppose → closer is
in E by that argument, not by a sample. Every use of `suppose` reads a closer, but not always the same
one, so no closer has an edge into `suppose`. Then every problem that poses `suppose` needs a closer,
and every closer comes after `suppose`: E leaves `suppose` no problem whose prerequisites are held
first (design A5), however it is presented. The published gate edges hold suppose → I.7 and not
suppose → ax.absurd for this reason: I.7's hypotheses can be stated only inside a supposition (as
givens they would hold on no figure, and the item's box leaves such a figure out), while ax.absurd's
two statements need no figure and can be given, so its gate poses it alone and `suppose` is posed
closed by it. Whether such a gate, whose givens contradict each other, is a problem of ax.absurd in
the sense of P's locked "a skill's problems", and so whether E's edge suppose → ax.absurd stands, is
open: if it stands, `suppose` and its closers need a teaching order E does not give, and the answer
decides which.

## 4. Grade 4: every admitted item screened (2026-12-07)

**The screen is the whole support, not a sample.** Grade 4's D is the in-scope rows of its item table
(`content/grade4/procedure/domain/README.md`, "Scope"), and every in-scope item part is a sampled
problem in `domain/statements.json` with a stored, step-checked worked solution in `bank/`. So note 134
C1's demand (every admitted item screened) is met at the grain of the full trace, beyond C3's sketch,
and the uses the bank holds of a skill are all its uses in D's support: U_n(B) = Use(B), and the bank
intersection of §1 is E itself for grade 4 as its D is declared, not a superset of it. The one
exception is where a release did not show an item's numbers and they were written from its
description: a number can change only which branch of a taught method runs, never where a branch's
inputs come from, so a use on givens alone stays one whatever the numbers, and each "every use involves"
below is taken over all problems, which can only make it smaller.

`content/grade4/procedure/domain/screen.py` computes Inv as `procedure/dag.py` does (the units of the
steps whose products a use reads, back to the givens, and for a choice the step it is made on), over
the methods dag.py kept when it ran, leaving out written anchors and the problems written to extend the bank (`dag.py` now counts those problems, and the choices on the steps a use reads, §5, so its edges can differ from this table). Its
`--choices` rows, for the 22 choice steps that in-scope problems use:

| unit | choice | uses | problems | families | uses on givens only | every use involves |
|---|---|---|---|---|---|---|
| add.decide_carry | yes | 109 | 50 | 23 | 0 | add.fact, pv.split |
| ang.decide_inner | yes | 11 | 11 | 1 | 11 (angle_measure) | nothing |
| card.decide_binds | yes | 16 | 4 | 1 | 0 | cmp.digits, pv.split |
| card.decide_fits_high | yes | 10 | 4 | 1 | 0 | card.decide_fits_low, cmp.digits, cnt.prev, pv.combine, pv.half_unit, pv.split |
| card.decide_fits_low | yes | 13 | 4 | 1 | 0 | cmp.digits, pv.split |
| cmp.decide_keep | yes | 9 | 4 | 2 | 0 | cmp.digits, pv.add_ten, pv.split, sub.fact |
| cmp.decide_more_places | yes | 93 | 55 | 21 | 0 | cmp.digits, pv.count_places, pv.split |
| cmp.decide_next_place | yes | 119 | 52 | 20 | 0 | cmp.decide_more_places, cmp.digits, pv.count_places, pv.split |
| dist.decide_from_candidate | yes | 13 | 4 | 2 | 0 | cmp.decide_more_places, cmp.decide_next_place, cmp.digits, pv.count_places, pv.split |
| div.decide_divide | yes | 125 | 40 | 16 | 0 | pv.split |
| fac.decide_go_on | yes | 42 | 8 | 3 | 0 | cnt.next, fac.decide_stop, fac.one |
| fac.decide_stop | yes | 49 | 8 | 3 | 0 | cnt.next, fac.one |
| frac.decide_same | yes | 114 | 102 | 33 | 57 (equiv_test, frac_add_equation, frac_add_like, frac_compare_half, frac_compare_test, frac_from_whole, frac_from_whole_story, frac_sum_test, mixed_add, mixed_add_story, mixed_add_sub, mixed_missing, mixed_missing_eq, mixed_sub, mixed_sum_test, order_fractions, sum_times, th_expr, th_missing, whole_times_missing) | nothing |
| frac.decide_scale_first | yes | 26 | 26 | 9 | 0 | frac.decide_same |
| ins.decide_here | yes | 39 | 8 | 5 | 0 | nothing |
| mix.decide_keep | yes | 17 | 17 | 11 | 1 (to_mixed) | nothing |
| mix.decide_wholes_differ | yes | 2 | 1 | 1 | 0 | cmp.digits |
| pv.decide_no_term | yes | 52 | 8 | 2 | 0 | pv.split |
| rem.decide_drop | yes | 8 | 8 | 5 | 0 | mul.fact, pv.split, rel.how_many_groups |
| rnd.decide_down | yes | 15 | 13 | 3 | 0 | pv.split |
| sub.decide_lend_here | yes | 76 | 39 | 15 | 0 | pv.split, sub.decide_no_regroup |
| sub.decide_no_regroup | yes | 198 | 68 | 28 | 0 | pv.split |

**Answer per choice step.** Three choices have uses that read only givens, so no edge enters them
from D: `ang.decide_inner`, `frac.decide_same` and `mix.decide_keep`. `ins.decide_here` has no use on
givens alone, but its uses share no unit (it is made on comparisons of fractions, of numbers and of
units), so it has no edge from D either. Every other choice always comes after the units in its last
column, in every in-scope problem: the carry decision after the fact that makes the column sum (and the
digit reading under it), the regroup and divide decisions after the digit reading, and so on.

Several of these rest on few problems (the card choices on one family, `mix.decide_wholes_differ` on one
problem), but over D as declared that is what "always" is: no in-scope problem is unscreened. Whether D
also holds problems that pose a skill on inputs no in-scope item states is §2 (b)'s premise, and the
screen does not decide it. `card.decide_places_free` has no in-scope use; it occurs only in a problem written to
extend the bank.

**The other one-step skills.** Of the 96 one-step skills that are not choices or method choices, 49
have a use on givens alone and 47 do not (`screen.py` without `--choices` lists each). No witness is
left to trace: every in-scope problem is already traced.

## 5. Over which problems "always" ranges (settled, fifteenth review)

P (locked), under **Edges come from the same solutions**: "A comes before B when doing B always
involves doing A." The solutions are those of "a set of problems covering the whole subject", ours
included where sources are thin; a problem written to pose one skill on supplied inputs is a
presentation, and the graph is "independent of how any skill is presented". So E is read over every
use of B in the worked solutions of the problems that cover the subject: the sampled problems and
those written to extend the bank, never the written anchors. §4 shows grade 4's in-scope problems
are all traced, so the bank's uses are all of them and the intersection is "always" exactly. A use
involves the units of the steps whose products it reads, back to the givens, with the choices and
picks recorded on those steps (fifteenth review: a method's earlier choices were missed), and of the
decisions it follows; a choice also involves the step it is made on, where every use makes it on the
same unit. What the written anchor does beyond that (one form of the operation the choice is made
for) is that problem's own prerequisite, posed once the player holds it (design A5), not an edge.

Two readings were tried and dropped. Reading edges off the written anchors (depth 1) made them a
fact about presentation. Exempting every step "a problem can pose on stated inputs" (fourteenth
review) did the same through a problem nobody poses (fifteenth review). The consequence the
fourteenth review objected to stays: a skill whose every use in the subject comes inside one family
comes after what that family always does first (dividing by ten after the fraction steps of the one
family that divides by ten). Over the subject as covered, that is what "always" says.

`procedure/dag.py` builds it (`involves`; the anchor's extra units in `extra`, checked by C8) for a subject that declares its domain traced (`DOMAIN_TRACED` in its productions.py, from a screen like §4); a subject whose bank is a sample keeps only its gates' own edges, a subset of E, until its domain is traced (Book I: its domain screen's in-scope parts are not all traced, and dag.json says so). On
grade 4: 238 edges, 9 deep, 80 skills with no prerequisite.
