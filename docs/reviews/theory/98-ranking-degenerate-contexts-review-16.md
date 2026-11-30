# Theory review 16 of note 98: ranking where every in-range response is correct (round 8, reader H)

**Reviewer:** "Review note 98 round 8 (reviewer H)", one of the two
independent readers of round 8 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"; note 97: both
generalists). I read no review of note 98 numbered 9 or later before
recording this one, and did not coordinate with the other reader. It is
numbered 16 so that it does not take the first reader's number (15).
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `9de3c6c8`, read in full (decision 2026-11-30 "Reviews run until
clean": the whole artefact is re-read), with the diff from `0cda4b0b`
read closely. Checked against note 78 §§6, 7.1, 7.2 and rules 4, 5;
[note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md)
§2 and §5 rules 1–5; grade 4's record at `53b6114d`
(`translation.json`: `candidates.types`, `results`), `productions.py`,
`tools/catalog.py` (`OtherRectangle`), `tools/teacher.py`
(`choose_checked`), `tools/translate.py` (`_accepted`) and
`tools/rank.py` at `9de3c6c8`.
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites (notably notes 78 and 91) give the rule it
proposes?
**Verdict:** fail, one finding (T1).

## Findings

**T1. Round 8 puts "one binding" into freeness in §2 and in option 2′,
but two other places in §4 still state what a free commit is without
it, so the note gives two definitions of the term its rule turns on.**
Note 91 §2 makes a commit free when, at every θ ∈ Θ, every legal
response is a correct act by the item's verdict and the route goes on
from it; note 91 §5 rule 4 keeps a commit with more than one legal
binding required. §2 of note 98 now says this (review 14, S1). But:

- §4, option 2: "A template whose commit is free there (every instance
  accepts all of R_T and has no legal response outside it) keeps rule
  4". The parenthesis reads as the condition for freeness and omits the
  one binding (and the route going on).
- §4, last paragraph: "a free commit is one where every *legal* response
  is correct under the declared law". It also omits the binding, and
  "correct under the declared law" is not note 91's test: rule 8's
  declared law is the blind responder's distribution over responses, and
  correctness is the item's verdict (note 69 §4 rule 2, cited by note 91
  §2).

The difference reaches the rule's outcome. Take a number board whose
detents are R_T, at a commit every instance of which accepts every
value of R_T but which has two legal bindings. By note 91 rule 4 the
commit is required; it is §2's case (b), its least is 0 under either law,
and rule 8's feasibility refuses the board. Read by option 2's
parenthesis the commit is free, so by note 91 rule 1 it leaves the
board's minimum, the board keeps rule 4, and it can be feasible with a
positive least. That is the case review 14's S1 was about, decided one
way in §2 and the other in §4. Fix: make the two §4 sentences point to
§2's definition (or repeat it with "one binding" and the item's
verdict), so one statement of freeness stands.

## Checked and holding

- **§1's table** against `53b6114d`: card-drop e 0 with declared 0.5 and
  the number field 0.888888 (R_T = {1, …, 9}) for both card types;
  `fac.pick_side` field 0 by the check (2 ≤ r ≤ 9 over R_T = {2, 3, 4}),
  declared 0.999999 = ⌊1 − 8/10⁷⌋, board ineligible with declared e 0;
  `cnt.choose` record 0.999956 against 10⁻⁷ from its check (every whole
  number ≥ 1 over a seven-digit field). Eleven types have |R_T| = 1 on
  `results`, as cited.
- **§1's item-verdict argument.** `fac.pick_side` is stepped only on the
  dividing route, with the one side `dk = (big or valid)[0]`; the
  recalled-fact route uses `fac.recall_pair`, not `fac.pick_side`, so no
  second stored route accepts another side. `choose_checked` keeps one
  `inside` value, `compare(n)` writes the comparisons (`frac.cmp_like`),
  `dec.write` reads n, and `cnt.decide_keep` reads the comparisons
  (S2 answered). The step "the item's verdict accepts a subset of the
  check's, so it can remove a zero but not create one" follows. No
  `refused` entry is in `translation.json` at `056c32e3` (or at
  `9de3c6c8`), as stated, and the argument does not rest on one.
- **§2.** Case (a) and case (b) follow from rule 4's W_h and rule 8's
  law; in case (b) every legal response is correct, so the declared e at
  h is 0 and rule 8 refuses a required commit there, which the record's
  `fac.pick_side` board shows ("e = 0 under rule 8's declared law").
- **§3** separates note 78 §7.2's stated condition, reason and
  consequence correctly and marks the extension as this note's step.
- **§4.** Option 2 at |R_T| = 1 reproduces note 78 rule 4's |R_T| = 1
  clause (every template with a required commit switches; a template
  with none has no e); the separation of 2, 2′, 3 and 4 holds apart from
  T1; no well-defined question for the researchers remains (A4).
- **§5** states its trigger with the template and the item's verdict
  (review 8 N1 stays answered), and its case (b) switch is harmless
  because the template's least is 0 under either law.
- **§§6–7**: card-drop is the card types' only drag and drag count is
  ranked before e, so e* stays 0 on grade 4; the open item is left to a
  measurement, not settled.

## Wording (not findings)

- §2 cites "note 91 §2, its rule 4 …; rule 5 item 5": note 91 §5 has
  rules 1–5, so "rule 5 item 5" should read "rule 5".
- §1 ends "the only types the exception of §5 covers are those with
  |R_T| = 1", but §5's exception is scoped to |R_T| ≥ 2; §6's phrasing
  ("changes nothing beyond the |R_T| = 1 types note 78 already covers")
  says what is meant.
