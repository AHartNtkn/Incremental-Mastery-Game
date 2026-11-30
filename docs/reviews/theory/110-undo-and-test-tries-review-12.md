# Theory review 12 of note 110: bounding every act at a commit site, undo and the test's cap (round 6, reader B)

- **Reviewer:** thread "Review note 110 round 6 (reviewer B)", reader B of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 12: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 11). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `14150960`
  (round 6: defect fixes `128eeee5`, re-derived, note 103 R2 method (b); side fixes `14150960`, R3),
  its index row, its measurement [m1](../../theory/110-measurements/m1-test-cap-forms.ts), and the
  side commit's edit of note 68.
- **Checked against:**
  - every finding of reviews [9](110-undo-and-test-tries-review-9.md) (reader A, `c0272bc`) and
    [10](110-undo-and-test-tries-review-10.md) (reader B, `dfa9de8`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 46 R3; note 42 Q2 steps 1–2, its certificate and Q3; note
    68 §1 items 2–3, §4, §5 and its end-item form; note 44 items 1–4 and its finiteness paragraph;
    note 15 §7.9 item 4 and §7.16 rules 5 and 11;
  - `docs/research-asks.md` A2 (its exit), A4 (its record, quotation rule and three exits) and the
    note-111 banner; note 105 §3 items 2–3 and R5 (options are settings of what lands); CLAUDE.md
    rule 2;
  - the decisions 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences) and
    2026-11-23 "Assessment is honest, not gentle (and not harsh)";
  - the code: `interfaces/src/engine/session.ts` (`commit`, `undo`, `submit`, `kept`, the header),
    `game/src/core/blame.ts` (`outcomeOf`), `procedure/durations.py` (docstring, `item_row`,
    `_test_max`), and `procedure/owners.json` (the `session` and `durations` entries).
- **Method.** Reading, plus three runs, all writing nothing:
  - review 9's check, rerun (the hand-written items; the fixture under F1);
  - m1, read against its claims;
  - [`110-undo-and-test-tries-review-12-check.ts`](110-undo-and-test-tries-review-12-check.ts) (run
    from the repository root as its header says; about two minutes). (1) Every compiled grade 4 item
    in a test, every commit offered, right or wrong, with any number of wrong commits (depth-first,
    the session's own `undo` as the backtrack): the states at kept = budget, whether any passes with
    a commit offered. (2) One slip at the first scripted step, then the script up to kept = budget:
    at each failing state that still offers a commit (where F1 and F2 differ), whether undoing back
    past the slip and following the script passes within `budget`.

## Question

Does round 6 resolve every finding of reviews 9 and 10? Is 3c's list of six forms complete and
derived? Does 4a, left open, take a proper exit under note 105 and A4: a measurement, an ask under
CLAUDE.md rule 2, or a named A2 input? Is the test's undo leg re-evaluated on what `blame.ts`
observes? Are rule 8 and the count of hand-written items right? Read fresh, does the note follow its
governing texts?

## Verdict

Not accepted. Two blocking findings.

- **B1.** 4a's "the verdict is the same on every run measured" holds only with undo set aside. The
  test's undo option is open (4d) and is U0 today. At every one of the 172 test states where F1 and
  F2 differ on the slip runs, undo followed by the script passes within `budget`. There F2's
  commit ends the item failed, while F1 shows a reason, and that reason appears only on failing
  states (31,327 of 31,327). So with any undo option except U3, F1 and F2 differ in verdict and in
  the channel. 4a and 4d are one joint setting, as 68 §1 item 3 joins them ("enforced at commit
  time and undo does not reopen it"). 3c quotes only the first half of that sentence.
- **B2.** 4a's A2 input is not derived from the rows it names. Note 42 Q3 values "seeing the
  review" and asks for "at least one whole item". The note applies it to one mark inside one
  failed item and does not quote or argue why Q3 covers that unit. The time side is misstated: F1
  does not "save that commit". F1 ends that run with a Done that F2 does not need.

There are three editorial findings, E1 to E3. By note 107 R1 they would fail the round on their own.

**What holds.**
- **The cap binds no lesson of a conforming item.** Measured again: 0 lesson states at kept =
  budget offer a commit (review 10 check 2; m1 item 1). A lesson keeps only right commits, and each
  narrows `alive`. So 2.5, read as binding at states both modes reach, does not fix the form.
  Round 5's three assignments are rightly withdrawn.
- **In a test, F1 and F2 are the survivors** of the six. (v) and (vi) refuse, and "a test keeps
  every commit" (68 §1 item 3). (ii) does not enforce the cap at commit. (iv) is (iii) with the cap
  in the grade, and another item without it. m1 item 2 reproduces the 172 of 179.
- **No passing test state at kept = budget offers a commit, exhaustively.** m1's 1b stopped at one
  wrong commit. Check 1 here allows any number: 496,863 states, 31,558 at kept = budget, 0 passing
  with a commit offered. So the exclusion of F2 by the 2026-11-23 decision rested on the
  hand-written items, and it is rightly withdrawn.
- **The count of hand-written items is settled.** Review 9's check, rerun, gives 15 of 15 taking
  a second right commit, and 144 offers on each of the 4 rectangle stubs. The note says both.
- **Rule 8.** It follows from §7.16 rule 5, quoted exactly ("a graded commit with no trace step
  fails the gate"), and from rule 11's remedy ("or the interface refuses it").
- **The test's undo leg** is now evaluated on what `outcomeOf` observes (179 under U2, 7 under U3).
  The channel argument stops at a named learner quantity, the dependence of s and g on the undo
  option, which is in range for Claude's research (rule 9). "The test alone selects U3" is
  withdrawn. The joint tie through the lesson is 68 §4's exit and stands.
- **Note 103.** Round 5 was (a) and round 6 is (b). The side commit holds the index row, note 68's
  pointer and round 5's mark. None of them changes the rule.

## Measured

| Check | Result |
|---|---|
| Review 9's check, rerun | 15 of 15 hand-written items take a second right commit at kept = budget in a lesson. The 4 rectangle stubs offer 144 moves each. On fixture q1, U3 lets 4 of 126 continuations pass, and one undo then the script lets 2 of 2 pass. |
| 1. Test, all 179 items, any commits | 496,863 states, none cut. 31,558 at kept = budget: **0 pass with a commit offered**, and 31,327 fail with one offered. |
| 2. Test, slip then script to kept = budget, then undo | 179 items with a slip. 172 reach a failing state at kept = budget that offers a commit. From **172 of 172**, undo and the script pass within `budget`. |

## Blocking findings

### B1. 4a compares F1 and F2 with undo set aside, while the test's undo is open

**Where.**
- 4a: "On the compiled items none of those passes …, so F1's submission there fails as F2's commit
  does, and the verdict is the same on every run measured. … In note 42 Q2 step 1's class the
  verdict and its channel are the same under both, so the class does not separate them."
- 3c: "68 §1 item 3: a test 'keeps every commit; its length is bounded by its cap only if the cap
  is enforced at commit time'."
- 3f: "with undo set aside".

**The defect.**
- **What the source joins.** 68 §1 item 3 reads in full: "A test keeps every commit; its length is
  bounded by its cap only if the cap is enforced at commit time and undo does not reopen it". 3c
  quotes it without its last clause. The cap's form and the test's undo are one setting there.
  Note 105 §3 item 3 takes a decision's alternatives as "the rows of a strategy table: one setting
  of each part".
- **The runs differ.** 4d leaves the test's undo open among U1, U2 and U3, and U0 runs today. At a
  failing test state at kept = budget that offers a commit:
  - F2 lets the player commit, which ends the item failed;
  - F1 does not offer the commit and shows a reason;
  - check 1 shows that reason appears only on failing states: 31,327 of 31,327 states at kept =
    budget that offer a commit fail, and 0 pass. In a test it tells the player the work is wrong;
  - with undo, the player can then withdraw and pass. Check 2: 172 of 172 such states pass within
    `budget` after undo and the script.

  So under U0, U1 or U2, a player who would make the commit fails under F2, while under F1 they
  are told, can undo and can pass. The verdicts and the channel differ. Only under U3 does 4a's
  equality hold, and U3 is not chosen for tests.
- **What follows.** 4a's "the class does not separate them" and its reduction to one mark against
  one commit's time are derived for U3 only. A4 asks for "the option's objective value or bounds"
  for each option. Here an option is a pair: a form, and the test's undo setting. For the F1/U2
  pair, the shown reason works as feedback on correctness in a test. Whether that keeps s and g in
  their declared range is the question 4d already names for undo, now for the form as well. The
  status line, 4a, rule 3 ("by F1 or F2 (4a, open)") and §4e carry the comparison as independent.

**Against.** Note 68 §1 item 3 (quoted whole, A2 R2); `docs/research-asks.md` A4; note 105 §3
item 3 and R5; note 42 Q2 step 2 (g and s "for this interface"); `session.ts` `undo`; check 2.

**For a pass.** Quote 68 §1 item 3 whole. Evaluate F1 and F2 jointly with the test's undo
options: each (form, undo) pair on verdict, channel, observations and time. Name what F1's reason
reveals in a test, and where it lies in the declared class. Then take the exit that follows for
the joint setting. 4a can stay a separate exit only for the undo option under which the forms
really do give the same runs (U3).

### B2. 4a's open input is not derived from the row it cites, and its time side is wrong

**Where.** 4a: "F2 takes one more commit, logged with its mark. … F1 saves that commit, which note
44 items 1–2 count." And: "Note 42 Q3 states how such a trade is valued: by 'the improvement in
the scheduler's next decision from seeing' it … So 4a stops at an open input (A2)."

**The defect.**
- **Q3's unit is a review.** Q3: "The relevant value is the improvement in the scheduler's next
  decision from seeing the review", and "If one review is already assigned, require at least one
  whole item". The note cuts the quote at "seeing" and puts "it" (one extra mark) in place of "the
  review". A4: "Where a comparison turns on what a term is …, quote what each constraint row that
  uses the term says it is, and derive from that text first." Q3's text speaks of whole reviews.
  Whether it values one extra mark on a failed item is the reading 4a needs, and the note neither
  makes it nor names it as a pending input. Until it does, the named A2 input (Q3's value of that
  mark) is not shown to be the input the comparison turns on.
- **The time side.** At the state where the forms differ, F2 lets the player end the item with the
  commit. F1 leaves only Done, which is the run's end under F1, and F2 does not need it. So the
  difference in note 44's terms is one commit against one Done, not one commit saved. `durations.py`
  prices no Done in a test (`item_row`: `test = [..., t_hi + sh * prompt]`). Pricing F1 at `budget`
  commits would then omit the Done that ends its run.
- **The exit's form is right otherwise.** Taking A2's exit for a computed input Claude makes, not
  an ask, follows A2 ("Settle it first … Return only when it has a source"). No ask is built on it.
  The defect is that the input, and the trade it prices, are not derived from their rows.

**Against.** Note 42 Q3; `docs/research-asks.md` A2 and A4 (the quotation rule; A2 R2, rows quoted
whole); note 44 items 1–2.

**For a pass.** Quote Q3 whole, and either derive that its value covers a mark within one item, or
name that reading as the pending input. State the time side as a commit against a Done, after B1's
joint evaluation.

## Editorial

- **E1. The six forms are a list, not a derivation.** 3c takes "review 10 B1's list" as given.
  The list is a partition, so state it: offered or not; if offered, kept or refused; if kept,
  continue, end failed, or end graded; if refused, counted or not. Two leaves fall outside it:
  - kept, with the session withdrawing an earlier commit. 2.2 excludes it: "the session never
    makes a move for the player";
  - kept, then no further commit, so that only Done remains. This is (ii), with F1 at budget + 1,
    which 3c's "with the cap moved" covers. Say so.

  Neither changes the survivors.
- **E2. 4a cites m1 1b for "none of those passes".** 1b allows at most one wrong commit. Check 1
  here confirms it with any number of wrong commits: 0 of 31,558. Cite an exhaustive measurement,
  or add one to m1.
- **E3. The session's governs entry is still stale.** `owners.json`'s `session` entry still
  "governs" "brainstorm 07 §5", and `session.ts`'s header still cites §5. Note 68 now says no text
  adopts §5. Neither names note 110, which governs `session.ts`. Hand it on to the session owner
  again (it was handed on in reviews 9 and 10).

## Handed on

- **Durations builder.** `durations.py` prices `budget + 1` kept commits citing §4a as open. That
  is true again. Under B2, a test's ending Done is not priced.
- **Session owner.** E3. F1 or F2 at commit, the finite-budget refusal (rule 4), rule 6's Done, the
  guide's `cap.undo.guide = 0` and rule 8 (a done step takes no commit, through `accepts` as well as
  `offers`) are not in `session.ts`, `stub.ts` or `fallback.ts` yet. That is expected until the rule
  is adopted.

## Earlier rounds' findings

| Finding | Status at `14150960` |
|---|---|
| Review 9 B1 (incomplete list of forms; the refuse-and-count form) | Resolved. Six forms are listed. The refuse-and-count form is (v), excluded in a test, and no lesson reaches the cap. E1 asks for the partition. |
| Review 9 B2 (the test leg's "same failure") | Resolved. Withdrawn, and the leg is re-evaluated on `outcomeOf`. |
| Review 9 E1 (3e's "submission row") | Resolved: "(2.5, first bullet)". |
| Review 9 E2 ("for tests") | Resolved in the status line, the index row and §5. |
| Review 9 E3 (the guide's reading needs its reason) | Resolved: the class's own list of dependences is quoted. |
| Review 9 E4 (status credits §4 with 2.5's result) | Resolved. |
| Review 9, handed on (durations; session header and owners) | Durations: its citation is right again. Session: still open (E3). |
| Review 10 B1 (the six lesson forms; cap as a lesson pass criterion) | Resolved: no lesson of a conforming item reaches the cap, so the lesson's form is moot. The test's survivors are F1 and F2, but their comparison omits undo (B1). |
| Review 10 B2 (observations differ by option) | Resolved for the undo leg. The same observation runs bear on 4a (B1). |
| Review 10 E1 (3e's row) | Resolved. |
| Review 10 E2 (note 68 on brainstorm 07 §5) | Resolved in note 68 by the side commit. The session's header and `owners.json` are still open (E3). |
| Review 10 E3 (durations prices a settled bound) | Moot: 4a is open again, so the citation holds. |
| Review 10 E4 (say 4; U2's guide clause) | Resolved. |
