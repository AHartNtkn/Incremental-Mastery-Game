# Trace review 3 (P step 2)

Independent reviewer, 2026-11-25, reading the bank after the rework for
[review 2](trace-review-2.md) (172 problems, 187 traces, 2,753 steps, 41
anchors). Findings as reported; dispositions follow in their own section.

## Findings: the bank does not pass

**Read:** note 15 §7.3, §7.15, §7.16 and §7.18 rule 13; note 43 Q1;
brainstorm 08 §5; LOG items 1–37; reviews 1 and 2; productions.py and the
methods in teacher.py; every trace and anchor. `check.py` passes; no
story has more than two sentences. No files edited.

A careful teacher would accept most of the column, long-division,
rounding, place-value and fraction traces.

### Severe (change Split's units)

- **S1.** `op.*` and `bind.*` mix several recognitions under one key. In a
  missing-factor clause whose answer is a fact both ÷ and × pass, so the
  recorded feature does not settle `op.div`/`op.mul`; `anchor-op.div`
  uses such a clause. `op.mul`/`bind.mul` cover total-unknown and
  factor-unknown, so LOG 27's reason for merging no longer holds.
  `bind.add` for a rectangle's perimeter folds in "opposite sides are
  equal" (the square has its own step).
- **S2.** `other_rectangle` traces a factor search (every earlier pair,
  long divisions, the even test) where a learner recalls 4 × 9 = 36.

### Medium

- **M1.** Fractions compared by cross-multiplying; the common denominator
  is never written though the reason names same-size parts.
- **M2.** Taught methods neither traced nor refused: mixed numbers by
  converting to parts vs wholes and parts (4.NF.3c); comparing with ½
  where it is the natural route (NYSTP-2026-5, NYSTP-2025-24).
- **M3.** Families with many right answers have one trace (`dec_between`,
  `dec_less`, `between_units`); for `round_cards` "any", routes that try a
  card that does not fit are not stored.
- **M4.** The answer "2 0/3" (MCAS-2026-18), against LOG 23.
- **M5.** Trivial operands remain: division by 1 and 10 ÷ 10 by facts;
  17 × 1 steps by `mul.fact`; MCAS-2025-14c's use/skip decisions before
  6 × 3; sums of place-value terms by pairwise columns with many copies.
- **M6.** x − x by `sub.fact` up to 18 and `sub.self` above: a production
  bound, not teaching, chooses.
- **M7.** Place names inside long division contradict the chart ("the
  tens hold 3" while computing 30 − 28 hundreds).

### Low

- **L1.** Anchor reasons filled from a template.
- **L2.** The `mul.one` reason is backwards for n × 1/d.
- **L3.** "1 hundreds", "1 are left over" and the like.
- **L4.** NYSTP-2026-44: two traces share a method label.
- **L5.** MCAS-2024-28c states the answer from the given alone; the keep
  decisions that choose it are not inputs.

### Review 2 rechecked

Holds: A1, A2 in form, A4, A6, A7, A8, B10–B12, B14–B20, C21 (as
recorded), C22, D23 narrowly, D24, D25. Partial: A5 (M3), A9 (M5), B13
(M7). Does not hold: A3 (S1).

## Dispositions

The rules adopted are LOG items 38–44.

| # | Disposition |
|---|---|
| S1 | Fixed. `op.*` and `bind.*` are gone. A clause is read by one recognition keyed by the pattern sought (`rel.product`, `rel.sum`, `rel.factor`, `rel.part`), which places the known quantities; the method is a decision only where two are taught (`meth.*`); a rectangle's perimeter takes `geo.rect_sides` first (LOG 38). |
| S2 | Fixed. Three routes, each traced: 1 by the area, a recalled times fact, or a chosen side and a division (LOG 39). |
| M1 | Fixed. The common denominator is always written and named (twentieths). |
| M2 | Fixed. Comparing with one half is a second traced method wherever it settles the comparison; mixed numbers have both methods traced in `mixed_sub`, `mixed_add_sub` and `mixed_sum_test` (LOG 40). |
| M3 | Fixed. Ranges have a second route, a number chosen and checked against both bounds; `round_cards` "any" stores a route that backs up over cards that do not fit (LOG 41). |
| M4 | Fixed. Wholes with nothing over are a whole number; the checker agrees (LOG 43). |
| M5 | Fixed. `mul.one`, `div.one`, `div.self` wherever they apply; division by 10 by place value; no use/skip decisions; numbers filling different places are combined in one step (LOG 42). Copies fall from 293 to 227 over more traces. |
| M6 | Fixed. A number minus itself is `sub.self` at any size (LOG 42). |
| M7 | Fixed. Subtraction inside a division names the dividend's places (LOG 44). |
| L1 | Fixed. Anchors keep the source reason where everything it names is shown; otherwise the reason is written from the anchor's inputs (LOG 44). |
| L2 | Fixed. The `mul.one` reason states the product as written. |
| L3 | Fixed. Singular units throughout (LOG 44). |
| L4 | Fixed. Method names name the quantities. |
| L5 | No change. The answer is the displayed candidate, carried by `ans.state` (base); which candidate is settled by the keep decisions, which are steps. Rule 9 asks only that inputs not on the display be produced by steps, and the candidate is on the display. |
