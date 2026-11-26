# 68. A bound on refused commits in a lesson item

**Status:** research (Claude, 2026-11-26); in progress. Settles the
*form* (§3); the *value* stays open (§4). Governs: interfaces/src/engine/session.ts; items.json cap.refused_in_lesson; procedure/durations.py. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** In a lesson the session refuses a wrong commit with its
reason and lets the player try again ([brainstorm 07](../brainstorm/07-composing-skill-interfaces.md)
§5, adopted by note 25); a guided walk refuses any move it did not direct
(`session.ts`, `guide.ts`). Nothing bounds how many commits one item
refuses. [Note 44](44-standard-durations-resolution.md) item 4 needs every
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
   [Note 42](42-pass-rules-resolution.md) Q2 step 1 holds for "any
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

1. **The value of N** (and whether per item or per commit site): needs the
   learning value of a retry with reason, priced against its time under
   note 46's objective. This is a research ask by
   [`docs/research-asks.md`](../research-asks.md). Its construction was
   started with `procedure/ask.py` and stopped at A1 by a defect in
   `ask.py set` (reported to its builder, the pipeline thread); the A2
   input "value of a retry" has no source in the repository, which by the
   construction's A2 exit stops the ask until an input is sourced or the
   question is reposed without it.
2. **The guided walk's own bound**: the same question for misdirected
   moves during the correction.
3. **Tests**: enforcing the move cap at commit time and closing the undo
   loop, so a scored item is finite too (a session change this note's
   owner makes once the form above is reviewed).
