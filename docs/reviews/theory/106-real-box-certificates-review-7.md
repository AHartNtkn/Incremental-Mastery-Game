# Theory review 7 of note 106: certifying real parameter boxes (round 4, reader A)

- **Reviewer:** thread "Review note 106 round 4 (reviewer A)", reader A of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 7 as assigned; reader B works in parallel.
- **Not read:** reader B's review of round 4. None was on main when I started.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `f4ee3b40`
  (round 4: defect commit `193c5c50`, then side commit `f4ee3b40`; §8 patched, §§1–7 bannered) and
  its draft [`docs/ask-drafts/real-box-certificates-4.json`](../../ask-drafts/real-box-certificates-4.json)
  with its exit record.
- **Checked against:**
  - `docs/research-asks.md` A1–A4 and A8 (brief 5), note 105 R1–R5, R7, R8, `procedure/ask.py` on main;
  - notes 103 (R2, R3), 107, 96, 56 §3; CLAUDE.md rules 2, 5, 12 (whole) and 14;
  - note 15 §7.2 and §7.18 rule 12; resolution of problem 38 §6 ("Restriction of Θ", the
    conditioning paragraph) and "What the builder records"; note 39 S3/S4;
    `content/euclid-book1/DOMAIN.md`; decision 2026-11-26 "Book I target weights"; decision
    2026-11-30 on two reviewers;
  - `procedure/README.md` support fields; `procedure/check.py` (translate supports, refusals);
    `construct.py` `cells_from_cuts`; grade 4's `certify.py`, `prove.py`, `translation.json`;
    Book I's `record.py` and `translation.json`;
  - reviews 5 (`7c85ac5c`) and 6 (`b1b84326`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-7-check.py`](106-real-box-certificates-review-7-check.py)
  (run from the repository root; writes nothing) re-runs A1–A4 through ask.py on main with save and
  stage replaced in memory, and reproduces every figure below. I also ran
  `ask.py next real-box-certificates-4` (it reports the A4 exit) and
  `check.py content/euclid-book1 --stage translate` (29 families named outstanding).

## Verdict

**Fail.** Blocking B1–B3; editorial E1–E6.

## What holds

- **ask.py.** A1, A2 and A3 parse on main; A4 takes the "separated" exit, and the steps and exit it
  writes equal the committed ones (check item 1). `next` reports the exit.
- **Quotes.** All 24 quoted rows lie in their sources by `ask.enclosing` (item 2). Rows `computed`
  and `detection` now render CLAUDE.md rule 12 whole and the decision's *What*.
- **Units.** The three rows link 38 units; all 38 are disposed, 11 cited and 27 "does not bear"
  (item 2). The disposals I read are accurate for the certificate-form component.
- **Component 1.** Reading CLAUDE.md rule 12 whole ("judgment and proof that no function can
  decide") excludes the three proof-for-the-rest values and the one-cell proof: each would prove by
  hand a strict comparison, a made incidence or a parameter identity that a function decides. Among
  the remaining forms O13 ≥ O1′ ≥ O1 ≥ O0 holds family by family at every point, under the one
  compute assumption stated. I found no missing value of the certificate form: any other mix of
  provenance, intervals and exact algebra is a subset of O13's methods.
- **Reviewer count.** One reviewer for a cell's written proof, from the decision's *What* and note
  56 §3(c). Sourced.
- **Grade 4 precedent.** 186 supports: 172 enumerated, 4 enumerated and restricted, 10 by cells
  (item 7), with `prove.py` replaying each proof's mechanical part. Correct.
- **Notes 103 and 107.** Round 4 patches (method a) after round 3's rederivation, and names its
  method; defect and side fixes are two commits.

## Blocking

**B1. A value of component 2 is missing: seek another realization for the failing cells. The
note quotes the sentence that prescribes it.**

- Row `restriction`'s paragraph, quoted by the derivation itself, says: "If Θ is mandatory, any
  omitted parameter is a coverage failure. Record it and seek another realization. A release on Θ′
  is a different declared scope." The same paragraph says "A family of independently feasible θ
  need not admit one common template. Evaluate each common assignment separately and then test the
  retained family jointly." So the sources give a response to a failing cell other than "outstanding"
  and "restricted": re-select the family's realization (another candidate template or layout for
  the step types whose template fails there), restricting only what no realization covers.
- It is live in Book I: 66 of the 81 step types the record lists carry two candidates (item 3), so
  the joint selection (§7.18 rule 11) has an alternative for most types.
- Neither twin in A4 seeks one: the outstanding twin "records the failure as outstanding", the R twin
  "records it as `lost` with its mass". Under the box reading, at a point where a cell fails for
  the selected template and another candidate passes it, the realization value certifies the whole
  box and both twins do not, so O13R is strictly below it. Under the Θ′ reading it certifies a
  Θ′ at least as large. O13R is therefore not "at least every other option", and "decided" was
  reached without that value (brief 5, "no option is missing"; R5).
- **For a pass:** add the value to component 2 (or exclude it with a source), and evaluate. It
  touches the selection, so its A1 lands also in `construct.select`'s inputs.

**B2. The R options' value leaves out what rule 12 and row `conditioning` say a release on Θ′
costs, so "the twins tie" under the box reading, and the free guarantee, are not derived.**

- Row `rule12` renders rule 12 whole: a restricted Θ′ must "record the lost cases and mass, condition
  the law, and recompute rule 4's checks on the retained domain (§6)". Row `conditioning` says what
  that recompute can find: "A previously distinguishable pair can now have identical incidence
  columns if its last separator is lost. An anchor may disappear or a more expensive gate may be
  selected", and "Report the differing types, witnesses, columns and coverage when equality fails"
  (item 4).
- A4 says "No row makes the release worse" and lists three rows that do not; it does not read these
  two. The free guarantee says no option "touches … 124 anchors", which the rows say an R option can.
  §8.5 rule 2 conditions the law but drops the recompute (item 4).
- Under the box reading the outstanding twin keeps the stored columns and gates; the R twin can lose
  a separator or select a more expensive gate. So R is not shown ≥ its twin there, and the
  comparison may turn on the reading of "the whole declared parameter set" after all, which is the
  question review 5 B1 raised (A4's "two readings" sentence; note 105 R3).
- **For a pass:** put the recompute and its possible losses into the R options' value and into the
  free guarantee; either show from the rows that they do not reverse the twins' order under the box
  reading, or settle the reading from a source (whether Book I's Θ is mandatory), or take R3's exit.
  Rule 2 should name the recompute.

**B3. "A cell fails" is not defined against an undecided cell, and the R value counts releases that
rule 12 forbids.**

- Rule 12: "an incomplete search reports the uncovered cell or unproved implication as an
  outstanding obligation, and the family is not certified" (item 5). Restriction is "to the cases a
  template supports", Θ′ = {θ ∈ Θ | P(θ)}: a cell is lost only when P is refuted there, not when it is
  unproved.
- r(f) is "the cells where f's template fails leave passing cells of positive mass", and O1R, O1′R
  and O13R are valued "Θ′ released where r(f) holds and a cell fails". That counts a release at a
  point where some other cell is still undecided, which rule 12 keeps outstanding. §8.5 rule 2
  ("Where a cell fails, the passing cells are kept …") can be implemented in `check.py`/`record.py`
  as dropping undecided cells into `lost`, and rule 4 ("Until a family's certificate passes") does
  not say which wins.
- **For a pass:** define a failing cell as one where an obligation is refuted (by replay, exact
  algebra, or a reviewed counter-proof), require every cell decided before a release, and state the
  R values with that condition.

## Editorial

- **E1. Exact algebra and degrees.** "The theory of real closed fields is decidable" decides
  polynomial sentences; 28 of the 29 kept families have a real parameter in degrees (item 6), so the
  identities involve sin and cos of the parameter. Say the angle is first carried to a point on the
  unit circle (or by t = tan(θ/2)), with algebraic cell endpoints, so that s₃ is a decision procedure
  in fact. Also say that deciding an exact relation does not by itself decide the productions' float
  test against EPS (row `code`); an interval bound carries the exact result to the code.
- **E2. Refinement.** Row `keep_passing` says "keep the passing cells, refining cells across a
  threshold if needed", and Θ′ is "the largest individually valid support". §8.5 rule 2 keeps passing
  cells of whatever partition was cut, so its Θ′ can be smaller than the largest. Name the refinement.
- **E3. "Enters every option's proof part identically."** O0, O1 and O1′ have no proof part. The
  conclusion (a passed but wrong proof is valued as uncertified, so it can only tie) holds, but say
  it by that valuation, not by symmetry of proof parts.
- **E4. Hits that bear.** §8.2 says the search hits that bear are rows `target`, `real_ranges` and
  `detection`; rows `estimate_only` and `grade4_check` are decision rows from the same search
  (item 8). Review 6 B3 also named decision 2026-11-30 "Grade 4's rank stage …" (a review refuting a
  proved value); it is neither a row nor reported.
- **E5. Rule 3's wording-to-box `restricted`.** It is a change to record.py that neither component
  of A1 decides and A4 does not evaluate; `lost_mass` for it needs a law over the wording, which no
  row gives. Either make it a component, or move it to §8.6 as work the note names but does not
  decide.
- **E6. Note 103 R3 classing.** The side commit carries review 5 B2 and review 6 B3, both blocking,
  as citation fixes; and the draft, which the note says governs, already carried the corrected rows
  in the defect commit, so the side commit changes only the restatement. Note 103 §5 says a defect
  fix classed as side inflates s. Class it as a defect fix next round, or say why it is a citation.

## Reviews 5 and 6, every finding

| Finding | Status at round 4 |
|---|---|
| R5 B1 (restricted value missing; two readings) | Value added as component 2. Dominance under both readings not shown: B1 (another realization), B2 (recompute), B3 (undecided cells) |
| R5 B2, R6 B3 (grade 4 precedent misstated; grade 4 decision) | Resolved: row `grade4_precedent` matches the record; row `grade4_check` quotes the decision. The rank-stage decision is E4 |
| R5 B3, R6 B2 (two reviewers unsourced) | Resolved: one reviewer, from the decision's *What* and note 56 §3(c) |
| R5 B4 (landing files, workflow row, note 56 §3) | Resolved: six landing files, three rows, 38 units disposed, note 56 §3 is row `proof_judgment` |
| R6 B1 (exact algebra missing; rule 12 read whole) | Resolved: O13/O13R; proof-for-the-rest values excluded by rule 12. E1 on degrees |
| R5 E1, R6 E4 (interval plus proof; similarity reduction) | Resolved: excluded value; reduction placed inside the cells |
| R5 E2 (s₂ existential) | Resolved |
| R5 E3 (skills decision disposal) | Resolved: row `estimate_only` |
| R5 E4 (note 103 R2, R3) | Resolved: two commits, method named; classing is E6 |
| R5 E5 (record.py writes no `restricted`) | Resolved in A3 and rule 3; E5 on its scope |
| R6 E1 (README disposal; proof file generated) | Resolved: row `support_format`; rule 1 says the file is the replay's output |
| R6 E2 (one compute assumption) | Resolved |
| R6 E3 (escape rates) | Moot: no rates now |
| R6 E5 (passed but wrong proof; cost not a coordinate) | Resolved in substance; E3 on wording |
