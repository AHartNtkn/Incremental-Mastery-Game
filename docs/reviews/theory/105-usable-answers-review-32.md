# Theory review 32 of note 105: what makes every answer to a research ask usable (round 16, reader B)

- **Reviewer:** thread "Review note 105 round 16 (reviewer B)", reader B of round 16 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 32: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 31).
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 16 at `d8e0ff34`,
  one side commit under note 103 R3 (reviews 29 and 30 found no defect, so there is no defect-fix
  commit and no method of note 103 R2 to alternate this round).
- **Checked against:**
  - reviews 29 and 30 in full, item by item;
  - notes 103 (R2, R3), 107 (R1: a round passes only when both readers report nothing), 111 (§2 at
    its round 3, `e2542f4`, and at round 4, as on `d8e0ff34`), note 15 §7.18 rule 11, note 46 §5;
  - `docs/research-asks.md` A1 to A9, `procedure/ask.py`, CLAUDE.md rules 1, 2, 11 to 14.
- **Method.** [`105-usable-answers-review-32-check.py`](105-usable-answers-review-32-check.py)
  (same directory; reads git objects only) lists the commits that touched note 105 since round 15
  and what `d8e0ff34` changed, checks brief 5's quotes against their sources, runs the block test on
  the tables brief 5 cites, and searches 16,100 tables (two ordered rows with values 0 to 2, or
  three with values 0 to 1, each row over one or two contexts) for an aggregate choice from the
  class (least, mean, greatest, the value at each context) that contradicts the test, or a pair the
  test leaves undecided that no such choice separates. I read the commit's diff word by word
  against round 15, then the whole note fresh.

## Verdict

**Pass.** No blocking finding and no editorial finding against note 105. Every item of reviews 29
and 30 is resolved, and the commit is editorial only.

## Items of reviews 29 and 30

| Item | Subject | At round 16 |
|---|---|---|
| 29 E1, 30 E1 | the class stated by its examples; the derivation false in general; "Wald's maximin" | **Resolved.** The class is stated by its two properties ("never lower when a context rises, and higher when every context rises"), and the three are "examples, not the class". It includes "aggregates that weight some contexts and not others, down to the value at a single context", because no input row sources a weighting, which is the witness review 29 asked for. The argument that the class is the objective's own is given, with a threshold placed as "a constraint row or a sourced aggregate", as review 30 asked. The false general claim ("ahead under the mean but tied under the least value") is replaced by the witness: "the value at a context where they are equal ties the row". "Wald's maximin" is gone from brief 5 (it stays only in §3 item 2, where it names Milnor's criterion across states) |
| 29 E2, 30 E3 | rule 11 paraphrased or misquoted | **Resolved.** "largest minimum of e_h over required contexts", "Feasibility first" and "Then, in order" are each in rule 11's text (check item 2), and the paraphrase of feasibility as "a build meeting rules 1–10 at every context" is gone |
| 30 E2 | rows outside the order "compared context by context" | **Resolved**: "compared as above", which takes in the earlier sentence's sourced-aggregate clause |
| 30 E4 | brief 5 silent on note 111 §2's other verdict | **Resolved.** Brief 5 names note 111 §2 "as it stood at its round 3", states its comparison correctly (round 3's "a row on which the two are traded off across its contexts does not pass", check item 2), names the two tables where it differs and the aggregate that contradicts it on each (the greatest on 27's example, the least on 28's table 1; check item 3), and says note 111 adopts the test. Note 111 at `d8e0ff34` does state it (check item 2) |

## Editorial only

`d8e0ff34` is the only commit touching note 105 since round 15, it changes no other file, and its
changes are confined to the status line and brief 5 (check item 1). In brief 5:
- **The test is unchanged.** The point, the per-context and aggregate clauses, the no-order test,
  both branches of the ordered-block test and "X dominates when …" are word for word round 15's,
  except the quotes in its two examples (29 E2, 30 E3) and "compared as above", which says what
  the earlier sentence already said.
- **The class is unchanged.** Round 15 named it by the same two properties; round 16 rewords
  "never fall … rise" as "never lower … higher", and makes explicit that projections are in it,
  which round 15's wording already admitted (reviews 29 and 30 both read it so).
- **The removed example** (feasibility as "a build meeting rules 1–10 at every context") was an
  illustration of a sourced aggregate, not a rule. Whether an ask's input row sources feasibility
  as an aggregate is A2's for that ask, as before; the new sentence that a threshold enters "as a
  constraint row or a sourced aggregate" allows both, as round 15 did.
- **No stored act moves**: no draft under `docs/ask-drafts/` and no file under `procedure/`
  changed, and none of the stored drafts reaches A5 (as reviews 29 and 30 found at round 15).

## The claim, checked again

The derivation of reviews 29 and 30 still applies to the text: soundness of branch (a) is stated
("every aggregate in the class keeps it at least as good"), branch (b) follows from the second
property, and exactness from the single-context witness on each earlier row plus a context where S
is ahead on the first row where it is ahead. The search (check item 4) gives 0 tables where the
test finds X at least as good and some aggregate of the class puts S above, and 0 where the test
does not and none does. On the cited tables (check item 3) the test gives "not dominated" in each,
and r1 is equal at c2 in each, which is the context brief 5's witness ties. A threshold ("every
context at least 1") scores (2, 2) and (1, 1) alike (check item 5), the defect brief 5 names.

## Read fresh

I read §§1 to 8 whole. The status line names round 16 and says editorial only, without a method,
which fits note 103 R2 (it governs defect fixes). R4's single-unknown rule, R6's hand-off to note
111, R7's exit list and §7's migration agree with brief 5 and with each other as reviews 29 and 30
left them. I found nothing to report.

## Handed on (outside note 105)

- **H1 (note 111 §2).** Note 111's "At one point" still quotes rule 11 as "Feasibility first …
  then in order", which is not rule 11's text (check item 2), and still names the class by its
  three examples "(least value, mean, greatest)" without the single-context witness. It claims to
  be brief 5's test "stated with the same scope"; it should carry brief 5's round-16 wording, so
  that the two texts do not read differently.
- **H2 (note 111 §3).** As reviews 24 to 30 handed on, §3 does not name the drafts that brief 5
  fails for D4 or an excluded status quo.
