# Theory review 30 of note 105: what makes every answer to a research ask usable (round 15, reader B)

- **Reviewer:** thread "Review note 105 round 15 (reviewer B)", reader B of round 15 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 30: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 29).
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 15 at `cd52c0ef`,
  in two commits under note 103 R3:
  - `2e83eae0`, the defect fix (method (a) of note 103 R2): brief 5's order clause patched for
    reviews 27 and 28's shared B1. The order applies at each point (open value, operating-point
    instance), not at each context; within the ordered block a row stated per context decides by
    itself only where X is strictly better at every context; rows outside the order stay
    coordinates of their own;
  - `cd52c0ef`, the side items of reviews 27 and 28: R4's bullet kept under the banner, R7's
    exit label, §7's history row 49 Q2(b).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9; `procedure/ask.py`; every draft under `docs/ask-drafts/`
    (none changed since round 14);
  - CLAUDE.md rules 1, 2, 11 to 14 and "Never leave two live versions"; decision 2026-11-26
    "Research asks are constructed, not checked";
  - notes 103 (R2, R3 and the residual on classing items at fix time), 107 (R1: a round passes
    only when both readers report nothing), 111 (§2's coordinates and comparison at one reading,
    at `cd52c0ef`) and note 15 §7.18 rule 11;
  - reviews 27 and 28 in full, finding by finding, and through their tables reviews 1 to 26.
- **Method.** [`105-usable-answers-review-30-check.py`](105-usable-answers-review-30-check.py)
  (same directory; reads git objects only) prints every quote below, writes round 15's block test
  as a function, runs the tables of reviews 26 B2, 27 B1 and 28 B1 through it, and searches every
  table of up to three ordered rows of one or two contexts (16,190 tables) for a choice of
  aggregate per row that contradicts the test, and for a pair the test leaves undecided that no
  aggregate separates. I read both commits' diffs against round 14 (`42d5460a`) word by word,
  then brief 5, R4, R6, R7, §6 and §7 whole, and the rest of the note against round 14.

## Question

Does round 15 resolve reviews 27 and 28? Does its claim hold that no aggregate of a row's contexts
in its class can contradict the test, and is that the right class? Read fresh, does the note stand?

## Verdict

Not accepted, on editorial items only (note 107 R1: a round passes only when both readers report
nothing).
- **No blocking finding.** The shared B1 of reviews 27 and 28 is **resolved** by review 28's
  second route. The claim holds by derivation and by search: wherever the test finds X at least as
  good on the ordered block, no choice of aggregates from its class ranks S above X; and wherever
  it does not, an aggregate in the class (a projection, or the least value) ranks S above X, so the
  test is also the sharpest one the class allows (check item 3: 0 and 0 counterexamples).
- **The class is the right one, but the note does not say why** (E1). The test's second branch
  needs the condition "rise when every context rises". My review 28 wrote "any monotone
  aggregate"; that was too wide, since a monotone aggregate that does not rise (a threshold)
  contradicts the second branch (check item 4). The condition follows from the row being an
  objective, and the note should state that.
- **E1 to E4** are editorial. None changes an act on a stored case: no stored draft reaches A5,
  and round 15 changed no draft and no file under `procedure/`.
- **H1 and H2** are handed on to note 111.

## The claim, checked

**The test** (check item 1). At a point, X is at least as good on the ordered block when (A) X is
at least as good at every context of every block row, or (B) for some block row j, X is strictly
better at every context of j and at least as good at every context of every earlier row. X
dominates when that holds, and X is at least as good on every other row, at every point, and
strictly better somewhere.

**Soundness, by derivation.** Let each block row be aggregated by any f that never falls when a
context rises and rises when every context rises (a different f per row is allowed). Under (A),
f(X) ≥ f(S) on every row, so comparing in order never puts S ahead. Under (B), rows before j give
f(X) ≥ f(S): if one is strict, X is ahead; if all tie, X's row j is above S's at every context, so
f(X) > f(S) there by the rising condition, and X is ahead. In neither case does the order rank S
above X at the point. Across points the comparison stays Pareto, as reviews 27 and 28 checked.

**Exactness, by derivation.** If neither branch holds at a point, let j be the first block row
where S is above X at some context. Every earlier row has X at least as good at every context and,
since (B) fails for it, equal at some context. Projecting each earlier row onto a context where
they are equal, and row j onto a context where S is above, ranks S above X. Projections are in the
class (they never fall and they rise when every context rises). So the test leaves undecided
exactly the pairs some aggregate of the class would rank the other way: it is not more cautious
than the class requires.

**By search** (check item 3). Over 16,190 tables (one to three ordered rows, one or two contexts
each, values 0 to 2, and 0 to 1 with three rows), with each row's aggregate chosen independently
from the least value, the mean, the greatest, both projections and two weighted means: the test
found X at least as good where some aggregate put S above X in 0 tables, and failed to find it
where no aggregate did in 0 tables.

**The earlier tables** (check item 2), each now consistent with the class:
- 26 B2: S is not dominated (X ahead at one instance, S at the other), as 26 B2 argued.
- 27 B1 (X r1 = (1, 1), r2 = 0; S r1 = (0, 1), r2 = 5): not dominated. The least value and the
  mean rank X above; the greatest ranks S above. With rule 11's feasibility sourced as an
  aggregate (a build meeting rules 1–10 at every context), r1 is X 1 against S 0 and S is
  dominated, which is review 27's case. The test reaches review 27's verdict where the source
  gives the aggregate, and does not reach it where none does.
- 28 table 1 and table 2: not dominated. The least value ranks S above X in both; the mean and the
  greatest rank X above. Round 14 called table 2 dominated, which was review 28's B1.

**Which class.** The coordinator's brief names the class {least value, mean, greatest}. The note's
text names the class by its two properties and gives those three in parentheses as examples. Read
that way, the claim holds as above. With the three alone the test is still sound, but it is more
cautious than they require: on one row X (0, 1) against S (1, 0) none of the three ranks S above
X, while the projection onto the second context does (check item 4). The note should say the
three are examples (E1).

The rising condition is what the second branch rests on. A monotone aggregate without it breaks
the branch: with r1 X (2, 2) against S (1, 1) and r2 X 0 against S 5, the test finds S dominated,
while r1 aggregated as "every context at least 1" ties at 1 and r2 then puts S ahead (check item
4). So the class is not "any monotone aggregate", as review 28 wrote. It is the right class: an
objective row scores more as better at each context, and an aggregate under which an option better
at every context is no better on the row does not score that objective. A threshold of that kind is
a constraint (rule 8's "e_h > 0 at every required commit context" is one of rule 11's feasibility
conditions), and enters only as a constraint row or as a sourced aggregate, which brief 5 already
handles. That is the argument E1 asks the note to state.

## Earlier rounds' findings

**Reviews 27 and 28 (round 14).**

| Finding | Subject | At round 15 |
|---|---|---|
| 27 B1, 28 B1 | the order applied at each context of a per-context row | **Resolved** by 28's second route: the order applies at each point (open value, instance); within the block a per-context row decides by itself only where X is strictly better at every context; a sourced aggregate over contexts replaces the contexts. Sound and exact for the stated class (above). 27's feasibility case is dominated once rule 11's aggregate is an input row; whether `pick-reading` enters it is A2's and R8 brief 2's |
| 27 B1 / 25 B1 pass text | agree with note 111 §2 or say why it differs | **Resolved in substance**: the brief now derives its test (no aggregate of the class contradicts it). It does not name that note 111 §2 gives the other verdict on 27 B1's and 28's table 1 (E4, H2) |
| 27 E1, 28 E1 (first half) | R4: A5's first bullet "replaced" and "struck", §7 "kept" | **Resolved**: R4 "A5's 'three unknowns' sentence and A6's … are struck, and A5's first bullet … is kept …, each with a dated banner"; matches §7 |
| 27 E2, 28 E1 (second half) | R7 names the exit "for a second unknown" | **Resolved**: "A5's, for more than one unseparated comparison (R4)" |
| 27 E3 | rows outside a sourced order unplaced | **Resolved**: "rows outside the order stay coordinates of their own, compared context by context". Its wording against the aggregate clause is E2 |
| 27 E4, 28 E3 | side items in the defect commit | **Holds this round.** The defect commit carries 27 E3's fix, which it classes as part of the clause being patched ("on the same sentence"); the new test cannot state what X must do on the other rows without placing rows outside the block, so it is a fix on the question. Note 103's residual leaves the class to the author at fix time. Every other side item is in `cd52c0ef` |
| 28 E2 | history row 49 Q2(b) | **Resolved**: §7 now names it, "becomes one indicator whose P conjoins the three facts (R4)" |
| 27 H1, 28 H1 | note 111 §3 does not list drafts brief 5 fails | **Open** in note 111 (H1) |
| 28 H2 | note 111 §2 compares a per-context row "as a whole" | **Open** in note 111 (H2), now with brief 5's derivation to settle it by |

**Reviews 1 to 26.** Reviews 27 and 28 tabulate them, and I took their state from those tables.
Round 15 changed, of their resolving text, only brief 5's order clause, R4's mechanism sentence,
R7's exit list, the status line and §7's history-row item. I rechecked those:
- 13 B1, 14 B1, 25 B1 and 26 B1 (weak dominance): the test is still "at least as good … and
  strictly better somewhere", across points and, with no order, across contexts and rows.
- 17 B1, 18 B1 (Pareto across rows) and 18 B3 (instances as coordinates) hold; rows outside an
  order are Pareto beside the block.
- 21 B1 to 24 B2 and 26 B2 (a sourced order and aggregate): the order is at each point, an
  aggregate across instances replaces them, and 26 B2's table gives 26 B2's verdict.
- 22 B1, 23 B1, 24 B1 (several unknowns): R4's exit on A4's count, unchanged.
- The several-unknown sentences (11 E5 to 16 E4) are struck or bannered by §7, and the last
  history row that stated them is now named.

## Checked (holds)

- **The derivation sentence.** "A row on which X is ahead at some contexts and equal at others is
  ahead under the mean but tied under the least value, which passes to the next row (review 28's
  table 2)": check item 2 gives least −1, mean +1 on that table.
- **Rule 11's forms.** "Its e is the least e_h over required contexts" matches rule 11's "largest
  minimum of e_h over required contexts". A sourced aggregate over contexts is a single value, so
  branch (B)'s "strictly better at every context" reads as strictly better on the aggregate.
- **Method.** Note 103 R2's alternation holds: round 13 (a), round 14 (b), round 15 (a), and the
  status line says "(method (a), brief 5's order clause patched". R3's two commits hold (above).
- **Stored drafts** (check item 1 and `git diff 42d5460a cd52c0ef`): no draft and no file under
  `procedure/` changed. None reaches A5, so no stored act depends on brief 5's test.
- **Dependence on note 111.** Its mentions in note 105 are still pointers or waits (status line,
  §4, R4, R6, R7, brief 5's last sentences, §6, §7, §8).

## Editorial (no change to an act on a stored case)

- **E1. The class is stated, not argued, and its three examples read as the class.** "Among those
  that never fall when a context rises and rise when every context rises (the least value, which is
  Wald's maximin and rule 11's form; the mean; the greatest)". Branch (B) rests on the rising
  condition, which a threshold aggregate lacks (above). State why the class is the objective's own:
  an aggregate under which an option better at every context is no better does not score the row as
  an objective, and threshold forms are constraint rows or sourced aggregates. Say "for example"
  before the three, and that projections are in the class (which is what makes the test the
  sharpest). Also, "Wald's maximin" names a criterion across states, and note 111 §2 says
  "Contexts and instances are where the game runs, not states it is uncertain between"; "the least
  value, rule 11's form" suffices.
- **E2. "Compared context by context" for rows outside the order omits the aggregate clause.**
  Earlier in the same paragraph a row stated per context is compared context by context "unless an
  input row sources its aggregate over contexts …, in which case the aggregate is its value". The
  later "rows outside the order stay coordinates of their own, compared context by context" can be
  read as overriding that for an unordered row with a sourced aggregate. Say "compared as above" or
  drop "compared context by context".
- **E3. The quote of rule 11 is not its text.** Brief 5 quotes rule 11's "Feasibility first … then
  in order"; rule 11 reads "Feasibility first: rules 1–10, … Then, in order:" (check item 5). R2 of
  this note asks that rows quote the source's own text; quote "Feasibility first" and "Then, in
  order" separately, or drop the quotation marks.
- **E4. Brief 5 does not say that note 111 §2 differs.** On review 27's example and review 28's
  table 1, note 111 §2 ("a row on which the two are traded off across its contexts does not pass")
  compares r1 as a whole and finds S dominated; brief 5 finds S not dominated, and its derivation
  shows note 111 §2's verdict is contradicted by the greatest value (27's example) or the least
  value (28's table 1). Review 25 B1's pass text asked brief 5 to agree with note 111 §2 or say why
  it differs. One sentence naming the difference and pointing to H2 would close it.

## Handed on (outside note 105)

- **H1 (note 111 §3).** It still does not name the drafts that note 105 brief 5 fails for D4 or an
  excluded status quo (reviews 24 H1 to 28 H1).
- **H2 (note 111 §2).** Its "rows are compared in that order, a tie on a row passing to the next;
  a row on which the two are traded off across its contexts does not pass" treats a row on which X
  is ahead at some contexts and equal at the rest as separating the pair. Some aggregate of the
  class ties such a row (the least value in 28's table 1, the greatest in 27's example), and the
  next row then ranks S above X. Note 111 §2 should take brief 5's block test, so that the two
  notes give one D4.
