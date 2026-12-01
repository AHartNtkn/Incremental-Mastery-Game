# Theory review 27 of note 110: bounding every act at a commit site, undo and the test's cap (round 14, reader A)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer A)", reader A of round 14 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 27: reader A of a round takes the
  odd number.
- **Not read:** reader B's review of this round (review 28). I did not look for it before recording
  this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `8aa98735`: the
  round 14 defect commit `a2594e2a` (note 103 R2 method (a), after round 13's (b)), its index row,
  and the commits it rests on: `979f891b` (the note 109 §1 line reverted), `20cab288` (the decision
  2026-12-01 "Interim item bounds withdrawn: the status quo runs (note 105 R8)", its banner on the
  interim entry, and the eight files returned to their text before `d882a4af`). Confirmed with
  `git log` as the latest commits touching the note, its pointer and the code it governs.
- **Checked against:**
  - reviews [25](110-undo-and-test-tries-review-25.md) and
    [26](110-undo-and-test-tries-review-26.md), read in full, finding by finding (table at the end);
  - `UNDERSTANDING.md` §2, §3; CLAUDE.md rules 1, 2, 12, 13 and "Repo conventions" ("Never leave two
    live versions");
  - the decisions of 2026-12-01 "Process notes: open coordination questions go to the outside
    researchers", "Research asks: any place where optimal is unclear …", "Durations price a scored
    item at its budget (interim F1)" and "Interim item bounds withdrawn …";
  - `docs/research-asks.md` A1, A5; note 105 as adopted (§3 item 2, R8 brief 5); notes 109 and 111
    (stopped); note 103 R2, R3; note 44 item 4; note 68 §1 item 3;
  - the draft `docs/ask-drafts/undo-lessons-tests.json` (A1's components and options);
  - [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `8aa98735` (my review 7 of it);
  - `procedure/durations.py` (lines 203 to 218, the refusals), `docs/theory/67-*` §4,
    `docs/research-candidates.md` entries 5 and 11.
- **Method.** Reading, plus runs. Nothing they write is committed.
  1. `git diff d882a4af^ HEAD` on the eight files `20cab288` names: empty. The code is the status
     quo the note describes (`session.ts` line 103 "the cap counts these; undo is free", line 220 the
     cap checked at submit; the stubs' `budget: Infinity`).
  2. `python3 procedure/ask.py next` on both drafts: `undo-lessons-tests` at A2's exit with R1 and
     R2 as the note gives them; `undo-guide` at A4, "the derivation decides".
  3. `python3 procedure/verify.py` at `8aa98735`: 0 errors, 13 warnings, none on these files.

## Question

Does round 14 resolve reviews 25 and 26? With the interim withdrawn and the status quo running, is
what 4e, §5's rules and the decision entry say runs now, and what lands when the note passes,
licensed by the governing texts and consistent with the note's own derivation?

## Verdict

**Fail.** One blocking finding (B1) and three editorial (E1 to E3).

**What holds.**
- **Review 25 B1 and review 26 B1 are resolved for what runs today.** 4e now says what note 105 R8
  brief 5 and A1 say: the excluded status quo runs at a stopped draft. The interim is withdrawn by a
  decision that banners the entry it supersedes, and the code is back to the status quo, checked by
  the empty diff. The request is no longer given as a source, and the claims that the interim is an
  instance of notes 109 and 111 are gone, with the reason (their series stopped; their scope does not
  reach an A2 exit).
- **The row each part fails and its cost** are stated: U0 infinite (2.1), a budget checked at
  submission with free undo not finite (note 44 item 4), an infinite stub budget, and `durations.py`
  refusing every item (checked: lines 205 to 218 refuse on `cap.done_after_act`, `cap.undo` and
  `cap.kept_at_commit`, none of which the compiler now publishes).
- **S1 (both reviews) is resolved** by `979f891b`, a commit of its own that removes exactly the added
  line.
- **Review 25 E1 to E3 are resolved** (table). 4d's *Decisions that assume undo* now reads the code as
  it runs, and the test of the second decision's clause is back in `compile.test.ts` (line 170).
- **Method (a) after (b)** alternates as note 103 R2 requires, and the side fix is its own commit
  (R3).

## Blocking finding

### B1. Once the note passes, rule 3 lands a component of the stopped draft, and with free undo it places an unsourced member of the tied class

**Where.** §5 rule 7 ("In lessons and tests undo is not settled (4d, 4e); the status quo, free undo,
runs there meanwhile"); §5 rule 3; 4e *What runs* ("until … this note passes and lands what it
derives"; "the answer to 4e item 1 or item 2 restarts this draft at A1, and §3's settings land with
this note"); the decision 2026-12-01 "Interim item bounds withdrawn …" ("That lasts until note 110
passes and its second exits land §3's settings and the guide's U3, or until a sourced resolution
lands a setting for lessons and tests").

**The defect.**
- **What the budget counts is a component of the stopped decision.** The draft
  `undo-lessons-tests`, A1: the decision is "whether, and with what bound, a player may undo … and
  what the item's budget counts when undo is offered"; its components are "undo offered", "what the
  budget counts" (kept; accepted; accepted and undos) and "undo time". 4c says the same: "each option
  sets what undo allows and, when it allows any, what the budget counts". U0 is (unbounded, kept); U5
  is (unbounded, accepted); U5′ is (unbounded, accepted and undos).
- **Rule 3 lands that component in every mode.** "The budget counts accepted commits, kept or later
  undone … In every mode, when that count reaches the budget no commit is offered". 3c derives it as
  the count that meets 68 §1 item 3 "with undo", and leaves accepted against accepted-and-undos "a
  component of the undo decision".
- **So the rules the note would land do not leave the status quo running in lessons and tests.** With
  rule 7's "free undo runs there meanwhile" and rule 3's count, the session runs U5 or U5′, not U0.
  Both are accepted-cap options, members of the class that 4d finds tied with U3 at the gain level
  and that the draft stops on. Which of U5 and U5′ is not settled either (3c), so rule 3 cannot even
  be implemented there without a choice the note does not make. Landing it places, without a source,
  a member of the class in place of the excluded status quo, which is the step review 25 B1 and
  review 26 B1 found no adopted text takes ("No adopted text replaces an excluded status quo with an
  unsourced member", 4e, citing note 105 §3 item 2). Under round 13's interim U3 the count was idle
  (4d: "U3's runs are the same whatever the budget counts"), so the conflict did not show. Round 14's
  return to free undo makes it live at adoption.
- **The tests make the same point by 4a.** A test's options are (form, undo) pairs (68 §1 item 3;
  note 105 R5 (a)). F1 needs a count to be enforced at commit; the count is the undo decision's. So
  F1 in lessons and tests lands only with a count, and every count is either U0's (infinite, so F1
  bounds nothing) or a tied member's.
- **The decision entry's cost line is wrong as a consequence.** It says the refusal lasts "until note
  110 passes and its second exits land §3's settings and the guide's U3". `durations.py` line 211
  refuses unless `cap.undo` is a whole number for each of lesson, guide and test. Rule 7 and the
  closing paragraph of §5 leave `cap.undo` for lessons and tests unpublished. So when 110 passes,
  every item is still refused; the cost lasts until the undo decision for lessons and tests lands.
  4e's own "until a bound lands" is right; the entry contradicts it.

**Live instance.** Not in what runs today: the code is the status quo, and nothing of §5 is landed.
It is live in what the note and the decision say will run, and for how long items stay unpriced, both
of which the next round of this note and the durations builder act on.

**For a pass.** Make §5, 4e and the decision entry say one thing that the stopped draft allows. One
of:
- **Scope §3's count and F1 to where undo is settled.** Rule 3's count and F1 land in the guide (U3,
  where the count does not arise) and, in lessons and tests, only with the undo decision; until then
  the status quo runs there whole (U0: kept count, the cap checked at submit). Rules 4 and 6 do not
  depend on the count and can land as derived. Say so in rules 3 and 7 and in 4e, and correct the
  decision entry's "until note 110 passes" to "until the undo decision for lessons and tests lands".
- **Or show that the count is not the stopped component.** That would need the draft's A1 changed so
  that "what the budget counts" is decided by §3 outright and the stopped comparison is over "undo
  offered" alone; then say which of U5 and U5′ rule 3 lands and from what source, and why placing an
  unbounded-undo member of the tied class is not the step note 105 §3 item 2 rules out.

## Editorial findings

- **E1. 4e's "until note 111 lands a replacement, note 109 settles one" names routes the texts close.**
  4e quotes R8 brief 5 correctly, then in its own voice says the status quo runs "until note 111 lands
  a replacement, note 109 settles one, or this note passes". Two sentences later it says their
  in-house series is stopped (decision 2026-12-01 "Process notes …") and that their scope does not
  reach this draft. The withdrawal decision says "until … a sourced resolution lands". Use one
  statement of the end condition in both places: an answer from the outside researchers, a sourced
  range (4e item 2) or a defined regret (4e item 1), with the undo decision landed (B1).
- **E2. "Where the question goes" sends the question to an entry that does not hold it.** 4e and the
  withdrawal decision: what runs at a stopped draft whose status quo is excluded "is a coordination
  question, which the decision of 2026-12-01 sends to the outside researchers
  (`research-candidates.md` entry 11)". That decision sends "the coordination questions they [notes
  109, 111, 113] hold"; 4e says neither 109 nor 111 reaches this draft, so by 4e's reading this
  question is not one they hold. Entry 11 lists the workflow rules in force and note 92 §3; it names
  no such question. As written the question has no home in the standing search (CLAUDE.md rule 2).
  Add it to entry 11 (or to note 92 §3) by name, or say it is not yet recorded there.
- **E3. 4e item 2's reason names only the test leg in (0, b).** "U3's is at most (0, b), the test
  leg's bias at equal gain." §3 of note 112 gives a lesson case in M's favour too: on 12 items a player
  who switches method by an undo finishes under M, and under U3 "finishes the first method or submits
  short", so U3's lesson can fail where M's passes. If that verdict recurred on every attempt it would
  be a gain term and give U3 a one-node regret. On the stored instance it does not: no grade 4 family
  has every item among the 12 (0 of 137; 9 families have some; measured in review 7 of note 112,
  check `112-undo-encoding-sources-review-7-check.ts`), so a retake on another item of the family
  passes. Say that the lesson switch is a term of b too, with that reason (it needs a retake to draw
  another item of the family; name the source for that, or the condition). Note 112 §5 has the same
  sentence (review 7 E1 there).

## Not this note's text, handed on

- **`durations.py`, note 67 §4 and the durations decision still name the withdrawn entry as what
  runs.** `durations.py` lines 48 and 250 and note 67 §4 (lines 274, 299) say F1 is "placed by the
  decision 2026-11-30 'Interim item bounds while note 110 is open'", and the live decision "Durations
  price a scored item at its budget (interim F1)" gives as its reason that the interim "runs F1 …
  (session.ts)". The banner now on that entry says it no longer applies. The pricing rule itself
  (budget, not budget + 1, under F1) stays right for when F1 lands; its stated cause is false today.
  4e hands it to the durations builder, which is right; recorded here so the hand-off is checked.
- **`research-candidates.md` entry 5** still says, under *Where*, that no undo in lessons and tests
  runs as the interim, and keeps the reason review 26 E2 handed on. Both are the entry's author's.

## Earlier rounds' findings

| Finding | Status at `8aa98735` |
|---|---|
| Review 25 B1, review 26 B1 (the interim runs where the texts keep the status quo) | Resolved for today: the interim is withdrawn (`20cab288`), the status quo runs, 4e says so with each row and the cost. What lands at adoption is B1 here. |
| Review 25 S1, review 26 S1 (the note 109 §1 line) | Resolved: reverted in `979f891b`, its own commit. |
| Review 25 E1, review 26 E1 (durations described as not re-landed) | Resolved: the bullet names `be4ad38b` and its withdrawn premise. |
| Review 25 E2 (4e item 2's reason) | Resolved: the reason is given; E3 here on what b holds. |
| Review 25 E3 ("the leaf over all readings") | Resolved: "Under R1 the leaf is a tied class …; over both readings it is not derived". |
| Review 26 E2 (`research-candidates.md` entry 5's reason) | Handed to the entry's author, as review 26 said; not this note's text. |

## Live instances

None in what the game runs today. B1 is live in what §5 and the decision entry say lands at adoption
and how long `durations.py` refuses. E1 to E3 are text.
