# Theory review 31 of note 105: what makes every answer to a research ask usable (round 16, reader A)

- **Reviewer:** thread "Review note 105 round 16 (reviewer A)", reader A of round 16 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 31: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 16 at `d8e0ff34`,
  one side commit under note 103 R3 (reviews 29 and 30 found no defect, so there is no defect
  commit and R2's alternation has nothing to alternate).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 and `procedure/ask.py`; every draft under `docs/ask-drafts/`
    (none changed);
  - CLAUDE.md rules 1, 2, 11 to 14; decision 2026-11-26 "Research asks are constructed, not
    checked";
  - notes 103 (R2, R3), 107 (R1: a round passes only when both readers report nothing), 111 (§2
    at its round 3, `e2542f4`, and at round 4, as on main at `d8e0ff34`), note 15 §7.18 rule 11,
    note 46 §5;
  - reviews 29 and 30 in full, item by item.
- **Method.** [`105-usable-answers-review-31-check.py`](105-usable-answers-review-31-check.py)
  (same directory; reads git objects only) prints every quote and count below: that the test's
  own clauses are word for word those of round 15, the new quotes in their sources, a search of
  16,190 ordered-block tables for soundness and exactness over the class as now stated, the
  witness the brief names on 768 rows, and the two tables brief 5 now cites against note 111 §2.
  I read the commit's diff against round 15 (`cd52c0ef`) word by word, then the whole note.

## Question

Does round 16 resolve the editorial items of reviews 29 and 30, and is it editorial only? Read
fresh, does the note stand?

## Verdict

**Pass.** No blocking finding and no editorial finding. Every item of reviews 29 and 30 is
resolved, and the commit changes no rule, no test and no act: the test's clauses are the same
text as at round 15 (check item 1), and what changed is the statement of the class it is exact
for, the quotes, the scope of one phrase, and a sentence naming where note 111 §2 differed. One
item is handed on to note 111 (H1).

## Items of reviews 29 and 30

| Item | Subject | At round 16 |
|---|---|---|
| 29 E1, 30 E1 | the class stated, not argued; three examples read as the class; the derivation sentence false in general; "Wald's maximin" | **Resolved.** The class is stated by its two properties ("never lower when a context rises, and higher when every context rises"); "the least value (rule 11's form), the mean and the greatest are examples, not the class"; it includes "the value at a single context", because no input row weights the contexts. It is argued as the objective's own, with a threshold sent to "a constraint row or a sourced aggregate" (30 E1's argument). The exactness sentence now names the witness 29 E1 asked for ("the value at a context where they are equal ties the row"), which holds on all 768 such rows (check item 4); the false "tied under the least value" is gone. "Wald" no longer appears in brief 5 (check item 2). Over the class as stated, the test is sound and exact on 16,190 tables (0 and 0, check item 3) |
| 29 E2, 30 E3 | rule 11 paraphrased or misquoted | **Resolved.** "Feasibility first", "Then, in order" and "largest minimum of e_h over required contexts" are each rule 11's text (check item 2). The paraphrase "a build meeting rules 1–10 at every context" is gone. Note 46 is cited unquoted ("note 46's gain, then bias"), which its §5 heading supports |
| 30 E2 | rows outside the order "compared context by context" | **Resolved**: "compared as above", which takes in the sourced-aggregate clause |
| 30 E4 | brief 5 does not say note 111 §2 differs | **Resolved.** The brief names note 111 §2 at its round 3, says it finds S dominated on review 27's example and review 28's table 1 where brief 5 does not, and names the aggregate that contradicts each verdict: the greatest on 27's example (r1 ties at 1), the least on 28's table 1 (r1 ties at 1). Both hold (check item 5). "Note 111 adopts this test" is true at its round 4: §2 states the block test and calls it "note 105 R8 brief 5's test" |
| 29 H1, 30 H1, 30 H2 | note 111 §2 and §3 | Note 111's; §2's comparison is now brief 5's (above). §3's list of drafts brief 5 fails is unchanged and stays with note 111 |

**Editorial only.** The commit changes one file, the note (check item 1). The point clause, the
no-order test, the two branches of the block test and "X dominates when" are word for word
round 15's. "Compared as above" for rows outside the order gives an unordered row with a sourced
aggregate its aggregate, which the paragraph's earlier clause already gave every row; review 30
E2 classed it as wording, and no stored draft has such a row. The class's two properties are
round 15's in other words. No draft and no file under `procedure/` changed, and no stored draft
reaches A5, so no act on a stored case moves. The status line names round 16 as editorial only.

**Reviews 1 to 28.** Round 16 changed none of their resolving text other than brief 5's sentences
above; I took their state from the tables of reviews 29 and 30.

## Checked (holds)

- **"No input row sources how a row's contexts are weighted."** Read alone it is a universal
  claim, and two sentences earlier rule 11 is an input row that sources one. In place it speaks of
  "a row's contexts" in the test for rows compared context by context, and a row with a sourced
  aggregate has "the aggregate [as] its value", a single value the class does not reach. No reader
  applying the brief to a table can split on it, so it is not a finding.
- **"The next row in the order then decides (review 28's table 2)."** In table 2 the value at c2
  ties r1 and the least value of r2 ranks S above (1 against 0); the sentence says the next row
  decides, not which aggregate of it, and the class supplies one. Where the tied row is the last
  of the block, X is at least as good at every context of every row, which the sentence's second
  half covers.
- **A threshold "is a constraint row or a sourced aggregate".** Rule 11's "Feasibility first"
  stays a valid example of a sourced order: a feasibility row enters the block only as a sourced
  aggregate (a scalar), to which both branches apply, or as a constraint row outside it.
- **The rest of the note** (§§1 to 4, R1 to R7, §§6 to 8) is unchanged since round 15 and reads
  as reviews 29 and 30 recorded it. Its quotes of `research-asks.md` (A5's first bullet, A5's
  "three unknowns" sentence, A6's "With several unknowns" sentence, the history row 49 Q2(b), A4's
  2026-11-30 sentence, A9) are in that file.
- **Dependence on note 111.** Its mentions in note 105 are pointers, waits, or (new) a dated
  statement of where it differed.

## Handed on (outside note 105)

- **H1 (note 111 §2).** §2 at round 4 states brief 5's test but keeps the two phrasings round 16
  just fixed in note 105: rule 11 quoted as "Feasibility first … then in order" (30 E3), and the
  class given as "among those that never fall when a context rises and rise when every context
  rises (least value, mean, greatest)", which reads the three as the class (29 E1, 30 E1). The two
  notes give the same verdicts, as note 111 says they must ("so the two cannot disagree on a D4
  verdict"), but note 111 should take round 16's wording
  so that a reader of either reads one class.
