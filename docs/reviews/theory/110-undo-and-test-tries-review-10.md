# Theory review 10 of note 110: bounding every act at a commit site, undo and the test's cap (round 5, reader B)

- **Reviewer:** thread "Review note 110 round 5 (reviewer B)", reader B of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 10: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 9). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `9c075b34` (round
  5: defect fixes `04652a22`, patched, note 103 R2 method (a); side fixes `9c075b34`, R3) and its
  index row. The brief named the defect commit as `37e61bcb`. No such commit exists in the
  repository, and `04652a22` is the only round-5 defect commit, so that is the one reviewed.
- **Checked against:**
  - every finding of reviews [7](110-undo-and-test-tries-review-7.md) (reader A, round 4) and
    [8](110-undo-and-test-tries-review-8.md) (reader B, round 4), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 46 R3; note 42 Q2 steps 1–3 and its certificate; note
    68 §1 (items 2 and 3, and the question's "brainstorm 07 §5, adopted by note 25"), §4 and §5;
    note 44 items 1–4 and its finiteness paragraph;
  - `docs/research-asks.md` A4 (its record, quotation rule and three exits) and A5; note 105 R2,
    R3 and R5 (b) (every value of a component set by some option or excluded with a source);
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)", 2026-11-24
    "Interfaces never perform a step that is a skill" (Consequences) and "Rules for composed
    skill tests (theory/25)", which points to brainstorm 07 §9; brainstorm 07 §5 for its status
    only; note 25's text;
  - the code the note governs or reads: `interfaces/src/engine/session.ts` (`commit`, `undo`,
    `submit`, the header), `game/src/core/blame.ts` (`outcomeOf`), `procedure/durations.py`
    (docstring, `item_row`, `_test_max`), `game/src/content/stub.ts` and `fallback.ts`, and
    `procedure/owners.json`'s fields for the session and durations tools.
- **Method.** Reading, plus
  [`110-undo-and-test-tries-review-10-check.ts`](110-undo-and-test-tries-review-10-check.ts)
  (same directory; run from the repository root as its header says; writes nothing; about 50 s).
  It measures three things. (1) The 15 hand-written items at 3d's budget 1, in a lesson, after
  the right commit: what is still offered, what the lesson accepts, and the grade each accepted
  commit leads to. (2) Every one of the 179 compiled grade 4 items, in a lesson over right
  commits: whether any state at kept = budget offers a commit. (3) The same 179 items in a test
  under F1, with one slip at the first scripted step. U2 undoes it and follows the script. U3
  makes the right commit at the same step and follows the script while F1 allows. The check
  records the verdict and `blame.ts`'s outcome for each.

## Question

Does round 5 resolve every finding of reviews 7 and 8? Are its claims right? The claims are that
the cap is F1 in every mode, with kept ≤ budget at commit; that the guide takes U3; and that
lessons and tests take one undo option, open as a tie through the lesson in note 42 Q2 step 1's
class. Is "F1 everywhere" derived rather than chosen? Does the test's undo evaluation hold inside
the declared class? Read fresh, does the note follow its governing texts?

## Verdict

Not accepted. There are two blocking findings.

- **B1.** "F1 in lessons and tests" is chosen from a list of three assignments that is not
  complete. Review 8 B1 named a per-mode form that keeps the offers equal: F2 in a test, and in a
  lesson the commit past the cap refused with its reason and counted at its site. 3c does not list
  it. A second form also escapes both of 3c's exclusions. In it, a lesson's commit past the cap
  ends the item graded on its state, while a test takes F2. On the four rectangle stubs, all 8
  commits a lesson accepts past the cap lead to a passing state (measured). So that form fails no
  lesson on a right act. With it, round 4's F1-against-F2 comparison in a test comes back, and
  4a's "settled" does not follow.
- **B2.** The test leg says "`blame.ts` reads the same failure under every option". Measured on
  all 179 compiled items, one slip undone under U2 passes, and every unit is observed right. Under
  U3 with F1, the same slip followed by the right commit fails on 172 of 179 items. Those runs mark
  a unit wrong and leave components unobserved. So the observations differ by option. The test
  leg's "would select U3" by time alone is not derived. 4e carries that result forward.

There are four editorial findings, E1 to E4. By note 107 R1 they would fail the round on their own.

**What holds.** 2.5 is now read from the decision alone. Its reading, that "differing only in
feedback after a move" keeps the acts offered equal, follows from "only". It answers review 8 B5,
and it leaves the guide unbound. The exclusion of F2 in a test with F1 in a lesson holds: at
kept = budget on the rectangle stubs, the test would offer a commit that the lesson does not.
"It changes no lesson of a compiled item" holds. Over 31,558 lesson states of the 179 compiled
items, 212 are at kept = budget, and none offers a commit (check 2). The guide's U3 is now argued
in the class: "Show me how" falls after the verdict, and the worked example's reading is stated
in "What would change it". U1 is in the lesson's tie with a law (review 8 B3). The joint tie
follows 68 §4's argument and exit. 3e and rule 6 now put an ended item outside rule 6 (review 7
E3, review 8 E3). 68 §5's range is cited, and the undo laws lie inside it (review 7 E4). Note 103
R2 alternates (round 4 (b), round 5 (a)). R3's side commit holds only the header and the index
row.

## Measured

| Check | Result |
|---|---|
| 1. Hand-written items, budget 1, lesson, after the right commit | All 15 grade pass. 11 offer nothing more. The 4 rectangle stubs (`area-lesson`, `area-gate`, `area_perim-lesson`, `area_perim-gate`) each still offer 144 resizes. The lesson accepts 2 of them (verdict ok), and **all 8 accepted commits lead to a state that grades pass**. The other 142 would be refused with their reason. |
| 2. Compiled grade 4 items, lesson, right commits only | 179 items, 31,558 states. 212 states are at kept = budget, and **0 offer a commit**. |
| 3. Compiled grade 4 items, test, F1, one slip at the first scripted step | U2 (undo, then the script): **179 of 179 pass**. No unit is marked wrong, and every component is observed. U3 (the right commit at the same step, then the script while F1 allows): **7 of 179 pass**. In 172, a unit is marked wrong and some component is unobserved. `blame.ts`'s outcome differs between the two options on **172 of 179** items. |

## Blocking findings

### B1. "F1 in lessons and tests" rests on an incomplete list of assignments

**Where.** 3a lists three forms: F1, F2 and the excluded F3. 3c: "**The form, per mode.** Three
assignments keep 2.1". These are F2 in a test with F1 in a lesson, F2 in both, and F1 in both.
Then: "So **F1 holds in lessons and tests** (A4's second exit)." 4a: "(Settled in round 5.) The
cap's form is F1 in lessons and tests (3c), so the comparison of F1 with F2 that round 4 left open
is no longer needed." Rule 3.

**The defect.**
- **The form review 8 B1 named is not listed.** Review 8 B1: "One example keeps the offers equal:
  F2 in a test, and in a lesson the commit past the cap refused with its reason and counted at its
  site under 68 §5, so the third refusal ends the item. That form is finite, so it is not F3." Its
  "For a pass" asked to "List the per-mode forms that keep the offers equal, and evaluate every
  listed form in every mode." Round 5's header says it answers B B1, but this form appears nowhere
  in 3a or 3c. It may fall to the same 2026-11-23 argument, since it ends a lesson failed after
  three right commits are refused. If so, the note must say that.
- **Another form escapes both of 3c's exclusions.** At kept = budget, a commit in a lesson can
  also end the item, graded on its state. A wrong commit there is refused as a lesson always
  refuses one. Pair this with F2 in a test:
  - the acts offered are equal, since both modes offer the commit, so 2.5 does not exclude it;
  - it is finite, with kept ≤ budget + 1 and refusals bounded by 68 §5;
  - it fails no lesson on a right act: on the four rectangle stubs, all 8 commits the lesson
    accepts past the cap lead to a passing state (check 1). On compiled items it is never reached
    (check 2). So the 2026-11-23 argument that excludes F2 in a lesson does not reach it.

  It is excluded only if the cap is a pass criterion in a lesson, so that budget + 1 kept commits
  fail. `session.ts` `submit` applies the cap in every mode today, but the note cites no text that
  makes the cap a lesson's pass criterion. The note cites 68 §1 item 3 only for a test's cap.
- **What follows.** With such a form open, the test's form is not fixed by 2.5 together with the
  2026-11-23 decision. Round 4's 4a comparison comes back. It weighed one more commit in H against
  the past-cap commit's unit observation, plus what F2 logs on items that cannot mark that act
  (review 7 B1). 4a's "no longer needed" and 3c's "A4's second exit" are then not derived. The
  status line, the index row and rule 3 carry the result. Rule 3 also gives
  `cap.kept_at_commit` the meaning `budget`.

**Against.** `docs/research-asks.md` A4 ("Record ... the option's objective value or bounds"
for each option); note 105 R5 (b) (each value of a component "set by some option or excluded
with a source"); review 8 B1; the decision 2026-11-23; CLAUDE.md rule 1.

**For a pass.** List what a commit at kept = budget can do in a lesson, exhaustively: not offered,
kept and play continues, kept and the item ends failed, kept and the item ends graded on its
state, refused and counted, refused and not counted. Exclude or keep each with a source. That
includes whether the cap is a pass criterion in a lesson. Pair each survivor with the test forms
that keep 2.5's offers equal, and take A4's exit on what is left.

### B2. The test leg's observations differ by option, so "the test alone would select U3" is not derived

**Where.** 4d, *Test*: "On the observations, marks come from the log (2.7), so a withdrawn wrong
commit still marks its unit wrong, and `blame.ts` reads the same failure under every option. On
time, U3 is cheapest. So the test alone would select U3 (A4's second exit for that leg)." 4e:
"With it, the lesson leg may stop tying, and then the test's time difference can decide."

**The defect.**
- `outcomeOf` reads the log only on a failed gate. On a pass it marks every component right
  (`blame.ts`: "a passed gate observes success on every unit of K(node)"). A wrong commit
  withdrawn under U2 and followed by the right one gives a passing state. The withdrawn mark is
  then never read. Check 3 measured this: 179 of 179 such runs pass under U2, with every
  component observed right.
- Under U3 the same player cannot withdraw the slip. The right commit at the same step takes a
  slot. Under F1 the last step then has none, which is the case 3c itself names ("a test's slip
  that uses the last slot leaves the remaining units unobserved"). Check 3: 172 of 179 such runs
  fail, with a unit marked wrong and components unobserved.
- So the test's options differ in what `blame.ts` observes, not only in time. In note 42's class,
  an encoded unit that slips is the channel's unsound mode. U3 then records a failure that U2 lets
  the player correct, so on observations the difference favours U2. The note names observations
  as one of the test's three paths and asserts they are equal. The measurement shows they are
  not. The leg is then a comparison of U3's time against U2's observations, which A4 has not
  evaluated. It is not A4's second exit on time.
- It matters beyond this leg. 4e says that once the lesson leg stops tying, "the test's time
  difference can decide". That is a result the next round would carry forward.

**Against.** `docs/research-asks.md` A4 (each option's value, and "whether the options differ");
note 46 R3; `game/src/core/blame.ts`; the note's own 3c.

**For a pass.** Evaluate the test's options on the observations as `blame.ts` makes them, on the
runs where they differ: a slip, then a correction. Then take the exit that follows. That is A4's
second exit if the update the observations feed decides it, A5 if the comparison stays open, or
A2 for a missing input. Restate 4e to match.

## Editorial

- **E1. 3e cites a row that no longer exists.** 3e: "A failed submission in a lesson names the
  unmet requirement and leaves the item open (2.5's submission row)." Round 5 removed 2.5's table.
  The lesson's retry now rests on the decision's clause, as feedback after the submit act, which
  2.5's first bullet states. Review 8 B5 asked the note to say so. Cite that bullet.
- **E2. Note 68 says the opposite of 2.5 about brainstorm 07 §5.** 2.5: "No decision adopts §5".
  Note 68's question: "In a lesson the session refuses a wrong commit with its reason and lets the
  player try again (brainstorm 07 §5, adopted by note 25)". The 2026-11-24 decision that adopts
  note 25 points to brainstorm 07 §9, not §5. I found no adoption of §5 in note 25's text. So 2.5
  is right, but the conflict lives in note 68 (CLAUDE.md, "How to settle an open question" step
  2). Record it there or in 2.5. The session's header ("The mode changes only what happens after
  a commit (brainstorm 07 §5)") and `submitted`'s comment cite §5 too. Hand them on to the session
  owner.
- **E3. The durations tool prices a bound the note now calls settled otherwise.** Rule 3 gives
  `cap.kept_at_commit` the meaning `budget`. `durations.py` prices `kept = budget + 1` "while
  theory 110 §4a leaves open whether the first commit past budget is kept and ends the item"
  (docstring, and the comment at `kept = budget + 1`). 4a now says it is settled. H stays an upper
  bound, but the tool's "exact by search" is one commit high, and it cites a §4a that now says the
  opposite. Hand it on to the durations builder in `procedure/owners.json`, after B1.
- **E4. Small inaccuracies.**
  - 3c: "The module still offers the move after a commit (round 4, reader A B1, measured on all 15
    hand-written items)." After the right commit, 4 of the 15 offer a further commit: the
    rectangle stubs. The other 11 offer nothing (review 8's check 1; check 1 here). The exclusion
    holds on those 4. Say 4.
  - 4c, U2: "(u ≥ 1; per directed step in a guided walk)". The guide now takes U3 (4d), so the
    clause describes an option the guide no longer weighs. Drop it or mark it as round 4's.

## Handed on

- **Durations builder.** E3: after B1 settles the cap's form, `_test_max`'s `budget + 1` and its
  comment follow it.
- **Session owner.** E2: the header and `submitted`'s comment cite brainstorm 07 §5, which no
  decision adopts. F1 at commit, the finite-budget refusal (rule 4), rule 6's Done and the guide's
  `cap.undo.guide = 0` are not in `session.ts` yet. That is expected until the rule is adopted.

## Earlier rounds' findings

| Finding | Status at `9c075b34` |
|---|---|
| Review 7 B1 (F2 carried to every mode; the split form unlisted; F2's lesson effect) | In part. 3c now derives the form per mode, lists the split and excludes it by 2.5, and evaluates F2 in a lesson against the 2026-11-23 decision. The list is still incomplete (B1). |
| Review 7 B2 (test and guide ties use laws outside the class) | Guide: resolved. The two walks are separated, and the worked example's reading is stated and named in "What would change it". Test: evaluated in the class now, but its observation claim is false as measured (B2). |
| Review 7 B3 (the field and the durations tool price different forms) | In part. The field now means `budget`. Durations was since moved to `budget + 1`, citing 4a as open (E3), and 4a's settlement rests on B1. |
| Review 7 E1 (U1 called dominated) | Resolved: U1 is in the lesson tie with a law. |
| Review 7 E2 (4a names no exit) | Superseded by 4a's settlement. It returns with B1. |
| Review 7 E3 (an ended guide and rule 6) | Resolved: 3e and rule 6 put an ended item outside rule 6. |
| Review 7 E4 (68 §5's range) | Resolved: cited, with the reason the undo laws lie inside it. |
| Review 7 E5 (round-3 header; index row) | Resolved in `9c075b34`. |
| Review 8 B1 (per-mode forms; uniform F2 ends passing lessons) | In part. The per-mode derivation is made, and F2's lesson effect is recorded. The form review 8 B1 named is not listed (B1). |
| Review 8 B2 (the test tie used laws outside the class) | In part. The tie is withdrawn, and the test is evaluated in the class. Its observation leg is wrong (B2). |
| Review 8 B3 (U1's exclusion) | Resolved. |
| Review 8 B4 (4a takes no exit) | Superseded by 4a's settlement. It returns with B1. |
| Review 8 B5 (2.5 rests on an unadopted brainstorm) | Resolved: 2.5 is read from the decision alone, and the guide is addressed. Leftovers are E1 and E2. |
| Review 8 E1 (round-3 header) | Resolved. |
| Review 8 E2 (side fixes that change the rule) | Resolved for this round: the side commit holds only the header and the index row. |
| Review 8 E3 (3e's hand-on and the guide) | Resolved. |
| Review 8 E4 (the guide runs in two places) | Resolved: 4d names both walks. |
| Review 8, handed on (durations counts refused commits as acts) | Durations has since changed. See E3 for what it now cites. |
