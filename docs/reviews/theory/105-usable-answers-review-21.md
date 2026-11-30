# Theory review 21 of note 105: what makes every answer to a research ask usable (round 11, reader A)

- **Reviewer:** thread "Review note 105 round 11 (reviewer A)", reader A of round 11 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 21: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 11 at `13f32ffe`
  (method (a) of note 103 R2, after round 10's method (b)). The one commit moves R6 to
  [note 111](../../theory/111-a4-comparison-exits-resolution.md), makes note 109 a sub-question of
  111, rewrites R8 brief 5 (readers check D4 and D5), drops R6's switch and held cases from R7's
  exit list, and rewrites §4's list, R5 (b)'s last sentence, §6's R6 row and "Mechanically", §7's
  `research-asks.md` item, §8, the status line and the index rows of 105, 109 and 111.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A4's text and three exits, A6's not-determined row);
    `procedure/ask.py`; every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2 and 11 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked" and 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - notes 46 (R3), 68, 95 (§4), 103 (R2, R3) and 107 (R1);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 (§§3 to 5) with its drafts;
  - reviews 1 to 20 of note 105, finding by finding; note 111 §1's list of open findings.
- **Method.** [`105-usable-answers-review-21-check.py`](105-usable-answers-review-21-check.py)
  (same directory; reads git objects only) prints every quote below, lists each use of "reading"
  in note 105, computes the two-context table of B1, and lists the steps each stored draft reached.

## Question

Does anything left in note 105 depend on R6, through its counts, claims, §5 and §6 case results or
§7 migrations? Are the findings of reviews 1 to 20 resolved in 105, or carried correctly to
note 111?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**: no stored draft reaches A5, so brief 5's D4 test
  applies to none today (check item 2). It is the one place where 105 still depends on R6.
- **E1 to E4** are editorial. None changes an act on a stored case.
- **H1 to H3** are handed on. They are defects in note 111, note 109 and note 104 that the move
  created, not findings on 105's question.

Apart from B1, nothing left in 105 depends on R6. §1's counts and classes, §4's figures, R1 to R5's
and R7's case results, §6's rows other than brief 5's, and §7's migrations other than "A4's pairs"
(E4) read the same with R6 removed.

## Blocking finding

**B1. Brief 5's D4 test, "dominated by another option (at least as good on every reading, better
on one)", uses R6's definitions, which have left the note. In 105's remaining text "reading" means
a reading of a source, which R3 sends to A2's exit. So the test has no stated meaning, and two
readers can return different verdicts on the same draft. This reopens what reviews 4 S4, 13 B1,
13 E2, 15 B1, 17 B1, 18 B3 and 18 E2 fixed inside R6. No live instance.**

- **What round 11 says** (check item 1). Brief 5: "Check that the not-determined row's option is
  neither excluded by a constraint row nor dominated by another option (at least as good on every
  reading, better on one) (D4). Either finding fails the ask". It also keeps "that no learner range
  was entered as readings".
- **What "reading" means in 105 now.** Every other use is a reading of a source or of an option:
  - R3: "two readings of the sources give different values, the term is a pending input: A2's
    exit". §6: "'act' has two readings: A2's exit". §7: "where the sources give one reading; two
    readings go to A2's exit". Brief 1: "Find two readings of the input sources".
  - M2's "two of five named readings compared" are options, not states.
  - `research-asks.md` A4 has no such term (check item 1).
  Read this way, A4 sees one reading after R3, and "at least as good on every reading, better on
  one" says only "at least as good and better", without saying on what.
- **Where round 10 defined it.** R6's "Readings" (values of uncertain inputs within a sourced
  range, learner ranges excluded) and "Coordinates" (each objective row, each context of a
  per-context row, each operating-point instance), and "At one reading" (Pareto over coordinates,
  or a sourced order). Round 10's brief 5 then asked readers to check "that each objective row was
  entered in the form it states (per context or aggregated), operating-point instances as
  coordinates unless an input row aggregates them, and rows combined by Pareto or by a sourced
  order". Round 11 moved the definitions to note 111 and dropped that clause, but kept a test that
  needs it.
- **Two readers, two verdicts** (check item 1). Take a per-context row (note 104's `fidelity` is
  one) and two contexts: the not-determined row's option S = (1, 3), another option X = (3, 2),
  one input reading.
  - A reader who compares context by context, as round 10's coordinates did: X does not dominate S.
    No D4 finding.
  - A reader who compares the row's total: X is ahead, 5 against 4. D4 finding, and the ask fails.
  Brief 5 does not say which. The same split occurs between the simplest instance and the
  operating point, both of which A4 evaluates, and between objective rows (Pareto against a
  strict gain on each, review 17 B1 and 18 B1).
- **Why this is blocking.** R8 is the step that replaces R6 for D4: §6 says 102's row "is R8 brief
  5's D4 finding", and the R6 placeholder says "D4 and D5 are then found by readers". A test that
  two readers apply differently fails the clarity standard 105 sets for asks (§3 item 1), and the
  verdict it gives decides whether an ask is sent. On 102 itself both readings agree, because 102's
  A4 states "dominated by option 2" outright, and no stored draft reaches A5. W1 still counts it:
  the brief quantifies over every ask that reaches A6.
- **For a pass:** state the D4 test in brief 5 in terms 105 or `research-asks.md` defines, without
  "reading". For example: another option is at least as good on everything A4 records for both
  (each objective row; each context of a row stated per context; each operating-point instance;
  each value of an input left at a sourced range) and better on one, rows being combined only as
  an input row orders them. That is round 10's Pareto, which needs no convention, and it errs
  toward sending rather than failing. Replace "entered as readings" with "entered other than as
  note 46 R3 and the note applying it state". Restore round 10's clause on the form of each row
  that the test reads. Note 111 can still replace this when it is adopted.

## Editorial (no change to an act on a stored case)

- **E1. "R1 to R5, R7 and R8 held from round 2 on" is false** (check item 3). Round 3 failed on R5
  (d) (reviews 5 F1 and 6 F2) and on R7 (5 F3 and 6 F3). Round 4 failed on R7's migration (7 F2
  and 8 F3). The last blocking finding outside R6 was in round 4, so they held from round 5 on.
  Round 2 (reviews 3 and 4) also failed on R6 (3 S5, 4 F1), so "from 3 to 10" understates it. The
  conclusion, that R6 was the rule that kept failing, stands. The same sentence is in note 111's
  "Why it is its own note".
- **E2. R5 (b) amends A4, and neither list of amended steps says so** (check item 4). "A family
  names its parameter and range; A4 evaluates it over the range by a stated argument." A4 today
  asks for "one part per option" and says nothing on families. The status line lists only "A4's
  2026-11-30 sentence", and §7's `research-asks.md` item lists A4 only for that sentence and gives
  "A4's exits" to note 111. Add R5 (b)'s sentence to both lists. Note 111's **Governs:** line names
  "A4 comparison and exits", so say which of the two notes owns the family sentence.
- **E3. After a D4 finding, nothing records that the decision waits** (check item 5). Brief 5 says
  "what follows a D4 finding is note 111's". Under the A4 and A6 that 105 leaves in force, the
  author cannot repair a D4 draft: A6 maps "not determined" to the status quo, and A4 has no switch.
  So the ask is held until note 111 is adopted. Note 111 does not mention brief 5 or a draft
  waiting on it. Say in brief 5 or the R6 placeholder that a draft failed on D4 stays committed
  (R7) and that the status quo keeps running until note 111 is adopted. Have note 111 list such
  drafts as waiting on it.
- **E4. §7's "A4's pairs" is R6's** (check item 6). "Their author is told which steps change (A1's
  components, A4's pairs)." Round 11's A4 has no pairs. What changes for those drafts in 105 is
  A1's components and R5 (c)'s mixed settings as options. Say that, or drop "A4's pairs".

## Handed on (the move's defects outside 105)

- **H1. Note 111 relies on R7 for saves that R7 no longer makes** (check item 7). Round 11 struck
  "or at R6's switch or held case" from R7, which is right for 105. Note 111 still says case 4's
  "draft saved (R7)", case 5's "The draft is saved (R7)", and "It saves the draft at the first,
  second, switch and held cases (R7)". So review 18 E6 and review 14 E6 are open again for 111.
  Note 111 should say it amends R7's exit list when it is adopted, and add R7 to its
  **Governs:** line.
- **H2. Note 111's residual cites brief 5 items that round 11 removed.** "R8's readers check them
  (brief 5)" covers pair kinds, uncertain inputs against coordinates, and each row's form. None of
  these is in brief 5 now. If B1's fix restores the form clause, part of this returns. Otherwise
  111 should say it amends brief 5.
- **H3. Stale pointers to note 105 and R6.**
  - Note 109 §3: "This is the route R6 case 5 takes first". §4: "the ask is built when note 105 is
    adopted, and R6 case 5 changes when this note is settled". Both now mean note 111.
  - Note 104 §5 hands the unattained supremum (its review 5 S5) to "the research-asks
    construction …, which is being amended by note 105". A4's exits are now note 111's. 111's
    starting text covers the case (an unbounded family takes the first exit), but 104's pointer
    should name 111.

## Earlier rounds' findings, one by one

"→ 111" means the finding is on R6 and note 111 carries it. "Reopened (B1)" means round 11's brief
5 brings it back into 105.

| Review | Finding | Subject | At round 11 |
|---|---|---|---|
| 1 | F1, F2, F3, F5; S1 to S3 | M2's counts, M3's evidence, round 1's R1 to R5 | Resolved (reviews 3 to 6). Round 11 changed none of the text |
| 1 | F4 | round 1's R4 on a beaten status quo | Resolved in round 2. The lineage is R6 → 111 |
| 2 | F1 to F3, F5, F6; S1 to S3 | R1's derivation, M2, R5's mechanism, D3, M3 | Resolved (reviews 3 to 6). Unchanged |
| 2 | F4 | the restart's status quo | Resolved in round 2. Lineage → 111 |
| 3 | F1 to F4; S1 to S3 | R5 (d), R1's table, R2's quotes, D1's live texts, M2, §4, index row | Resolved. R5's "What it cannot refuse", §4's script, §7's "What D1 corrects", and the status line and index row now agree |
| 3 | F5 | R7 on A2 and first-exit drafts | Resolved (R7's exit list) |
| 3 | S4 | a family as one option or many | R5 (b)'s argument holds in 105. The kinds → 111 (19 B2, 20 B4). See E2 |
| 3 | S5 | the first exit's restart keeps a beaten status quo | Open → 111 (§1, through 20 B2). Correctly carried |
| 4 | F1 | the not-determined row on a beaten status quo (D4) | In 105 by brief 5's reader check, which needs B1's fix. The rule → 111 |
| 4 | F2 to F5; S1 to S3, S5, S6; W1 | R7 and A2 exits, R1's table, R5 (d), D1's texts, M2, §4, the 18 notes, 104 r4 | Resolved. "Other than this one" is in M2; 104 r4 F1 to F3 are in M2 |
| 4 | S4 | "reading" undefined | **Reopened (B1)** |
| 5, 6 | 5 F1, 6 F2 | R5 (d)'s instance-name refusal | Resolved (R5's "What it cannot refuse", brief 4) |
| 5, 6 | 5 F3, 6 F3 | R7's migration; the deletion gate | Resolved (§7's three drafts; "No gate refuses a deletion") |
| 5, 6 | 5 F2, 6 F1 | R6's opposite treatment of a beaten status quo | → 111 (reopened in 20 B1, B2). Correctly carried |
| 5, 6 | 5 S1 to S4, S6, S7; 6 S1 to S3, S5 | R1's counts, A7's domain, Regrades, R7's scope, R2 on data, A1's row, 104 r4 F2 | Resolved. §7's correction is "written by hand"; R2 refuses a data file; R1 asks for at least one row |
| 5, 6 | 5 S5, 6 S4 | R6's parenthesis on an excluded status quo | → 111 (20 B2) |
| 7, 8 | 7 F2, 8 F3 | `carry-learning-cost` and the third A2 draft | Resolved (§1, §7) |
| 7, 8 | 7 F1, 8 F1, 8 F2; 7 S1 to S3, 8 S1 | minimax regret, ties, case 1's example, "third exit", strictness | → 111. Moot there (no minimax), or handled by its starting text |
| 7, 8 | 7 S4, 8 S2 to S4 | R7's removal, record, refusals; R5 (d)'s brief | Resolved (R7's residual, brief 4) |
| 9, 10 | 9 F1 to F3, 10 F1 to F3; 9 S1, S3, 10 S1, S3, S4 | R6's learner minimax, three or more classes, "at the operating point", routes | → 111 (case 5, case 1). 10 F2's route → 109 (20 B3). Correctly carried |
| 9, 10 | 9 S2, 10 S2 | `puzzle-set-standard`'s owner | Resolved (§7) |
| 11, 12 | 11 B1, 12 F1 to F3; 11 E1 to E4, 12 S1, S2, S4 | R6's held case, waiting on a note in flight, note 68, regret sets | → 111 and 109 (§2 item 5). Correctly carried |
| 11, 13, 14, 16 | 11 E5, 13 E4, 14 E5, 16 E4 | A5's and A6's several-unknown sentences | → 111, whose **Governs:** names them. In 105 they stand as written, so their premise ("one unknown per ask") no longer applies here |
| 12, 13, 14, 16 | 12 S3, 13 E3, 14 E4, 16 E5 | `puzzle-set-standard`'s references, note 95 §4 | Resolved (§7) |
| 13, 14 | 13 B1, 13 B2, 14 B1 | weak dominance; "better" across contexts | → 111. **Reopened (B1)** for brief 5's test |
| 13, 14 | 13 E2, 14 E3 | a learner range as a reading | → 111. **Reopened (B1)** in brief 5's wording |
| 13, 14 | 14 B2 | R5 (b) sends families to R6 | R5 (b) now says "by a stated argument". The kinds → 111. See E2 |
| 13, 14 | 13 E1, E5; 14 E1, E2 | exclusion class, the research note's product, case 4 against the second exit, measured instances | → 111 |
| 14 | E6 | R6's refusals as saving exits | → 111. Open there again (H1) |
| 15, 16 | 15 B1, 16 B2 | contexts as readings | → 111. **Reopened (B1)** |
| 15, 16 | 15 B2, 15 B3, 16 B1, 16 B3; 15 E1, E2, 16 E1 to E3 | infinite families, a kept dominated status quo, the tool's first exit | → 111 (20 B1, B2, B4). Correctly carried |
| 15 | E3 | §7's route for several quantities | Moot: round 11 struck that §7 text |
| 15 | E4 | note 103 R3's two commits | Resolved for its round. Round 11 has one commit and carries no side items |
| 17, 18 | 17 B1, 18 B1 | Pareto across rows | → 111. **Reopened (B1)** |
| 17, 18 | 17 B2 to B4, 18 B2, 18 B4; 17 E1, E2, 18 E1, E3 to E5 | unseparated kinds, an excluded status quo, family kinds, the held route | → 111 (19 B1, B2; 20 B3, B4). Correctly carried. §6's R6 row now claims no act, so 17 E1 is resolved in 105 |
| 18 | B3 | several operating-point instances | → 111 (19 E1, 20 E1). **Reopened (B1)** for brief 5 |
| 18 | E2 | brief 5 names each row's form | **Reopened (B1)**: round 11 dropped the clause |
| 18 | E6 | case 4's record (R7) | → 111. Open there again (H1) |
| 19 | B1, B2, E1 to E4 | R6 | → 111 §1. Correctly carried |
| 20 | B1 to B4, E1 to E4 | R6 and note 109 | → 111 §1. Correctly carried. 20 B1, B2 and B3 also carry 5 F2, 6 F1, 10 F2, 15 B3 and 16 B1, which 111 does not name (note 109 does) |

## Checked (holds)

- **§1.** M1 to M3's counts and classes do not use R6. M3's "102 D4: no" still holds: no parser
  refuses D4, and brief 5 is a reader's check.
- **§4.** The list "(R2, R4, R5; note 111 for A4's exit)" is right. The figures (586, 348, 172
  sections; 11 and 34 units) are unchanged.
- **R1 to R5** are unchanged from round 10 apart from R5 (b)'s last clause (E2). Their case
  results on 102, note 100, note 101 and note 104 stand as reviews 19 and 20 recorded.
- **R3 and A4's 2026-11-30 sentence.** R3's "the ask goes only for a comparison A4 cannot separate
  after a recorded attempt" fits A4's third exit as written. §7's amended sentence sends two
  readings of a source to A2's exit, consistent with R3.
- **R7.** Its exits (A2's, A3's and A5's to A2, A4's, A6's) all exist in `research-asks.md`
  (A6's: "do not send the ask"). The three migrations in §7 do not depend on R6.
- **R8.** Briefs 1 to 4 and the mechanism do not use R6.
- **§6.** The R6 row stops 102 at R3's A2 exit, as R3's row says, and claims no act.
  "Mechanically" names 102's D4 as brief 5's finding. 102's A4 says "dominated by option 2"
  outright, so that holds under either reading of B1's test.
- **Stored drafts** (check item 2). None reached A5. Round 11 changes no exit a stored draft holds.
  The exits that 20 B1 and B2 question (`pick-reading`, `pick-star-ports`, `lesson-refusal-cap`)
  are A4's, now note 111's.
- **Index rows.** 105's status line and index row list the same steps. 109's and 111's rows match
  their status lines. The next free number is 112.
- **Method.** Note 103 R2's alternation holds: round 10 used (b), round 11 uses (a). Round 11 has
  one commit, a defect fix with no side items (note 103 R3).
