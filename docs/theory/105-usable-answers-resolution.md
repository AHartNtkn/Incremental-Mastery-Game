# 105. What makes every answer to a research ask usable

**Status:** research (Claude, 2026-11-30); in progress. Round 10 (method (b), R6 rederived for reviews 17 and 18; its held case points at note 109). Proposes R1–R8. Governs: the research-ask construction (docs/research-asks.md A1, A2, A4, A5, A6, A7, A8, A9), procedure/ask.py, procedure/check_ask.py, and CLAUDE.md's table "Find what governs your task". Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Anthony, 2026-11-30 16:46 UTC: "There do need to be clearer standards for judging external research questions to ensure that the question is well constructed enough to guarantee that a resolution is actually useful." The decision of the same day ("A question a well-defined question can settle goes to the researchers") sends a decision to the researchers when "a well-defined question can clear it up", and leaves "well-defined" to [`research-asks.md`](../research-asks.md). The one ask that construction has sent, [note 102](102-open-problem-pick-law-objective.md), came back not determined. Notes 100 and 104 then ran the construction's first steps for the same decision and failed review on them repeatedly. This note measures what let those failures through, and derives which steps can be made to refuse them and which can only be caught by a reader.

The workflow-correction procedure ([`workflow-correction.md`](../workflow-correction.md)) governs the change: measure first (W1), name the governing text, choose a mechanism that guides and refuses (W2, W6), state the residual (W9), migrate (W10). This note does steps 1, 2 and 4 of that procedure. Steps 5 to 8 follow its review.

## 1. Measurement (W1)

Counted on main at `95931b49` unless stated. Each defect is classed by what it is, then by whether `ask.py` as it stands refuses it.

### M1. Note 102, the one ask the construction has sent

Read from [the ask](102-open-problem-pick-law-objective.md), [its answer](102-pick-law-resolution.md), its row "102 → 102 res." in [the question-quality review](../reviews/research-question-quality.md), and note 100 §2 item 3.

| | Defect | Evidence | What accepted it |
|---|---|---|---|
| D1 | **A governing text was missing from the input table.** U1 asked whether a reordered pick "is the step's own act". Note 100 §2 item 3 later derived that two bindings are equal "up to the production's declared port symmetries", from note 15 §7.10 rule 3 ("a typed local template with ports, guard and symmetries") and note 38 §3 ("Use the declared port symmetries only"). Neither text was an input row. The search terms held no "symmetr" or "equal" | The answer: "These are different specifications"; selecting a convention "requires an authoritative equality/domain clause" (§1, §10). U_bind = 0 under literal equality, 1 under a declared symmetry quotient | A2 records whatever search the author made; nothing names the texts that govern the landing place |
| D1′ | **Rows were the author's paraphrase.** The `offers` row stops at "every legal binding of visible carriers to the type's ports"; note 69 §4 rule 1 goes on, "A binding is legal when the template's pick and drop law and the ports' declared sorts allow it", which makes legality depend on the law being decided | The grading: the researchers "worked from an excerpt and could not take it as authoritative" | A2 checks that a source resolves, not that the value is its text |
| D2 | **Outcome cells carried claims.** The indicator's values were "the step's own act (1)" and "a different act that the item must treat as another method (0)"; the cells were free text ("… another method), so the law keeps order everywhere") | "‘Must treat as another method’ is an additional assertion, not the logical negation of ‘same step input’ … the proposed two cases are not exhaustive" (§1) | A5's `below` and `above` are free text |
| D3 | **One local fact chose a whole law.** U1 was defined "at A3's mul.fact instance"; each side selected a criterion for every `ports` type, with consequences attached ("… the law with the fewest acts (so H in grade 4)") | Theorem 1 "does not establish that H is the uniquely admissible law … or that H minimizes the number of acts" (§3); the grading: "one local indicator choosing a whole law" | A1 takes options as strings; A6 takes any option of the pair |
| D4 | **The not-determined row fell on a beaten option.** A4 said the status quo S "is dominated by option 2", left only (1, 2) unseparated, and the not-determined row mapped to S | "Retaining S under that row is a prescribed fallback, not a proof that S is optimal or faithful" (§1) | A4 records no separated comparisons; A6 maps not-determined to the status quo whatever A4 found |
| D5 | **Eliminations not established.** "Evidence first" excluded by timing alone; S's dominance broken by a set decoder | The grading: "three of the derivation's eliminations were not established" | Judgment |
| D6 | **No reader before sending.** Note 102 was committed, and so sent, with no review: `docs/reviews/theory/` holds no review of it | — | A8: committing sends |

D1 is the root. With the symmetry texts in the table, U1 is not a fact the inputs fix: its value turns on a declaration grade 4 had not made (note 100 §2 item 3: "that input is owed"). That is A2's exit, a pending input, not a question. Without them, the author read the paraphrased rows as fixing literal equality, and the answer could only say the specification was incomplete.

### M2. The construction's steps where they did not go through `ask.py`, and where they did

**Note 100, run by hand** (reviews 1 and 2 of round 1, and 10 to 16 of rounds 6 to 9). Failing findings on the construction's steps, with what `ask.py`'s parsers would have done had the steps gone through them:

| Finding | Defect | `ask.py` |
|---|---|---|
| 10 F1, 14 F2; 13 F1 (its status-quo part) | the status quo is not among the options | refuses (A1: `status_quo in options`) |
| 15 F3 | a tied option adopted by declaration | refuses (A4 has no such exit) |
| 13 F1, 14 F1 (two of five named readings compared) | named options left without an evaluation | refuses (A4: `set(ev) == set(opts)`) |
| 14 F1 (the pair compared is not the ends) | an evaluation that does not show what it claims | accepts any `value` text |
| 15 F2, 16 F2 | "readings between them": a family evaluated at five points | accepts: a family is one string |
| 12 F2 | a governing text read for more than it says | accepts |
| 1 F1, 2 F1 | the stated status quo is not what runs | accepts |

Counted by kind, the tool would have refused three defects (the status quo outside the options, named options left unevaluated, a declared tie), raised in five findings (10 F1, 13 F1, 14 F1, 14 F2, 15 F3). It would have accepted six findings of four kinds: a false evaluation (14 F1's other part), a family (15 F2, 16 F2), a misread source (12 F2), and a status quo that does not run (1 F1, 2 F1).

**Note 104, run with `ask.py`** (its round 1 at `df70db8d`, reviews 1 and 2 on main at `4d05da2f`; its round 3, review 4):

| Finding | Defect | Class |
|---|---|---|
| 104 r1 F1 | the A2 exit's "no sourced objective" misses adopted texts (decision 2026-11-24 "Rules for composed skill tests (theory/25)", note 25 C3, the resolution of 38 §3, brainstorm 08 §5 rubric 3) | a governing text missing (as D1) |
| 104 r2 F1 | the A4 tie measured under rule 8's law, while rule 11 ranks by the ranking e, open in note 99: an A2 stop, not A4's tie | an open input read as settled |
| 104 r1 F3, r2 F3 | the stated status quo is not what runs | status quo does not run |
| 104 r1 F5 | the restarted A1 record has no status quo | hand-run step (the restart was not put through the tool) |
| 104 r4 F1 (round 3, through `ask.py`) | a second exit taken on a premise ("search price is the same under every reading") with no A2 row | an input missing from the table |
| 104 r4 F2 | two options, (H⁻_b) and (H), give the same legal bindings at every grade 4 context, so the separation between them is not real | a false evaluation |
| 104 r4 F3 | the status quo named is the option the note itself enters, not what runs | status quo does not run |

**Note 101 review 1 F1**: "an unlisted option meets 7(a) with fewer cells", so the claimed A4 second exit was false. An option missing from A1.

**The trail.** Of the 18 numbered notes from 68 on, other than this one, whose text contains "A4", 6 mention `ask.py` (68, 80, 81, 92, 99, 104). The three 2026-11-30 decisions whose text cites an A4 exit of `research-asks.md` (note 93's C6, note 92's C1, note 98's range exception) cite no draft; two more 2026-11-30 decisions taken by derivation (note 94 §2 with note 92 C3; note 96 with note 92 C2) cite neither A4 nor a draft. None of these five is shown defective for the lack of a trail. Two defects of the trail are on stored work:
- `ask.py`'s A4 exits save the draft; its A2 exit does not (the parser calls `die` without `save`), so a draft stopped at A2 keeps only A1. `puzzle-set-standard.json` is one, which note 95 cites as "the A2 exit of the ask draft"; `carry-learning-cost.json`, which note 81 §4 item 3 says "exits at A2" (its operating point not yet sourced, commit `e875d4da`), is another; `pick-star-size-bound.json` (note 104 round 3) is a third.
- Note 104's first draft, `pick-reading.json`, was cited by the note at `df70db8d` and not committed with it.

One deletion is on record and is not a defect: `coin-incentive-strength.json`, committed at its A2 exit with note 82 (c7724f14), was withdrawn by note 85's commit (6a8d88f1), which says so ("is withdrawn: Rule S answers its question"), and the decision that cited it carries a Superseded banner. It stays in history at c7724f14.

### M3. What the classes add up to

| Class | Cases | Refused by `ask.py` today |
|---|---|---|
| A governing text or premise missing from the inputs | 102 D1, 104 r1 F1, 104 r4 F1 | no |
| Rows paraphrased or read for more than they say | 102 D1′, 100 r12 F2 | no |
| An open input read as settled | 104 r2 F1 | only if the row's source is a note the index marks in flight |
| The status quo is not what runs | 100 r1 F1, r2 F1; 104 r1 F3, r2 F3, r4 F3 | no |
| The status quo is not an option | 100 r10 F1, r13 F1, r14 F2; 104 r1 F5 | yes, when the step goes through the tool |
| Options missing, or a family evaluated at points | 101 r1 F1; 100 r15 F2, r16 F2 | no |
| Named options not evaluated, or a tie declared | 100 r13 F1, r14 F1, r15 F3 | yes, when the step goes through the tool |
| Outcome cells with claims; one local fact choosing a whole option | 102 D2, D3 | no |
| The not-determined row on a beaten option | 102 D4 | no |
| A false evaluation or elimination | 102 D5; 100 r14 F1; 104 r2 F1, r4 F2 | no |
| Sent without a reader | 102 D6 | no |
| A cited draft missing from the tree, or holding less than the exit it records | `pick-reading` at `df70db8d`; `puzzle-set-standard`, `carry-learning-cost` and `pick-star-size-bound` stopped at A2 holding only A1 | no |

The two largest classes, a missing governing text and a status quo that does not run, are about what lies outside the artefact, which a parser of the artefact cannot see. Every defect in the classes marked "no" was found by a reader: the theory reviewers for notes 100, 101 and 104, the researchers for 102, after it was sent.

## 2. Governing texts

- [`research-asks.md`](../research-asks.md): the construction A1–A9, and A9: "amend the step in this file … Do not add a check to catch the symptom".
- Decision 2026-11-30 "A question a well-defined question can settle goes to the researchers": the ask is the route only for a *well-defined* question.
- Decision 2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92 C2)". An ask is a theory note (`docs/theory/NN-open-problem-*.md`). A8 makes the commit the send, so a sent ask has never been read before the researchers read it.
- CLAUDE.md rules 11, 12 (construct, don't check; a judgment check is one of note 56 §3's three kinds), 13, 14; decision 2026-11-26 "Research asks are constructed, not checked".
- CLAUDE.md's table "Find what governs your task": for each kind of task, the documents that govern it.
- [`workflow-correction.md`](../workflow-correction.md) W1–W11; decision 2026-11-30 "Any thread may change a tool (note 92 C4)".

## 3. What decision analysis already says

The construction is a value-of-information calculation: an ask is a chance node (the answer) placed before a decision node (the options).

1. **The clarity test.** A quantity or event is well defined when a clairvoyant, who knows every fact and measurable quantity but has no judgment, could state its value without asking a clarifying question (Howard, "Decision Analysis: Practice and Promise", *Management Science* 34(6), 1988, 679–695; Morgan and Henrion, *Uncertainty*, 1990, p. 50). An unknown whose value turns on a definition the inputs do not fix fails it: the clairvoyant must ask which definition. That is note 102's answer.
2. **Information is worth something only if some outcome changes the act** (Howard, "Information Value Theory", *IEEE Trans. Systems Science and Cybernetics* 2(1), 1966, 22–26; Raiffa and Schlaifer, *Applied Statistical Decision Theory*, 1961). If every correct answer leads to the act taken without it, the ask is worth nothing. The act on no information is the best act on current information. Two things are fixed whatever criterion is used. An act that another beats on every reading is never chosen: every criterion Milnor compares for choosing under ignorance (Laplace, Wald's maximin, Hurwicz, Savage's minimax regret) satisfies strong domination (Milnor, "Games against Nature", in Thrall, Coombs and Davis, eds., *Decision Processes*, 1954). And among acts none of which is dominated, no criterion meets all the natural requirements at once (the same paper), so choosing one is a convention, which the project takes only from a source (CLAUDE.md rule 1).
3. **A chance node's branches are mutually exclusive and collectively exhaustive**, and a decision's alternatives are the rows of a strategy table: one setting of each part of the decision (decision-tree texts, for example Clemen and Reilly, *Making Hard Decisions*, ch. 3; Howard 1988 on decision hierarchies and strategy tables).

Item 1 was read from a summary of Howard 1988. Items 2 and 3 are textbook statements; the rules below use only their content.

## 4. What a mechanism can reach

The construction's artefacts are written by the author. A parser can refuse a form (a cell with free text, an option that sets no value for a component, a quote that is not in its source), and a tool can compute what follows from what the author wrote (a verdict from a table of comparisons). It cannot see what the author left out, and it cannot judge a derivation. §1 M3 shows that what was left out is the larger class.

Two things follow.
- The parser should take every form that can be constructed (W6), and compute every verdict it can from the author's judgments rather than accept the verdict as another judgment (R2, R4, R5, R6).
- What was left out is found by readers, and on the record it was always found by readers; only for 102 the reader came after sending. A mechanism for completeness is then a list that tells the author and the reader what must be accounted for (R1), and a reading before the ask leaves (R8).

A keyword search over the governing texts is not that list. Measured by [`105-measurements/keyword_sections.py`](105-measurements/keyword_sections.py) with the search terms 102 and 104 recorded, over `decisions.md`, `principles.md`, the numbered theory notes other than this one and `docs/vision/`, a section being the text from one heading of any level to the next (at the round-3 commit): 102's terms hit 586 sections in 95 files (348 in 83 without "order"); 104's hit 172 sections in 55 files, and miss decision 2026-11-24 "Rules for composed skill tests (theory/25)" and note 25 C3, which 104 review 1 F1 names. Hundreds of sections to dispose of, and still not the ones missed.

CLAUDE.md's task table is a short list that does name them. The row "Turn sampled problems into game tasks" names note 15 §7.18 and the resolution of 38, "which holds the exact tests"; its §3 holds "Use the declared port symmetries only" (D1). The row "Build a teaching interface or skill module" names note 25 "(adopted in decisions 2026-11-24)" and brainstorm 08 §§2–5 (104 r1 F1). But the table is prose: of the first row's four references only note 38 is a link, note 25 is plain text in the second, and other rows use ranges ("Notes 11–14"), descriptions ("decisions on income, completion, failed lessons") and directories. R1 therefore migrates the table to links before the tool reads it (§7). Counted by R1's rule after that migration (R1 gives the rule), the first row lists 11 units and the second 34.

## 5. Rules

Each rule names the step it amends, what in `ask.py` guides and what refuses (W2, W6), what it does on the measured cases, and what stays with readers (W9).

### R1. The inputs account for every governing document (A2)

**Rule.** A1 names at least one row of CLAUDE.md's table "Find what governs your task": every row whose task the decision lands in. A2 then accounts for every section of every document those rows name (the named sections where a row names them, the document's `## ` sections where it does not): each section is cited by an input row, or marked "does not bear" with a one-line reason. The recorded search of `decisions.md` and `principles.md` stays as it is.

**Mechanism.** CLAUDE.md's table is first rewritten so that every reference in its second and third columns is a Markdown link to a path, with `#heading` where a section is meant (a decision is linked by its heading in `decisions.md`; a directory or a code file is a link to the path and is one unit). This is a change to CLAUDE.md, made by rule 14's procedure (§7). `ask.py` then reads the links of the rows A1 names and lists the units: the linked heading's section where there is one; otherwise the document's `## ` sections, or the document as one unit if it has none. It writes them into A2's shape as a disposal list. A2's parser refuses an undisposed unit, a row name not in the table, and a link that does not resolve (so a table entry that is not a link, or a link that has gone stale, stops the ask until the table is fixed). The units are: a linked heading's section; a linked document with no heading named, as its `## ` sections, or as one unit if it has none; a linked decision entry; a linked code file or directory, as one unit. Text before a document's first `## ` heading is a unit only when the table links it (the migration links brainstorm 08's banner, which the row names). A reference to several decisions ("adopted in decisions 2026-11-24") is migrated to the entries it means: for note 25, "Rules for composed skill tests (theory/25)", the entry that adopts it.

**On the cases.** 102 lands in "Turn sampled problems into game tasks": 11 units, among them the resolution of 38 §3. 104 lands there and in "Build a teaching interface or skill module" (the renderer's pick): 45 units (11 and 34: note 66's six sections, note 56 §4, `compile.ts`, note 15 §7.16, brainstorm 08 §§2–5 and its banner, brainstorm 07's eleven sections, note 25's seven, the decision adopting note 25, `interfaces/README.md`), among them note 25 C3, decision 2026-11-24 "Rules for composed skill tests (theory/25)" and brainstorm 08 §5. Each would have had to be cited or argued away.

**Residual.** Choosing the rows, and a "does not bear" that is false. Both are in the artefact for R8's readers. A governing text the table does not name is found only by readers; when one is found, the table's row is amended (CLAUDE.md is changed by its own procedure).

### R2. Rows and quotes are the source's own text (A2, A5)

**Rule.** An objective or constraint row is the text of its source: it quotes it, and what is sent is the whole paragraph or list item the quote lies in. Only operating-point and parameter rows, whose values are computed, may be summaries, and their source is then the script or code that computes them, not the data it writes (102's `bank` row cites `content/grade4/procedure/bank`; under R2 it cites the script that counted it). A model row sourced to a note or a document quotes it, like a constraint row; one sourced to the code that runs the model may summarise it. A term an unknown turns on (R3) is quoted from the source itself, not from the row.

**Mechanism.** A row gets `quote` beside `value`. The parser refuses an objective or constraint row without a quote, a model row without a quote unless its source is code, and a `quote` that is not in the source's text (the file, or the decision's body, with whitespace normalised). `render` writes the row from the source: it expands the quote to its enclosing paragraph or list item and prints that, so a quote cut short is sent whole. A summary row is refused unless its source is a code or script path (a data file or directory is refused). Constructs what is sent; refuses a missing or false quote.

**On the cases.** 102's `offers` row must quote note 69 §4 rule 1, and the rendered row is that list item, which goes on: "A binding is legal when the template's pick and drop law and the ports' declared sorts allow it" (D1′).

**Residual.** A paragraph that is still not all the source says on the point (a rule qualified elsewhere in the note), and a source quoted from the wrong place. Readers.

### R3. The unknown is a fact the inputs fix (A5)

**Rule.** Each unknown is a quantity or proposition on A3's domain whose value the input rows fix: anyone who accepts every row gets the same value. For each term the value turns on (an act, a binding, an equality, a method, a cost), the unknown quotes the source that defines it (R2). If no source defines such a term, or two readings of the sources give different values, the term is a pending input: A2's exit, not a question. If the sources fix the terms, A4 must try the derivation first; the ask goes only for a comparison A4 cannot separate after a recorded attempt.

**Mechanism.** A5's unknown gets `terms`: `{term, input, quote}`, with the quote checked against the input's source (R2). The parser refuses an unknown with no terms, a term citing no input, and a quote not in the source. It prompts; it cannot see a term left out or a quote that does not fix the meaning.

**On the cases.** For 102 it prompts for the definition of "act" and "binding". The disposal of note 38 §3 (R1) puts the symmetry clause in front of the author; with it, the term has two readings and A2's exit applies. Without R1 it would not refuse.

**Residual.** Whether the listed terms are all that change the value, and whether the quotes fix it. R8's readers are asked exactly that (the clarity test, §3 item 1).

### R4. The outcome cells are the complements the cut makes (A5, A6)

**Rule.** An unknown's cells are generated from its definition and cut and say nothing else. A quantity has "U < c", "U ≥ c" (or "U ≤ c", "U > c": the author says which side holds the cut) and "not determined". An indicator names one proposition P and has "P holds", "P does not hold" and "not determined"; it has no numeric cut. What follows from a cell belongs to A6's action.

**Mechanism.** `below` and `above` leave A5. A quantity gives `at_cut`; an indicator gives `kind: "indicator"` and `proposition`. `render` writes the cells and the question. `check_ask.py`'s requirement of "a definition, a cut and the cut's derivation" becomes: a cut and its derivation for a quantity, a proposition for an indicator. Constructs the cells.

**On the cases.** Removes "so the law keeps order everywhere" and "another method" from 102's cells (D2's cells).

**Residual.** P is author text: a P that carries a claim ("a different act that the item must treat as another method") gives exhaustive cells, and the claim moves to whether A6's action follows from P or from ¬P. R5 constrains which options a cell may select; whether the action follows from the cell is R8's readers'.

### R5. Options are settings of what lands, and an unknown answers for all it selects (A1, A5, A7)

**Rule.**
- (a) A1 lists the decision's **components**: the separate things that land. Each component states its **scope**, the A3 instances where its setting takes effect. Each option is one setting of every component, as in a strategy table, and its text is that setting, with no reason or consequence.
- (b) For each component, A1 lists the values the landing place can take; each is set by some option or excluded with a source. A family names its parameter and range; A4 evaluates it over the range (R6).
- (c) Each unknown names the components it decides. The two options it compares differ on exactly those components; any other difference is split out, by adding the mixed settings as options, so that A4 compares them.
- (d) An unknown's domain is `on`, a list of A3 instances, and it covers the scope of every component the unknown decides. The question is stated over `on`, and its fallbacks (A7) are instances in `on`.

**Mechanism.** A1's artefact gets `components` (`name`, `values`, `scope`) and options become `{label, setting}`. The parser refuses an option that does not set every component, a value not listed, two options with the same setting text, a scope naming no A3 instance (checked when A3 is set), an unknown whose pair differs on a component it does not name or agrees on one it names, an unknown whose `on` does not include the scope of what it decides, and an A7 fallback outside `on`. `render` writes the question's domain from `on`, not from every A3 instance.

**What it cannot refuse.** Whether the definition ranges over all of `on`. A definition can restrict itself in words ("applied at A3's mul.fact instance") while `on` lists every instance, and no test on the text separates such a restriction from an ordinary use of the same words: 102's instance names are descriptions ("mul.fact, two ports of one sort, commutative") that its definition does not contain, and the drafts on main name instances by phrases definitions use as terms ("a '*' port", "grade 4's bank", "L1"). So the domain is a reader's check (R8 brief 4), made easier because the rendered question now states `on` beside the definition.

**On the cases.** 102's own A4 says options 1 and 2 "differ on one act class only", so with the author's split there is one component, the verdict on a same-result reordering, scoped to every `ports` type ("grade 4's bank"), and (c) passes. If the author writes `on: [mul.fact]`, as the definition reads, (d) refuses (D3). If the author writes `on` as every instance, as 102's sent question did, (d) passes and the rendered question shows a definition "applied at A3's mul.fact instance" stated over the bank; R8's readers find D3 there. Had the author listed the tie rule ("fewest acts") as a component, (c) would refuse.

**Residual.** The split into components, a value that hides two settings, two settings worded differently that give the same acts (104 r4 F2: (H⁻_b) and (H) give the same legal bindings everywhere in grade 4), a scope stated narrower than the setting's effect, a definition narrower than its `on`, and the completeness of (b). An unlisted option (101 r1 F1) is found by readers.

### R6. A4 classifies every pair at the operating point, and an ask is built only where an answer about a fact can change the act (A4, A6)

**Rule.** Two things vary in A4's tables, and R6 keeps them apart: what is still uncertain (readings), and where the objective is scored when nothing is uncertain (coordinates). An answer to an ask can narrow the first and never the second (§3 item 2).
- **Exclusions.** An option that fails a sourced constraint (an input row of kind constraint) is out, with the row named, and is compared with nothing (102's options 3 and 4; `lesson-refusal-cap`'s status quo, "no bound", by finiteness).
- **Readings.** A reading is a value of each input that is still uncertain, within its sourced range (an interval an input row gives, as note 96's range of d). Two readings of what a source says are not readings but A2's exit (R3). A range of a quantity describing learners is not a reading: it enters as note 46 R3 and the note applying it state, and the option's value is that aggregate.
- **Coordinates.** At a fixed reading, the objective is scored on coordinates: each objective row; within a row stated per context (note 104's fidelity, a test per step), each context; within a row stated as an aggregate over contexts (rule 11's least e over a build, a total gain), the aggregate; and each operating-point instance A3 names (`regime-l-terminal-value`'s L1, L2 and L3), unless an input row states an aggregate across instances. Contexts and instances are places where the game runs, not states it is uncertain between.
- **At one reading.** X is at least as good as Y when it is at least as good on every coordinate. Where an input row sources an order among objective rows (as rule 11 orders its tie-breaks), rows are compared in that order instead, each tie passing to the next row. At that reading, X is ahead (at least as good, and not equal), Y is ahead, they are equal, or they are **traded off** (each ahead of the other on some coordinate).
- **Pairs.** A4 classifies every pair of remaining options over the readings:
  - X **dominates** Y: at least as good at every reading, ahead at one;
  - they **tie**: equal at every reading;
  - they are **traded off**: traded off at some reading. No answer about a fact separates them there: what is open is how the objective weighs its coordinates;
  - they are **unseparated**: at every reading one is at least as good as the other, X ahead at one reading and Y at another. An answer that narrows the readings can separate them.
- **Families.** A finite family enters as its members. An infinite family enters by a stated argument over its parameter (for example, monotonicity along it), as one of three kinds:
  - **best member** m (m at least as good as every member at every reading): the family enters as m, with the members that tie m in its class;
  - **unbounded** (every member dominated by another member): it has no undominated member, and it is not dropped unless an option outside it dominates every member;
  - **frontier** (anything else: two or more members undominated within the family): it enters as at least two undominated classes, and the argument states whether those members are traded off or unseparated with one another.
- **Undominated classes.** The tool closes "dominates" under transitivity, drops every dominated option, and merges tied options into one class.

Then, taking the first case that applies:

1. **First exit.** The objective does not rank the decision where the game runs: every option's value is infinite at the operating point; or an unbounded family remains (note 104 §5's `*` ports, the draft `pick-star-ports`); or two undominated classes are traded off, within a frontier or not; or one undominated class remains and it has several tied members. Restart at A1 with the objective for that choice as the decision. The exit does not say that no criterion picks an option (maximin can attain a best where a family is unbounded); it says that no option is best under every criterion, and the project has no sourced criterion (§3 item 2).
2. **Second exit.** One undominated class, with one member: decide it, whether or not it is the status quo, and record the derivation as Claude's research note.
3. **Third exit, built.** Exactly two undominated classes, unseparated, and the status quo is feasible and in one of them. Go on to A5 with one unknown for the pair. Each side of the cut selects a class (a class with tied members is followed by the first exit for the choice within it), and the not-determined row maps to the status quo option (A6).
4. **Switch, then restart.** The status quo is feasible and dominated, and exactly one undominated class dominates it. That class is landed as a decision and recorded as the second exit is: its derivation as Claude's research note, its draft saved (R7). It is at least as good as what runs on every reading and better on one, and it is the only undominated class that is, so no choice among undominated options is made; the others stay options. A choice among tied members of the class is the first exit's. The construction restarts at A1 with the class as the status quo.
5. **Held.** Otherwise: more than two undominated classes, pairwise unseparated; the status quo feasible and dominated by two or more undominated classes; or the status quo excluded, with two or more undominated classes left. No ask is built: one cut selects between two classes only, and with the status quo out the not-determined row has no act (A6). The draft is saved (R7). Claude's research note on the decision looks for sources that exclude or separate its options, and the construction restarts at A1 when it finds one. Until the decision is taken, the status quo keeps running, as for every decision not yet taken, and the research note says so, naming it dominated or naming the constraint row it fails. Which act replaces a dominated or excluded status quo when narrowing finds no single replacement is not settled by any governing text: it is the open question of [note 109](109-held-status-quo-resolution.md), and this case changes when note 109 is settled. No stored draft or sent ask is in this case.

**Why.** Dropping a dominated option needs no convention. A strictly dominated act is rejected by every criterion Milnor compares (§3 item 2). A weakly dominated one is never the only best act under any of them: whatever it attains on a reading, the option that dominates it attains at least as much, so any criterion that ranks by attainments ranks the dominating option at least as high (review 13 checked 20,000 random tables and review 14 every table with 2 or 3 states and values 0 to 2, 21,384 criterion tables, and neither found a case where a weakly dominated act is uniquely chosen). And no answer can select it (§3 item 2, value of information), so an unknown on such a pair would have both sides select the same option, which A6 refuses.

Information is worth something only if an outcome changes the act (§3 item 2). An answer narrows the readings; a traded-off pair stays traded off at the readings where it is, so no answer decides it, and what is open is the objective: A4's first exit, which A4 already names for an objective that "does not rank this decision where the game runs". Only an unseparated pair has an answer that changes the act, so only it gets an ask. The same holds for operating-point instances: they are where the game runs, so a trade-off across them is the objective's to settle, not a fact's. Dominance across rows is Pareto (at least as good on every coordinate, ahead on one), the only combination that needs no weights; a sourced order is applied as it is written, and rule 11's is an order of tie-breaks.

Case 4 needs no convention: the class landed is the only undominated one that dominates what runs. Case 5 holds the decisions that need what the project does not have: one cut that selects among more than two classes, which can return rows that disagree (D4 again), or an act on no answer when what runs is out and several options remain. Rounds 2 to 6 of this note tried conventions for that act (minimax regret by note 46 R3, "no act is chosen", a named research note), and each failed review; note 109 now states it as its own question.

**Mechanism.** A4's artefact lists the exclusions with their constraint rows; each objective row's form (per context or aggregate), the input row of any aggregate across instances, and the input row of any order among rows; every pair of remaining options with its kind (dominates, with the winner; ties; traded off; unseparated) and its derivation, which names the reading or coordinate that separates or trades off; and each infinite family's kind and argument (for a frontier, whether its undominated members are traded off or unseparated). The tool computes the closure, drops dominated options, merges ties, counts classes (a frontier as at least two), and computes the case. It saves the draft at the first, second, switch and held cases (R7). The author no longer writes a verdict.

**On the cases.**
- 102: under R1 and R3, it stops at A2's exit first, because "act" has two readings (§6). On the author's own A4 alone: options 3 and 4 fail constraints and are out; S is dominated by option 2 alone (option 2 accepts every act S accepts and also commits the 147 repeated-input steps), and options 1 and 2 are unseparated: case 4. Option 2 is landed, its dominance claim (D5) reviewed. The restart's pair, options 1 and 2, turns on the two readings of "act" again, which is A2's exit, not an ask. D4 cannot occur.
- Note 104's drafts. Their objective rows are per step, so each "better at some contexts, equal at the rest" is dominance.
  - `pick-set-or-ordered`: (S) is dominated and one undominated option is left: the second exit.
  - `pick-fixed-ports`: the ordered options tie on `fidelity` and are nested on `menus`, with (H) above each, so (H) dominates them all: the second exit, deciding (H), as note 104 §4 does.
  - `pick-star-ports`: (O_L) is unbounded (each member dominated by a wider one on `menus`, all equal on `fidelity`), and no option outside it dominates every member: the first exit, as note 104 §5 does.
  - `pick-reading`: it has no `menus` row; its ordered options, (O_L) among them, are equal on `fidelity` and on `evidence` (0.5 for each), so they tie: one class with several tied members, the first exit.
- `carrier-per-act`: its options tie: the first exit. `regime-l-terminal-value`: every value is infinite at the operating point: the first exit. `lesson-refusal-cap`: its status quo is excluded and the rest tie: the first exit.
- Note 68 §5 and the lesson-refusal cap: their learner ranges enter as note 46 R3 and the notes state, as before.
- 104 r4 F2: (H⁻_b) and (H) tie, so they are one class.
- Note 100 round 9's declared (H⁻) is not reachable (15 F3).

**Residual.** Whether each pair's kind is right (D5; 100 r14 F1; 104 r2 F1; 104 r4 F1's premise), including whether what separates or trades off a pair is an uncertain input or a coordinate; whether an infinite family's argument and kind hold; whether each objective row was entered in the form it states; and whether a learner range was entered as readings, or with a minimax form that its source does not give. R8's readers check them (brief 5).

### R7. A draft that reaches an exit stays in the tree (A2–A6)

**Rule.** When the construction stops at an exit (A2's, A3's and A5's exits to A2, A4's, A6's) or at R6's switch or held case, its draft, with every step it reached and the step that stopped it, is committed with the note that states the exit. A draft is removed only by `ask.py send`, or by a note that withdraws it and says why (as note 85 withdrew `coin-incentive-strength`). A decision taken on an A2 exit may be settled by a research note, as A2 allows; the draft is the record that the exit was reached, not the route by which it is settled.

**Mechanism.** `ask.py` saves the draft at every exit, with the artefact of the step that stopped it, and stages it with `git add`, so that the commit of the note carries it. A form refusal (an artefact that does not parse, an undisposed unit, a missing quote) is not an exit and does not save: the author fixes the artefact and sets the step again. Constructs the save and the staging. No gate refuses a deletion: the one deletion on record is a withdrawal, not a lost record (W1).

**On the cases.** `pick-reading` would have been staged with note 104's first round; `puzzle-set-standard`, `carry-learning-cost` and `pick-star-size-bound` would have kept their A2 artefacts.

**Residual.** A note that runs the steps by hand and never uses `ask.py` (note 100's rounds, 104 r1 F5); a staged draft unstaged by hand; a draft removed by hand other than by `send` or a withdrawing note. The theory reviewers' brief names the first and the last: a note that takes a construction exit without a committed draft fails, and so does a commit that removes a draft without saying why.

### R8. An ask is read before it is sent (A8)

**Rule.** Before `ask.py send`, the rendered draft gets a review round by two independent readers, as every theory note does, and it is sent only when both report nothing. Each reader's brief, built from §1's classes:
1. **Clarity.** Find two readings of the input sources under which an unknown has different values, or a correct answer that lands in "not determined". Either one is a failing finding.
2. **Missing texts.** Find a governing text that bears on the decision and is not an input row or a disposed section (R1), or a row that misquotes or cuts short its source (R2).
3. **What runs.** Check that the status quo is what the landing places run now, by reading them.
4. **Outcomes.** Check that each unknown's definition ranges over all of its `on` (R5 (d)), and, for each cell, that its action follows from the cell's value alone, over the whole scope of what it selects (R4, R5).
5. **Comparisons.** Check each pair's kind in A4 (R6), and that what separates or trades off each pair is named correctly as an uncertain input or a coordinate; that each objective row was entered in the form it states (per context or aggregated), operating-point instances as coordinates unless an input row aggregates them, and rows combined by Pareto or by a sourced order; each infinite family's argument and kind; that no learner range was entered as readings or aggregated by a form its source does not give; and that no option is missing (R5 (b)).

**Why.** Every defect class of §1 that no parser refuses was found by a reader, and the one ask sent unread was graded C. An ask is a theory note, so the 2026-11-30 decision on two readers already applies; A8, by making the commit the send, gave it no point at which to apply. The researchers are the most expensive reader, and the only one who cannot be asked to re-read.

**Mechanism.** `ask.py review <slug> --reader A|B --file <review> --verdict pass|fail` records each reading against a hash of the draft; any later `set` changes the hash and voids them. `send` refuses without two passing readings by different readers on the current hash. It is a judgment check (note 56 §3), and it is the step's point of action.

**Residual.** That the readers are independent and read in full; the tool sees only the records. The coordinator assigns the readers, as for every theory note.

## 6. Note 102 under the rules

Rebuilt in the new form (the tests will carry it):

| Rule | Refuses or prompts | What happens to 102 |
|---|---|---|
| R1 | refuses until disposed | the resolution of 38 §3 must be cited or argued away; it holds the symmetry clause |
| R2 | refuses an unquoted constraint row; constructs the sent text | the `offers` row is sent as rule 1's whole list item, with its second sentence |
| R3 | prompts | with R1's clause, "act" has two readings: A2's exit |
| R4 | constructs | the cells lose "another method" and "keeps order everywhere" |
| R5 | refuses by (d) only if the author writes `on` as the definition reads | with `on: [mul.fact]`, refused; with `on` as every instance, as sent, the rendered question shows the narrow definition over the bank, for readers |
| R6 | constructs the exit | after R3's A2 exit, on the author's A4: S is dominated by option 2 alone, so option 2 is landed and reviewed (case 4); the restart's pair 1 against 2 turns on the two readings of "act", A2's exit again, so no ask is built until the reading is fixed |
| R8 | refuses send without two passes | readers 1 and 2 of the brief are the findings the answer made |

Mechanically, R3 stops 102 at A2's exit; given the author's own dominance claim, R6 lands option 2 before any ask, and the pair left is A2's exit until a source fixes the reading. R2 sends rule 1 whole. D3 is refused only if the author writes U1's `on` as narrowly as its definition reads; otherwise R8's readers see it. The root, D1, is reached through R1's list plus the author's or the readers' judgment, not by a parser.

## 7. Migration (W10)

- `docs/ask-drafts/`: the new parsers run only when a step is set, and a draft resumed is set again from its first changed step.
  - `pick-star-size-bound` (note 104, owner: the grade 4 thread) is rerun through A2 under the new save, so that it holds the A2 artefact that stopped it.
  - `carry-learning-cost` (note 81, owner: the grade 4 thread) is rerun through A2 under the new save; its operating-point row stops it, now with the A2 artefact stored.
  - `puzzle-set-standard` is withdrawn by this note, in the commit that adopts it (owner: this note's thread): its decision was taken on 2026-11-30 by note 95 ("A course's puzzles are a maximal feasible set"), so there is nothing left to construct, and note 95 is its record (R7's withdrawal route). The same commit points the decision's **Governs:** line, note 95's status line and note 95 §4's sentence "The draft is kept with its A1, so that an objective which later gains a source can restart it at A2" at the commit that holds the draft, as note 85 did for `coin-incentive-strength`. The restart §4 reserved is no longer needed: decision 2026-11-30 makes the choice among maximal sets a chosen content input, so no objective is left for a source to fill.
  - `coin-incentive-strength` stays withdrawn (note 85); nothing to migrate.
  - The drafts of note 104's later rounds (`pick-set-or-ordered`, `pick-fixed-ports`, `pick-star-ports`) are work in flight: their author is told which steps change (A1's components, A4's pairs).
- Every ask already sent is answered or withdrawn, and frozen (A8).
- CLAUDE.md's table "Find what governs your task": every reference in its second and third columns becomes a link (R1), by rule 14's procedure. Ranges and descriptions are expanded to the documents they mean ("Notes 11–14" to four links; "decisions on income, completion, failed lessons" to those entries). CLAUDE.md rule 11 gets R8's step.
- `research-asks.md`: A1, A2, A4, A5, A6, A7, A8 and A9's text (A9 for D1's correction), with A4's three exits rewritten as R6 states them (the names stay) and its switch and held cases; A5's sentence "'Exists, is finite and is attained' is three unknowns, ordered by which options depend on them" and A6's "With several unknowns, the rows follow A5's order" struck, since an ask has one unknown: a comparison that turns on several facts about one setting (A5's "exists, is finite and is attained") is carried as one indicator whose proposition P conjoins them (R4); a pair split by R5 (c) into components whose mixed settings give more than two undominated classes is held under R6 case 5 and narrowed by research; rows in "How the construction meets the history" for §1's classes; the property table.
- **What D1 corrects.** The history row for 102 in `research-asks.md` (its "own input rows … define a binding … compared by equality", ruled out at A4) and 102's grading row in `reviews/research-question-quality.md` ("The input table already held the text that fixes the reading … Amended at A4") say the reading D1 refutes. Both are corrected to D1: the step that let 102 through was A2, which missed note 15 §7.10 rule 3 and note 38 §3. The grade stays C. The correction is written, dated, into 102's row of the per-note table, which is written by hand (`ask.py grade` writes the "Regrades" section only when a grade moves). A9's amendment for 102 is then R1's change to A2, in the commit that adopts this note. A4's 2026-11-30 sentence "A comparison the rows' own text decides takes the second exit" stays, amended to: once R1's disposal list is complete, and where the sources give one reading; two readings go to A2's exit (R3).
- Kernel files, licensed by the decision that adopts this note and blessed (rule 13): `procedure/ask.py`, `procedure/check_ask.py` and their tests.
- The coordinator adds R8's brief to the reviewer brief for asks, and R7's residual to the brief for theory notes.

## 8. What is decided here, and what is not

This note proposes R1–R8. It is reviewed by two independent readers. When a round passes, a decision adopts the rules and licenses the files, the tools change in the same commit as the text, and the grade of the change goes in `reviews/workflow-changes.md` after the next ask is built (W11).
