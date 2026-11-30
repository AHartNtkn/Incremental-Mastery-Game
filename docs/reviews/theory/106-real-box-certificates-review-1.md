# Theory review 1 of note 106: certifying real parameter boxes (round 1, reader C)

- **Reviewer:** thread "Review note 106 round 1 (reviewer C)", reader C of the first recorded
  round (decision 2026-11-30 "Two independent reviewers read each review round of a theory note
  (note 96, note 92 C2)"). Generalist reading (note 97, GG). Numbered 1, the first review of note
  106 on main (reviews are numbered per note); reader D of this round works in parallel.
- **Not read:** reader D's review. None was on main when I started or when I wrote this
  (`origin/main` at `c8e9532`).
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) as amended at
  `6ec58738` (unchanged at `c8e9532`), with §6's proposed rule replacing §3.
- **Checked against:**
  - the resolution of problem 38 §6, items 1–4, its proof, "Restriction of Θ" and the limit theorem;
  - note 15 §7.18 rules 9, 11, 12 and 13;
  - CLAUDE.md rules 2, 3, 11, 12 and 13, and "Repo conventions" (no two live versions);
  - `docs/research-asks.md` A1–A4 and `procedure/ask.py` (A4's verdicts and exits);
  - `procedure/check.py` (`support_certificate`, `_partition_check`), `procedure/construct.py`
    (`cells_from_cuts`), `procedure/kernel.json`;
  - `content/euclid-book1/procedure/tools/translate.py` (`frame_of`, `scale_of`, `places`, `main`),
    `tools/record.py`, `tools/solve.py`, `tools/sweep.py`, `productions.py`, `sweep.json`;
  - decisions 2026-11-29 "A declared range is integers unless marked real; real ranges are
    certified by half-open cells", 2026-11-30 "Book I record stage: tools/record.py writes
    translation.json, with supports outstanding until cell proofs exist", 2026-11-30 "Recurring
    defect kinds stay with review; no new automated guard on the remaining work (note 94 §2, note
    92 C3)", 2026-11-30 "Two independent reviewers …", 2026-11-30 "Grade 4's rank stage states proof
    families' least in proofs/rank …", 2026-11-30 "A course's puzzles are a maximal feasible set
    (note 95)" (the precedent of an A4 exit with its draft).
- **Method:** I reproduced the counts below with
  [`106-real-box-certificates-review-1-check.py`](106-real-box-certificates-review-1-check.py)
  (same directory; run from the repository root; it runs `check.py` and the family solvers and
  writes nothing). For each part of §6's rule I set it beside the text it implements.

## Question

Is §6's A4 exit valid under research-asks.md and ask.py, with the tie handled by the procedure
rather than adopted by declaration? Does §6's rule discharge what the resolution of problem 38 §6
and note 15 §7.18 rule 12 require of a cell certificate, and can the record and check.py carry it?
Do §5's measurement and the 18-of-29 count hold?

## Verdict

Not accepted (F1 to F7 on the question; S1 to S4 are minor).

## Findings on the question

**F1. The A4 exit is not one A4 has, the tie is broken by criteria no input supplies, and one of
those criteria is false.**

- *Not the first exit.* research-asks.md A4's first exit is "the objective is infinite, or ties,
  **for every option** at the operating point". §6 lists O0, O1′ and O2, and O0 does not tie: it
  certifies nothing, while O1′ and O2 certify Θ where they succeed. ask.py takes
  `infinite_or_tie` as a verdict about all options; a two-of-three tie is not that verdict.
- *Not what the first exit does.* Where it applies, the exit says "the pending decision becomes
  the objective itself for that regime … restarted at A1, and no ask is sent from here" (ask.py:
  "The pending decision is the objective for that regime: Claude's research note, restarted at
  A1"). §6 instead decides on the spot, by two considerations that are not A2 inputs with a
  source: O1′ "needs a kernel change … before any family is certified" and O2 "can start at
  once". That is adoption by declaration, which the exit exists to stop.
- *One consideration is false.* "O2 … needs no change to the procedure's tools." Rule 5 has the
  record write a certified support with a proof path; today `tools/record.py` writes every
  sampled family's support as `outstanding` (record.py:78), and record.py is in
  `procedure/kernel.json` (blessed by the decision "Book I record stage …"). So O2 needs a kernel
  change too, before any family is certified, and F5 adds a second (the proved e must reach the
  selection). The asymmetry §6 rests on does not exist.
- *A sourced comparison exists and is not used.* O1′ against O2 is a construction (a checked
  replay) against an inspection (a reviewed proof). Decision 2026-11-30 "Recurring defect kinds
  stay with review …" (note 92 C3, note 94 §2) is the project's rule for exactly that choice
  (build when C_k + u_k × uses ≤ c_k E[F_k] at both ends of the interval). And "both sound, so they
  tie" treats a reviewed proof and a reproduced replay as equally likely to be correct, while
  note 96 measures a theory review's detection at 0.199 to 0.507. Under any objective that counts
  a wrong certificate, they do not tie; under one that counts only the format's soundness, the
  objective does not rank the decision and the first exit sends it back to A1. Either way §6's
  decision is not derived.
- *No construction trail.* `docs/ask-drafts/` has no draft for note 106. ask.py saves the draft
  when A4 exits (ask.py lines 171–176), as note 95's exit left `puzzle-set-standard.json`; CLAUDE.md
  rules 2 and 13 send "derive what can be derived (A4)" through ask.py. The note has no A2 input
  table with sources, no A3 operating-point instance, and no free guarantee, all of which ask.py
  requires before A4 (lines 146–166).

**F2. §6 rule 2's four obligations are a strict subset of what rule 12 requires of a cell.**
Note 15 §7.18 rule 12 requires "a bidirectional replay correspondence per cell (§6 items 1–4)".
Rule 2 asks for (a) the stored methods replay, (b) the checker accepts, (c) a lower bound on e,
(d) free commits are free. It does not ask for, or argue vacuous:
- the converse direction (item 2 "in both directions"; item 4 "no extra admitted method"; rule 13
  (3) "every admitted route conforms bijectively"), which can fail at coincidences and symmetries
  item 1 names, where another binding or card gives a step's or the goal's result;
- the subset/irredundancy obligation of item 3;
- the guess rate and masses of item 3, which rule 11 reports per gate;
- the initial layout, hit regions and rounding of item 2, and the presentation predicate of rule
  13 (1)–(2), which change with θ through the frame (F5);
- an inhabitant of each cell (item 1, "inhabited cells"; see F4).
A proof that discharges (a)–(d) leaves these unproved, yet rule 5 records the family as
certified. Each missing item is either an obligation of the proof or needs a stated reason, from
the item compiler's construction, why it holds at every θ.

**F3. The proofs are about exact geometry; the code they certify decides by floating tolerances,
and the rule has no obligation bridging the two.** Rule 2(a) is about acceptance "by its
production", which is float code: incidence is `|cross| < EPS * max(1.0, |pq|·|pr|)` with EPS =
10⁻⁷ (productions.py:60, 1064); places are merged by `round(·, 9)` (translate.py `places`); the
snap writes `round(·, 12)` (solve.py `_frame_snap`); the stated bounds use ±10⁻⁹. Θ itself is
the set the float box keeps. Item 2 of the resolution names "rounding" among what a cell must
preserve. The shared lemmas of rule 3 ("exact incidences hold by construction"; "what the checks
read is similarity-invariant") are statements of real geometry, and the second is false of the
code as written: the tolerances are absolute on the unit canvas (`max(1.0, ·)` is 1 there), so they
are not scale-invariant, and `round(·, 9)` in absolute coordinates is not rotation-invariant. This
is the obstruction §5 found for O1, and it returns unaddressed in O2: each tolerance comparison
needs a proved error bound on cell ∩ Θ (an exact relation's float residue below its tolerance, a
strict one's margin above it), or the proof certifies a different program.

**F4. "Every θ the box keeps" is not defined on the whole declared box, and the cell's
representative often lies outside Θ.** The one cell covers the declared box. At its
representative, the least corner `cells_from_cuts` gives, the check script finds: 13 of 29 kept
and passing, 15 left out by the box, and 1 failing before the box decides
(`isosceles_equal_to_triangle`, every coordinate 0: `TypeError` at solve.py:1840). There the box
neither keeps nor leaves out, so θ is neither in cell ∩ Θ nor recorded as lost, and the
resolution's "Restriction of Θ" says "a zero-mass omitted point still violates an all-parameters
promise". Rule 2 needs an obligation that the box decides every θ of the declared box (or the
point goes into a restricted scope with its lost cases and mass). And since the least corner is
outside Θ for 16 of 29 families, the representative does not show cell ∩ Θ inhabited (item 1;
decision 2026-11-29's "inhabited pieces"); the proof should name a θ in Θ.

**F5. The proved evidence bound does not reach the selection that uses e.** The types stage
computes e at the bank's commits only (translate.py `contexts`, `main`), and the joint selection
(rule 11: "largest minimum of e_h over required contexts", with rule 9's feasibility and
"parameter coverage (rule 12)") runs on those values in record.py. Rule 2(c) asks the proof for
"a lower bound on e", but: it does not say what the bound must establish (e > 0 at every required
commit for rule 9, and the least over Θ for rule 11); rule 5 records only the proof's path, so a
bound below the bank's e changes nothing in the record, though the resolution's restriction
paragraph says to re-rank when the observations change; and the value is typed in a proof with no
recorded home a function reads (CLAUDE.md rule 12). Grade 4 met the same need with a stated value
in the tool that the replays may refute (decision 2026-11-30 "Grade 4's rank stage states proof
families' least in proofs/rank …"); §6 has no counterpart. Rotation makes this live in Book I: the
frame is the axis-aligned box of the visible points widened by a quarter (`frame_of`), so
`scale_of` and the spacing of place-on's places (`TARGET / s`, and `int(2πr/step)` on circles)
change with the turn, and m with them, as §6's round-1 note says.

**F6. "Until its proof passes" is not recorded or refused, and the reviewer count conflicts with
the decision it cites.** Rule 4 keeps a support outstanding until its proof passes, and rule 5
has the record read "each passed proof's path". check.py tests only that the file exists
(check.py:659–661), and no tool binds a review verdict to a proof file, so a written, unreviewed
proof certifies the family; the note states no residual for this (W9). And §6 says the proof is
"read by two independent reviewers (note 96)", while decision 2026-11-30 "Two independent
reviewers …" keeps two readers for theory notes only: "Content reviews keep one reviewer until
content's detection is narrowed." A family proof lives under `content/<subject>/proofs/` and is
subject content (CLAUDE.md rule 10). Which applies is a decision the note takes without one.

**F7. §5's measurement cannot be rerun, and two of its statements are wrong.**
- The prototype is not in the repository, so 412, 238, 152, 18 and 4 cannot be reproduced.
- "ε about 10⁻⁹" for the incidence test: the code's EPS is 10⁻⁷, relative to max(1, |pq|·|pr|)
  (productions.py:60, 1064), as §6's own first bullet says. The reach tests do use 10⁻⁹.
- "An interval of positive width always straddles the test's threshold, however small the cell"
  is false. The tests compare with ε, not 0: an enclosure of an identically zero quantity has
  width of order C·w on a cell of width w, so a cell narrower than about ε/C decides it. §6's
  bullet ("cells about 10⁻⁷ wide") is the correct statement, and the withdrawal of §3 rests on the
  count of such cells being infeasible, not on undecidability. §5 and §6 now say both, two live
  versions of one result.

## Minor

- **S1. The 18-of-29 count holds; the input list it corrects does not.** Reproduced: shape
  dimension 0 for 3, 1 for 8, 2 for 7, 3 for 5, 4 for 4, 22 for 1, one unclassified
  (`parallels_equal_inclinations`), so 18 have at most 2 (sss_equal_in_every_respect's second
  turn moves it from 2 to 3). The Inputs bullet still gives "2 for 8, 3 for 4", the uncorrected
  counts.
- **S2. Rule 5 must record `"cuts": {}`.** check.py reproduces the cells by `cells_from_cuts` only
  when the support has a `cuts` key; without it the cells go to `_partition_check`, which tests no
  coverage on a real axis, the gap §6 itself names.
- **S3.** "procedure-p since 2026-11-30": the decision on real ranges is dated 2026-11-29. "A
  subject's certify stage": Book I's support is written by the translate stage's `record.py`.
- **S4.** "17,000 draws and 113,394 grid draws kept, with 0 failures": sweep.json has 17,000 sweep
  draws, of which 2,452 the box left out; "kept" applies only to the grid draws.

## What holds

- check.py's translate stage fails on exactly 29 families for an outstanding support (34 are
  declared; the other five do not reach that check).
- `cells_from_cuts` with no cuts gives one cell per family, the declared box, and check.py
  requires a proof file per cell (check.py:657–661).
- check.py's hand-given partition tests coverage only when every axis is a list (check.py:682).
- The rotation dependence of m through the axis-aligned frame (§6's third bullet) is real.
- O3's rejection (§2) and the sweep's status as evidence only (rule 4) follow from the resolution's
  text.
