# Theory review 4 of note 110: bounding every act at a commit site, undo and the test's cap (round 2, reader B)

- **Reviewer:** thread "Review note 110 round 2 (reviewer B)", reader B of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 4: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `3c4dfca0`
  (round 2, re-derived whole by note 103 R2 method (b)) and its index row.
- **Checked against:**
  - [note 68](../../theory/68-lesson-refusal-bound-resolution.md) §§1–5 and the decisions
    2026-11-26 "A lesson item allows three tries at each commit site" and 2026-11-30 "Every lesson
    and guide is bounded at each commit site, over all methods";
  - note 44 items 1–4 and its finiteness paragraph; note 46 R3; note 67 §4 (as amended) and the
    decisions 2026-11-30 "Durations price each mode as the engine runs it, and refuse unbounded
    items (durations review 2)" and "Durations read the tries per site that theory 110 publishes";
    `docs/reviews/tools/durations-review-2.md`; `procedure/durations.py`;
  - note 103 R2 and R3;
  - brainstorm 07 §5 and §8, the decisions 2026-11-24 "Interfaces never perform a step that is a
    skill" (its "Consequences") and "Every problem carries an annotated solution"; brainstorm 08's
    G2; note 25; note 79 §2.2 and the decision 2026-11-26 "The session log marks each act on its
    actual inputs after a wrong commit in a test";
  - note 15 §7.16 rule 8;
  - the session as it runs at `3c4dfca0`: `interfaces/src/engine/session.ts`, `guide.ts`,
    `compile.ts` (`enabled`, `apply`, `grade`, `budget`, `site`), `game/src/ui/ItemRunner.tsx`,
    `game/src/content/stub.ts`, `fallback.ts`;
  - CLAUDE.md rules 1, 2, 9 and 11 and "Never leave two live versions"; `docs/research-asks.md`
    A1–A6; `procedure/ask.py` (`docs/ask-drafts/` holds no draft for this note);
  - the three cited studies, at their publisher records (below);
  - every finding of reviews 1 and 2 of note 110.
- **Method.** [`110-undo-and-test-tries-review-4-check.ts`](110-undo-and-test-tries-review-4-check.ts)
  (same directory; run as its header says; writes nothing) does three things. It applies §3's rules
  (3a–3d, undo set aside) as a filter on the running session's offers and explores every run
  exhaustively on a compiled two-method item (the 27 + 45 fixture of `compile.test.ts`) and on the
  game's stub and fallback items, in lesson, test and guide mode. It presses a lesson's Done on an
  unfinished item 1,000 times. It runs a test with a slip and a correction at one site, as the
  session allows today.

## Question

Is round 2 of note 110 a derivation from the governing texts, run through the construction where
a decision is needed? Do §3's bounds hold for every item the session runs, and is undo the only
loop left open? Are round 1's findings resolved?

## Verdict

Not accepted. Four blocking findings:

- **B1.** §4c's non-separation rests on 2.5, which carries the same-moves rule over to undo by a
  quote that is not in its source. The binding text and brainstorm 07 §5's own table leave it open
  whether undo is in the rule. Without 2.5, the note's own §4b separates the lesson.
- **B2.** 3b's test clause is not derived. Its stated basis ("the commit is kept", "a test gives
  no retry") is not in brainstorm 07 §5. It is not needed for finiteness, it removes a correction
  the session allows today, and it contradicts §4b's valuing of test answer changes.
- **B3.** Undo is not the only loop left. A lesson's Done can be pressed without end: 1,000 presses
  were measured, each logged, and the item stays open. §3e's "undo, and only undo" is false.
- **B4.** U4 cannot be separated by the planned procedure question. U4's runs are U0's, which 4a
  excludes by 2.1. §4b's own reading of O'Hara and Payne makes free undo cost learning in a lesson.
  The note does not quote note 44's text on what the model may leave out, as A4 requires.

Verified (holds): §3's bounds hold, with undo set aside, on every run of the items probed (check
item 1):

| Item | Mode | Max reached | §3e bound |
|---|---|---|---|
| compiled q1 (s = 6, budget 4) | lesson | 4 standing, 11 refused | s = 6; 2s + 1 = 13 |
| compiled q1 | test | 4 commits | min(s, budget) = 4 |
| compiled q1 (s_g = 4) | guide | 4 accepted, 9 refused | 4; 2s_g + 1 = 9 |
| stub add-lesson, add-gate; fallback (budget 1) | lesson, test, guide | 1 standing or committed, 3 refused | 1; 3 |

The bounds are attained in the test and guide. No run passed 40 commits. Building 3b from
`item.site` does close round 1's hand-written-item loop (reader A B1, reader B B3), and 3c with 3d
closes the test's cap (L3) on every item probed.

## Blocking findings

### B1. 2.5 is quoted from a text that does not say it, and §4c's non-separation rests on it

**Where.** §2 item 5: "Lessons and tests offer the same moves. ... and 'never differ in which
moves are offered' (brainstorm 07 §5, adopted by note 25)." §4a: "Each must be the same in a lesson
and a test (2.5)." §4c: "Because of 2.5, a lesson and a test take one option between them. U3 is
best in a lesson and loses in a test ... So A4 leaves U2 against U3 unseparated."

**The defect.**
- The quoted words "never differ in which moves are offered" are not in brainstorm 07 §5, or
  anywhere in brainstorm 07 or note 25. §5's table has a row "Moves offered | same | same".
- The binding text is the decision 2026-11-24 "Interfaces never perform a step that is a skill".
  Its Consequences say "lessons and tests offer the same moves and compute the same things,
  differing only in feedback after a move". Brainstorm 08's G2 tests the same thing: "lesson and
  test offer identical moves and reach identical states".
- Whether undo is a "move" in that sense is the question. The texts point both ways, and the note
  quotes none of them:
  - In the session, undo is no move of any catalog. It is logged as `unit: "glue"`,
    `step: "undo"` (`session.ts` `undo`), like submit.
  - Brainstorm 07 §5's own table makes another glue act differ by mode. Submission is "names the
    unmet requirement; retry" in a lesson and "pass or fail; one submission" in a test.
  - So "the same moves" does not plainly cover the acts around the moves.
- `docs/research-asks.md` A4 asks for exactly this: "Where a comparison turns on what a term is (an
  act ...), quote what each constraint row that uses the term says it is, and derive from that
  text first. ... Writing 'nothing says whether' needs that quotation and the reason it does not
  decide."
- **It decides the outcome.** Suppose undo may differ by mode, as submission does. Then §4b's own
  lesson evaluation separates the lesson. It finds "U3 ≥ U2 on learning, and U3 < U2 on U and H",
  so U3 weakly dominates U2 there. A4's second exit applies to the lesson: decide, no research.
  Only the test would remain open. This is option (b) of round 1, reader B B1 ("no undo in a
  lesson or a guided walk, and undo in a test bounded"). Round 2 excludes it only through 2.5.

**Against.** CLAUDE.md rules 1 and 2; `docs/research-asks.md` A4; the decision 2026-11-24 quoted
above.

**For a pass.** Quote the decision's text and brainstorm 07 §5's submission row. Derive from them
whether undo is bound by "the same moves". If it is not, rerun §4 per mode. If the texts do not
settle it, say so with the quotes, as A4 requires, and treat it as its own pending input (A2
exit). Do not assume either reading.

### B2. 3b's test clause is not derived, removes a correction the session allows, and contradicts §4b

**Where.** §3b: "In a test, a kept wrong commit now stands at its site, so the step is not offered
again (closes L2). That is what 'the commit is kept' (brainstorm 07 §5) says. A further commit at
the site would be a second response to the same step, which is a retry. A test gives no retry."
§3a: it "needs no choice". "What would change it": "3b rests on 2.3 ... and on brainstorm 07 §5's
'the commit is kept'." §4b: "Under 3b, U3 removes answer changes from tests."

**The defect.**
- **The quotes are not in the source.** "The commit is kept" is not in brainstorm 07 (§5 says a
  wrong move in a test is "accepted, consequences follow"). §5 has no rule that "a test gives no
  retry". Its only "retry" is in the Submission row, for the lesson's submission, against the
  test's "one submission". 2.3 (note 15 §7.16 rule 8) is a conformance rule. Conformance matches a
  call step to one commit on the scripted routes the gates check. It does not say what a player's
  run may hold at a site.
- **It is not needed for finiteness.** Without 3b, L2's repeated commits at one site are kept
  commits, and 3c stops them at `budget`. So 3b-in-tests is a choice, not a consequence of 2.1.
- **It removes a correction that runs today.** `compile.ts` `grade` passes when some method has
  every step done, and `wrong` is not graded. Measured (check item 3, two-method item, budget 4):
  a slip at `add.tens`, then the right `add.tens`, `add.ones` and `add.whole` gives kept 4 and a
  pass, with no undo. Under 3b the second `add.tens` is not offered, and that run fails.
- **It contradicts §4b.** If a second response at a step is a retry a test forbids, then an undo
  followed by a new commit at that site is one too, and U2's test answer changes are forbidden by
  the same reason. §4b counts those changes as the test's gain, and that gain is the only thing
  keeping U3 from deciding.
- §4b's test argument also rests on 3b ("Under 3b, U3 removes answer changes from tests"). So
  whether a test may re-commit at a site is an input to §4. It is not a settled premise.

**Against.** CLAUDE.md rules 1 and 2 (no invented reading); note 46 R3; the session's own `grade`.

**For a pass.** Derive re-commit at a site in a test from texts that say it, quoted. Note 79 §2.2
and "consequences follow" bear on it: with 69 §4 compiled, the wrong product feeds later steps.
A second product for the same step would leave unclear which one they read. That may be the
derivation, but it has to be made. If it is not derivable, list it as an option beside the undo
options and evaluate it with them. Either way, make §4b consistent with it.

### B3. A lesson's Done is an unbounded act, so undo is not "the one named open loop"

**Where.** §1 (L1–L5); §3e: "What 3a to 3e leave open is undo, and only undo." §4d: "§3 ... removes
L2 to L5, and leaves L1 as the one named open loop." The question: "What else must the session
bound, so that every run in every mode is finite".

**The defect.**
- In a lesson, `Session.submit` does not end the item when the verdict fails
  (`if (this.mode === "test") this.submitted = v`), and it logs a submit entry each time.
- `ItemRunner.tsx`'s Done button is enabled in a lesson at every point. Its handler shows "Not
  quite yet. Have another look." and returns.
- This is brainstorm 07 §5's lesson submission, "names the unmet requirement; retry", with no bound.
- **Measured** (check item 2): 1,000 presses of Done on an unfinished stub item, and on the compiled
  item, in a lesson. That gave 1,000 failed verdicts and 1,000 submit entries logged, and the item
  stayed open. This is ordinary use: a player presses Done before finishing, and again.
- It is the kind of act §3a sets out to remove: "A declined act is itself an act the player can make
  again (L5)". Note 44 item 1 counts "the success, failure and continuation branches of the stopping
  rule" in the protocol's executions. The finiteness paragraph names "retries within an item".
- `durations.py` prices no lesson submission, so the lesson's U and H already leave these presses
  out without any declaration. That bears on B4 as well.

**Against.** Note 44 item 1 and its finiteness paragraph; the note's own 2.1 and 3a; durations
review 2's standard ("price each mode as the engine runs it").

**For a pass.** Add the lesson's submission to §1's inventory. Bound it by 3a's form, or evaluate
the options for it under 2.1, as §4 does for undo. Correct §3e and §4d.

### B4. U4 is not separated by the planned procedure question, and contradicts 2.1 as the note uses it

**Where.** §4a U4: "undo is free, and the time of an undo ... is declared outside the time note 44's
U and H cover." §4b: "U4 costs nothing in learning in either mode." §4c: "U4 against both is
separated by one procedure question ... so it goes to the researchers through `procedure/ask.py`."

**The defect.**
- **U4 has U0's runs.** 4a excludes U0 by 2.1 ("Every charged run is finite"). U4 leaves undo free
  and unbounded, so its runs are U0's runs: L1 stays. Only the priced time changes.
  - If 2.1 is about runs, U4 is excluded with U0.
  - If 2.1 is about the time U and H price, then U0 is not excluded by 2.1 alone either. A
    declaration would admit it too.
  - The note uses 2.1 one way for U0 and the other for U4.
- **U4's learning cost contradicts §4b.** §4b reads O'Hara and Payne as showing that a cost on undo
  gives "more planning and shorter solution lengths", so "cheap undo does not add learning", and
  U3 ≥ U2 on learning in a lesson. U4 is the cheapest undo of all. By the same reading,
  U4 ≤ U2 ≤ U3 on learning in a lesson, not "nothing".
  - So a "yes" to the procedure question would not separate U4 from U3. It would leave the same
    unpriced trade between the lesson's learning and the test's answer changes that §4c says
    separates nothing.
  - Every answer then lands in a no-decision row for U4 against U3. A6's exit applies: "do not
    send the ask".
- **A4 is not done for the question.** The text the question turns on is note 44's finiteness
  paragraph: "Unrestricted pauses, retries within an item, or unbounded reading times cannot support
  a hard wall-clock guarantee. ... One must declare what time the model covers, including any bounds
  on those actions." Item 2 says the same: "Include other timed interface actions only through
  declared features."
  - That text already says a declaration may leave time out. Its consequence is that the hard
    wall-clock guarantee does not cover that time.
  - So the open part is whether that loss is acceptable for the day certificate (note 49).
    "May U and H leave out ..." is not the open part.
  - A4 requires the quotation and the reason it does not decide before an ask is written. The
    note gives neither.
- **The ask would be built from an open note.** A2's exit: "No ask is built on an input that is
  still open, or on a note still being written." No A1–A4 draft exists in `docs/ask-drafts/`, as
  68 §4 had one.

**Against.** `docs/research-asks.md` A2, A4 and A6; the note's own 2.1 and §4b; note 44 item 2 and
its finiteness paragraph.

**For a pass.**
- Settle what 2.1 bounds (runs, or priced time) from note 44's text, and apply it the same way to
  U0 and U4.
- Evaluate U4's learning cost by the same reading §4b applies to U2.
- Run A1–A4 for U4 in `procedure/ask.py` and quote note 44. If a question still separates
  something, say what each answer selects.

## Editorial

- **E1. Note 44 is still cited as "item 4" for its finiteness paragraph.** 2.1 quotes "One must
  declare what time the model covers ..." as "note 44 item 4", and U4 says "Note 44's last sentence
  of item 4". Both are the paragraph after item 4's formulas. This is round 1, reader B E2, not
  resolved. Note 68 cites it as "note 44 items 3–4, its finiteness paragraph".
- **E2. 3c's justification holds only without undo.** "A commit past the cap could only fail at
  submit" and "a mark on an act past the cap, which the item cannot score" are false while any undo
  exists (U0 today, U2, U4). An over-cap commit followed by an undo leaves a run under the cap that
  is submitted and scored, with that act's mark in its log (2.7). The claim that holds is that
  every verdict stays reachable without the act. Say what the lost marks are under each undo
  option. This is round 1's E2 (both readers), in part.
- **E3. §4b says "No text gives the withdrawal of a right commit a use".** Round 1, reader B B1
  named one: a right commit narrows `alive` (`compile.ts` `apply`). For example, committing
  `add.tens` on the 27 + 45 item ends the columns method. Under U3 a lesson player cannot switch
  methods after a right commit. Say whether that is a use and what it is worth, or why not.
- **E4. 2.6 is listed as settled, and no undo-bounding option keeps it.** Brainstorm 07 §8:
  "Stepping backward is free." U2 bounds it per directed step. U3 reads it as showing the earlier
  goals "without withdrawing a commit", but the session's backward step is undo (`guide.back`).
  Say whether §8's clause binds: the 2026-11-24 decision adopts §8's details on marking, not
  plainly this clause. Then reconcile it with the options, or state the departure.
- **E5. Round 1's rule is still live elsewhere, against "Never leave two live versions".** Round 2
  drops round 1's rule and finds U1 dominated. Three places still state round 1's U1 as "theory 110":
  - the decision 2026-11-30 "Durations read the tries per site that theory 110 publishes";
  - note 67 §4's paragraph on `cap.tries_per_site`;
  - `durations.py`'s docstring and line 170 ("every commit is a try at its site, undo gives none
    back").

  That decision says "If 110 changes in review, this entry and the code follow it". Round 2 neither
  bannered them nor named them. The code is dormant, because no compiled item publishes
  `cap.tries_per_site`. Handed on below.
- **E6. U1 is called "Dominated by U2" on 68 §5's range,** which covers lessons only. 2.5 makes the
  option one for both modes. Say what U1 against U2 is in a test (no feedback), and at which u.
- **E7. Round 2 is one commit.** Note 103 R3 asks an author to commit defect fixes and side or
  citation fixes separately in each round, so M14 can count defect-fix children. E1 and E3 of
  round 1 are side fixes, folded into the method-(b) commit.

## Residual (not findings)

- **O'Hara and Payne (1999)**, IJHCS 50(1), 41–59, doi:10.1006/ijhc.1998.0234: the publisher's
  abstract confirms the citation. Experiment 1 is the slide-jump puzzle with an implementation cost
  on the undo operator only. High cost gave more planning and shorter solutions.
- **O'Hara and Payne (1998)**, Cognitive Psychology 35(1), 34–70, doi:10.1006/cogp.1997.0676: the
  record is right. No abstract was reachable, so the Experiment 3 claim (practice under high cost
  improves later low-cost performance) is not verified here.
- **Kruger, Wirtz and Miller (2005)**, JPSP 88(5), 725–735: the abstract says most answer changes go
  from wrong to right. The "about twice as often" ratio is not in the abstract and is not verified
  here. The setting is multiple-choice exams on paper, which is the test case, as the note uses it.

## Earlier rounds' findings

| Finding | Status at `3c4dfca0` |
|---|---|
| Review 1 (A) B1: tests and hand-written items unbounded | Resolved: 3b from `item.site`, 3c, 3d. Measured (check item 1). |
| Review 1 (A) B2: a withdrawn commit counted as a try | Resolved: U1 withdrawn, options listed. The new evaluation has B1 and B4. |
| Review 1 (A) B3: test values not derived | Resolved: no test value is published. |
| Review 1 (A) E1: guide site past the script | Resolved (3e, rule 5). |
| Review 1 (A) E2: cap claim stated for verdicts only | In part (E2). |
| Review 1 (A) E3: status line omits `cap.tries_per_site` | Resolved. |
| Review 1 (A) E4: "the third try" | Moot (rule dropped). |
| Review 2 (B) B1: "whatever happened to the earlier response" | Resolved: claim removed. The option it named, (b), is excluded only by 2.5 (B1 here). |
| Review 2 (B) B2: declined acts unbounded | Resolved for the two declines, by 3a. Another unbounded act remains (B3). |
| Review 2 (B) B3: accepted fourth commit on hand-written items | Resolved (3b, 3d). Measured. |
| Review 2 (B) E1: "removes no outcome" | In part (E2). |
| Review 2 (B) E2: note 44 cited as item 4 | Not resolved (E1). |
| Review 2 (B) E3: status line and reader | Resolved. |
| Review 2 (B) handed on: undo button disabled only when nothing is kept | Still open, for whichever §4 option is taken. |

## Handed on

- `durations`: the decision 2026-11-30 "Durations read the tries per site that theory 110
  publishes", note 67 §4's `cap.tries_per_site` paragraph and `procedure/durations.py` (docstring,
  line 170) state round 1's rule. Note 110 round 2 drops that rule. By that decision's own clause,
  the entry and code follow 110 (E5).
- `session` (with note 110): the lesson's Done (`ItemRunner.tsx`, `Session.submit` in lesson mode)
  needs whatever bound B3 settles. The undo button handed on in review 2 is still open.
