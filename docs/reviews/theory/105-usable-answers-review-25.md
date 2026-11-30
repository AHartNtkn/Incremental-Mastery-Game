# Theory review 25 of note 105: what makes every answer to a research ask usable (round 13, reader A)

- **Reviewer:** thread "Review note 105 round 13 (reviewer A)", reader A of round 13 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 25: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round, and the reviews of note 111.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 13 at `f07267c8`,
  two commits under note 103 R3:
  - `2d834f6f`, the defect fix (method (a) of note 103 R2): R4 carries the one-unknown rule and
    A5's exit; brief 4's count is removed; brief 5's D4 test gains a sourced order among rows and
    a sourced aggregate across instances; §7 strikes A5's and A6's several-unknown sentences and
    banners A4's exits and A6's not-determined row to note 111;
  - `f07267c8`, the side items of reviews 23 and 24.
  The same commits' changes to note 111 (its "Why it is its own note" and §3) and the index row
  were read for what they carry from note 105.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A4's third exit, A5's "One unknown per unseparated
    comparison" and "One quantity each", A6's several-unknown sentence and not-determined row);
    `procedure/ask.py` (its A4 and A5 parsers and `save`) and `procedure/tests/test_ask.py`; every
    draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2 and 11 to 14, its table "Find what governs your task", and its convention
    "Never leave two live versions"; decisions 2026-11-26 "Research asks are constructed, not
    checked", 2026-11-25 "The scheduler's objective is gain first, then bias" and 2026-11-30 "A
    question a well-defined question can settle goes to the researchers";
  - notes 46 (R3), 68, 95, 103 (R2, R3), 107, 109 and 111 (§2's readings, coordinates and pair
    kinds; §3); note 15 §7.18 rule 11;
  - the cases: note 102 and its A4; note 104's drafts;
  - reviews 21 to 24 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-25-check.py`](105-usable-answers-review-25-check.py)
  (same directory; reads git objects only) prints every quote below, puts brief 5's test beside
  round 12's and note 111's, computes the two tables of B1, lists each stored draft's furthest step,
  A4 verdict and operating-point count, and lists the files the round changed. I read both commits'
  diffs against round 12 (`cecd2964`) word by word.

## Question

Does round 13 resolve reviews 23 and 24, and the findings of reviews 21 and 22 they carried, with
nothing left in note 105 that depends on note 111?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**. Brief 5's rewritten D4 test can be read two ways
  in two places, and each pair of readings gives different verdicts on the same table. Where it
  binds "better on one" against the open values, the natural reading narrows D4 to strict gain at
  every open value. Round 12, note 111, and reviews 13, 14 and 24 all held D4 to weak dominance.
  The new order clause does not say whether the order is applied at each context or instance, or
  to each row across them.
- **E1 to E4** are editorial. None changes an act on a stored case.
- **H1 and H2** are handed on to note 111.

**Dependence on note 111.** Nothing in note 105 depends on note 111. Each of its mentions is a
pointer or a wait: the status line, §4, R4's exit and "what runs" sentence, the R6 placeholder,
brief 5's last sentence, §6's R6 row, §7 and §8. R4's one-unknown rule, its exit and R7's save
need only A4's list of unseparated pairs, which `research-asks.md` and `ask.py` already produce.
Brief 5's test is stated in note 105's own terms. B1 is a defect in that statement, not a
dependence.

**The tool.** Round 13 changes no file under `procedure/`: it changed only note 105, note 111 and
the theory index (check item 4). The A5 exit and its tests are proposed for the adopting commit
(§8). So there is no new parser to run. I checked the proposal against `ask.py` as it stands. The
A4 parser takes any number of unseparated pairs ("list the unseparated comparisons as option
pairs"). The A5 parser requires "exactly one unknown per unseparated comparison of A4". With two
pairs, an author is therefore made to write two unknowns, and the second one triggers the
proposed exit. The rule is reached (see E3 on the order of the steps).

W1 counts B1 although it has no live instance: "An input the tool's own rules reach from a state
ordinary use produces counts as ordinary use". A status quo equal to a rival at some open values
is the ordinary shape of the pick-law comparisons (review 13 B1 lists note 104's: "better at some
contexts and equal at the rest").

## Blocking finding

**B1. Brief 5's rewritten D4 test has two readings in two places, and each gives different
verdicts. Read naturally, it narrows D4 from weak dominance to strict gain at every open value,
which round 12 and note 111 do not do. No live instance: no stored draft reaches A5.**

- **What round 13 says** (check item 1): "dominated means that another option is at least as good
  on every coordinate and better on one, for every value A4 leaves open for a fact or a measured
  input, where the coordinates are … ; where an input row sources an order among rows …, the rows
  are compared in that order, a tie passing to the next, and where an input row sources an
  aggregate across instances, the aggregate is one coordinate; no other weighting is used (D4)."
- **What round 12 said:** "at least as good on every objective row, at every context …, at every
  operating-point instance, and for every value that A4 leaves open …, and better somewhere".
  Note 111 §2 says: "X **dominates** Y: at least as good at every reading, ahead at one". Both are
  weak dominance across the open values.
- **First place: "better on one, for every value".** The trailing "for every value A4 leaves
  open" governs both "at least as good" and "better on one".
  - (i) Read as written, X must be better on some coordinate at *every* open value.
  - (ii) Read as round 12 and note 111, X must be at least as good everywhere and better at *one*
    open value.

  Check item 1 (a) shows the difference. Take one coordinate and two open values: X = (5, 6) and
  S = (5, 5). Under (ii) S is dominated, and under (i) it is not. Every criterion of §3 item 2
  ranks X at least as high as S (Laplace 5.5 against 5; maximin 5 against 5). So the
  not-determined row on S is the weak case that reviews 13 B1 and 14 B1 settled as D4. Review 24
  confirmed it at round 12 ("Checked (holds): weak dominance in brief 5"). Under (i), brief 5 does
  not find it, and the ask is sent.
- **This is the ordinary shape.** An option that commits a class of steps when U holds, and acts
  as S does when it does not, equals S on the branch where U fails and beats it on the other.
  That is the shape of an unknown such as 102's U1 (whether a reordered pick is the step's own
  act).
- **Second place: the scope of the order.** "The rows are compared in that order, a tie passing to
  the next" does not say where the tie is judged: at each context or instance, or on the row across
  them. Check item 1 (b) shows the difference. Take "gain first, then bias" at two operating-point
  instances, with no aggregate sourced: gain X = (2, 1), S = (1, 1); bias X = (0, 0), S = (0, 5).
  - Applied at each instance, X wins at i1, and S wins at i2 on bias after a gain tie. So S is not
    dominated.
  - Applied to each row across the instances, X is ahead on gain and the comparison never reaches
    bias. So S is dominated.

  Note 111 §2 settles its own version ("a row on which the two are traded off across its contexts
  does not pass"). Brief 5 is meant to stand without note 111, and it says neither. Two readers
  can then disagree on whether the ask fails. That is the clarity defect that reviews 21 B1, 22 B2
  and 24 B2 raised against earlier wordings of this test.
- **Not answered by the commit message.** The defect commit says "Brief 5's D4 test is Pareto
  unless an input row sources an order among rows (lexicographic) or an aggregate across
  instances". It announces no change to strictness. The move of "better" inside the scope of the
  open values looks like a side effect of reordering the sentence.
- **For a pass:** state the test with its quantifiers in order. For example: "X dominates S when,
  at every value A4 leaves open, X is at least as good at every coordinate, and at one such value
  it is better at one coordinate". Then say whether a sourced order is applied at each context and
  instance (the row vector compared there) or to each row across them, and make it agree with
  note 111 §2 or say why it differs. Choosing between the two scopes is note 111's question. Brief
  5 only has to name one, so that its readers cannot split.

## Earlier rounds' findings

"→ 111" means a finding on R6 that note 111 carries, as reviews 21 to 24 recorded. Reviews 1 to 20
stand as reviews 23 and 24 tabulate them. Round 13 touched none of their resolving text except
the passages below, and I rechecked those.

| Review | Finding | Subject | At round 13 |
|---|---|---|---|
| 21 | B1 | brief 5's test leans on R6's "reading" | **Resolved**. The test uses no "reading", and the order and aggregate clause it asked for is now there. The clause's wording is B1 |
| 21 | E1 | "held from round 2 on" | **Resolved** in both notes: "Before the move, every round from 2 to 10 (reviews 3 to 20)" |
| 21 | E2 | R5 (b) amends A4, unlisted | **Resolved** (status line, §7, index row) |
| 21 | E3 | a D4-failed draft has no record | **Resolved**: "A draft failed for either is not sent; it stays in the tree" |
| 21 | E4 | §7's "A4's pairs" | **Resolved** |
| 21 | H1 to H3 | note 111's saves and residual; notes 109 and 104 pointers | Resolved outside 105, as reviews 23 and 24 recorded. Round 13's note 111 §3 still names R7's extension |
| 22 | B1 | several unknowns: D4 by combination, or a failure with no exit | **Resolved**. R4: "An ask has one unknown"; more than one unseparated comparison "stops at A5's exit"; the draft "is saved as an exit (R7)" and waits on note 111; R7's list names "A5's for a second unknown (R4)"; §7 strikes A5's "three unknowns" and A6's "With several unknowns" with a dated banner. See E3 for A5's first bullet |
| 22 | B2 | brief 5's "reading"; how rows combine; learner ranges | **Resolved** for "reading", contexts and learner ranges. The order and aggregate are added, but worded so that it reopens weak dominance (B1) |
| 22 | E1, E2 | §7's "A4's pairs"; R5 (b) unlisted | **Resolved** |
| 22 | E3 | §6's "R3 stops 102" | **Resolved**: "with R1's disposal list in front of the author, R3's prompt stops 102 at A2's exit" |
| 22 | E4 | note 109's R6 pointers | Resolved outside 105 (unchanged since review 23) |
| 22 | E5 | what runs after a D4 finding | **Partly resolved.** A sentence was added to R4, not to brief 5 (E1) |
| 23 | B1 | brief 4's count is a parser's form; guide and refusal disagree; no exit | **Resolved**. Brief 4's count is gone; the A5 parser takes the exit and saves; R7 lists it; the status quo runs; §7 strikes or banners A4's exits, A5's "three unknowns" and A6's sentences. A5's "One unknown per unseparated comparison", which 23 B1 also listed, is not named (E3) |
| 23 | B2 | brief 5 drops a sourced order and aggregate | **Resolved in substance**: both clauses are back. **Their wording is B1** |
| 23 | E1 | round count "from 2 to 10" | **Resolved** |
| 23 | E2 | "a draft failed for either"; what runs | "Either" **resolved**. "What runs" was added to R4 only (E1) |
| 23 | E3 | "Mechanically, R3 stops 102" | **Resolved** |
| 23 | E4 | two commits under note 103 R3 | **Resolved**: `2d834f6f` holds the defect fix and `f07267c8` the side items. The R4 "what runs" sentence, which is a side item, is in the side commit |
| 23 | H1 | note 111's "held from round 2 on" | **Resolved** in note 111 |
| 23 | H2 | note 111 §2's residual and §3 lag brief 5 | **Resolved**: §3 says brief 5 "already checks D4, D5 and each row's form" and names R4's exit |
| 24 | B1 | guide left live; failed draft with no record | **Resolved** (as 23 B1), apart from E3 |
| 24 | B2 | Pareto ignores a sourced order among rows and an aggregate across instances | **Resolved in substance**. Its pass text is in brief 5. The scope of the order and the move of "better" are B1 |
| 24 | E1 | §6's "Mechanically" | **Resolved** |
| 24 | E2 | "reading" in §3 item 2 | **Resolved**: "An act that another beats in every state" |
| 24 | E3 | brief 5 does not say what runs | **Open** (E1). The side commit says "Brief 5 says what runs while a failed draft waits". The sentence is in R4, and brief 5 has no "status quo runs" (check item 2) |
| 24 | E4 | index row lacks R5 (b) | **Resolved**: the row matches the status line |
| 24 | E5 | round count | **Resolved** |
| 24 | E6 | R7 leaves out A1's exit; §7 leaves out `pick-mixed-signatures` | **Resolved** in R7's rule and §7. R7's heading still says "(A2–A6)" (E2) |
| 24 | E7 | side items in the defect commit | **Resolved** (two commits) |
| 24 | H1 | note 111's false sentence; drafts waiting on 111 | First half **resolved**. Second half still open in note 111 (H2) |

Findings of reviews 1 to 20 that round 12 resolved in brief 5 (13 B1, 13 B2, 14 B1: weak dominance
and "better" across contexts; 17 B1, 18 B1: Pareto across rows; 18 B3: instances) are reopened in
part by B1's first place. Weak dominance across contexts and instances holds, since they are
coordinates. Weak dominance across open values is what (i) drops. Reviews 11 E5, 13 E4, 14 E5,
15 E3 and 16 E4 (the several-unknown sentences) are resolved by R4 and §7.

## Checked (holds)

- **R4's one-unknown rule.** "Several facts about one setting are one indicator whose P conjoins
  them". This holds for one comparison: the act is binary, so one proposition (which can be any
  Boolean function of the facts) separates it. With more than one comparison, R4 stops at the exit,
  which rules out review 22's 23-in-27 disagreement (that count is in review 22: "The rows
  disagree in 23 of the 27 answer combinations").
- **R7.** Its exit list now has A1's exit and A5's second-unknown exit. Its removal clause is what
  brief 5's failed draft relies on. §7 names `pick-mixed-signatures` with A1's exit, as stored.
- **What runs at R4's exit.** The status quo runs, as A1 defines it ("keeps running if nothing is
  learned"). Notes 111 and 109 are named as what replaces it. Note 109's index row ("what
  replaces a dominated or excluded status quo wherever note 111 lands no setting") matches.
- **Note 102 under round 13.** §6 still reaches A2's exit through R1 and R3. Its not-determined
  row on S is brief 5's D4 under both readings of B1, because 102's A4 states the dominance
  without making it depend on U1 ("dominated by option 2").
- **Stored drafts** (check item 4). None reaches A5, and none has an unseparated pair (five
  `infinite_or_tie`, two `separated`, four at A1). Each has at most one operating-point instance.
  So neither half of B1 and no R4 exit changes a stored act.
- **Rule 11 and "gain first, then bias".** Both examples are sourced orders (note 15 §7.18:
  "Feasibility first: rules …"; decision 2026-11-25 "The scheduler's objective is gain first, then
  bias"). Rule 11's ordered criteria are aggregates over contexts ("largest minimum of e_h over
  required contexts"), so its rows are single coordinates and the second place of B1 does not
  arise for them.
- **Learner ranges** (note 46 R3) and the row-form check are unchanged from round 12, where
  reviews 23 and 24 found them sound.
- **Method.** Note 103 R2's alternation holds: round 12 used (b), and round 13 uses (a). R3's two
  commits hold.

## Editorial (no change to an act on a stored case)

- **E1. "What runs" is in R4, not brief 5, and its wording fits brief 5's failures.** R4: "Meanwhile
  the status quo runs, dominated or excluded, until note 111 lands a replacement or note 109
  settles one, and that note says so." At R4's exit, the status quo need not be dominated or
  excluded. Brief 5's failures are exactly those two cases, and brief 5 does not say what runs.
  The side commit's message says it does. Put the sentence in brief 5. In R4, say only "the
  status quo runs". (Reviews 23 E2 and 24 E3.)
- **E2. R7's heading says "(A2–A6)".** Its rule now includes A1's exit. Say "(A1–A6)".
- **E3. A5's first bullet is not named, and the exit is triggered by the wrong count.**
  `research-asks.md` A5's "**One unknown per unseparated comparison.**" stays live and is not in
  §7's strike list, although review 23 B1 listed it. Read beside R4 it says nothing false, since
  R4 allows at most one comparison. But it is the sentence that leads an author with two pairs to
  write two unknowns. The mechanism then refuses "a second unknown". R4's rule fires on what A4
  leaves ("more than one comparison unseparated"). So the parser could take the exit on entering
  A5, from A4's pair count, and the author would not have to write an unknown the rule forbids.
  Name A5's first bullet in §7's amendment, and state the mechanism by R4's own trigger.
- **E4. R4's residual does not say that the count is the author's A4 list.** `ask.py`'s A4 parser
  checks only that the listed pairs are pairs of options ("list the unseparated comparisons as
  option pairs"). Suppose a third option is unseparated from both members of a listed pair but
  its pairs are left off. Then A5 has one unknown, and there is no exit. Brief 5's "Check each
  comparison in A4 and its derivation" covers this as D5. W9 asks for the residual to be stated,
  so add it to R4's residual.

## Handed on (outside note 105)

- **H1. Note 111 still governs the sentences note 105 R4 strikes.** Note 111's status line and
  index row govern "A5's and A6's several-unknown sentences". Note 105 R4 now strikes them and
  takes them over, and note 111 §3 says so ("Note 105 R4 … strikes A5's and A6's several-unknown
  sentences"). Drop them from note 111's Governs line and its row.
- **H2. Note 111 does not list the drafts waiting on it** (review 24 H1, second half). Note 105
  now sends two kinds of draft to wait on note 111: those R4's exit stops, and those brief 5
  fails. Note 111 §3 should say that adopting it restarts them, wherever their notes record the
  wait.
