# Theory review 23 of note 105: what makes every answer to a research ask usable (round 12, reader A)

- **Reviewer:** thread "Review note 105 round 12 (reviewer A)", reader A of round 12 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 23: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round, and the reviews of note 111.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 12 at `cecd2964`
  (method (b) of note 103 R2, after round 11's method (a)). The commit rewrites R8 briefs 4 and 5,
  and makes the editorial fixes of reviews 21 and 22: R6's "held from round 2", the status line's
  and §7's R5 (b) entries, §7's "A4's pairs", and §6's R6 row. Its changes to note 111 §§2–3 and
  to note 104 §5 were read for what they carry from note 105.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A4's third exit, A5's "One unknown per unseparated
    comparison" and "One quantity each", A6's several-unknown sentence); `procedure/ask.py` (its A4
    and A5 parsers); every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2 and 11 to 14, its convention "Never leave two live versions", and its table
    "Find what governs your task"; decisions 2026-11-26 "Research asks are constructed, not
    checked" and 2026-11-30 "A question a well-defined question can settle goes to the
    researchers";
  - notes 46, 68, 95, 103 (R2, R3), 107, 109 and 111; note 15 §7.18 rule 11;
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 with its drafts;
  - reviews 1 to 22 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-23-check.py`](105-usable-answers-review-23-check.py)
  (same directory; reads git objects only) prints every quote below, lists each stored draft's
  A4 verdict, unseparated pairs, objective rows and operating-point instances, lists every use of
  "reading" in note 105, and computes B2's two-row table. I read round 12's diff against round 11
  (`13f32ffe`) line by line.

## Question

Do briefs 4 and 5 now stand on note 105's own text, with nothing left in 105 depending on note
111? Are the findings of reviews 1 to 22 resolved?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**: no stored draft has an unseparated pair at A4
  (check item 1). Brief 4 hands readers a refusal that a parser decides. It also contradicts the
  A4, A5 and A6 texts that 105 leaves live.
- **B2** is blocking, with **no live instance**: no stored draft reaches A5. Brief 5's D4 test
  drops the sourced order among objective rows, and the sourced aggregate across operating-point
  instances, that rounds 8 to 10 had. Both are sourced for objectives the stored drafts use.
- **E1 to E4** are editorial. None changes an act on a stored case.
- **H1 and H2** are handed on to note 111.

The dependence on R6 that reviews 21 B1 and 22 B2 found is gone. Brief 5 no longer uses
"reading", and every other use of the word in 105 is a reading of a source (R3, brief 1, §6, §7)
or the literature of §3 item 2 (check item 3). Note 105 now refers to note 111 in four places: §4,
the R6 placeholder, §6's R6 row and §7's list. Briefs 4 and 5 add two more, each saying what
follows a failure. None of these needs a definition from note 111. B1 and B2 are defects in the
interim text, not dependencies.

W1 counts findings that have no live instance here, because the inputs are reachable in ordinary
use: "An input the tool's own rules reach from a state ordinary use produces counts as ordinary
use".

## Blocking findings

**B1. Brief 4 fails "a draft with more than one unknown" by a reader's check. That count is a
form `ask.py` can refuse, and the texts 105 leaves live tell the author to build exactly that
draft. No outcome is stated for the failure. No live instance.**

- **What round 12 says** (check item 1). Brief 4: "A draft with more than one unknown fails:
  rows of several unknowns can select different options and land on a beaten one (D4), and how A4
  leaves at most two options for one unknown is note 111's."
- **What stays live once 105 is adopted.** §7: "A4's exits, A5's and A6's several-unknown
  sentences and A6's not-determined row are note 111's." So `research-asks.md` keeps all of these:
  - A4's third exit, "Some options remain unseparated. Go on to A5";
  - A5's "One unknown per unseparated comparison" and "'Exists, is finite and is attained' is
    three unknowns";
  - A6's "With several unknowns, the rows follow A5's order".

  `ask.py`'s A4 parser accepts any number of unseparated pairs ("list the unseparated comparisons
  as option pairs"). Its A5 parser then requires "exactly one unknown per unseparated comparison
  of A4". An A4 with two unseparated pairs is therefore *made* to produce two unknowns by the guide
  and the parser, and then brief 4 fails the result. The guide and the refusal disagree. W6 asks
  for one object that does both, and CLAUDE.md says "Never leave two live versions".
- **The count is decidable.** Rule 12 keeps a check only as "a reproduction of a construction, an
  independent oracle (a family's ✓), or judgment and proof that no function can decide". The
  number of A4's unseparated pairs, or of A5's unknowns, is not judgment. Note 105 §4 says the
  same: "The parser should take every form that can be constructed (W6)".
- **Nothing says what follows.** For D4, brief 5 says the draft "stays in the tree … and the note
  that holds it records that it waits on note 111". Brief 4 says no such thing for its own
  failure. R7 cannot fill the gap. Its exit list ("A2's, A3's and A5's exits to A2, A4's, A6's")
  has no exit for this case, and its mechanism says a refusal that is not an exit "does not save".
  So the author goes through A5 to A7, the readers fail the draft, and no text says whether the
  decision waits, what runs, or where the draft is kept.
- **It is reached in ordinary use.** R5 (c) splits off any extra difference "by adding the mixed
  settings as options, so that A4 compares them". Review 22 B1 showed that this gives more than
  two unseparated options for a decision with two open components.
- **For a pass:** make the count a refusal at the step and an exit.
  - `ask.py`'s A4, or A5, refuses more than one unseparated pair until note 111 is adopted. The
    refusal is an exit that saves the draft, and R7's exit list names it.
  - The refusal's message says that the status quo runs and that the draft waits on note 111.
  - §7 gives `research-asks.md` A4's third exit, A5's two sentences and A6's sentence a dated
    banner saying the same, pointing at note 111. The sentences are then not left live beside a
    rule that refuses them.
  - Brief 4 then needs no count. Keep its reason (D4 by combination) in the Why.

**B2. Brief 5's D4 test is Pareto "with no weights", and it ignores a sourced order among
objective rows and a sourced aggregate across operating-point instances. The project sources such
an order for both objectives the stored drafts cite, so a status quo beaten under its own sourced
objective passes brief 5 and the ask carries D4. No live instance.**

- **What round 12 says** (check item 2): "dominated means that another option is at least as good
  on every objective row, at every context of a row stated per context, at every operating-point
  instance, and for every value that A4 leaves open for a fact or a measured input, and better
  somewhere, with no weights between them (D4)."
- **What the sources order.**
  - Note 15 §7.18 rule 11 ranks a build "Feasibility first: rules 1–10 … Then, in order: …
    largest minimum of e_h over required contexts; …". `pick-reading`'s two objective rows are
    `fidelity` (rule 7(a), a feasibility rule) and `evidence` ("rule 11 ranks builds by their
    least e"), both cited from §7.18 (check item 2).
  - `lesson-refusal-cap` and `regime-l-terminal-value` cite decision 2026-11-25 "The scheduler's
    objective is gain first, then bias", which is an order between two quantities.
- **What the test does with an order** (check item 2). Take two rows r1 and r2, with an input row
  that orders r1 first. S = (1, 5), X = (2, 0), the same at every open value. Under the sourced
  order, X is ahead of S everywhere, so S is dominated under the project's objective, and every
  criterion of §3 item 2 rejects it. Brief 5's test is not met, because X is worse on r2, so it
  finds no D4. The not-determined row then lands on S, which is §1's class D4, the one brief 5
  exists to catch. A sourced aggregate across operating-point instances gives the same result,
  since "at every operating-point instance" ignores the aggregate.
- **What came before.** Round 8's R6 had "unless an input row sources an order among them"
  (review 17 B1 quotes it). Round 10's R6 had "rows combined by Pareto or by a sourced order",
  and coordinates per instance "unless an input row states an aggregate across instances". Review
  21's pass condition had "rows being combined only as an input row orders them". Review 22's had
  "unless an input row sources an aggregate or an order". Note 111 §2 keeps both clauses. Round 12
  drops them, and gives no reason.
- **Applying a source is not a convention.** Rule 1 binds the author to the sourced objective, and
  an order an input row gives is that objective's text. The "no weights" restriction rightly keeps
  readers from inventing a combination. It should not also stop them from applying a stated one.
- **For a pass:** in brief 5's definition, compare rows in the order an input row sources, a tie
  passing to the next row, and treat operating-point instances as one aggregate where an input
  row states one. Add both to the row-form check ("each objective row was entered in the form it
  states"), so the reader confirms that the order or aggregate is quoted from an input row.

## Earlier rounds' findings

"→ 111" means the finding is on R6 and note 111 carries it, as reviews 21 and 22 both found. I
rechecked every finding whose resolving text round 12 changed (briefs 4 and 5, R6's placeholder,
the status line, §6 and §7). The rest is unchanged from round 11, where reviews 21 and 22 agreed.

| Review | Finding | Subject | At round 12 |
|---|---|---|---|
| 1 | F1, F2, F3, F5; S1 to S3 | M2's counts, M3's evidence, round 1's R1 to R5 | Resolved. Text unchanged |
| 1, 2 | 1 F4, 2 F4 | a beaten status quo; the restart's status quo | → 111 |
| 2 | F1 to F3, F5, F6; S1 to S3 | R1's derivation, M2, R5's mechanism, D3, M3 | Resolved. Unchanged |
| 3 | F1 to F5; S1 to S3 | R5 (d), R1's table, R2's quotes, D1's texts, M2, §4, R7 | Resolved. Unchanged |
| 3 | S4 | a family as one option or many | R5 (b)'s "by a stated argument" holds in 105. Brief 5 checks "each infinite family's argument". The kinds → 111 |
| 3, 5 | 3 S5, 5 S5 | the first exit keeps a beaten status quo | → 111 §1 (20 B2) |
| 4 | F1 | the not-determined row on a beaten status quo | In 105 by brief 5, whose test now stands alone. Its sourced-order gap is B2. The rule → 111 |
| 4 | F2 to F5; S1 to S3, S5, S6 | R7, A2 exits, R1's table, R5 (d), D1, M2, §4, the 18 notes | Resolved. Unchanged |
| 4 | S4 | "reading" undefined | **Resolved**. Brief 5 no longer uses the word; every remaining use is a source reading or §3's literature (check item 3) |
| 5, 6 | 5 F1, 5 F3, 6 F2, 6 F3; 5 S1 to S4, S6, S7; 6 S1 to S3, S5 | R5 (d)'s refusal, R7's migration, R1's counts, A7, Regrades, R2 | Resolved. Unchanged |
| 5, 6 | 5 F2, 6 F1, 6 S4 | R6's treatment of a beaten or excluded status quo | → 111 |
| 7, 8 | 7 F2, 8 F3, 7 S4, 8 S2 to S4 | `carry-learning-cost`, R7's removal, R5 (d)'s brief | Resolved. Unchanged |
| 7, 8 | 7 F1, 8 F1, 8 F2; 7 S1 to S3, 8 S1 | minimax regret, ties, "third exit", strictness | → 111 |
| 9, 10 | 9 F1 to F3, 10 F1 to F3; 9 S1, S3, 10 S1, S3, S4 | learner minimax, three or more classes, routes | → 111 and 109 |
| 9, 10, 12 to 16 | 9 S2, 10 S2, 12 S3, 13 E3, 14 E4, 16 E5 | `puzzle-set-standard` | Resolved (§7). Unchanged |
| 11, 12 | 11 B1 (R6 part), 11 E1 to E4; 12 F1 to F3, S1, S2, S4 | the held case, notes in flight, note 68 | → 111 and 109 |
| 11, 13 to 16 | 11 E5, 13 E4, 14 E5, 15 E3, 16 E4; 11 B1's R5 (c) half | A5's and A6's several-unknown sentences | No longer depends on 111: brief 4 now fails several unknowns. **The way it does is B1** |
| 13, 14 | 13 B1, 13 B2, 14 B1 | weak dominance; "better" across contexts | **Resolved** in brief 5 ("at least as good … and better somewhere"; "at every context of a row stated per context"). → 111 for A4 |
| 13, 14 | 13 E2, 14 E3 | a learner range as a reading | **Resolved** ("no learner range was entered as a set of values to compare over or aggregated by a form its source does not give") |
| 13, 14 | 13 E1, E5; 14 E1, E2, E6 | exclusion class, the research note's product, case 4, measured instances, R6's saves | → 111 |
| 14 | B2 | R5 (b) sends families to R6 | Resolved. R5 (b) argues by itself, and both lists now name it (21 E2, 22 E2) |
| 15, 16 | 15 B1, 16 B2 | contexts as readings | **Resolved** in brief 5 (contexts and instances are scored places, not open values) |
| 15, 16 | 15 B2, B3, 16 B1, B3; 15 E1, E2, 16 E1 to E3 | infinite families, a kept dominated status quo | → 111 |
| 15 | E4 | note 103 R3's two commits | See E4 |
| 17, 18 | 17 B1, 18 B1 | the several-rows clause; Pareto across rows | Pareto is **resolved** in brief 5. The sourced order those rounds kept is **reopened (B2)** |
| 17, 18 | 17 B2 to B4, 17 E1, E2; 18 B2, B4, E1, E3 to E6 | kinds, an excluded status quo, family kinds, the held route, case 4's record | → 111 |
| 18 | B3 | several operating-point instances | **Resolved** in brief 5 ("at every operating-point instance"), apart from a sourced aggregate across them (B2) |
| 18 | E2 | brief 5 names each row's form | **Resolved**: "each objective row was entered in the form it states (per context, or aggregated over contexts)" |
| 19, 20 | all | R6 and note 109 | → 111 §1, correctly carried |
| 21 | B1 | brief 5's test leans on R6's "reading" | **Resolved**, except the order and aggregate clause it asked for (B2) |
| 21 | E1 | "held from round 2 on" | **Resolved** in 105 ("the last blocking finding outside it was in round 4"). Its second half ("from 3 to 10" understates) is still open; see E1. Note 111 still has the old sentence (H1) |
| 21 | E2 | R5 (b) amends A4 unlisted | **Resolved**: the status line and §7 name "A4's … evaluation of a family (R5 (b))". Note 111 does not claim it |
| 21 | E3 | a D4-failed draft has no record | **Resolved** for D4 (brief 5's last sentence). The same gap stays open for brief 4 (B1) and for an excluded status quo (E2) |
| 21 | E4 | §7's "A4's pairs" | **Resolved** ("A1's components, A4's evaluation of a family over its range") |
| 21 | H1 to H3 | note 111's R7 saves and residual; notes 109 and 104 pointers | Outside 105. 111 §2 now says "note 105 R7 as §3 extends it", and §3 extends R7's list. Note 109 no longer points at R6's cases. Note 104 §5 now names note 111. See H2 |
| 22 | B1 | brief 4 against several-unknown tables | The silence is fixed: brief 4 fails them. **The fix is B1** |
| 22 | B2 | brief 5's "reading"; how rows combine | **Resolved**, except the order and aggregate (B2) |
| 22 | E1, E2 | §7's "A4's pairs"; R5 (b) unlisted | **Resolved** (as 21 E4, E2) |
| 22 | E3 | §6's "R3 stops 102" | **Partly resolved**: the table row now says "R3 prompts at A5". "Mechanically, R3 stops 102 at A2's exit" is unchanged; see E3 |
| 22 | E4 | note 109's R6 pointers; 19 E4's second half | Outside 105. Note 109 no longer points at "R6 case 5"; it names R6 only as its origin ("from note 105 R6") |
| 22 | E5 | what runs after a D4 finding | **Partly resolved**: the draft stays and waits on 111, but brief 5 does not say that the status quo runs; see E2 |

## Checked (holds)

- **Nothing in 105 depends on note 111's definitions.** Brief 5 defines "dominated" in its own
  terms: rows, contexts of a per-context row, operating-point instances, and values A4 leaves
  open. These are the terms of `research-asks.md` A2 and A3 and of R3. Brief 4's count needs
  nothing from 111. The six references to 111 hand on A4's exits and what follows a failure, and
  none is needed to apply a rule 105 proposes.
- **"Reading"** (check item 3). R3, brief 1, §6 and §7 use it for a reading of a source, and send
  two such readings to A2's exit. §3 item 2 uses it for the states of Milnor's setting. Brief 5 no
  longer uses it. The `ask.py review` mechanism's "readings" are reviews, which is clear from
  context.
- **Brief 5's open values.** "Every value that A4 leaves open for a fact or a measured input" is
  what R3 and §3 item 2 need. With the learner-range clause, a quantity describing learners is
  not compared over, as note 46 R3 has it. On 102, S is dominated by option 2 at the one value
  A4 left open, so brief 5 finds D4 under either B2's reading or round 12's (102's A4 says so
  outright).
- **§1, §2, §3, §4, R1 to R5, R7** are unchanged from round 11, apart from R6's sentence and the
  two list entries. Their case results stand as reviews 21 and 22 recorded them.
- **§6.** The R6 row claims no act, and 102 takes A2's exit through R3 and R1 (but see E3).
- **§7.** The three draft migrations, the CLAUDE.md table, D1's correction and the kernel files
  do not use R6 or note 111. The R5 (b) entry now matches the status line.
- **Stored drafts** (check item 1). None has an unseparated pair at A4. None reaches A5. Round 12
  changes no exit a stored draft holds. Every draft has one operating-point instance.
- **Method.** Note 103 R2's alternation holds: round 11 used (a) and round 12 uses (b).

## Editorial (no change to an act on a stored case)

- **E1. "Every round from 3 to 10 (reviews 5 to 20) failed on findings inside that rule"
  understates it.** Round 2 (reviews 3 and 4) failed on R6 as well (3 S5, 4 F1), as review 21 E1
  noted. Say "from 2 to 10 (reviews 3 to 20)".
- **E2. Brief 5 says what follows a D4 finding, but not what follows an exclusion finding or what
  runs.** "Either finding fails the ask. A draft failed for D4 is not sent; it stays in the tree
  …". A not-determined row on an excluded status quo also fails, and nothing is said about that
  draft. Neither case says what runs. Under the A4 and A6 that 105 keeps, it is the status quo,
  dominated or excluded (review 22 E5). Say "a draft failed for either", and add that the status
  quo runs until note 111 is adopted.
- **E3. "Mechanically, R3 stops 102 at A2's exit" is still there.** R3's mechanism "prompts; it
  cannot see a term left out or a quote that does not fix the meaning", and §6's table now says
  "prompts". The stop comes from the author's or a reader's judgment once R1's disposal shows the
  symmetry clause. Say that (review 22 E3).
- **E4. Round 12 commits its side items in the same commit as its defect fixes.** The message
  says "Side items in the same commit (note 103 M14 should not count them)". Note 103 R3 asks for
  "two separate commits". Note 103 is not adopted by a decision, so this is not a rule breach.
  But 105's status line takes its method from note 103 R2, and the label in the message does not
  separate the counts the way R3 means to. Next round, use two commits.

## Handed on (outside note 105)

- **H1. Note 111's "Why it is its own note" still says "R1 to R5, R7 and R8 held from round 2
  on".** Round 12 fixed this in 105 but not in 111 (review 21 E1).
- **H2. Note 111 §2's residual and §3 lag behind brief 5.** The residual says "Note 105 R8's
  readers check them once §3 adds them to brief 5", and §3 says brief 5 "gains the checks of §2's
  residual". Round 12's brief 5 already checks each row's form and learner ranges. Of the
  residual, what 111 still adds is each pair's kind and a family's U and closedness. If B1's fix
  puts the count in `ask.py`, 111 §3's "brief 4's refusal of a draft with several unknowns is
  replaced by case 6's one unknown" should name that refusal instead.
