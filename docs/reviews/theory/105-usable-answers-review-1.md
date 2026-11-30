# Theory review 1 of note 105: what makes every answer to a research ask usable (round 1, reader A)

- **Reviewer:** thread "Review note 105 round 1 (reviewer A)", reader A of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 1, the first review of note 105 (reviews are
  numbered per note; reader A takes the odd number). Reader B of this round, working in parallel,
  takes 2.
- **Not read:** reader B's review. None was on main when I started or when I wrote this
  (`origin/main` at `a65a04e`). It landed while I committed; I recorded mine without reading it.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) at `95931b49` (unchanged at
  `a65a04e`).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 and `procedure/ask.py` (the parsers the rules amend);
  - `docs/workflow-correction.md` W1 to W11 (W1 measure first, W2/W6 guide and refuse, W9 residual);
  - CLAUDE.md rules 2, 11, 12, 13, 14; decisions 2026-11-26 "Research asks are constructed, not
    checked" and 2026-11-30 "A question a well-defined question can settle goes to the
    researchers";
  - the measured cases: [note 102](../../theory/102-open-problem-pick-law-objective.md), its
    [answer](../../theory/102-pick-law-resolution.md) and its row in
    `docs/reviews/research-question-quality.md`; note 100 reviews 1, 2 and 10 to 16; note 101
    review 1; note 104 and its reviews 1 and 2; note 69 §4.
- **Method:** I reproduced §1's trail counts and the figures below with
  [`105-usable-answers-review-1-check.py`](105-usable-answers-review-1-check.py) (same directory;
  run as its docstring says; reads git objects only). For each rule I ran the measured defect
  through the rule's stated mechanism by hand, taking the author's choices as note 102's and note
  100's authors made them on the record.

## Question

Do §1's measurements hold on main, and would each rule's mechanism actually have refused the
measured defect it is derived from (§5), as W2 and W6 require of a workflow change? Are the
residuals (W9) complete?

## Verdict

Not accepted (F1 to F5 on the question; S1 to S3 are minor and side).

## Findings on the question

**F1. M2's "eight failing findings" the tool would have refused includes four it would not
refuse, two of which the note itself says, three lines later, the tool cannot refuse. R5's "Why"
rests on the count.**

- M2 lists, as defects "the tool would have refused": status quo not among the options (reviews
  10 F1, 12 F2, 14 F2); not every option evaluated (13 F1, 14 F1, 15 F2, 16 F2); a tie adopted by
  declaration (15 F3). "That is eight failing findings".
- **15 F2 and 16 F2** are both "readings between them": the option set is a family and the A4
  test evaluates five points of it. M2's next bullet says: "The tool cannot refuse this, since it
  only sees the options listed; note 100's 'readings between them' (review 15 F2) is the same
  defect within a family." ask.py's A4 check is `set(ev) == set(opts)` on A1's strings. A family
  listed as one string gets one evaluation text, which the parser cannot read.
- **14 F1** is "The A4 step does not compare what it says it compares": (H⁻) and (H) are not the
  ends that differ most, so agreement between them shows nothing. That is a false evaluation, not
  a missing one. The parser accepts any `value` text.
- **12 F2** is a misreading of note 38 §3 ("Nothing in §3 says 'not a refusal'"). Its status-quo
  consequence is conditional ("Then review 10 F1's malformed A1 record returns"). No parser sees a
  misreading.
- What the A1 and A4 parsers do refuse on the record: 10 F1 (status quo not an option), 13 F1's
  second part (the same), 14 F2 (the same), and 15 F3 (no declaration exit). Four findings, three
  of them one defect.
- **Consequence for R5.** R5's "Why" says: "Every defect M2 counts on note 100 is one the tool
  refuses." Half are not. Note 104, the one run made with the tool, shows the same: both of its
  round-1 reviews found its status quo is not what runs (review 1 F3, review 2 F3), and review 2
  F1 found the A4 tie measured under the wrong e. ask.py was in use and accepted all three.
- **For a pass:** recount M2 by what each parser refuses, and state R5's benefit at that size.
  List the defect kinds the tool does not refuse (a false evaluation, a family of options, a
  misread source, a status quo that is not what runs) in R5's residual, with 104's recurrences.

**F2. M3's evidence that "the objective is sourced" needs no change is note 104's two exits, and
both round-1 reviews of note 104 failed those exits. Both reviews were on main at the reviewed
commit.**

- M3: "Note 104 is the check that the objective requirement works: run through `ask.py`, it
  stopped at A4's first exit, and the restarted decision stopped at A2 because no objective has a
  source."
- Review 1 of note 104, F1: the A2 exit's "no sourced objective" misses adopted text that bears on
  the objective (decision 2026-11-24 "Rules for composed skill tests", note 25 C3, the resolution of
  38 §3, brainstorm 08 §5 rubric 3), none quoted or argued away.
- Review 2 of note 104, F1: the tie is measured under rule 8's law, but rule 11 ranks by the
  ranking e, which is open in note 99. So the construction stops at A2 on an open input, not at
  A4's tie.
- So the record shows the A2 exit taken where a source existed. That is a hand-run defect of the
  kind M2 counts. A2's parser sees only the sources an author lists, so it cannot refuse a missed
  one. M3 counts it as a success.
- The note says it counts at `df70db8d`, before both reviews. Its commit (`242230b`) comes after
  them (`57e395b`, `4d05da2`), so the stale reading is in the reviewed text.
- **For a pass:** drop M3's first sentence or restate it from note 104's outcome. Measure the
  false A2 exit with M2's defects, and say whether a rule covers it or it is residual.

**F3. Of R1 to R4, only R4's mechanism refuses a measured defect of note 102. R1, R2 and R3 refuse
it only if the author makes the very judgment whose absence was the defect. §5's "no part of 102
would have been sent" holds through R4 alone. After R4's restart, D1 to D3 can be sent again
unchanged.**

- **R1 and D1.** The mechanism refuses an unknown with no `terms`, and a quote that is not a
  verbatim substring of an A2 row's `value`. Note 102's author would pass it:
  - The input table already held both rows. The `offers` row has "every legal binding of visible
    carriers to the type's ports". The `verdict` row has "equal an enabled step of a method still
    alive".
  - Note 102's A4 records an attempt to use them: "T1 … can be read either way … Nothing in note
    38, note 69 or note 15 says whether a same-result reordering is the same step". That is the
    "recorded attempt" R1 accepts.
  - The author lists `act` with the `verdict` quote and `binding` with the `offers` quote, and the
    tool accepts. The answer shows the quoted rows did not settle the matter for an outside reader
    either. Its §1 says the excerpt "does not establish which interpretation of step-input equality
    is authoritative", although those rows were in front of the researcher.
  - R1's residual names this ("cannot tell … whether the quoted text fixes the meaning"). But then
    §5's "R1 makes the author quote … from which A4 derives U_bind = 0" is guidance. D1, which M1
    calls "the root", is left to judgment, as it was under the 2026-11-30 A4 amendment.
- **R2 and D2.** The cells are generated as P and ¬P, but P is author text. Take 102's own
  phrasing as the proposition: P = "the reordered pick is a different act that the item must
  treat as another method".
  - The terms `act` and `method` can be quoted from the `verdict` row, so R1 passes it.
  - The cells are now exhaustive, but ¬P is not "the step's own act". A6 maps ¬P to option 2
    anyway.
  - The answer's objection, "an additional assertion, not the logical negation", moves from the
    cell to A6's mapping, which nothing checks.
  - R2's "Residual. None in form" is true of the cell's form only. The residual it omits is
    whether each option an outcome selects follows from P or from ¬P, which is the defect D2
    measured.
- **R3 and D3.** The components are the author's. 102's decision record states the decision as
  "the criterion by which … translate chooses the pick law", and its options are whole criteria.
  - An author who lists one component, `criterion`, with the five criteria as its values, sets
    every option and gives every pair a single differing component. U1 then `decides: [criterion]`,
    and (c) passes.
  - §5's "R3 refuses at A5" assumes the split into "verdict on a same-result reordering" and "tie
    rule". The defect was that the author did not see that split. R3's residual ("whether the
    components are the right split") names this, but §5 counts R3 as a refusal.
- **R4** does refuse 102 as built: its A4 left (1, 2) unseparated with S in neither pair. The
  author must then take "S is dominated by option 2" as a decision and restart with option 2 as
  the status quo. At that point the restarted ask can carry U1, the criterion options and the
  indicator through R1 to R3 as shown above.
- **For a pass:** in §5, for each rule, say whether its mechanism refuses the 102 defect or only
  prompts for it. Change "no part of 102 would have been sent" to what the mechanisms establish.
  Add to R2's residual whether an outcome's selected option follows from P or ¬P. If the note
  holds that D1 to D3 need refusal and not prompting (W6), find a mechanism that refuses them, or
  say that none exists and that they stay with the reviewers and the grading.

**F4. R4's rule and its mechanism cover one case of "the status quo is beaten", and its claimed
consequence does not follow. Its decision step is not one A4 has, and R5's check cannot record
it.**

- **Consequence not shown.** R4 concludes: "So the not-determined row maps to an option that A4
  has not shown to be beaten."
  - The parser only refuses an `unseparated` verdict whose pairs omit the status quo. Take options
    S, 2 and 3, with 2 beating S on every reading (separated), S against 3 unseparated, and 2
    against 3 unseparated. R4 passes, and the not-determined rows map to a beaten S. U(S, 3)'s
    sides can even select S.
  - ask.py's A4 artefact records only the unseparated pairs, not who wins a separated comparison
    (check script: no direction is recorded). So the tool cannot see dominance in general.
- **Case missed.** "If … none of them involves the status quo, A4 has separated the status quo
  out: it is worse than some option on every reading." If S beats every other option on every
  reading, S is also in no unseparated pair. Then the derivation decides S (A4's second exit), and
  the remaining pairs do not matter. The rule's text and the tool's message both misdescribe this
  case.
- **Exit and record.** "Take that decision now, by A4's second exit for that comparison":
  - A4's second exit is "The derivation separates the options. Decide". It is an exit for the whole
    decision, and ask.py's verdict is one per draft. So R4 adds a partial-decision exit, which
    should be stated as an amendment.
  - R5's `decide.py` check needs "a `docs/ask-drafts/<slug>.json` whose stored A4 verdict is that
    exit". R4's partial decision sits in a draft whose verdict is `unseparated`, so R5 would refuse
    the decision that R4 requires.
- **§3 item 2 against R4.** §3 item 2 says the act on no information is "the best one available
  before the answer, not whichever runs". R4 asks only for an option not shown beaten. If the
  weaker rule is meant (for example, because no prior over options has a source), argue it.
  Otherwise give the gap as residual.
- **For a pass:**
  - Give the A4 artefact the separated comparisons with their winner, and refuse a status quo
    beaten by any option, whether or not it appears in an unseparated pair.
  - Handle the "S beats every option" case as the second exit.
  - State the partial-decision exit as an amendment of A4, and make R5's stored record able to
    show it.

**F5. R5's trigger depends on wording. On the record it misses half of the 2026-11-30 decisions
taken by derivation, and it does not cover A2 exits, whose artefact ask.py discards.**

- R5's mechanism: `decide.py add` refuses "an entry whose text cites an A4 exit of
  `research-asks.md`".
- On 2026-11-30 five entries were taken by derivation (check script). Two of them cite no A4 in
  their text:
  - "Recurring defect kinds stay with review … (note 94 §2, note 92 C3)";
  - "Two independent reviewers … (note 96, note 92 C2)".
  Their notes ran A4 by hand (note 94 "A4 reached for both decisions"; note 96 "§3. Derivation
  (A4)" and "by A6 an undetermined comparison keeps" the status quo). Neither note mentions
  `ask.py`, and neither has a draft. R5 would not see either decision.
- Note 98's entry says "The derivation decides (research-asks.md A4)", without the word "exit". The
  note does not say what pattern the trigger matches.
- **A2 exits.** ask.py's A2 branch exits without saving (check script: no `save(` before its
  exit), unlike A4's. So an A2 exit leaves a draft that stops at A1:
  - `puzzle-set-standard.json` is a case. Note 95's status calls it "the A2 exit of the ask draft",
    and a 2026-11-30 decision governs it.
  - `coin-incentive-strength.json` is cited by decisions.md and notes 82 and 85, and is in no
    commit.
  - M2 counts the first as "stopped at A1". R5 keeps drafts only at A4 exits, so decisions taken
    on an A2 exit, which note 105 itself calls "Claude's research", keep no trail.
- R5's residual names only "a note that claims an A4 exit and never enters a decision".
- **For a pass:**
  - Key the trigger on the decision having been taken by derivation, with a field `decide.py`
    asks for, not on wording.
  - Extend the kept draft to A2 exits.
  - Add both cases to M2's trail count and to R5's residual.

## Checked (holds)

- **M2's trail counts reproduce at `df70db8d`.**
  - 18 numbered notes from 68 on contain "A4". Of these, 6 mention `ask.py`: 68, 80, 81, 92, 99
    and 104.
  - Five drafts: three at A4's `infinite_or_tie` (`carrier-per-act`, `lesson-refusal-cap`,
    `regime-l-terminal-value`) and two at A1.
  - Three 2026-11-30 decisions cite an A4 exit (notes 93, 92 C1 and 98), and none cites a draft.
  - `pick-reading.json` is not on main.
- **M1's table matches the sources.**
  - D1 to D5 match 102's text: options, A4 derivation, U1's definition and cells, and the
    not-determined row mapped to S.
  - They match the answer's quoted phrases (§1: "additional assertion, not the logical
    negation"; the conditional table with U_bind 0 or 1).
  - They match the grading row: the three unestablished eliminations, and "the input table
    already held the text".
  - The quoted rules of note 69 §4 are verbatim.
- **"Reviews 1 and 2 F1"** (note 100) both find the status quo stated is not what runs. **Note
  101 review 1 F1** is quoted exactly.
- **M3's A6 claim** holds: ask.py refuses an unknown whose two sides select the same option.
- **§3's citations** are the standard ones: Howard 1966 and 1988, Raiffa and Schlaifer 1961, and
  Clemen and Reilly ch. 3. The note says plainly that item 1 was read from a summary.
- **R2's construction of the cells** does remove free text from the outcome cells. That part of
  D2 (non-exhaustive cells) is refused by construction (but see F3 for the mapping).
- **R3's equality and coverage checks** (every component set, no duplicate settings, status quo
  an option) are decidable and fit rule 12.
- **§6's migration** fits ask.py: parsers run only on `set`, so stored drafts stay as records.

## Minor (side)

- **S1.** §6: "Asks already sent (41–49, 102)". The asks on main are 02 to 49 (21 notes; 46 and
  47 are not asks) and 102. The conclusion holds: they are frozen.
- **S2.** R3(c)'s "or is a second comparison with its own unknown" does not fit the construction.
  A5 takes exactly one unknown per unseparated pair. A6 maps each side of an unknown to one option
  of its pair, so two unknowns on one pair cannot each select an option. Only "split the options"
  (adding the mixed settings as options) fits. Say which one is meant.
- **S3.** R1's quotes are checked against the A2 row's `value`, which the author writes and may
  paraphrase. The grading of 102 says the researchers "worked from an excerpt". Checking the quote
  against the cited source's text, where the source is a file, would close that gap. Otherwise,
  give the gap in R1's residual.

## Handed on

None. Every finding is on the note's text.
