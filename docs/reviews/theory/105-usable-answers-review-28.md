# Theory review 28 of note 105: what makes every answer to a research ask usable (round 14, reader B)

- **Reviewer:** thread "Review note 105 round 14 (reviewer B)", reader B of round 14 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 28: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 27), and the reviews of note 111.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 14 at `42d5460a`,
  in two commits under note 103 R3:
  - `1bc6e527`, the defect fix (method (b) of note 103 R2): brief 5's dominance test is restated
    as weak dominance over points (open values, operating-point instances, contexts of a row
    stated per context), with a sourced order applied at each point separately and a sourced
    aggregate taken in place of the instances. It also moves the "what runs" sentence from R4 to
    brief 5;
  - `42d5460a`, the side items of reviews 25 and 26: R4's exit taken from A4's count on entering
    A5, A5's first bullet bannered, R4's residual, R7's heading, the Governs lines of notes 105 and
    111 and their index rows.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A5's bullets, A6's several-unknown sentence, the history
    table "How the construction meets the history"); `procedure/ask.py` (the A4 and A5 parsers)
    and `procedure/tests/test_ask.py` (9 passed); every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W9, W10;
  - CLAUDE.md rules 1, 2 and 11 to 14 and its convention "Never leave two live versions";
    decisions 2026-11-26 "Research asks are constructed, not checked" and 2026-11-25 "The
    scheduler's objective is gain first, then bias";
  - notes 103 (R2, R3), 107 and 111 (§2's coordinates and its comparison at one reading; §3); note
    15 §7.18 rule 11;
  - reviews 25 and 26 of note 105, finding by finding, and through their tables reviews 1 to 24.
- **Method.** [`105-usable-answers-review-28-check.py`](105-usable-answers-review-28-check.py)
  (same directory; reads git objects only) prints every quote below, runs the examples of reviews
  25 and 26 through round 14's test, computes B1's two tables, and lists each stored draft's
  furthest step, A4 verdict, unseparated pairs and operating-point instances. I read both commits'
  diffs against round 13 (`f07267c8`) word by word, then the whole note.

## Question

Does round 14 resolve reviews 25 and 26? Read fresh, does the note stand?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**: no stored draft reaches A5 (check item 4). Round
  14 applies a sourced order among rows at each context of a row stated per context, as it does
  at each open value and instance. No source and no derivation in the note gives that, and it
  differs from note 111 §2, from review 26 B2's pass text, and from rule 11's own form for a row
  that varies over contexts. On one table A2 to A4 permit, brief 5 calls S dominated while a
  criterion of §3 item 2 (each row by its least value over contexts, then the order) ranks S
  strictly above X.
- **E1 to E3** are editorial. None changes an act on a stored case.
- **H1 and H2** are handed on to note 111.

**Reviews 25 B1 and 26 B1 are resolved**: weak dominance is restored ("at least as good … and
strictly better at one such point"). **Review 26 B2 is resolved for instances**: the order is
applied at each operating-point instance, as 26 B2 asked, and 26 B2's example now gives "not
dominated" (check item 1). **Review 25 B1's second place is resolved for instances but not for
contexts**: it asked brief 5 to name a scope "and make it agree with note 111 §2 or say why it
differs" (check item 2). Brief 5 names a scope, which differs from note 111 §2 for contexts, and
says nothing about why. That is B1.

**Nothing in note 105 depends on note 111.** As at round 13, its mentions are pointers or waits
(status line, §4, R4, R6, R7's list, brief 5's last sentences, §6, §7, §8). B1 is about brief 5's
own text.

**The tool.** Round 14 changes no file under `procedure/`. R4's new mechanism (the exit taken on
entering A5 from A4's count) can be built as written: `ask.py`'s A5 parser already reads A4's
`unseparated` list before it reads A5 (`ask.py` lines 177 to 183).

## Blocking finding

**B1. Brief 5 applies a sourced order at each context of a row stated per context, as if contexts
were states. No source or derivation gives that. It differs from note 111 §2 and from review 26
B2's pass text, and on one table it calls S dominated while a criterion of §3 item 2 ranks S
strictly above X. No live instance.**

- **What round 14 says** (check item 1): "Another option dominates it when, at every value A4
  leaves open …, and at every operating-point instance and every context of a row stated per
  context, it is at least as good on every objective row, and it is strictly better at one such
  point. Where an input row sources an order among rows …, the order is applied at each of those
  points separately, a tie on one row passing to the next".
- **What the governing texts and the pass texts say** (check item 2).
  - Note 111 §2: "Contexts and instances are where the game runs, not states it is uncertain
    between", and at one reading "rows are compared in that order, a tie on a row passing to the
    next; a row on which the two are traded off across its contexts does not pass". A row stated
    per context is compared there as a whole.
  - Review 26 B2's pass text: "A row stated per context is compared as a whole, and a row traded
    off across its contexts does not pass (note 111 §2). Across places, the comparison is Pareto."
  - Review 25 B1's pass text: name a scope "and make it agree with note 111 §2 or say why it
    differs".
  - Rule 11's own ordered rows are aggregates over contexts ("largest minimum of e_h over required
    contexts"), so the order it sources is among whole-build quantities, not within a context.

  Round 14 takes the per-point scope for contexts too and gives no reason. Its commit message
  says only that "a sourced order among rows is applied at each point separately".
- **Table 1: brief 5 and note 111 §2 disagree** (check item 2). Order r1 then r2; r1 stated per
  context over c1 and c2; r2 an aggregate. S scores r1 = (1, 1), r2 = 5. X scores r1 = (2, 1),
  r2 = 0.
  - Brief 5: at c1 X is ahead on r1; at c2 r1 ties and r2 puts S ahead. S is not dominated.
  - Note 111 §2: X is at least as good on r1 at every context and ahead at c1, so r1 does not tie
    and the order stops there. S is dominated.

  Brief 5 is meant to hold until note 111 is adopted (R6), and the two give opposite verdicts on
  whether the ask is sent.
- **Table 2: brief 5 calls S dominated where a §3 criterion ranks S strictly above X** (check item
  3). Order r1 then r2, both stated per context over c1 and c2. S scores r1 = (1, 1), r2 = (5, 1).
  X scores r1 = (2, 1), r2 = (0, 1).
  - Brief 5: at c1 X is ahead on r1; at c2 both rows tie. X is at least as good at every point and
    ahead at one, so S is dominated, and the ask fails D4.
  - Each row by its least value over the contexts, then the order: r1 ties at 1 and 1, and r2
    gives S 1 against X 0. S is ranked strictly above X. By the mean, X is ranked above.

  No input row sources how r1 is aggregated over its contexts ("no other weighting is used"), so
  any monotone aggregate is admissible. The least value is Wald's maximin, which §3 item 2 lists,
  and it is the form rule 11 itself gives its ordered rows. §3 item 2 and reviews 13 and 14 justify
  weak dominance as D4 because no criterion ranks the dominated act strictly above the one that
  dominates it. With a sourced order, that holds only if a tie on an earlier row cannot appear
  under one aggregate and vanish under another. Applying the order at each context hides exactly
  that case. A false D4 failure holds back an ask that every answer would leave usable, and the
  draft waits on note 111 while the status quo runs.
- **Note 111 §2's scope has the same gap** in table 1, in the other direction (H2). So the cure is
  not to copy note 111. What is missing is a derived statement of how a sourced order composes
  with a row stated per context.
- **It is reached in ordinary use.** A2 lets an author enter a row per context. `pick-reading`
  (check item 3) does so: `fidelity` is per step, and `evidence` cites rule 11's ranking "by
  their least e". Rule 11 puts feasibility, which includes rule 7(a), first ("Feasibility first:
  rules 1–10"). The stored A4 gives S, which "Fails rule 7(a) at 1,142 + 435 steps", no least e.
  Under round 14, a reader who takes rule 11's order as sourced between the two rows finds S
  dominated only if S's least e is at most the ordered options' 0.5. At the contexts where both
  decode, `fidelity` ties and `evidence` decides. Rule 11 itself ranks an infeasible build below
  every feasible one, whatever its e. Review 26 recorded this draft as "dominated under any reading
  of the order" at round 13. Round 14 makes it depend on an unmeasured value. The draft stops at
  A4, so no act changes.
- **For a pass**, either:
  - derive the per-context scope from the sources (state why the sourced order applies within a
    context, and why that is not a weighting across contexts), and say why it differs from note 111
    §2; or
  - state a test that holds under every monotone aggregate of a row stated per context. For
    example: a row stated per context, in a sourced order, decides the pair only where one option
    is strictly better at every context of it; where they are equal at every context, the tie
    passes to the next row; in every other case the pair is not decided by that row. Or give a
    sourced aggregate.

  Choosing between these is the note's, not this review's. Brief 5 has to name a scope that a §3
  criterion cannot contradict, or source the one it names.

## Earlier rounds' findings

**Reviews 25 and 26 (round 13).**

| Finding | Subject | At round 14 |
|---|---|---|
| 25 B1 (first place), 26 B1 | "better on one, for every value": strict gain at every open value | **Resolved.** "at least as good on every objective row, and it is strictly better at one such point". Review 25's (5, 6) against (5, 5) and review 26's example both give "dominated" (check item 1) |
| 25 B1 (second place), 26 B2 | scope of the sourced order across instances (and contexts) | **Resolved for instances**: the order is applied at each instance, as 26 B2 asked; 26 B2's table gives "not dominated". **Open for contexts**: B1 |
| 25 E1, 26 E3 | "what runs" in R4, not brief 5 | **Resolved.** Brief 5 ends "Meanwhile the status quo runs, dominated or excluded, until note 111 lands a replacement or note 109 settles one, and that note says so"; R4 says "Meanwhile the status quo runs." The move was made in the defect commit (E3) |
| 25 E2 | R7's heading "(A2–A6)" | **Resolved**: "(A1–A6)" |
| 25 E3, 26 E1 | A5's first bullet unnamed; exit triggered by the second unknown, not A4's count | **Resolved in substance**: R4's mechanism takes the exit "on entering A5, from that count … so the author never writes a second unknown", and §7 banners the first bullet. R4 and §7 now disagree on whether the bullet is struck or kept, and R7 still names the exit "for a second unknown" (E1) |
| 25 E4 | R4's residual does not say the count is the author's A4 list | **Resolved**: "The count of unseparated comparisons is the author's A4 list: a comparison left off it … gives one unknown and no exit, which R8's readers find as D5 (brief 5)" |
| 26 E2 | status line does not govern A6's struck sentence | **Resolved**: the status line and index row say "A6's cells and its several-unknown sentence" |
| 25 H1, 26 H1 (first half) | note 111 still governs the sentences note 105 R4 strikes | **Resolved** in note 111's status line and index row ("A5's and A6's several-unknown sentences are note 105 R4's") |
| 25 H2, 26 H1 (second half) | note 111 §3 does not list drafts failed at brief 5 | **Open** in note 111 (H1). Note 111 §3 names only "A5's exit for a draft with several unknowns" |
| 26 H1 (last sentence) | note 111 §2's order clause has B2's ambiguity across instances | **Open** in note 111 (H2) |

**Reviews 1 to 24.** Reviews 25 and 26 tabulate them, and I took their state from those tables.
Round 14 changed, of their resolving text, only brief 5's dominance sentence, R4's mechanism and
residual, R7's heading, the status line and §7's `research-asks.md` item. I rechecked findings
resolved there:
- 13 B1 and 14 B1 (weak dominance), reopened at round 13, are resolved again (above).
- 17 B1 and 18 B1 (Pareto across rows; a sourced order) still hold for rows without an order.
  With an order, B1 above applies.
- 18 B3 (instances as coordinates) holds.
- 21 B1 to 24 B2 stand as reviews 25 and 26 recorded them.
- 22 B1, 23 B1 and 24 B1 (several unknowns) are resolved by R4's exit, now taken from A4's count.
- The several-unknown sentences of 11 E5, 13 E4, 14 E5, 15 E3 and 16 E4 are struck or bannered by
  §7. One history row still states their content (E2).

## Checked (holds)

- **Weak dominance across open values.** At each open value the sourced order ranks the outcomes,
  and a §3 criterion then acts across the values. Per-value weak dominance in the order is then
  never contradicted by a criterion: whatever S attains at its worst value, X attains at least as
  much at the same value. This is the standard composition for states, and B1 does not touch it.
- **The instance scope** follows review 26 B2's argument, that the order is sourced as a ranking
  at one place where the game runs. "Gain first, then bias" is stated per scheduler. I found no
  source that orders rows across instances.
- **R4's exit from A4's count.** It needs only A4's `unseparated` list, which `ask.py` already
  parses and checks as option pairs. It removes the need to write a forbidden unknown. The
  residual names the one gap the count leaves.
- **Stored drafts** (check item 4). None reaches A5, none lists an unseparated pair (five
  `infinite_or_tie`, two `separated`, four at A1), and each has at most one operating-point
  instance. No stored act depends on B1 or on R4's exit.
- **§6** (note 102) is unchanged. Its D4 case has no order among rows, so B1 does not reach it.
- **Method.** Note 103 R2's alternation holds: round 13 used (a), and round 14 uses (b). R3's two
  commits hold, except E3.

## Editorial (no change to an act on a stored case)

- **E1. A5's first bullet is "replaced" and "struck" in R4, but "kept" in §7. R7 names the exit
  by a second unknown.** R4's mechanism: "this replaces A5's first bullet … (read beside R4 it
  holds …, and it gets the same banner), its 'three unknowns' sentence and A6's …, which are struck
  with a dated banner". §7: "A5's first bullet … kept, each with a dated banner". Say "kept, with
  the banner" in R4 too. R7's list says "A5's for a second unknown (R4)", while R4 now takes the
  exit before any unknown is written. Say "A5's for more than one unseparated comparison (R4)".
- **E2. A history row in `research-asks.md` still says "A5 makes three unknowns".** The row "49
  Q2(b) asked 'exists, finite and attained' as one part … | A5 makes three unknowns, and A6 gives
  each a 'not determined' cell" restates the sentence R4 strikes. R4 turns it into one P. §7 adds
  history rows "for §1's classes" but does not amend this one. Name it in §7 ("Never leave two live
  versions").
- **E3. A side item was fixed in the defect commit again.** The "what runs" move (25 E1, 26 E3) is
  in `1bc6e527`. The side commit says so ("M14 should count it here"), but note 103 R3 asks for
  separate commits so that M14's counts stay free of side fixes. Round 12 had the same slip
  (reviews 23 E4 and 24 E7).

## Handed on (outside note 105)

- **H1 (note 111 §3).** It still does not name the drafts that note 105 brief 5 fails for D4 or an
  excluded status quo, which wait on note 111 (reviews 24 H1, 25 H2 and 26 H1).
- **H2 (note 111 §2).** Its comparison of a row stated per context "as a whole" calls S dominated
  in B1's table 1, where the least value over contexts ties r1 and r2 then ranks S above X. Its
  order clause across instances (rows first) has the gap review 26 H1 named. Whatever brief 5
  settles in B1, note 111 §2 should settle the same way.
