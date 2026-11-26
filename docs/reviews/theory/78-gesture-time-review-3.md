# Theory review: note 78, the time a gesture takes, in choosing drag or entry (review 3)

**Verdict: fail.** Rule 2, its shared-operator dominance test and the
threshold are right, and so is the verdict that the board stays
feasible. But §4 reaches that verdict through sources that do not say
what they are cited for (Q1), describes the board's search wrongly
(Q2), and hands the remaining cost to a layout choice that nothing
governs and that rule 11 would decide the other way (Q3). Reviewer: the
thread that wrote reviews 1 and 2, not note 78 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `2210496`
([note 78](../../theory/78-gesture-time-in-template-selection-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

Q1 and Q3 must be answered before adoption; Q2 and Q4 are corrections.

## What was checked against what

- §§2–5 against note 15 §7.18 rules 6, 10, 11 and 12; the resolution of
  problem 38 §5 (a declared menu of "carrier, layout and interface
  templates"; priorities as declared design conventions);
  `content/grade4/TRANSLATE.md` §1 (canvas 1,280 × 720, 44 px targets, the
  board 29 × 15 with one row reserved; "number-board when every result
  the type must give is below 435"); `durations.json`.
- The cited literature, read at its source: Hornof & Kieras (1997), CHI
  '97 paper page; the UCI ICS 104 course notes the note links. Wolfe
  (1998) taken as the note states it (20–30 ms per item, target
  present). Cockburn, Gutwin & Greenberg (2007), the usual primary
  source for novice and expert menu selection, could not be retrieved;
  nothing below depends on it.

## Review 2's findings

| Finding | Status | Where |
|---|---|---|
| M1 the box already decides rule 2 | Resolved | §3: under the box no drag is dominated; the rule is a locate-term rule |
| M2 shared operators | Resolved | §2 |
| M3 slips | Resolved | e = 1 − 10⁻⁷; the 0.84 s figure is gone |
| M4 the box's claim to cover players | Partly | §3 states it, and says it "is recorded against the durations box (durations tool, `procedure/owners.json`)". Nothing is recorded there or in any durations file at `2210496`; the note is the only record. Record it, or say the note is the record (Q4) |
| M5 where the criterion joins | Resolved | §1 and rule 2 amend the resolution of problem 38 §5 |

## What holds

- **The threshold.** t_entry − t_drag = P_f + BB + (n+1)K − P₁ − P₂ − 2B
  − L with M cancelled; BB and 2B cancel; at P_f = 1.5, K = 1.2,
  P₁ = P₂ = 0.8 the field dominates only if L_min > 1.2(n+1) − 0.1 s:
  2.3, 3.5 and 4.7 s for one, two and three characters. Board results are
  below 435, so n ≤ 3. Pairing K's high end with L's low end is the
  worst case over the box because the box is a product of ranges.
- **Whose L sets the bound.** Rule 2 is dominance "for every operator
  vector of the box", so L_min is the fastest admissible player's. That
  is the rule's own definition, not an assumption about who plays. Under
  a box with no distribution over players, dominance is the only
  comparison the declared model supports; an expected-time criterion
  would need a declared distribution the repo does not have. So the
  coordinator's question has an answer: yes, the population lower bound
  is set by the best player the population admits, and (Q2) that player
  need not be practised.
- **The verdict.** The board stays feasible under rule 2 (with the
  argument of Q2, not §4's).

## Findings

**Q1 (the sources do not support §4's uses). Must fix.**
- Hornof & Kieras (1997) modelled Nilsen's data on menus of three, six
  and nine items, from experienced mouse users, slope about 100 ms per
  item. §4 applies the slope to 435 items ("far more"). That is an
  extrapolation by a factor of about 50 beyond the data; say so or drop
  it.
- The UCI course notes are cited for practised users' search being
  "nearly constant (i.e., independent of n)". The page says "Advanced
  users remember the approximate position of frequently used items",
  and cites no study. It is not a primary source (CLAUDE.md rule 1 asks
  for one), and its model, recall of the positions of a few frequent
  items, is not the board's case: the number sought changes with every
  item, over 435 positions.
- So "a practised player who uses the order" reaching a near-constant
  L is unsourced. The verdict does not need it (Q2), so replace the
  claim rather than source it.

**Q2 (the board's search is described wrongly; the verdict needs no
practice). Correction.** §4 says that finding a number by its order on
29-wide rows "means dividing by 29", so a child who cannot falls back to
scanning all 435. It does not. Each row starts at a number shown on the
board (0, 29, 58, …, 406; the note, like this review, takes the detents
to show their numbers, which `TRANSLATE.md` should declare); a player compares the target with the 15 row
starts, then scans at most 29 cells in one row, comparing whole numbers
below 435, which is grade 4 content the player meets on these very items
(4.NBT.2). That inspects at most 44 items, about 22 on average: about
0.5 to 0.7 s at the note's Wolfe slopes and about 2.2 s at Hornof and
Kieras's 100 ms per item, used within its own order of magnitude. Every
figure is below the two- and three-digit thresholds (3.5 and 4.7 s). For
one-character responses (threshold 2.3 s) the targets 0 to 9 are the
first ten cells of the first row. So L_min is below the threshold for an
unpractised player who uses the order, and the verdict holds without §4's
"nearly constant" claim. This is still an argument from search slopes
measured on other displays; state it as a bound, not a measurement.

**Q3 (the layout move is not sound as stated). Must fix.** §4's last
paragraph proposes a board of ten per row, "a property of the
instrument's layout (§7.18 rules 6 and 10), which the grade 4 thread can
change as a chosen input without any change to rule 11". Three problems.
- Rule 10 is an item's initial layout (givens, goal, empty places). The
  board is a drag template, declared under rule 6 and offered in the
  resolution of problem 38 §5's "declared menu of carrier, layout and
  interface templates".
- A decade-aligned board does not fit the declared instrument at the
  same size: with 44 px targets and one row reserved, the canvas holds 15
  rows, so ten per row gives 0 to 149 and twenty per row 0 to 299, not
  0 to 434. It changes which types can take a board at all.
- If both boards are on the declared menu, rule 11 chooses between them
  and prefers the 29-wide one: it gives a drag to more types, then has
  the larger m and so the larger least e. So choosing the aligned board
  is not a free chosen input; it goes against rule 11 on a criterion
  (search time at first meeting) that rule 11 and the box do not price.

The cost the paragraph is after (a learner's first meetings with a
layout, which KLM does not model, as the residual says) is real and
unpriced. By CLAUDE.md rule 2 that is a research question, not a choice
for the grade 4 thread: state it as open (what prices a template's time
before practice, and does it enter rule 11 or the durations box?), and
drop the suggestion that the layout can be changed without it.

**Q4 (M4's record). Correction.** §3 says the population gap in the
durations box "is recorded against the durations box (durations tool,
`procedure/owners.json`)". `owners.json` has no such entry and no
durations file mentions it. Write the record where the durations
builder will see it, or say this note is the record.

## What a passing version needs

Keep §§1–3 and rule 2. Replace §4's search argument with Q2's bound and
drop the practised-user claim; restate the layout paragraph as an open
question (Q3); fix the record (Q4).
