# Theory review 10 of note 106: certifying real parameter boxes (round 5, reader B)

- **Reviewer:** thread "Review note 106 round 5 (reviewer B)", reader B of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 10 as assigned; reader A works in parallel.
- **Not read:** reader A's review of round 5. None was on main when I started.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `c6185626`
  (round 5, method (b) from A1, §9) and its draft
  [`docs/ask-drafts/real-box-certificates-5.json`](../../ask-drafts/real-box-certificates-5.json)
  with its A2 exit record.
- **Checked against:**
  - `docs/research-asks.md` A1, A2 (and its exit), A4 (R3's paragraph and the 2026-11-30 banner);
    `procedure/ask.py` on main; note 105 R3, R5, R7, R8 and brief 5; note 111 as it stands ("What
    runs", case 4); note 109 §2 items 4–5 and §3; notes 103 (R1–R3), 107 (R1), 96;
  - CLAUDE.md rules 2, 4, 5, 12 (whole, as row `computed` renders it) and 14, the line "The decision
    text is the authority; this is a pointer to it", and "How to settle an open question";
  - decision 2026-11-26 "The workflow is correct by construction" (rule 12's authority); decision
    2026-11-26 "Grade 4 certificates: what the checks implement"; note 56 §3; resolution of problem
    38 §6 ("Restriction of Θ" and the paragraph after it); note 15 §7.18 rule 12; note 39's result;
  - grade 4's `certify.py`, `prove.py`; Book I's `DOMAIN.md` (S4), `record.py`, `sweep.json`;
    `procedure/check.py`;
  - reviews 7 (`7dbed835`) and 8 (`3eb6e97b`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-10-check.py`](106-real-box-certificates-review-10-check.py)
  (run from the repository root; writes nothing) re-runs A1 and A2 through ask.py on main with save
  and stage replaced in memory, diffs the draft against round 4's, and reproduces every figure below.
  I also ran `ask.py next real-box-certificates-5` (it reports the A2 exit, exit status 0).

## Verdict

**Fail.** Blocking B1–B2; editorial E1–E6.

## What holds

- **ask.py.** A1 parses; A2 takes its exit on `proof_reach`, `release_scope` and `float_bound`. The
  steps and the exit it writes equal the committed ones (date aside). `next` reports the exit.
- **Against round 4.** A1 differs only in `decided`, component 2's third value and the option O13X;
  A2 adds exactly the three pending rows and changes no other row, disposal or search. All 24 quoted
  rows still lie in their sources.
- **Method and commits.** Round 4 patched, so round 5 rederives (note 103 R2), and says so. One
  commit, all defect fixes (note 103 R3).
- **"Seek another realization"** (review 7 B1, review 8 E4) is now a value of component 2, set by
  O13X.
- **The order's logic.** Settling the conflict in adopted texts before the inputs stated in its
  terms is sound; research-asks fixes no order among pending inputs, and "settle it first" is met by
  any order that settles all three before A3.
- **The status quo running is lawful.** Note 111 "What runs": S runs until a commit changes the
  landing places, and the note that stops the construction says so; §9.3 does. No other decision
  removes O0, so note 109 §2 item 5 has nothing to bind, and note 109's case-6 question does not
  arise at A2. (E2 on what "What runs" also asks the note to say.)
- **"None failed."** `sweep.json`: 17,000 draws and 113,394 grid draws kept, 0 failures.
- **Title.** Retitled (review 8 E7); §8 is bannered with a pointer to §9.

## Blocking

**B1. `proof_reach` is stated from one clause, and its second reading is not grade 4's. A1 keeps
three exclusions on the reading A2 calls open, and §9.1 does not say so (research-asks A4, R3's
paragraph; A1 "excluded with a source").**

- The row says CLAUDE.md rule 12 "reads as the first" (in principle). Rule 12 as row `computed`
  renders it also says "only chosen inputs (sampled items, taught methods, reasons, sourced
  conventions, proofs) are written". CLAUDE.md says its rules are pointers and "the decision text is
  the authority": the decision "The workflow is correct by construction" says "(c) judgment or proof
  no function decides". Note 56 §3, which the row cites, says each kept check survives "because
  construction is impossible for its property, not because it is easier", and its (c) concerns
  "whether a cell's proof is valid", the check on a proof rather than which obligations a proof may
  take. None of these is quoted. Research-asks A4 asks the derivation to "quote what each
  constraint row that uses the term says it is, and derive from that text first", before two
  readings send the term to A2's exit. Read whole, the texts may give one reading; the row has not
  shown they give two.
- The second reading, "those no function the build runs decides", is not grade 4's. The build's
  functions are what component 1 chooses. Under that reading, an option whose build runs no exact
  algebra lets a proof take what exact algebra decides, so every "written proof for the rest" value
  admits itself. Grade 4's reading is a feasibility bound with a stated constant: `certify.py`,
  "Families whose support is too large to enumerate are certified by the symbolic proofs", with
  `LIMIT = 2_000_000` "choice paths enumerated per family before it is handed to a symbolic proof".
  A well-posed second reading needs such a bound on what a function may be asked to run. No row
  gives one for Book I (`interval_cost` gives a cost, not a bound).
- A1 still excludes "interval cells, written proof for the rest", "written proof, one cell" and
  "symbolic and interval cells, written proof for the rest", each sourced to CLAUDE.md, on the first
  reading. §9.1 says "Four values are excluded as in §8.1". Under grade 4's reading at least the
  first and third are not excluded. So the stored A1 rests on the input A2 says is open. When
  `proof_reach` is settled, the construction resumes at A1 (ask.py: "Resume it by setting again the
  first step that changes"), not at A2.
- *For a pass:* quote the authoritative texts on both sides (rule 12's chosen-inputs list, the
  decision's (c), note 56 §3's "impossible … not because it is easier" and its (c), certify.py's
  words and `LIMIT`). Either derive one reading, so that `proof_reach` is not an exit, or state the
  two as well-defined readings, the second as a feasibility bound. Mark the three exclusions as
  resting on it, and name A1 as where the construction resumes.

**B2. `release_scope` misstates what is open, and §9.3's route for it cannot run (research-asks A2
exit, A4 R3; note 111 case 4).**

- The row says rule 12 and resolution 38 §6 "allow both and rank neither". Row `restriction`'s
  paragraph, rendered whole, says "If Θ is mandatory, any omitted parameter is a coverage failure.
  Record it and seek another realization. A release on Θ′ is a different declared scope." Rule 12
  says the same: "Θ′ is a different declared scope". So the texts give one reading of the first
  half: a release certifies another scope and does not meet "Certify the whole declared parameter
  set". They also rank conditionally: where Θ is mandatory, a failure is a coverage failure and
  another realization is sought. Row `scope_first` ("A scope is a decision about which target to
  serve, made before P runs") bears on whether a step-4 release may set a scope at all. What no row
  settles is narrower. It is whether Book I's declared boxes are mandatory in §6's sense. Book I's
  `DOMAIN.md` records the wording-to-box narrowing as `restricted` and never uses "mandatory", and no
  searched text defines it. The pending input should be that term, quoted from its rows.
- §9.3 takes `release_scope` up "when a certificate first finds a failing cell". No certificate
  exists until a rule lands. When the construction restarts after `proof_reach` and `float_bound`,
  it stops at A2 again on `release_scope`, whose row still has no source. So the route waits on
  itself. What can be measured before landing is whether any cell of the 29 families fails. That
  measurement is component 1's certifier, once settled, run as a measurement and not stored as a
  certificate (note 111 case 4: measure, then restart on the narrowed range; CLAUDE.md rule 2).
  If none fails, component 2's values tie on the domain and the term does not matter. The other
  route is to split component 2 into its own decision, with its A1, reconciling review 5 B1, which
  added it.
- *For a pass:* restate the row as the open term ("mandatory" for Book I's boxes), with the texts
  that give the rest one reading quoted. Name an executable route: the measurement that precedes
  the restart, with "failing" meaning refuted and not undecided (review 7 B3, review 8 B3), or the
  split.

## Editorial

- **E1. `float_bound` is not a model row.** The model, "the one the code where the decision lands
  runs", is row `code`, sourced to `productions.py`. What is open is a method by which a certificate
  decides the code's float tests. That is a choice landing in `productions.py`, which is in this
  decision's `lands`, so it is in effect a component, or a decision of its own as §9.3 makes it. Say
  which. If it is its own ask, its A1 lands in the same files, and this decision's restart takes its
  landed result as a sourced row. "No source gives it" should come after the literature is read
  ("How to settle" step 3; CLAUDE.md rule 2, derive what can be derived). Forward error bounds on
  float evaluation and robust geometric predicates are the obvious places, and its A4 may decide it
  without an ask.
- **E2. What runs.** Note 111 "What runs" asks the note that stops the construction to name S as
  dominated, or name the row it fails, when S is out. Round 5 does not reach A4, so O0's standing is
  not derived. Say so: O0 is weakly below O1 on every reading, and strictness turns on `float_bound`.
- **E3. O13X's value.** "The failing cells sought under another template or layout" reads as a
  template per cell. §6 says "Evaluate each common assignment separately and then test the retained
  family jointly", and rule 11's joint selection is per family. Word it as another family-wide
  assignment, re-selected by `construct.select`.
- **E4. Carried findings not acted on and not listed.** These remain: review 8 E1 (the grade 4
  S4/S5 unit's reason, "enumerable, so not this decision's case", contradicts row
  `grade4_precedent`'s 10 families certified by cells); review 8 E2 (`grade4_precedent` is still
  sourced to `prove.py`); and review 7 E4 (decision 2026-11-30 "Grade 4's rank stage …" is neither a
  row nor reported). The commit's "no side fixes this round" is fine under note 103 R1. But §8's
  banner and §9 should list them as open.
- **E5. Where `proof_reach` is settled.** §9.3 names step 2 and "where the conflict lives". Say what
  records it: an entry by `decide.py add` that amends CLAUDE.md rule 12 or the grade 4 decision,
  with this note pointing to it.
- **E6. Many decisions.** Three pending decisions, each with its own route and order, are what
  CLAUDE.md rule 2 runs "as a program with an index note (as note 92 does)". §9.3 serves as the
  index. Say so, or open one, so that each route has a place to report back.

## Reviews 7 and 8, every finding

| Finding | Status at round 5 |
|---|---|
| R7 B1, R8 E4 (another realization) | Resolved as value O13X; wording E3 |
| R7 B2, R8 B3 (rule 4's recompute; release losses) | Carried into `release_scope`; that row misstates what is open (B2) |
| R7 B3, R8 B3 (failing vs undecided cell) | Not resolved; carried. §9.3's trigger still says "failing cell" undefined (B2) |
| R8 B1 (reading of "no function can decide") | Carried into `proof_reach`; the conflict is not shown from the texts read whole, and its second reading is ill-posed (B1) |
| R8 B2 (box vs Θ′ reading) | Carried into `release_scope` (B2) |
| R8 B4, R7 E1 (float tests; degrees) | Carried into `float_bound`; its kind and route E1 |
| R7 E2 (refinement) | Moot: no rule this round |
| R7 E3 (proof parts) | Moot: no A4 this round |
| R7 E4 (hits that bear; rank-stage decision) | Open (E4) |
| R7 E5 (rule 3's scope) | Moot: no rule |
| R7 E6, R8 E5 (note 103 R3 classing) | Resolved: one commit, all defect fixes |
| R8 E1 (grade 4 S4/S5 disposal reason) | Open (E4) |
| R8 E2 (`grade4_precedent` source) | Open (E4) |
| R8 E3 ("decides and passes") | Moot: no A4 |
| R8 E6 (`scope_first` answer) | Moot as A4 text; the row now bears on B2 |
| R8 E7 (title) | Resolved |
