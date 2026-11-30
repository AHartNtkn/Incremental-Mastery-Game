# Theory review 24 of note 105: what makes every answer to a research ask usable (round 12, reader B)

- **Reviewer:** thread "Review note 105 round 12 (reviewer B)", reader B of round 12 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 24: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 23), and the reviews of note 111.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 12 at `cecd2964`
  (method (b) of note 103 R2): R8 brief 4 now fails a draft with more than one unknown; brief 5
  states its D4 test itself, restores the row-form check, and keeps a D4-failed draft in the tree
  waiting on note 111; and editorial fixes from reviews 21 and 22. The same commit's changes to
  note 111 (§2 cases 3 and 7, the mechanism, the residual, §3) and note 104 §5 were read for what
  they carry from note 105.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A1's exit, A4's three exits, A5's "One quantity each", A6's
    several-unknown sentence and not-determined row); `procedure/ask.py` (its A4 and A5 parsers and
    `save`); every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2 and 11 to 14, its table "Find what governs your task", and its convention
    "Never leave two live versions"; decisions 2026-11-26 "Research asks are constructed, not
    checked" and 2026-11-30 "A question a well-defined question can settle goes to the
    researchers";
  - notes 46 (R3), 68, 95, 103 (R2, R3), 107, 109 and 111; note 15 §7.18 rule 11;
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 with its drafts;
  - reviews 1 to 22 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-24-check.py`](105-usable-answers-review-24-check.py)
  (same directory; reads git objects only) prints every quote below, compares what briefs 4 and 5
  say about a failed draft, checks B2's two-row example against rule 11's order and brief 5's
  test, and lists the furthest step of each stored draft. I read round 12's diff against round 11
  (`13f32ffe`) word by word.

## Question

Do round 12's briefs 4 and 5 stand without R6, so that nothing left in note 105 depends on note
111? Are the findings of reviews 1 to 22 resolved in note 105, or carried correctly to note 111?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**: no stored draft reaches A5. Brief 4 now refuses
  several unknowns. But the text that tells the author to build them stays live in
  `research-asks.md` and `ask.py`, and a draft that brief 4 fails has no record and no next step.
  This is the half of review 22 B1 that round 12 did not answer.
- **B2** is blocking, with **no live instance**. Brief 5's D4 test reads rows by Pareto "with no
  weights". So it does not find a not-determined row that lands on an option ranked below another
  by a sourced order among the objective's rows. Note 15 §7.18 rule 11 states such an order, and
  it governs the pick-law decisions that most stored drafts belong to. This is the half of reviews
  21 B1 and 22 B2 that round 12 did not answer.
- **E1 to E7** are editorial. None changes an act on a stored case.
- **H1** is handed on to note 111.

Beyond B1, nothing in note 105 depends on note 111. Each remaining mention of note 111 (status
line, §4, the R6 heading, briefs 4 and 5, §6's R6 row, §7, §8) is a pointer or a wait. None needs
note 111's text in order to be applied. Brief 5's D4 test is now stated in note 105's own terms
(see "Checked (holds)").

W1 counts findings with no live instance: "An input the tool's own rules reach from a state
ordinary use produces counts as ordinary use". Both blocking findings are on inputs that ordinary
use of the construction reaches.

## Blocking findings

**B1. Brief 4 fails every draft with more than one unknown, but round 12 leaves live the
construction text that tells the author to build one. A draft brief 4 fails has no record and no
next step: unlike brief 5, brief 4 does not keep it in the tree or say it waits. No live
instance.**

- **What round 12 says** (check item 1).
  - Brief 4: "A draft with more than one unknown fails: rows of several unknowns can select
    different options and land on a beaten one (D4), and how A4 leaves at most two options for one
    unknown is note 111's."
  - The R6 heading: "This note does not change A4's exits, A5's and A6's several-unknown
    sentences, or A6's not-determined row: until note 111 is adopted, `research-asks.md` governs
    them as written".
  - §7's item for `research-asks.md` lists what changes and ends "A5's and A6's several-unknown
    sentences … are note 111's".
- **What stays live after adoption.**
  - `research-asks.md` A5: "'Exists, is finite and is attained' is three unknowns, ordered by
    which options depend on them". A6: "With several unknowns, the rows follow A5's order".
  - `ask.py`'s A5 parser asks for "exactly one unknown per unseparated comparison". So A4's third
    exit, "Some options remain unseparated. Go on to A5", builds one unknown for each of several
    pairs, and `render` writes their rows.
  - The guide (A5, A6, the tool) and the refusal (brief 4) are different objects that disagree.
    Adopted, note 105 would leave two live versions of one rule, which CLAUDE.md forbids ("When a
    new rule supersedes old text, strike or banner the old text with a pointer in the same commit.
    Never leave two live versions"). W6 asks for one object that both guides and refuses. Here an
    author who follows the construction exactly builds a draft that two readers must then fail.
- **What happens to the failed draft.** Brief 5 says that a draft failed for D4 "is not sent; it
  stays in the tree … and the note that holds it records that it waits on note 111". Brief 4 says
  only "fails" (check item 1 lists which of the four phrases each brief contains).
  - Under the A4 that note 105 keeps, the author cannot repair such a draft. A4 has no exit for
    more than one unseparated pair, and one unknown cannot select among three options.
  - R7's exit list, "(A2's, A3's and A5's exits to A2, A4's, A6's)", does not include a failed
    reading. So nothing requires the draft to be committed, and nothing says what runs.
  - Review 22 B1 asked for both: "say what then runs, the status quo, and save the draft (R7)", and
    "say in note 105 that until note 111 is adopted, an A4 with more than two unseparated options,
    or a pair that needs several unknowns, builds no ask".
- **What was fixed.** The D4-by-combination route that review 22 B1 found can no longer reach the
  researchers. A table with several unknowns fails brief 4 whatever its rows say. Note 111 §3 now
  carries round 10's one-unknown rule, the conjoined indicator and R5 (c)'s mixed settings.
- **For a pass**, do one of these:
  - Make the hold part of the construction. §7 banners A5's "One quantity each" sentence and A6's
    "With several unknowns" sentence with this: until note 111 is adopted, a decision that needs
    more than one unknown builds no ask. Its draft is saved and committed (R7, with this exit added
    to R7's list), the note records that it waits on note 111, and the status quo runs. `ask.py`'s
    A5 parser then takes that exit for more than one unknown instead of building the rows.
  - Or keep the refusal in brief 4, but give it brief 5's sentence on the failed draft (it stays,
    it waits on note 111, and what runs). Also have §7 banner the two sentences so that they point
    at brief 4.

**B2. Brief 5's D4 test compares rows by Pareto "with no weights between them". A sourced order
among objective rows is not one of its terms. Under such an order, an ask can be sent whose
not-determined row lands on an option the objective ranks below another. That is D4, the class
the test exists to find. Note 15 §7.18 rule 11 is such an order, and it governs the pick-law
decisions. No live instance.**

- **What brief 5 says** (check item 2): dominated "means that another option is at least as good
  on every objective row, at every context of a row stated per context, at every operating-point
  instance, and for every value that A4 leaves open for a fact or a measured input, and better
  somewhere, with no weights between them (D4)".
- **The order a source gives.** Rule 11: "Feasibility first: … Then, in order: … largest minimum
  of e_h over required contexts; smallest maximum of medium commits on an admitted target route;
  smallest maximum of visible sentences; …". This is a lexicographic objective, and the project
  sources it. Stored pick drafts quote it: `pick-reading`'s `evidence` row reads "rule 11 ranks
  builds by their least e" (check item 2). Notes 102 and 104 work in the same decision family.
- **Example** (check item 2). Take two of rule 11's criteria in its order. S has least e 0.40 and
  3 sentences, X has 0.55 and 4. Rule 11 ranks X above S. Under brief 5's test S is not
  dominated, because X is worse on the second row. Say A4 leaves X and a third option Y
  unseparated, with S separated below both. The ask builds one unknown on X against Y, its
  not-determined row maps to S (A6), brief 4 passes the draft, and brief 5 finds no D4. The answer
  "not determined" then keeps S, which the project's own objective ranks below every remaining
  option. That is 102's D4 in its plainest form, where the answer said "Retaining S under that row
  is a prescribed fallback, not a proof that S is optimal".
- **It also splits readers.** Brief 5 asks "that each objective row was entered in the form it
  states". One reader can enter rule 11 as a single row whose form is the order, and finds D4.
  Another enters its criteria as rows, and by "no weights" finds none. The finding decides whether
  the ask is sent. This is the clarity defect that reviews 21 B1 and 22 B2 raised. Round 12 fixed
  it for contexts, but not for an order among rows.
- **The same holds across operating-point instances.** "At every operating-point instance" admits
  no aggregate across them, even one an input row sources. That is the coordinate note 111 records
  as "the input row of any aggregate across operating-point instances". No stored draft has more
  than one operating-point instance, so this half has no instance at all.
- **Both readers of round 11 asked for this.** Review 21: "rows being combined only as an input
  row orders them". Review 22: "unless an input row sources an aggregate or an order".
- **For a pass:** add to brief 5's definition: "where an input row sources an order among
  objective rows, or an aggregate across contexts or operating-point instances, compare in that
  order or by that aggregate; otherwise as above". Pareto without a sourced order stays as it is.
  It needs no convention, and it errs toward sending.

## Earlier rounds' findings

For findings whose text round 12 did not touch, I took the state from reviews 21 and 22, which
record reviews 1 to 20 finding by finding. I checked again every finding whose resolving text
round 12 changed: the status line, the R6 heading, briefs 4 and 5, §6's R6 row, and §7's two
items.

**Reviews 21 and 22 (round 11), one by one.**

| Finding | Subject | At round 12 |
|---|---|---|
| 21 B1 | brief 5's D4 test uses "reading" in R6's sense | Resolved in part. The test no longer uses "reading" and names rows, contexts, instances and open values, so 21's two-context example now gets one verdict (context by context, unless the row is stated aggregated). Open for a sourced order among rows (**B2**) |
| 22 B2 | the same, plus how coordinates combine and how a learner range enters | Resolved in part. The row-form clause is back. A learner range must not be "entered as a set of values to compare over or aggregated by a form its source does not give", which fits note 46 R3 ("a minimax over a declared range"). Open for an order among rows and an aggregate across instances (**B2**). Its last ask, one sense of "reading", is E2 |
| 22 B1 | several unknowns: D4 by combination, or a failure with no exit | Resolved in part. Brief 4 refuses several unknowns, and note 111 §3 carries the one-unknown rule. Open: the construction text stays live, and a failed draft has no record or next step (**B1**) |
| 21 E1 | "held from round 2 on" is false | Resolved in note 105 ("the last blocking finding outside it was in round 4"). Its second half, that "from 3 to 10" leaves out round 2, is open (E5). Note 111 keeps the false sentence (H1) |
| 21 E2, 22 E2 | R5 (b) amends A4, and the lists do not say so | Resolved in the status line and §7. The index row still lacks it (E4). Ownership with note 111: 105 states the argument, 111 extends it to U and closedness. They are consistent |
| 21 E3, 22 E5 | after a D4 finding, nothing records the wait | Resolved in part. Brief 5 keeps the draft and records that it waits on note 111. It does not say what runs (E3). Note 111 does not list such drafts (H1) |
| 21 E4, 22 E1 | §7's "A4's pairs" | Resolved ("A4's evaluation of a family over its range") |
| 22 E3 | §6's "before A4" and "Mechanically" | Resolved in the table row ("R3 prompts at A5 …"). Open in the paragraph below it (E1) |
| 22 E4 | note 109's R6 pointers; 19 E4's second half | Resolved. Note 109 names note 111 throughout, and sets case 7's first position (S undominated and feasible) apart, with A6's act |
| 21 H1 | note 111 relies on saves R7 no longer makes | Resolved in note 111 ("note 105 R7 as §3 extends it"; §3 lists cases 1 to 5 and 7) |
| 21 H2 | note 111's residual cites removed brief 5 items | Resolved ("once §3 adds them to brief 5; until then, brief 5 checks D4 and D5 directly") |
| 21 H3 | stale pointers in notes 109 and 104 | Resolved. Note 104 §5 now names note 111's first exit with an unbounded part, which is its case 4 |

**Reviews 1 to 20.**
- **Findings on R6 alone, carried to note 111.** Their state is as review 21's table and review 22
  record it. Round 12 changed none of the text they rest on in note 105. In note 111, round 12
  changed only the save references, the residual and §3, which answer 21 H1 and H2.
- **Findings reopened by round 11, which round 12 answers in part.** Review 4 S4 (what a reading
  is): resolved for brief 5, since the word is gone from it. The two senses that remain elsewhere
  are E2. Reviews 13 B1, 13 B2 and 14 B1 (weak dominance, "better" across contexts), 13 E2 and 14
  E3 (a learner range), 15 B1 and 16 B2 (contexts as readings), and 18 B3 (instances): resolved in
  brief 5's test. Reviews 17 B1 and 18 B1 (Pareto across rows): resolved for unordered rows, open
  for a sourced order (B2). Review 18 E2 (each row's form): resolved. Reviews 11 E5, 13 E4, 14 E5,
  15 E3 and 16 E4 (several-unknown sentences): resolved in brief 4's refusal, open in the live
  construction text (B1).
- **Findings on R1 to R5, R7, R8 and §§1 to 4 and 7.** Every one that reviews 21 and 22 list as
  resolved stays resolved. Round 12 did not touch their text, except §7's two items, which E4 and
  22 E1 cover.

## Checked (holds)

- **§1, §4, R1 to R5, R7's rule, R8's rule, mechanism and briefs 1 to 3** are unchanged from round
  11. Their counts (11 and 34 units; 586, 348 and 172 sections) and case results stand as reviews
  21 and 22 record them.
- **Brief 5's test is self-contained.** Each term it uses is defined in note 105 or
  `research-asks.md`. An objective row is A2's kind. A context of a row stated per context is
  the row's own form. An operating-point instance is A3's flag. "A value that A4 leaves open for a
  fact or a measured input" is A4's unseparated comparison, or an input row's range. On 102 it
  finds D4 under any reading, because 102's A4 says "dominated by option 2" outright.
- **Weak dominance in brief 5.** "At least as good on every … and better somewhere" flags an
  option that no criterion of §3 item 2 ranks strictly above the one that dominates it. So
  failing the ask on it keeps an act that is never better. That matches the D4 class of §1.
- **Learner ranges.** "No learner range was entered as a set of values to compare over or
  aggregated by a form its source does not give" leaves note 46 R3's form ("a minimax over a
  declared range") as the one way in. A learner quantity is not a measured input (R3: nothing is
  estimated from data), so brief 5's "measured input" cannot reach it.
- **Brief 4's refusal** catches every table of review 22 B1's computation. A draft with several
  unknowns fails whatever its rows say. With exactly one unseparated pair, `ask.py` already asks
  for exactly one unknown.
- **§6.** The R6 row claims no act of its own. It sends 102 to A2's exit through R3's prompt and
  sends the D4 check to brief 5, which finds it.
- **Stored drafts** (check item 3). None reaches A5. Seven hold A1 to A4, and four hold A1 only.
  Round 12 changes no exit any of them records.
- **The move.** Note 111 §3 now carries what round 10's §7 sentence did: one unknown, the
  conjoined indicator (R4) and R5 (c)'s mixed settings as options, with more than two classes as
  its case 7. Its status line and index row govern A5's and A6's several-unknown sentences.
- **Method.** Note 103 R2's alternation holds: round 11 used (a), and round 12 uses (b). Briefs 4
  and 5 were rederived and replaced whole.

## Editorial (no change to an act on a stored case)

- **E1. §6's "Mechanically" still claims a stop that R3 only prompts.** "Mechanically, R3 stops
  102 at A2's exit". The table row above it now says "R3 prompts at A5, where 'act' has two
  readings", and §6's last sentence says the root is reached "through R1's list plus the author's
  or the readers' judgment, not by a parser". Say "With R1's disposal list in front of the author,
  R3's prompt stops 102 at A2's exit". This is review 22 E3's second half.
- **E2. "Reading" keeps two senses.** In §3 item 2 it means a state of nature ("An act that
  another beats on every reading is never chosen"). In R3, brief 1 and §7 it means a reading of a
  source, which goes to A2's exit. Brief 5 no longer uses the word, so no check depends on it.
  Name the two senses, or say "state" in §3 item 2. This is review 22 B2's last ask.
- **E3. Brief 5 does not say what runs while a D4-failed draft waits.** The status quo runs,
  although brief 5 has just found it dominated, until note 111 lands a replacement (its case 3) or
  note 109 settles one. Say so in brief 5, as review 21 E3 asked.
- **E4. The index row lacks R5 (b)'s A4 item.** The status line now governs "A4's 2026-11-30
  sentence and its evaluation of a family (R5 (b))". The row in `docs/theory/README.md` still
  lists only "A4's 2026-11-30 sentence" (check item 4). Make them match. Reviews 21 and 22 found
  the two in step at round 11.
- **E5. "Every round from 3 to 10 (reviews 5 to 20)" leaves out round 2.** Round 2 also failed on
  R6 (review 3 S5, review 4 F1), as review 21 E1 noted. Also say "before the move": round 11's
  blocking findings (reviews 21 B1, 22 B1 and B2) lie outside R6.
- **E6. R7's exit list leaves out A1's exit, and §7 leaves out a draft that took it.**
  `research-asks.md` A1 has an exit ("with no pending decision there is no ask"). Note 104 round 7
  took it and stored `pick-mixed-signatures` with A1 only ("A1's exit: no grade 4 build needs it").
  R7 lists "(A2's, A3's and A5's exits to A2, A4's, A6's)", so its rule and its reviewers' brief
  ("a note that takes a construction exit without a committed draft fails") do not cover that
  exit. §7's list of note 104's later drafts names three and not this one, which R5 (a)'s
  components change if it is resumed. No act changes: `ask.py` saves at every `set`, and the
  draft is committed.
- **E7. Round 12 put its side items in the defect commit.** Its message says "Side items in the
  same commit (note 103 M14 should not count them)". Note 103 R3 asks for "two separate commits",
  so that "M14's counts of children per defect fix [stay] free of side fixes' children". The
  message lists the side items, so M14 can separate them by hand. Next round, use two commits.

## Handed on

- **H1 (note 111).** "Why it is its own note" still says "R1 to R5, R7 and R8 held from round 2
  on". That is false (review 21 E1), and note 105 has corrected its own copy. Note 111 §1 or §3
  does not list as waiting on it the drafts that note 105's briefs hold back: those failed for D4
  (brief 5), and those with several unknowns (brief 4, or B1's exit). They should be listed, so
  that adopting note 111 restarts them.
