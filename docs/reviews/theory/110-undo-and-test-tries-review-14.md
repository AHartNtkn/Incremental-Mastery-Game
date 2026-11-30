# Theory review 14 of note 110: bounding every act at a commit site, undo and the test's cap (round 7, reader B)

- **Reviewer:** thread "Review note 110 round 7 (reviewer B)", reader B of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 14: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 13). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `ae1953c4` (round
  7: defect fixes `9affab7e`, patched, note 103 R2 method (a); side fixes `baac2af7`, R3; the
  session's citations `ae1953c4`), its index row.
- **Checked against:**
  - every finding of reviews [11](110-undo-and-test-tries-review-11.md) (reader A, `da73642`) and
    [12](110-undo-and-test-tries-review-12.md) (reader B, `73c3bae`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 46 R3; note 42 Q2 step 1 and Q3; note 68 §1 item 3, §4,
    §5; note 15 §7.16 rule 5 and §7.9 item 4; **theory 69 §§1–5**; note 105 as adopted (R5 (c), A4's
    exits); `docs/research-asks.md` A2 and A4; review 4 B2 (round 2's 3b);
  - the decisions 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences),
    2026-11-26 "The session log marks each act on its actual inputs after a wrong commit in a test"
    and 2026-11-30 "The session cites the 2026-11-24 decision for what differs by mode";
  - the code: `interfaces/src/engine/compile.ts` (`enabled`, `apply`, `grade`, `site`),
    `interfaces/src/engine/session.ts` (`commit`, `undo`, `submit`, the header),
    `game/src/core/review.ts` (header), `game/src/core/blame.ts`, `procedure/owners.json`
    (`session`).
- **Method.** Reading, plus
  [`110-undo-and-test-tries-review-14-check.ts`](110-undo-and-test-tries-review-14-check.ts) (run
  from the repository root as its header says; about eight minutes; writes nothing), on all 179
  compiled grade 4 items: (A) L8 over every transition of review 12 check 1's exhaustive test
  search; (B) (α)'s first half laid over the session's offers, test, exhaustive; (C) whether (α)
  removes any offer in a lesson (exhaustive) or on the scripted walk.

## Question

Does round 7 resolve every finding of reviews 11 and 12? Does L8 hold on all items? Is rule 9 (α)
derived and not chosen, and does it change any lesson or guide behaviour? Read fresh, does the note
follow its governing texts?

## Verdict

**Fail.** Two blocking findings.

- **B1.** Rule 9 and L8 are stated on the trace-bound offers that theory 69 already ruled out, and
  69 §4, which governs the same object (`compile.ts`: what a compiled item offers and what a wrong
  act does, in every mode), is not read. 69 §4 item 3 already gives (α)'s second half. Item 1 forbids
  an offer that depends on the traces, which is what "a step with a kept commit" is, unless it is
  restated on the display. And 4a's pending measurement is the offers under 69 §4, not "under (α)".
- **B2.** (β) is excluded by a test, "on a route that then passes", that (α) also fails on 6 of 179
  items as the note words it. The exclusion holds only under a reading of rule 5's routes that the
  note does not state.

Three editorial findings, E1 to E3. By note 107 R1 they would fail the round on their own.

**What holds.**
- **L8, measured exhaustively.** Over 4,425,573 test transitions (any number of wrong commits):
  after 2,107,191 right commits the step is still offered after **0**; after 2,318,382 wrong commits
  it is still offered after **all**, and a new step opens after **0** (a right commit opens one
  after 1,240,369, on 97 items). L8 is exactly as the note states it, on all items.
- **Rule 9 changes no lesson or guide behaviour.** (α) removes an offer at **0 of 31,558** lesson
  states (every right commit, exhaustive) and **0 of 881** scripted-walk states. A lesson keeps only
  right commits, and a right commit already closes its step. It does change tests (E1).
- **The joint setting.** 3c quotes 68 §1 item 3 whole, and 4a evaluates the six (form, undo) pairs
  against note 42 Q2 step 1's "corrective reveal after the verdict" (reviews 11 B1, 12 B1). The
  reading (a display before the verdict that depends on a commit's correctness, with an act that can
  follow it, makes the attempt aided) follows the clause's "remaining *unaided* attempts". F2's offer
  at the cap and a failing-only F1 reason are reveals (review 12 check 1: 31,327 of 31,327).
- **The time side** is now a commit against a Done (review 12 B2), and 4d states what `review.ts`
  lacks: no channel g and s, and a maintenance policy, not a pass-or-fail decision. Both are true of
  `review.ts`'s header and code (review 11 B2).
- **The forms as a partition**, with (vii) and the two kept leaves closed (reviews 11 E1, 12 E1).
- **(α) against (β) as a split.** Given B1's restatement, the requirement "whether a step stays
  offered, and whether the steps after it open, must not depend on whether the commit was right"
  does follow from the reading of Q2 step 1, and the dependents' half is forced: they must open
  after a right commit, so they open after any.

## Measured

| Check | Result |
|---|---|
| A. L8, test, exhaustive | Right commits 2,107,191: step still offered after 0; a step opens after 1,240,369 (97 items). Wrong commits 2,318,382: step still offered after 2,318,382; a step opens after 0. |
| B. (α)'s first half, test, exhaustive (lower bound on offers) | 1,533,585 states. At kept = budget 14,133; **9,089 still offer a commit**, 0 of them passing; 0 states over budget. **6 of 179** items reach a passing state with a kept wrong commit. |
| C. (α) in a lesson and on the scripted walk | Removes an offer at 0 of 31,558 lesson states and 0 of 881 walk states. |

## Blocking findings

### B1. Rule 9 and L8 are not reconciled with theory 69 §4, which governs the same offers

**Where.** 4a: "(α) a step with a kept commit takes no further commit, right or wrong, and the steps
after a wrong commit open on its value"; "Opening the steps after a wrong commit on its value needs
each step's result computed from its actual inputs. The decision 2026-11-26 … records that this is
not yet compiled ('theory 69 §4 not yet compiled')"; "F2's offer at kept = budget reveals only if,
under (α), a commit there is offered on failing states alone, and that cannot be measured until 69
§4 compiles". Rule 9. The status line's Governs: "compile.ts (a test's offers after a wrong commit,
rule 9)".

**The defect.**
- **69 governs the object.** Theory 69 is a resolution (index row: "offers from the display, wrong
  acts set their product (compiler pending inputs)"), governing "interfaces/src/engine/compile.ts
  (what a compiled item offers and what a wrong act does)". Its §4 applies "for every compiled item,
  in every session mode". Note 110 cites it only through the decision's "not yet compiled", and
  quotes none of it. A4's quotation rule and CLAUDE.md "How to settle" step 2 (conflicting texts are
  settled where the conflict lives) ask for that text first.
- **(α)'s second half is 69 §4 item 3.** "A wrong act sets the product it expresses … In a test it
  stays: later acts may bind it". 69 §2 item 4 already found that today's wrong commit "leaves
  nothing visible, so a later step cannot bind it", which is L8's dependents' half. So that half is
  not a new consequence of Q2 step 1; it is 69's settled rule, and the note should say so.
- **(α)'s first half is stated on the traces.** 69 §4 item 1: "Offers are computed from the
  display … No offer depends on the traces or on which method is alive." "A step with a kept commit"
  names a trace step, and "takes no further commit" withholds that step's offers, an offer computed
  from the traces. Under 69 §4 an act is a binding of visible carriers with a response, and a wrong
  act can bind operands no trace step has, so "the step" of such a commit is undefined and rule 9
  says nothing about it. What can carry (α) under 69 is the display: a product carrier that holds a
  kept product takes no further act. Whether a filled carrier takes a drop is the template's pick
  and drop law, which 69 §5 assigns to the translate stage ("The template's pick and drop law as
  data … Owner: the translate stage of each subject") and §7.18 rule 6 publishes before candidates.
  Rule 9 neither says this nor says where the law is set, and its Governs line puts it in
  `compile.ts` alone.
- **The measurement 4a waits on is the wrong one.** Under 69 §4 item 1, offers at a state are every
  legal binding of the visible carriers, so a commit may be offered at kept = budget on passing
  states as well. Whether F2's offer at the cap reveals is then a question about 69's offers, not
  about step closure. Meanwhile what can be measured now is not reported: with (α)'s first half
  alone, 9,089 of 14,133 test states at kept = budget still offer a commit, all failing (check B).
  Opening a wrong commit's dependents only adds offers, so under (α) the branch "where (α) leaves no
  commit offered at kept = budget, the two forms are the same" does not occur on these items.
  CLAUDE.md rule 2: "measure the inputs, derive what can be derived".

**Against.** Theory 69 §§2, 4 (items 1, 3, 5), 5; note 15 §7.18 rule 6; `docs/research-asks.md` A2,
A4; CLAUDE.md rule 2 and "How to settle" step 2.

**For a pass.** Quote 69 §4 items 1 and 3 and read L8 and rule 9 against them. State (α) on the
display (a carrier holding a kept product), say which stage sets it (the pick and drop law, 69 §5),
and cover a wrong act at an untraced binding. Restate 4a's pending input as the test's offers under
69 §4, report check B's lower bound, and drop the branch it rules out.

### B2. The test that excludes (β) also fails (α), as worded

**Where.** 4a: "(β) takes a second commit at a step whose first commit was right. On a route that
then passes, that is 'a graded commit with no trace step' (note 15 §7.16 rule 5) … So (β) is
excluded, and (α) is the test's offer rule (rule 9)." "What would change it": "on rule 5 excluding
(β)".

**The defect.**
- Rule 5: "the interface's admitted routes, replayed, must be the trace's steps …: each commit
  matched to one step, with the step's result as its value. A trace step with no commit, or a graded
  commit with no trace step, fails the gate."
- Read as the note words it ("a route that then passes"), a passing run with a kept wrong commit
  holds a graded commit that is matched to no step with its result. Under (α) such runs exist: on
  **6 of 179** items a test reaches a passing state with a kept wrong commit (check B; since a
  wrong commit is never in `done`, it lies off the method the grade finds complete). So the stated test excludes (α) as
  well, and the choice of (α) over (β) is not shown by it.
- The exclusion does hold under another reading: rule 5's routes are the gates' routes of
  production-correct acts (69 §4 item 5: "The route search expands the production-correct acts on
  every legal binding"). A wrong commit is on no such route, while (β)'s second right commit is, and
  matches no step. Review 4 B2 made the same distinction for round 2's 3b ("Conformance matches a
  call step to one commit on the scripted routes the gates check. It does not say what a player's
  run may hold at a site"). The note needs to state this reading and its source, because rule 9's
  derivation rests on it.

**Against.** Note 15 §7.16 rule 5; theory 69 §4 item 5; review 4 B2; CLAUDE.md rule 1.

**For a pass.** State which routes rule 5 governs, from its source, and show that (β) fails it and
(α) does not under that reading.

## Editorial

- **E1. 3b is stale, and rule 9's change to tests is not stated.** 3b still says "Whether a test may
  re-commit at a site is part of the open test question in §4", and keeps "a slip, then the right
  commit at the same step, passes within the budget" as a correction the session allows. Rule 9's
  first half is round 2's 3b test clause, which review 4 B2 found removed that correction. Rule 9
  now gives a different reason (the reveal), so it may stand, but 3b should point to rule 9 and say
  which of review 4 B2's points the new reason answers, and the note should say that under rule 9
  with U3 the in-place correction (7 of 179 passing today, review 10 check 3) is gone.
- **E2. (β) states only the step's half.** (β) says nothing about the steps after a commit; as
  written it leaves L8's dependents' half open. Say that both options share the dependents' half
  (it is forced, see "What holds").
- **E3. The session's one-submission comment now cites a note in review.** `ae1953c4` replaces
  brainstorm 07 §5 with "theory/110 3e" for "a test has exactly one submission". 3e states "A test
  keeps its one submission" without a source, and 110 is not adopted, so the comment moves from one
  unadopted text to another. Cite the source 3e rests on, or say in 3e where the one submission
  comes from (session owner, handed on).

## Handed on

- **Session owner:** E3. Rule 9, when adopted, lands through 69 §4's compilation and the pick and
  drop law (B1), not as a step filter in `session.ts`.
- **Durations builder:** none new. `durations.py`'s budget + 1 still matches "kept ≤ budget + 1".

## Earlier rounds' findings

| Finding | Status at `ae1953c4` |
|---|---|
| Review 11 B1 (forms compared without undo; 68 §1 item 3 cut) | Resolved: quoted whole, six pairs, the reveal read from Q2 step 1. The reveal's fix (rule 9) has B1 and B2 here. |
| Review 11 B2 (`review.ts` computes Q3's value) | Resolved: 4d states what it lacks, and both lacks are true of the code. |
| Review 11 E1 (the forms are adopted, one cell implicit) | Resolved: partition stated, (vii) added. |
| Review 11 E2 ("none passes" from at most one wrong commit) | Resolved: cites 0 of 31,558, exhaustive. |
| Review 11 E3 (Governs omits stub and fallback) | Resolved in the status line and the index row. |
| Review 11 E4 (citation fixes in the defect commit) | Resolved for this round: side fixes are in `baac2af7`. |
| Review 11, handed on (session's governs and header) | Done in `ae1953c4`; one citation has E3. |
| Review 12 B1 (verdict equal only without undo) | Resolved, as review 11 B1. |
| Review 12 B2 (Q3's unit; the time side) | Resolved: Q3 quoted whole, a whole item under one law against another, a commit against a Done. |
| Review 12 E1 (partition, two kept leaves) | Resolved. |
| Review 12 E2 (cite an exhaustive measurement) | Resolved. |
| Review 12 E3 (session's governs entry) | Resolved in `ae1953c4` (E3 here on one comment). |
