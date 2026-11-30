# Theory review 5 of note 106: certifying real parameter boxes (round 3, reader A)

- **Reviewer:** thread "Review note 106 round 3 (reviewer A)", reader A of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 5 as assigned; reader B works in parallel.
- **Not read:** reader B's review. None was on main when I started or when I recorded this.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `b25ca42e`
  (§8, round 3; §§1–7 bannered) and its draft
  [`docs/ask-drafts/real-box-certificates-3.json`](../../ask-drafts/real-box-certificates-3.json).
- **Checked against:**
  - note 15 §7.2 and §7.18 rules 12 and 14; the resolution of problem 38 §6 (obligations,
    "Restriction of Θ") and "What the builder records";
  - note 39 S3 and S4; `content/euclid-book1/DOMAIN.md`; decision 2026-11-26 "Book I target weights";
  - `docs/research-asks.md` A1–A4 and A8 (brief 5), note 105 R1–R5, R7, R8, `procedure/ask.py` at
    `b25ca42e`;
  - notes 103 (R2, R3), 107 (R1), 96 and the decision on two reviewers; note 56 §3;
  - CLAUDE.md rules 5, 12 and 14; `procedure/README.md` "What every subject must store";
    `procedure/check.py` translate supports; grade 4's `tools/prove.py` and `translation.json`;
  - reviews 3 and 4 (round 2) in full, every finding.
- **Method:** I re-ran the stored A1–A4 through `ask.py set` on a scratch slug (removed after; the
  steps stored equal the committed ones and the A4 exit record is reproduced), and ran `ask.py next`
  on the draft (it reports the A4 exit). The figures below are reproduced by
  [`106-real-box-certificates-review-5-check.py`](106-real-box-certificates-review-5-check.py)
  (same directory; run from the repository root; writes nothing).

## Verdict

**Fail.** Blocking B1–B4; editorial E1–E5.

## What I checked and what holds

- **ask.py.** A1, A2 and A3 parse under ask.py as it stands; A4 parses and writes the exit record
  the draft carries ("the derivation decides"). `next` reports the draft stopped at A4's exit. The
  draft is what the tool builds from these artefacts (check item 1).
- **Quotes.** All 18 quoted rows are verbatim in their sources (check item 2).
- **Disposal.** ask.py lists 27 units for the two rows; 7 are cited and 20 marked "does not bear",
  as the note says (item 3). Two dispositions are wrong (B1, E3).
- **O3.** The stored instances as Θ is now an excluded value, sourced to note 15 §7.18 (rule 14's
  sentence and rule 12's conditioned restriction). That matches reviews 3 B1 and 4 B1.
- **O12 over the five listed options.** Read per family on the declared box, with s₂(f) read as
  "some written proof of f's obligations passes", O12 is at least O0, O1, O1′ and O2 at every point
  and family: a full proof that passes also proves what the replay leaves, and O1′ decides at least
  what O1 decides on the same cells. It is strictly better than O0 wherever any certificate
  succeeds, than O1′ at a point with ¬s₁(f) ∧ s₂(f), and than O2 at s₁(f) ∧ ¬s₂(f), none of which
  A4 excludes. So among the options listed, the dominance holds under brief 5 with strictness. It
  does not hold over the option set the landing places admit (B1).
- **Cost rows.** No input row prices the build's compute or review effort as an objective, and the
  decision "Long stages keep finished units" makes a stage longer than a job limit finishable, so
  "certified if run to that width" for O1 is a fair value. I found no cost row missing.
- **families.json** is unchanged by the commit, and §8.5 rule 4 keeps the boxes.

## Blocking

**B1. A value of the landing place is missing: a restricted cell certificate (passing cells kept,
Θ′ recorded with its lost cases and mass, the law conditioned). With it, "separated" is not shown.**

- The landing places take it. `procedure/README.md` "What every subject must store" (a unit of
  the row "Turn sampled problems into game tasks") defines the support: "a restricted scope adds
  `restricted`, `lost`, `lost_mass`, `lost_thetas`". `check.py` reads a restricted cell support at
  lines 478, 639 and 692. Grade 4 records 4 restricted supports (item 5). The draft disposes the
  README unit as "does not bear" ("lists the stored artefacts"), but that unit is where the
  support's value set is stated, so it bears.
- The sources allow it with a positive-mass Θ′. Row `rule12` renders rule 12 whole: "If Θ is
  restricted to the cases a template supports, Θ′ is a different declared scope: record the lost
  cases and mass, condition the law". Resolution 38 §6, the paragraph rows `restriction` quotes:
  "In the cell procedure keep the passing cells, refining cells across a threshold if needed", and
  it forbids this only "If Θ is mandatory". Row `conditioning` refuses a zero-mass Θ′, which is why
  O3 fell; a Θ′ made of passing cells has positive mass. And row `book1_box`'s own paragraph says
  Book I's boxes are themselves a step-4 restriction of the wording: "step 4 records every one of
  them as `restricted`".
- A4 does not exclude it. Its "no option may change that box" rests on rows `scope_first` and
  `stored_domain`. A restricted support does not change `families.json`. It is recorded in the
  support, as rule 12's "a different declared scope", so those rows do not reach it. No row says
  whether Book I's boxes are mandatory in resolution 38's sense.
- Under brief 5 the comparison then depends on what "the whole declared parameter set" is. If it is
  the box in `families.json`, O12 with restriction ties O12 at every family and is weakly
  dominated, so the verdict stands. If it includes a Θ′ that rule 12 calls "a different declared
  scope", O12 with restriction is strictly better at every family where O12 leaves the support
  outstanding but passing cells have positive mass, and O12 does not dominate it. Rule 12's words
  support the second reading, and A4's derivation supports the first. That is two readings of the
  term on which the verdict turns. Under note 105 R3 that is A2's exit. Otherwise the sources'
  words have to settle it, with the mandatory question answered from a source. "Separated" was
  reached by leaving the value out.
- **For a pass:** add the value, or exclude it with a source that makes Book I's boxes mandatory.
  Correct the README disposal. Then let A4 derive the term from the rows' words, or take A2's exit.

**B2. Row `grade4_precedent` misstates what its code does (R2), and the precedent is O12's own
form.**

- The row says grade 4's sampled families "are certified over their whole declared integer ranges
  by enumeration (certify.py)". `translation.json` has 10 supports certified by `cells`, each with
  a written proof (`content/grade4/proofs/<family>.md`, for example `add_multi`), and 4 enumerated
  supports that are `restricted` with lost mass (item 5).
- The cell supports come from `tools/prove.py`, whose header says it is "certified by a written
  proof … over finitely many cells". It "does the proof's mechanical part": it checks finite
  tables through the productions and replays cell representatives, and "A failed replay refutes
  the proof". That is the shape O12 proposes (compute what can be computed, a written proof for the
  rest), already built and reviewed in this project. The derivation should cite it and say what
  O12 changes, rather than presenting O12 as new.
- The restricted supports are also a precedent for B1's missing value.
- **For a pass:** source the row to `prove.py` and `certify.py` as they run (cells with proofs,
  restricted supports, enumeration), and carry the precedent into A4.

**B3. Rule 1 says the written proof is "read by two reviewers". No source gives that, and the
governing texts give one.**

- The decision 2026-11-30 "Two independent reviewers read each review round of a theory note"
  covers theory notes and says "Content reviews keep one reviewer until content's detection is
  narrowed" (item 6). A family's cell proof is content: it lies beside the content, as grade 4's
  `proofs/*.md` do. Note 56 §3(c), which CLAUDE.md rule 12 cites for what stays a check, says
  "whether a cell's proof is valid … stay with an independent reviewer".
- s₂(f) is defined as passing "its two reviewers", and the note prices O2's escape at 0.24–0.64
  "with two readers". Row `detection` quotes the decision's theory measurement only. Review 4 E3
  asked which applies, and round 3 chose two without a source.
- This does not change the comparison, since O2 and O12 share the reviewer count. But it is a rule
  the note would adopt. It sets a review count against a live decision and has no decision entry
  of its own (CLAUDE.md rule 14; workflow-correction.md).
- **For a pass:** use the governing count (one, by the decision and note 56 §3(c)) with content's
  detection as unmeasured, or take the change as a pending input.

**B4. A1's landing places and rows leave out where rule 2 lands.**

- §8.5 rule 2 changes the productions ("record how each point is made"), `check.py` ("tests
  coverage of real-axis cells") and the record's rule 8 and rule 11 inputs. It calls these kernel
  changes. A1's "lands" names only note 15 §7.18, `record.py` and `TRANSLATE.md`.
- Its rows name only "Turn sampled problems into game tasks" and "Sample the domain". The row
  "Change the workflow (a stage, tool, constructor, check, gate …)" governs a change to `check.py`
  and to a subject's productions. So R1 never asked for the disposal of its units
  (`docs/workflow-correction.md`, `procedure/owners.json`, note 66, note 56 §3 and §6).
- Note 56 §3 bears directly on the decision. It names cell proofs as judgment that stays a check
  with a reviewer, and the replays that can refute a proof as what is constructed around it (B2,
  B3). It is neither a row nor a disposed unit (brief 2).
- **For a pass:** name the landing files and the workflow row in A1, and dispose its units.

## Editorial

- **E1. Interval-only with a proof.** "Interval cells where they decide, written proof elsewhere"
  is a value the landing place can take. It is neither set nor excluded (R5). It is weakly
  dominated by O12 through O1′ ≥ O1, so adding it does not change the verdict.
- **E2. s₂ and O12's value.** O12's value depends on whether the proof of the replay's remainder
  passes, which is neither s₁ nor s₂. "O12 certifies f where s₁(f) or s₂(f) holds" needs the
  argument above: s₂ read as existential, and a passing full proof covers the remainder. State
  both.
- **E3. Disposal of the decision "Skills come only from procedure P; problems are hands-on
  tasks".** The reason "says nothing on how a family's parameter set is certified" misses its
  sentence "Source exercises only estimate the target distribution (note 15 §7.2)". That sentence
  bears, on O3's exclusion. Cite it with row `domain_D` instead.
- **E4. Note 103 R2 and R3.**
  - R3: round 3's single commit carries side fixes (§5's banner per review 3 E1, the index row)
    with the defect fixes. R3 asks for two commits.
  - R2: rounds 2 and 3 both rederived whole (method b) rather than alternating, and neither
    commit names its method, as note 110's round 4 commit does.
- **E5. What runs.** Row `book1_box`'s paragraph says step 4 records every Book I box as
  `restricted`. `record.py` writes no `restricted` field: translation.json has 0 (item 4). So the
  wording-to-box restriction's lost cases are not recorded as rule 12 asks. That is not the
  note's defect, but the A3 start state should say so, and the first build step should name it.

## Reviews 3 and 4, every finding

| Finding | Status at round 3 |
|---|---|
| R3 B1, R4 B1 (O3 a new target law) | Resolved: O3 is an excluded value, sourced to §7.18 |
| R3 B2, R4 B2 (O3 not dominant; unsourced aggregate) | Resolved: O3 gone; brief 5 is taken per family. New gap in B1 |
| R3 B3, R4 B3 (not built by current ask.py; no exit record) | Resolved: parses and reproduces under ask.py at `b25ca42e`, exit recorded |
| R3 B4, R4 B5 (memoriz hit; §7.2, note 39 S3/S4, target weights) | Resolved: rows `target`, `book1_weights`, `domain_D`, `scope_first`, `stored_domain` |
| R4 B4 (rule12 and restriction cut short) | Resolved: rule 12 and §6's paragraph render whole. Their text is what B1 reads |
| R3 E1 (§5 banner) | Resolved |
| R3 E2 (covers vs G10/G16), E3 (served row) | Moot with O3 gone |
| R3 E4 / round 1 F2–F5 | F2: row `correspondence`. F3: row `code` (the proof must cover the tolerances). F4: cells from cuts carry representatives. F5: rule 2's third bullet. Addressed in the rule's intent |
| R4 E1 (families.json typed from the bank) | Moot: rule 4 keeps the boxes |
| R4 E2 (A3 source) | Resolved: families.json and record.py |
| R4 E3 (one or two reviewers) | Not resolved: B3 |
| R4 E4 (no live question) | Resolved: the status line names §8.1's A1 |
