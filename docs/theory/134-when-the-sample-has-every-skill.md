# 134. When the sample has found every skill

**Status:** research (Claude, 2026-12-02); in progress. Governs: How much of an admitted domain must be traced before the skill set is complete: every admitted item, unless every key the productions can form is already covered; screening by proof sketch, full traces for witnesses; the S3 trace test reads existence of a target-only solution. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Procedure P makes a skill of every unit that a traced
problem of the domain D executes (§7.3, §7.13). When D's support is a
finite set I of admitted items (note 39 S3, note 50 H1), how many of them
must be traced before the skill set is known to be complete, and what
decides whether an item of a wider instrument is in I? A thread that
stops early ships a DAG with a skill missing; one that traces every item
in full when most add nothing spends weeks on solvers that change no
node.

## 1. The objective problem

Let Π be the target's productions (for a text: its definitions,
postulates, axioms and propositions, each as an inference or a
construction, with the recognitions and decisions §7.15 items 9–13
define). Every step of a trace has a key: the production it applies, the
`pick:<goal>:<production>` key of a choice at an inference site (note
54), a `rec.*` recognition, `plan` or `suppose`. Keys are drawn from a
finite vocabulary V(Π), computable from Π alone.

Executions, inferences and recognitions are never merged (§7.17 item 2):
each has its own single-step gate as a separating problem. Decisions are
keyed by goal, feature and option set (note 77). So the units of a bank
are exactly the keys its traces use, and the skill set of D is

  U(I) = ∪_{q ∈ I} keys(τ(q)) ⊆ V(Π).

The problem is to compute U(I).

## 2. Result

**C1. No sample of I certifies U(I).** A key used by one item of I and
by no other is in U(I), and no statistic of the traced part says whether
an untraced item is such an item: an estimate of unseen mass (Good–Turing
and its relatives) bounds the expected weight of unseen keys, not their
absence, and §7.4 (A) asks for a stopping certificate, not a failed
search. So every admitted item must be screened, unless the next rule
applies.

**C2. Stop when the vocabulary is covered.** If the keys of the items
traced so far cover V(Π), no further item can add a unit, and the skill
set is complete. Otherwise an uncovered key k is outside U(I) exactly when
no item of I uses k, which is shown only by screening all of I.

**C3. Screen by sketch, trace the witnesses.** Deciding which keys an item
uses needs its method, not its stored trace at the grain of every
recognition: a worked solution sketched as the sequence of productions it
applies, each with the kind of statement it concludes, gives its
production and pick keys. So every item of I is screened by a sketch, and
an item gets its full trace (P step 2) when its sketch uses a key no full
trace yet uses. The full trace then confirms the key (or shows the sketch
wrong, and the item is screened again). Items that add no key still enter
D at their weights and are traced when their family is built for a pool;
they change no skill.

**C4. The trace test reads existence.** Under note 39 S3 an item of a
wider instrument is in D exactly when its worked solution uses only the
target's content. Its worked solution is any valid one: the item is in
when it has a solution whose statement and every step use only the
target's own definitions, postulates, axioms and propositions, and its
stored worked solution is then the shortest such solution (the intended
solution, §7.16). A notion the item's statement uses that another part of
the text defines enters the solution by its definition: applying that
definition is a step (its own production and key), and every property of
the notion the solution needs is proved inside it from the target (design
A6, the project lead's choice "Any solvable with Book I alone", 12-02 18:24). The
item is out only when it has no such solution: when its notion's
definition cannot be applied with the target's productions (a theory of
ratio for magnitudes in general, numbers as measures, solids, another
subject's quantities), or when its result does not follow from the target
at all. The subject's domain declaration lists the notions so out.
Existence is decided by the target's models, without a search
([note 141](141-book-one-solvability-by-models.md)). A
solution that
cites a result outside the target but could be replaced by the target's
own proof of it does not put the item out: the master of the target
solves it with the target alone.

*Why.* D is what a master of the target must solve (§7.2). Whether such a
master can solve an item depends on whether a solution within the target
exists, not on which solution an examiner of a wider syllabus expected;
reading the instrument's syllabus to choose the solution would let a
source's organization decide scope (design A6). For the skill set the
reading matters little: a target-only solution of a result proved in
another part of the text uses the target's productions, so it can add a
key only when it is the first item to use that production.

## 3. What this asks of a build

0. Π holds every statement of the target, not only those the traces so
   far needed: a production missing from Π is a key no sketch can name.
1. List every admitted instrument (note 50 H1, H3) and transcribe its
   items.
2. Class each item part (H4). A reproducing part has weight 0 and adds no
   key (§7.9 item 7 as the project lead's target sets it).
3. For every other part, decide C4 and, if in, write a sketch.
4. Trace in full every item whose sketch has a key not yet traced.
5. Stop when every part is screened, or earlier when V(Π) is covered
   (C2). Report the keys of V(Π) no item uses: they are not skills.
