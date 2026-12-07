# 134. When the sample has found every skill

**Status:** research (Claude, 2026-12-02); in progress. Governs: How much of an admitted domain must be traced before the skill set is complete: every admitted item, unless every key the productions can form is already covered; screening by proof sketch, full traces for witnesses; the S3 trace test reads existence of a target-only solution; where-to-apply keys are screened by a bound from the production sketch and, where it does not clear, a sketch at the grain of the item's choices; pick keys by a bound on cards and possible rivals, and witnesses where it does not clear (§4). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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
solution, §7.16) among those the statement admits. A method the statement
asks for (prove it as a named proposition does, or without a named
result) is part of the problem, not the form of its answer, so the
solutions it admits are those keeping to it, and note 55's grants and the
family's mask (G2) say which those are. A notion the item's statement uses that another part of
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
   B(S) holds no key not yet found is done; every other in-D part, the
   model test's included, is sketched at the grain of its choices until
   each key in its bound is found or shown absent, and every witness of a
   new key is traced.

## 4. Keys fixed by where a step stands (2026-12-07)

Two kinds of key depend on where a step stands in the worked solution, not
on the production it applies: a pick key `pick:<goal>:<card>`, fixed by the
goal the card is cited for where rival cards apply (note 54, note 149), and
a where-to-apply key `aux:<rule>`, which a step carries when it chooses
where it applies (note 147 §4: a base gesture, or a proposition-level step
whose result a later proposition-level step reaches) and which is keyed by
the choosing rule alone (note 151 §4). A sketch that lists the productions
names neither directly, so C3 as first applied screened production keys
only.

**C5. The vocabulary.** On Book I the choosing rules are the 5 gestures and
the 58 propositions, taught constructions and lemmas, so |V_aux| = 63 (a
reading chooses nothing: a production reads the positions it needs off the
figure, note 147 §4). aux:I.7 and aux:I.14 are never keys
(C7). C2 cannot stop the
screen, so it runs part by part (C6, C7).

**C6. How an untraced item's keys are found, and the bound.** A sketch S
that lists productions bounds the item's where-to-apply keys by

  B(S) = { aux:g : g a gesture } ∪ { aux:c : c ∈ S proposition-level, S having another step that is not a reading of the figure },

because every choosing step is a gesture or a production of S, and a
proposition-level step chooses unless the goal of its scope is its result
or restates that result alone (note 147 §4): it chooses when a later
proposition-level step reaches it, when its result is combined with
others or with a hypothesis read beside it, or when it refutes a
supposition. A sketch with no step but c and readings of the figure has
c's result as its goal. An
item whose B(S) holds no key that a trace or a witness has not already
found adds no key. Otherwise it gets a sketch at the grain of its choices:
the production sketch plus every choosing step with the step it is for,
found by note 147 §4's reach rule on the sketch's own steps (the purpose is
not in the key, but it is the evidence that the step chooses), and every
inference cited where a rival card applies, with its goal. One such sketch
per key is enough: it is the key's witness, and its full trace confirms
it, as in C3. An item put in D by the model test (C4, note 141) has no
production sketch, and the argument that admits it without one covers
production keys only, so it is sketched at the grain of its choices like
any other.

**C7. Where Book I stands** (`content/euclid-book1/procedure/domain/screen/`,
`screen.py` reports it; `domain/screen.json` publishes it by problem id for
the skill side). Every one of the 6,441 sketched in-D parts is screened for
where-to-apply keys. The bound clears 6,392 of them, and the other 49 are
sketched at the grain of their choices in `choices.tsv`. No part holds a
key the split lacks, apart from aux:I.25 and aux:I.43 (below).

- **Keys found.** The witnesses found 10 keys that no trace had, and each
  is in the split from a full trace: aux:I.19, I.20, I.24, I.37, I.39,
  I.41, c.I22, c.I42, c.I45 and I.32.cor1. I.32.cor1 is no longer a
  production (the corollary is not Euclid's); its witness now applies I.32
  to the diagonal's two triangles, whose key the traces have. Under the narrower exemption of note 147
  §4, aux:I.7, I.21, I.25 and I.35 are keys too, and the traces have them.
- **I.5.under.** I.5's second conclusion, the angles under the base, is a
  production of its own. A sketch's I.5 is read as both, so every part
  whose sketch applies I.5 with something more holds aux:I.5.under and
  pick:any:I.5.under. One part needs it on its shortest route (the angles
  outside an equilateral triangle whose sides are produced); its trace
  put I.5.under, aux:I.5.under and pick:any:I.5.under in the split.
- **A step chooses only where it has a choice** (note 147 §4 as
  sharpened): only where, at that point, another binding of its rule
  brings about something else. The traces had I.7, I.18, I.24, I.25 and
  I.43 only where they had one binding, so those keys left the split and
  need witnesses with a second binding; a sketch cannot see bindings, so
  the bound keeps them. aux:I.18 and aux:I.24 are witnessed (a quadrilateral
  with its longest side opposite its shortest; lines from a point within a
  circle to its circumference). aux:I.7 is never a key: every application
  concludes the same statement, the impossible, so no two bindings bring
  about different things (`screen.py` no_choice; `screen.json` "absent").
  aux:I.25 and aux:I.43 are open, and `dag.json` lists them so. aux:I.43
  has a witness to trace, u45cb8cb891 (a parallelogram cut by parallels to
  its sides: a reductio puts a second point on a diagonal, with I.43 about
  each), deferred as a large construction. For aux:I.25 no sampled
  statement was found whose short solution has I.25 with a second binding:
  its 5 untraced sketches compare one pair each. Showing either absent would need a
  sketch at the grain of bindings of every part that holds it.
- **I.14 is never a key**, since its inputs are two drawn straight lines
  through a point: the line it proves is a reading of the figure, posed
  only when the statement states it (note 65 K1), and then the goal is its
  result.
- **Readings choose nothing**, since a production reads the positions it
  needs off the figure.
- **First reads corrected.** Nine first reads of choice sketches were
  wrong, and each is corrected in `choices.tsv` with its reason (four fed
  no later step, four had shorter routes, one cited no line I.14 proves).
- **Meetings and Postulate 5** (note 157). A sketch's rec.meets does not
  say whether its meeting falls on a drawn line or beyond both, nor
  whether a requested meeting is drawn across, so the screen reads it as
  also standing for Postulate 5's route (a transversal, I.29, the
  whole-and-part inequality, post.5). 1,546 parts' sketches carry it;
  every production of the route is traced, and none adds a key.
- **Denials close by their own step.** A part whose requested result is
  that something does not exist, cannot happen or is unique is proved by
  supposing the opposite and closing on a contradiction, so its sketch
  names the supposition and the closer (ax.absurd, I.7 or def.I.23); a
  counterexample is closed by the whole-and-part inequality. 31 sketches
  that lacked them were re-sketched (round-7 review). Nine sketches, ten
  parts, close by Definition 23 (def.I.23: two lines held parallel cannot
  share a point), where the supposition makes two lines parallel that
  meet, so def.I.23 is needed; it was the one production in D sketches no
  full trace had when this was written.
- **c.I45 on a triangle.** c.I45 takes four or more corners, and sketches
  often wrote it where the figure is a triangle, where c.I42 is the card.
  The bound reads a sketch's c.I45 as c.I42 too.

The bound reads a sketch's key as every reading of its production (`c.I3`
for I.3 on a ray or on a line; I.5 as I.5 and I.5.under).

Left for where-to-apply keys: witnesses for aux:I.25 and aux:I.43, and
the 67 parts of C9.

**C8. Why the grain decided the size.** Under note 147 §4's first key,
`aux:<rule>:<rule it is for>`, |V_aux| was 4,653, the bound cleared no
part, and the 100 traces still gave about 1.2 new keys per problem
(Good–Turing): the screen would have needed a choice sketch of every in-D
part. Keying by the choosing rule bounds the vocabulary by the
productions, whatever is sampled.

**C9. The model test's parts have no sketch to read.** C4 puts 67 parts in
D because a Book-I-only solution exists (note 141), but none has been
written, and several (concurrences and collinearities whose known proofs
use ratios, extremal figures, Apollonius's problem) have no known short one.
Their production keys are units whatever the solution, but which step each
choice of theirs is for depends on the solution, so at either grain their
where-to-apply keys stay unscreened until each has a written Book-I-only
solution, its intended one being the shortest (C4). Until then the screen
is complete over the other 6,441 parts only, and says so.

**C10. Picks.** A pick key is `pick:any:<card>` where one application of
the card concludes statements of one kind, or the card is a construction,
and otherwise `pick:<kind>:<card>` for each kind of its conclusion a later
step uses (note 149 R1, `construct.pick_keys`). So the key is fixed by the
card and, for the five cards that conclude several kinds at once (I.4,
I.21, I.26, I.33, I.34, read off every stored run), by the kind. A step
has a pick only when its menu holds a rival: another production of the
family's palette that can conclude a statement of a kind its goal has.
`screen.py` bounds a part's pick keys from its production sketch by every
key of every card the sketch applies, keeping a key only when some kind it
concludes has a possible rival anywhere in Book I. The rivals are read from
the productions: a declared production rivals the kinds it declares; the
common notions conclude only equalities and inequalities (their code); a
reading (rec.*) is a figure-case decision, whose choice is its options and
not a menu, and is on no palette; ax.not_not concludes the fact inside a
denied denial, so it rivals a kind only in a sketch with a reductio, and
only for a kind a shortest solution can prove by reductio. That is an
equality, an inequality, or a kind whose denial some step other than
ax.absurd takes (a typed port names it; the fact* readers read only
equalities, right angles, incidences and touchings). For any other kind,
a reductio from its denial reaches the impossible only by deriving the
statement itself inside it, by steps that never read the supposition, and
those steps prove it outside at less cost. So a segment, an angle in a
segment, a sector, a circle about or in a figure, and the line I.14 proves
have no rival, and their cards no pick.

One key is shown absent by argument. def.II.2 concludes a gnomon equal to
its parts, and that is the only statement of its kind a solution has. A
common notion concludes only about magnitudes its input facts already
name, and no fact names a gnomon before def.II.2 reads it; every sketch
holding the card has one gnomon, read once. So pick:any:def.II.2 never
has a rival (`screen.py` ABSENT).

A sketch names its suppositions but not what they suppose, and a reductio
whose supposition is a denial ends through a denied denial, so the screen
reads every supposition as also standing for ax.not_not; at that step the
cards of the kind it concludes are its rivals (round-7 review F3).

One choice key is shown absent by argument. `plan`, the choice of method
(note 54 C4), takes no input and concludes only a method's name, which no
production reads. A solution with its plan step removed is still a
solution and one step shorter, so the shortest solution a part stores
(C4) never has one; the method shows in the first step where the methods
differ, which is that step's own key (note 140, note 147 §4). screen.json
records it under "absent" as "choice".

On Book I, 82 parts are traced, and their keys are their traces' own, read
off the menus (`screen.json` "aux_from": "trace"). Of the other sketched
parts the bound clears 4,713; 1,646 hold one or more of 7 keys no trace in
the split has:

| key | parts | rival | state |
|---|---|---|---|
| pick:any:ax.not_not | 1,383 | the cards of the kinds a reductio can prove | open |
| pick:any:ax.absurd | 1,376 | I.7 | open |
| pick:any:def.III.3 | 322 | def.III.2 (a line touching a circle, or not cutting it), for the kind not:in | open |
| pick:any:c.I45 | 169 | the angle and area cards, through the angle or the area it concludes | open |
| pick:>:a:I.21 | 42 | I.16, I.18, I.25 and the common notions of inequality | open |
| pick:any:def.I.23 | 9 | ax.absurd and I.7, the other closers | open; the traced part (perpendicular_off_the_middle) has no rival at its def.I.23 step |
| pick:any:I.7 | 1 | ax.absurd | open; the two traced parts have no rival at their I.7 steps |

pick:=:a:I.26.asa and pick:any:I.5.under, open before, are in the split
from witness traces. The dag stage reads `domain/screen.json` and records
the keys still open in `dag.json`.

Whether each occurs depends on whether a rival has a binding on the figure
at the step, which a production sketch does not record. Each key is
settled by a traced witness (the menus are computed on the trace) or by an
argument that its rival never binds where the card is on a shortest route.
For ax.absurd and I.7, each the other's only rival: if both bind at one
step, the reductio could have closed at the earlier of the two moments
they became possible, so on a shortest route they bind together only when
one step's result completes both, a contradiction and I.7's figure.

Left for picks: the 5 keys above.
