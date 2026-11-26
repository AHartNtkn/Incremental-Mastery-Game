# Theory review: note 80, one tray or a board per type (review 3)

**Verdict: pass, with two corrections.** HH1 to HH4 are resolved. The
A4 exit is the right one under the binding objective. But the draft that
would show the run was discarded, so the trail the other A4 exits keep
is missing (II1). The Bovair, Kieras and Polson source should be stated
with its range, and the note should say where the learning-cost question
is worked (II2). Reviewer: the thread that wrote reviews 1 and 2, not
note 80 (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at
`8f22ab9` ([note 80](../../theory/80-response-carriers-per-item-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §3.1 to §4 against note 15 §7.18 rules 7(d) and 11 with note 78's
  amendments, and note 78 rule 2 and §4 (a bound argued from slopes on
  other displays).
- The A4 exit against `docs/research-asks.md` A4, whose three exits
  include that the objective "ties, for every option at the operating
  point". The pending decision then becomes the objective for that
  regime, as Claude's research note restarted at A1, and no ask is sent.
  Also against `procedure/ask.py`'s A4 step, which saves the partial
  draft to `docs/ask-drafts/` before it exits, and against the kept
  drafts there (`lesson-refusal-cap.json`, A4 verdict
  `infinite_or_tie`).
- Note 78 §7 ("the tie-break orders encodings, not players").

## Review 2's findings

| Finding | Status | Where |
|---|---|---|
| HH1 an expected time is not dominance | Resolved | §3.1: worst-case counts, k + r against (k − n_t + 1) + 10, stated as a bound from slopes on other displays. Rule 6 is restated on the bound |
| HH2 rule 6 decides `pv.tens`; joint outcome | Resolved | §3.1: `pv.tens` board by rule 6; `pv.ones` ties at n_t + r = 11 in the ten named families; the joint fixed point is boards for both |
| HH3 `pv.tens`'s r | Resolved | r = 2 (results {1, 2}). The "4" was `largest_result` read as a count |
| HH4 the `sub_multi` target | Resolved | §3.2: one carrier for computed digits, with `copy` as the bring-down. The public-place analysis is carried in, and the case is accepted under rule 7(d) |

## The A4 exit

**The verdict is the right one.** The decision left is `pv.ones` (tray
against board). Under rule 11 with proposed rule 6, every criterion
ties: one drag each, the same ranking e, no field, one commit, no
sentence, the same certification cost, and n_t + r = 11 in the ten
families with no zero type, so rule 6 does not fire. What picks the
board is the canonical-encoding tie-break. That is not a ranking of the
options, as note 78 §7 said ("orders encodings, not players"). So the
objective ties for every option at the operating point, which is the
`infinite_or_tie` exit, not `separated`. Under the adopted rules alone,
without rule 6, it also ties. The exit's consequence is followed: no
ask, and the missing objective becomes research. §3.3 names that
objective, a learning-cost criterion for rule 11.

`pv.tens` is separated under rule 6, for the board. If A1's options
covered both types, as §3.3 says ("tray against board for `pv.ones` and
`pv.tens`"), the strict reading is one decision separated and one tied.
The outcome does not change. A1 could have named `pv.ones` alone once
rule 6 had decided `pv.tens`.

## Corrections

**II1 (the A4 trail).** §3.3 says the draft "was discarded unsent".
`ask.py`'s A4 step saves the partial draft to `docs/ask-drafts/<slug>.json`
before it exits, and earlier A4 exits are kept there
(`lesson-refusal-cap.json`). That file is the only record that A1 to A4
were built by the tool and not described afterwards. CLAUDE.md rule 11
puts the construction's trail in what the tool keeps. Commit the draft
(re-run A1 to A4 if it was deleted) and cite it from §3.3. Until then,
this review takes the exit's correctness from the note's argument, which
holds, not from a run it could see.

**II2 (the source's range, and where the question is worked).**
- Bovair, Kieras and Polson (1990) measured adults learning text
  editors. They found training time linear in the number of new
  production rules, and transfer explained by rules shared between
  editors. §3.3 applies the direction (fewer new interface rules, less
  learning time) to children learning a digit gesture. That is outside
  the study's population and task. State it the way note 78 states its
  search slopes: a source used for a direction, outside its range, not a
  measured cost for these players.
- §3.3 says the criterion "belongs with 'time before practice' as one
  research question, and that question now has a source to work from".
  Say where it is worked: in this note's next revision, or in a new note
  at the next number that notes 78 §6, 79 §6 and 80 §3.3 point to. A
  question with a named source and no home is parked, which review 5 U6
  of note 78 ruled out.

## Common-sense look

Unchanged from review 2. `sub_multi` is acceptable under one gesture
per skill. "Write the 5, carry the 1" as two board drags is still the
case a careful designer would draw differently. The note now says so
plainly, says the present rules give boards there, and names the
criterion that would decide it. That is the honest state.

## The rule

The tray's 0–9 language (§3) and proposed rule 6 on the worst-case
bound (§3.1) can be adopted. Grade 4 builds boards for `pv.ones` and
`pv.tens` until the learning-cost criterion is settled.
