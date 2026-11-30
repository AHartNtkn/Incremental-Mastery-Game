# Theory review 26 of note 105: what makes every answer to a research ask usable (round 13, reader B)

- **Reviewer:** thread "Review note 105 round 13 (reviewer B)", reader B of round 13 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 26: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 25), and the reviews of note 111.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 13 at `f07267c8`,
  in two commits. `2d834f6f` (method (a) of note 103 R2) puts the one-unknown rule in R4, with A5's
  parser taking an exit that saves the draft, and §7 striking A5's and A6's several-unknown
  sentences under a dated banner. It removes brief 4's hand count. It also makes brief 5's D4 test
  Pareto unless an input row sources an order among rows or an aggregate across instances.
  `f07267c8` makes the editorial fixes of reviews 23 and 24. Both commits' changes to note 111 were
  read for what they carry from note 105.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A1's exit, A4's three exits, A5's bullets and exit, A6's
    several-unknown sentence and not-determined row); `procedure/ask.py` (`step_text`, the A4 and
    A5 parsers, `save`) and `procedure/tests/test_ask.py`; every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2 and 11 to 14, its table "Find what governs your task", and its convention
    "Never leave two live versions"; decisions 2026-11-26 "Research asks are constructed, not
    checked", 2026-11-30 "A question a well-defined question can settle goes to the researchers",
    and 2026-11-25 "The scheduler's objective is gain first, then bias";
  - notes 46, 68, 95, 103 (R2, R3), 107, 109 and 111; note 15 §7.18 rule 11;
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 104
    with its drafts;
  - reviews 21 to 24 of note 105, finding by finding, and through their tables reviews 1 to 20.
- **Method.** [`105-usable-answers-review-26-check.py`](105-usable-answers-review-26-check.py)
  (same directory; reads git objects only) prints every quote below, computes B1's and B2's
  examples, and lists each stored draft's furthest step, operating-point instances and objective
  rows. I read round 13's diff against round 12 (`cecd2964`) word by word, and ran
  `procedure/tests/test_ask.py` (9 passed).

## Question

Does round 13 resolve the findings of reviews 21 to 24? Does R4's one-unknown exit stand without
note 111? Is brief 5's D4 test, with the sourced order and aggregate, well defined?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**: no stored draft reaches A5 (check item 3). Round
  13's rewording of brief 5 asks for "better on one" at every open value, where round 12 and note
  111 ask for it at one. A status quo that another option matches at one open value and beats at
  another then passes brief 5, and the not-determined row lands on it (D4).
- **B2** is blocking, with **no live instance**: every stored draft has one operating-point
  instance. Brief 5's new order clause does not say whether the order is applied at each
  operating-point instance or across them. The two ways give opposite verdicts on one table (check
  item 2), so two readers can disagree on whether the ask is sent.
- **E1 to E3** are editorial. None changes an act on a stored case.
- **H1** is handed on to note 111.

**Reviews 23 B1 and 24 B1 are resolved**, and so is the D4-by-combination route of review 22 B1.
R4 makes one unknown a rule. A second unknown is an exit that the parser takes and that saves the
draft, and R7's list now names it. The note that holds the draft records that it waits on note
111, and "the status quo runs" while it waits. A5's "three unknowns" sentence and A6's "With
several unknowns" sentence are struck under a dated banner. **Reviews 23 B2 and 24 B2 are resolved
in what they asked for**: brief 5 now applies a sourced order among rows and a sourced aggregate
across instances. B1 and B2 are defects in the new sentence, not in what those reviews asked.

**Nothing in note 105 depends on note 111.** R4's rule, exit and interim act are stated in note
105's own terms. Its reference to note 111 ("how A4 leaves at most two options for one unknown is
note 111's") says where the restart comes from, and R4 does not need that text to be applied. The
other references are pointers or waits: the status line, §4, R6, brief 5's last sentence, §6's R6
row, §7 and §8. Brief 5's test uses only rows, contexts, operating-point instances, open values
and input rows, which `research-asks.md` A2 and A3 and R3 define.

**The parser exit and its tests are proposed, not built.** No commit of round 13 touches
`procedure/ask.py` or its tests (check item 4). That is the note's own order (§7 "Kernel files,
licensed by the decision that adopts this note"; §8 "the tools change in the same commit as the
text"). The exit can be built as written: A5's parser already reads A4's `unseparated` list, and
`test_one_unknown_per_comparison_and_a_derived_cut` is the test that changes. See E1.

W1 counts findings that have no live instance: "An input the tool's own rules reach from a state
ordinary use produces counts as ordinary use". Both blocking findings rest on inputs that A2 to A4
let an author write.

## Blocking findings

**B1. Brief 5 now asks for "better on one" coordinate at every open value, not at one. A status
quo that another option matches at one open value and beats at another is not found dominated,
and the not-determined row lands on it. Rounds 12 and note 111 both say "at one". No live
instance.**

- **What round 13 says** (check item 1): "dominated means that another option is at least as good
  on every coordinate and better on one, for every value A4 leaves open for a fact or a measured
  input". The clause "for every value" covers both "at least as good" and "better on one".
- **What round 12 said**: "at least as good on every objective row, at every context …, at every
  operating-point instance, and for every value that A4 leaves open …, and better somewhere". There,
  "better somewhere" was required once over all coordinates and values. Note 111 §2 agrees: X
  dominates Y when it is "at least as good at every reading, ahead at one". The round-13 commit
  message gives no reason for the change. It describes only the order clause.
- **Example** (check item 1). One objective row, one instance, and an open fact with values v1 and
  v2. S scores 1 at v1 and 1 at v2. X scores 1 at v1 and 2 at v2. X is never worse and is better at
  v2. Under round 12 and note 111, S is dominated. Under round 13 as written it is not, because X
  is better on no coordinate at v1.
- **It is reached in ordinary use.** Options that coincide when an open fact goes one way and
  differ when it goes the other are this decision family's usual case. 102's options 1 and 2
  "differ on one act class only", and 104 r4 F2 found two options with the same legal bindings at
  every grade 4 context.
- **Why it is D4.** Review 24 checked the weak-dominance form ("an option that no criterion of §3
  item 2 ranks strictly above the one that dominates it"), and note 111's Why cites reviews 13 and
  14, which found no table where a weakly dominated act is uniquely chosen. An ask whose
  not-determined row keeps such an S keeps an act that every answer leaves no better than X. That
  is §1's class D4. Reviews 13 B1 and 14 B1, resolved at round 12, are reopened by this rewording.
- **For a pass**, move "better on one" outside the quantifier, so that X is "at least as good on
  every coordinate for every value A4 leaves open, and better on one coordinate for one such
  value", as note 111 §2 has it.

**B2. Brief 5 does not say where the sourced order among rows is applied when there are several
operating-point instances. Comparing rows first across all instances and comparing at each
instance first give opposite verdicts on one table. The finding decides whether the ask is sent.
No live instance.**

- **What round 13 says** (check item 2): "the coordinates are each objective row, each context of
  a row stated per context, and each operating-point instance; where an input row sources an
  order among rows (as rule 11 orders its tie-breaks, or "gain first, then bias"), the rows are
  compared in that order, a tie passing to the next, and where an input row sources an aggregate
  across instances, the aggregate is one coordinate; no other weighting is used".
- **Two readings of the text.** The rows can be compared in order, each as a vector over the
  instances, with a tie passing to the next row ("rows first"). Or the order can be applied at
  each instance, and the instances then compared by Pareto ("instances first"). Both are faithful
  to the sentence.
- **Example** (check item 2). Rows r1 then r2, in a sourced order. Two operating-point instances,
  i1 and i2, with no sourced aggregate. S scores r1 = (1, 1) and r2 = (5, 5). X scores r1 = (2, 1)
  and r2 = (0, 0).
  - Rows first: on r1, X is at least as good at both instances and better at i1. X is ahead, and
    S is dominated.
  - Instances first: at i1, X is ahead on r1. At i2, r1 ties and r2 puts S ahead. X and S are
    traded off across instances, and S is not dominated.
  
  One reader fails the ask and the other passes it. This is the clarity defect that reviews 21
  B1, 22 B2 and 24 B2 found for contexts and for orders.
- **Only one reading follows "no other weighting is used".** Rows first lets X's gain on r1 at i1
  outweigh its loss on r2 at i2. That is a trade between instances, and no input row sources it.
  The order is sourced as a ranking of outcomes at one place where the game runs. Rule 11 ranks
  one build, and decision 2026-11-25 ranks one scheduler's gain and bias. So instances first is
  the reading that adds nothing to the sources. Contexts inside a row are different, because a row
  later in the order may be an aggregate with no per-context value. Note 111 §2 settles that case:
  "a row on which the two are traded off across its contexts does not pass". Brief 5 does not
  carry that clause either. On the stored pick drafts, with one instance, it gives the same verdict
  as either reading.
- **It is reached in ordinary use.** A3 lets an author flag several instances `operating_point`,
  and brief 5 names them as coordinates. Note 15 §7.18 rule 11's order governs the pick-law
  family that most stored drafts belong to.
- **For a pass**, say where the order applies: at each operating-point instance (or at the
  aggregate an input row sources), and at each open value. Within that place, the rows are compared
  in the sourced order. A row stated per context is compared as a whole, and a row traded off
  across its contexts does not pass (note 111 §2). Across places, the comparison is Pareto.

## Earlier rounds' findings

I checked every finding of reviews 21 to 24 against round 13's text. For reviews 1 to 20 I took
the state from the tables of reviews 23 and 24, which record them one by one. I rechecked those
whose resolving text round 13 changed: the status line, R4, R6's placeholder, R7's list, briefs 4
and 5, §6 and §7.

**Reviews 23 and 24 (round 12).**

| Finding | Subject | At round 13 |
|---|---|---|
| 23 B1, 24 B1 | brief 4 fails several unknowns that the live text builds; a failed draft has no record or next step | **Resolved.** R4: "An ask has one unknown"; "The A5 parser refuses a second unknown as A5's exit, saving the draft (R7)". R7's list adds "A5's for a second unknown (R4)". The note that holds it records the wait, and "the status quo runs". §7 strikes the two sentences with a dated banner. Brief 4's count is gone. A5's first bullet stays unnamed (E1) |
| 23 B2, 24 B2 | brief 5 drops a sourced order and an aggregate across instances | **Resolved** as asked. The new clause brings B2 above, and the rewording brings B1 |
| 23 E1, 24 E5 | "from 3 to 10" leaves out round 2 | Resolved: "Before the move, every round from 2 to 10 (reviews 3 to 20)" |
| 23 E2, 24 E3 | what follows an exclusion finding; what runs after a brief 5 failure | First half resolved ("A draft failed for either"). Second half open: brief 5 does not say what runs (E3) |
| 23 E3, 24 E1 | "Mechanically, R3 stops 102" | Resolved: "with R1's disposal list in front of the author, R3's prompt stops 102 at A2's exit" |
| 24 E2 | "reading" in two senses | Resolved: §3 item 2 says "in every state" |
| 24 E4 | index row lacks R5 (b) | Resolved: the row names "its evaluation of a family (R5 (b))" |
| 24 E6 | R7 and §7 leave out A1's exit and `pick-mixed-signatures` | Resolved: "(A1's, with no pending decision; …)"; §7 names `pick-mixed-signatures`, "stored at A1's exit" |
| 23 E4, 24 E7 | side items in the defect commit | Resolved: two commits, `2d834f6f` and `f07267c8` |
| 23 H1, 24 H1 (first half) | note 111's "held from round 2 on" | Resolved in note 111 ("Before the move, every round from 2 to 10") |
| 24 H1 (second half) | note 111 does not list drafts that 105's briefs hold back | Half resolved. Note 111 §3 says that A5's exit for several unknowns is reached only through case 7. It does not name drafts failed at brief 5 (H1) |
| 23 H2 | note 111's residual and §3 lag brief 5 | Resolved: §3's brief 5 "already checks D4, D5 and each row's form, gains the rest of §2's residual", and brief 4's refusal is replaced by "A5's exit … reached only through case 7" |

**Reviews 21 and 22 (round 11).**

| Finding | Subject | At round 13 |
|---|---|---|
| 21 B1 | brief 5 leans on R6's "reading" | Resolved. Brief 5 uses no R6 term. Its new order clause is B2 |
| 22 B1 | several unknowns: D4 by combination, or a failure with no exit | Resolved by R4's exit (as 23 B1, 24 B1) |
| 22 B2 | brief 5's "reading"; how coordinates combine; learner ranges | Resolved, apart from B1 and B2 above. The learner-range clause is unchanged from round 12, where reviews 23 and 24 accepted it |
| 21 E1 | "held from round 2 on" | Resolved in both notes |
| 21 E2, 22 E2 | R5 (b) amends A4 unlisted | Resolved in the status line, §7 and the index row |
| 21 E3, 22 E5 | after a D4 finding, nothing records the wait or what runs | The wait is resolved: the draft stays and the note records it. What runs is open (E3) |
| 21 E4, 22 E1 | §7's "A4's pairs" | Resolved |
| 22 E3 | §6's stop by R3 | Resolved (as 24 E1) |
| 22 E4 | note 109's R6 pointers | Resolved (review 24) |
| 21 H1 to H3 | note 111's saves and residual; notes 109 and 104 pointers | Resolved (review 24) |

**Reviews 1 to 20.** Every finding that reviews 23 and 24 record as resolved is still resolved.
Round 13 changed none of their resolving text except as listed above. The findings carried to
note 111 stay there. Reviews 11 E5, 13 E4, 14 E5, 15 E3 and 16 E4 (the several-unknown sentences)
are resolved by R4 and §7's strike. Reviews 13 B1 and 14 B1 (weak dominance) are **reopened** by
B1. Reviews 17 B1 and 18 B1 (Pareto and the sourced order) are resolved in what they asked, with
B2 open on where the order applies.

## Checked (holds)

- **R4's rule on the cases.** 102 had one unseparated comparison (options 1 and 2). It is
  unaffected by the one-unknown exit, and R4's cells remove D2 as before. No stored draft reaches
  A5 (check item 3), so the exit stops none of them. Every stored exit stands as recorded.
- **R4's interim act.** "Meanwhile the status quo runs, dominated or excluded, until note 111
  lands a replacement or note 109 settles one, and that note says so." This matches what A4 and
  A6, as 105 leaves them, give: A6 maps "not determined" to the status quo, and nothing lands.
  It makes no claim that S is chosen.
- **R4's count.** "Review 22 counted rows that disagree in 23 of 27 combinations": review 22's
  B1 says the same ("The rows disagree in 23 of the 27 answer combinations").
- **R7's list** now names every exit `research-asks.md` and R4 have: A1's, A2's, A3's and A5's to
  A2, A4's, A5's for a second unknown, and A6's. Its mechanism, which saves at every exit and does
  not save on a form refusal, covers the new exit.
- **The order clause's sources.** Rule 11 ("Feasibility first … Then, in order") and decision
  2026-11-25 ("among policies with the greatest gain, the bias") are orders that input rows can
  quote. `pick-reading`'s `evidence` row cites rule 11.
- **On the stored pick drafts**, brief 5's verdicts do not depend on B1 or B2. Each has one
  operating-point instance and no A5. On `pick-reading`, S fails rule 7(a) on `fidelity` at 1,142
  + 435 steps, so it is dominated under any reading of the order.
- **§6 and §7** carry the round's changes consistently: §6's paragraph, §7's draft list and the
  `research-asks.md` item, and the A4 banner that points at note 111 "which will rewrite them;
  until then they stand".
- **Method.** Note 103 R2's alternation holds: round 12 used (b) and round 13 uses (a). Note 103
  R3's two commits are kept.

## Editorial (no change to an act on a stored case)

- **E1. A5's first bullet, "One unknown per unseparated comparison", is not named in §7.** It is
  the text `ask.py next` prints at A5, through `step_text`. §7 strikes only "three unknowns" and
  A6's sentence. A5 as a whole is on §7's list of amended steps, so R4 will be carried there, but
  the bullet that tells the author to build several unknowns is the one most in need of R4's
  banner. Name it in §7. While there: the exit depends only on A4's `unseparated` count, which the
  parser has before it reads A5. R4's mechanism can say that the parser takes the exit on that
  count, so the author does not write a full second unknown only to have it refused.
- **E2. The status line does not govern A6's struck sentence.** R4 and §7 strike A6's "With
  several unknowns, the rows follow A5's order". The status line and index row govern only "A6's
  cells". Add "A6's several-unknown sentence" (see H1 for the other side).
- **E3. Brief 5 still does not say what runs while a failed draft waits.** The round-13 commit
  message says "Brief 5 says what runs while a failed draft waits", but brief 5 ends "the note that
  holds it records that it waits on note 111", with no "runs" (check item 5). R4 says it for the
  A5 exit. Add the same to brief 5: the status quo runs, dominated or excluded, until note 111
  lands a replacement or note 109 settles one. This is reviews 21 E3, 22 E5, 23 E2 and 24 E3.

## Handed on

- **H1 (note 111).** Note 111's status line and index row still govern "A5's and A6's
  several-unknown sentences", while its own §3 says note 105 R4 "strikes A5's and A6's
  several-unknown sentences". Two notes now claim the same text. Drop the claim from 111's status
  line and index row. Also, §3 names A5's several-unknown exit as waiting on it, but not the
  drafts that note 105 brief 5 fails for D4 or for an excluded status quo. List them, so that
  adopting note 111 restarts them (review 24 H1's second half). Note 111 §2's order clause has
  B2's ambiguity across operating-point instances as well.
