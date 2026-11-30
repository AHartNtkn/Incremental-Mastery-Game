# Theory review 2 of note 105: what makes every answer to a research ask usable (round 1, reader B)

- **Reviewer:** thread "Review note 105 round 1 (reviewer B)", reader B of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 2: reviews are numbered per note, and in rounds
  read by two readers reader A takes the first number and reader B the second (note 100 reviews 11
  to 16, note 104 reviews 1 and 2).
- **Not read:** reader A's review of this round. None was on main when I started or when I
  recorded this (`origin/main` at `a65a04ef`, no `105-*` file under `docs/reviews/theory/`).
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) at `95931b49` (unchanged
  at `a65a04ef`).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9, its property table and "How the construction meets the
    history"; `procedure/ask.py` (every parser branch, `render`, `send`); `procedure/check_ask.py`;
  - `docs/workflow-correction.md` W1, W2, W5, W6, W9, W10 and its procedure;
  - CLAUDE.md rules 2, 11, 12, 13, 14; decisions 2026-11-26 "Research asks are constructed, not
    checked", 2026-11-26 "Review findings are measured defects, and behaviour-preserving changes
    need no review round", 2026-11-30 "A question a well-defined question can settle goes to the
    researchers", 2026-11-30 "Any thread may change a tool (note 92 C4)";
  - the measured cases: [note 102](../../theory/102-open-problem-pick-law-objective.md), its
    [research note](../../theory/102-pick-law-resolution.md) and its row "102 → 102 res." in
    `docs/reviews/research-question-quality.md`; note 100 (§2 items 3 and 4) and its reviews 1, 2
    and 10 to 16; note 101 review 1; note 104 and its reviews 1 and 2; note 69 §4.
- **Method.**
  - §1 M1: I read each quotation of the answer against `102-pick-law-resolution.md` (lines 4, 18,
    24-25, 31, 122, 453) and the grading row (line 108). All are exact.
  - §1 M2: at `df70db8d` I listed every numbered theory note from 68 on whose text contains `A4`,
    and which of those contain `ask.py`; I listed `docs/ask-drafts/` and read each draft's stored
    steps and A4 verdict. I took every 2026-11-30 heading of `decisions.md` whose text contains
    `A4`. I read note 100 reviews 1, 2, 10, 12, 13, 14, 15 and 16 at the findings cited, and
    note 101 review 1 F1.
  - §4 and §5: I ran each rule's mechanism, as the note specifies it, by hand against `ask.py`'s
    parsers and against note 102's stored artefacts as rendered in the sent note.

## Question

Does the note follow the workflow-correction procedure's steps 1, 2 and 4 (measure, governing
text, mechanism with its residual) exactly; do its counts hold on main; and would each rule's
mechanism, as specified, have refused the defect it is derived from (§5)? The note claims:
- M1: five defects let note 102 through, each with the step that accepted it;
- M2: eight failing findings of note 100 reviews 10 to 16 are ones `ask.py` refuses;
- M3: note 104 shows the objective requirement works, so it needs no change;
- R1 to R5, each with a mechanism that guides and refuses and a stated residual;
- §5: under R1 to R4, "no part of 102 would have been sent".

## Verdict

Not accepted (F1 to F6 on the question; S1 to S3 minor).

## Findings on the question

**F1. §5's R1 derivation misstates the inputs and note 100. Rules 1 and 2 of note 69 §4 do not fix
literal equality: note 100 §2 item 3 adds "up to the production's declared port symmetries" from two
texts that were not rows of 102's input table. So 102's root defect (D1) is a missing input row, which
R1's mechanism cannot see, and R1 applied to 102 derives U_bind = 0 from an incomplete table.**

- §5 says: rule 1 and rule 2 "fix literal equality, from which A4 derives U_bind = 0. That is the
  derivation the 102 grading said A4 should have made, and the one note 100 then made." D1 says
  "The input rows already stated one" (the equality).
- Note 100 §2 item 3, the derivation the note cites, says otherwise: "Two such functions are equal
  when they agree at every port, up to the production's declared port symmetries: note 15 §7.10
  rule 3 gives each production 'a typed local template with ports, guard and symmetries', and
  note 38 §3 … says 'Use the declared port symmetries only'. Grade 4's port grammar has no symmetry
  field …, so that input is owed; it is not the identity group." At 463 of the 1,142 against-order
  fixed-port steps the swap keeps the result, so a declaration there would make U_bind = 1 (its
  Theorem 3 clause).
- Neither note 15 §7.10 rule 3 nor note 38 §3 is an input row of note 102. Its recorded search terms
  are "pick", "operand group", "gesture", "instrument", "binding", "convention", "careful teacher",
  "order": no "symmetr" or "equal". So by note 100's reading the equality was an open input (an A2
  exit), not a consequence of rows 1 and 2.
- R1's mechanism checks that each listed term's `quote` is a verbatim substring of an A2 row's
  `value`. Applied to 102, the author quotes `offers` and `verdict`, the check passes, and A4 takes
  "literal equality, U_bind = 0" by its second exit: a decision taken on the table that missed the
  defining text. The mechanism turns an unusable ask into a wrongly taken decision.
- The quote is also checked against the A2 row's `value`, which is Claude's paraphrase. 102's
  `offers` row reads "every legal binding of visible carriers to the type's ports". Note 69 §4
  rule 1 goes on: "A binding is legal when the template's pick and drop law and the ports' declared
  sorts allow it", which makes legality depend on the law under decision. The grading row says the
  researchers "worked from an excerpt and could not take it as authoritative". R1 checks quotes
  against that same excerpt.
- The same class recurs where M3 says the construction works: note 104 review 1 F1 fails note 104's
  A2 exit because adopted text that bears on the objective (decision 2026-11-24 "Rules for composed
  skill tests (theory/25)", note 25 C3, the resolution of 38 §3) "is not in the input table, not
  quoted, and not argued away". So the measured record has an A2 defect (the constraint search
  misses a defining text) in both 102 and 104. No rule of note 105 names it, and §1 does not
  measure it.
- **For a pass:** restate D1 and §5 against note 100 §2 item 3. Either make R1's quote the source's
  own text (the row's `source`), or state the paraphrase as residual. Measure the missing-row defect
  in 102 and 104, and name the step that let it through (A2's recorded search) with a mechanism or
  a residual.

**F2. M2's "eight failing findings … the tool would have refused" counts two that `ask.py` does not
refuse, and that the note itself says it cannot refuse. So R5's "Every defect M2 counts on note 100
is one the tool refuses" is false.**

- M2 lists under "not every option evaluated" reviews 13 F1, 14 F1, 15 F2 and 16 F2.
- 15 F2 and 16 F2 do not say an option was left unevaluated. Both say round 9 evaluated the five
  named readings and not "readings between them", a family inside the option set ("agreement at
  five points of a family that is not shown monotone does not cover the rest"; 16 F2 is the same).
- `ask.py` A1 takes options as strings, and A4 checks only `set(ev) == set(opts)`. An option string
  "readings between them" with any evaluation text passes. M2's own next bullet says so: "note
  100's 'readings between them' (review 15 F2) is the same defect within a family", one "the tool
  cannot refuse". Under R3 too, (b)'s coverage of a family is judgment (its residual).
- 13 F1 and 14 F1 hold as counted: round 8 evaluated two of five named readings, which A4's parser
  refuses. So the count is six (10 F1, 12 F2, 14 F2; 13 F1, 14 F1; 15 F3), and 15 F3 only under
  F3 below.
- **For a pass:** correct the count to what `ask.py` refuses, move 15 F2 and 16 F2 to the
  exhaustiveness bullet, and restate R5's "Why".

**F3. R5's mechanism refuses none of the cases it is derived from, and it does not refuse its own
rule's second sentence.**

- R5's refusal is in `decide.py add`: an entry whose text cites an A4 exit must name a draft whose
  stored verdict is that exit. It fires only when a decision is entered.
- Note 100's rounds 6 to 9 entered no decision (R5's residual says so). Note 104 ran
  `ask.py set pick-reading A4` and lost the draft, and it entered no decision either. So on both
  measured cases, the ones R5's "Why" names, the mechanism refuses nothing; their theory reviewers
  found the defects, which is the status quo.
- The decisions it would refuse (note 93's C6, note 92's C1, note 98's range exception) are not
  shown by §1 to be defective for lack of a draft. W1 asks for the defect measured before the change.
- R5's rule says "A tied option is never adopted by declaration" (from 15 F3). A decision whose
  draft's verdict is `infinite_or_tie` and whose text then declares one tied option passes the
  check, which compares only the verdict with the exit cited. The second sentence is guided only.
- How `decide.py` recognises "cites an A4 exit" is not stated. Note 98's decision says "The
  derivation decides (research-asks.md A4)", with no "exit".
- **For a pass:** put the refusal where the measured defects occur (for example where a note's
  status or text claims an A4 exit, or at the commit gate), or state the cases it misses as residual
  and narrow the "Why"; specify the recognition; say what refuses a declared tie, or call it residual.

**F4. R4's restart makes the status quo an option that does not run, recreating a defect M2
counts; it does not say which option when several beat the status quo; and its mechanism does not
give the guarantee the rule states.**

- **Not what runs.** A1: the status quo is "the option that runs now and keeps running if nothing is
  learned". R4: "restart at A1 with the better option as the status quo". Nothing in R4 lands that
  option first. Unless it is landed, the restarted record's status quo is not what runs: the defect of
  note 100 reviews 1 and 2 F1 ("§5's status quo is wrong for grade 4"), and of note 104 review 2 F3,
  which M2 counts. If it must be landed, R4 changes what runs before the ask is sent. On 102 that is
  option 2, the multiset law, which neither the answer nor note 100 supports. R4 should say which,
  and why that follows from §3 item 2.
- **Which option.** "The better option" is defined only when one option beats the status quo. With
  two (both members of the unseparated pair beating it), R4 gives no rule, and the choice between
  them is the pending decision itself.
- **The guarantee.** The rule ends "So the not-determined row maps to an option that A4 has not shown
  to be beaten". The mechanism refuses only an `unseparated` verdict whose pairs omit the status
  quo. Take three options S, 1, 2, unseparated pairs (S, 1) and (1, 2), and S beaten by 2. That is an
  ordinary A4 input. The check passes, and each unknown's not-determined row maps to S, which A4 has
  shown beaten. A4's artefact records no separated pairs or their direction, so the tool cannot see
  it.
- **For a pass:** say whether the better option is landed before the restart, and give the rule when
  more than one option beats the status quo. Either record separated comparisons in A4's artefact and
  refuse a status quo beaten in one, or narrow the stated guarantee to what the check does.

**F5. §5's "R3 refuses at A5" depends on a split of components that 102's own author did not make,
and R3 does not reach the defect D3 names: one local indicator choosing a whole law.**

- §5: "options 1 and 2 differ on the verdict of a same-result reordering and on the tie rule among
  admissible laws ('fewest acts'); U1 decides only the first." That holds only if the author lists
  the tie rule as a component. 102's own A4 says "Options 1 and 2 differ on one act class only: a pick
  of the trace step's carriers in another order where the production gives the same result." Under
  that split there is one component, U1 decides it, and R3(c) passes. R3's residual makes the split
  judgment, so §5 cannot assert the refusal.
- D3 as the grading states it is "one local indicator choosing a whole law": U1 is defined "at A3's
  mul.fact instance", and its outcome selects a law for every `ports` type. R3(c) compares the
  components on which the two options differ. It does not compare the unknown's domain with the scope
  of the component it decides. So with the one-component split, R3 passes the measured defect.
- So §5's "no part of 102 would have been sent" rests on R4 alone, mechanically. After R4's restart,
  a rebuilt U1 that quotes "act" from the `fidelity` row passes R1 to R3. By F1 it would return the
  same not-determined answer.
- **For a pass:** state §5 by what each mechanism refuses and what depends on the author's split.
  Add a mechanism that ties an unknown's domain to the scope of the components it decides, or state
  that as R3's residual and drop D3 from what R3 is derived from.

**F6. M3 cites note 104 as "the check that the objective requirement works", but both round-1
reviews of note 104, on main at the reviewed commit, fail exactly those exits.**

- M3: "run through `ask.py`, it stopped at A4's first exit, and the restarted decision stopped at A2
  because no objective has a source. So 'the objective is sourced' needs no change."
- Note 104 review 1 F1 fails the A2 exit: adopted text that ranks which wrong acts to offer was not in
  the input table (see F1). Note 104 review 2 F1 fails the A4 tie: it is measured under rule 8's law,
  while rule 11 ranks by the ranking e, whose binding count is open in note 99, so it is "an A2 stop,
  not A4's tie". Both files are ancestors of `95931b49`.
- A note failed on its A2 and A4 exits does not show those steps work. It is measurement for §1 of
  the kind M2 collects.
- **For a pass:** drop M3's conclusion or restate it after note 104 passes, and enter note 104's
  failed exits in M2 (they bear on F1's missing-row defect).

## Side findings (minor)

**S1. "Asks already sent (41–49, 102)".** 43, 46 and 47 are not asks, and 45 was withdrawn (theory
index). Name them: 41, 42, 44, 48, 49 and 102 answered, and 45 withdrawn.

**S2. `check_ask.py` is not in §6's list.** R2 says an indicator "has no numeric cut" and its cut "is
fixed by the tool". `check_ask.py` (run by `send`) requires every unknown to have "a definition, a cut
and the cut's derivation", and research-asks.md A5 says a cut "is derived from A4's comparison". Say
whether `check_ask.py`, its tests and A5's cut text change, and if they do, add them to the kernel
files the decision licenses.

**S3. "Reviews 1 and 2 F1 found a further status quo that was not what ran".** The sentence follows
a list of note 100's reviews, and these are note 100's reviews 1 and 2, but note 104 review 2 F3 is
the same defect. Name the note, and count note 104's too.

## What holds

- Every quotation in M1 is exact (the research note's lines 4, 18, 24-25, 31, 122, 453; the grading
  row). D1 to D5 describe the sent note 102 correctly, and each "step that accepted it" matches
  `ask.py`: free-text A5 definitions and `below`/`above`, string options, A6 mapping not-determined
  to the status quo whatever the pair.
- M2's trail counts reproduce at `df70db8d`. There are 18 numbered notes from 68 that contain `A4`,
  and 6 of them mention `ask.py` (68, 80, 81, 92, 99, 104). There are five drafts: three end at A4
  with `infinite_or_tie` (`carrier-per-act`, `lesson-refusal-cap`, `regime-l-terminal-value`), and
  two (`carry-learning-cost`, `puzzle-set-standard`) stop at A1, all with string options.
  `pick-reading.json` is not on main. The three 2026-11-30 decisions cite A4 and no draft.
- `ask.py` refuses a status quo outside the options (A1), evaluations not covering the listed
  options (A4), and has no declaration exit. Note 100 reviews 10 F1, 12 F2 and 14 F2 (status quo),
  13 F1 and 14 F1 (named options left unevaluated) and 15 F3 (tie adopted by declaration) say what M2
  says they say. Note 101 review 1 F1's quotation is exact.
- Note 102 is the only ask numbered 54 or above.
- R2's form gives exhaustive and exclusive cells by construction, and its residual is right as
  stated. R4's mechanism does refuse note 102 as sent: its unseparated pair (options 1 and 2) omits S.
- §3's citations are the standard ones for the clarity test, the value of information and strategy
  tables, and the note says which was read from a summary.
