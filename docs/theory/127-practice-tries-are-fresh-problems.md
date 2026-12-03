# 127. A lesson's tries are fresh problems: translating Math Academy's question window

**Status:** resolution (Claude, 2026-12-02), built: decision 2026-12-02
"A lesson's practice tries are fresh problems (note 127)". §3 settles the
rule from the governing texts; no outside ask is needed (§5). Governs:
the lesson's practice tries: interfaces/src/engine/session.ts
(one submission per lesson item), game/src/ui/Card.tsx, procedure/durations.py
practice model; question Q-TRIES. Update this line and the index row when
it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Design A6 ends a failed lesson "after a certain amount
of tries" and says "we can copy what Math Academy does" (the project lead,
2026-12-01 19:02). Decision 2026-12-01 "A lesson ends at its third wrong
answer, from Math Academy's question window" copied Math Academy's
window of 5 questions and derived the three: after w wrong answers the
earliest pass takes w + 1 + a answers (a = 2 agreeing scored items, note
42 Q2), which fits in 5 while w ≤ 2. The game counted those w answers as
**resubmissions of one practice problem**: the practice item stayed open
after a wrong end state ("Not quite yet. Have another look."), the third
wrong submission on the same instance failed the lesson, and only then was
the correction shown. Math Academy's window counts **fresh questions**. Is the
translation right, and if not, what is?

## 1. What Math Academy counts (facts as published, not endorsements)

- A knowledge point is "a worked example, followed by 2-5 practice
  questions on the same type of problem as the worked example" (*The Math
  Academy Way*, p. 397, justinmath.com/files/the-math-academy-way.pdf).
- "a series of up to 5 practice problems. If the student gets two practice
  problems correct in a row, then they move on to the next example"
  (mathacademy.com/how-it-works).
- "If a student is unable to demonstrate mastery of a KP within 2-5
  questions, then they 'fail' the lesson" (*The Math Academy Way*, p. 397).
- "Every question has an explanation" (how-it-works), and the bank holds
  "10+ questions (with full solutions) within each KP" (*The Math Academy
  Way*, p. 165). Students are told "When you get a question wrong, read
  the explanation carefully" (study tips).
- A re-attempt after a failed lesson uses changed questions: "we change up
  the questions and even wait for a delay period" (p. 313).

So the unit Math Academy's window counts is one problem, answered once,
after which its full solution is shown, and the next count is a different
problem of the same type. Nothing published describes answering the same
question again.

## 2. What the game's governing texts say about a try

- Interfaces §1: an attempt is judged by its end state; wrong moves are
  kept and cost only time; undo is free. §6: "a 'try' is an attempt at a
  problem judged by its end state, not a single move".
- Interfaces §4 (the project lead, 2026-11-24 23:16): "if the player gets a problem
  wrong, we want to be able to correct them and say, this is how you were
  supposed to solve that", the guide being used "both for the initial
  explanation ... as well as explanations for the correct solutions of
  failed problems".
- Note 42 Q2 step 1: a worked example and practice with feedback; "Allow
  **any** probability of encoding at either opportunity, including zero or
  one and dependence on the first practice record". The certificate holds
  "uniformly over ... all allowed teaching outcomes", provided that
  immediately before scoring the unit is absent or fresh at S₀ and every
  corrective reveal comes after the verdict of the scored items.

## 3. The rule

Three texts each fix the same answer.

1. **The copy.** The decision derives its number by counting Math
   Academy's answers. The thing counted there is a fresh problem answered
   once (§1). A resubmission of one instance after being told it is wrong
   is a different event: the player knows which end states fail, the
   problem is already set up, and on most items the remaining search is
   small. Counting it as a question changes what the window measures, so
   the current rule is not the copy the decision claims.
2. **Correction after a wrong problem.** Interfaces §4 asks that a wrong
   problem be followed by the intended solution. On a single instance that
   stays open, the correction cannot be shown without handing over the
   answer to the very try still pending, so the game withholds it until
   the lesson has failed. A correction after each wrong try is possible
   only when the next try is a different instance.
3. **The certificate is indifferent.** Note 42 Q2 allows any teaching
   before scoring, including several practice items with corrections, so
   the change leaves both conditional errors at most 0.028. Only the
   item count moves: at most 3 practice instances plus 3 scored items (6
   whole items, which the decision already admits on its split path),
   with a failing lesson stopping at 3.

**Rule.** A lesson's practice is a sequence of fresh instances of its
practice item, each ending at the player's Done (inside an instance the
playground is unchanged: every move kept, undo free). A wrong end state
ends that instance; the guide then corrects from the player's own attempt
(note 25 C5, the existing "Show me how" walk), and a fresh instance
follows. The lesson fails at the third wrong instance, after its
correction, and waits for a later day as now. A right instance moves to
the scored items (note 42 Q2, unchanged). The number three is unchanged:
it is the same window arithmetic, now counting the thing Math Academy
counts.

## 4. What building it changed

- `interfaces/src/engine/session.ts`: lesson mode takes one submission per
  instance, as test mode does; the card counts wrong instances against
  `LESSON_WRONG_ANSWERS`.
- `game/src/ui/Card.tsx`: the `try` stage loops over fresh seeds, with the
  correction walk between them; the blame on a failed lesson reads the
  last wrong instance as now.
- `procedure/durations.py`: the practice model becomes up to three
  practice instances, each with its correction walk, in place of one
  instance with failed Dones; the planner's typical run is unchanged
  (a typical run passes the first instance).
- `docs/questions.md` Q-TRIES: the answer is replaced (same question,
  new answer), with the old one under "Answers removed"; the decision
  gets the corrected unit.

## 5. Why no outside ask

Rule 11: an ask is sent only for what one's own derivation leaves
undecided. Here the three texts in §3 agree and leave no free choice of
mechanism or number, so nothing goes out.

## 6. Two related differences, checked against the governing texts

- **No correction between scored items.** Note 42 Q2 step 1: "Make any
  further teaching or corrective reveal after the verdict." The scored
  items must be unaided for the certificate's two classes to persist, so
  the game's withholding is required, not a gap. Math Academy shows an
  explanation after every question because its practice questions are
  also its test; this game separates the two.
- **No look back at the worked example while trying.** In scored items
  this is required by the same step (unaided). In practice nothing
  governs it: note 42 allows any teaching there, Math Academy allows it
  ("If a student ever gets stuck during a lesson, then they always can and
  should go back to the preceding worked example", *The Math Academy
  Way*, "I don't know" FAQ), and practice is not paced, so grading is
  untouched. Under §3 the player already sees the guide after every
  wrong instance, which covers most of what a look back gives. Whether a
  look back is also offered inside an instance is a choice of goal (less
  frustration and closer to Math Academy, against a practice record that
  says less about what the player can do alone); it is put to the project lead
  as that choice, not decided here.
