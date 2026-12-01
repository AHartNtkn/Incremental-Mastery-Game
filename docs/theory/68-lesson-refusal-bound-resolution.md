# 68. A bound on refused commits in a lesson item

> **2026-12-01:** no move is refused any more (decision "Items are
> playgrounds, not replays of one stored method"), so this note's count of
> refusals at a commit site has nothing to count. A lesson now ends at its
> third wrong answer, a number derived from Math Academy's published
> question window, not from §5 here (decision "A lesson ends at its third
> wrong answer, from Math Academy's question window"). Note 44's H no
> longer needs it.


**Status:** resolution (Claude, 2026-11-26). §3 settles the form; §5
settles the value from a sourced range (note 46 R3): **at most three tries
at each commit site; the third refusal at a site ends the item**. The
corrective walk follows. Governs: interfaces/src/engine/session.ts; items.json cap.refused_in_lesson; procedure/durations.py. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** In a lesson the session refuses a wrong commit with its
reason and lets the player try again ([brainstorm 07](../brainstorm/07-composing-skill-interfaces.md)
§5, ~~adopted by note 25~~: no decision or text of note 25 adopts §5, and the decision 2026-11-24 that adopts note 25 points to brainstorm 07 §9; the lesson's refusal rests on the decision 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences), as [note 110](110-undo-and-test-tries-resolution.md) 2.5 reads it); a guided walk refuses any move it did not direct
(`session.ts`, `guide.ts`). Nothing bounds how many commits one item
refuses. [Note 44](archive/44-standard-durations-resolution.md) item 4 needs every
execution of a task finite: "Unrestricted pauses, retries within an item
... cannot support a hard wall-clock guarantee. ... One must declare what
time the model covers, including any bounds on those actions." So
`procedure/durations.py` refuses every grade 4 item
([note 67](67-dag-and-durations-stages-resolution.md) §1 item 4). What
bound N on refused commits does a lesson item enforce?

## 1. What the governing texts settle

1. **A bound must exist and be declared** (note 44 items 3–4, its
   finiteness paragraph). Its value is part of the task specification:
   "the stopping rule is part of the task specification".
2. **Reaching the bound must end the item.** The session cannot commit a
   step for the player ([`CLAUDE.md`](../../CLAUDE.md) rule 8, decision
   2026-11-24), so the only bounded continuation after N refusals is to end
   the item. Its record is then a failed practice item.
3. **The bound counts per item, over every session that refuses**: the
   practice item (lesson mode) and the guided walk (guide mode). A test
   keeps every commit; its length is bounded by its cap only if the cap is
   enforced at commit time and undo does not reopen it, which
   `session.ts` does not do today either (§4 item 3).
4. **The lesson's certificate does not depend on N.**
   [Note 42](archive/42-pass-rules-resolution.md) Q2 step 1 holds for "any
   probability of encoding at either opportunity", the practice item
   included, and puts "any further teaching or corrective reveal after the
   verdict". So no choice of N changes the 2.8% error bounds.
5. **The correction a wrong commit triggers is the step-by-step guide**
   (Anthony's words, [`gameplay-in-anthonys-words.md`](../vision/gameplay-in-anthonys-words.md):
   "this is how you were supposed to solve that ... step by step"), which
   is itself a session that refuses undirected moves (item 3).

## 2. Evaluation of the options under what the texts model

Options: no bound (status quo); N = 1 (the first refusal ends the item and
opens the corrective walk); N = k ≥ 2 per item; k per commit site.

- **No bound** gives U = H = ∞ in note 44: no finite award, no day
  certificate. It is excluded by item 1.
- Under note 44 alone, each extra allowed refusal adds a commit's
  upper cost to U and H, raising the pay spread U/L and the packing loss
  1 − 1/ρ. Under note 42 alone, N changes nothing (item 4). So in the
  models the texts define, the smallest N is weakly best, and N = 1 is the
  smallest that still shows the reason for the refusal.
- That ranking rests on an input no text supplies: **the learning value
  of a retry after a refusal with its reason**, against its time. Note 42
  allows any encoding probability precisely so as not to assume one; note
  46's objective (expected recall over the nodes held) would credit a
  retry only through such a value. Brainstorm 07 adopted retries for
  their teaching effect, which no note prices. With no source for that
  input, choosing N = 1 would be picking a number by the cost side alone,
  which the coordinator's brief and CLAUDE.md rule 2 rule out.

## 3. The form that is settled now

- The session takes a declared per-item bound N on refused commits
  (practice and guided walk), ends the item when the N-th refusal is
  made, and logs the end. The compiler publishes N as
  `cap.refused_in_lesson`; until N is declared it publishes `null` and
  `durations.py` refuses, as now.
- N is one value per item protocol, not per subject or family, unless a
  later result makes it depend on the item's commits (option 4).

## 4. Open

1. **The value of N** (and whether per item or per commit site). The ask
   construction was run with `procedure/ask.py` (draft
   `docs/ask-drafts/lesson-refusal-cap.json`, A1–A4). Every input has a
   source. The effect of refusals on encoding enters, by note 46 R3, as a
   minimax over note 42 Q2 step 1's encoding class. A4 exits at
   *infinite or tie*. With no bound, U and H are infinite. Every finite N
   meets a law in that class that encodes only after more than N
   refusals, so the node is never held. ~~Maximin and minimax regret then tie
   every finite N, and the time cost that separates them is never reached.~~
   (Struck on the adoption of [note 110](110-undo-and-test-tries-resolution.md)
   4d, "Note 68 §4": both halves rest on centring the never-held option's
   bias on one gain, which note 75 §2 rejects. The maximin half fails under
   75 §2; the regret half holds under 110's reading R1 and is not derived
   under R2. 68 §5's range later separated N at equal gain, so the
   decision on three tries rests on neither half.)
   So no ask is sent: the objective does not rank N under the declared
   class.

   **What is missing** is a narrower declared range for one learner
   quantity: how the probability that the practice item encodes the new
   unit depends on the number of refusals the item allows. At least two
   things must be declared. First, that the probability does not fall as
   the bound grows. Second, a refusal count past which further refusals
   add no encoding, or a bound on what they add. Each needs a stated
   source (note 46 R3: a sourced convention or a minimax over a declared
   range; never fitted to learners). With such a range, A4 can weigh the
   encoding gained against the time added (note 44's U and H). It would
   then either separate the options or leave a priced comparison for an
   ask. A source would be published research on corrective feedback with
   retries (answer-until-correct). That is research Claude can do. It is
   not a question for the outside researchers, because asks carry no
   learner content (CLAUDE.md rule 9).
2. **The guided walk's own bound**: the same question for misdirected
   moves during the correction.
3. **Tests**: enforcing the move cap at commit time and closing the undo
   loop, so a scored item is finite too (a session change this note's
   owner makes once the form above is reviewed).

## 5. The declared range, sourced (note 46 R3), and A4 rerun

§4 item 1 asked for a range on how the practice item's encoding depends on
the tries it allows. The published studies of multiple-try feedback give
it. In each study a "try" is one response to one question, so the unit is
a **commit site** (one trace step), not the whole item.

| Source | Setting | Finding used |
|---|---|---|
| Attali, Y. (2015). Effects of multiple-try feedback and question type during mathematics problem solving on performance in similar problems. *Computers & Education* 86, 260–267. doi:10.1016/j.compedu.2015.08.011 | 804 adults, mathematics problems. Conditions: no feedback, the correct answer shown after one try (KCR), multiple tries then the answer, and multiple tries with a hint after the first error | Gains on similar problems: none ≈ KCR < multiple tries < multiple tries with hints. **A further try after feedback adds learning over one try with the answer shown.** |
| Schwerter, J., Wortha, F., & Gerjets, P. (2022). E-learning with multiple-try-feedback: Can hints foster students' achievement during the semester? *Educational Technology Research and Development*. doi:10.1007/s11423-022-10105-z | 87 students over 12 weekly sessions. **Up to three attempts per exercise**, a hint after the first error, the correct response after the third miss | Hints between tries: +3.7 points correct in practice (SE 1.5), 14.3% fewer mistakes per try, +4.6 points on a test one week later (SE 2.3). The three-try design with the answer shown after the third miss is the one studied. |
| Kortemeyer, G. (2014). An empirical study of the effect of granting multiple tries for online homework. arXiv:1407.2276 | Physics homework with numerical answers, more than 500 students per semester, caps of 10, 12, 20 and 99 tries, "incorrect" as the only feedback | The chance of success on each try is constant across tries ("the students did not learn or in any other way profit from previous attempts"). The share solved was highest under the lowest cap: 98.0% at 10 tries, 91.8% at 99. Unlimited tries lowered the success rate of each attempt. |

**Declared range.** The chance that the practice item encodes the new unit
behaves as follows:
- (i) It rises with a second try after a refusal with its reason (Attali:
  more learning than the answer after one try).
- (ii) It may rise with a third (the three-try design of Schwerter et al.;
  their data do not separate tries 2 and 3).
- (iii) It gains nothing from a fourth or later try at the same site. No
  study shows a gain there. Kortemeyer's per-try success is memoryless,
  and more allowed tries lowered it.

Every law in the range is otherwise free, as in note 42.

**Applying the range.** The status quo (unbounded) is excluded, as in §2.
For a bound of t tries per site (t − 1 refusals allowed; the t-th refusal
ends the item):
- **t ≤ 2.** Some law in the range encodes the unit only at a third try.
  Under it a t ≤ 2 item ends one try short and fails the lesson. Note 42
  then reschedules it, and the cost is at least a whole lesson attempt,
  which is more than one commit, plus the node-days it is not held. Its
  regret is at least that.
- **t = 3.** It attains every encoding the range allows (iii). In laws
  where the third try adds nothing, its regret against t = 2 is the
  upper cost of one commit at that site (note 44 box).
- **t ≥ 4.** It adds nothing in any law of the range (iii). Against t = 3
  it costs at least one commit per site, so its regret is at least that.

Under gain, every bound that eventually encodes ties, so the comparison is
in bias. Bias is node-days held, less the time spent on attempts. The
minimax regret is attained only at **t = 3**. One commit is less than a
lesson attempt, since an attempt holds at least the worked example and
the scored items. So t = 3 beats t ≤ 2. It beats t ≥ 4 by one commit at
least. **The derivation separates the options.** A4's second exit applies:
decide, and record the derivation here. No ask is sent.

**The rule.**
- A lesson or guided session ends the item at the third refusal at any
  one commit site (`Item.refusedPerSite = 2`, two refusals allowed per
  site). The corrective walk follows.
- ~~An item with s commit sites on its longest route refuses at most
  2s + 1 commits.~~ An item with s distinct commit sites over all its
  methods refuses at most 2s + 1 commits. (Amended 2026-11-30: a lesson
  can refuse at a site of one method while it keeps commits of another,
  so the longest route undercounts; session review 1 measured 168
  refusals open under a cap of 167. Decision 2026-11-30 "Every lesson
  and guide is bounded at each commit site, over all methods".) The compiler publishes this as `cap.refused_in_lesson`,
  with `refused_per_site`.

**What this rests on, and what would change it.**
- The range's upper end (iii) rests on one study with "incorrect" as the
  only feedback, plus the absence of any study showing a gain after three
  tries. A source showing encoding from a fourth try with reasons would
  move t up.
- The guided walk takes the same bound. A misdirected move there is a try
  at a site whose direction is shown, and (iii) applies with more force.
  This extends the range beyond what the sources studied, and it is
  stated as such.
- Scored tests (§4 item 3) are not changed here.
