# Theory review 2 of note 106: certifying real parameter boxes (round 1, reader D)

- **Reviewer:** thread "Review note 106 round 1 (reviewer D)", reader D of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 2, the next free per-note number on main when this was recorded. Reader C of this
  round, working in parallel, took 1.
- **Not read:** reader C's review. It was not on main when I started (`6ec58738`). It landed while I
  worked; `git log` showed its commit subject when I pulled to take this review's number, after the
  findings below were drafted. I did not open the file and changed no finding after seeing it.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `6ec58738`
  (§6, as amended, with §§1-5 it keeps).
- **Checked against:**
  - the resolution of problem 38 §6, obligations 1 to 4, "Restriction of Θ" and the limit theorem;
  - note 15 §7.18 rules 8, 11 and 12 (with the amendments of notes 78, 80, 81, 91);
  - CLAUDE.md rules 2, 3, 11, 12 and "Repo conventions" (struck or bannered superseded text);
  - `docs/research-asks.md` A1 to A4 and `procedure/ask.py` (the A4 parser and its exits);
  - decisions 2026-11-29 "A declared range is integers unless marked real", 2026-11-30 "Two
    independent reviewers ...", 2026-11-30 "Book I record stage: tools/record.py writes
    translation.json, with supports outstanding until cell proofs exist";
  - the code the rule reads: `procedure/check.py` (support certificate, `_partition_check`),
    `procedure/construct.py` (`cells_from_cuts`), Book I's `tools/translate.py` (`frame_of`,
    `scale_of`, `places`, `evidence`), `tools/record.py`, `tools/sweep.py`, `tools/solve.py`,
    `productions.py`, and the stored `translation.json`, `domain/families.json`, `sweep.json`.
- **Method:** [`106-real-box-certificates-review-2-check.py`](106-real-box-certificates-review-2-check.py)
  (same directory; run from the repository root; writes nothing) reproduces every figure below: the
  outstanding count from `check.py`, the shape-dimension histogram by the note's own rule, the one
  cell's representative for each of the 29 families run through `sweep.run`, and §5's interval
  replay (the family's solver, step checks, figure findings, checker and places with each real
  parameter an outward-rounded interval; an undecided comparison is counted by its call site and
  follows the float run at the cell's centre) at cell widths from 0 to 10⁻¹¹.

## Question

Is §6's rule sound under the resolution of problem 38 §6 and note 15 §7.18 rule 12, and was it
reached by the procedure the repository binds (A4 of `docs/research-asks.md`, built with
`ask.py`)? Do §5's measurement and the counts hold on main?

## Verdict

Not accepted (F1 to F6 on the question; S1 to S4 minor).

## Findings on the question

**F1. §6's A4 is not A4's first exit, and the choice of O2 over O1′ is adopted by declaration.**

- A4's first exit applies when "the objective is infinite, or ties, **for every option** at the
  operating point". §6 says O1′ and O2 tie; O0 does not (it certifies nothing, so on rule 12's
  objective it is strictly below both wherever either succeeds). The exit's condition does not hold.
- Where the first exit does apply, its action is not "decide on what remains": "the pending decision
  becomes the objective itself for that regime. That is Claude's research note ... restarted at
  A1". `ask.py` prints the same text on the `infinite_or_tie` verdict. §6 instead takes O2 on three
  grounds: O1′ "needs a kernel change", O2 "can start at once", O2 "is also O1′'s fallback". None is
  an objective with a source; they are the tie-breakers of the note's author. That is the defect
  kind already graded on the record as "a tie adopted by declaration" (note 100 review 15 F3, listed
  in note 105's M2).
- A4's required outputs are missing: no option's objective value or bounds at the operating point
  (the 29 families), no finiteness, no free guarantee. "Ties where both succeed" is a conditional,
  not an evaluation: neither option's success on any family is evaluated.
- The A2 inputs that would bear on O1′ against O2 are absent, so no constraint search was recorded.
  Two adopted texts would separate them, not tie them:
  - CLAUDE.md rule 12 (note 56): a value the procedure determines is computed by its function, and
    a check stays as "judgment and proof that no function can decide". O2 makes every part of the
    certificate a hand proof, including parts a function can decide (the strict relations the box
    keeps a margin from, which §2 shows intervals decide; the bounds on m).
  - Decision 2026-11-30 "Two independent reviewers ..." (note 96): a theory review's detection is
    measured at 0.199 to 0.507. A proof that passes two such reviewers is wrong with a probability
    the note never states; an interval or symbolic replay that a program reruns is a reproduction.
    "Both sound under §6" treats the two as equal without that row.
- There is no draft in `docs/ask-drafts/`. `ask.py` saves the partial draft when A4 exits, so A1
  to A4 were not built with the tool (CLAUDE.md rule 11; decision 2026-11-30 "A question a
  well-defined question can settle goes to the researchers").
- **For a pass:** build the decision with `ask.py` from A1 (options O0, O1′, O2 and the mixed
  option "O1′ where it decides, O2 for the rest"), with A2 rows for rule 12 and note 96's detection,
  evaluate each option at the operating point, and take whichever exit the evaluation gives. If the
  objective ties among the sound options, restart at A1 with the objective for that regime, as the
  exit says.

**F2. Rule 2 proves only the forward half of what rule 12 and §6 require.**

- Rule 12: "a **bidirectional** replay correspondence per cell (§6 items 1-4)". Rule 2's (a) and
  (b) prove that every stored method replays and is accepted. They do not prove the converse: that
  every admitted route of the item is a stored method (obligation 2, "Prove in both directions";
  obligation 4, "no extra admitted method").
- Not covered at all: the proper-subset (irredundancy) information and realizable orders
  (obligation 3); the guess rates and gate columns, separating and anchor witnesses, and the one
  common interface per type over Θ (obligation 4's global checks); the display obligations at every
  θ (obligation 2's "geometric hit regions/rounding", obligation 4's "§§1-5 and §7": visibility,
  points and places inside the frame, the sentence cap).
- These depend on θ in this subject: the frame is the axis-aligned box of the visible points
  (`translate.frame_of`), so which places fall inside it and how they are spaced change with the
  rotation and the shape.
- **For a pass:** list §6's obligations 1 to 4 one by one and say how each family proof discharges
  each, or state which are outstanding.

**F3. The proved e never reaches the record's selection.**

- The record's `min_evidence`, which rule 8's feasibility test and rule 11's ranking read, is
  `translate.evidence` over the bank's commits: one instance per bank problem.
- Rule 2(c) asks only for "a lower bound on e" over Θ, and rule 5 reads only the proof's path into
  the support. Nothing replaces the bank's e by the bound or reruns the joint selection on it.
- Rule 11 ranks by "largest minimum of e_h over required contexts", and §6 obligation 3 asks to
  "prove the required inequalities and **ranking extrema**". A lower bound shows feasibility under
  rule 8 when it is above 0. It does not fix the ranking. A bound below the bank's e for one template
  and not its rival can change the selected build.
- **For a pass:** say what the record does with the proved bounds (rule 8 on the bound; rule 11 on
  the infimum, or on bounds that separate the ranked candidates), and that the selection is rerun.

**F4. "cell ∩ Θ" is not defined by the code at every θ of the declared box, and the one cell's
representative is not in Θ for 16 of the 29 families.**

- The box is applied inside the solver ("the solver stops where the box is first applied",
  `sweep.py`). At one family's least corner (`isosceles_equal_to_triangle`, every coordinate 0) the
  solver fails with a `TypeError` before the box is reached. So whether that θ is in Θ is not decided
  by the code, and rule 2(a) ("for every θ in the box that the box keeps") has no meaning there. The
  resolution: "A zero-mass omitted point still violates an all-parameters promise." The sweep, which
  draws from a continuous law, cannot meet such points.
- `cells_from_cuts` with no cuts gives the least corner as the cell's representative. Run through
  `sweep.run`: 13 pass, 15 are left out by the box, 1 fails as above. Obligation 1 asks for an
  inhabited cell with a representative, and obligation 4 for "a genuine success ... in each cell".
  The recorded representative is no success for 16 families.
- **For a pass:** require each proof to show the box (or the solver before it) decides every θ of
  the declared box, and give the cell a representative in cell ∩ Θ (for example the bank's instance),
  which the record writes and `check.py` can test by running it.

**F5. §5's "however small the cell" is false on the code, and §6 drops O1 on it.**

- §5: an identically held relation means "an interval of positive width always straddles the test's
  threshold, however small the cell". The tests it counts have tolerances: the incidence test is
  `abs(cross) < EPS * max(1, ...)` with `EPS = 1e-7` (`productions.py` line 1064), and the reach
  tests compare with `1e-9`. An enclosure of an identically zero quantity is decided once it is
  narrower than the tolerance.
- Reproduced on the family §5 used (the shape-dimension-0 family whose counts match): at width
  10⁻³, 238 incidence tests, 76 + 76 reach tests, 18 angle and 4 length comparisons are undecided
  (§5's 412). At 10⁻⁷ the incidence tests are all decided; at 10⁻¹¹ every comparison is decided
  except one `min` tie at line 287 that also occurs at a zero-width point. Below 10⁻⁹ the
  coordinates' rounding to 9 places (`trace.pt`) also makes the figure constant across most cells.
- §6's first bullet ("cells about 10⁻⁷ wide, which agrees with §5") contradicts §5's sentence
  rather than agreeing with it.
- So O1 is not unbuildable; it is too costly (a full turn at 10⁻¹¹° is about 3.6·10¹³ cells for the
  simplest family). §6 leaves O1 out of its options on §5's claim. It should be out on its measured
  cost, stated as an evaluation.
- §5 also gives "ε about 10⁻⁹" for the incidence test; the code's is 10⁻⁷ (as §6 says).
- The prototype is not stored, so §5 could not be rerun as written. The check script here is one
  reproduction of it.

**F6. §§1 to 3 remain live text beside §6.**

- §2 still ends "So there is no ask. The rule follows." and §3 is still headed "Rule". Only the
  status line and §5 say §3 is withdrawn. §4 still describes §3's rules.
- CLAUDE.md, "Repo conventions": "When a new rule supersedes old text, strike or banner the old text
  with a pointer in the same commit. Never leave two live versions."
- **For a pass:** strike or banner §2's conclusion, §3 and §4 with a pointer to §6.

## Checked and holding

- **The 29.** The record holds 34 outstanding supports; 5 families are refused under rule 7(d)
  (one type with no feasible template), and `check.py --stage translate` reports exactly the other
  29.
- **18 of 29 at shape dimension at most 2** (§2, corrected) holds by the note's own rule: 0 for 3,
  1 for 8, 2 for 7, 3 for 5, 4 for 4, 22 for 1, and 1 not classified. (See S1.)
- **§5's counts** reproduce by category on the family it used: 238, 152 (76 + 76), 18 and 4, total
  412; the zero-width replay passes.
- **Rotation changes m** (§6, round 1's third note): `frame_of` is the axis-aligned box of the
  visible points widened by its larger extent, `scale_of` divides the region by that box, and
  `places` spaces places along each object at `TARGET / scale` and keeps only those in the frame. So
  m varies with the rotation.
- **Coverage of one cell.** `cells_from_cuts(fam, {})` gives one box equal to the declared ranges,
  listed axes included, and `check.py` reproduces it when the support records `cuts`. The
  hand-given partition path tests coverage only when every axis is a list (`_partition_check`), as
  §6 says.
- **The box is part of the declaration** (`families.json` `constraints` and `bounds`), so a
  certificate over cell ∩ Θ is not a restriction of Θ, where Θ is decided (F4 aside).
- **O3 and the sweep.** A grid is a measure-zero restriction under the continuous law; the sweep is
  evidence only. Both agree with §6 "Restriction of Θ" and rule 12.

## Minor (side)

- **S1.** The Inputs bullet still reads "2 for 8, 3 for 4" (19 at most 2); §2's correction moved
  the family with two rotations to 3, giving 2 for 7 and 3 for 5. Update the Inputs bullet.
- **S2.** Rule 5 says the record writes `method` "cells", one cell and the proof. For `check.py` to
  construct the cell and not fall to the hand-given path (no coverage test on real axes), the support
  must also record `cuts: {}` and `status` "certified". Say so.
- **S3.** "17,000 draws and 113,394 grid draws kept, with 0 failures": the 17,000 are draws (14,548
  kept) over all 34 families, not the 29. Reword.
- **S4.** "procedure-p since 2026-11-30": the decision on real ranges is dated 2026-11-29. And §6's
  "What the stopped round 1 found" cites findings that were never recorded, so a reader cannot check
  them; quote them in the note or record them.

## Handed on

None. Every finding is on the note's text.
