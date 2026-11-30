# Theory review 24 of note 110: bounding every act at a commit site, undo and the test's cap (round 12, reader B)

- **Reviewer:** thread "Review notes 112 r2 and 110 r12 (reviewer B)", reader B of round 12 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 24: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 23). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `29d82547` (round 12:
  defect commit `2350961c`, note 103 R2 method (a); side commits `2a8882a0` and `29d82547`; confirmed
  with `git log`), its index row, the drafts
  [`undo-lessons-tests.json`](../../ask-drafts/undo-lessons-tests.json) and
  [`undo-guide.json`](../../ask-drafts/undo-guide.json), the decision 2026-11-30 "Interim item bounds
  while note 110 is open" (`d882a4af`, body amended in `2350961c`), and the code that decision changed
  (`session.ts`, `compile_items.ts`, `gates.ts`, `main.tsx`, the game's `ItemRunner.tsx`, `stub.ts`,
  `fallback.ts`).
- **Checked against:**
  - every finding of reviews [21](110-undo-and-test-tries-review-21.md) (reader A, `a617e558`) and
    [22](110-undo-and-test-tries-review-22.md) (reader B, `00a51a55`), read in full (table at the end);
  - note 112 at `29bdcbc4` (its §3, and review 4 of it, written in this thread);
  - notes 103 (R2, R3), 105 as adopted (§3 item 2, R3, R7, R8 brief 5), 107 (R1), 113 (M19);
    `docs/research-asks.md` (A4, the A5 banner, A8 item 5) and `procedure/ask.py`;
  - notes 109 (§2, §3) and 111 ("What runs", cases 1–7) at `ffa2a809`, historical since `2fb3b43b`;
  - `docs/workflow.md` (L3, Q2, Q3, V1, V2), in force since `2fb3b43b`;
  - note 68 §§1, 4, 5; note 75 §2; note 46 §5 and R3; note 42 Q2 steps 1–2; note 44 items 1, 2, 4 and
    the finiteness paragraph; theory 69 §4; note 15 §7.9 item 4;
  - the decisions on three tries (2026-11-26), 2026-11-23 "Assessment is honest", 2026-11-24
    "Interfaces never perform a step that is a skill" and "Skill tests use declarative dragging by
    default", 2026-11-26 "The session log marks each act …", and the 2026-11-30 durations entries.
- **Method.** Reading, plus three runs.
  1. `python3 procedure/ask.py next undo-lessons-tests` reports the A2 exit the note states (R1 and R2,
     "no source defines the regret at unequal gain").
  2. Review 2 of note 112's check, rerun: 179 items, 27 with different step sets, 12 where a switch
     fits, 15 where none does.
  3. `npx vitest run src/engine/compile.test.ts` in `interfaces/`: 23 of 23 pass at `29d82547`.

## Question

Does round 12 resolve reviews 21 and 22? Is the interim (no undo, no move past the cap, Done again only
after a new move, a finite budget) a lawful interim under note 109 and note 111's "What runs", and does
the game change match it? Read fresh, does the note follow its governing texts?

## Verdict

**Pass** (amended before any fix; see the banner below). No blocking finding under `docs/workflow.md`
V1. Four follow-ups, E1 to E4 (V2: non-blocking findings go into the note as follow-ups).

> **Amended 2026-11-30, in the same thread, after `2fb3b43b`.** This review was first recorded as a fail
> on B1, against note 105 R8 brief 5 and notes 109 and 111. Decision 2026-11-30 "Theory holds
> mathematics; workflow rules live in docs/workflow.md" (`2fb3b43b`, committed before this review was
> recorded) makes those notes historical and states the rule in force, `docs/workflow.md` Q3: "When a
> decision cannot be settled and the status quo blocks the build, the organiser places an undominated
> feasible interim and records it in `decisions.md`, with its cost." The interim meets it. The undo
> decision is held at A2's exit. The status quo blocks the build, since `durations.py` refuses every
> item under it. U3 is undominated and feasible under both readings, and the entry records its cost.
> B1 is withdrawn below, and its first text stays in this file's first commit. What remains of it is a
> citation (E4).

**Review 21 B1 is resolved:** 4d records R1 and R2, the draft stops at A2's exit by `ask.py stop`, and
68 §4's two halves are both read as resting on the centring. **Review 22 B1 is resolved in the note's
text:** rule 3 leaves the undo count to the undo decision, and 4e names what runs and says it is not
derived. Its second "For a pass" route asked for exactly this, a lawful landing "or … stated as not
derived". The landing is lawful under `docs/workflow.md` Q3 (The interim, checked).

## The interim, checked

**Against the code.** The session matches the decision entry and rules 3 to 7:
- `UNDO_CAP` is 0 in every mode, and `canUndo()` gates both runners' Undo button.
- `accepted` counts accepted commits only (a lesson's refusals are not counted), and `closed` withholds
  every offer once it reaches `budget`. A commit there returns the reason and logs nothing (F1).
- `doneOffered()`: in a lesson, only after a kept commit or an undo since the last failed submission
  (a refused commit does not re-enable it); in a guide, once the walk is done; in a test, until its one
  submission. A passing submission ends the item in every mode.
- The constructor refuses a budget that is not a whole number, and `stub.ts` and `fallback.ts` declare
  budget 1.
- `compile_items.ts` publishes `cap.kept_at_commit`, `cap.done_after_act` and `cap.undo`.
- G5 checks that a done walk offers no commit and makes no undo. The runner shows the moves left (the
  handed-on item of 3c).

One mismatch, editorial: E3.

**Against note 109 and note 111.**
- **The bound is met.** U3 is feasible (finite, and it meets 3c's deadline). It is undominated under
  both readings: at L− with the player who undoes, every accepted-cap option loses the node, and gain
  comes first in either reading. It is stated as placed without a source, with a cost. That is 109 §2
  item 5's bound and 111 "What runs"' bound, and the decision also places only options that 110 §3
  separates for F1, Done after an act and the finite budget.
- **The route.** Notes 109 and 111 give no route for a draft held at A2's exit, so on them alone the
  placement would not be shown (B1 as first recorded). `docs/workflow.md` Q3, in force since `2fb3b43b`,
  is the route, and the interim meets it.

## Blocking findings

### ~~B1. The interim's route to replacing the status quo is not in the governing texts~~ (withdrawn)

Withdrawn under `docs/workflow.md` Q3 (banner above). The original text, which argued from note 105 R8
brief 5 and notes 109 and 111, is in this file's first commit (`be215edc`).

## Editorial findings (follow-ups under V2)

- **E1. Two sentences of 4d leave out the test leg's bias.**
  - "At laws where the gains are equal …, U3's regret is zero, and M's is a shortfall in bias only."
    On the 12 items where a shorter method fits, M can recover a slip that U3 keeps (4d's own test leg).
    At equal gain that is a bias term in M's favour, so U3's regret there need not be zero.
  - "Under R1 they are not reached": under R1, h is read where the gains are equal, so the test leg's
    time and observation are reached there. Neither changes the first level, since (0, b) stays below
    (one node, ·). But both bear on note 112's §5, which builds on them.
- **E2. The cost of the interim leaves out the completion laws.** 4e: "each accepted-cap option attains
  at most one node over it, at L+ or a method law". The decision entry: "at a law where encoding needs
  either an undo in the practice record or a method that only a switch reaches (note 112 §3)". Note 112
  §3 now also gives Li, a law that encodes on a kept record that does not complete a method. It reads
  no undo and no method, and on 167 items it gives M the node. Name it in both places, or say "a law
  on the kept record".
- **E3. `session.ts` still rests the interim on note 109.** The `UNDO_CAP` comment reads "a finite
  member of 110 4d's tied class runs in its place (note 109 §2 items 1, 2 and 5)". The decision entry
  (amended in `2350961c`) and 4e say the interim does not rest on note 109. Change the code's citation
  to match E4. (The durations docstring's stale "priced at budget + 1 while theory
  110 §4a leaves open" is already handed on in 4e.)
- **E4. 4e and the decision entry should cite the rule the interim rests on.** 4e says it "rests on note
  44 item 4 for U0's exclusion and on the domination argument above, not on note 109". The entry says
  "a feasible option runs in its place". Domination is the bound. The route is `docs/workflow.md` Q3,
  since a held decision whose status quo blocks the build gets an undominated feasible interim with its
  cost. Cite it in both, and in the `UNDO_CAP` comment (E3).

## Earlier rounds' findings

| Finding | Status at `29d82547` |
|---|---|
| Review 21 B1 (the regret's second level at unequal gain) | Resolved: R1 and R2 recorded; the draft stops at A2's exit (`ask.py next` confirms); 68 §4's two halves both read as resting on the centring; the pointer in 68 names both. |
| Review 21 E1 (stale C4 disposals) | Resolved in both drafts. |
| Review 21 E2 (L8's "31 items") | Resolved: "at most 31 items". |
| Review 21 E3, review 22 E4 (units of "less than one node") | Resolved: "(0, b) is below (one node, ·)", and the test leg "changes no option's gain". E1 here is about the equal-gain bias, not the units. |
| Review 21 E4 (durations quote in its row) | Resolved. |
| Review 21 E5 (lesson leg) | Resolved: 4d states M's lesson leg (167 items). |
| Review 21 E6, review 22 E3 (citation items; 68 §4 on adoption) | Resolved: side items in their own commits; Governs names 68 §4 item 1; 4e hands the strike to the adopting commit. |
| Review 22 B1 (rule 3 lands part of the undo decision) | Resolved: the count is left to the undo decision, and with no undo it is the kept commits. The interim meets `docs/workflow.md` Q3 (E4 on the citation). |
| Review 22 E1 (4a's stale sentences) | Resolved: "4d excludes U0, U1, U2 and U8"; the accepted-cap options named. |
| Review 22 E2 (`undo-guide` per-item bound) | Resolved: U8 added. |
| Reviews 21 and 22, handed on (durations docstring, `session.ts`) | `session.ts` changed with the interim (E3 on its comment); the durations docstring is still stale (handed on in 4e). |
