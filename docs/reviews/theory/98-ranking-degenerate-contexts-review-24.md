# Theory review 24 of note 98: ranking evidence where every in-range response is correct (round 12, reviewer O)

**Reviewer:** thread "Review note 98 round 12 (reviewer O)", one of the two
independent readers of round 12 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92 C2)").
Generalist reading (note 97: GG stands). I did not open reviews 9 to 23 of
note 98. When I pulled to take a number, review 23 (the other reader of
this round) and the round 13 revision were already on main, and I saw their
commit subjects in `git log`. I did not open either file. O1 below was
measured and drafted before that pull; the subjects name the same three
bank contexts.

**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
in full at `0f78cb10`.

**Checked against (all at `0f78cb10`):**
- note 78: §6 item 2, §7.1, §7.2 in full, rules 4 and 5;
- note 91: §§1–2 and §5 rules 1–5; note 15 §7.18 rules 7, 8 (with note
  91's amendment) and 11 (with note 78's amendment);
- note 69: §4 rules 1, 2 and 4, and §5;
- note 99 in full;
- decisions 2026-11-30 "Grade 4's record refuses a type with no feasible
  template and its families, and selects over the rest" and "Two
  independent reviewers …";
- grade 4's `translation.json` (`candidates.types`, `conventions.laws`,
  `conventions.law_grammar`), `productions.py` (`card.*`, `fac.pick_side`,
  `cnt.choose`, `PORTS`), `tools/rank.py`, `tools/translate.py`
  (`contexts_of`, `response_values`, `_accepted`), `tools/catalog.py`
  (`OtherRectangle`), `tools/teacher.py` (`choose_checked`),
  `tools/record.py`, `ranks/round_cards.json` and the 296 bank files.

**Method for O1.** I ran rank.py's own per-context computation
(`contexts_of`, `response_values`, `_accepted`, `r_t`) over (a) every bank
problem and (b) round_cards' whole Θ as rank.py enumerates it
(`CE.instances(cls, CE.LARGER.get(fid, CE.LIMIT), True)`, 311,040
instances), and listed every context where card-drop's e_h is 0, with the
values on the display before it (`ctx["shown"]`).

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably notes 78, 91, 69, 99) give the rule it proposes?

## Verdict

Not accepted.

## Findings on the question

- **O1. §6's condition on the binding count rests on one bank context
  and a count of two carriers. Neither follows from the record.**
  - §6 says card-drop "ranks 0 at one bank context (GEN-round_cards,
    `card.decide_places_free`, step 32, cards {0, 5})", that two other
    number carriers in R_T are on the display there (`cnt.items` 4,
    `pv.count_places` 5), and that if they are legal picks "e_h there is
    2/3 and the tie need not hold".
  - **There are three bank contexts, not one.** Besides that
    `card.largest_left` context, `card.smallest_left` (R_T = {0, …, 8})
    ranks 0 under card-drop at `GEN-round_cards-card.decide_too_small`
    s21 (cards {7, 9}) and `MCAS-2026-12c` s31 (cards {5, 9}): 9 lies
    outside R_T, so W_h has one card. Note 99 §3, which §6 cites, already
    says "the three bank contexts where a card type is at 0". The tie of
    rule 11's fourth criterion holds while *either* card type stays at 0,
    so a condition argued at the `card.largest_left` context alone does
    not show that "the tie need not hold".
  - **The rank is a least over Θ, not over the bank.** round_cards is
    ranked by enumeration (`ranks/round_cards.json`: `"method":
    "enumeration"`), and §2 itself says a template's least runs over every
    instance of its required commits. Over Θ card-drop is at 0 at 128,568
    contexts of the two card types (18 card pairs, for example {0, 1} to
    {0, 9} for `card.largest_left` and {0, 9} to {8, 9} for
    `card.smallest_left`). At every one of them the display already holds
    a value of R_T other than the remaining cards. So the direction of
    §6's condition may survive, but the note's evidence for it is the
    wrong population.
  - **"Two carriers" and "2/3" fit no reading of the recorded law.**
    card-drop's law is `pick.binds: one`, `pick.state: unplaced`, and
    `law_grammar` defines these as "one visible carrier whose value is of
    the sort of the step type's first port" (`PORTS`: `number*`) and "a
    carrier not yet dropped into a place of the item".
    - If a step's product counts as not yet dropped, then at step 32 the
      number carriers in R_T = {1, …, 9} besides card 5 are s2's 1, s3's
      5, s11 (9), s13 (5), s14 (9), s17's 9, 9, 4 and 1, s18 (5) and s19
      (4). That is eleven, not counting `card.put`'s products, so e_h is
      1 − 1/12.
    - If a product counts as already in a place, `cnt.items` and
      `pv.count_places` are not legal picks either, and e_h stays 0.
    - Neither reading gives the two carriers that §6 names. At the
      `card.smallest_left` context s21, cards 0 and 1 (rejected "too
      small" at s17 and s20) are still unplaced cards, so they are legal
      picks under either reading.
  - **What would answer it.** State the condition over the three bank
    contexts and over Θ, and give the count under the law as
    `law_grammar` defines it, or say which reading of "unplaced" is used
    and where that reading is sourced. Otherwise, say only that the count
    waits on the rank stage counting bindings (note 99 §4 step 1), with
    no number.

- **O2. The range condition is defined two ways, and they part exactly at
  card-drop, the note's example of a zero that is not the range's.**
  - §2 defines it as: T meets it at h "when every act (b, v), b a legal
    binding at h under T's law and v ∈ R_T, is accepted". For a template
    whose response is fixed by its binding, the acts with v ∈ R_T are
    exactly W_h. card-drop is such a template: its response is the picked
    card's value (`translate.py` `response_values`). So under this text
    the condition is just e_h = 0 under rule 4, and card-drop meets it at
    cards {0, 5}: its one act in R_T, (card 5, 5), is accepted.
  - §5, and §2's next sentence ("With one legal binding this is every
    value of R_T"), read it instead as "the item accepts every value of
    R_T on every binding". card-drop offers no such pairs, so it fails.
  - **Consequences.**
    - Under §2's text, the card types meet condition (a): card-drop's
      zero context is required (it has two legal bindings, card 0 and
      card 5, so note 91 rule 4 makes it required).
    - §6's "the rule of §5 does not reach the card types, which fail its
      condition (a)" then does not follow. The outcome is unchanged only
      because (b) fails, with number-field at 0.888888.
    - Likewise §3's "The card types meet neither (i) nor (ii)": by §3's
      own gloss, (i) "holds for a template at a context where that
      template meets the range condition".
    - §2's split into "the template's zero" and "the range's zero" exists
      only under §5's reading.
  - **What would answer it.** One definition, stated once, in the
    quantifier form §5 uses: for every binding legal under T's law and
    every v ∈ R_T, the act (b, v) is a correct act. A pair that T does not
    offer is then a failure, not something to skip. §§2, 3 and 6 should
    then be read against that definition.

- **O3 (minor). §1 cites a chat message for a fact that main states.**
  - §1 sources the refusal of `cnt.choose` and `fac.pick_side` to "its
    message to this thread, 2026-11-30 07:42 UTC", and says "That record
    is not yet on main".
  - Decision 2026-11-30 "Grade 4's record refuses a type with no feasible
    template and its families, and selects over the rest" is on main at
    `0f78cb10`. It names both types and the reason (note 91 §2; a later
    step reads the product). `tools/record.py` implements it (lines
    121, 529–563).
  - Only the rerun `translation.json` is missing (it has no `refused` key
    at `0f78cb10`).
  - The argument does not rest on this, as §1 says. But a note's source
    should be the decision and tool in the repo, not a message that a
    later reader cannot open.

**Checked and found to hold.**
- §3 quotes note 78 §7.2's exception paragraph word for word.
- Note 78 §6 item 2's phrase is quoted correctly, and rule 4's text
  matches §7.18 rule 11's amendment (ii).
- §1's table matches `candidates.types`: card-drop 0 / 0.5, number-field
  0.888888 / 0.999999, `fac.pick_side` 0 / 0.999999 with the board
  ineligible, and `cnt.choose` 0 / 0.999956.
- `fac.pick_side`'s check accepts 2 to 9 (`productions.py`), R_T is
  {2, 3, 4}, so 1 − 1/3 holds, and the divide route takes one side
  (`catalog.py`, `dk = (big or valid)[0]`).
- `cnt.choose`'s check accepts every whole number ≥ 1, and
  `choose_checked` keeps one number and reads it in `compare(n)`.
- Note 91 §2 does call the item–production disagreement an obstruction
  under note 69 §5.
- Note 91 rules 4 and 5 give "one binding" and "certified over Θ" as §2
  says.
- The four types with a selectable template at 0 on the record are
  exactly the card types, `cnt.choose` and `fac.pick_side`, so §4's claim
  that options 2, 3 and 4 coincide on grade 4 holds, given O2 is
  repaired as above.
- The rule of §5 follows from §3's three links as option 4 states. I find
  no gap in §4's separation of the options beyond O2's definition.

## Handed on

None.
