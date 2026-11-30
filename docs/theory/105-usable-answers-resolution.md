# 105. What makes every answer to a research ask usable

**Status:** research (Claude, 2026-11-30); in progress, awaiting its first review round. Proposes R1–R5. Governs: the research-ask construction (docs/research-asks.md A1, A4, A5, A6) and procedure/ask.py; decisions taken by A4's exits. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Anthony, 2026-11-30 16:46 UTC: "There do need to be clearer standards for judging external research questions to ensure that the question is well constructed enough to guarantee that a resolution is actually useful." The decision of the same day ("A question a well-defined question can settle goes to the researchers") sends a decision to the researchers when "a well-defined question can clear it up", and leaves "well-defined" to [`research-asks.md`](../research-asks.md). The one ask that construction has sent since it existed, [note 102](102-open-problem-pick-law-objective.md), came back not determined, and the grading amended A4 for one of its causes. This note measures what else let 102 through, and what went wrong where the construction's first four steps were run inside Claude's own notes, and derives the steps that rule those failures out.

The workflow-correction procedure ([`workflow-correction.md`](../workflow-correction.md)) governs the change: measure first (W1), name the governing text, choose a mechanism that guides and refuses (W2, W6), state the residual (W9), migrate (W10). This note does steps 1, 2 and 4 of that procedure. Steps 5 to 8 follow its review.

## 1. Measurement (W1)

### M1. Note 102, the only ask the construction has sent

Read from [the ask](102-open-problem-pick-law-objective.md), [its answer](102-pick-law-resolution.md) and its row "102 → 102 res." in [the question-quality review](../reviews/research-question-quality.md). Five defects, each with the step of `ask.py` that accepted it:

| | What the ask did | What the answer said | Step that accepted it |
|---|---|---|---|
| D1 | U1 asked whether a reordered pick "is the step's own act". Whether it is depends on which equality of step inputs is declared. The input rows already stated one (note 69 §4 rule 1 binds carriers to ports; rule 2 compares by equality), but nothing made the author quote it | "These are different specifications"; the selection "requires an authoritative equality/domain clause" (§1, §10). U_bind = 0 under literal equality, 1 under a declared symmetry quotient | A5 accepts any definition text. The 2026-11-30 A4 amendment asks for the quotation, but in prose only |
| D2 | The indicator's values were "the step's own act (1)" and "a different act that the item must treat as another method (0)". The outcome cells were free text: "the reordered pick is a different act (another method), so the law keeps order everywhere" | "‘Must treat as another method’ is an additional assertion, not the logical negation of ‘same step input’ … the proposed two cases are not exhaustive" (§1) | A5's `below` and `above` are free text, rendered as the outcome cells |
| D3 | The compared options were criteria with consequences attached ("… among those, the law with the fewest acts (so H in grade 4)"). U1, a local fact at `mul.fact`, was mapped to the whole of each option | Theorem 1 "does not establish that H is the uniquely admissible law … or that H minimizes the number of acts" (§3). The grading lists "one local indicator choosing a whole law" as not established | A1 takes options as strings; A6 accepts any option of the pair on each side |
| D4 | A4 wrote that the status quo (S) "is dominated by option 2", then left only options 1 and 2 unseparated. The not-determined row still mapped to S | "Retaining S under that row is a prescribed fallback, not a proof that S is optimal or faithful" (§1) | A4 does not look at whether the status quo is in an unseparated pair; A6 maps not-determined to it regardless |
| D5 | A4 excluded "evidence first" by timing alone, and S by a dominance that a set decoder can break | The grading: "three of the derivation's eliminations were not established" | Judgment; no step can decide it (§4, residual) |

D1 is the root. A question whose value turns on a definition cannot be answered by anyone who accepts the inputs, because the inputs either fix the definition (then the value is derivable and A4 should derive it) or they do not (then the definition is an open input, and A2's exit applies). Either way every correct answer lands in "not determined", which is what happened.

### M2. The construction run by hand inside Claude's notes

The decision "A question a well-defined question can settle goes to the researchers" tells Claude to "derive what can be derived (A4)". Notes that take a decision by A4's exits ran A1 to A4 mostly by hand. Counted on main at df70db8d:

- **Trail.** Of the 18 numbered notes from 68 on that cite A4, 6 mention `ask.py` (68, 80, 81, 92, 99, 104), and 5 drafts are stored in `docs/ask-drafts/`: three at A4's first exit (`carrier-per-act`, `lesson-refusal-cap`, `regime-l-terminal-value`) and two stopped at A1. The three 2026-11-30 decisions whose text cites an A4 exit of `research-asks.md` (note 93's C6, note 92's C1, note 98's range exception) cite no draft. Note 104 ran `ask.py set pick-reading A4`, and the draft `pick-reading.json` is not on main.
- **Defects the tool would have refused.** Note 100's reviews found, against the hand-run steps:
  - status quo not among the options (A1): reviews 10 F1, 12 F2, 14 F2;
  - not every option evaluated (A4, "one part per option"): reviews 13 F1, 14 F1, 15 F2, 16 F2;
  - a tied option adopted by declaration, an exit A4 does not have: review 15 F3.

  `ask.py`'s A1 parser refuses a status quo not among the options, its A4 parser refuses evaluations that do not cover every option, and it has no declaration exit. That is eight failing findings across reviews 10 to 16, the defect review 14 F2 calls the same "of review 10 F1 and review 12 F2". Reviews 1 and 2 F1 found a further status quo that was not what ran, which no tool can see.
- **Exhaustiveness.** Note 101 review 1 F1: "The derivation does not separate the options … an unlisted option meets 7(a) with fewer cells." The tool cannot refuse this, since it only sees the options listed; note 100's "readings between them" (review 15 F2) is the same defect within a family.

### M3. What already holds

Note 104 is the check that the objective requirement works: run through `ask.py`, it stopped at A4's first exit, and the restarted decision stopped at A2 because no objective has a source. So "the objective is sourced" needs no change. A6 already refuses an unknown both of whose sides select the same option.

## 2. Governing texts

- [`research-asks.md`](../research-asks.md): the construction A1–A9, and A9, "amend the step in this file … Do not add a check to catch the symptom".
- Decision 2026-11-30 "A question a well-defined question can settle goes to the researchers": the ask is the route only for a *well-defined* question.
- CLAUDE.md rule 11 and decision 2026-11-26 "Research asks are constructed, not checked"; rule 12 (construct, don't check) and note 56.
- [`workflow-correction.md`](../workflow-correction.md) W1–W11; decision 2026-11-30 "Any thread may change a tool (note 92 C4)".

None of these says what makes a question well-defined beyond the steps, or what an outcome cell may contain. That is the gap.

## 3. What decision analysis already says

The construction is a value-of-information calculation: an ask is a chance node (the answer) placed before a decision node (the options). Three standard results apply directly.

1. **The clarity test.** A quantity or event is well defined when a clairvoyant, who knows every fact and measurable quantity but has no judgment, could state its value without asking a clarifying question (Howard, "Decision Analysis: Practice and Promise", *Management Science* 34(6), 1988, 679–695; discussed in Morgan and Henrion, *Uncertainty*, 1990, p. 50). A quantity that turns on a definition the inputs do not fix fails the test: the clairvoyant would have to ask which definition. That is note 102's answer, nearly word for word.
2. **Information is worth something only if some outcome changes the act.** The expected value of an observation is the expected gain of acting on it over acting without it (Howard, "Information Value Theory", *IEEE Trans. Systems Science and Cybernetics* 2(1), 1966, 22–26; Raiffa and Schlaifer, *Applied Statistical Decision Theory*, 1961). If every outcome leads to the act already taken, or the outcome cannot occur, the value is zero. The act taken on no information is the best one available before the answer, not whichever runs.
3. **A chance node's branches are mutually exclusive and collectively exhaustive**, and a decision node's alternatives are mutually exclusive and cover the choices (any decision-tree text, for example Clemen and Reilly, *Making Hard Decisions*, ch. 3). Where a decision has several parts, the alternatives are the rows of a strategy table: one setting of each part (Howard 1988 describes decision hierarchies and strategy tables as framing tools).

Item 1 was read from a summary of Howard 1988. Items 2 and 3 are the textbook statements; the argument below uses only their content, which is elementary and is restated where it is used.

## 4. Rules

Each rule names the step it amends, why, what in `ask.py` guides and refuses (W2, W6), and what stays with judgment (W9).

### R1. The unknown is a fact fixed by the inputs (A5; from D1 and the clarity test)

**Rule.** Each unknown is a quantity or proposition on A3's domain whose value the A2 input rows fix: anyone who accepts every row gets the same value. For each term in the definition whose meaning could change the value (an act, a binding, a step, a method, an equality, a cost), the unknown quotes the input row that defines it. If no row defines such a term, its definition is a pending decision: A2's exit, not a question. If the rows fix the terms, the value is a consequence of them, and A4 must try to derive it first; the ask goes only when the derivation is beyond what Claude can do (the comparison stays unseparated after a recorded attempt).

**Why.** An unknown that fails the clarity test has "not determined" as every correct answer, so by §3 item 2 the ask is worth nothing. The 2026-11-30 A4 amendment states the quoting duty in prose, and 102 shows prose was not enough (W2).

**Mechanism.** A5's unknown gains `terms`: a list of `{term, input, quote}`. The parser refuses a term whose `input` is not an A2 name, or whose `quote` is not a verbatim substring of that input's `value`, and refuses an unknown with no terms. Indicators get their own form (R2), whose `proposition` must use each listed term.

**Residual.** The tool checks that each quoted term is defined by a row. It cannot tell whether the author listed every term that changes the value, or whether the quoted text fixes the meaning. The reviewers of a note built on the ask, and the grading after the answer, catch that.

### R2. The outcome cells are the complements the cut makes (A5, A6; from D2 and §3 item 3)

**Rule.** An unknown's outcome cells are generated from its definition and cut, and say nothing else. A quantity has the cells "U < c", "U ≥ c" (or "U ≤ c", "U > c": the author states which side holds the cut) and "not determined". An indicator names one proposition P and has the cells "P holds", "P does not hold" and "not determined"; it has no numeric cut. Consequences ("so the law keeps order everywhere") belong in A6's action and its derivation, not in the cell.

**Why.** The answer is a chance node. Its branches must be exhaustive and exclusive so that every answer lands in exactly one row (Q10, Q18). A free-text side that adds a claim makes the two sides fail to cover the space, which is what the answer to 102 found.

**Mechanism.** `below` and `above` leave A5's artefact. A quantity unknown gives `at_cut: below|above`; an indicator gives `kind: "indicator"` and `proposition`, and its cut is fixed by the tool. `render` writes the cells and the question from these.

**Residual.** None in form: no author text reaches a cell except the definition or the proposition, which R1 ties to the inputs.

### R3. Options are settings of what lands, and an unknown decides only where its options differ (A1, A5; from D3, M2's exhaustiveness and §3 item 3)

**Rule.**
- (a) A1 lists the decision's **components**: the separate things that land (a law's verdict on one act class, its domain at variadic ports, a tie rule). Each option is one setting of every component, as in a strategy table. An option's text is that setting, with no reason or consequence attached.
- (b) For each component, A1 states the values the landing place can take, and every value is covered by an option or excluded with a source. A family of options names its parameter and range, and A4 evaluates it over the whole range (a monotonicity argument counts as an evaluation).
- (c) Each unknown names the components it decides. The two options it compares must differ on exactly those components. If they differ elsewhere too, the other difference is either settled by A4 (split the options) or is a second comparison with its own unknown.

**Why.** An outcome selects an option, so every part of the option must follow from the outcome's value. When two options differ on parts the unknown does not measure, the outcome decides those parts by assertion; that is 102's local indicator choosing a whole law. An unlisted option makes A4's "separated" exit false (note 101 review 1 F1).

**Mechanism.** A1's artefact gains `components` (each with `name` and `values`, a list or a stated family) and each option becomes `{label, setting: {component: value}}`. The parser refuses an option that does not set every component, a value not among the component's listed values, two options with the same setting, and a status quo that is not an option. A5's unknown gains `decides`; the parser refuses a pair whose settings differ on any component not named, or agree on one that is named.

**Residual.** Whether the components are the right split, whether a value hides two settings, and whether (b)'s coverage is complete are judgment. The tool makes the split visible and enforces that an unknown answers for every component its pair differs on.

### R4. The not-determined row lands on an option still in contention (A4, A6; from D4 and §3 item 2)

**Rule.** If A4 leaves some comparisons unseparated but none of them involves the status quo, A4 has separated the status quo out: it is worse than some option on every reading. Take that decision now, by A4's second exit for that comparison, and restart at A1 with the better option as the status quo. Only then build unknowns. So the not-determined row maps to an option that A4 has not shown to be beaten.

**Why.** The not-determined row is the act on no new information (§3 item 2). An option A4 has shown dominated is never that act. Keeping it there leaves the project running a choice its own derivation rejects, for as long as the answer is partial. In 102 that was S, which the grading then found was not dominated after all (D5): the rule would have made the author stand by the dominance claim before sending, and the claim would have been reviewed as a decision.

**Mechanism.** A4's parser refuses an `unseparated` verdict whose pairs do not include A1's status quo, with the message above.

**Residual.** Whether A4's dominance claim is right (D5). That is a decision taken by A4's second exit, and it is reviewed as one.

### R5. A decision taken at A4 is taken through the tool (A4's exits; from M2)

**Rule.** When a note or a decision rests on an A4 exit ("the derivation decides", or "the objective does not rank"), A1 to A4 are stored with `ask.py` and the draft is committed with the note. The decision entry cites the draft's path. A tied option is never adopted by declaration: a tie is A4's first exit.

**Why.** Every defect M2 counts on note 100 is one the tool refuses. A tool not on the path does not help (W3). Note 104 used the tool and lost the trail because the draft was not committed.

**Mechanism.** On an exit, `ask.py set` keeps the draft and prints that it is to be committed and cited. `decide.py add` refuses an entry whose text cites an A4 exit of `research-asks.md` unless it names a `docs/ask-drafts/<slug>.json` whose stored A4 verdict is that exit.

**Residual.** A note that claims an A4 exit and never enters a decision (note 100's rounds did that). Its theory reviewers catch it; this note asks the coordinator to put "an A4 exit claimed without a stored draft" in the reviewer brief.

## 5. What the rules would have done to note 102

Rebuilt in the new form (the test suite will carry it as a regression):

- R4 refuses at A4: the unseparated pair is options 1 and 2, and the status quo S is in neither. The author must either take "S is dominated by option 2" as a decision (where D5's flaw would be reviewed) or withdraw it.
- R3 refuses at A5: options 1 and 2 differ on the verdict of a same-result reordering and on the tie rule among admissible laws ("fewest acts"); U1 decides only the first.
- R1 makes the author quote the rows that define "act" and "binding". Rule 1 ("every legal binding of visible carriers to the type's ports") and rule 2 ("equal an enabled step of a method still alive") fix literal equality, from which A4 derives U_bind = 0. That is the derivation the 102 grading said A4 should have made, and the one note 100 then made.
- R2 removes "so the law keeps order everywhere" and "another method" from the cells.

So no part of 102 would have been sent.

## 6. Migration (W10)

- `docs/ask-drafts/`: three drafts end at A4's first exit and need no rebuild; their A1 options are strings. Two stop at A1. The new A1 parser runs only when a step is set, so the stored drafts stay as records; a draft resumed from A1 is set again in the new form.
- Note 104's decision restarts at A1 under these rules.
- Asks already sent (41–49, 102) are answered and frozen (A8); nothing changes in them.
- `research-asks.md` gets the rules in A1, A4, A5, A6, rows in "How the construction meets the history" for D1–D4 and M2, and entries in the property table. `ask.py`, its tests, `decide.py` and its tests are kernel files: a decision naming them on its **Licenses:** line and blessings, per rule 13.

## 7. What is decided here, and what is not

This note proposes R1–R5. It is reviewed by two independent reviewers (decision 2026-11-30 "Two independent reviewers read each review round of a theory note"). When a round passes, a decision adopts the rules and licenses the files, and the tools change in the same commit as the text. The grade of the change goes in `reviews/workflow-changes.md` after the next ask is built (W11).
