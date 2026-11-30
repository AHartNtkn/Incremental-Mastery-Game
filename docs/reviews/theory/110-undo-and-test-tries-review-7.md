# Theory review 7 of note 110: bounding every act at a commit site, undo and the test's cap (round 4, reader A)

- **Reviewer:** thread "Review note 110 round 4 (reviewer A)", reader A of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 7: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `80d74239`
  (round 4: defect fixes `71250073`, re-derived whole, note 103 R2 method (b); side fixes
  `80d74239`, R3) and its index row.
- **Checked against:**
  - every finding of reviews [5](110-undo-and-test-tries-review-5.md) (reader A, round 3) and
    [6](110-undo-and-test-tries-review-6.md) (reader B, round 3), one by one, and the earlier
    rounds' tables in them;
  - note 103 R2 and R3; note 107 R1 (a round passes only when both readers report nothing);
  - note 46 R3; note 42 Q2 steps 1–3 and its certificate; note 68 §§1, 2, 4 and 5 (its declared
    range and the end-the-item form of §1 item 2); note 44 items 1–4, the finiteness paragraph and
    Q3;
  - `docs/research-asks.md` A2, A4 (its record and three exits) and A5;
  - the decision 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences) and
    brainstorm 07 §5; the decisions 2026-11-30 "Durations drop tries per site and price a lesson's
    failed Done after each act (theory 110 round 3)" and "Every lesson and guide is bounded at each
    commit site, over all methods";
  - the code the note governs or relies on: `interfaces/src/engine/session.ts`, `compile.ts`,
    `guide.ts`; `procedure/durations.py` (`_test_max`, `item_row`, the docstring) and note 67 §4;
    `game/src/core/blame.ts`; `game/src/ui/ItemRunner.tsx` and `Card.tsx`; `game/src/content/stub.ts`
    and `fallback.ts`.
- **Method.** [`110-undo-and-test-tries-review-7-check.ts`](110-undo-and-test-tries-review-7-check.ts)
  (same directory; run from `interfaces/` as its header says; writes nothing; about 2.5 min). It is
  review 5's search, rerun on round 4's §3 under both forms of the cap: F1 (no commit at kept =
  budget) and F2 (the first commit past budget is kept, logged and ends the item, failed). 3e is
  applied as round 4 words it: in a lesson Done is offered only after a kept commit or an undo since
  the last failed Done; in a guide only once the walk is done; in a test once. It runs every mode
  under no undo (U3), U2 with u = 1 and free undo (U0), on 133 items: the compiled 27 + 45 fixture,
  117 compiled grade 4 bank problems (the same selection as review 5), the 14 stub items and a
  fallback item at budget 1 (3d). Separately, every one of the 179 compiled grade 4 items was walked
  through its script in a lesson, to see whether a finished walk's state still offers a commit there
  (it does not, on any item: rule 5 agrees with 2.5's settled part).

## Question

Does round 4 resolve the findings of reviews 5 and 6? Are the author's four claims true: 2.5 reads
the clause and runs both framings; 3a lists F2 and 3c holds kept ≤ budget + 1 at commit; 4a leaves
F1 against F2 open; §4's ties use note 42's declared class with a law per option, and each mode
takes A4's first exit? Read fresh, does the note follow its governing texts?

## Verdict

Not accepted. Three blocking findings:

- **B1.** F2 is carried to every mode by 2.5's settled part, which covers only the commits offered.
  F2 is a rule on what a commit does, and that already differs by mode. In a lesson, F2 ends every
  hand-written item failed on a right commit. In a test, its past-cap commit throws in the session
  on those items. 4a evaluates F2 only in a test.
- **B2.** §4d's test and guide ties use laws that are not in note 42 Q2 step 1's class. That class
  encodes only at the worked example and the practice item, and holds the unit fixed through the
  scored attempts. Corrective teaching comes after the verdict.
- **B3.** Rule 3 publishes one field, `cap.kept_at_commit = true`, for both forms, and 4a says
  durations "can price either form now". `durations.py` prices `budget` kept commits, which is F1's
  bound. Under F2 a test runs budget + 1 (measured), so H would not bound it.

There are five editorial findings, E1 to E5. By note 107 R1 they would fail the round on their own.

**What holds.** Every bound §3f states holds on all 133 items, in every mode, under both forms, with
undo set aside and under U2 (u = 1). Free undo loops wherever an undo can be made. Under F2 a test
keeps at most budget + 1, as 3c says. Neither form changes a lesson of a compiled item (0 lesson
runs end by F2 on the 118 compiled items). With refused commits no longer counted (3e), lesson
submissions fall to the kept commits plus undos plus one. 2.5 now reads the whole sentence (review 6
B2), and the lesson's tie is shown over the declared class with a law per option (review 5 B1, for
the lesson).

## Measured

All 133 items pass every bound. Two in full (U0 rows omitted: they loop):

| Item | Form | Mode | Undo | Max kept | Max commits | Max refused | Max undos | Max Done | Bound (note 110) |
|---|---|---|---|---|---|---|---|---|---|
| fixture q1 (budget 4, s 6, s_g 4) | F1 | lesson | none | 4 | 14 | 11 | 0 | 5 | refused ≤ 13; Done ≤ kept + undos + 1 = 5 |
| | F1 | test | none | 4 | 4 | 0 | 0 | 1 | budget |
| | F2 | test | none | **5** | 5 | 0 | 0 | 1 | budget + 1 |
| | F2 | test | U2, u = 1 | **5** | 11 | 0 | 6 | 1 | budget + 1 + s |
| | F1, F2 | guide | none | 4 | 12 | 9 | 0 | 1 | s_g; 2s_g + 1 = 9 |
| NYSTP-2024-11 (2 methods; budget 6, s 9, s_g 6) | F1 | lesson | none | 6 | 20 | 15 | 0 | 7 | refused ≤ 19; Done ≤ 7 |
| | F1 | test | none | 6 | 6 | 0 | 0 | 1 | budget |
| | F2 | test | none | **7** | 7 | 0 | 0 | 1 | budget + 1 |
| | F2 | test | U2, u = 1 | **7** | 16 | 0 | 9 | 1 | budget + 1 + s |
| every stub item and the fallback item (budget 1) | F2 | lesson | none | 2 | 4 | 3 | 0 | 2 | (B1: the second right commit ends the item, failed) |
| | F2 | test | none | — | — | — | — | — | (B1: the second commit after a kept wrong one throws) |

- **F2 in a lesson, hand-written items:** on all 15 (14 stub, 1 fallback), a right answer followed
  by another accepted commit (the same number again, or another right rectangle) ends the item,
  failed. A wrong commit at the same point is refused with its reason and the item stays open.
- **F2 in a test, hand-written items:** on all 15, a kept wrong answer followed by the past-cap
  commit throws: "a wrong commit is kept, and the item cannot grade ... on its actual inputs
  (theory/79 §2.2)". These items declare no `gradeAct`, so that act has no mark.
- **A guide ended by its refusal bound** reaches a state with no Done on all 133 items (E3).

## Blocking findings

### B1. F2 is put in every mode by a premise that covers only offers, and its lesson effect is not evaluated

**Where.** 3c: "The cap is a rule on which commits are offered (F1) or what a commit does (F2), so
by 2.5's settled part it is the same in every mode." Rule 3: "In every mode the cap is enforced at
commit ... or the first commit past it ends the item (F2)". 3d: "Under either form of 3c, no second
commit stands after it, in every mode, which closes L4." 4a compares F1 and F2 as "one more commit
per run" against "one more unit observation per failed run", on a failed test.

**The defect.**
- **2.5's settled part does not reach F2.** 2.5 settles one thing: "commits offered are the same in
  every mode", because a move is what a module offers and G2 compares those offers. F1 is such a
  rule. F2 offers the same commits in every mode and changes what an accepted commit does. What a
  commit does already differs by mode: the session header says "The mode changes only what happens
  after a commit". A lesson refuses a wrong commit, a test keeps it, and only a lesson or a guide
  ends the item at a third refusal. So "the same in every mode" does not follow for F2. Whether it
  must be the same rests on the clause 2.5 itself leaves open ("differing only in feedback after a
  move"). Ending the item after a move is what a lesson already does as feedback.
- **Under F2 in a lesson, a right commit fails the item** (measured on all 15 hand-written items).
  With 3d's budget 1, the right answer fills the cap. The session still offers the answer move
  (review 5 measured this). A second accepted commit is then past the cap, and F2 ends the lesson,
  failed. A wrong commit in its place is refused with its reason and leaves the item open. So F2
  makes a lesson fail on a right act, where note 68 ends a lesson only at the third refusal. 3d's
  "no second commit stands" is true, but it hides this. 4a does not weigh it, because it compares
  the forms only on a failed test. 3c's "changes no lesson ... under either form" is claimed only for
  compiled items, and that claim holds (0 lesson runs end by F2 on 118 compiled items).
- **Under F2 in a test, the past-cap act has no mark on those items** (measured: the session throws
  on all 15). 3a's F2 is "logged with its mark", and 4a credits F2 with the unit observation that
  mark gives. The stub and fallback items declare no `gradeAct`, so the act after a kept wrong
  commit cannot be marked (note 79 §2.2). On them F2 needs a decision on what is logged (unscored, as
  79 §2.2 does outside its bounds, or a `gradeAct` for each), and 4a's gain is zero there.
- **So the options of 4a are not all listed.** Since 2.5's settled part does not fix the form per
  mode, the forms are at least: F1 everywhere, F2 everywhere, and F2 in a test with F1 in a lesson
  and guide. Under the last, the lesson loses nothing, and the test keeps its observation. Whether
  that split is allowed is 2.5's open input, the same one 4b runs for undo. A4 asks for each option's
  value, and the note gives none for the split or for F2's lesson effect.

**Against.** 2.5 and 3c as written; note 68 §1 item 2 and §5 (how a lesson ends); note 79 §2.2;
`session.ts` (`commit`, the header); `docs/research-asks.md` A1 (the options) and A4; CLAUDE.md
rules 1 and 2.

**For a pass.** Derive per mode which forms the texts allow, from 2.5's settled part and its open
input. List the mode-split form if they allow it. Evaluate F2 in a lesson, including that it fails
a hand-written lesson on a right commit. State what F2 logs for an act the item cannot mark. Then
take 4a's exit.

### B2. The test's and the guide's ties use laws outside the declared class

**Where.** §4 opens: "The declared class for every learner quantity below is note 42 Q2 step 1's".
4d, Test: "The same class gives every option a law under which the node is never held (a law that
encodes only on a record with a change the option forbids, or with none), so the test ties too:
A4's first exit." 4d, Lesson and guide: "a law in the class that encodes only on a record holding
more than u undos at one site". 4d, one option for all modes: "each mode's is 'never held'".

**The defect.**
- **What the class is.** Note 42 Q2 step 1: "An encoding during the example or during practice and
  its feedback initializes the unit at $S_0$. Allow any probability of encoding at either
  opportunity, including zero or one and dependence on the first practice record." Then: "Make any
  further teaching or corrective reveal after the verdict. Thus immediately before scoring, the new
  unit is either absent or fresh at $S_0$, and both classes persist through the remaining unaided
  attempts in this profile."
- **The test.** In this class a scored item never changes encoding. The unit is fixed before scoring
  and "persist[s] through the remaining unaided attempts". A law under which the node's holding turns
  on the test's own answer changes is not in the class. Under the class, the undo options differ in a
  test only through the scoring channel (step 2's g and s, declared at most 0.10, with the 0.028
  certificate holding uniformly), through what the log lets `blame.ts` observe, and through time,
  where U3 is cheapest. That is an A4 evaluation still to be made. It may separate the options, by
  time if the channel's ranges do not depend on the option, or leave a priced comparison. It is not
  the tie the note records, and the note's own sentence before it ("the options differ only through
  the pass rate and the observations they leave") already says where the evaluation lies.
- **The guide.** The game runs two walks (`Card.tsx`): the worked example before the practice item,
  and "Show me how" after a failed scored item. The second is "corrective reveal after the verdict",
  outside both opportunities, so no law in the class makes encoding depend on it. For the first, the
  class names dependence on "the first practice record". It does not say that encoding at the example
  may depend on the walk's own record. The note groups the guide with the lesson and shows the
  practice-record law only.
- **The joint framing.** "Each mode's is 'never held'" inherits both gaps, so 4b's claim that both
  framings give the same result is not shown either.
- **Why it blocks.** Review 5 B1 asked for "each option's regret or bound" in the declared class, and
  for the exit that follows. The lesson's part now meets that. The test's and the guide's parts take
  A4's first exit on laws the class does not contain. The author's claim that "lesson, guide and test
  each take A4's first exit" is therefore true only for the lesson.

**Against.** Note 42 Q2 step 1 (quoted); note 46 R3 (a minimax only over a declared range);
`docs/research-asks.md` A4; note 68 §4 (its laws act on the practice record only).

**For a pass.** For the test, evaluate the options within the class (channel, observations, time),
and take the exit that follows. If the class is not the right one for a scored item, name the range
that is, with its source, as an A2 gap. For each walk, show a law in the class or state which
range is missing. Then restate 4b's joint result.

### B3. Rule 3's field says nothing of the form, and the durations tool prices only F1

**Where.** 4a: "Durations can price either form now: at most `budget` + 1 kept commits." Rule 3:
"kept commits are at most budget + 1 (`cap.kept_at_commit = true`)". 3c: "Under either form, kept
commits are at most `budget` + 1."

**The defect.**
- `procedure/durations.py` reads `cap.kept_at_commit` as F1. Its docstring: "a scored item: every
  commit kept, right or wrong, at most `budget` (the session refuses a commit past it:
  cap.kept_at_commit)". `_test_max` searches "`budget` kept commits in all". Note 67 §4 says the same.
- Under F2 the longest test runs budget + 1 kept commits: measured 5 against 4 on the fixture and 7
  against 6 on NYSTP-2024-11, without undo. A test's H is then priced one commit short. Note 44 Q3's
  certificate needs "each summand bounds its corresponding execution", and this summand would not.
- One field with the value `true` is published for two forms with different bounds. The consumer
  cannot tell which bound to price. So "durations can price either form now" is false as the tool
  stands, and rule 3 publishes a field whose meaning 4a leaves open.

**Against.** Note 44 Q3 and the finiteness paragraph ("declare ... any bounds on those actions");
`durations.py` and note 67 §4 as they stand; CLAUDE.md rule 12 (a value the procedure determines
is published by the one function that implements its rule).

**For a pass.** Publish the bound or the form (for example the kept maximum, budget or budget + 1),
or hold the field until 4a is settled. Correct 4a's sentence about durations, or hand the change to
the durations builder with the field it must read.

## Editorial findings

- **E1. U1 is called "dominated" in a lesson and guide, against 4d's own class.** 4d: "U1 against
  U2 ... can end the item one sourced try short. U2 never does that. So U1 is dominated". Over the
  declared class, a law can encode only on a record that U1 alone produces, such as a right commit
  undone and the item ended at its second refusal. Under that law U2 never holds the node. So U2 does
  not dominate U1 in the class, by the same argument 4d uses for U2 against U3. U1's exclusion
  stands on 2.4 instead: the adopted rule ends the item at the third refusal, and U1 ends it earlier.
  Say so.
- **E2. 4a names no exit.** It says "A4 does not separate F1 and F2" and calls the missing worth "a
  model quantity of the game's memory update, not of learners ... the next item of this note's
  research". A4 has three exits. "Unseparated" sends the note to A5, which names the unknown and its
  cut, here one commit's upper cost. A model quantity that the game's code fixes is one A4 asks
  Claude to derive. Say which of these 4a takes. As a model quantity it is not covered by the
  learner-quantity rule (note 46 R3).
- **E3. 3e says an ended item hands on its verdict, and rule 6 gives an ended guide no Done.** 3e:
  "An item the session has ended (a third refusal, or the cap under F2) is no longer a submission.
  The session hands its failed verdict on, and the runner shows it." Its next sentence and rule 6:
  "in a guide, [Done is offered] only once the walk is done". A guide ended at its third refusal has
  not finished its walk. So it gets no Done, and `ItemRunner` never calls `onDone` (measured: a
  state with no act on all 133 items, in guide mode, under both forms). Review 6 handed this on as a
  runner defect. 3e now states the hand-on as part of the rule, and rule 6 contradicts it. Say which
  rule applies to an ended guide.
- **E4. The class "as 68 §4 used" has since been narrowed.** 68 §5 declared a sourced range, items
  (i)–(iii), for how the practice item's encoding depends on its tries, "otherwise free, as in note
  42". The class in force for the lesson is that one. The undo laws 4d uses lie in it, because the
  range constrains only tries after a refusal. Cite 68 §5's range, and say why the laws stay inside
  it.
- **E5. Stale text from earlier rounds.**
  - The round-3 header still says "the lesson's evidence is restated as an extension". Round 3 did
    not use O'Hara and Payne, and round 4 drops them entirely (review 5 E4, first part).
  - The index row's governs column still reads "items.json cap.kept_at_commit, cap.undo,
    cap.tries_per_site". The status line now names `cap.done_after_act`, the submissions, and
    `cap.tries_per_site` "only if U1 is taken for tests". The row needs the same change (review 5
    E2).

## Earlier rounds' findings

| Finding | Status at `80d74239` |
|---|---|
| Review 5 B1 (tie over an undeclared class; regret picks U2; no test exit) | In part. The class is named (note 42 Q2 step 1), and the lesson's tie is shown with a law for each option. The test's and guide's ties use laws outside that class (B2). The test now names an exit, but the wrong one. |
| Review 5 E1 (what U3 removes in a test; Kruger's count) | Resolved. 4d lists right-answer changes and corrections needing a freed slot, with 109 of the 117 items. Kruger et al. is used for a direction only. |
| Review 5 E2 (rule 6's field; governs line) | In part. Rule 6 and the status line name `cap.done_after_act`, and `cap.tries_per_site` is conditional. The index row is unchanged (E5). |
| Review 5 E3 (the guide's Done; a refused commit as an act) | In part. L7 is added, a refused commit does not count (3e), and lesson Done falls to kept + undos + 1 (measured). The ended guide now conflicts with 3e (E3). |
| Review 5 E4 (header, status, 3e/3f order) | In part. The status line includes the guide, and 3e/3f are in order. The round-3 header is not fixed (E5). |
| Review 6 B1 (3c ignored note 68's end-item form; marks lost) | In part. F2 is listed, the cap is enforced at commit, kept ≤ budget + 1 holds (measured), and 4a weighs H against `blame.ts`'s observation and leaves the form open. F2's extension to every mode and its lesson effect are not derived (B1), and the field and durations price only F1 (B3). |
| Review 6 B2 (the decision's "differing only in feedback" clause) | Resolved. 2.5 reads it, gives both readings of 07 §5's Submission row, and makes undo per mode an open input. §4 runs both framings. The joint tie inherits B2. |
| Review 6 E1 (is a refused commit an act) | Resolved (3e). |
| Review 6 E2 (where each submission ends the item; the guide's Done in §1) | Resolved: L7, 3e, rule 6. See E3 for the ended guide. |
| Review 6 E3 (the lesson tie argued from too little) | Resolved for the lesson (4d), as review 5 B1. |
| Review 6 E4 (O'Hara and Payne cited with a claim) | Resolved: dropped. The header still refers to them (E5). |
| Review 6 E5 (Kruger's count; "longest route") | Resolved: the count claim is gone, and 4d says what needs a freed slot. |
| Review 6 E6 (order and labels) | Resolved. |
| Review 6 E7 (round 1's rule live elsewhere) | Resolved: §5 cites `2bd350ba`. I found no live "every commit is a try" in note 67, `durations.py` or the decisions (the 2026-11-30 decision that read `cap.tries_per_site` is superseded). The index row is E5. |
| Reviews 2–6, handed on (the undo button; the ended guide in `ItemRunner`) | The undo button is still open for whichever §4 option is taken. The ended guide is now inside the note (E3). |

## Checked (holds)

- **Note 103.** Round 3 used method (a), so round 4's (b) keeps R2's alternation. The defect and side
  fixes are separate commits (R3). The side commit's items are the ones the reviewers classed as
  editorial.
- **2.5.** The quotes are exact. The two readings of 07 §5's Submission row are both stated, and
  neither is assumed. A2's exit for an open input is used correctly, since no ask is built on it.
- **Rule 5 against 2.5's settled part.** In a lesson, a finished walk's state offers no commit on any
  of the 179 compiled grade 4 items. So "a done guided walk offers no commit" offers in a guide what
  a lesson offers at that state.
- **3c, 3d, 3f.** Measured on 133 items, under both forms. Kept ≤ budget (F1) or budget + 1 (F2).
  Refusals ≤ 2s + 1 in a lesson and 2s_g + 1 in a guide. Submissions ≤ kept + undos + 1. No cycle
  without free undo. No open item reaches a state with no act, apart from the ended guide (E3).
- **4a's observation claim.** Under F2 the compiled fixture's commit past the cap is marked and
  observed, as review 6 measured. No compiled test run throws under F2, because compiled items
  grade acts on their actual inputs.
- **U4.** Unchanged from round 3, and still excluded by note 44's text (reviews 5 and 6).
- **Rule 9.** The remaining learner quantities (4e) are Claude's research, not an ask.

## Handed on

- **Durations builder.** B3: as the tool stands, `cap.kept_at_commit` prices F1. If 110 lands F2 for
  tests, `_test_max` needs budget + 1 kept commits and a field to read it from.
- **Session owner.** Under F2, a test on the stub and fallback items would throw at the past-cap
  commit unless the items grade acts or the act is logged unscored (B1).
