# 112. Sources on undo and the practice item's encoding

> **Research record (2026-11-30).** Round 2's readers (reviews
> [3](../reviews/theory/112-undo-encoding-sources-review-3.md) and
> [4](../reviews/theory/112-undo-encoding-sources-review-4.md)) found that
> §4's range (iv) and §5's separation do not follow from §2's sources.
> Their corrections are under "Follow-ups" at the end, and they govern
> where they contradict §§2 to 5. The question this note served was
> decided by the organiser as a design call (docs/workflow.md Q2;
> decision 2026-11-30 "No undo in any mode; budget at commit; Done after
> an act"), citing §2's studies as the closest evidence. No further
> review rounds are held.

**Status:** research (Claude, 2026-11-30); round 2, the last. §2 reads
the studies nearest the quantity of §1. §3 finds what a range must cover:
how encoding depends on the kept record that an accepted cap lets differ
from U3's (completion, method, order), not undo alone. §4 declares a
range from §2 in the manner of 68 §5: being allowed to withdraw kept
commits does not raise the chance that the practice item encodes. §5
applies it to note 110 4d: U3 is at least as good as every
accepted-cap option at every law in the range and strictly better where
an undo is made, under either reading of the regret at unequal gain, so
the derivation separates the options. Governs: note 110 4e (the declared
range it needs). Update this line and the index row when it becomes a
rule (CLAUDE.md, "How to settle an open question" step 4).

**Round 2 re-derives §§2 to 5 whole** (note 103 R2, method (b)),
answering round 1 ([review
1](../reviews/theory/112-undo-encoding-sources-review-1.md), reader A;
[review 2](../reviews/theory/112-undo-encoding-sources-review-2.md),
reader B). Kumar 2020 is reported whole and read as bearing on 68 §5's
quantity (A B1, B E1). Corbett and Anderson 2001 and Waalkens, Aleven
and Taatgen 2013 are added (A B2, B3), with O'Hara and Payne 1998 and
1999, the interface-cost studies, Star and Rittle-Johnson 2008 and
Kruger et al. 2005 (B B2, B E4, E5). §3 is restated over the kept
record, with review 2's counts reproduced (B B1), 69 §4 item 2 cited (A
E1), the unfinished switch said (A E2), and the overstatement on free
acts corrected (A E3, B E3). Where each abstract was read is given (A E6,
B E2). The citation items sit inside sections re-derived whole.

**The question.** [Note 110](110-undo-and-test-tries-resolution.md) 4e
asks for "a narrower declared range, with a stated source", for how the
practice item's encoding depends on what undo allows. Note 46 R3 admits
a learner quantity only "as a declared convention with a stated source,
or a minimax over a declared range". [Note 68](68-lesson-refusal-bound-resolution.md)
§5 is the pattern: a table of studies, a range (i)–(iii) read from them,
and the comparison rerun on it.

## 1. What the quantity is

In a lesson a wrong commit is refused after it is made (68 §1; the
decision on three tries). So every accepted commit in a lesson is a right
one, and an undo there withdraws a right commit. In a test an undo can
also withdraw a wrong commit, but a scored item cannot encode the unit
(note 42 Q2 step 1), so the test leg does not touch this quantity (110
4d, "The test leg"). The quantity is therefore **how the chance that the
practice item encodes the new unit depends on the player's being allowed
to withdraw right commits**, with everything that permission changes in
the record the player keeps (§3).

Tries after a refusal are 68 §5's quantity, not this one: a lesson offers
them whether or not undo is offered, and 68 §5's range bounds them.

## 2. The literature (searched 2026-11-30)

Searches covered undo and backtracking in tutors and learning software,
learner control of error correction, revision opportunities in practice,
answer changing, strategy freedom in tutors, and practice with more than
one solution method. Reviews 1 and 2 named further studies, which were
read where reachable.

| Source | Where read | Setting | Finding | Bears on §1? |
|---|---|---|---|---|
| Corbett, A. T., & Anderson, J. R. (2001). Locus of feedback control in computer-based tutoring: impact on learning rate, achievement and attitudes. *Proc. CHI 2001*, 245–252. doi:10.1145/365024.365111 | Abstract (sciweavers.org, record 46687). The full text (pact.cs.cmu.edu) did not load here; the design details are review 1's reading of it | ACT Programming Tutor. Three tutor conditions: "(a) immediate feedback and immediate error correction; (b) immediate error flagging and student control of error correction; (c) feedback on demand and student control of error correction", and a no-tutor control. By review 1's reading, in (a) the tutor deletes an error and requires a retry, with entry forced top-down and left to right; in (b) and (c) students correct in a full structure editor and may edit later | "the three tutor-supported groups performed equivalently on tests". "The immediate feedback group with greatest tutor control of problem solving yielded the most efficient learning. These students completed the tutor problems fastest" | **Yes, the nearest.** It compares practice in which the learner may go back and revise what they entered against practice in which they may not, with post-tests. No gain from the freedom, and it took longer. It is confounded with feedback timing, and the revisions were mostly of flagged errors. |
| Waalkens, M., Aleven, V., & Taatgen, N. (2013). Does supporting multiple student strategies lead to greater learning and motivation? *Computers & Education* 60(1), 159–171. doi:10.1016/j.compedu.2012.07.016 | Author copy, ai.rug.nl/~niels/publications/Waalkens2012.pdf (abstract and §§1–4 read) | One equation-solving tutor in three versions: "(a) strict standard strategy, (b) flexible standard strategy or (c) multi strategy". 57 students in grades 7 and 8, randomly assigned | "the amount of freedom offered by the system did not affect learning outcomes"; "Students tended to use only the standard strategy and its minor variations" | **Yes, for method and order.** It varies which methods and step orders the practice record may follow, with a post-test. No gain from the freedom. Alternatives were rarely used, so it bounds the effect of permission as players use it, not of a forced switch. |
| Star, J. R., & Rittle-Johnson, B. (2008). Flexibility in problem solving: the case of equation solving. *Learning and Instruction* 18(6), 565–579. doi:10.1016/j.learninstruc.2007.09.018 | Not reached. Waalkens et al. §1, verbatim: "prompting students to solve the same equation in different ways provides better results on items measuring students' strategic flexibility. However, students' procedural knowledge improved less." | Practice that re-solves a problem by another method | Procedural knowledge improved less | **In direction only** (secondhand). A second method in the practice record lowered procedural gain. Not used to set the range. |
| Kumar, A. N. (2020). Allowing revisions while providing error-flagging support: Is more better? *AIED 2020*, LNCS 12164, 147–151. doi:10.1007/978-3-030-52240-7_27 | Full text (link.springer.com; reviews 1 and 2 read the NSF copy, par.nsf.gov 10155952) | Code-tracing tutors with error flagging; the student may revise the solution of each problem 3 or 5 times; posttest right after practice, on the concepts mastered in practice; sessions of 30 and 32 minutes | While-loop tutor: with 5 revisions, fewer concepts learned (1.30 against 1.40, p = .02; "concepts learned" is a posttest measure), fewer problems solved (3.87 against 4.44, p = .003), more time per problem (F(1, 2683) = 8.29, p = .004); the pre/post score ANOVA on learned concepts showed no difference (p = .20). For-loop tutor: a "Significant between-subjects effect of treatment on score [F(1,2165) = 5.33, p = 0.02]", 0.75 with 3 revisions against 0.77 with 5, and a significant interaction, which the author discounted "because of ceiling effect" | **No.** Revising an error-flagged solution is more tries after an error, 68 §5's quantity (§1), not withdrawing a right commit. Its for-loop score effect, discounted by its author, is on that quantity. |
| Große, C. S., & Renkl, A. (2006). Effects of multiple solution methods in mathematics learning. *Learning and Instruction* 16(2), 122–138. doi:10.1016/j.learninstruc.2006.02.001 | Abstract (sciencedirect.com, pii S0959475206000156), both quotes checked there | "presenting more than one solution method by means of worked-out examples" | Experiment 1: "Multiple solutions fostered learning." Experiment 2: "No effect of multiple solutions on learning was found. They even reduced some important spontaneous learning activities." | **No.** The methods were studied in examples, which in this game is the worked example (the first opportunity), not the practice record. Rittle-Johnson and Star (2009, doi:10.1037/a0014224, comparison of methods in studied example pairs) is in the same setting. |
| O'Hara, K. P., & Payne, S. J. (1999). Planning and the user interface: the effects of lockout time and error recovery cost. *IJHCS* 50(1), 41–59. doi:10.1006/ijhc.1998.0234 | Abstract, as reviews 3 and 4 of note 110 read it (library record); not re-read here | Experiment 1 "imposes an implementation cost only on the undo operator" | "more planning and shorter solution lengths when the operator implementation cost is high" | **In direction only.** It varies undo's cost, not its presence, and reports no learning measure. It points toward L− (cheap reversal, less planning). |
| O'Hara, K. P., & Payne, S. J. (1998). The effects of operator implementation cost on planfulness of problem solving and learning. *Cognitive Psychology* 35(1), 34–70. doi:10.1006/cogp.1997.0676 | Not reached (no abstract here or in note 110's reviews 3 and 4) | Cost on every move | Unverified | **No** (unread). |
| van Nimwegen, C., van Oostendorp, H., & Tabachneck-Schijf, H. The role of interface style in planning during problem solving (Utrecht University) | Not re-read; review 2 of this note read the full text | An interface that withholds legality information against one that shows it; no undo in either arm | More rule knowledge after the trials with legality withheld (M = 1.95 against 1.0, review 2) | **No.** No undo. It points the same way as O'Hara and Payne. |
| Golightly, D. (1996). Harnessing the interface for domain learning. *CHI 96 Doctoral Consortium* | Not re-read; review 2 | Indirect manipulation of an 8-puzzle | Better transfer, no statistics | **No.** No undo, no statistics. |
| Kruger, J., Wirtz, D., & Miller, D. T. (2005). Counterfactual thinking and the first instinct fallacy. *JPSP* 88(5), 725–735. doi:10.1037/0022-3514.88.5.725 | Not read; in note 110's review record (review 4) | Changing answers on multiple-choice exams | — | **No.** An exam is a scored item, which cannot encode the unit (§1). |

**What the table shows.** Two studies vary the learner's freedom to go
back over or vary what the practice record holds, with post-tests:
Corbett and Anderson (freedom to revise entered work) and Waalkens et al.
(freedom of strategy and step order). Neither finds a gain from the
freedom, and Corbett and Anderson find the constrained practice fastest.
The studies of reversal cost and interface style, and Star and
Rittle-Johnson secondhand, point the other way where they point at all:
cheaper reversal, or a second method in practice, with less planning or
less procedural gain. No study found shows a gain from being allowed to
withdraw or revise a right step. The one measured gain from more revision
(Kumar's for-loop score, discounted by its author) is on tries after an
error, 68 §5's quantity.

## 3. What a range must cover

110 4d's comparison is U3 (no undo) against each accepted-cap option M
(undo allowed, the budget counting accepted commits). A state of the
comparison fixes the law and the player, the player as a rule from what
is offered to what they do. A state cannot depend on the option taken,
so under U3 and under M the player makes the same acts until M offers an
undo and they take it. (With acts free under each option, the largest
regret over a range holding any law that reads the record would be one
node for every option, whatever the options are; review 1 E3.)

Under M, an undo changes the kept record in ways U3 cannot reach. Under
U3, a kept commit stays, and 69 §4 item 2 makes an act correct only at
"an enabled step of a method still alive", so after a step that method B
lacks, no step of B alone can be kept: the player finishes the first
method or submits short (A E1). Measured on all 179 compiled grade 4
items (review 2's check, rerun here with the same output):
- 27 items have methods with different step sets. On 12 of them a switch
  after one undone commit can finish the other method within the budget.
  On the other 15 every switch stops at the budget with the other method
  unfinished, and the run then fails the item.
- 152 items have one step set, so no switch exists.
- On the 167 items where no switch can finish (152 and 15), the budget
  equals the length of every method a player can follow, so under an
  accepted cap any undo of a right commit leaves the kept record short of
  a complete method at the cap.

So a law in note 42 Q2 step 1's class ("dependence on the first practice
record") can separate U3 from M through the kept record without reading
the undo at all:
- **Lc** encodes only on a kept record that completes a method. With the
  player who undoes once, U3 holds the node and M does not (167 items).
- **Li** encodes only on a kept record that does not complete one, or
  only on one that follows method B (a possibly unfinished record). M
  holds the node and U3 does not.

A range that excludes only "encoding rises because the record holds an
undo" leaves Lc and Li, and 110 4d's first level ties again at one node.
So the range must bound the dependence on the kept record in every way an
accepted cap lets it differ from U3's: whether it completes a method,
which method it follows, and the order of its steps (B B1).

## 4. The declared range

The studies of §2 measure the chance of learning under each permission,
over randomly assigned learners acting as they choose. So the range is
stated, as 68 §5's was, on the chance that the practice item encodes the
new unit, here as a function of what the practice item allows:

- **(iv) Being allowed to withdraw kept commits does not raise the chance
  that the practice item encodes the new unit**, through any change it
  makes to the kept record (completion, method, order). Sources:
  - Corbett and Anderson: practice with the freedom to revise entered
    work and practice without it "performed equivalently on tests";
  - Waalkens et al.: freedom of strategy and step order "did not affect
    learning outcomes";
  - no study found shows a gain from the permission, and the studies
    that point at all point toward a loss (O'Hara and Payne 1999; Star
    and Rittle-Johnson 2008, secondhand), as 68 §5 (iii) declared "no
    gain" where no study showed one.

Every law in the range is otherwise free, as in note 42. In particular
(iv) allows the permission to lower the chance (L−, Lc), which the
direction-only sources suggest and which no source measures.

**What (iv) does not rest on.** It does not read Kumar 2020 or Große and
Renkl 2006 (§2, last column). It does not claim that the two studies show
equality: their samples are small (57 students; Corbett and Anderson's
size is from the full text, which review 1 gives as 40), and a null
result bounds a gain only as far as such studies can see one. That is the
same standard 68 §5 (iii) applied to a fourth try.

## 5. The comparison rerun on (iv)

Under (iv), at every law in the range the chance that M's practice item
encodes is at most U3's. So:
- **Gain.** At every law, U3's gain is at least M's. Where (iv) holds
  with equality, the gains are equal; where the permission lowers the
  chance, U3's is higher.
- **Bias, where the gains are equal.** U3's runs are M's runs with no
  undo. Every undo M allows adds an undo and a re-commit to U and H
  (note 44 item 2, "one count per kind of commit"), and on the 167 items
  of §3 it also forfeits completion. Corbett and Anderson's constrained
  condition was the fastest. So U3's bias is at least M's, and higher
  wherever an undo is made.
- **Regret.** U3's regret is 0 at every law: it is best on gain, and at
  equal gain best on bias. Every accepted-cap option's regret is positive
  wherever an undo is made. This holds under both readings of the regret
  at unequal gain that note 110 4d records (R1, the gain-level shortfall;
  R2, Blackwell's constant term): U3 is never behind, so no reading of
  its shortfall is needed.

**The derivation separates the options: U3 in lessons and tests.** For
note 110 this is A4's second exit once its draft `undo-lessons-tests` is
rebuilt from A1 with (iv) as an input row, which is note 110's next round
after this note passes. Its A2 exit (the regret at unequal gain) no
longer decides anything there, since U3's regret is 0 under both
readings.

**What would change it.** A study showing that the freedom to withdraw or
revise right steps in practice raises later performance, against its
absence, would reopen (iv). Reading Corbett and Anderson's full text
could change what its row sources (for example, if later editing in (b)
and (c) were limited to flagged errors, its comparison would move toward
68 §5's quantity, and (iv) would rest on Waalkens et al. and the
absence of any gain).

## Follow-ups (reviews 3 and 4)

These correct §§2 to 5. They are recorded, not re-derived, since the
question was decided outside this note.

1. **No source varies the withdrawal of a right move** (review 3 B1,
   review 4 B2). Corbett and Anderson vary who controls the correction of
   errors. In the same design, students "only deviate to go back and fix
   errors" (CogSci report, review 4), which is 68 §5's quantity by §2's
   own test for Kumar 2020. Waalkens et al. vary which strategies the
   tutor accepts as right, and U3 and every accepted-cap option accept
   every stored method from the first commit (69 §4 items 1 and 2). So
   both rows are "in direction only" at most, and (iv) rests on the
   absence of a study showing a gain, without a direct measure of its own
   quantity of the kind Kortemeyer was for 68 §5 (iii).
2. **The range is a group average** (review 3 B2, review 4 B1). The
   studies average over learners who chose whether to use the freedom,
   and both report that few used it. §5 applies (iv) at each state of §3,
   one law and one player. A null average does not exclude L+ or Li for
   the player who undoes. Read as its sources give it, (iv) leaves 110
   4d's tie; read per player, it has no source.
3. **Completion is an extension** (review 3 B3). No source's permission
   changed whether the record could complete, while here any undo under
   an accepted cap forfeits completion on 167 items. If (iv) were kept it
   would have to state that extension, as 68 §5 did for its own.
4. **The test leg trades off** (review 4 B3). On 12 items an accepted-cap
   option recovers a test slip that U3 keeps (110 4d). At laws of equal
   gain that is a bias term in M's favour, so "U3's regret is 0 at every
   law" does not follow even granting (iv).
5. Reviews 3 and 4's editorial items stand as recorded in those reviews.

