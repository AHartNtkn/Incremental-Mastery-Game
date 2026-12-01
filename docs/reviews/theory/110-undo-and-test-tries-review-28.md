# Theory review 28 of note 110: bounding every act at a commit site, undo and the test's cap (round 14, reader B)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer B)", reader B of round 14 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 28: reader A of a round takes the odd
  number and reader B the even one.
- **Not read:** reader A's review of this round (review 27). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `a2594e2a` (round 14,
  note 103 R2 method (a); the latest commit touching the note, confirmed with `git log`), its index
  row, and the two related commits the round rests on: `979f891b` (the note 109 §1 line reverted) and
  `20cab288` (the decision 2026-12-01 "Interim item bounds withdrawn: the status quo runs (note 105
  R8)", and the eight files returned to their text before `d882a4af`).
- **Checked against:**
  - every finding of reviews [25](110-undo-and-test-tries-review-25.md) (reader A) and
    [26](110-undo-and-test-tries-review-26.md) (reader B), read in full (table at the end);
  - the draft [`undo-lessons-tests`](../../ask-drafts/undo-lessons-tests.json) (A1's components and
    options; A2's exit) and `docs/research-asks.md` A1; note 105 R5 (a) and R8 brief 5 as adopted;
  - the decisions of 2026-12-01 "Process notes: open coordination questions go to the outside
    researchers", "Durations price a scored item at its budget (interim F1)" and, after the reviewed
    commit, "Durations price budget + 1 again: the interim F1 is withdrawn" (`2034d1fa`);
  - [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `8aa98735` (my review 8 of
    it); notes 44 item 4, 68 §1 item 3; `docs/research-candidates.md` entries 5 and 11;
    `UNDERSTANDING.md`; CLAUDE.md rules 1, 2 and 13, "How to settle an open question" and "Never leave
    two live versions".
  - The code as `20cab288` left it: `session.ts` (`undo`, `submit`: "the cap counts these; undo is
    free", the cap read at submit), `compile.test.ts` (the undo-past-a-wrong-commit test is back),
    `stub.ts` and `fallback.ts` (`budget: Infinity`), and `durations.py` lines 204–217 (it refuses an
    item without `cap.done_after_act`, `cap.undo` per mode and `cap.kept_at_commit`, none of which the
    compiler now publishes).
- **Method.** Reading, plus three runs: `python3 procedure/ask.py next undo-lessons-tests` reports the
  A2 exit the note states, and `next undo-guide` A4's "the derivation decides";
  `python3 procedure/verify.py` reports 0 errors at `8aa98735`. The vitest suites were not rerun: the
  round changes no code, and `20cab288` restores code that ran before `d882a4af`.

## Question

Does round 14 resolve reviews 25 and 26? With the interim withdrawn and the status quo running, is
what 4e and §5 say runs, now and once the note passes, what the governing texts give?

## Verdict

**Fail.** One blocking finding (B1) and two editorial (E1, E2).

**What holds.**
- **Reviews 25 B1 and 26 B1 are resolved.** 4e now says what note 105 R8 brief 5 and A1 say: the
  excluded status quo runs at a stopped draft. The interim is withdrawn by a decision that supersedes
  its entry with a banner, the code is back to its earlier text, and the claims that the interim is an
  instance of notes 109 and 111 are gone. No request is cited as a source.
- **S1 of both reviews is resolved:** `979f891b` reverts the line in note 109 §1 in a commit of its own.
- **The status quo is stated correctly** as U0 of 4c (undo unbounded, the budget counting kept commits)
  with the session's other status quos, and its cost (durations refuses every compiled item) is the
  one `durations.py` gives. 4d's paragraph on the decisions that assume undo reads the code as it now
  runs.

## Blocking finding

### B1. What runs in lessons and tests once the note passes is not determined: rule 3's count is a component of the stopped draft

**Where.** 4e, *What runs*: "the status quo runs, excluded, in every mode, until note 111 lands a
replacement, note 109 settles one, or this note passes and lands what it derives"; *Where the
question goes*: "§3's settings land with this note". §5 rule 3 ("The budget counts accepted commits,
kept or later undone … Whether the undos are counted too is part of the undo decision in lessons and
tests (4d) … In every mode, when that count reaches the budget no commit is offered") read with rule 7
("In lessons and tests undo is not settled (4d, 4e); the status quo, free undo, runs there
meanwhile"). The decision of `20cab288`, whose cost lasts "until note 110 passes and its second exits
land §3's settings and the guide's U3, or until a sourced resolution lands a setting for lessons and
tests".

**The defect.**
- **The count belongs to the stopped draft.** The draft `undo-lessons-tests` lists "what the budget
  counts" as one of its A1 components, with the values "kept commits (an undo gives the cap back)",
  "accepted commits, kept or later undone" and "accepted commits and undos", none excluded at A1. Its
  options U0 to U9′ are settings of that component together with "undo offered" (note 105 R5 (a):
  "Each option is one setting of every component"). The draft stops at A2's exit, so it lands neither
  component. 3c says the same of the third value ("the choice is a component of the undo decision").
- **Until round 14 this did not arise.** Round 13's 4e: "With no undo, the budget's count is the kept
  commits, so rule 3's open choice of count does not arise". Round 14 deletes that bullet, because
  undo is now free in lessons and tests, and keeps "§3's settings land with this note".
- **Either reading of "land" fails.**
  - *If rule 3's count lands with the note* in lessons and tests, while "undo offered" stays at the
    status quo (unbounded), the session runs U5 or U5′. Rule 3 leaves which one to the undo decision,
    so the adopted rules do not determine `session.ts`. And either one is a member of 4d's tied class
    ("U3 and every option whose budget counts accepted commits tie"), placed by landing one component
    of a stopped draft rather than by the draft. That is the step review 24 B1 and reviews 25 and 26
    B1 found in the interim: a member of the class put in place of the excluded status quo with no
    landing.
  - *If it does not land* there, U0 keeps running in lessons and tests after the note passes. F1 at
    kept = budget then bounds nothing, since an undo lowers kept and the commit is offered again (L1;
    4c: "an undo gives the cap back. Infinite"). `durations.py` still finds no `cap.undo` for those
    modes and refuses their items. Then "until … this note passes and lands what it derives" names an
    end the note's passing does not bring in lessons and tests, and the decision's "That lasts until
    note 110 passes and its second exits land §3's settings" is wrong for them. Only the guide's runs
    (U3, rule 7) become finite.
- **So** 4e, §5 and the decision entry do not say what the session runs in lessons and tests once the
  note is adopted, and the two readings their text allows give an undetermined session or an end date
  that is not one.

**Live instance.** None in what runs today: the note is not adopted. It decides what the adopting
commit does to `session.ts` in lessons and tests, and whether `durations.py` can price those modes
after it.

**For a pass.** Make 4e, rules 3 and 7, the status line and the decision entry agree on one of these:
- Scope rule 3's count in lessons and tests to the landing of `undo-lessons-tests`: until that draft
  lands, they run U0 (free undo, kept count) whatever else this note lands; F1 there does not bound a
  run; `durations.py` keeps refusing lesson and test items; the guide alone is bounded by the note's
  passing. Correct the decision entry's "That lasts until" for lessons and tests. Or
- Derive, from text in force, that the count lands apart from the undo component (for example that
  the kept-count value is excluded by a source at A1, as 4d's deadline argument would do), and then
  say which of U5 and U5′ runs and from what source. Without that source this is the placement the
  interim was withdrawn for.

## Editorial findings

- **E1. The status line and "The row each fails" disagree on the status quo's parts, and one row is
  misattributed.** The status line lists four parts ("free undo (U0), the budget checked at
  submission, Done always offered, stubs with no budget") and says "Each fails note 44 item 4". The
  row bullet gives three rows; Done offered with no act in between (L6, the loop 3e closes) has none.
  And "With undo free, a budget checked at submission does not end a run, so neither is finite" ties
  the submission check's failure to undo: with no undo it still fails in a test, where a wrong commit
  is kept and its step stays offered while the cap is read only at submit (L2, L3; 68 §1 item 3:
  bounded "only if the cap is enforced at commit time"). "Neither" also has no clear pair. Give each of
  the four parts its loop and its row.
- **E2. 4e item 2's per-state claim is stated for every per-state range, and its reason does not
  follow for all of them.** "A range that held at each state of 4d would settle the comparison under
  either reading of item 1 … The reason: with each accepted-cap option's gain at most U3's at every
  state, L− stays in such a range". L− stays in a range of the form note 112 §5 supposes ("does not
  raise" the chance), because that form admits a law that lowers it; it does not stay because each
  option's gain is at most U3's. A per-state range of no effect is also per-state, and under it every
  gain is equal and (112 §5) the test leg and the lesson leg's bias decide. 112's own "What would
  change it" carries the condition ("If that range keeps a law where the permission lowers
  encoding"). Write it the same way here, and in "What would change it" if it is meant there. (Review
  8 of note 112 raises the same wording in its status line and index row.)

## Earlier rounds' findings

| Finding | Status at `a2594e2a` |
|---|---|
| Review 26 B1, review 25 B1 (the interim rests on a ruling the texts rule out; two live versions) | Resolved: the interim is withdrawn by a superseding decision, the status quo runs as note 105 R8 brief 5 says, and the code follows (`20cab288`). What then lands when the note passes is B1 here. |
| Review 26 S1, review 25 S1 (the line added to note 109 §1) | Resolved: reverted in `979f891b`, its own commit. |
| Review 26 E1, review 25 E1 (the durations bullet stale) | Resolved at the reviewed commit: it names `be4ad38b` and its withdrawn premise. Since then `2034d1fa` (decision 2026-12-01 "Durations price budget + 1 again: the interim F1 is withdrawn") has done what the bullet hands on, so the bullet is stale again; not counted against this round. |
| Review 26 E2 (`research-candidates.md` entry 5's reason) | Handed on by the round, and done by the entry's author in `69da09f5`. |
| Review 25 E2 (item 2's reason; note 112 §5's contrary claim) | Reason given, and 112 now agrees; its scope is E2 here. |
| Review 25 E3 ("the leaf over all readings") | Resolved: "Under R1 the leaf is a tied class with S out; over both readings it is not derived". |

## Handed on

- **`research-candidates.md` entry 5's author:** its *Where* still quotes the decision 2026-11-30
  "Interim item bounds while note 110 is open" as what runs ("no undo in lessons and tests is 'U3 …
  placed without a source'"). That entry is superseded; the status quo, U0, runs.
- **Note 110's author:** 4e's durations bullet ("its builder restates the decision's footing") is done
  by `2034d1fa`; say so in the next round.

## Live instances

B1 has none today; it governs what the adopting commit does to `session.ts` and whether durations
can price lessons and tests afterwards. E1 and E2 are text in the note.
