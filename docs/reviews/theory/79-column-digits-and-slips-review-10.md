# Theory review: note 79, the change after adoption (review 10)

**Verdict: fail, two findings and one correction.** The correction is
right as far as it goes. The §2.1 table is feasibility, not selection,
and under rule 11 as it stands tile-to-cell and the type-sized board tie
on every criterion until the tie-break. But the change leaves out what
it does to the two zero types (FF1), and it parks the widget question in
§6 instead of opening it (FF2). On the question the coordinator asked:
the widget-count criterion cannot be derived from the sources the repo
already uses, so it has to be researched. FF2 says why, and what the
note should open. The canvas fit of the board build is assumed, not
shown (FF3, correction). Reviewer: the thread that wrote reviews 1 to 9,
not note 79 (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at
`aee2288`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §2.1's new paragraphs and §6 against note 15 §7.18 rule 11 (the
  order: feasibility; auxiliary families; most target types assigned a
  drag; fewest additional fields; largest least e; medium commits;
  visible sentences; certification cost; canonical-encoding tie-break)
  and its note 78 amendments (i)–(iii); rule 7(d) (one template per type
  across the families that share it); note 78 §7 (boards drawn at
  hundred-chart positions, one-detent boards infeasible); TRANSLATE.md
  §1 (canvas 29 × 15 cells of 44 px, one row reserved).
- By script on the bank, as a proxy for Θ: the families holding
  `pv.zero_out` or `pv.all_zero`, and which other tray-feasible types
  (§2.1's table) they hold. Also, for each chart family, the board
  types it holds with sampled |R_T| ≥ 2 within 0–199, and each board's
  footprint (rows = distinct decades of R_T, 10 columns, 21 past 99).
- CLAUDE.md rules 2 and 9, and review 5 U6 of note 78 (an open question
  is opened as research, not parked).

## The tie

Checked criterion by criterion for a column-digit type that is feasible
on both:

- both are one drag;
- neither needs a field;
- the ranking e is 1 − 1/|R_T| on both, because the tray's tiles
  outside R_T are not functional foils (amendment (ii)) and the board's
  detents are R_T (amendment (iii));
- both take one commit, add no sentence and cost the same to certify.

Amendment (i) compares a drag only with entry, so it does not separate
two drags. The tie holds. That the canonical encoding then picks the
board comes from the grade 4 thread's dry run, which this review could
not reproduce, because the record stage has not run (`pipeline.py
status`: ○ record). The record decides that.

## Findings

**FF1 (the zero types' template, and what the screen then looks like).
Must fix.** The change says `pv.zero_out` and `pv.all_zero` are
feasible on the tray "only where the family's tray holds more than one
value". It does not say what they take. Their board has one detent
(R_T = {0}), so amendment (iii) makes it infeasible everywhere. On the
bank, 12 families hold a zero type. In three of them (`dec_plot`,
`mul_1digit`, `round`) no other tray-feasible type occurs, so the tray
there is {0} and rule 8 gives e = 0. Rule 7(d) gives a type one template
across all its families, so the zero types cannot take the tray anywhere
and fall to a field in all 12. That is 177 commits on the bank (97 and
80). State that outcome.

Then look at it. In `sub_multi`, `round_cards` or `mul_2by2`, the child
drags every digit of the chart onto boards, except a 0, which they type
into a field in the same chart. No careful designer ships a chart where
one digit is typed and the rest are dragged. This is a concrete failing
case for §6's open item, and it should be recorded there.

The outcome rests on a declaration note 79 made itself. §2.1 declares
the tray's tiles as the union of R_T over the types that take it. A
tray declared as the digits 0–9, the language of a chart cell, would
make the zero types feasible in every family. Rule 11's second criterion
(most target types assigned a drag) would then pick the tray for them,
and the tie for the other types would be broken in its favour at no
cost. Rule 6 does not allow changing a convention to reach a result, so
this is not a fix to apply here. But it is a second open choice that
decides the same comparison, and §6 should name it beside the widget
question.

**FF2 (open the widget question; it is not derivable now). Must fix.**
§6 lists "response widgets per item" as open. As with review 5 U6 of
note 78, CLAUDE.md rules 2 and 9 require an unsettled question to be
opened as research at the next number (`note.py new`, or an ask by
`ask.py`), not parked. As to whether the existing sources already
settle it, they do not:

- **Locate time (durations box, Hornof & Kieras, Wolfe)** prices search
  per item inspected, so it could separate one tray from k boards. But
  it gives no dominance either way, which is the only comparison the
  box supports (note 78 rule 2). On the tray the player searches
  |tray| tiles: the union of R_T, 0–19 in subtraction families. On the
  board they search k boards, then |R_T| detents: 0–9 for `pv.ones`. So
  for small k the board inspects fewer items, and for large k the tray
  does. The family decides, not the template.
- **Mayer's coherence principle** (extraneous material lowers learning)
  needs the material to be extraneous. Every board here is a functional
  response carrier for a step the trace has, so it does not apply as
  stated.
- **Rule 11's "visible sentences"** counts sentences, not carriers, and
  extending it to carriers would be an invention.

So the research has to supply one of three things: a dominance under
the box that counts the board-search term; a source that prices the
number of response carriers (visual clutter, or choice among widgets)
for children; or an argument that the choice of board is itself a posed
decision the trace lacks. The last is the one rule 7 already prices,
and it is the cheapest to try first. Z2 settled it for `add.fact`
against `sub.fact`, where the operation was already committed. Whether
it holds for `pv.ones` against `pv.tens` against `pv.add_ten` has not
been shown. Open the note with these, and with FF1's case, and point §6
at it.

**FF3 (the board build's canvas fit). Correction.** The tie assumes both
builds are feasible, and rule 11's feasibility includes the layout
within the declared canvas (rule 10). On the bank, chart families hold
up to 12 board types (`mixed_sub`). In five families the boards alone
need 230 to 250 of the canvas's 435 cells (`mul_then_group`,
`equiv_numerator`, `mixed_sub`, `frac_compare_test`, `factors_story`).
That is before the chart, the givens and the option-drop options. Two
10-wide columns of boards fit in 29 columns only with 9 columns left for
the chart. The tray build replaces only the `pv.*` column boards, so it
saves little here. Whether either build fits is a layout computation
the record has to report, not something to assume. If the board build
fails it in some family, rule 11 drops it there before the tie arises.

## The rule after the fix

The correction to §2.1 can stand once FF1 is stated, and the widget
question is opened with FF1's case and the tray's declaration as inputs
(FF2). The record's dry run should report canvas fit (FF3).
