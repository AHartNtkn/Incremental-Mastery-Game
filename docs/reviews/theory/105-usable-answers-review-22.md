# Theory review 22 of note 105: what makes every answer to a research ask usable (round 11, reader B)

- **Reviewer:** thread "Review note 105 round 11 (reviewer B)", reader B of round 11 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 22: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 21).
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 11 at `13f32ffe`
  (method (a) of note 103 R2): R6 moved to [note 111](../../theory/111-a4-comparison-exits-resolution.md),
  note 109's references moved to note 111, and R8 brief 5 rewritten to check D4 and D5. Note 111
  and the changed lines of note 109 were read for what they carry from note 105.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A4's exits, A5's "One quantity each", A6's several-unknown
    sentence and not-determined row); `procedure/ask.py` (its A4, A5 and A6 parsers and `render`);
    every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2 and 11 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked" and 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - notes 46, 68, 95, 103 (R2, R3) and 107;
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 with its drafts;
  - reviews 1 to 20 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-22-check.py`](105-usable-answers-review-22-check.py)
  (same directory; reads git objects only) prints every quote below, lists the furthest step of
  each stored draft, and counts the outcome rows that `ask.py` builds for three pairwise
  unseparated options. I read round 11's diff against round 10 (`eb466178`) line by line for
  anything that still rests on R6.

## Question

With R6 moved to note 111, does anything left in note 105 still depend on it, through its counts,
claims, §5 and §6 case results, or §7 migrations? Are the findings of reviews 1 to 20 resolved,
and are those that concern R6 alone carried correctly to note 111?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**: no stored draft reaches A5. It is a dependency on
  R6 that round 11 left in note 105, and it reopens review 11 E5 and the thread through reviews
  13 E4, 14 E5, 15 E3 and 16 E4.
- **B2** is blocking, with **no live instance**. It is a dependency on R6's definitions, and it
  reopens review 4 S4 and review 18 E2 in brief 5.
- **E1 to E5** are editorial. None changes an act on a stored case.

Everything else in note 105 stands without R6 (see "Checked (holds)"). Note 111 carries every
open R6 finding of reviews 19 and 20, with one omission (E4).

The findings with no live instance are on inputs the rules reach in ordinary use, so W1 counts
them: "An input the tool's own rules reach from a state ordinary use produces counts as ordinary
use".

## Blocking findings

**B1. R8 brief 4 assumes one unknown per ask, but round 11 keeps A5's and A6's several-unknown
sentences. R5 (c) makes several-unknown tables the usual result. Each such table either fails
brief 4 with no exit, or passes and puts the not-determined act on an option that an answer beats
(D4 by combination). Round 10's §7 sentence that settled this is in neither note 105 nor note 111.
No live instance.**

- **What round 11 keeps** (check item 1).
  - research-asks.md A5: "'Exists, is finite and is attained' is three unknowns, ordered by which
    options depend on them". A6: "With several unknowns, the rows follow A5's order", and
    "Not determined" maps to the status quo.
  - `ask.py` A5 requires "exactly one unknown per unseparated comparison", A6 requires that "each
    side of [the unknown]'s cut selects one of its compared options", and `render` writes each
    unknown's not-determined row as the status quo.
  - R6's replacement says note 105 "does not change A4's exits, A5's and A6's several-unknown
    sentences, or A6's not-determined row", and §7 says they "are note 111's".
- **What note 105 still assumes.**
  - Brief 4, unchanged from round 10, has readers check "for each cell, that its action follows
    from the cell's value alone, over the whole scope of what it selects".
  - Round 10 could ask that because its R6 case 3 built "one unknown for the pair", and its §7
    struck both sentences: "since an ask has one unknown: a comparison that turns on several facts
    about one setting … is carried as one indicator whose proposition P conjoins them (R4); a pair
    split by R5 (c) into components whose mixed settings give more than two undominated classes is
    held under R6 case 5". That sentence answered review 11 E5 (open through 13 E4 and 14 E5;
    reworded after 15 E3 and 16 E4).
  - Round 11 removed the sentence. It is not in note 105, and it is not in note 111 (check item 1).
    Note 111's **Governs:** line names "A5's and A6's several-unknown sentences", but its text says
    nothing about them, and neither "conjoins" nor the R5 (c) route is in it.
- **R5 (c) makes the case usual.** R5 (c) splits any extra difference "by adding the mixed
  settings as options, so that A4 compares them". Review 11 B1 showed that a decision with two
  open components then has four settings, which can all be undominated. Under the A4 that round
  11 keeps, "Some options remain unseparated. Go on to A5", with one unknown per pair.
- **What happens then.** Take three pairwise unseparated options S (status quo), X and Y, with
  one unknown per pair, rows as `ask.py` builds them (check item 1).
  - The rows disagree in 23 of the 27 answer combinations.
  - In 9 of them, a not-determined row selects S while a determined row shows S beaten. That is
    review 9 F2's count, and it is §1's class D4.
  - Brief 5's D4 check does not catch them. It checks whether the not-determined row's option is
    "excluded … nor dominated by another option" in A4, and here S is undominated in A4.
  - Brief 4 does catch them if a reader applies it as written. A cell "X beats S" selects X, but
    X is not the act when Y beats X. That holds for 6 of the 18 (true order, pair) cases. So every
    table with more than two options fails brief 4. So does every table ordered by A5's "exists,
    finite, attained", where a later unknown's act depends on an earlier one's value.
  - A failing review then has no exit. The A4 that round 11 keeps has no held case, and R6's case
    5 is in note 111, which is not adopted.
- **So** adopting note 105 alone either sends tables that carry D4 by combination, which the note
  exists to remove, or stops them at review with nothing saying what happens next. Both outcomes
  rest on round 10's one-unknown premise, which round 11 moved out.
- **For a pass**, do one of these:
  - Keep round 10's strike in note 105. An ask has one unknown, several facts about one setting
    are one conjoined indicator (R4), and a decision with more than two unseparated options
    builds no ask until note 111 is adopted. Say what then runs, the status quo, and save the
    draft (R7).
  - Or move the strike and the route into note 111's text, with this as an open finding, and say
    in note 105 that until note 111 is adopted, an A4 with more than two unseparated options, or
    a pair that needs several unknowns, builds no ask.
  - Either way, state brief 4 for the tables that can then reach it.

**B2. Brief 5's D4 test and its learner-range check use "reading" in R6's sense, which note 105
no longer defines. Note 105 itself uses the word for two readings of a source text, which R3 sends
to A2's exit. Brief 5 also no longer says how rows and contexts combine. No live instance.**

- **What brief 5 says** (check item 2): "dominated by another option (at least as good on every
  reading, better on one) (D4). Either finding fails the ask", and "that no learner range was
  entered as readings".
- **What "reading" means in note 105 now.**
  - R3: "two readings of the sources give different values, the term is a pending input: A2's
    exit". Brief 1 uses the same sense ("two readings of the input sources"), and so does §7's
    amended A4 sentence ("where the sources give one reading").
  - §3 item 2 uses it for states of nature ("beats on every reading").
  - The definition brief 5 needs, "A reading is a value of each input that is still uncertain,
    within its sourced range … A range of a quantity describing learners is not a reading", is
    now only in note 111 (check item 2), which is in flight.
- **Why it matters.** Under note 105's own sense, an ask that reaches brief 5 has passed R3 with
  one reading. "At least as good on every reading, better on one" then means better at that one
  reading. The test then says nothing about an uncertain input's range (note 96's d), which is
  where round 10 placed the pairs an ask can separate. "Entered as readings" has no meaning in
  note 105 at all.
- **How coordinates combine.** At one reading, "better" across several objective rows, contexts
  of a per-context row (note 104's `fidelity`) or several operating-point instances is not
  defined. Round 10's brief 5 had readers check "that each objective row was entered in the form
  it states (per context or aggregated) … and rows combined by Pareto or by a sourced order". That
  was review 18 E2's fix (after 16 B2), and round 11 dropped it. Two readers can then disagree on
  whether a status quo is dominated, as reviews 13 B1 and 17 B1 showed for R6, and the outcome of
  a D4 finding is a failed ask.
- **This reopens** review 4 S4 ("does not define a 'reading'. R3 sends two readings of the sources
  to A2's exit, so A4 should see only one") inside brief 5, and review 18 E2.
- **On the record.** 102's D4 is clear under any of these senses, because option 2 accepts every
  act S accepts. No other stored draft reaches an ask. So the finding changes no act on a stored
  case, but it is the only D4 guard note 105 keeps.
- **For a pass:** state in brief 5 itself what "dominated" means without leaning on note 111.
  That is: at least as good at every value of each uncertain input within its sourced range, and
  on every objective row, context and operating-point instance, unless an input row sources an
  aggregate or an order; and better at one. Say how a learner range enters (note 46 R3 and the
  note applying it). Keep "reading" for one sense in note 105, or name the two.

## Earlier rounds' findings

I took the resolution of each finding from reviews 17 to 20, which record reviews 1 to 18, and
checked again every finding whose resolving text round 11 changed (R5 (b), R7's rule, brief 5, §4,
§6, §7).

- **Findings on R6 alone, carried to note 111.**
  - Open, and listed in note 111 §1: reviews 19 B1, B2, E1 to E3, the first half of E4; 20 B1 to
    B4 and E1 to E4; and reviews 3 S5 and 5 S5 through 20 B2. They are correctly carried.
  - Resolved in the round-10 text, which note 111 takes as its starting text: 1 F4; 2 F4; 3 S4;
    4 F1; 5 F2, S5; 6 F1, S4; 7 F1, S1 to S3; 8 F1, F2, S1; 9 F1, F2, F3, S1, S3; 10 F1 to F3, S1,
    S3, S4; 11 B1 (its R6 part), E1 to E4; 12 F1 to F3, S1, S2, S4; 13 B1, B2, E1, E2, E5; 14 B1,
    E1 to E3, E6; 15 B1 to B3, E1, E2; 16 B1 to B3, E1 to E3; 17 B1 to B4, E1, E2; 18 B1 to B4,
    E1, E3 to E6. Note 111 lists only reviews 19 and 20 as open. It points at reviews 5 to 20 of
    note 105 as its history, so its readers can check that its next round keeps these resolved.
  - Not carried: review 19 E4's second half ("'The question' lists 'more than two undominated
    classes, pairwise unseparated' … Say that it is outside note 109's question"). See E4.
- **Findings that are not R6's alone, reopened by round 11.**
  - Review 11 E5, and 13 E4, 14 E5, 15 E3 and 16 E4 after it, on A5's and A6's several-unknown
    sentences: reopened (B1). Review 11 B1's R5 (c) half is reopened with it.
  - Review 4 S4 (what a "reading" is) and review 18 E2 (the objective's form in brief 5):
    reopened in brief 5 (B2).
- **Findings on R1 to R5, R7, R8 and §§1 to 4, 7 otherwise** stay resolved: 1 F1 to F3, F5, S1 to
  S3; 2 F1 to F3, F5, F6, S1 to S3; 3 F1 to F5, S1 to S3; 4 F2 to F5, S1 to S3, S5, S6; 5 F1, F3,
  S1 to S4, S6, S7; 6 F2, F3, S1 to S3, S5; 7 F2, S4; 8 F3, S2 to S4; 9 S2; 10 S2; 12 S3; 13 E3;
  14 B2 (R5 (b) now says "by a stated argument", and brief 5 checks it); 14 E4; 16 E5. Round 11
  did not touch their text, apart from dropping R6 references from R5 (b) and R7.

## Checked (holds)

- **§1's counts and classes** (M1 to M3) cite no R6 text and are unchanged. M3's row "The
  not-determined row on a beaten option | 102 D4 | no" is now answered by brief 5, as R6's
  replacement says.
- **§4** now reads "(R2, R4, R5; note 111 for A4's exit)". The R1 counts (11 and 34 units) do not
  use R6.
- **R1 to R4** are unchanged. R3's "A4 must try the derivation first; the ask goes only for a
  comparison A4 cannot separate after a recorded attempt" fits the A4 that round 11 keeps.
- **R5.** (a), (c), (d) and the mechanism do not use R6 (but see B1 on what (c) leads to).
  (b)'s "by a stated argument" is self-contained (see E2).
- **R7.** Its exit list, "(A2's, A3's and A5's exits to A2, A4's, A6's)", matches the A4 that round
  11 keeps. Its first and second exits save today (`ask.py` A4 parser). On the cases it is
  unchanged.
- **R8** apart from briefs 4 and 5: the rule, the Why and the mechanism do not use R6.
- **§6 on 102.** R1 lists the resolution of 38 §3, R2 sends rule 1 whole, R3 gives two readings of
  "act" and A2's exit, R4 removes the claims from the cells, R5 (d) behaves as stated, and brief 5
  finds D4 on S, which 102's A4 says option 2 dominates. The quotes from 102, its resolution and
  its grading row are as §1 and §7 give them.
- **§7.** The `puzzle-set-standard` withdrawal, the CLAUDE.md table migration, the D1 correction
  and the kernel files do not use R6. The research-asks.md list now leaves A4's exits, A5's and
  A6's several-unknown sentences and A6's not-determined row to note 111 (but see B1 and E1).
- **The move itself.** Note 111's status line, **Governs:** line and index row name what it takes
  over, and note 109's status line and index row now point at note 111 case 5. The cases that
  round 10's R6 decided (`pick-set-or-ordered`, `pick-fixed-ports`, `pick-star-ports`,
  `pick-reading`, `carrier-per-act`, `regime-l-terminal-value`, `lesson-refusal-cap`) are in note
  111's "On the cases". Note 105 no longer claims an exit for any of them. Each draft's stored A4
  exit stands under the A4 that round 11 keeps (check item 3).
- **Method.** Note 103 R2's alternation holds: round 10 used (b), and round 11 uses (a). Round 11
  is one commit. Its R8 brief 5 change is part of the move, since it replaces what R6 did for D4,
  so it is not a side item under note 103 R3.

## Editorial (no change to an act on a stored case)

- **E1. §7 still tells note 104's author that "A4's pairs" change.** "their author is told which
  steps change (A1's components, A4's pairs)". Note 105 no longer changes A4's pairs; that is note
  111's. Say "A1's components", and leave A4 to note 111's migration.
- **E2. R5 (b) adds to A4, but the status line and §7 do not list it.** "A family names its
  parameter and range; A4 evaluates it over the range by a stated argument." The status line
  governs only "A4's 2026-11-30 sentence", and §7's research-asks.md list names the same. Add A4's
  evaluation of a family to both, or say that the A4 that round 11 keeps already asks for it
  ("one part per option").
- **E3. §6 says 102 "stops at R3's A2 exit before A4".** R3's mechanism prompts at A5 (`terms`),
  and the §6 table marks R3 "prompts". The stop comes by the author's or a reader's judgment: at
  A2 when R1's disposal of note 38 §3 shows the second reading, or at A4 by the amended 2026-11-30
  sentence ("two readings go to A2's exit"). Say that, rather than "before A4". The same holds for
  "Mechanically, R3 stops 102 at A2's exit".
- **E4. Note 109 still names R6, and review 19 E4's second half is not carried.**
  - §3: "This is the route R6 case 5 takes first". §4: "R6 case 5 changes when this note is
    settled". Both should name note 111 case 5. §4's "the ask is built when note 105 is adopted"
    should now also wait for note 111, since the case it governs is note 111's.
  - Review 19 E4 asked that the first position, "more than two undominated classes, pairwise
    unseparated", be marked outside note 109's question. Note 109 still lists it among the
    question's positions, and note 111 §1 does not list the finding.
- **E5. "What follows a D4 finding is note 111's", but note 111 has no entry for it.** Under note
  105 alone, a D4 finding at brief 5 fails the ask. The A4 that round 11 keeps then has no exit
  for a dominated status quo, so the decision stays pending, with the dominated status quo
  running. That is review 20 B2's state, reached through brief 5. Note 111 §1 names neither brief
  5 nor this route (check item 4). Add it there, and say in brief 5 what runs meanwhile, as review
  20 B2 asked for case 1.

## Handed on

None. Every finding is on the text of note 105, note 109 or note 111.
