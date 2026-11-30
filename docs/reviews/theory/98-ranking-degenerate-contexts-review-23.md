# Theory review 23 of note 98: ranking evidence where every in-range response is correct (round 12, reviewer P)

**Verdict: fail (Z1).** §§2–5 follow from their inputs, and the rule of
§5 is what note 78 §7.2's argument gives where each of its links holds.
§6's new paragraph does not: it says card-drop ranks 0 at one bank
context, but on the bank it ranks 0 at three, and at the two it leaves
out no other in-range number carrier is on the display under the reading
§6 itself uses. So "the tie need not hold" does not follow, and §7's
first bullet inherits it.

- **Reviewer:** thread "Review note 98 round 12 (reviewer P)", one of the
  two independent readers of round 12 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note
  96, note 92 C2)"). The procedure followed is that decision with
  decision 2026-11-30 "Reviews run until clean (note 92 C1, status quo
  kept)", note 97's GG (two generalist readers), and decision 2026-11-26
  "Review findings are measured defects, and behaviour-preserving
  changes need no review round" (a finding is a defect shown on stored
  work).
- **Not read:** the other reader's review of this round, and reviews 9
  to 22 of note 98. I saw review 22's commit subject and the note's
  status line, which name Y1 and Y2, but I did not open either review.
  When I pulled to take a number, I saw note 99 revised at
  `a47a3a5`. This review reads note 99 at `0f78cb10`.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `0f78cb10`.
- **Declared question:** do the note's claims follow from its inputs,
  and does the text it cites (notably notes 78, 91, 69 and 99) give the
  rule it proposes?
- **Method:**
  - I read note 98 in full at `0f78cb10`.
  - I read note 78 §§5–7 (rules 1–5, §7.1, §7.2), note 91 §§1–5, note
    69 §§4–5, note 99 §§1–5, and note 15 §7.18 rule 11 with its note 78
    amendment.
  - I read grade 4's record (`translation.json`) at `53b6114d` and
    `0f78cb10` (`candidates.types`, `results`, `conventions.laws`,
    `law_grammar`) and `ranks/round_cards.json`.
  - I read the code the note cites (`catalog.py` `OtherRectangle`,
    `teacher.py` `choose_checked`, `translate.py` `_accepted`,
    `record.py`).
  - I listed every bank trace step of `card.largest_left` and
    `card.smallest_left` with its cards and every earlier scalar result
    0–9 on the trace (script in the finding).

## Findings on the declared question

### Z1. §6 counts one bank context where card-drop ranks 0; there are three, and the other two stay at 0 under §6's own reading

§6 says: "card-drop ranks 0 at one bank context (GEN-round_cards,
`card.decide_places_free`, step 32, cards {0, 5}), where two other
number carriers in R_T are on the display (`cnt.items` 4,
`pv.count_places` 5); if card-drop's law makes them legal picks, e_h
there is 2/3 and the tie need not hold".

Measured on the bank traces at `0f78cb10`, with R_T from the record's
`results` (`card.largest_left` [1, 9], `card.smallest_left` [0, 8]).
At each card step W_h is the step's input cards whose value lies in
R_T, counting responses only, as the record does:

| bank trace | step | type | cards | W_h | result | e_h |
|---|---|---|---|---|---|---|
| GEN-round_cards-card.decide_places_free | s32 | largest_left | 0, 5 | {5} | 5 | 0 |
| GEN-round_cards-card.decide_too_small | s21 | smallest_left | 7, 9 | {7} | 7 | 0 |
| MCAS-2026-12c | s31 | smallest_left | 5, 9 | {5} | 5 | 0 |

The other 14 card steps on the bank have two or more values in W_h.
So card-drop ranks 0 at three bank contexts, not one. Two of them are
`card.smallest_left`, which §6 does not name. Note 99 §3, which §6
cites for the binding count, already says "the three bank contexts where
a card type is at 0".

At s32, §6 counts two other carriers in R_T. Earlier results there that
are also in R_T and of the port's sort (s11 `sub.lend` 9, s13 `sub.fact`
5, s14 `copy` 9) are not counted. This is consistent with card-drop's
recorded law (`conventions.laws`: pick binds "one", state "unplaced",
"a carrier not yet dropped into a place of the item"): column digits
sit in chart cells and are placed. Under that same reading:

- At GEN-round_cards-card.decide_too_small s21, the earlier scalar
  results are `pv.all_zero` 0, `sub.lend` 0, `sub.fact` 5, `copy` 0,
  `copy` 9 (column digits, placed) and the cards already dropped at s15
  and s18. No `cnt.items` or `pv.count_places` product precedes s21.
  The unplaced number carriers are the cards 7 and 9.
- At MCAS-2026-12c s31, the earlier results are column digits
  (`sub.lend` 4, `sub.fact` 5, `copy` 4, `copy` 3) and the dropped cards
  3 and 4. The unplaced carriers are the cards 5 and 9.

So with bindings counted under §6's reading, W_h at both contexts is
still one act, the trace's card, and e_h = 0. `card.smallest_left`'s
card-drop keeps a least of 0 on the bank alone. Θ only adds contexts and
cannot raise a minimum. Card-drop is that type's only drag, and drag is
ranked before e (§6). Rule 11's fourth criterion therefore ties every
grade 4 build under either outcome at s32. The reverse reading, where
placed column digits are legal picks, would lift s21 (`sub.fact` 5,
`copy` 0 lie in [0, 8]). But it would also make §6's carrier count at
s32 incomplete. Under neither reading does the paragraph's conclusion,
"the tie need not hold", follow from the measurement it gives.

§7's first bullet ("conditional on the binding count, §6") rests on the
same paragraph.

Nothing else in the note depends on it. §6 already says the rule of §5
does not reach the card types (they fail condition (a)), and that holds
whatever the count gives. The fix is to §6's facts and to whether e* =
0 is conditional. It belongs on the record that counts bindings, under
whichever reading of "unplaced" the law fixes, and it must count all
three contexts and every instance of Θ.

Script (run from the repository root):

```python
import json, glob
RT = {'card.largest_left': set(range(1, 10)), 'card.smallest_left': set(range(0, 9))}
for f in sorted(glob.glob('content/grade4/procedure/bank/*.json')):
    d = json.load(open(f)); g = d['givens']
    for tr in d['traces']:
        for s in tr['steps']:
            if s['rule'] in RT:
                vals = []
                for i in s['inputs']:
                    k, _, idx = i.split(':')[1].partition('#')
                    vals.append(g[k][int(idx)] if idx else g[k])
                W = [v for v in vals if v in RT[s['rule']]]
                print(f, s['id'], s['rule'], vals, W, s['result'],
                      'e_h=0' if set(W) == {s['result']} else '')
```

## Checked and found to hold

- **§3's quotation.** It matches note 78 §7.2's paragraph word for word
  at `0f78cb10`, and the label "exception paragraph, in full" is
  accurate.
- **§1's table** matches `candidates.types` at `53b6114d` and at
  `0f78cb10`: card-drop e 0, e_declared 0.5; number-field 0.888888;
  `fac.pick_side` field 0.0 / 0.999999, board ineligible; `cnt.choose`
  0.0 / 0.999956. The only templates with ranking e 0 that are not
  ineligible on the record are these four, which supports §4's "on
  grade 4's record options 2, 3 and 4 coincide".
- **The code citations** hold: `OtherRectangle` takes `dk = (big or
  valid)[0]`, `choose_checked` exists, and `_accepted` is the check the
  record counts. `fac.pick_side`'s R_T is [2, 4], so one accepted side
  gives 1 − 1/3.
- **§2's terms and range condition** follow from note 69 §4 rules 1, 2
  and 4 (offers per template's pick law, verdict by alive methods,
  counts over bindings), and from note 91 §2 and rules 4 and 5 (freeness
  per commit over Θ, more than one binding makes a commit required). The
  laws §2 names (number-field and number-board bind ports; card-drop and
  tile-to-cell bind one) are what `conventions.laws` records.
- **§§3–5.** Option 4 and the rule of §5 apply §7.2's reason and its two
  consequences together, switch per template, and leave rule 8's
  feasibility and the |R_T| = 1 case unchanged, as stated. I found no
  case where §5 switches a template where a link of §7.2 fails.
- **§1's "not yet on main".** At `0f78cb10` the decision "Grade 4's
  record refuses a type with no feasible template and its families, and
  selects over the rest" and `record.py`'s refusal code are on main, but
  `translation.json` still has no `refused` entry. So the sentence is
  true of the recorded output. It cites `056c32e3` where `0f78cb10`
  would now serve, which is not a defect, since §1 does not rest on it.

## Handed on

None.
