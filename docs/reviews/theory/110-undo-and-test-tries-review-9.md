# Theory review 9 of note 110: bounding every act at a commit site, undo and the test's cap (round 5, reader A)

- **Reviewer:** thread "Review note 110 round 5 (reviewer A)", reader A of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 9: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `9c075b34`
  (round 5: defect fixes `04652a22`, patched, note 103 R2 method (a); side fixes `9c075b34`, R3)
  and its index row.
- **Checked against:**
  - every finding of reviews [7](110-undo-and-test-tries-review-7.md) (reader A, `f375cc3f`) and
    [8](110-undo-and-test-tries-review-8.md) (reader B, `5f3e97f8`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 46 R3; note 42 Q2 steps 1–2 and its certificate; note 68
    §1 item 2, §4 and §5 (the declared range and "otherwise free, as in note 42"); note 44 items 1–4
    and the finiteness paragraph;
  - `docs/research-asks.md` A4 (its quotation rule and three exits) and A5; note 105 R5 (b) and (c)
    (not adopted; read for what an option list must hold) and rule 2 of CLAUDE.md;
  - the decisions 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences) and
    2026-11-23 "Assessment is honest, not gentle (and not harsh)"; brainstorm 07 §5 for its status
    only (no decision adopts it);
  - the code: `interfaces/src/engine/session.ts` (`commit`, `undo`, `submit`, `offers`, the header);
    `game/src/core/blame.ts` (`outcomeOf`); `game/src/content/stub.ts` and `fallback.ts`;
    `procedure/durations.py` (docstring, `item_row`, `_test_max`); `procedure/owners.json` (the
    `session` and `durations` entries).
- **Method.** Reading, plus two runs (both write nothing):
  - review 7's search, [`110-undo-and-test-tries-review-7-check.ts`](110-undo-and-test-tries-review-7-check.ts),
    rerun with `FORMS=F1` on the same 133 items (every mode; no undo, U2 with u = 1, free undo);
  - [`110-undo-and-test-tries-review-9-check.ts`](110-undo-and-test-tries-review-9-check.ts) (run from
    `interfaces/` as its header says; a few seconds): (1) on the 15 hand-written items at 3d's budget 1,
    whether the session takes a second right commit in a lesson; (2) on the compiled fixture (27 + 45)
    in a test under F1, a slip as the first commit, then every continuation without undo (U3), or one
    undo and the script, with what `outcomeOf` observes for the slipped unit.

## Question

Does round 5 resolve the findings of reviews 7 and 8? Are the author's claims true: the cap is F1 in
every mode, with kept ≤ budget at commit, and that is derived; the guide takes U3; lessons and tests
take one undo option, which ties on note 42 Q2 step 1's class through the lesson? Read fresh, does
the note follow its governing texts?

## Verdict

Not accepted. Two blocking findings:

- **B1.** "F1 in lessons and tests" is derived over three assignments only. 3c excludes F2 in a test
  by excluding the two lesson forms it pairs with (F1, F2). The lesson form review 8 B1 named, which
  keeps the offers equal (the past-cap commit refused with its reason and counted at its site under
  68 §5, so the third refusal ends the item), is neither listed nor excluded. With it open, F1 in a
  test is not derived, and review 8 B4's comparison (one commit against one observation) is back.
- **B2.** 4d's test leg says "`blame.ts` reads the same failure under every option". It does not.
  `outcomeOf` reads no mark on a pass, and with an undo a slip is followed by a pass. Measured on the
  fixture: after a first-commit slip, one undo and the script pass in 2 of 2 runs and observe the
  slipped unit as a success. Without undo, 4 of 126 continuations pass. 4e then rests the test's
  later decision on this step.

There are four editorial findings, E1 to E4. By note 107 R1 they would fail the round on their own.

**What holds.**
- Every §3f bound holds under F1 on all 133 items, in every mode, with no undo and under U2 (u = 1);
  free undo loops (review 7's search, rerun). Kept never exceeds `budget`.
- At kept = budget, no lesson of a compiled item is changed by F1 (review 7's run: 0 lesson states with
  a commit offered at kept = budget). The ended guide has no Done of its own and is outside rule 6,
  as 3e now says.
- 3c's claim on the hand-written items is right: all 15 take a second right commit at kept = budget
  in a lesson (check item 1). The number stubs and the fallback take it through `accepts`, though
  `offers()` lists nothing for a typed entry. So review 8's count of 4 understated it, and review 7's
  15 is the right figure.
- The excluded split "F2 in a test, F1 in a lesson" does change the offers, and F2 in a lesson does
  end a lesson failed on a right commit, against the 2026-11-23 decision.
- 2.5 now rests on the decision alone (review 8 B5). Reading "acts offered" as one undo option for
  lessons and tests and the guide as unbound follows the clause's own words.
- The lesson leg's tie is 68 §4's argument over note 42's class, now with U1 in it. U3 meets a law
  that encodes only on a record with an undo, U2 (each u) one with more than u undos at a site, and
  U1 one with a re-commit after an undo that spent no try (U2's record). Every option has full gain
  regret, so the joint tie holds as 68 §4's did. The laws turn on undos, not on refused tries, so they
  lie inside 68 §5's range.
- The test leg's channel argument holds: note 42 Q2 step 2 declares g, s ≤ 0.10 for the interface,
  and the 0.028 certificate is uniform over that range, so no undo option changes the channel's worst
  case.
- The guide: "Show me how" is after the verdict (`Card.tsx`, stage `show`). For the worked example
  the reading is now stated, and the conditional is in "What would change it" (see E3).
- Note 103: round 4 used (b), round 5 (a). The side commit holds only the header and the index row.

## Measured

| Check | Result |
|---|---|
| Review 7's search, F1 only, 133 items | Every §3 bound holds in every mode, with no undo and with U2 (u = 1). Kept ≤ budget. Free undo loops. |
| Hand-written items at budget 1, lesson, second right commit | Accepted on 15 of 15. `offers()` lists 144 moves on the 4 rectangle stubs and 0 on the 10 number stubs and the fallback, whose entry goes through `accepts`. |
| Fixture q1, test, F1, a first-commit slip (2 such commits) | No undo (U3): 4 of 126 continuations pass. One undo, then the script: 2 of 2 pass. On those passes `outcomeOf` observes both slipped units (`add.ones`, `add.tens`) as successes. |

## Blocking findings

### B1. F1 in a test is chosen from an incomplete list of forms

**Where.** 3c: "Three assignments keep 2.1: F2 in a test, F1 in a lesson … F2 in both … F1 in both."
And: "So F2 is excluded in a lesson, and then in a test by the first point." "So **F1 holds in lessons
and tests** (A4's second exit)." The status line: "the cap's form: no commit at kept = budget in every
mode (F1)" is "derived".

**The defect.**
- 2.5 binds the acts offered and lets "what follows an act" differ. F2 in a test offers the commit at
  kept = budget. To keep the offers equal, the lesson must offer it too and do something with it.
  3c tries two lesson forms only: F1 (not offered, so the offers differ) and F2 (ends the lesson
  failed on a right act). It then concludes that F2 is excluded in a test.
- Review 8 B1 named a third lesson form that keeps the offers equal: the past-cap commit is refused
  with its reason and counted at its site under 68 §5, so the third refusal ends the item. It is
  finite, so it is not 3a's F3, which is excluded only because "the declined act can be made again
  without end". Review 8 B1's "For a pass" asked for it to be listed and evaluated. Round 5 does
  neither, and the round-5 header does not mention it.
- It may fall to the same decision. Its third refused right commit ends a lesson failed whose state
  grades pass. But 68 §5 already ends a lesson that way after three refusals with reasons, so whether
  the 2026-11-23 decision excludes it is a reading the note has to make and quote (A4: "quote what
  each constraint row that uses the term says it is").
- If it survives, F2 in a test is open, and so is 4a's comparison of F1 and F2 in a test: one commit
  of H against one more unit observation on a failed test. Review 8 B4's point then returns: that
  comparison needs an exit.
- So "F1 everywhere" is not yet derived. It is the result of a list that lacks an option a reader
  named. That is A4's "Record … for each option" (and note 105 R5 (c)'s mixed settings).

**Against.** `docs/research-asks.md` A4; review 8 B1 and B4; note 68 §5; the decisions 2026-11-24
(Consequences) and 2026-11-23; CLAUDE.md rule 1.

**For a pass.** List every lesson form that keeps the offers equal with F2 in a test, the
refuse-and-count form among them. Exclude each with a quoted source, or keep it. If one is kept,
evaluate F1 against F2 in a test and take an A4 exit for that comparison.

### B2. The test leg's observation claim is false

**Where.** 4d, Test: "On the observations, marks come from the log (2.7), so a withdrawn wrong commit
still marks its unit wrong, and `blame.ts` reads the same failure under every option. On time, U3 is
cheapest. So the test alone would select U3." 4e: "With it, the lesson leg may stop tying, and then
the test's time difference can decide."

**The defect.**
- `outcomeOf` reads the log only on a failed gate. On a pass it observes success on every unit of
  K(node), whatever the log marks (`blame.ts`, the `if (pass)` branch).
- With an undo, a slip can be withdrawn and the item passed. Without one, a slip that uses a slot
  under F1 mostly fails the item. Measured on the fixture: after a first-commit slip, one undo and the
  script pass on 2 of 2, and observe the slipped unit as a success. Without undo, 4 of 126
  continuations pass. So the options leave different observations, and the sentence's "same failure"
  holds only on runs that fail under every option.
- The channel argument before it may still carry the test leg. The verdict's errors are declared as
  g and s for the interface, and the certificate is uniform over them. But the note grounds the
  observations on the log marks, and that step is wrong. 4e carries the test's U3 into the decision
  once the lesson leg separates, so it would rest on this step.

**Against.** `game/src/core/blame.ts` (`outcomeOf`); note 42 Q2 step 2 and the certificate; A4 (each
option's value).

**For a pass.** Say how the options differ in what `blame.ts` observes: the verdict and its
observations, not the marks. Then either put that difference inside the declared channel (state why
the undo option does not move g or s outside their ranges), or evaluate it. Restate the test leg's
exit.

## Editorial findings

- **E1. 3e cites "2.5's submission row".** 2.5 no longer has a row. Brainstorm 07 §5 was dropped,
  and the lesson's retry now rests on 2.5's sentence ("A lesson's failed submission names the unmet
  requirement and play continues … Each of these follows an act"). Cite that.
- **E2. "`cap.tries_per_site` only if U1 is taken for tests".** The status line, the index row and §5
  still say "for tests". Under 2.5 lessons and tests take one option, so the field exists if U1 is
  taken for both. Say "for lessons and tests".
- **E3. The guide's reading is stated, not derived.** 4d: "It is read here as giving the example's
  encoding no dependence on the walk's own record." A4 asks for the quotation and the reason it
  decides. The class's own words give one: it allows "any probability of encoding at either
  opportunity, including zero or one and dependence on the first practice record". The only
  dependence it lists is on the practice record, which comes after the example. Give that reason, or
  call the dependence an open input (A2).
- **E4. The status line credits §4 with 2.5's result.** "§4 derives that lessons and tests take one
  undo option and the guide its own". The framing is derived in 2.5, and 4b only restates it.

## Handed on

- **Durations builder.** `procedure/durations.py` still prices `budget + 1` kept commits in a test
  (docstring and `item_row`: "theory 110 §4a open"). Round 5 settles 4a, and `cap.kept_at_commit`
  now means `budget` (rule 3). The extra commit bounds from above, so nothing is under-priced, but the
  citation is stale. If B1 reopens F2 in a test, it is right again.
- **Session owner.** `session.ts`'s header ("The mode changes only what happens after a commit
  (brainstorm 07 §5)") and `submitted`'s comment cite brainstorm 07 §5, and `owners.json`'s `session`
  entry lists it under "governs". Note 110 now cites the decision only, and governs `session.ts`, but
  the entry does not name note 110. Under F1 the session must refuse a commit at kept = budget in
  `commit` itself, since a typed entry is taken through `accepts` with nothing in `offers()` (check
  item 1).

## Earlier rounds' findings

| Finding | Status at `9c075b34` |
|---|---|
| Review 7 B1 (F2 put in every mode; lesson effect; mode-split form unlisted) | In part. F2 in a lesson is evaluated (fails a right act) and the split F2-test/F1-lesson is listed and excluded by 2.5. Other offer-equal lesson forms are not listed (B1). |
| Review 7 B2 (test and guide ties outside the class) | Resolved in form. The test is evaluated on channel, observations and time, and "Show me how" is placed after the verdict. The observation step is wrong (B2). The guide's reading is stated (E3). |
| Review 7 B3 (field names no form; durations prices F1) | Resolved in the note: rule 3 says the field means `budget`. `durations.py` now prices budget + 1 citing 4a as open (handed on). |
| Review 7 E1 (U1 called dominated) | Resolved: U1 is in the tie. |
| Review 7 E2 (4a names no exit) | Moot if F1 stands. Reopens with B1. |
| Review 7 E3 (an ended guide and rule 6) | Resolved: an ended item is outside rule 6, and the runner hands it on. |
| Review 7 E4 (68 §5's range) | Resolved: cited, and the undo laws lie outside the refused tries it constrains. |
| Review 7 E5 (round-3 header; index governs) | Resolved. The governs column's "for tests" is now stale (E2). |
| Review 8 B1 (per-mode forms; F2 ends passing lessons) | In part: see review 7 B1 above. Its named refuse-and-count form is not listed (B1). |
| Review 8 B2 (test tie outside the class) | Resolved in form; B2 here. |
| Review 8 B3 (U1's exclusion) | Resolved. |
| Review 8 B4 (4a takes no exit) | Moot while F1 is derived. Reopens with B1. |
| Review 8 B5 (2.5 rests on brainstorm 07 §5) | Resolved. 3e's "submission row" is stale (E1). |
| Review 8 E1 (round-3 header) | Resolved. |
| Review 8 E2 (side fixes that change the rule) | Resolved this round: the side commit holds only the header and the index row. |
| Review 8 E3 (3e's hand-on and the guide) | Resolved. |
| Review 8 E4 (the guide runs in two places) | Resolved in form: both walks are treated. The reading needs its reason (E3). |
| Review 8, handed on (durations prices a refused commit as an act) | Still open in `durations.py`, as above. |
