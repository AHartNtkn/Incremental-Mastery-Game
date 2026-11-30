# Theory review 29 of note 105: what makes every answer to a research ask usable (round 15, reader A)

- **Reviewer:** thread "Review note 105 round 15 (reviewer A)", reader A of round 15 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 29: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round, and the reviews of note 111.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 15 at `cd52c0ef`,
  two commits under note 103 R3:
  - `2e83eae0`, the defect fix (method (a) of note 103 R2): brief 5's order clause patched. The
    order is applied at each point (open value and operating-point instance), not at each context.
    Within the ordered block, a row decides by itself only where X is strictly better at every
    context of it. A sourced aggregate over contexts replaces the contexts. Rows outside the order
    stay as coordinates of their own;
  - `cd52c0ef`, the side items of reviews 27 and 28 (R4's kept bullet, R7's exit name, §7's history
    row).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A5's bullets, A6, the history row "49 Q2(b)");
    `procedure/ask.py`'s A4 and A5 parsers; every draft under `docs/ask-drafts/`;
  - CLAUDE.md rules 1 to 3 and 11 to 14; decisions 2026-11-26 "Research asks are constructed, not
    checked" and 2026-11-25 "The scheduler's objective is gain first, then bias";
  - notes 103 (R2, R3), 107 (R1: a round passes only when both readers report nothing) and 111
    (§2's comparison at one reading, "On the cases"); note 15 §7.18 rule 11; note 105 §3 item 2
    (Milnor's criteria);
  - reviews 27 and 28 finding by finding, and through their tables reviews 1 to 26.
- **Method.** [`105-usable-answers-review-29-check.py`](105-usable-answers-review-29-check.py)
  (same directory; reads git objects only) prints every quote below. It tests the brief's claim
  that no aggregate can contradict its test, by exhaustive search over 21,222 small tables of an
  ordered block and a random search of 6,000 whole tables (several points, rows outside the
  order). It runs reviews 27 and 28's tables under round 15 with what the least value, the mean
  and the greatest give, and lists the files each commit changed. I read both commits' diffs
  against round 14 (`42d5460a`) word by word, then the whole note.

## Question

Does round 15 resolve reviews 27 and 28? Is brief 5's ordered-block test one that no aggregate of
a row's contexts can contradict, as it claims? Read fresh, does the note stand?

## Verdict

Not accepted, on editorial findings only (note 107 R1: a round passes only when both readers report
nothing).
- **No blocking finding.** The shared B1 of reviews 27 and 28 is **resolved**. The ordered-block
  test is sound: where it says X is at least as good, no aggregate in the class ranks S strictly
  above X (0 of 21,222 tables). It is also exact: where it says X is not, some aggregate in the
  class does rank S above (0 exceptions). The whole test is weak dominance under every aggregate
  assignment (0 of 2,534 dominated cases in 6,000 random tables).
- **E1** is editorial but must be fixed. The brief's one-line derivation of its test is false in
  most cases of the kind it names. The test is exact only because the class admits aggregates that
  weight some contexts and not others, which none of the three it names does. No verdict changes.
- **E2** is editorial.
- **H1** is handed on to note 111.

**The coordinator's account of the author's argument**, that review 27's table 1 now gives "not
dominated", which "agrees with maximin" and differs from my earlier pass text. The verdict is right
and my earlier pass text was wrong. But the verdict does not agree with maximin. On that table
(order r1 then r2; X: r1 = (1, 1), r2 = 0; S: r1 = (0, 1), r2 = 5), the least value gives r1 1
against 0, so maximin ranks **X** strictly above S, and so does the mean (check item 4). The
aggregate that ranks S above is the greatest (r1 ties at 1, then r2 gives 5 against 0), and so does
the value at c2. That one aggregate in the class contradicts "S dominated" is what makes "not
dominated" right. My review 27 B1 pass text ("a row stated per context compared as a whole") would
have called S dominated there, and the greatest contradicts it. I withdraw that pass text. Review
28 H2 named the same gap from the other side. The note's text makes no claim about maximin on this
table, so there is no finding here.

## Brief 5's claim, derived

Fix one point. The ordered block is rows r1, …, rk, each a vector over its contexts, or a scalar
where an input row sources its aggregate. A criterion picks for each row an aggregate f_i in the
class: f_i never falls when a context rises, and rises when every context rises. The criterion then
ranks the rows' aggregates lexicographically. Round 15's test: (a) X ≥ S at every context of every
block row, or (b) for some j, X > S at every context of r_j and X ≥ S at every context of every
earlier row.

- **Sound.** Under (a), f_i(X_i) ≥ f_i(S_i) for every i, so X is at least S lexicographically.
  Under (b), f_i(X_i) ≥ f_i(S_i) for i < j, and f_j(X_j) > f_j(S_j) because every context rises. So X
  is strictly above S lexicographically, whatever f_j is. No aggregate assignment contradicts the
  test.
- **Exact, given the class as defined.** Suppose (a) and (b) both fail. Let k be the first block
  row with a context c where X < S; it exists because (a) fails. Every row i < k has X ≥ S at every
  context. None has X > S at every context, or (b) would hold at that i, so each has a context c_i
  where X = S. The value at c_i (or the least value over the contexts where they are equal) never
  falls and rises when every context rises, so it is in the class. It ties rows 1 to k − 1, and
  the value at c then puts S above on r_k. So S is ranked strictly above X by an aggregate of the
  class.
- **Only through unequal weightings.** The step that makes the test exact needs an aggregate that
  ignores the contexts where X is ahead. The least value, the mean and the greatest treat contexts
  alike, and for them the test is sound but stricter than it needs to be: in 2,166 of the 21,222
  tables the test fails while none of the three ranks S above X (check item 2). Example: X: r1 =
  (3, 2), r2 = 0; S: r1 = (1, 2), r2 = 5. All three rank X above on r1. The value at c2 ties r1 and
  r2 then ranks S above. With no input row sourcing how contexts are weighted, an unequal weighting
  is as admissible as an equal one, and the brief's no-order case (X at least as good at every
  context, strictly better somewhere) already treats contexts that way. So the class is right, and
  the test is the one the sources give. The brief's own explanation of why (E1) does not say this.
- **Across points.** The aggregate assignment is fixed across points, so X is at least as good at
  every point under every assignment. Any §3 criterion across points then never ranks S above X,
  and some assignment puts X strictly above where X differs. This is weak dominance as reviews 13
  and 14 checked it against Milnor's criteria, and the random search finds no exception (check
  item 5).

## Earlier rounds' findings

**Reviews 27 and 28 (round 14).**

| Finding | Subject | At round 15 |
|---|---|---|
| 27 B1, 28 B1 | the sourced order applied at each context of a per-context row | **Resolved** by 28's second route. The order is applied at each point, and a block row decides by itself only where X is strictly better at every context; the test is sound and exact (above). 27's table 1 and 28's tables 1 and 2 all give "not dominated". In each, one of min, mean and max ranks S above X (check item 4). 27's pass text is withdrawn (Verdict) |
| 28 B1, `pick-reading` | the draft's D4 verdict turns on an unmeasured e | **As before, and not brief 5's.** No row of `pick-reading` sources rule 11's order or its feasibility; `evidence` cites only "rule 11 ranks builds by their least e". With no sourced order, `fidelity` per step and `evidence` give "dominated if S's least e is at most 0.5, traded off if above", which is note 111's "On the cases". Rule 7(a) is in rule 11's feasibility list, so `fidelity` belongs as a constraint, which is A2's question (as review 27 said) and brief 5's "entered in the form it states". The draft stops at A4, so no act changes |
| 27 E1, 28 E1 (first half) | R4 says the bullet is replaced and struck; §7 says kept | **Resolved**: R4 "A5's 'three unknowns' sentence and A6's … are struck, and A5's first bullet … is kept …, each with a dated banner" |
| 27 E2, 28 E1 (second half) | R7 names the exit by a second unknown | **Resolved**: "A5's, for more than one unseparated comparison (R4)" |
| 27 E3 | rows outside a sourced order left unplaced | **Resolved**: "rows outside the order stay coordinates of their own, compared context by context", and "X dominates when it is at least as good on the block and on every other row at every point" |
| 27 E4, 28 E3 | a side item in the defect commit | **Resolved.** The side commit holds R4, R7 and §7. The one side item in the defect commit is 27 E3, a clause of the sentence the defect commit rewrote: the new test's "on the block and on every other row" cannot be stated without placing those rows. The commit message says so |
| 28 E2 | history row "49 Q2(b)" still says "A5 makes three unknowns" | **Resolved**: §7 names the row, "whose 'A5 makes three unknowns, and A6 gives each a "not determined" cell' becomes one indicator whose P conjoins the three facts (R4)" |
| 27 H1, 28 H1 | note 111 §3 does not list drafts brief 5 fails | **Open** in note 111 (H1) |
| 27 H2, 28 H2 | note 111 §2's comparison of a per-context row as a whole | **Open** in note 111 (H1) |

**Reviews 1 to 26.** I took their state from the tables of reviews 27 and 28. Round 15 changed, of
their resolving text, only brief 5's order clause, R4's mechanism sentence, R7's list and §7's
`research-asks.md` item. Reviews 13 B1 and 14 B1 (weak dominance across contexts and open values)
stay resolved: the no-order case is unchanged in substance, and the ordered case is weak dominance
under every aggregate (above). Reviews 17 B1 and 18 B1 (Pareto across rows) hold for rows without
an order and for rows outside one. 18 B3 and 26 B2 (instances) hold: "at each operating-point
instance (or … at that aggregate)". 21 B1, 22 B2, 23 B2, 24 B2 and 25 B1 (a sourced order and
aggregate) are resolved with 27 B1 and 28 B1. 22 B1, 23 B1 and 24 B1 (several unknowns) stay
resolved by R4's exit. Every other finding stays as reviews 27 and 28 record it.

## Checked (holds)

- **The test is unambiguous.** Every term in the ordered-block test is a comparison at a context
  or of a sourced aggregate, so two readers applying it to one table cannot split. What a reader
  can still split on is whether a row sources an order or an aggregate, and R2 settles that by
  quote.
- **The sourced-aggregate case.** "A row stated per context is compared context by context unless
  an input row sources its aggregate over contexts …, in which case the aggregate is its value."
  A scalar row is a one-context row, so (a) and (b) apply unchanged, and the derivation above
  covers it.
- **Instances and open values** are points, with a sourced aggregate across instances taken in
  their place, as reviews 26 to 28 accepted.
- **Stored drafts.** None reaches A5, none lists an unseparated pair, and each has at most one
  operating-point instance (review 27's check item 4, run at `cd52c0ef`). No stored act depends on
  round 15.
- **Method.** Note 103 R2's alternation holds: round 14 used (b), and round 15 uses (a). Each commit
  changed only note 105 (check item 6). The status line names round 15 and its method; the index
  row carries no round number.
- **Dependence on note 111.** As at round 14, note 105's mentions of note 111 are pointers or waits.
  Brief 5 now states its own D4 test with its derivation, and it is the test readers apply until
  note 111 is adopted (R6).

## Editorial (no change to an act on a stored case)

- **E1. Brief 5's derivation of its test is false where it generalises, and it leaves out what
  makes the test exact.** The brief says: "a row on which X is ahead at some contexts and equal at
  others is ahead under the mean but tied under the least value, which passes to the next row
  (review 28's table 2), so only a row on which X is strictly better at every context decides the
  block by itself". The least value ties such a row only when the equal context is where both rows
  reach their least value. Among rows over two contexts (values 0 to 3) on which X is ahead at some
  and equal at others, 28 of 48 are not tied under the least value (check item 3). Example: X =
  (3, 2), S = (1, 2) gives least values 2 and 1, so X is ahead. The aggregate that ties every such
  row is the value at a context where they are equal (or the least value over those contexts), and
  it is in the brief's class. It is also the reason the test is exact: with only the three
  aggregates the parenthesis names, all of which treat contexts alike, the test would be stricter
  than needed (2,166 tables; derivation above). A reader who takes the parenthesis as the class, as
  the summary passed to this review did ("the class {least value, mean, greatest}"), finds the claim
  "This is the test that no aggregate … can contradict" too strong. To fix: give that witness, and
  say that the class includes aggregates that weight some contexts and not others, since no input
  row sources how contexts are weighted. That is the same reading the no-order case already uses.
- **E2. The brief paraphrases rule 11's feasibility as "a build meeting rules 1–10 at every
  context".** Rule 11's list is longer ("rules 1–10, H1–H8 of note 38, P's anchors, compulsory
  gates, conformance, forcing, acyclicity and lesson availability, parameter coverage (rule 12), and
  fixed columns …"). "At every context" is the note's reading of what feasibility means, not rule
  11's text. As an example of a sourced aggregate it should quote the rule, or say "its feasibility
  list" (R2's own standard for what a row may say).

## Handed on (outside note 105)

- **H1 (note 111 §2, §3).** §2 still decides a row stated per context "as a whole" ("a row on which
  the two are traded off across its contexts does not pass"), so a row on which X is ahead at some
  contexts and equal at others decides. Review 28's table 1 (X: r1 = (2, 1), r2 = 0; S: r1 = (1,
  1), r2 = 5) is then "dominated" under §2, while the least value ranks S above X (check item 4).
  Brief 5 now gives the test that no aggregate contradicts, and note 111 §2 should state the same
  one. §3 still does not name the drafts that brief 5 fails for D4 or an excluded status quo
  (reviews 24 to 28).
