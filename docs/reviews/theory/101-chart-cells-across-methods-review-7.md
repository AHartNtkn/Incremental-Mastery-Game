# Theory review 7 of note 101: chart cells across an instance's methods (round 4, reader B)

**Verdict: fail (Y1, Y2; Y3 is minor).** The note is right that the
comparison of keys (O5 against C″) cannot be decided while the course
plan's frequencies are open. But neither of the two conclusions in §7
follows.

- **The first exit's premise is false.** "The objective … ties for every
  option" does not hold under the declared box.
  - The box prices whole commits. Per-instance keys need 19 missing
    `copy` commits on the bank, against 53 under today's keys, so O5 and
    C″ do not tie.
  - O1 builds none of the four problems that C″ builds, and is identical
    to C″ everywhere else.

  What the note has is an open input (A2) for one comparison. That is
  not a tie for every option.
- **"What runs meanwhile" keeps O1, which C″ dominates.** Note 37 Q3,
  which §7 cites, says to report the undominated feasible choices. O1 is
  neither undominated nor feasible for those four problems.
- The proposed stopgap is to mark the three families `refused`. The
  decision that defines `refused` reserves it for families with no
  feasible joint build. That would also drop three problems that build
  today.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 4 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG.
- **Read:** reviews 1 to 6, as the brief asks. Review 5 (reader A, round
  3) I read now for the first time.
- **Not read:** the other reader's round 4 review. None was on main when
  I took this number.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `11b596e0`. `measure.py` changes only one label there, the mixed-rows
  line review 5 H2 found.
- **Declared question:** are A4's first exit and §7's "what runs
  meanwhile" right?
- **Method:**
  - I read research-asks.md A1, A2, A4 and A6, and note 37 Q3.
  - I read decision 2026-11-30 "The interfaces stage builds no family the
    record refuses, and the gate report lists it".
  - I read decision 2026-11-26 "Column digits are committed at their
    chart cell", and grade 4's `durations.json` as reviews 5 and 6 quote
    it.
  - I reran `measure.py` and
    [review 6's script](101-chart-cells-across-methods-review-6-measure.py)
    at `11b596e0`. The numbers are unchanged.
  - I took the per-family compile results from my round 1 run of
    `compile_items.ts --family` (inputs unchanged since).

## Checked (holds)

- **§3's conditional is now stated as conditional.** That covers both
  points: with keys fixed, C″ is at most O2′ at every commit, and with a
  non-decreasing destination term, weak dominance follows. This answers
  review 5 H1. Under the box as declared, O2′ and C″ tie. They have the
  same keys and rows, so they need the same `copy` commits, and no
  declared term reads the number of cells.
- **O5 against C″ is not determined without the course plan's
  frequencies.** §7 reports this correctly from review 6 X1. Per-instance
  keys remove missing copies in several problems and add one in
  MCAS-2025-29a, so neither is at most the other per instance. The
  bank's 19 against 53 is a sum, and it does not stand in for a course.
- **§7's "what is settled here"** is right: 7(a) per state, O1's only
  defect is in the four refused problems, and C″ attains the least count.
- **The rule 11 amendment is withdrawn** rather than made (review 6 X2).
  §7 says a study-time criterion inside rule 11 would be an amendment.

## Findings

**Y1. A4's first exit is not reached. The objective does not tie: it
separates C″ from O1, and it leaves O5 against C″ open on an input
(A2's exit), not tied.**

- §7: "The binding objective, study minutes under the declared box, also
  ties them, because the box has no destination term." Then it quotes
  A4's first exit: "The objective is infinite, or ties, **for every
  option** at the operating point."
- **O5 against C″ does not tie under the declared box.**
  - The missing `copy` commits that §7's own second paragraph counts are
    whole drags: `commit:drag` = M + P + B + P + B, at least 2.4 s at
    every operator vector. That term needs no destination term.
  - Per-instance keys change which occurrences need one (19 against 53
    on the bank). So the objective differs between O5 and C″ at every
    operator vector, with a sign that depends on the instances studied.
  - That is "not determined until the course plan's frequencies exist":
    an input with no source, A2's exit, which §7 itself names. It is not
    a tie. A2's exit says to settle the input first ("Return only when it
    has a source"). It does not say the objective fails to rank the
    decision.
- **C″ against O1 is separated, and not by time.**
  - On the bank, C″ changes no cell of any problem O1 builds (measure.py:
    "problems compile.ts builds today whose cells C″ changes: 0"). It
    meets every rule O1 meets there.
  - It also builds the four problems that O1 refuses.
  - So C″ is at least O1 on every criterion and strictly better on
    feasibility for those four. No frequency or destination term enters.
    A4 asks for a free guarantee ("what every option attains by these
    derivations alone"). Here the derivation gives more than that: O1 is
    dominated.
- So the options are not tied "for every option". Among options with
  today's keys, the decision is made: C″ is chosen, and O2′ ties with it
  under the declared box. What is open is the key dimension.
- **For a pass:**
  - Replace the first exit with what the derivation gives. C″ dominates
    O1. O2′ ties with C″ under the declared box and is dominated under
    any non-decreasing destination term. O5 against C″ waits on the
    course plan's frequencies (A2's exit, the input recorded as pending).
  - Then say what that implies for what runs (Y2).

**Y2. "What runs meanwhile" keeps a dominated status quo, against note
37 Q3 as §7 quotes it. The stopgap it points to, `refused`, is reserved
for families with no feasible build, and would also drop three problems
that build today.**

- §7 quotes note 37 Q3: "report the undominated feasible choices". It
  concludes that "Nothing decides, so the status quo runs … That is O1."
- For the four problems, O1 is not feasible: it refuses them. And O1 is
  dominated by C″ (Y1). The undominated feasible choices are C″ (with
  O2′ tied under the declared box) and O5. O1 is not among them. Q3's
  rule, as quoted, reports those choices. It does not fall back to an
  option outside them.
- A1's status quo is "the option that runs now and keeps running if
  nothing is learned". A6 maps "not determined" rows to it. That governs
  the residual comparison. Here something is learned that does not
  depend on the open inputs: C″ is at least O1 everywhere. Keeping O1
  while that is known is not "nothing is learned".
- **The `refused` stopgap.**
  - Decision 2026-11-30 "The interfaces stage builds no family the record
    refuses" gives its reason: "A family with no feasible joint build is
    the resolution of problem 38's 'reportable obstruction' (§7.18
    rule 11)".
  - `closest_left`, `equiv_test` and `estimate_total` do have feasible
    builds (C″, O2′, O5 all meet 7(a), rule 10 and rule 11). So marking
    them refused would record an obstruction that does not exist.
  - `refused` is per family. `equiv_test` has 3 bank problems and
    `estimate_total` has 2, and only one of each is refused today
    (`compile_items.ts --family`: "1 of 3", "1 of 2"). Refusing the
    families drops 3 problems that compile now.
- **For a pass:**
  - Let what runs follow from the dominance. Either run C″ (it keeps
    today's keys, so it changes nothing that builds, and builds the
    four), or state why a dominated option runs instead.
  - Leave the key dimension (O5) as the recorded open comparison.
  - Drop the suggestion to use `refused` for families with a feasible
    build, or give the governing text that allows it.

**Y3 (minor). Earlier text still says what §7 withdraws, so two live
versions disagree within the note.**

- §2: renumbering "No rule asks for it, and it is not needed for any
  option here". But §7 says "Keys are an option dimension, and the
  objective prices them (review 6 X1)", and §3 lists O5.
- §3: "Here the objective ranks two constructions of the same cells,
  which rule 11 never reaches". But §7 says "Rule 11's canonical
  tie-break settles a tie between builds" and that a study-time criterion
  would be an amendment of rule 11.
- §7: "under the box as recorded they tie", for O2′, O4 and O5. Its own
  previous paragraph prices O5's `copy` commits under that box (Y1).
- CLAUDE.md: "Never leave two live versions."
- **For a pass:** strike or correct the §2 and §3 sentences, and make §7's
  tie claim match its copy-commit paragraph.
