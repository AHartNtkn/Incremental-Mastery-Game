# Theory review 9 of note 106: certifying real parameter boxes (round 5, reader A)

- **Reviewer:** thread "Review note 106 round 5 (reviewer A)", reader A of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 9 as assigned; reader B works in parallel.
- **Not read:** reader B's review of round 5. None was on main when I started.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `c6185626`
  (round 5, method (b) from A1; §9, with §8 bannered) and its draft
  [`docs/ask-drafts/real-box-certificates-5.json`](../../ask-drafts/real-box-certificates-5.json)
  with its A2 exit record.
- **Checked against:**
  - `docs/research-asks.md` A1, A2 (its exit and the recorded search), A4's R3 sentence and the
    A5 amendment; CLAUDE.md "How to settle an open question" and rules 2, 4, 5, 12 and 14;
    `procedure/ask.py` on main;
  - notes 103 (R2, R3), 107, 96; note 105 (R3, R7, R8, brief 5); note 111 as it stands ("What
    runs", case 4); note 109 §2 item 5; note 56 §3(c);
  - note 15 §7.18 rules 11 and 12; resolution of problem 38 §6 ("Restriction of Θ" and the
    paragraph after it) and "What the builder records"; note 39's Result;
  - decisions 2026-11-26 "Grade 4 certificates: what the checks implement", 2026-11-26 "Book I's
    step builder and menu search after trace review 4", 2026-11-26 "Reproduce the first-cap
    probability bounds from the C2 updates", 2026-11-29 on real ranges, 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - grade 4's `certify.py`, `prove.py`, `translation.json`; Book I's `productions.py`,
    `tools/trace.py`, `tools/record.py`, `DOMAIN.md`; `procedure/check.py`;
  - reviews 7 (`7dbed835`) and 8 (`3eb6e97b`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-9-check.py`](106-real-box-certificates-review-9-check.py)
  (run from the repository root; writes nothing) re-runs A1 and A2 through ask.py on main with
  save and stage replaced in memory, and reproduces every figure below. I also ran
  `ask.py next real-box-certificates-5`, which reports the A2 exit.

## Verdict

**Fail.** Blocking B1–B3; editorial E1–E7.

## What holds

- **ask.py.** A1 parses on main. A2 takes its exit on exactly `proof_reach`, `release_scope` and
  `float_bound`, and the steps and exit it writes equal the committed ones (check item 1). `next`
  reports the exit. The draft is saved with its A2 artefact (note 105 R7).
- **Rows and units.** All 24 sourced quoted rows lie in their sources (item 2). The three A1 rows
  link 38 units: 11 cited, 27 "does not bear" (item 3).
- **The exit is the right exit for `proof_reach`.** CLAUDE.md rule 12's "judgment and proof that
  no function can decide" and grade 4's adopted practice (`certify.py` hands a support "too large
  to enumerate" to a written proof; 10 supports by cells, item 9) read the term two ways, and
  option O13's own text ("written proof only for what no function decides") turns on it. Two
  readings are A2's exit (research-asks A4, note 105 R3), and "How to settle" step 2 is the route
  for a conflict between texts. Settling it first is right, since the other two rows and O13 are
  stated in its terms.
- **The exit is the right exit for the box-or-Θ′ half of `release_scope`** (but see B1 for the
  other half and for the route).
- **Status quo running is lawful.** O0 is A1's status quo, which "runs now and keeps running if
  nothing is learned" (research-asks A1); note 111 "What runs" keeps S running until a landing,
  and no other decision's landing removes O0, so note 109 §2 item 5 does not bind. O0 fails no
  constraint row: rule 12's own clause makes an uncertified family an outstanding obligation that
  check.py reports by name, and nothing changes in a kernel file. (E1 on what the note must say
  about O0.)
- **Notes 103 and 107.** Round 4 patched, round 5 rederives from A1 and names its method (R2).
- **Findings carried.** Review 7 B1 is now a value of component 2 (option O13X). Review 8 B1 is
  `proof_reach`, review 8 B2 and review 7 B2 are `release_scope`, review 8 B4 and review 7 E1 are
  `float_bound`. Review 8 E7 (title) is done.

## Blocking

**B1. `release_scope` is half sourced, and §9.3's route for the rest cannot run: the measurement
it waits on needs a certificate this same decision has to land first.**

- *The ranking half has a source.* Row `release_scope` asks "how that release ranks against
  seeking another realization" and says "rule 12 and resolution 38 §6 allow both and rank
  neither". But rule 11, in the same §7.18 unit that row `rule12` cites, puts "parameter coverage
  (rule 12)" under "Feasibility first" for the joint selection (item 4). Over a declared Θ a
  realization whose template fails a cell is infeasible and one that covers Θ is feasible, so the
  selection takes another realization before any release arises. §6 gives the same order:
  "Record it and seek another realization. A release on Θ′ is a different declared scope." §9
  does not cite rule 11, and review 8 E4 already pointed at it ("the selection's work (rule 11),
  run before failing cells are restricted").
- *The other half is a conflict between texts, not a fact awaiting measurement.* Whether a
  translation-time release on Θ′ is lawful at all, against keeping the family outstanding, turns
  on rule 12's "Θ′ is a different declared scope", grade 4's 4 restricted supports and Book I
  DOMAIN.md's step-4 `restricted`, against note 39's "A scope is a decision about which target to
  serve, made before P runs" (row `scope_first`) and "What the builder records"' "cannot authorize
  a different target distribution" (row `no_new_law`). That is "How to settle" step 2, as for
  `proof_reach`. A count of failing cells would say only whether the question binds a family, not
  how it is answered. It is not a measured input of note 111 case 4, because no value of it
  narrows the readings.
- *The trigger cannot fire.* §9.3 says `release_scope` "is taken up when a certificate first finds
  a failing cell", and "Until then … O0 runs". O0's certificate form is "none (outstanding)", so
  no certificate is made while it runs. A certificate needs a landed form, which needs this
  decision, whose A1 still holds component 2. A2 then refuses while `release_scope` is open. So
  the order of §9.3 ends with no step that produces the measurement. The status line's "Each input
  is settled first" disagrees with §9.3's deferral too.
- *"A failing cell" is still undefined.* The §8 banner lists "a failing cell not told apart from an
  undecided one" among the findings carried into §9 (review 7 B3, review 8 B3). §9 never defines
  it (item 5), and §9.3's trigger depends on it: under rule 12 an undecided cell keeps the family
  outstanding, and only a refuted cell is outside Θ′.
- *For a pass:* write the ranking half from rule 11 and §6 (another realization first, by the
  selection), and keep open only the release-or-outstanding reading, with its sources. Then
  either settle that reading by step 2 now, alongside `proof_reach`, or take component 2 out of A1
  (rule 12 already sends an uncertified family to outstanding). If it is taken out, open it as its
  own pending decision once a certificate refutes a cell, so that component 1 can land without it.
  Define a failing cell as one where an obligation is refuted, with undecided cells staying
  outstanding.

**B2. A1 excludes three values of component 1 by the reading of rule 12 that row `proof_reach`
says is open.**

- A1 excludes "interval cells, written proof for the rest", "written proof, one cell" and
  "symbolic and interval cells, written proof for the rest", each sourced to CLAUDE.md (item 6).
  §8.1's reason, which §9.1 adopts ("excluded as in §8.1"), is rule 12's "a written proof only for
  what no function can decide": the first reading.
- Row `proof_reach` states the second reading as "those no function the build runs decides".
  Under it, an interval-only build runs no exact algebra, so a written proof "for the rest" is not
  excluded by rule 12. Whether it is depends on whether "the build runs" means the functions an
  option runs or those any feasible build could run, which the row does not say. Review 8 found
  the exclusions stand under both readings only by reading "the build" as any feasible build.
- So A1 is built on the open input, and the draft's resume rule ("set again the first step that
  changes") would point at A2 if `proof_reach` lands on the second reading.
- *For a pass:* say in §9 that the three exclusions wait on `proof_reach` (or show them under both
  readings, with "the build runs" defined), and that settling it re-derives A1 from component 1.

**B3. A2's recorded search leaves out two landing files, and a search there finds decisions that
bear on `float_bound`, which the note says has no source.**

- research-asks A2: "List the components where the decision lands (A1's files and rules). Search
  `decisions.md` … for each component." A1 lands in six files. The search lists five components,
  and `productions.py` and `TRANSLATE.md` are not among them (item 7). The terms include nothing on
  tolerance or rounding, though `float_bound` lands in `productions.py`.
- Decision 2026-11-26 "Book I's step builder and menu search after trace review 4" has "*The
  numeric guard allows exactly the rounding error* (`tools/trace.py`, `numeric`). Its tolerance is
  the bound on the error that rounding the stored points puts into each term of a fact, so a true
  fact never fails". That is Book I's own rule for carrying an exact relation to a float tolerance
  test, a computed rounding-error bound, though for the trace guard and not the productions.
  Decision 2026-11-26 "Reproduce the first-cap probability bounds from the C2 updates" certifies
  numerical bounds by "Outward rounding on both calculations". Neither is a row or disposed.
- I do not find that either settles `float_bound`: neither governs the productions' tests over a
  cell. But row `float_bound`'s "No source gives it" was reached without the search A2 requires,
  and the exit's claim must say why the hits do not decide it.
- *For a pass:* add the two landing files to the search, with terms for tolerance and rounding.
  Enter each hit as a row, and say in `float_bound`'s row why those hits leave it open, if they do.

## Editorial

- **E1. Say what O0 is, as note 111 asks.** "What runs" says the note that stops the construction
  names S "as dominated or naming the constraint row it fails" when S is out. §9.3 says only that
  O0 runs (item 8). A4 is not reached, and whether O1 or O13 dominates O0 at the operating point
  turns on `proof_reach` (the cost of about 3.6e13 cells), so say that O0's standing is not
  derived while A2 is open, and that it fails no constraint row.
- **E2. Where `proof_reach`'s conflict lives.** Step 2 records the resolution "where the conflict
  lives". Beyond CLAUDE.md rule 12 and the grade 4 decision, it also lives in §7.18 rule 12's and
  §6's "Enumerate a finite Θ" / "For finite Θ enumerate it", since grade 4 certifies finite but
  large supports by cells. Changing CLAUDE.md rule 12 or a governing rule's text is also a rule
  change under CLAUDE.md rule 14 (workflow-correction.md) with a `decide.py` entry. Name both.
- **E3. A program index.** This note now waits on three pending decisions before its own. The
  2026-11-30 decision runs "a question that spans many decisions … as a program with an index
  note". Say that §9.3 serves as that index, or open one.
- **E4. "Built as its own ask".** A construction from A1 for `float_bound` may stop at its own A4
  as Claude's research note, not an ask. Row `interval_cost` already relies on an interval
  replay of the productions as they are, and outward-rounded interval evaluation of the code's
  own expressions encloses their float values. So `float_bound` bears only on exact algebra
  (s₃). Say so in the row, and call the route a construction rather than an ask.
- **E5. Carried from review 8 E1.** The disposal of `content/grade4/DOMAIN.md#what-the-bank-will-store-s4-s5`
  still gives "grade 4's integer ranges; enumerable, so not this decision's case". 10 grade 4
  supports were not enumerated (item 9), and that precedent is now one side of `proof_reach`.
- **E6. Carried from review 8 E2.** Row `grade4_precedent` is still sourced to `prove.py`; its
  counts (172, 4, 10) are `translation.json`'s, which `record.py` writes from `certify.py` and
  `prove.py`.
- **E7. Note 103 R3 classing.** The commit says "no side fixes this round", but it carries the
  retitle for review 8 E7, a label item. Class it as a side fix in its own commit next round, or
  say why it belongs with the defect fixes.

## Reviews 7 and 8, every finding

| Finding | Status at round 5 |
|---|---|
| R7 B1 (another realization missing) | Added as a value (O13X). Its rank against a release has a source in rule 11 that §9 misses: B1 |
| R7 B2, R8 B3 (release's costs; rule 4's recompute) | Carried into `release_scope`, which is pending. The recompute is named there |
| R7 B3, R8 B3 (failing vs undecided cell) | Not resolved: no definition in §9, and §9.3's trigger needs one (B1) |
| R7 E1, R8 B4 (degrees; exact algebra against float tests) | Carried into `float_bound`, pending. Search gap: B3. Route: E4 |
| R7 E2 (refinement of passing cells) | Moot until a release rule exists; belongs to `release_scope` |
| R7 E3, R8 E3 (wording of O13's value, "decides and passes") | Moot: no A4 this round |
| R7 E4 (hits that bear) | Moot for A4; the search itself is B3 |
| R7 E5 (rule 3's wording-to-box change) | Moot: no rule this round |
| R7 E6, R8 E5 (side commit classing) | One commit this round; the retitle is E7 |
| R8 B1 (two readings of "no function can decide") | Carried into `proof_reach`, pending, routed by step 2. A1's exclusions still assume one reading: B2 |
| R8 B2 (O13R separated under one reading only) | Carried into `release_scope` |
| R8 E1 (grade 4 S4/S5 disposal reason) | Not resolved: E5 |
| R8 E2 (`grade4_precedent` source) | Not resolved: E6 |
| R8 E4 (another realization as the selection's work, rule 11) | Value added, but rule 11's order not read: B1 |
| R8 E6 (`scope_first` and the release) | Now part of `release_scope`'s reading conflict: B1 |
| R8 E7 (title) | Resolved |
