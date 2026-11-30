# Theory review 8 of note 106: certifying real parameter boxes (round 4, reader B)

- **Reviewer:** thread "Review note 106 round 4 (reviewer B)", reader B of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 8 as assigned; reader A works in parallel.
- **Not read:** reader A's review of round 4 (review 7). It landed on main while I worked, and I did
  not open it before recording this.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `f4ee3b40`
  (defect commit `193c5c50`, method (a) patch, then side commit `f4ee3b40`; §8 and its rule §8.5)
  and its draft [`docs/ask-drafts/real-box-certificates-4.json`](../../ask-drafts/real-box-certificates-4.json)
  with its exit record.
- **Checked against:**
  - `docs/research-asks.md` A1–A4 and A8 (brief 5), `procedure/ask.py` on main; note 105 R1–R5, R7,
    R8 (brief 5's test); notes 103 (R2, R3), 107, 96; note 56 §3;
  - CLAUDE.md rules 2, 5, 12 (whole) and 14, and "How to settle an open question";
  - note 15 §7.2 and §7.18 rules 4, 12 and 14; the resolution of problem 38 §6 (obligations,
    "Restriction of Θ" and the paragraph after it) and "What the builder records"; note 39 S3, S4;
  - decisions 2026-11-26 "Book I target weights", 2026-11-26 "Grade 4 certificates: what the checks
    implement", 2026-11-29 on real ranges, 2026-11-30 "Two independent reviewers …";
  - `procedure/README.md` "What every subject must store"; `check.py`, `construct.py`; Book I's
    `productions.py`, `tools/record.py`, `DOMAIN.md`; grade 4's `tools/certify.py`, `tools/prove.py`,
    `translation.json`, `proofs/`;
  - reviews 5 (`7c85ac5c`) and 6 (`b1b84326`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-8-check.py`](106-real-box-certificates-review-8-check.py)
  (run from the repository root; writes nothing) re-runs the draft's A1–A4 through ask.py on main
  with save and stage replaced in memory, and reproduces every figure below. I also ran
  `ask.py next real-box-certificates-4` (it reports the A4 exit, "the derivation decides", exit
  status 0) and `check.py content/euclid-book1 --stage translate` (29 families outstanding, as row
  `families` says).

## Verdict

**Fail.** Blocking B1–B4; editorial E1–E7.

## What holds

- **ask.py.** A1, A2 and A3 parse on main. A4 takes the "separated" exit, and the steps and exit it
  writes equal the committed ones (check item 1). `next` reports the exit.
- **Quotes.** All 24 quoted rows lie word for word in the paragraph or item ask.py renders (item 2).
- **Disposal.** ask.py lists 38 units for the three rows. 11 are cited and 27 marked "does not bear",
  as §8.2 says (item 3). One reason is wrong (E1).
- **Author's claims checked.** A1 names the workflow row and lands in `check.py`, `construct.py` and
  `productions.py`. The failing-cells component is there. Row `computed` renders rule 12 whole. The
  reviewer count is one, from the decision's *What*. Row `grade4_precedent`'s counts are right:
  172 enumerated, 4 enumerated and restricted, 10 by cells (item 4).
- **Form, at a fixed reading.** Holding the failing-cells setting fixed, O13 ≥ O1′ ≥ O1 ≥ O0 at every
  point and family holds, and O13 is strictly above O1′ where s₃ holds and s₁ does not. The three
  excluded "written proof for the rest" values each hand-prove some obligation that a function
  decides (the strict comparisons, the constructed incidences), so their exclusion stands under
  both readings of B1.
- **Notes 103 R2 and R3.** Round 3 rederived and round 4 patches, and the commit names its method.
  Defect fixes and side fixes are in two commits (see E5 on the classing).

## Blocking

**B1. "No function can decide" is read as "decidable in principle". That reading excludes the
project's own precedent, and the landed rule turns on it (CLAUDE.md rule 12; "How to settle an open
question" step 2; note 105 R3).**

- The derivation says "No input row bounds the build's compute … so cost is not a coordinate", and
  it excludes the proof values because exact algebra decides identities, "since the theory of real
  closed fields is decidable" (item 4). Under that reading, any obligation over a finite Θ is decided
  by enumeration, however large Θ is.
- Grade 4 reads the same words the other way, and its reading is adopted. `certify.py` says
  "Families whose support is too large to enumerate are certified by the symbolic proofs in
  content/grade4/proofs/". `add_multi`'s Θ is finite (digit counts 3 to 6), and it is certified by a
  written proof. Decision 2026-11-26 "Grade 4 certificates: what the checks implement" gives the rule
  `prove.py` checks such a proof by. Note 56 §3(c), the source of CLAUDE.md rule 12, keeps "whether a
  cell's proof is valid" as judgment and names grade 4's `prove.py` as the construction around it.
  Rows `grade4_check`, `grade4_precedent` and `proof_judgment` cite all three. Under the note's
  reading, grade 4's 10 cell certificates prove by hand what a function decides, so rule 12 would
  exclude them.
- The rule turns on the reading. Under the note's reading, §8.5 rule 1's third method, "a written
  proof … only for what no function decides", is empty for every family: the code is a finite
  program, and the certified object is the code as it runs (row `code`). So s₂ never applies, and
  O1's value ("decided by a terminating run at about 3.6e13 cells") stands. Under grade 4's
  reading, "decides" means decides within the build. Then O1 is 0, as round 2 valued it, and the
  proof part covers what is infeasible. I find O13R's dominance survives under both readings,
  because O13's form adapts to either. But what the rule lets a family prove by hand differs, and
  the derivation does not mention the conflict.
- *For a pass:* settle the reading from the texts that conflict (grade 4's decision, note 56 §3(c),
  `certify.py`), and record that where the conflict lives. Then state O1's value and rule 1's third
  method under that reading. Alternatively, show that both readings give the same rule.

**B2. O13R is separated from O13 only under the Θ′ reading. Under the box reading they tie at every
point (note 105 R3; research-asks A4).**

- The derivation says so itself. Under the box reading "So the twins tie", and the only strict
  point over O13 is "where r(f) holds and a cell fails, under the Θ′ reading" (item 5). So under one
  reading A4 separates the pair, and under the other it leaves O13 and O13R unseparated.
- The note argues that "the comparison does not turn on which reading is right", because R ≥ its
  twin under both. That treats the reading as another point of brief 5. But brief 5's points are
  "each value A4 leaves open for a fact or a measured input". A term with two readings is not one of
  those. A4's 2026-11-30 sentence sends it to A2's exit (R3). Which option is decided between O13
  and O13R, and so whether rule 2 lands at all, depends on the reading.
- *For a pass:* settle the term from the rows' words. The texts include whether Book I's boxes are
  mandatory in §6's sense ("If Θ is mandatory, any omitted parameter is a coverage failure"),
  DOMAIN.md's step-4 restriction of every box, rule 12's "Θ′ is a different declared scope", and
  grade 4's 4 restricted supports. Otherwise take A2's exit, or cite a source by which a tie under
  one reading and a strict gain under the other count as separated.

**B3. §8.5 rule 2 lands a restriction that departs from rule 12. The derivation's "No row makes the
release worse" leaves out what the rows say a restriction costs.**

- Rule 12 (row `rule12`, rendered whole) says a restriction must "record the lost cases and mass,
  condition the law, and recompute rule 4's checks on the retained domain (§6)". Rule 2 records
  and conditions, but it never recomputes rule 4's checks (item 5).
- Rule 2 does not say what a failing cell is. Resolution 38 §6 defines Θ′ = {θ ∈ Θ | P(θ)}. Rule
  12's limit sentence says an incomplete search "reports the uncovered cell … and the family is not
  certified". So a cell drops out of Θ′ only when P is decided false on it, after refining across
  the threshold. A cell left undecided keeps the family outstanding. As written, "where a cell
  fails, the passing cells are kept" also lets undecided cells be dropped. That would release a Θ′
  wherever some passing mass is decided, which is the uncovered-cell case rule 12 forbids. The
  definition of r(f) ("the cells where f's template fails") reads the narrow way. The rule should
  too.
- Row `conditioning` renders the whole paragraph after "Restriction of Θ". The derivation reads only
  its zero-mass sentence. The same paragraph says "A previously distinguishable pair can now have
  identical incidence columns if its last separator is lost. An anchor may disappear or a more
  expensive gate may be selected." None of these is on the objective row, so the comparison on the
  objective may still hold. But "No row makes the release worse" is false as written. The
  derivation should say that these costs fall outside the objective, and rule 2 should carry the
  recompute that finds them.
- *For a pass:* rule 2 recomputes rule 4's checks (and §6's re-ranking) on the retained domain. It
  defines a failing cell as one where P is decided false, and undecided cells stay outstanding. The
  derivation states the costs of a restriction, from row `conditioning`'s paragraph, as outside the
  objective.

**B4. Rule 1's second method decides the code's tolerance tests by algebra over the reals. Without
an error bound, that is not a decision of the certified object (row `code`; round 1 F3).**

- Row `code` says the certified object is "the productions as they run: incidences tested against
  EPS = 1e-7, reach tests against 1e-9, coordinates rounded to 9 places". `productions.py` has 16
  comparisons with a 1e-9 tolerance and its EPS tests (item 6).
- An identity proved over the reals, such as §5's 18 angles "equal by the figure's symmetry",
  shows that the exact quantities are equal. It does not show that a float test passes when it is
  evaluated on coordinates rounded to 9 places, for example `lo - 1e-9 <= x` or
  `abs(c) < EPS * …`. That takes a bound on the rounding error over the cell. Where the code compares
  or branches on two quantities equal by identity, rounding noise picks the branch, and real algebra
  cannot say which way.
- §8.5 rule 3 changes the productions only so that they "record how each point is made", which
  covers incidences. Nothing covers identities. Review 6 marked round 1's F3 (proofs about exact
  geometry against float code) resolved through O2's row, which priced that error analysis. O2 is
  gone, and nothing now carries it. As defined, s₃ cannot hold on the code as it runs.
- *For a pass:* name the method that carries an exact identity to the code's test. That is either a
  computed float-error bound over the cell (itself a function, so not a written proof) or an
  extension of rule 3's change to the productions so that identities are tested exactly too. Then
  value s₃ accordingly.

## Editorial

- **E1.** The disposal of `content/grade4/DOMAIN.md#what-the-bank-will-store-s4-s5` gives the
  reason "grade 4's integer ranges; enumerable, so not this decision's case". 10 grade 4 families
  were not enumerated, because their supports are too large, and row `grade4_precedent` says so. The
  reason contradicts the row. This unit is where B1's precedent is declared.
- **E2.** Row `grade4_precedent` is a parameter row sourced to `prove.py`. Its counts (172, 4, 10)
  are what `translation.json` holds, and `record.py` writes that from `certify.py`'s and `prove.py`'s
  certificates. `prove.py` computes only the 10. R2 asks for the source to be the code that computes
  the counts.
- **E3.** s₁ and s₃ say "decides", but O13's value needs "decides and passes". A cell decided
  failing is r(f)'s case, not a certified one. O13's value, "the families where s1, or s3, or s2 on
  the remainder, decides every cell", should say "passes".
- **E4.** Row `restriction`'s paragraph says "Record it and seek another realization", and it says
  to "Evaluate each common assignment separately". Neither is a value of the failing-cells component,
  and neither is placed upstream of it. Under the box reading, another realization is the only value
  that could certify a box where a cell fails for one template. Say that it is the selection's work
  (rule 11), run before failing cells are restricted, or add it as a value.
- **E5.** The side commit `f4ee3b40` lists R5 B2 and R6 B3 as citation fixes. Both were blocking
  findings on the question. The draft's row change is in the defect commit, so only the note's
  restatement is a side fix. Note 103's residual warns that a misclassed defect fix inflates s.
  Class such items with the defect fixes.
- **E6.** The derivation answers row `scope_first` with "it does not change `families.json`". But
  S3's sentence is about "which target to serve", and the release serves D′. The sources that make
  a step-4 release admissible are rule 12's "a different declared scope", DOMAIN.md's step-4
  `restricted`, and grade 4's 4 restricted supports. Cite those.
- **E7.** The title still reads "similarity reduction and interval cells". §8.4 now calls the
  reduction a choice of cells inside any form, and the rule is O13R. Retitle when the rule is
  adopted.

## Reviews 5 and 6, every finding

| Finding | Status at round 4 |
|---|---|
| R5 B1 (restricted value missing) | Resolved as a component. Its rule and separation are B2 and B3 |
| R5 B2, R6 B3 (row `grade4_precedent` misstates; grade 4 decision not a row) | Resolved: counts verified, row `grade4_check` added. Source nit E2; a disposal contradicts it (E1) |
| R5 B3, R6 B2 (two reviewers unsourced) | Resolved: one reviewer, from the decision's *What* |
| R5 B4 (landing files, workflow row, note 56 §3) | Resolved: three rows, six landing files, 38 units disposed, note 56 §3 cited |
| R6 B1 (exact algebra value; rule 12 read whole) | Resolved as an option. The reading it brought in is B1, and its soundness on float code is B4 |
| R5 E1, R6 E4 (interval cells with a proof; similarity reduction) | Resolved: excluded value; reduction placed inside the forms (title, E7) |
| R5 E2 (s₂ and O12's value) | Resolved: "s₂ on the remainder"; wording E3 |
| R5 E3 (skills decision's sentence) | Resolved: row `estimate_only` |
| R5 E4 (note 103 R2, R3) | Resolved: method named, two commits (classing E5) |
| R5 E5 (record.py writes no `restricted`) | Resolved: §8.3 start state and rule 3 |
| R6 E1 (README disposal; proof file generated) | Resolved: row `support_format`; rule 1 says the replay's output is the proof file |
| R6 E2 (one compute assumption) | Resolved as stated; that assumption is B1 |
| R6 E3 (escape rates disagree) | Moot with one reviewer |
| R6 E5 (passed but wrong proof; cost) | Resolved: both stated in A4 |
