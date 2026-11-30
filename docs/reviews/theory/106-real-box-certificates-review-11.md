# Theory review 11 of note 106: certifying real parameter boxes (round 6, reader A)

- **Reviewer:** thread "Review note 106 round 6 (reviewer A)", reader A of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 11 as assigned; reader B works in parallel.
- **Not read:** reader B's review of round 6. None was on main when I started or when I committed.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `44370334`:
  defect commit `78e15e67` (method (a)), then side commit `44370334`; and its draft
  [`docs/ask-drafts/real-box-certificates-6.json`](../../ask-drafts/real-box-certificates-6.json)
  with its A2 exit record.
- **Checked against:**
  - `docs/research-asks.md` A1 and A2 (the recorded search, "Enter every hit as a constraint row",
    the exit); CLAUDE.md "How to settle an open question" and rules 1, 2, 4, 5, 11, 12 and 14;
    `procedure/ask.py` on main;
  - notes 103 (R2, R3), 107, 96; note 105 (R3, R7, R8, brief 5); note 111 "What runs" as it
    stands after its round 8 (`99b2931`); note 109 §2 item 5; note 56 §1, §3 and P19/P20;
  - note 15 §7.18 rules 11, 12 and 14; resolution of problem 38 §6 ("Restriction of Θ");
  - decisions 2026-11-26 "The workflow is correct by construction", "Grade 4 certificates: what
    the checks implement", "Book I's step builder and menu search after trace review 4", "Book I's
    step builder after trace review 6", "Book I: trace review 11 applied", "Reproduce the first-cap
    probability bounds from the C2 updates", "Julia certificate stages pin OpenBLAS threads and
    kernel"; 2026-11-30 "Grade 4's rank stage …";
  - grade 4's `certify.py` (LIMIT), `prove.py`, `record.py`; Book I's `productions.py`,
    `tools/trace.py`; `procedure/construct.py` (`select`); `procedure/check.py`;
  - reviews 9 (`2e817c7`) and 10 (`ebb1d67f`) in full, every finding.
- **Method:** [`106-real-box-certificates-review-11-check.py`](106-real-box-certificates-review-11-check.py)
  (run from the repository root; writes nothing) re-runs A1 and A2 through ask.py on main with save
  and stage replaced in memory, diffs the draft against round 5's, and reproduces every figure below.

## Verdict

**Fail.** Blocking B1–B3; editorial E1–E5.

## What holds

- **ask.py.** A1 parses. A2 takes its exit on exactly `proof_reach` and `float_bound`; the steps and
  exit it writes equal the committed ones (date aside). The draft is saved with its A2 artefact
  (note 105 R7). All 28 sourced quoted rows lie in their sources. The three A1 rows link 38 units:
  11 cited, 27 "does not bear" (check items 1, 3).
- **Against round 5.** A1 has one component (certificate form) and options O0, O1, O1′, O13. A2 adds
  `workflow_decision`, `impossible`, `grade4_limit`, `numeric_guard`, `outward` (defect commit) and
  `grade4_rank` (side commit), removes `release_scope`, and changes only `proof_reach`, `float_bound`
  and `grade4_precedent` (item 2).
- **Removing `release_scope` from this decision is lawful in its main part.** Component 1 no longer
  holds component 2, so it can land, certificates can then be made, and the split decision's
  trigger can fire: the circularity of reviews 9 B1 and 10 B2 is gone. "Failing" is defined as
  refuted, with undecided cells outstanding. The ranking half is now sourced to rule 11 and §6. The
  split decision has a home (§9.3 item 3) and a trigger. B2 is about the interim rule it states.
- **`proof_reach` is now an accurate conflict between texts.** The quotes on both sides are given
  (rule 12's chosen-inputs list and its (c), the decision's (c), note 56 §3's "impossible … not
  because it is easier", certify.py and LIMIT). I find the conflict inside note 56 itself: §3 keeps a
  check only where construction is impossible, while its P20 ("Each cell has a proof file") is
  **Kept** for grade 4, whose 10 cell-certified supports are finite and handed to proofs only past
  LIMIT. (F) is well posed as a feasibility bound with a stated constant, and the row says Book I
  states none. Settling it by "How to settle" step 2 and a `decide.py` entry is the right route. A1's
  three exclusions are marked as resting on it, with A1 named as where the construction resumes.
- **The 11-26 rounding decisions as rows.** `numeric_guard` governs `tools/trace.py`'s guard, whose
  tolerance is the computed rounding bound; `productions.py` tests at a fixed `EPS = 1e-7` instead,
  so the guard does not decide the productions' tests. `outward` adopts one method for one bound.
  Neither settles `float_bound`, as the note says. Its status (pending) and route (its own
  construction from A1 after the literature, which may stop at A4) are correct. Its scope is not
  (B1), and the search misses two hits that bear on it (B3).
- **O0's standing (note 111 "What runs").** O0 is what runs, fails no constraint row, and the note
  says so; it is not out, so no domination needs naming. Note 109 §2 item 5 does not bind.
- **Notes 103 and 107.** Round 5 rederived, round 6 patches and says so (R2); round 7 rederives.
  Defect and side fixes are in two commits (R3), and the side commit's three items are done
  (`grade4_precedent` sourced to `record.py`, whose docstring says it reads `certify.py` and
  `prove.py`; the S4/S5 reason; row `grade4_rank`, whose 2/3 lies in its decision).
- **Program index.** §9.3 serves as the index of the decisions this note opens, in order, with a
  route for each (CLAUDE.md rule 2).

## Blocking

**B1. `float_bound`'s scope, "bears on exact algebra only", rests on an unsourced premise, and
§9.3 contradicts it.**

- Row `float_bound`: "outward-rounded intervals already enclose the code's own float values, so this
  bears on exact algebra only". §9.3 item 2: it "is needed only if the option taken uses exact
  algebra".
- The enclosure holds for IEEE's correctly rounded operations (+, −, ×, ÷, √): rounding is
  monotone, so the round-to-nearest result lies between the downward and upward roundings of the
  interval's ends. It does not hold for library functions without a stated error bound.
  `productions.py` calls `math.hypot` 11 times, `atan2` 5, `asin` 2, `acos` 2 and `sin` 1 (item 5),
  and the angles in degrees go through them. CPython takes `asin`, `acos`, `atan2` and `sin` from the
  platform's libm, which is not correctly rounded and differs between platforms. Review 2's interval
  replay, the source of row `interval_cost`, widens each libm result by one `nextafter`, which is a
  1-ulp assumption no row states. The project has met platform-dependent float results before, in
  decision 2026-11-26 "Julia certificate stages pin OpenBLAS threads and kernel".
- So whether an interval certificate decides the productions' float tests as the code computes them
  turns on a bound on the library's error, which no row gives. That is `float_bound`'s question (by
  what method a certificate decides the code's float tests), and it bears on O1 and O1′ as well as
  on s₃. Review 9 E4 asserted the enclosure without this qualification, and round 6 took it up.
- §9.3 disagrees with itself: "Whether O1 is strictly above it turns on `float_bound`" (O0's
  standing), though O1 sets "interval cells" and uses no exact algebra.
- *For a pass:* either source a bound on the error of each library function the productions call
  and state the enclosure with it, or widen `float_bound` to every option that evaluates the
  productions' library calls. Then make §9.3 item 2 and O0's standing paragraph agree.

**B2. The split's interim rule for a refuted cell misreads rule 12, and contradicts rule 11, which
§9.1 itself cites.**

- §9.3 item 3: "Until then every family with an undecided or refuted cell stays outstanding, as rule
  12 says now." §9.1: "Rule 12 already sends a family it cannot certify to outstanding, so component
  1 can land without it."
- Rule 12 sends to outstanding "the uncovered cell or unproved implication" of "an incomplete
  search". It does not name a refuted cell (item 4). For a template restricted to the cases it
  supports, rule 12 says "Θ′ is a different declared scope"; rule 11 puts "parameter coverage (rule
  12)" under "Feasibility first"; and §6 says "Record it and seek another realization". So under
  adopted text, a refuted cell makes that realization infeasible, and the joint selection takes
  another. Only if none is feasible is the family left uncertified (rule 14: "exhaustion proves
  infeasibility within the declared vocabulary"). §9.1 says as much ("another family-wide
  assignment, re-selected by `construct.select`, comes first"), and §9.3 then skips it.
- `construct.select` has no parameter-coverage feasibility today. It filters by rule 8's
  feasibility (`_feasible`) and layouts. So once component 1 lands and a cell is refuted, the
  re-selection §9.1 calls sourced has no implementation, and the interim §9.3 states would run in its
  place. Nothing in §9.3 says which tool reports a refuted cell apart from an undecided one, and that
  report is the split decision's trigger.
- *For a pass:* state the interim from rules 11, 12 and 14: a refuted cell makes the candidate
  infeasible, and the selection is rerun. The family stays outstanding only when no feasible
  realization remains. The split decision is then only about release against outstanding at that
  point. Name what implements rule 11's coverage criterion in `construct.select` (a kernel change,
  so a decision under CLAUDE.md rules 12 to 14), and whether it lands with component 1 or with the
  split. Name the record that reports a refuted cell, so that the trigger is observable.

**B3. The recorded search has the term "tolerance", and two of its hits on a landing component are
neither rows nor said not to bear (research-asks A2: "Enter every hit as a constraint row").**

- The search lists `productions.py` and the term "tolerance". `decisions.md` has four entries with
  that word. One is row `numeric_guard`. A third, the literals gate, governs `game/src/core` and
  names no landing component. Two govern `productions.py` and are not entered (item 8):
  - 2026-11-26 "Book I's step builder after trace review 6": "*One test of one place*
    (`productions.same_place`, `place_of`, `named_once`). The productions, the step builder, the
    search and the replay use one tolerance and one function for 'the same place'."
  - 2026-11-26 "Book I: trace review 11 applied": "Rule implemented: note 61 F1 (an exact relation is
    checked, not read; the check's tolerance is the coordinates' precision)."
- The second says what a productions test of an exact relation is: checked at the coordinates'
  precision. That is the target `float_bound` must certify against, and with note 61 F1 it may
  narrow the method. The first fixes that one tolerance serves productions, builder, search and
  replay, so a certificate method that changes a production's tolerance changes all four.
- *For a pass:* enter both as rows (note 61 F1 with them, if it bears), and say in `float_bound`'s
  row what they leave open.

## Editorial

- **E1. "The texts, whole" elides the clause that bears on both readings.** The CLAUDE.md rule 12
  quote cuts at "…", dropping its list of values that are "computed by the one function that
  implements its rule and never typed by hand", which names "a certificate's parameter set". Note
  56 §1 lists "the parameter set a certificate covers" as derived. Under either reading, a proof may
  discharge an obligation but does not type Θ′. Quote that clause. §9.3 item 1 also says the entry
  amends "the grade 4 certificates decision", but §9.2 does not quote it. Its `prove.py` item is the
  adopted text for proofs over cells, so quote it as well.
- **E2. "Under reading (F) at least the first and third would stand"** (§9.1) reads as if the
  exclusions would stand, which is the opposite of what is meant (review 10 B1: "are not
  excluded"). Say "would not be excluded". Also add that under (F) nothing is admitted for Book I
  until its bound is stated.
- **E3. "Mandatory" is not a conflict between texts.** §9.1 sends it to "How to settle" step 2.
  No two texts give it different readings: §6 uses the word, and no searched text defines it or
  applies it to Book I. That is step 3 (research, or an ask if a well-defined question settles it),
  for the split decision's own A2.
- **E4. "Under rule 14"** (§9.3 item 1) can be read as §7.18 rule 14 (whose "an unproved family" the
  parenthesis quotes) or as CLAUDE.md rule 14 (workflow-correction.md, which review 9 E2 asked to be
  named). Name both.
- **E5. Count.** §9.2 says "five rows round 6 adds that resolve". The draft has six, since the side
  commit added `grade4_rank`. Its own text says this, but §9.2 was not updated.

## Reviews 9 and 10, every finding

| Finding | Status at round 6 |
|---|---|
| R9 B1 (ranking half sourced; trigger cannot fire; failing undefined) | Ranking sourced to rule 11 and §6; component 2 split out, so the trigger can fire; failing = refuted. The interim for a refuted cell misreads rule 12: B2 |
| R9 B2, R10 B1 (A1's exclusions on the open reading) | Resolved: marked as resting on `proof_reach`; resume at A1. Wording E2 |
| R9 B3 (search omits productions.py, TRANSLATE.md; rounding decisions) | Files and terms added; the two decisions are rows. Two further "tolerance" hits not entered: B3 |
| R10 B1 (texts read whole; (F) as a feasibility bound) | Resolved: texts quoted, (F) stated with LIMIT; the conflict is real (within note 56). Elision E1 |
| R10 B2 (release_scope misstates what is open; route waits on itself) | Resolved by the split, with "mandatory" named. Route E3; interim B2 |
| R9 E1, R10 E2 (O0's standing) | Stated. Its "turns on `float_bound`" contradicts the row's scope: B1 |
| R9 E2, R10 E5 (where the conflict lives; decide.py; rule 14) | Named; "rule 14" ambiguous (E4) |
| R9 E3, R10 E6 (program index) | Resolved: §9.3 |
| R9 E4, R10 E1 (float_bound's route, kind, literature) | Route a construction, literature named, kind constraint. The "exact algebra only" scope R9 E4 proposed does not hold for library calls: B1 |
| R9 E5, R9 E6, R10 E4 (carried grade 4 items, rank-stage decision) | Resolved in the side commit |
| R9 E7 (note 103 R3 classing) | Resolved: defect and side commits apart |
| R10 E3 (O13X wording) | Moot with component 2; the wording is carried into §9.1, and `construct.select` lacks the criterion: B2 |
