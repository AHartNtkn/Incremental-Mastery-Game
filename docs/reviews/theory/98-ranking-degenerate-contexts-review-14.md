# Theory review 14 of note 98: ranking where every in-range response is correct (round 7, second reader)

**Reviewer:** "Review note 98 round 7 (reviewer F)", one of the two
independent readers of round 7 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I read no review of
note 98 numbered 9 or later. My findings below were formed before I
fetched main to push; the fetch showed only the subject line of review
13 (reader E), whose file I have not read. This file is numbered 14 so
that it does not take that reader's number.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `0cda4b0b` (diff from `5704c6cf`), against note 78 §§6, 7.2, rules 4
and 5; [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md)
§§1, 2 and rule (§5) items 1, 4, 5; note 15 §7.18 rules 8 and 9 with
note 91's amendment; grade 4's record at `53b6114d`
(`translation.json`, `productions.py`) and its `catalog.py`,
`teacher.py`, `translate.py` at `0cda4b0b`.
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites (notably note 78, note 91) give the rule it
proposes? Reviewed in full, not only the diff (decision 2026-11-30
"Reviews run until clean").
**Verdict:** fail, two findings (S1, S2).

## Findings on the question

- **S1. Freeness is taken per context, where note 91 makes it a
  property of a commit over all of Θ.** §2 says "A template whose legal
  responses at h all lie in R_T … has h free: h is not in its least, and
  no zero arises from h for it", and gives "required" as "some legal
  response at h lies outside R_T, note 91 §2". §3 ("under a template free
  there, the context is not ranked at all"), §4 option 2 ("A template
  free at that context keeps rule 4") and §4 option 2′ (R1's example:
  the board has the context free, "whose least can stay positive") rest
  on that reading. Here h is a context at one instance: W_h is the
  template's responses there, and the item accepting every value of R_T
  is a property of that instance.
  - Note 91 §2 defines freeness for a commit: "A commit h is **free**
    when, at every θ in the certified Θ", every legal response is a
    correct act and the route goes on; its rule 5 item 5 certifies it
    "over Θ … not only at the bank's instance"; §7.18 rule 8's amendment
    repeats "at every θ of Θ". Rule 4 of note 91 also makes a commit with
    more than one legal binding of its inputs required whatever its
    responses. So "required" is not "some legal response at h lies
    outside R_T", and a template whose legal responses at one instance
    all lie in R_T, all accepted, does not thereby have h free.
  - What follows instead, from note 91 §1: take the note's own case, a
    number board whose detents are R_T (note 78 rule 5), at a commit
    where at θ₀ the item accepts every value of R_T but at some θ₁ it
    rejects a detent. The commit is required under the board, so the
    context at θ₀ is a required context at which every legal response is
    accepted. There e = 0 under every law, rule 8's declared law
    included (note 91 §1), so the board ranks 0 there and is discarded
    by rule 8's feasibility, which the note leaves unchanged. Under §5's
    rule text the board is then itself an instance of the exception,
    switched to a law that also gives 0. In that case 2′'s condition
    (every template's least is 0) holds as well, and 2 and 2′ do not
    separate. R1's example separates them only when the board accepts
    every detent at that commit at every θ of Θ, a condition the note
    does not state.
  - §5's rule text cites "required under that template (note 91 §2)",
    which can be read per commit, and on grade 4's record no instance
    exists (§1, checked below), so the rule's outcome on grade 4 is
    unaffected. The defect is in §§2–4's derivation: the claims about
    which templates are free, and the example by which §4 separates 2
    from 2′, do not follow from note 91 as cited. To answer: state what
    h ranges over; take freeness under a template from note 91 §2 (the
    commit, every θ of Θ, and rule 4's one binding); restate R1's example
    with the condition under which the board is free, and say what the
    rule does at a required commit whose context accepts all of R_T
    under the board (e = 0 under either law, discarded by rule 8).

- **S2. §1 names the wrong reader of `cnt.choose`'s result.** §1 says
  "a later step (`cnt.decide_keep`) reads it". In grade 4's `teacher.py`,
  `choose_checked`, `cnt.decide_keep` takes `rels`, the comparisons
  that `compare(n)` writes; the steps that read the chosen number are
  those comparisons (for example `frac.cmp_like` with input `n`,
  `catalog.py` line 1564) and the answer step that uses `n`
  (`dec.write`, line 1567). The conclusion (a later step reads the
  result, so note 91 cannot apply) still holds, but the cited step is
  not the one that reads it. To answer: name the comparison step, or say
  "the comparison steps that `compare(n)` writes".

## What I checked and found to hold

- **The table (§1), recomputed.** From the record at `53b6114d`:
  `card.largest_left` and `card.smallest_left` have R_T = 1…9, card-drop
  ranking e 0, number-field 0.888888 = 1 − 1/9, card-drop declared 0.5.
  `fac.pick_side`: R_T = {2, 3, 4}; the check accepts 2–9, so rule 8's
  declared e is 1 − 8/10⁷ (0.999999 rounded) and the ranking e 0; the
  board is ineligible with e_declared 0. `cnt.choose`: the check accepts
  every whole number ≥ 1 (`productions.py` line 554), so the declared e
  recomputed is 10⁻⁷, rounded to 0, while the record holds 0.999956, as
  the cell now says (R3).
- **The four zeros and the eleven.** The record's only eligible
  candidates with ranking e 0 are those of the four types in the table,
  and exactly 11 types have one value in R_T, matching §1 and review 5's
  count.
- **`fac.pick_side` by the item's verdict.** `OtherRectangle.solve_all`
  stores one divide route, with `dk = (big or valid)[0]`
  (`catalog.py` line 1977), so one side is correct per instance; with
  |R_T| = 3 the field then ranks 1 − 1/3, as stated.
- **The bound from the check-based record.** The item's verdict accepts
  a subset of what the check accepts, and `translate.py` takes the least
  over every context with no free exclusion, so every context where the
  item accepts all of R_T already shows ranking e 0 on the record. The
  record bounds the instances from above, as §1 says.
- **`056c32e3` has no `refused` entry** in grade 4's `translation.json`
  (nor does `0cda4b0b`), as §1 says.
- **§3 against note 78 §7.2.** §7.2's condition is |R_T| = 1, its reason
  "knowing the range is knowing the answer", its consequence "every
  template's ranking e would be 0". §3 now says the extension is this
  note's step, not §7.2's text (R2), which is what §7.2 gives.
- **§6.** The card types have card-drop as their only drag and drag
  count is ranked before e, so e* stays 0 on grade 4 under any of the
  options; the rule changes nothing on the record beyond |R_T| = 1.

## Handed on

- None.
