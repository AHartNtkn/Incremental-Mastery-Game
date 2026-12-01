# Tool review: `book1-tools` (review 4)

**Verdict: pass.** This review covers two changes:

- `99331b9d`: the box reads stated bounds with the stored figure's
  rounding error;
- `1429bf90`: Book I's ports pick is ordered, and m is counted as the
  reading's words.

Both are licensed. Both implement their decision's text, and both were
measured. Rerun, the stages they feed compute the same values as the
stored outputs, the sweep included.

This review sits beside the content because it names Book I families
(CLAUDE.md rule 10).

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build teaching interfaces for each skill".
- **Reviewed:** `99331b9d` and `1429bf90`, on main at `1429bf90`, under
  decisions 2026-11-30 "Book I: the box reads a stated bound with the
  stored figure's rounding error" and 2026-12-01 "Book I's ports pick is
  ordered, read as TRANSLATE.md §1's every ordered tuple".
- **Method:**
  - a `git archive` scratch tree, with `solve.py`, `anchors.py`,
    `check.py`, `translate.py`, `sweep.py` and `record.py` rerun there;
  - Book I's tool tests;
  - draws at the declared edges with `sweep.run`;
  - a scratch script that dumps every ports context of the bank from
    `bindings.annotate` with `bindings.count`, and compares it with the
    session's `countFree`.

  Nothing in the repository was written except this review.

## The box and rounding (`99331b9d`)

- **The error bounds derive.**
  - `STORED` = √2 · 5·10⁻¹⁰ is the most a point moves when each of its
    coordinates is rounded to 9 places (`trace.pt`).
  - A length moves by at most 2·STORED.
  - `ratio_error` is the bound (e_a + (a/b)·e_b)/(b − e_b) on |a′/b′ −
    a/b|, which follows from (a′b − ab′)/(bb′).
  - An angle at v moves by at most 2·STORED/|va| + 2·STORED/|vb|
    radians, because moving v turns both arms.
  - A point's gap from a line allows for:
    - the point's own move;
    - the line's move at the foot, at most STORED·(|da| + |db|)/|ab|;
    - the line's turn over the gap;
    - the whole doubled.

    This is generous, not tight. It widens a bound only by the rounding,
    so the declared Θ is kept and nothing outside it is let in, which is
    what the decision says.
- **Measured.**
  - `test_a_declared_edge_passes_the_box`:
    - 100 draws at each edge of `square_secant_exceeds_diagonal`'s
      `BE_over_side` (0.2 and 0.8) pass;
    - a point 10⁻⁵ under the bound is still refused;
    - one 2·10⁻⁹ under (past the old slack, within rounding) is kept.
  - I added the other family the decision names,
    `isosceles_perpendiculars_sum`. 100 draws at each edge of
    `AD_over_AB` (0.2 and 0.8) give 100 of 100 "pass".
  - I did not rerun the 168-edge sweep of note 106 review 16. The two
    families it found at fault now pass at both edges.

## The ordered pick and its count (`1429bf90`)

- **It follows TRANSLATE.md §1.**
  - The three `ports` laws now state `pick.order: "ordered"`, under the
    reading "H*" (no cap, no repeater limit, repeats in every run).
  - That is §1's "a carrier may be appended more than once … every
    ordered tuple of visible carriers of the ports' sorts is a legal
    binding".
  - This answers item compiler review 5's I5-1 at its source: the record
    now states the order its convention states.
- **The Python count equals the session's.**
  - I dumped every ports context of the bank: 1,150 contexts, 507 with a
    carrier in two sorts. For each, `bindings.count` was set against
    `interfaces/src/engine/bindings.ts` `countFree` on the same
    signatures and sorts.
  - **1,146 agree exactly.**
  - The other 4 are `def.square_from` in two problems, with counts from
    3.6·10¹³⁴ to 9.6·10²⁹³. They differ only in the 15th or 16th digit:
    Python counts in integers and the session in doubles.
  - `tools/test_bindings.py` also checks the count against enumeration
    on the traces' small displays.
- **Tests:** `content/euclid-book1/procedure/tools`, 40 of 40 pass.

## Reproduction

- `pipeline.py status euclid-book1` shows trace, split-anchor, types,
  sweep and translate current.
- In the scratch tree, rerunning `solve.py`, `anchors.py`, `check.py`,
  `translate.py` and `record.py` gives:
  - 158 bank files;
  - 165 atoms and 124 anchors;
  - the P check passed;
  - 81 step types and 1,215 commits;
  - 158 families with 5 refused (9.6%), and 1,205 commits.

  Each output was parsed and compared with the stored one at
  `1429bf90` by value: the same keys, lists of the same length and order,
  and the same numbers and strings. All 163 are equal: the 158 bank files,
  the split, anchors, anchor families, `translation_types.json` and
  `translation.json`.
- `sweep.py` (500 draws, seed 12, 4 jobs) ran to the end in 76 minutes.
  Its `sweep.json` equals the stored one by the same comparison. The
  sweep reads `productions.py`, which `99331b9d` changed, so this rerun is
  the one that shows the box's widened bounds leave the sweep as stored.

  *Amended 2026-12-01.* The first version of this section compared the
  outputs byte for byte and left the sweep unreproduced after a 25-minute
  limit. Byte-for-byte checks are banned in this repository (decision
  2026-12-01 "No byte-for-byte checks", CLAUDE.md rule 16), so both
  were redone as above.

## Observations (not findings)

- **The count's size.** Book I's largest m reaches 9.6·10²⁹³. In the
  session that is a double, which runs out at about 1.8·10³⁰⁸. The
  record's Python integers stay exact. Measured on the session's
  `countFree`: one `*` point port gives 2.9·10³⁰⁰ on 140 points and
  Infinity on 145, and `compile.ts` carries it into m and the lesson cap
  without refusing. That code is the item compiler's, not this tool's, so it went
  to the item compiler's builder as a finding (item compiler R8-1).
- **The `*` run's reach.**
  - §1 says "every ordered tuple". The count stops each `*` run at the
    display's carriers of its sort (the reading's reach). `decodes`, like
    the session's `legalOrdered`, puts no length bound on a run.
  - So m is finite while the legal groups are not. This is item compiler
    review 7's R7-1, seen from the record's side.
  - The decision states the bound as note 104's open question, so it is
    a declared residual here, not a defect of this tool.
- **Components.** The decision's residual on how the compiler lays a
  product's read components (34 reads in 19 problems) is the item
  compiler's to answer.
