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
  - notes 109 (§2, §3) and 111 ("What runs", cases 1–7), both in review, at `ffa2a809`;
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

**Fail.** One blocking finding and three editorial ones.

- **B1.** 4e's "What runs" says the interim U3 "rests on note 44 item 4 for U0's exclusion and on the
  domination argument above, not on note 109". The domination argument shows that U3 is undominated
  and feasible. That is a bound on a placement. It does not license placing an option without a
  source, at a draft stopped at A2's exit, in place of an excluded status quo. The adopted texts give
  one act there: the status quo runs, excluded (note 105 R8 brief 5; `research-asks.md` A5's banner,
  A8 item 5). The texts that would license a placement are in review: note 109 §2 item 5, for a status
  quo another decision removes, and note 111 case 3, for a leaf over all readings that is a tied class.
  Neither case is shown here. Under R1 the class ties, so case 3 would apply. Under R2 the leaf is not
  derived. This changes what the game does.

**Review 21 B1 is resolved:** 4d records R1 and R2, the draft stops at A2's exit by `ask.py stop`, and
68 §4's two halves are both read as resting on the centring. **Review 22 B1 is resolved in the note's
text:** rule 3 leaves the undo count to the undo decision, and 4e names what runs and says it is not
derived. Its second "For a pass" route asked for exactly this, a lawful landing "or … stated as not
derived". B1 here is whether that landing is lawful at all.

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
- **The route is not shown.** B1.

## Blocking findings

### B1. The interim's route to replacing the status quo is not in the governing texts

**Where.** 4e, *What runs*: "The decision 2026-11-30 … puts U3 in its place in lessons and tests", "U3
is feasible. No option dominates it", "Which member of the unranked class runs is not derived", "It
rests on note 44 item 4 for U0's exclusion and on the domination argument above, not on note 109, which
researches such placements and is in review". The status line, 4d ("What runs meanwhile is 4e's
interim"), rule 7 and the paragraph after §5. The same reasons are in the decision entry: "An excluded
status quo cannot run without breaking that sourced constraint … So a feasible option runs in its
place."

**The defect.**
- **What the adopted texts say runs.** Note 105 R8 brief 5: "Meanwhile the status quo runs, dominated
  or excluded, until note 111 lands a replacement or note 109 settles one, and that note says so."
  `research-asks.md` repeats it at A5's banner and A8 item 5. Note 105 §3 item 2: among undominated
  acts, "choosing one is a convention, which the project takes only from a source". None of them gives
  an act that replaces an excluded status quo with an unsourced member.
- **The decision's "So" is a premise those texts do not hold.** Note 44 item 4 makes U0 excluded. It
  does not make U0 unable to run: the session ran it until `d882a4af`. Note 109 §2 items 2 and 4 hold
  both facts together: "Keeping an excluded S breaks a sourced constraint", and "While no setting is
  landed, S runs." The step from "excluded" to "a feasible option runs in its place" is the question
  note 109 researches.
- **Where a placement would be licensed, neither case is shown.**
  - Note 109 §2 item 5 and 111 "What runs" license an unsourced, undominated placement "When another
    decision's landing removes S from the landing places (S can no longer run)". No other decision
    removed U0. The durations decision refuses to price it, and the interim decision's only content is
    the held decision's own setting.
  - Note 111 case 3 lands one member of a tied class where "the leaf over all readings is a candidate
    X (… one member of a tied candidate class, stated as one of it)". 110 4d stops at A2's exit on two
    readings. Under R1 the accepted-cap options and U3 tie, and case 3 would land U3. Under R2 the
    constant terms are "not derived". If an accepted-cap option is ahead there, the leaf differs between
    readings and case 3 does not apply. Review 4 of note 112 (B3) finds a term in M's favour: a slip
    recovered on 12 test items.
- **So** the lawfulness of the interim's undo setting turns on the same term the note holds at A2's
  exit, and on two notes in review. The note says the interim rests on neither and on its own derivation,
  but that derivation is the bound, not the route. By CLAUDE.md rule 2, a question the texts leave open
  is research, not a placement by design.
- The other three interim settings (F1, Done after an act, a finite budget) are each the one finite
  option that 110 §3 derives, so case 2, not case 3, would land them. But 110 has not passed review, and
  they come before it by the same route. That is lighter, and the For a pass covers it.

**Live instance.** Yes. The game offers no undo in lessons and tests, enforces the budget at commit,
and re-enables Done only after an act, under this route (`session.ts` `UNDO_CAP`, `closed`,
`doneOffered`). `durations.py` prices items from those published caps.

**For a pass.** Do one of these, and make 4e, the status line, rule 7 and the decision entry agree:
- Derive the route from adopted text. For example, show that the R2 constant terms do not put any
  accepted-cap option ahead of U3, so the leaf is U3 under both readings, and state which adopted text
  lands a leaf at A2's exit. Or
- Rest the interim on note 109 §2 item 5 and note 111 by name, as an instance they cover or must
  cover. Add it to 109 §1 as a stored instance, so that their review rules on it, and say the interim
  holds only as far as they are adopted. Or
- Restore the status quo, as the adopted texts say, with the excluded row named, until 109 or 111 lands
  a replacement.

## Editorial findings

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
  to match whatever B1's fix lands. (The durations docstring's stale "priced at budget + 1 while theory
  110 §4a leaves open" is already handed on in 4e.)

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
| Review 22 B1 (rule 3 lands part of the undo decision) | Resolved in the note's text: the count is left to the undo decision, and with no undo it is the kept commits. The interim's route is B1 here. |
| Review 22 E1 (4a's stale sentences) | Resolved: "4d excludes U0, U1, U2 and U8"; the accepted-cap options named. |
| Review 22 E2 (`undo-guide` per-item bound) | Resolved: U8 added. |
| Reviews 21 and 22, handed on (durations docstring, `session.ts`) | `session.ts` changed with the interim (E3 on its comment); the durations docstring is still stale (handed on in 4e). |
