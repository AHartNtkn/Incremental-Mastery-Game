# 112. Sources on undo and the practice item's encoding

**Status:** research (Claude, 2026-11-30); in progress. **No range is
declared yet.** §2 finds no source that measures the quantity, and §3
shows that a range on undo alone would not separate note 110's options.
Governs: note 110 4e (the declared range it needs). Update this line and
the index row when it becomes a rule (CLAUDE.md, "How to settle an open
question" step 4).

**The question.** [Note 110](110-undo-and-test-tries-resolution.md) 4e
asks for "a narrower declared range, with a stated source, for one
learner quantity. It is how the practice item's encoding depends on
whether the player may withdraw an accepted commit." Note 46 R3 admits a
learner quantity only "as a declared convention with a stated source, or
a minimax over a declared range". [Note 68](68-lesson-refusal-bound-resolution.md)
§5 is the pattern: a table of studies, a range (i)–(iii) read from them,
and the comparison rerun on it. This note does the first part for undo.

## 1. What the quantity is

In a lesson a wrong commit is refused after it is made (68 §1; the
decision on three tries). So every accepted commit in a lesson is a right
one, and an undo there withdraws a right commit. A player does that to
leave one taught method for another, or to redo a step. In a test an undo
can also withdraw a wrong commit, but a scored item cannot encode the
unit (note 42 Q2 step 1), so the test leg does not touch this quantity
(110 4d, "The test leg"). The quantity is therefore: **how the chance that
the practice item encodes the new unit depends on the player's being
allowed to withdraw right commits.**

## 2. The literature (searched 2026-11-30)

Searches covered undo and backtracking in tutors and learning software,
revision opportunities in practice, answer changing, and practice with
more than one solution method.

| Source | What was read | Setting | Finding used |
|---|---|---|---|
| Kumar, A. N. (2020). Allowing revisions while providing error-flagging support: Is more better? In *Artificial Intelligence in Education* (AIED 2020), LNCS 12164, 147–151. doi:10.1007/978-3-030-52240-7_27 | Full text | Code-tracing tutors, error flagging, 3 against 5 revisions allowed per answer | While-loop tutor: with 5 revisions, fewer concepts learned in practice (1.30 against 1.40, p = .02), fewer problems solved (3.87 against 4.44, p = .003), more time per problem (F(1, 2683) = 8.29, p = .004); no posttest difference. For-loop tutor: "No such differences were found between treatments". **More revision opportunities raised no measured learning, and cost practice time.** It revises wrong answers, has no zero-revision arm, and is not an undo of a right step. |
| Große, C. S., & Renkl, A. (2006). Effects of multiple solution methods in mathematics learning. *Learning and Instruction* 16(2), 122–138. doi:10.1016/j.learninstruc.2006.02.001 | Abstract only (full text not reachable) | Worked examples in combinatorics and probability, multiple against uniform solutions | Experiment 1: "Multiple solutions fostered learning." Experiment 2: "No effect of multiple solutions on learning was found. They even reduced some important spontaneous learning activities." The methods were **studied in examples**, which in this game is the worked example (the first opportunity), not the practice record. |
| Otto, H. E. (1992). UNDO, an aid for explorative learning? *Journal of Computer Science and Technology* 7(3), 226–236. doi:10.1007/BF02946572 | Abstract only | One-step undo in exploratory learning of software | Undo "does not guarantee successful explorative learning of a complex cognitive skill." No measured comparison is visible in the abstract. |

**No study found compares practice with and without permission to
withdraw a right step and measures later performance.** The nearest
evidence points two ways. Kumar's revisions and Große and Renkl's second
experiment show no gain from more chances or more methods, and some cost;
their first experiment shows a gain from more methods, but in studied
examples. None of the three measures the quantity of §1.

## 3. What a range would have to cover

110 4d separates nothing because of two laws, L+ (encodes only on a
record holding an undo) and L− (encodes only on a record with none). A
range read from §2 in the manner of 68 §5 (iii), "no study shows a gain",
would exclude L+: encoding never rises because a record holds an undo,
over the same record with the undone commits removed. That does not end
the tie. Undo also changes **which kept records the player can reach**: a
player who starts one taught method can switch to another under an
accepted cap, and under U3 must finish the first. A law that encodes
when the kept record follows method B and not method A depends on no undo
at all, is inside note 42's class ("dependence on the first practice
record"), and gives the accepted-cap option the node that U3 lacks, for
the same player up to the switch. So L+ returns as a law on kept records.

A range that separates must therefore also bound how encoding depends on
**which taught method the kept record follows**, or on the record beyond
its refusals. §2 holds no source for that either. Whether the player's
acts are taken as the same under each option up to the first undo (as
used above) or free under each is itself unstated in 110 4d; with free
acts every pair of options ties at one node, whatever the law, so the
comparison needs the coupled reading.

## 4. Where this leaves 110

- The missing input of 110 4e is two learner quantities, not one: the
  dependence of encoding on undos in the record, and on the method the
  kept record follows. Both are Claude's research (note 46 R3); neither is
  sourced by §2.
- 110 4d's act range should state the coupling of §3.
- Until a source is found, 110 4e's state holds: U0 runs and
  `durations.py` refuses every item.

Further search, if pursued: studies that vary learner control over
backtracking in step-based tutors with a delayed posttest, and studies
that assign which of two taught methods is practised and measure
retention of a shared step.
