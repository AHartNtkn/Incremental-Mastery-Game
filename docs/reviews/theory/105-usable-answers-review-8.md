# Theory review 8 of note 105: what makes every answer to a research ask usable (round 4, reader B)

- **Reviewer:** thread "Review note 105 round 4 (reviewer B)", reader B of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 8: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (none was on main when I started).
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 4 at `180242f0`
  (d6aae325, the defect fixes, and 180242f0, the side fixes; note 103 R3).
- **Checked against:** `docs/research-asks.md` A1 to A9; `procedure/ask.py` (every parser branch and
  exit, `send`); `docs/workflow-correction.md` W1, W9, W10; CLAUDE.md rules 2, 9, 11 to 14 and its
  table "Find what governs your task"; decisions 2026-11-26 "Research asks are constructed, not
  checked", 2026-11-30 "A question a well-defined question can settle goes to the researchers",
  2026-11-26 "A lesson item allows three tries at each commit site", 2026-11-25 "Course guarantees
  at and below the hold budget"; note 46 §2 (R3); note 103 §4; note 102, its answer and its grading
  row; notes 81 and 95; note 104's review 4; reviews 5 and 6 of note 105, finding by finding; every
  draft under `docs/ask-drafts/`.
- **Method.** [`105-usable-answers-review-8-check.py`](105-usable-answers-review-8-check.py) (same
  directory; reads git objects only) reproduces R1's second-row count, lists every stored draft with
  its steps and citers, and prints note 46 R3.

## Question

Do round 4's counts hold; does each rule do what the note says; are reviews 5 and 6 resolved?

## Verdict

Not accepted (F1 to F3 on the question; S1 to S4 are minor).

## Findings on the question

**F1. R6 case 4 takes minimax regret "over the readings", and readings are input values only. For a
pair left unseparated by a fact A4 could not derive, which is the only kind of pair R3 lets an ask
be about, A4 has no per-reading values, so no regret is ever known and case 4 always stops. The stop
is called "a pending input (A2's exit)", which it is not by R3's own definition. And the source
cited for the convention governs quantities describing learners, not this choice.**

- R6 defines "a reading is a value of each input within its sourced range" and takes case 4's
  regret "over the readings". R3: "If the sources fix the terms, A4 must try the derivation first;
  the ask goes only for a comparison A4 cannot separate after a recorded attempt."
- Take a case-4 pair X, Y that A4 left unseparated after such an attempt. If A4 had each option's
  objective value at each reading, it would have classified the pair by those values (beats, tie,
  or crossing over a range). Being unseparated by an unknown fact means A4 lacks those values. Then
  "A4's evaluations give each undominated option's largest regret" never holds, and case 4 stops.
  §6 shows this on 102: "fidelity is a test, not a quantity, so no regret can be computed".
- So whenever the status quo is dominated and the remaining choice turns on a fact, no ask is built,
  whatever the fact. Rule 2 and the decision of 2026-11-30 send exactly that position ("a
  well-defined question can clear it up") to the researchers. The note does not state this
  consequence or derive it.
- The stop is labelled "the missing bounds are a pending input (A2's exit)". By R3, A2's exit is a
  term no source defines, or two readings of the sources. Here every input has a source; what is
  missing is the unknown's value, which by R3 the inputs fix. A2's exit then says "settle it first
  … or by constructing an ask for it from A1", and the ask for it is the ask case 4 just refused. The
  exit does not say what happens next.
- The source. R6 calls note 46 R3 "the project's rule for a quantity nothing measures". Its text
  (check script, item 3): "**Nothing is fitted to learners.** No quantity describing learners may
  be estimated from data …; one may enter only as a declared convention with a stated source, or a
  minimax over a declared range". Both decisions R6 cites apply it to learner quantities: encoding
  gain per try (2026-11-26, from note 68 §5) and quitting hazards (2026-11-25, regime H). An ask's
  unknown has no learner data in it (rule 9, "Research asks are about procedure only"). So the cited
  text does not cover choosing among undominated procedural options. That reads a source for more
  than it says, the class M3 itself lists (100 r12 F2), and §3 item 2 says such a convention is taken
  only from a source.
- Even taking note 46 R3 by analogy, its minimax is over the declared range of the quantity nothing
  measures. In case 4 that quantity is the unknown, and its declared range is its cells (R4). R6
  leaves the unknown out of the states it minimaxes over.
- **For a pass:** either (i) give case 4's convention a source whose text covers it (or a decision
  that extends note 46 R3 to it), take the regret over the readings and the unknowns' cells (the
  states the not-determined branch is ignorant of), and show what it gives on 102; or (ii) state
  that a dominated status quo never reaches an ask, give that a source against rule 2's route, and
  name the exit for what it is (Claude's research note on the decision, restarted at A1), not
  A2's.

**F2. R6 has no exit for a tie between some, but not all, undominated options. Case 3 then sends an
ask whose answer can leave two tied options and no sourced way to choose. The measured case 104 r4
F2 is such a tie.**

- R6's ties: "a tie in case 1, or a shared least regret in case 4, stops the construction". Case 1
  takes only "all undominated options tie".
- Case 3 with undominated {S, X, Y}, X tying Y on every reading (different settings, the same
  objective), and S unseparated from X: case 3, "one unknown per unseparated pair". S–X and S–Y are
  both unseparated, so two unknowns for one comparison. If the answer puts X above S, the cell must
  select X or Y (A6: "each cell maps to the option that A4's comparison then selects"). A4 selects
  neither: the author picks one, a tie broken by declaration, which R6 forbids.
- This is not hypothetical. M2 now counts 104 r4 F2: "(H⁻_b) and (H) give the same legal bindings at
  every grade 4 context", two options that tie, beside other options A4 left unseparated.
- **For a pass:** say what a partial tie among undominated options does (for example, tied options
  are merged before A5, or a tie between options a cell could select stops the construction as
  case 1 does), and apply it to 104 r4 F2.

**F3. M2 and §7 miss a third draft cited at an A2 exit that holds only A1: `carry-learning-cost`.
R7's rule is then not met by stored work that §7 does not migrate (W1, W10).**

- Note 81 §4 item 3: "I started it with `procedure/ask.py`
  (`docs/ask-drafts/carry-learning-cost.json`), and it exits at A2." The stored draft holds only A1
  (check script, item 2).
- M2 lists two such drafts ("`puzzle-set-standard.json` is one …; `pick-star-size-bound.json` …
  is another"), M3's last row lists the same two, and §7 migrates or exempts only those two. Every
  other stored draft holds A1 to A4.
- W10: "the stored outputs are adopted or rerun …; what is not migrated yet is listed with its
  owner. A rule that existing work does not yet meet is a status line, not a rule."
- **For a pass:** add `carry-learning-cost` to M2 and M3, and to §7 (rerun through A2 under the new
  save, with its owner, or listed as not migrated with its reason).

## Earlier rounds' findings

- **Review 6 (round 3, reader B).**
  - F1 is resolved as asked. Cases 3 and 4 of the old rule are one rule keyed on whether the status
    quo is undominated, the dominated status quo is never kept, "chooses among nothing unranked" is
    gone, and §3 item 2 states strong domination. The convention that replaces it is F1 here.
  - F2 is resolved: the name test is dropped, §5's "What it cannot refuse" and §6's R5 row and
    closing paragraph say (d) refuses only when the author writes `on` narrowly (but S3).
  - F3 is resolved: M2 records note 85's withdrawal and the superseded decision, the coin draft is
    out of M3, and R7 has no gate.
  - S1 is resolved: the migration expands "decisions 2026-11-24" to the entry that adopts note 25,
    and the row counts 34 (check script, item 1). S2 is resolved (model rows sourced to notes quote;
    a data file or directory is refused as a summary source). S3 is resolved (104 r4 F2 in M2 and
    M3). S4 is resolved (the parenthesis is gone; case 1 takes all ties). S5 is resolved (the dated
    correction goes in 102's hand-written row).
- **Review 5 (round 3, reader A).**
  - F1 and F2 are resolved as review 6's F2 and F1 above.
  - F3 is resolved for the three drafts it named: `pick-star-size-bound` is rerun, the coin draft
    stays withdrawn by note 85, `puzzle-set-standard` is listed with a reason (but S2). A fourth is
    F3 here.
  - S1 is resolved (34; the banner is a unit because the row names it). S2 is resolved (A7 in the
    status line, the index row and R5 (d)'s fallbacks). S3 is resolved. S4 is resolved: R7 names
    A2's, A3's and A5's exits to A2, A4's and A6's, which are all of `ask.py`'s exits, and there is
    no gate to recognise a send. S5 to S7 are resolved (A1 names at least one row).
- **Reviews 1 to 4** stay resolved as reviews 5 and 6 recorded.

## Checked (holds)

- **R1's counts.** The first row is 11 (as reviews 5 and 6 found). The second is 34: note 66's six
  `## ` sections, note 56 §4, `compile.ts`, note 15 §7.16, brainstorm 08 §§2–5 and its banner,
  brainstorm 07's eleven, note 25's seven, the adopting decision, `interfaces/README.md` as one unit
  (it has no `## ` heading). Total 45.
- **R7's exits** are `ask.py`'s exits: A2's two `die` calls, A3's and A5's exits to A2 (which do not
  save today), and A4's and A6's (which do).
- **M2's 104 r4 F2 row** says what note 104 review 4 F2 says.
- **The side commit** changes only side items (status line, counts, R2's row kinds, the regrade's
  place, M2's added row), as note 103 R3 asks.

## Minor (side)

- **S1.** R6 case 4 calls landing the interim act "the third exit". `research-asks.md` A4's third
  exit is "Some options remain unseparated. Go on to A5", which is R6's case 3. Give the new exit its
  own name, and say in §7 that A4's exits are rewritten.
- **S2.** R7 says the draft at an exit "is the record that the exit was reached"; §7 says of
  `puzzle-set-standard` that "the note is the record" and the draft "stays as it is", holding less
  than its exit, with no owner (W10). It also says "the theory index row of note 95 says so", but
  that row does not say so at `180242f0`; write it as a migration step.
- **S3.** R5 (d) hands the definition's scope to "R8 brief 4", but brief 4 checks that each cell's
  action follows "over the whole scope of what it selects". It does not ask the reader to check that
  the definition ranges over all of `on`. Add that to brief 4.
- **S4.** R7 saves "at every exit", but `ask.py` refuses a malformed artefact and takes an exit
  through the same `need`/`die`. With R1 and R2, A2 gains form refusals (an undisposed unit, a
  missing quote). Say that a form refusal does not save, or that it does.

## Handed on

None. Every finding is on the note's text.
