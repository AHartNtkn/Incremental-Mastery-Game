# Theory review 11 of note 110: bounding every act at a commit site, undo and the test's cap (round 6, reader A)

- **Reviewer:** thread "Review note 110 round 6 (reviewer A)", reader A of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 11: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `14150960`
  (round 6: defect fixes `128eeee5`, rederived, note 103 R2 method (b); side fixes `14150960`, R3),
  its index row, its measurement [m1](../../theory/110-measurements/m1-test-cap-forms.ts), and the
  side commit's edit of note 68.
- **Checked against:**
  - every finding of reviews [9](110-undo-and-test-tries-review-9.md) (reader A, `c0272bc`) and
    [10](110-undo-and-test-tries-review-10.md) (reader B, `dfa9de8`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 46 R3; note 42 Q2 steps 1–2, its certificate and Q3; note
    68 §1 items 2–4, §4 and §5; note 15 §7.9 item 4 and §7.16 rule 5; note 44 items 1–4 and the
    finiteness paragraph;
  - `docs/research-asks.md` A2 (its exit), A3, A4 (the record, the quotation rule, the three exits)
    and A5; note 105 as adopted (R2, R3, R5 (c)); CLAUDE.md rule 2 ("derive what can be derived");
  - the decisions 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences) and
    2026-11-23 "Assessment is honest, not gentle (and not harsh)";
  - the code: `interfaces/src/engine/session.ts` (`commit`, `undo`, `submit`, `kept`, the header);
    `game/src/core/blame.ts` (`outcomeOf`); `game/src/core/review.ts` (header, `policyParts`);
    `procedure/durations.py` (docstring, `item_row`); `procedure/owners.json` (`session`,
    `durations`).
- **Method.** Reading, plus runs that write nothing:
  - m1 rerun on all 179 compiled grade 4 items: its output matches
    [`m1-output.txt`](../../theory/110-measurements/m1-output.txt) byte for byte;
  - reviews 9 and 10's checks rerun: their results stand as recorded (15 of 15 hand-written items
    take a second right commit at budget 1; the 4 rectangle stubs offer 144 and accept 8 commits
    past the cap, all to a passing state; 0 of 212 lesson states at kept = budget offer a commit;
    U2 passes 179 of 179 and U3b 7 of 179 after a first-step slip);
  - [`110-undo-and-test-tries-review-11-check.ts`](110-undo-and-test-tries-review-11-check.ts)
    (run from the repository root as its header says): (1) on every compiled item in a test, a
    first-step slip, then either (a) the right commit at the same step and the script, or (b) the
    rest of the script without the correction, up to kept = budget. There: whether the state fails
    with a commit still offered (where F1 and F2 differ), whether, under F1, undoing every kept
    commit and following the script passes, and whether F2's next commit is of a unit `outcomeOf`
    leaves unobserved under F1. (2) m1's item 1b with up to two wrong commits instead of one.

## Question

Does round 6 resolve the findings of reviews 9 and 10? Are the author's claims true: 3c lists all
six forms, no conforming lesson reaches one, so 2.5 does not bind and only F1 and F2 survive in a
test; 4a (F1 against F2) is open with a proper exit; the test's undo leg is evaluated on what
`blame.ts` observes; rule 8 is right; the hand-written count is measured? Read fresh, does the note
follow its governing texts?

## Verdict

**Fail.** Two blocking findings:

- **B1.** 4a compares F1 and F2 with undo set aside, but the test's undo option is open and the
  status quo is U0. F1 is itself a signal in a test: on a compiled item, a commit is offered at
  kept = budget only after a kept wrong commit (m1 item 1), so F1's emptied offers and shown reason
  tell the player, before the verdict, that a slip is kept. With undo, that player recovers: 172 of
  172 items pass after the signal under F1, where F2 ends the same player's next commit failed.
  So "the verdict is the same on every run" holds only under U3, the forms and the undo option are
  not separable, and the quotation of 68 §1 item 3 stops just before "and undo does not reopen it".
- **B2.** 4a's exit rests on "nothing computes them yet". `game/src/core/review.ts` implements note
  42 Q3's value on the engine's model, with the continuation utilities of note 41 eq. (3) and λ of
  note 41 §2. The note neither uses it nor says what it lacks for this trade, so the A2 exit is not
  shown to be needed.

Four editorial findings, E1 to E4. By note 107 R1 they would fail the round on their own.

**What holds.**
- **The six forms.** The list is review 10 B1's, and its exclusions are sourced: (v) and (vi) by "a
  test keeps every commit" (68 §1 item 3), (ii) by enforcement at commit, (iv) by note 15 §7.9 item
  4 (with the cap in the grade it is (iii); without it it is the item at budget b + 1, measured on
  172 of 179). The list is complete in substance (see E1 for one cell it leaves implicit).
- **No conforming lesson reaches one.** 0 of 212 lesson states at kept = budget offer a commit
  (review 10 check 2, rerun); the last right commit again raises kept on 0 of 179 in either mode
  (m1 item 3, rerun). The argument from `alive` and rule 5 is right.
- **2.5 does not bind the form.** Under the note's reading (offers compared at states both modes
  reach) and under the stricter one (the offer function is mode-free, as `session.ts`'s G2 says),
  the lesson's half of any pairing is never reached on a conforming item, so the pairing has no
  lesson consequence. The conclusion holds under both readings.
- **The 2026-11-23 exclusion of F2 is withdrawn rightly** for runs with at most one wrong commit
  (m1 item 1b, rerun; see E2 for two).
- **The test's undo leg** now reads `outcomeOf` as it is: on a pass it observes every component, so
  U2 and U3 leave different observations (179 against 7 passes, reproduced). "The test alone
  selects U3" is withdrawn, and the leg's needs (s and g by option, Q3's value) are named.
- **Rule 8** restates note 15 §7.16 rule 5 at the cap correctly: a commit at a step with a kept
  right commit is a graded commit with no trace step. The hand-written count (15 take a second right
  commit; 4 offer 144) is measured and matches both earlier checks.
- **The guide's U3** now gives its reason from the class's own words (review 9 E3).
- **Note 103.** Round 4 (b), round 5 (a), round 6 (b): R2 alternates. The side commit holds the
  index row, the round-5 mark and note 68's struck clause, none of which changes the rule (but see
  E4 for the other direction).
- `durations.py` prices kept = budget + 1 "while theory 110 §4a leaves open" which form, which now
  matches the note again.

## Measured

| Check | Result |
|---|---|
| m1 rerun, 179 items | Output identical to `m1-output.txt`. |
| Reviews 9 and 10's checks rerun | As recorded in both. |
| (1a) Test, first-step slip, the correction, the script to kept = budget | 177 of 179 reach kept = budget; 172 fail there with a commit still offered. Under F1, undoing every kept commit and following the script passes **172 of 172**. F2's next commit is of a unit `outcomeOf` leaves unobserved under F1 on 88. |
| (1b) As (1a), without the correction | 82 reach kept = budget, all 82 failing with a commit offered. Under F1, undo all and the script passes **82 of 82**; 81 of them need at most one undo per site by `item.site` (U2 with u = 1 suffices). (In (1a) the per-site counts depend on how `item.site` keys the corrected step and are not used.) |
| (2) m1 item 1b with up to two wrong commits | 94,010 states, 0 items cut; 680 at kept = budget; **0** pass with a commit offered. |

## Blocking findings

### B1. F1 and F2 are compared without undo, but in a test they differ through it

**Where.** 4a: "On the compiled items none of those passes …, so F1's submission there fails as F2's
commit does, and the verdict is the same on every run measured." "In note 42 Q2 step 1's class the
verdict and its channel are the same under both, so the class does not separate them." 3c: "68 §1
item 3: a test 'keeps every commit; its length is bounded by its cap only if the cap is enforced at
commit time'." 4e: "Until then undo in lessons and tests stays as it is (U0)."

**The defect.**
- **The quotation is cut where the undo clause starts.** 68 §1 item 3 reads "its length is bounded
  by its cap only if the cap is enforced at commit time **and undo does not reopen it**". The source
  ties the cap's form to undo. A2 and note 105 R2 ask for the source's own text, the whole item.
- **F1 is a signal in a test.** m1 item 1 measures that no state at kept = budget reached by right
  commits offers a commit. So when F1 empties the offers on an unfinished item and "shows the
  reason", the player learns that a wrong commit is kept, before the verdict. Under U3 that changes
  nothing, since nothing can be done. Under U0 (the status quo the note keeps) or U2, the player can
  undo and pass: 172 of 172 in (1a), 82 of 82 in (1b), 81 of those with one undo per site. Under F2
  there is no signal, and the same player's next commit ends the item failed.
- **So the verdict is not the same** on these runs, and the measurements behind "the same on every
  run measured" (m1) contain no undo. The equality is a fact about U3 alone.
- **The class.** Note 42 Q2 step 1 makes "any further teaching or corrective reveal after the
  verdict". F1 with undo in a test works as a corrective reveal before it. Whether it is one is a
  reading of that clause, which the note has to quote and make (A4's quotation rule), because 4a's
  "the class does not separate them" assumes the class holds under both forms.
- **The options are joint.** The cap's form and the test's undo option land on the same component
  (what a slip leads to before the verdict) and do not separate. Note 105 R5 (c): "Any other
  difference is split out by adding the mixed settings as options, so that A4 compares them." 4a
  and 4d's test leg each evaluate one coordinate with the other held at a value that is not decided.

**Against.** Note 68 §1 item 3; note 42 Q2 step 1; `docs/research-asks.md` A2, A4; note 105 R2 and R5
(c); `session.ts` `undo` and `kept` ("undo is free").

**For a pass.** Quote 68 §1 item 3 whole. Evaluate the test's cap form and undo option as joint
settings (F1 or F2 with each undo option), including whether F1's reason with undo is a corrective
reveal before the verdict under note 42 Q2 step 1, and take the exit that follows for the joint
comparison. Restate 4a, 4d's test leg, 4e and rule 3 to match.

### B2. 4a's A2 exit says nothing computes the value, but `review.ts` computes Q3's value

**Where.** 4a: "That value needs the planner's continuation utilities at a failed item, and nothing
computes them yet. So 4a stops at an open input (A2). The input is a computation on the planner
(note 41, `game/src/core/`), which Claude makes, not a researcher's ask." 4e repeats it for the test
leg.

**The defect.**
- `game/src/core/review.ts` is "the value-of-information rule of … 42 Q3, on the engine's model". It
  fixes the scheduling actions (the maintenance policies of note 41 eq. (3)), their utilities net of
  λ per minute (note 41 §2, eq. (6)), propagates the engine's memory updates per observed unit, and
  computes E[max_d U_d] − max_d E[U_d] against expected minutes. Those are the continuation
  utilities 4a says nothing computes, and the observation F2 adds is one unit's outcome fed to the
  same memory update (`game.ts` `practise`, `observe`).
- It may still not give the value directly: it values a review's tree of items at a node, not one
  unit mark on a failed test item, and a failed gate may lead to a different decision than a
  maintenance policy. But the note does not say so. A2's exit is for "a row with no source";
  A4 asks that "what existing results and a short argument give for each option" be worked out
  first, and CLAUDE.md rule 2 to "derive what can be derived". An input that existing code may
  compute is not shown to be open by "nothing computes them yet".
- The exit itself (a named A2 input, not an ask) is the right kind if the computation cannot be
  made now. The finding is that the premise is unchecked. After B1 the comparison is over joint
  settings anyway, so the computation, or the reason it cannot be made, belongs to that comparison.

**Against.** `docs/research-asks.md` A2 (its exit) and A4; note 42 Q3; `game/src/core/review.ts`;
CLAUDE.md rule 2.

**For a pass.** Evaluate the trade with `review.ts`'s machinery at the simplest instance and the
operating point, or state precisely what it lacks for a unit mark at a failed test item, and name
that as the A2 input.

## Editorial findings

- **E1. The six forms are adopted, not derived.** 3c lists "review 10 B1's list" without the
  enumeration that makes it exhaustive (offered or not; kept or refused; then continue, end failed,
  end graded, counted, not counted). One cell is left implicit: refused and the item ends at once.
  It falls to "a test keeps every commit" and is never reached in a lesson, so nothing changes, but
  say how the list was generated and close that cell.
- **E2. "None of those passes" generalises from at most one wrong commit.** 4a: "On the compiled
  items none of those passes (m1 items 1 and 1b)". Item 1b allows at most one wrong commit. The claim holds with up to two as well (check 2: 0 of
  680), so it is probably true, but the note's citation does not carry "none". Scope the claim to
  what was measured, or cite the wider run.
- **E3. The status line's "Governs" omits what rules 4 and 8 govern.** The index row now lists "the
  game's stub and fallback items (rule 8)"; the note's own Governs line does not
  (`game/src/content/stub.ts`, `fallback.ts`).
- **E4. Citation fixes in the defect commit.** `128eeee5`'s message lists "Editorial items folded
  in: 3e cite, cap.tries_per_site scope, the guide's reason, the status line, and the 4c clause".
  Note 103 R3: "fixes to side or citation items" go in a separate commit, which keeps M14's counts
  of children per defect fix clean. The 3e citation, the status line and the field scope are side
  or citation items; the guide's reason (review 9 E3) arguably belongs to the defect commit.

## Handed on

- **Session owner** (`procedure/owners.json` `session`): its "governs" still names brainstorm 07 §5
  and not note 110, and `session.ts`'s header and `submitted`'s comment still cite §5, which no text
  adopts (now struck in note 68 too). Review 9 and review 10 E2 handed this on; it is unchanged.
- **Durations builder:** none. `durations.py`'s budget + 1 and its "§4a open" match the note. If B1
  makes the form and undo joint, its `undo["test"]` term and the kept bound follow that setting.

## Earlier rounds' findings

| Finding | Status at `14150960` |
|---|---|
| Review 9 B1 (incomplete list of forms; refuse-and-count lesson form) | Resolved in form: the six forms are listed, the lesson reaches none on a conforming item, and the refuse-and-count form is (v). How the list is generated is E1. |
| Review 9 B2 (test leg's "same failure under every option") | Resolved: withdrawn, `outcomeOf` read as it is, measured. The leg is now coupled with 4a (B1). |
| Review 9 E1 (3e's "submission row") | Resolved: 3e cites 2.5's first bullet. |
| Review 9 E2 (`cap.tries_per_site` "for tests") | Resolved in the status line, §5 and the index row. |
| Review 9 E3 (the guide's reading needs its reason) | Resolved: 4d gives the class's own list of dependences. |
| Review 9 E4 (status line credits §4 with 2.5) | Resolved. |
| Review 9, handed on (durations' stale citation) | Moot: 4a is open again, and `durations.py` says so. |
| Review 9, handed on (session's governs and header) | Not done (handed on again). |
| Review 10 B1 (incomplete assignments; ended-graded lesson form) | Resolved in form: the exhaustive list is taken, (iv) is excluded in a test, and lesson forms are unreachable. The comparison left (4a) has B1 and B2 here. |
| Review 10 B2 (observations differ by option) | Resolved: evaluated on `blame.ts`'s observations, with A2 inputs named. Coupled with the cap form (B1). |
| Review 10 E1 (3e's row) | Resolved. |
| Review 10 E2 (note 68 says §5 is adopted) | Resolved in note 68 by the side commit; the session's citations are handed on. |
| Review 10 E3 (durations prices a bound the note called settled) | Moot: the note is open again and agrees with `durations.py`. |
| Review 10 E4 (the "15" count; 4c's guide clause) | Resolved: "4 of the 15" and measured; the clause is dropped. |
