# Theory review: note 81, learning cost in template selection (review 2)

**Verdict: pass.** JJ1 to JJ3 are resolved. Proposed rule 7 now counts
what the source counts, and it settles the carry case: `pv.ones` takes
the tray and `pv.tens` keeps its board. The relabelled draft's A4 exit
is right. Reviewer: the thread that wrote review 1, not note 81
(CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at `d71fb52`
([note 81](../../theory/81-learning-cost-in-template-selection-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§3–4 against note 15 §7.18 rules 7(d) and 11, note 80 §§3 and 3.1
  (the tray's 0–9 language; rule 6 and its worst-case bound n_t + r − 11),
  note 79 §2.1 (`pv.ones` has a chart cell at every occurrence; its
  anchor takes the trace's chart cut to the column), and the source as
  stated (new rules to learn; known rules transfer).
- `docs/ask-drafts/carrier-per-act.json` (A1 to A4) and
  `docs/ask-drafts/carry-learning-cost.json` (A1), against
  `docs/research-asks.md` A2 and A4 and `procedure/ask.py`.
- §4 item 3's arithmetic: n_t + r − 11 for each type.

## Review 1's findings

| Finding | Status | Where |
|---|---|---|
| JJ1 count rules to learn over the build | Resolved | §3: C counts distinct carriers in the whole build, each once. The per-family maximum is withdrawn with its reason. The carry case is (a) two rules against (b) one, because the zero types already bring the tray in, so `pv.ones` takes the tray |
| JJ2 per-family claims | Resolved | §3: the 4-and-4 in `add_multi` is noted as not what C counts |
| JJ3 the per-rule ask is optional; the trail's labels | Resolved | §4 item 3 marks the ask optional and says what it would decide. The draft's A1 options now read "tray for `pv.ones`, board for `pv.tens`" against "board for `pv.ones` and `pv.tens`", which is what A4 compared |

## The trails

- **`carrier-per-act`.** Under A2's objective (rule 11 with rule 6, and
  without rule 7, which is the question), the two relabelled options are
  equal on every criterion. `pv.ones`'s worst-case bounds are equal at
  n_t = 1, r = 10. Only the canonical encoding orders them. So
  `infinite_or_tie` is the right exit, and its consequence, the
  objective becoming research, is this note.
- **`carry-learning-cost`.** The draft holds A1 only. That fits a
  refusal at A2: `ask.py` saves a step only once it passes, and A2 stops
  the ask while an input has no source. The open input is the operating
  point, the number of carrying-column commits over the course. That
  comes from the planner on the grade 4 DAG and durations, which have
  not run, so it is computed later, not asked. The note says so. The
  arithmetic holds:
  - `pv.ones` on the tray with n_t = 2: 2 + 10 − 11 = +1 for the board,
    so −1 for the tray;
  - `pv.tens` on the tray: 2 + 2 − 11 = −7, so +7 for the tray.

  That is net +6 items per carrying column for putting the carry on the
  tray too, or 0.12 to 0.6 s at the declared slopes.

## Rule 7(d) for `pv.ones` on the tray

Every `pv.ones` occurrence has a chart cell, its anchor included through
the trace's chart cut to its column (note 79 §2.1). The tray's 0–9
covers R_T, so the template is feasible in every family that holds the
type.

## Common-sense look

In 47 + 38 the child drops a 5 tile into the answer cell and drags 15
onto the two-detent carry board. A teacher would draw both digits the
same way. The note states that, and it states why the carry differs: a
faster two-detent search that the box prices. It also states what would
change it, a sourced learning time per rule. This is the defensible
state under the sourced rules. It is not ideal, and the note says so.

## The rule

Proposed rule 7 (fewest distinct response carriers in the build, as the
last criterion before the canonical tie-break) can be adopted, with the
carry case as §4 gives it.
