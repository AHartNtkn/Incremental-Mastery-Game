# Theory review 22 of note 98 (round 11, reviewer M)

- **Reviewer:** "Review note 98 round 11 (reviewer M)", one of the two
  independent readers of round 11 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). I read no review of
  note 98 numbered 9 or later, and nothing from the other reader of this
  round. This file is numbered 22 because 21 was taken when I recorded it.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `32c2c781`, in full.
- **Inputs read:** note 78 (§§6–7, rules 4 and 5), note 91 (§§1–5),
  note 69 §§4–5, note 99 at `32c2c781` (`1913ab4`) and at `7422ca5`,
  note 15 §7.18 rules 7, 8 and 11 with their amendments; grade 4's record
  at `53b6114d` and at `32c2c781` (`translation.json`), its bank traces,
  `productions.py`, and `tools/catalog.py`, `teacher.py` and
  `translate.py`.
- **Governing procedure:** CLAUDE.md rule 3; decisions 2026-11-26 "A
  review answers its declared question; other findings are handed on to
  their stage" and "Review findings are measured defects, and
  behaviour-preserving changes need no review round" (workflow-correction.md
  W1); 2026-11-30 "Reviews run until clean".

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably notes 78, 91, 69 and 99) give the rule it proposes?

## Verdict

**Not accepted.** Y1 is a claim on grade 4's record that the note's own
terms do not support. Y2 is a misstatement of what is quoted. The rule
in §5 and its derivation from §7.2's three links (§§3–4) follow from the
cited text, and I found no defect there.

## Findings on the question

- **Y1. §6's e* = 0 pin reads the record's response-only zero as rule
  4's value, while §2 counts bindings.**
  - §2's Terms count acts (b, r), binding and response, in g and e (note
    69 §4 rules 1, 2 and 4). §6 then says that "the card types keep
    card-drop's 0", so rule 11's fourth criterion "still ties every grade
    4 build". §7's first item says the same.
  - The record's 0 counts responses only. Its candidates give card-drop
    `e` 0.0, and note 99 (`7422ca5` §2) states that grade 4's rank stage
    "count[s] responses only, not bindings". Note 69 §4 rule 4's last
    sentence covers only a context "whose only legal binding is the trace
    step's".
  - **Measured.** I scanned every `card.largest_left` and
    `card.smallest_left` step on the bank. Only one context has at most
    one input card in R_T = {1, …, 9}:
    `bank/GEN-round_cards-card.decide_places_free.json`, step 32, cards
    {0, 5}, result 5. So it is the only bank context where card-drop
    ranks 0. Two other number carriers with values in R_T are on the
    display there: step 19's `cnt.items` (4) and step 18's
    `pv.count_places` (5).
  - Card-drop's recorded law (`conventions.laws`) is pick
    `{binds: one, state: unplaced}`. The law grammar defines it as "one
    visible carrier whose value is of the sort of the step type's first
    port" (`number*`) and "a carrier not yet dropped into a place of the
    item".
  - If those two products are legal picks, W_h holds three acts and one
    of them is correct, so e_h = 2/3 > 0 at that context. Whether they
    are legal is not settled anywhere the note cites. Card-drop's prose
    in `translate.py` says "one of the cards still unplaced", and its
    data law does not say that.
  - Whether some other θ of Θ keeps a zero context free of such carriers
    is not shown either. So "card-drop's 0" under §2's law, and with it
    the claim that e* = 0 ties every build, does not follow from the
    note's inputs.
  - **Fix:** state §6 and §7's first item as the record's response-only
    value. Either give their effect as conditional on the binding count
    (note 69 §4 rule 4, owed by grade 4's rank stage and taken up by
    note 99), or measure card-drop's legal picks over Θ.
    §2's {0, 5} example can stay as an illustration of a template whose
    only foil lies outside R_T.
- **Y2 (minor). "Note 78 §7.2, in full" quotes one paragraph of three.**
  - §3 introduces the block quote as §7.2 "in full". §7.2 also has a
    paragraph that declares the convention as a choice, and a paragraph
    on the steps staying on the trace.
  - Neither omitted paragraph changes links (i)–(iii) or the rule.
    The label is still a false statement about the cited text.
  - **Fix:** "Note 78 §7.2's exception paragraph, in full".

## What holds

- **§1's table.** Its values match the record's candidates at `53b6114d`
  (unchanged at `32c2c781`):
  - card-drop: 0 and declared 0.5;
  - number field: 0.888888 = 1 − 1/9 with R_T = [1, 9];
  - `fac.pick_side`: board ineligible at declared 0, field 0 and declared
    0.999999, with R_T = {2, 3, 4}, which gives the field's 1 − 1/3;
  - `cnt.choose`: 0 and 0.999956.
- **§1's list of zeros is complete.** On the record, the only
  eligible templates with ranking e 0 are those of the four listed types.
  Every other zero is an ineligible template's placeholder, or
  `name.periods`' gap-drop, whose word field is positive.
- **§1's code citations are correct.**
  - `OtherRectangle.solve_all` takes one dividing side, `dk = (big or
    valid)[0]`, and its docstring excludes a first try that leaves a
    remainder.
  - `choose_checked` keeps one number. `compare(n)` writes `frac.cmp_like`
    or `compare_big` on it, and `dec.write` or `ans` read it.
  - So by note 69 §4 rule 2, neither type has a context that accepts
    every value of R_T.
- **§2's freeness test** follows note 91 §2 and rules 4–5. Case (b)'s
  refusal under rule 8 matches §7.18 rule 8's "discard any assignment
  with e_h ≤ 0".
- **§§3–5.** The quoted paragraph matches note 78 §7.2 word for word.
  The three links are a fair reading of it. Option 4 switches only where
  (i) holds (condition a) and (ii)–(iii) hold (condition b).
  - Condition (b) is evaluated under rule 4's law, so it is not circular.
  - On grade 4, options 2, 3 and 4 coincide, since no eligible template
    of a |R_T| ≥ 2 type meets condition (a) and every such type has a
    positive selectable template. I checked this against the record.

## Handed on

- `note 99`: at `32c2c781` (`1913ab4`), note 99's rule ranks under rule
  8's law, for every type, any template with a required range-condition
  context. Its stated reason was "as note 98 §4 option 2 argues". Note 98
  now sets that option aside, so for |R_T| ≥ 2 the two notes gave
  conflicting proposed rules.
  - At `7422ca5`, note 99 no longer states a rule. But its §4 still says
    that note 98 §4 "chose the per-template reading", and its options 2
    and 3 leave out note 98's option 4: switch the templates that have
    such a context, only when every selectable template is at 0 under
    rule 4.
  - Note 99's comparison should include that option, and its description
    of note 98 should match. Note 98 §5's "stay under note 78 §7.2
    (note 99)" is consistent with note 99 as it now stands, since note
    99 decides nothing yet.
- `grade 4 translate stage`: card-drop's prose pick law ("one of the
  cards still unplaced") and its data law (any visible unplaced carrier
  of the port's sort) differ on whether typed products are legal picks.
  This decides Y1's count.
