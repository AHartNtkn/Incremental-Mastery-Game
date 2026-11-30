# Theory review 27 of note 105: what makes every answer to a research ask usable (round 14, reader A)

- **Reviewer:** thread "Review note 105 round 14 (reviewer A)", reader A of round 14 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 27: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round, and the reviews of note 111.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 14 at `42d5460a`,
  two commits under note 103 R3:
  - `1bc6e527`, the defect fix (method (b) of note 103 R2): brief 5's dominance test rederived and
    replaced whole;
  - `42d5460a`, the side items of reviews 25 and 26.
  The same commits' changes to note 111's status line and to the theory index were read for what
  they carry from note 105.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A5's bullets and exit, A6's several-unknown sentence and
    not-determined row); `procedure/ask.py`'s A4 and A5 parsers; every draft under
    `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W6, W9;
  - CLAUDE.md rules 1, 2, 11 to 14; decisions 2026-11-26 "Research asks are constructed, not
    checked" and 2026-11-25 "The scheduler's objective is gain first, then bias";
  - notes 103 (R2, R3, M14), 107, 109 and 111 (§2's terms, pair kinds, "On the cases"; §3); note
    15 §7.18 rule 11 ("Feasibility first … Then, in order");
  - reviews 25 and 26 finding by finding, and through their tables reviews 1 to 24.
- **Method.** [`105-usable-answers-review-27-check.py`](105-usable-answers-review-27-check.py)
  (same directory; reads git objects only) prints every quote below, puts brief 5's test beside
  round 13's and note 111's, computes B1's table both ways, and lists each stored draft's furthest
  step, A4 verdict and operating-point count, and the files the round changed. I read both
  commits' diffs against round 13 (`f07267c8`) word by word, then the whole note.

## Question

Does round 14 resolve reviews 25 and 26? Is brief 5's rederived D4 test weak dominance, with a
sourced order and aggregate applied so that two readers cannot split and nothing beyond the
sources is weighed?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance** at brief 5 (no stored draft reaches A5; check
  item 4), but in the shape of a stored draft (`pick-reading`). Round 14 applies a sourced order
  at each context of a row stated per context. A later row in the order then decides at the
  contexts where an earlier per-context row ties, although the earlier row already separates the
  pair as a whole. Under rule 11's "Feasibility first … Then, in order", a status quo that fails
  feasibility at some contexts and ranks higher on the later criterion is not found dominated.
  Note 111 §2 compares such a row as a whole, and review 26 B2's pass text asked for that. The
  round gives no source for the difference.
- **E1 to E4** are editorial. None changes an act on a stored case.
- **H1** is handed on to note 111.

The first half of reviews 25 B1 and 26 B1 is **resolved**: the test is weak dominance again
("at least as good on every objective row, and it is strictly better at one such point"). The
scope across operating-point instances (26 B2) is **resolved**: the order is applied at each
instance, and a sourced aggregate replaces the instances. The scope across contexts is B1.

## Blocking finding

**B1. Brief 5 applies a sourced order among rows at each context of a per-context row. A later
row then overrides a separation on an earlier per-context row, which the source orders first.
Note 111 §2 and review 26 B2 compare that row as a whole. No live instance.**

- **What round 14 says** (check item 1): "at every operating-point instance and every context of
  a row stated per context, it is at least as good on every objective row, and it is strictly
  better at one such point. Where an input row sources an order among rows …, the order is
  applied at each of those points separately, a tie on one row passing to the next, and replaces
  'every objective row' there".
- **What note 111 §2 says:** "rows are compared in that order, a tie on a row passing to the
  next; a row on which the two are traded off across its contexts does not pass". The tie is on
  the row, across its contexts. Review 26 B2's pass text: "A row stated per context is compared
  as a whole, and a row traded off across its contexts does not pass (note 111 §2)." Review 25
  B1's pass text: "make it agree with note 111 §2 or say why it differs." Round 14 does neither
  for contexts, and its commit message gives no reason.
- **Example** (check item 1). A sourced order: r1, stated per context (contexts c1 and c2), then
  r2, an aggregate over contexts. One instance, no open value. X: r1 = (1, 1), r2 = 0. S: r1 =
  (0, 1), r2 = 5.
  - Round 14: at c1, X is ahead on r1. At c2, r1 ties and r2 puts S ahead. X and S are each
    ahead at one point, so S is not dominated, and an ask whose not-determined row lands on S is
    sent.
  - Row as a whole (note 111 §2): on r1, X is at least as good at both contexts and better at
    c1, so X is ahead on r1 and r2 is never reached. S is dominated, and the ask fails.
- **The source orders rows, not contexts.** "A tie on one row passing to the next" means the
  later row is consulted only when the earlier one does not separate the pair. Here r1 separates
  them. Applying the order at each context lets r2's lead at c2 offset r1's lead at c1, which is a
  trade between r2 and r1. No input row sources that trade, so it is "other weighting", which the
  brief itself forbids. The instance scope is different: an order sourced as a ranking at one
  place where the game runs applies at each instance (review 26 B2's argument), and round 14 is
  right there. A context is not such a place. It is part of a row, and the row is what the order
  ranks.
- **It is reached in ordinary use, and it is the shape of a stored draft.** Note 15 §7.18 rule
  11 orders "Feasibility first: rules 1–10 …", then ranks the rest "in order". Rule 7 is among
  rules 1–10 and is stated per context. `pick-reading` enters it as the objective row `fidelity`,
  with `evidence` (rule 11's least e, an aggregate) as a second row. Note 111's "On the cases"
  says S fails rule 7(a) on `fidelity` and has no derived `evidence` value. If S's least e came
  out above the ordered options', round 14 would apply "Feasibility first" at each context: at a
  context where S decodes, `fidelity` ties and `evidence` puts S ahead. S would then pass brief 5
  as undominated, although it fails feasibility where the ordered options meet it. Read as a whole,
  `fidelity` separates them first and S is dominated. (Whether rule 7 should be a constraint row
  rather than an objective row is A2's question; brief 5 has to give the right verdict on the
  rows the author entered.) `pick-reading` stops at A4, so no ask is sent on it today. W1 counts
  the finding: "An input the tool's own rules reach from a state ordinary use produces counts as
  ordinary use".
- **For a pass:** the points are the open values and the operating-point instances, or the
  aggregate an input row sources across instances. A row stated per context stays a coordinate
  per context when no order is sourced. Where an order is sourced, at each point the rows are
  compared in that order, a row stated per context compared as a whole (at least as good at every
  context, ahead at one; equal at all, which passes to the next row; otherwise traded off, which
  does not pass). This is note 111 §2's text. If the author holds the per-context scope instead,
  the brief needs the source that applies the order within a row, and note 111 §2 must change
  with it.

## Earlier rounds' findings

**Reviews 25 and 26 (round 13).**

| Finding | Subject | At round 14 |
|---|---|---|
| 25 B1 (first place), 26 B1 | "better on one, for every value" narrowed D4 to strict gain at every open value | **Resolved.** "at every value A4 leaves open …, it is at least as good on every objective row, and it is strictly better at one such point". Example 25 1(a) (X = (5, 6), S = (5, 5) over two open values) now finds S dominated |
| 25 B1 (second place), 26 B2 | where the sourced order applies: at each instance or across instances | **Resolved for instances**: "applied at each of those points separately", and "the aggregate is taken in place of the instances". Example 26 B2 (r1 = (2, 1) against (1, 1), r2 = (0, 0) against (5, 5)) now finds S undominated, as 26 B2 argued it should. **Open for contexts** (B1): the points include contexts, which note 111 §2 and 26 B2's pass text do not |
| 25 E1, 26 E3 | "what runs" in R4, not brief 5 | **Resolved.** Brief 5 ends "Meanwhile the status quo runs, dominated or excluded, until note 111 lands a replacement or note 109 settles one, and that note says so"; R4 ends "Meanwhile the status quo runs." The move was made in the defect commit (E4) |
| 25 E2 | R7's heading "(A2–A6)" | **Resolved**: "(A1–A6)" |
| 25 E3, 26 E1 | A5's first bullet not named; exit triggered by a second unknown | **Resolved in substance.** R4: "`ask.py` takes A5's exit on entering A5, from that count, saving the draft (R7), so the author never writes a second unknown"; §7 names the bullet and banners it. The wording of R4 and R7 around it is E1 and E2 |
| 25 E4 | R4's residual: the count is the author's A4 list | **Resolved**: "a comparison left off it … gives one unknown and no exit, which R8's readers find as D5 (brief 5)" |
| 26 E2 | status line and index row do not govern A6's several-unknown sentence | **Resolved** in both |
| 25 H1, 26 H1 (first half) | note 111 governs the sentences 105 R4 strikes | **Resolved** in note 111's status line ("A5's and A6's several-unknown sentences are note 105 R4's") and index row |
| 25 H2, 26 H1 (second half) | note 111 §3 does not list drafts brief 5 fails | **Open** in note 111 (H1) |
| 26 H1 (last sentence) | note 111 §2's order clause across instances | **Open** in note 111 (H1) |

**Reviews 21 to 24 and 1 to 20.** I took their state from the tables of reviews 25 and 26 and
rechecked the findings whose resolving text round 14 changed: brief 5 and R4. Reviews 13 B1 and
14 B1 (weak dominance across contexts and open values), reopened in part by round 13, are
**resolved** again. Reviews 17 B1 and 18 B1 (Pareto across rows), 18 B3 (instances), 21 B1, 22
B2, 23 B2 and 24 B2 (a sourced order and aggregate) are resolved except for the scope across
contexts (B1). Reviews 21 E3, 22 E5, 23 E2 and 24 E3 (what runs after a brief 5 failure) are
resolved. Reviews 22 B1, 23 B1 and 24 B1 (several unknowns) stay resolved by R4's exit, now taken
on A4's count. Every other finding stays as reviews 25 and 26 record it: round 14 changed none of
its resolving text.

## Checked (holds)

- **Weak dominance** over open values, instances and contexts with no order sourced: at least as
  good at every point, strictly better at one. This is note 111 §2's "at least as good at every
  reading, ahead at one", with contexts and instances as coordinates, and it is the form reviews
  13 and 14 checked against Milnor's criteria (note 105 §3 item 2).
- **A sourced aggregate across instances** replaces them; with none, each instance is a point.
  The order at each instance follows review 26 B2's argument (an order is a ranking at one place
  where the game runs).
- **R4's exit on A4's count.** `ask.py`'s A5 parser can read A4's `unseparated` list before it
  reads A5 (review 26 recorded this), so the exit can be taken on entering A5 as written. The
  residual names the one gap the count leaves (E4 of review 25).
- **"What runs"** in brief 5 matches note 111 §2's "What runs" and note 109's index row. R4's
  shorter "the status quo runs" fits its exit, where S need not be dominated or excluded.
- **Stored drafts** (check item 4). None reaches A5 and none lists an unseparated pair; each has
  at most one operating-point instance. Neither B1 nor any R4 exit changes a stored act.
- **Dependence on note 111.** Brief 5's test is stated in note 105's own terms; the remaining
  mentions of note 111 are pointers or waits (status line, §4, R4, R6, brief 5's last sentences,
  §6, §7, §8). B1 is a defect in brief 5's statement, not a dependence; it is a disagreement with
  note 111 that brief 5 must either remove or justify, since the two will check the same D4.
- **Method.** Note 103 R2's alternation holds: round 13 used (a), round 14 uses (b), and the
  defect commit replaces brief 5's test whole. The round changed only note 105, note 111's status
  line and the index (check item 4).

## Editorial (no change to an act on a stored case)

- **E1. R4's mechanism says the first bullet is replaced and struck; §7 says it is kept.** R4:
  "this replaces A5's first bullet 'One unknown per unseparated comparison' (read beside R4 it
  holds, …, and it gets the same banner), its 'three unknowns' sentence and A6's 'With several
  unknowns …', which are struck with a dated banner". The relative clause attaches "struck" to
  all three. §7: "A5's 'three unknowns' sentence and A6's 'With several unknowns' sentence
  struck, and A5's first bullet … kept, each with a dated banner". Say in R4 that the bullet is
  kept under the banner and the other two are struck, and drop "replaces" for the bullet.
- **E2. R7 still names the exit "A5's for a second unknown (R4)".** R4 now takes it on entering
  A5, from A4's count, "so the author never writes a second unknown". Name it as R4 now builds it,
  for example "A5's, for more than one unseparated comparison (R4)".
- **E3. "Replaces 'every objective row' there" leaves rows outside the order unplaced.** Where a
  source orders some objective rows (rule 11 orders its tie-breaks) and the draft has another
  objective row the order does not name, the text does not say whether that row is compared
  beside the ordered block (Pareto) or dropped. Say that rows outside a sourced order stay
  coordinates of their own.
- **E4. A side item went into the defect commit.** The defect commit `1bc6e527` also moved R4's
  "what runs" sentence to brief 5 (check item 3), which reviews 25 E1 and 26 E3 raised as side
  items. The side commit says so and asks M14 to count it there. Note 103 R3 asks for two commits
  so that M14's counts attribute; the next round should keep side items out of the defect commit.

## Handed on

- **H1 (note 111).** §3 still names only A5's several-unknown exit as waiting on note 111, not
  the drafts that brief 5 fails for D4 or an excluded status quo (reviews 24 H1, 25 H2 and 26 H1).
  §2's order clause does not say whether it applies at each operating-point instance (review 26
  H1). If brief 5 keeps the per-context scope of B1, §2's "a row on which the two are traded off
  across its contexts does not pass" disagrees with it; whichever scope is sourced, the two notes
  should state the same one.
