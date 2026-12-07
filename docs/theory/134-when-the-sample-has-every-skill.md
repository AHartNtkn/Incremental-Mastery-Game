# 134. When the sample has found every skill

**Status:** research (Claude, 2026-12-02); in progress. Governs: How much of an admitted domain must be traced before the skill set is complete: every admitted item, unless every key the productions can form is already covered; screening by proof sketch, full traces for witnesses; the S3 trace test reads existence of a target-only solution; pick and where-to-apply keys are screened by a sketch at the grain of its choices, since no list of productions bounds them usefully (§4). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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
applies gives its production keys. Its pick and where-to-apply keys depend
on where each step stands in the solution, and §4 says how they are
screened. So every item of I is screened by a sketch, and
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
6. Screen the pick and where-to-apply keys by §4: an item whose bound
   B(S) holds no untraced key is done; every other in-D part, the model
   test's included, gets a sketch at the grain of its choices, and every
   witness of a new key is traced.

## 4. Keys fixed by where a step stands (2026-12-07)

Two kinds of key are fixed by a step's place in the worked solution, not by
the production it applies: a pick key `pick:<goal>:<card>` by the goal the
card is cited for where rival cards apply (note 54, note 149), and a
where-to-apply key `aux:<rule>:<rule it is for>` by the first later step its
objects reach (note 147 §4). A sketch that lists the productions names
neither, so C3 as first applied screened production keys only. On Book I
(2026-12-07) every production key of the 6,441 sketches is traced, while
the traces' 595 units include 180 pick and 300 where-to-apply keys that no
screen has read.

**C5. The vocabulary is not covered.** Where-to-apply keys pair a choosing
step with what it is for. On Book I the choosing steps are 9 gestures and
readings and 60 propositions, taught constructions and lemmas; a gesture
can be for any of 117 non-base steps and a proposition-level step for any
of the 60 (note 147 §4), so |V_aux| = 9·117 + 60·60 = 4,653. The traces use
300. C2 cannot stop the screen.

**C6. How an untraced item's keys are found, and the bound.** A sketch S
that lists productions bounds the item's where-to-apply keys by

  B(S) = { aux:c:f : c a gesture, f ∈ S non-base } ∪ { aux:c:f : c, f ∈ S proposition-level },

since every choosing step is a gesture or a production of S and what it is
for is a later step of S. An item whose B(S) holds no untraced key adds no
where-to-apply key and needs nothing more. Otherwise its keys are found by
a sketch at the grain of its choices: the production sketch plus every
choosing step with the step it is for, found by note 147 §4's reach rule on
the sketch's own steps, and every inference cited where a rival card
applies, with its goal. The full trace of a witness confirms it, as in C3.
An item put in D by the model test (C4, note 141) has no production sketch,
and the argument that admits it without one covers production keys only:
it is sketched at the grain of its choices like any other.

On Book I the bound clears no item: for each of the 6,441 sketched parts
B(S) holds between 4 and 865 untraced keys (median 85). So every
in-D part is sketched at the grain of its choices
(`content/euclid-book1/procedure/domain/screen/choices.tsv`, read by
`screen.py`), and every witness of a new key is traced.

**C7. What the screen will find.** Seven parts drawn at random from the
5,027 distinct sketched results (seed 20261207) were sketched at the grain
of their choices: four use a where-to-apply key no trace uses, five keys in
all. On the 100 traced problems, 119 of the 225 where-to-apply keys that
follow note 147 §4 (below) occur in one problem only, so Good–Turing
expects about 1.2 new keys from the next problem traced and Chao2 puts the
total at least 368; those 100 were chosen as witnesses of production keys,
so both figures are indications, not bounds. Picks: 64 of 180 keys occur
once, about 0.6 new per problem. The screen is therefore expected to add
hundreds of where-to-apply keys, each a skill with a witness to trace.

**C8. What decides its size.** The size follows from the key's grain. With
one key per (rule, rule it is for), a move gets a key for each different
step it serves, which is the splitting [note 151](151-binding-skills.md)
found on grade 4's column methods; whether it is the right grain for Book I
is the same open question. For comparison only: if the key were the
choosing rule alone, 60 of the 69 choosing rules are traced (the 9 not are
four propositions, one taught construction and the four readings made base
on 2026-12-07), and the bound would clear 6,060 of the 6,508 in-D parts.
The other 448 are the 67 of the model test and 381 whose sketches use one
of the five untraced propositions or taught constructions; once each of
those five has a witness that uses it as a choice, the 381 clear too.
Four of the five have one in `choices.tsv` (2026-12-07); the fifth is used
in three in-D parts, each time as a final step that no proposition-level
step follows, so at that grain it is no key.

**C9. The model test's parts have no sketch to read.** C4 puts 67 parts in
D because a Book-I-only solution exists (note 141), but none has been
written, and several (concurrences and collinearities whose known proofs
use ratios, extremal figures, Apollonius's problem) have no known short one.
Their production keys are units whatever the solution, but which step each
choice of theirs is for depends on the solution, so at either grain their
where-to-apply keys stay unscreened until each has a written Book-I-only
solution, its intended one being the shortest (C4). Until then the screen
is complete over the other 6,441 parts only, and says so. Under the current grain all 6,508 are sketched.
Note 151's answer decides which screen is run; the screen at the current
grain proceeds meanwhile, since its sketches record each choosing step and
the step it is for, from which the keys at any coarser grain are read.

*Where the tool and the rule differ.* `tools/purposes.py` gives a
proposition-level step that reaches no later proposition-level step the
first non-base step it reaches, and 75 of the 300 traced where-to-apply
keys are such pairs; note 147 §4 says such a step has none, since its
instance is the goal's and its pick tests it. The screen follows the rule.
