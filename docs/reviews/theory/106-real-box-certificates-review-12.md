# Theory review 12 of note 106: certifying real parameter boxes (round 6, reader B)

- **Reviewer:** thread "Review note 106 round 6 (reviewer B)", reader B of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 12 as assigned; reader A works in parallel.
- **Not read:** reader A's review of round 6. None was on main when I started.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `44370334`
  (round 6: defect commit `78e15e67`, method (a); side commit `44370334`) and its draft
  [`docs/ask-drafts/real-box-certificates-6.json`](../../ask-drafts/real-box-certificates-6.json)
  with its A2 exit record.
- **Checked against:**
  - `docs/research-asks.md` A1, A2 (the recorded search, "Enter every hit as a constraint row", and
    the exit), A4's R3 paragraph; CLAUDE.md "How to settle an open question" and rules 2, 4, 5, 11,
    12 and 14; `procedure/ask.py` and `procedure/decide.py` on main;
  - notes 103 (R2, R3), 107, 96; note 105 (R3, R7, R8, the A2 exit, brief 5); note 111 and note 109
    as they stand ("What runs"); note 56 §3 and its P19–P20; note 61 F1–F4; note 15 §7.18 rules 11
    and 12; resolution of problem 38 §6;
  - decisions 2026-11-26 "The workflow is correct by construction", "Grade 4 certificates: what the
    checks implement", "Book I's step builder and menu search after trace review 4", "Book I's step
    builder after trace review 6", "Book I: trace review 11 applied", "Book I: trace review 14's box
    findings applied as input to translate's certification", "Reproduce the first-cap probability
    bounds from the C2 updates"; 2026-11-30 "Book I record stage: tools/record.py writes
    translation.json, with supports outstanding until cell proofs exist";
  - grade 4's `certify.py` (LIMIT), `prove.py`, `record.py`, `TRANSLATE.md` ("By proof"); Book I's
    `productions.py`, `TRANSLATE.md`, `DOMAIN.md`; `procedure/check.py`, `procedure/construct.py`;
  - reviews 9 (`2e817c7f`) and 10 (`ebb1d67f`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-12-check.py`](106-real-box-certificates-review-12-check.py)
  (run from the repository root; writes nothing) re-runs A1 and A2 through ask.py on main with save
  and stage replaced in memory, diffs the draft against round 5's, and reproduces every figure
  below. I also ran `ask.py next real-box-certificates-6`, which reports the A2 exit (status 0).

## Verdict

**Fail.** Blocking B1; editorial E1–E6.

## What holds

- **ask.py.** A1 parses. A2 takes its exit on exactly `proof_reach` and `float_bound`; the steps and
  the exit it writes equal the committed ones (date aside). `next` reports the exit. All 28 sourced
  quoted rows lie in their sources (check item 2).
- **The split of failing cells is lawful and has a home and a route.** Component 2 is gone from A1
  (options O0, O1, O1′, O13 remain), and `release_scope` with it. Rule 12's own clause ("an
  incomplete search reports the uncovered cell or unproved implication as an outstanding
  obligation") sends a family with an undecided or refuted cell to outstanding, so component 1 can
  land without component 2. "Failing" is defined as refuted, undecided cells staying outstanding
  (review 7 B3, review 8 B3, review 9 B1). The ranking half is written from rule 11 ("Feasibility
  first … parameter coverage (rule 12)") and §6 ("seek another realization"), and the open term
  ("mandatory", which neither Book I's `DOMAIN.md` nor any searched text defines) is named. Its home
  is §9.3 item 3, and its trigger can now fire: a landed certificate form is run on the 29 families,
  and the first refuted cell opens it. (E5 on what the note should add.)
- **`proof_reach` is now a conflict between texts.** Side (P): CLAUDE.md rule 12, the decision's
  "(c) judgment or proof no function decides", and note 56 §3's "because construction is impossible
  for its property, not because it is easier": a proof reviewed by hand where a function decides
  is a check kept because it is easier. Side (F): grade 4 hands a support over LIMIT = 2,000,000
  choice paths to written proofs, and note 56 P20 and §5 item 6 carry those certificates forward.
  Rule 12's "Enumerate a finite Θ" sits on side (P) too. (F) is now a well-posed feasibility bound,
  not review 10's circular "functions the build runs". The texts are quoted whole (E1 on two that
  are missing).
- **Resume at A1.** §9.1 marks the three CLAUDE.md exclusions as resting on `proof_reach`, and §9.3
  item 4 resumes at A1 (ask.py: "Resume it by setting again the first step that changes").
- **`float_bound`'s class and the s₃ limit.** It is a constraint on what a certificate shows, not
  the model (row `code` is the model). Outward-rounded intervals enclose the code's float values, so
  only exact algebra (value s₃) meets it. Its route is a construction of its own from A1, which may
  stop at A4 without an ask. That fits CLAUDE.md rule 2 and review 9 E4. Rows `numeric_guard` and
  `outward` are quoted, and what the note says each does not settle is accurate. (B1 on the hits
  it missed.)
- **O0 and what runs.** Note 111 "What runs": O0 runs until a landing, and the note says so. It
  fails no constraint row, and its standing is said to be underived while A2 is open. Note 109 §2
  item 5 has nothing to bind.
- **Program index and record.** §9.3 is named as the index (CLAUDE.md rule 2, "as note 92 does"),
  in order, with `decide.py add` as the record and rule 14 named.
- **Note 103.** Round 5 rederived, so round 6 patches (R2), and says so. Defect fixes and side
  fixes are in two commits (R3), and the side commit re-sets A2 with the same exit.

## Blocking

**B1. The A2 search finds decisions that bear on `float_bound` and on the status quo, and they are
not entered. With them, `float_bound` may be derivable, so its exit is not shown (research-asks A2:
"Enter every hit as a constraint row"; review 9 B3).**

- The draft's search now lists `productions.py` and Book I's `TRANSLATE.md` as components, with the
  terms "tolerance", "rounding", "EPS", "float" and "outward". Over `decisions.md` those terms and
  components hit four entries that are neither rows nor named (check item 4):
  - 2026-11-26 "Book I: trace review 11 applied" (`productions._where`): "Rule implemented: note 61
    F1 (an exact relation is checked, not read; the check's tolerance is the coordinates'
    precision)". That is an adopted statement of what a production's float test of an exact relation
    is: a check of the exact relation, to the coordinates' precision.
  - 2026-11-26 "Book I's step builder after trace review 6": "The productions, the step builder,
    the search and the replay use one tolerance and one function for 'the same place'".
  - 2026-11-30 "Book I record stage …": every Book I support "is recorded as outstanding … until its
    cell proofs over the real ranges exist (resolution of problem 38 §6)". This is the decision that
    put O0 in place, and its words assume a written-proof form, which bears on `proof_reach`.
  - 2026-11-26 "Book I: trace review 14's box findings applied …": the sweep stage is "the input to
    the translate stage's certification of the parameter ranges", and it leaves "a two-point
    reading note 83 leaves to the translate stage" to that certification.
- The first two, with note 61 F4 (cited in `productions.py`'s docstring: the box "snaps to every
  other exact relation it comes within the margin of (notes 60 E1, 61 F4)") and the input already
  stated in the note (the box leaves out every configuration within the margin of a relation no
  declaration holds), give a derivation that `float_bound`'s row does not address. Inside the box,
  each exact relation a test reads either holds exactly (a stated or snapped datum) or fails by at
  least the margin. The test's tolerance is the coordinates' precision. So where exact algebra
  decides the relation, the float test agrees unless rounding error passes EPS on the true side or
  the margin's gap on the false side. Both are a bound over a bounded box, which is a forward error
  bound and not a choice among four literatures. This may be wrong: some test may read a relation
  the margin does not cover, or the box's lengths may not bound the error. But the row says "the
  choice among them is open" without having read these texts, as round 5 said "No source gives it"
  before the search (review 9 B3).
- *For a pass:* enter each hit as a row, or dispose of it with its reason. In `float_bound`'s row,
  derive what note 61 F1/F4, the trace review 11 decision and `numeric_guard` give for exact
  algebra over a cell, and keep the row pending only for what they leave, naming that remainder.
  If they decide it, `float_bound` has a source and the exit is `proof_reach` alone.

## Editorial

- **E1. Two texts on `proof_reach` are missing.**
  - Row `obligations` (resolution 38 §6: "Each obligation must be checked in a decidable language
    or discharged by a checked mathematical proof") is the one text that speaks directly to which
    obligations a proof may discharge. It is not among the rows `proof_reach` lists ("computed,
    workflow_decision, impossible, proof_judgment") and not in §9.2's "texts, whole". Read alone it
    gives a third reading: any obligation, given a checked proof. Under that reading all three A1
    exclusions fall, the one-cell value included. Rule 12 and note 56 are later and binding, and a
    hand-reviewed proof of what a function decides is a check kept because it is easier, so the
    third reading looks narrowed to (P) or (F). Say so.
  - The (F) side is quoted only from `certify.py`, which is code. The text that adopts it is grade
    4's `TRANSLATE.md`, "By proof": "A support too large to enumerate is certified by a written proof
    over finitely many cells", with its "more than 2,000,000 choice paths". Without it §9.3's "a
    conflict between adopted texts" reads as text against code, which would be a non-conformance
    for workflow-correction, not step 2. Quote it, and add it, with resolution 38 §6's "For finite
    Θ enumerate it" (review 9 E2), to where §9.3 item 1 says the conflict lives.
- **E2. §9.1's "Under reading (F) at least the first and third would stand."** "Stand" reads as the
  exclusions standing, the opposite of what is meant (review 10 B1: "not excluded"). Say that under
  (F) at least the first and third values are admitted.
- **E3. Counts.** §9.2 says "five rows round 6 adds". Round 6 adds six: `grade4_rank` in the side
  commit (check item 2). §9's heading still reads "Round 5: rederived from A1; stopped at A2",
  while the status line and §9's first paragraph say round 6.
- **E4. Book I's bound under (F).** §9.3 item 1 says "If (F) is adopted, the entry states Book I's
  bound". A bound is a parameter. It needs its own source or derivation, not a value typed into the
  entry (CLAUDE.md rule 12; research-asks A2 names "a parameter 'to be declared'" as an exit). Name
  its route in the index, so the restart at A1 does not stop on it at A2.
- **E5. What the split leaves for component 1, and its trigger.**
  - Say why removing component 2 leaves component 1's comparison unchanged. Row `rule12`'s
    objective counts certification of the whole declared Θ, and a release on Θ′ "is a different
    declared scope", so no option's value moves with what follows a refuted cell. That is what
    reconciles review 5 B1, which added the restricted value.
  - Name which rows now serve the split decision (`keep_passing`, `support_format`, `restriction`,
    `conditioning`, `scope_first`, `no_new_law`) and whether they stay here.
  - The trigger fires only if the landed certificate records a refuted cell apart from an undecided
    one. `record.py` and `check.py` record "outstanding" today. Say that the landing must record
    the difference, or the index has nothing to watch.
- **E6. The sweep.** The Inputs' sweep figures (17,000 and 113,394 draws, 0 failures) are not a row.
  The trace review 14 decision makes the sweep the certification's input (B1). Its 1 failure at n 100
  is said to be left "to the translate stage". Say whether today's 0 includes that reading.

## Reviews 9 and 10, every finding

| Finding | Status at round 6 |
|---|---|
| R9 B1, R10 B2 (`release_scope`; failing cell undefined; trigger cannot fire) | Resolved: component 2 split out; failing defined as refuted; ranking half from rule 11 and §6; "mandatory" named; trigger fires after landing. E5 on what to add |
| R9 B2, R10 B1 third part (A1's exclusions on the open reading) | Resolved: §9.1 marks them, §9.3 resumes at A1. Wording E2 |
| R10 B1 first and second parts (texts not quoted; second reading circular) | Resolved: texts quoted; (F) a feasibility bound like LIMIT. Two texts still missing (E1) |
| R9 B3 (search omits two landing files; two decisions bear on `float_bound`) | Partly: files, terms and the two decisions added; the same search finds four more (B1) |
| R9 E1, R10 E2 (O0's standing, note 111) | Resolved |
| R9 E2 (where the conflict lives; rule 14) | Mostly: rule 12, the grade 4 decision, §7.18 rule 12 and rule 14 named; §6 and grade 4 `TRANSLATE.md` not (E1) |
| R9 E3, R10 E6 (program index) | Resolved: §9.3 |
| R9 E4, R10 E1 (`float_bound`'s kind and route) | Resolved: constraint, s₃ only, its own construction, literature named. Its derivation from adopted texts: B1 |
| R9 E5, R10 E4 (review 8 E1: grade 4 S4/S5 reason) | Resolved in the side commit |
| R9 E6, R10 E4 (review 8 E2: `grade4_precedent` source) | Resolved in the side commit |
| R10 E4 (review 7 E4: rank-stage decision) | Resolved: row `grade4_rank` |
| R9 E7 (note 103 R3 classing) | Resolved: two commits |
| R10 E3 (O13X wording) | Resolved in §9.1 |
| R10 E5 (what records `proof_reach`) | Resolved: a `decide.py add` entry. E4 on the bound |
