# Constructing a research ask

Binding (`decisions.md`, 2026-11-25 "Open problems meet the question
standard", replaced 2026-11-26 by "Research asks are constructed, not
checked"). This is the one place the method lives, and `CLAUDE.md` routes
every research ask here.

A **research ask** is a note in `docs/theory/` named
`NN-open-problem-<slug>.md` that poses questions to the outside
researchers. Committing it sends it (decision 2026-11-24, "Research
questions go straight into the docs"). The procedure-only rule applies
throughout (2026-11-24: no subject content, no learner data or
experiments, answers Claude can apply alone).

## Why a construction and not a checklist

The first standard (Q1–Q13, then Q1–Q20) listed properties a good ask
has and asked the author to check the draft against them. The draft came
first, and the properties were checked afterwards. That failed twice in
the same way. Note 48 was written to Q1–Q12, passed its own latitude
check, and asked for a payoff that is infinite for every policy. Note 49
was written to Q1–Q13 and took a worst case over courses and start states
that never occur. In both cases the question was written before the
quantities it rests on had been worked out, so the check could only test
the draft against the author's own reading of it.

This method reverses the order. An ask is assembled from artefacts, each
produced by one step from the artefacts before it. The question text is
the last thing written, and it can only state things the earlier steps
fixed. Each property the old list named holds because of a step, not
because someone checked for it afterwards. [The property
table](#what-the-construction-guarantees) says which step guarantees which
property, and why.

Judgment is not removed. Finding the decisions that touch a choice, or
deriving what an option is worth, still takes thought. The construction
puts each judgment in an artefact before anything depends on it, and the
artefact is in the note where anyone can see and redo it.

## The construction

**The tool.** `procedure/ask.py` walks these steps (note 66 §5): `new <slug>`,
then `next` and `set` for A1–A7 in order, `render`, and `send`, which is
A8's numbering and index row (through `procedure/note.py`, the one
allocator of theory numbers) and the researchers' snapshot in
`/mnt/project-files/theory/`. After the answer, `ask.py grade <note>
--grade A-D [--amends A<n>]` files it in the grade table of
`reviews/research-question-quality.md`, and refuses C or D until the
named step is amended in the same commit (it checks that the change lies
inside that step's section or parser, not that it is an amendment: a comment
placed there passes, so whether the step was repaired is the grader's and the
reviewer's judgment). It parses each step's artefact against the
step below, builds the not-determined rows and the question text itself,
and is the only way the edit guard lets an ask be created. Drafts live in
`docs/ask-drafts/` and are not sent.

Work in the scratchpad, not in `docs/theory/` (the committed note is
frozen, A8). Each step writes one section of the note. If a step cannot
be completed, its exit says what to do. None of the exits is "write the
question anyway".

### A1. Start from a pending decision

**Input:** a decision the project must take and cannot take yet. Examples
are a value marked provisional, a stopgap in `game/README.md`'s "choices
made here", an open cell in `CLAUDE.md`'s task table, or a rule that a
build needs and nothing supplies.

**Output: the decision record.** It states:
- what is decided;
- where the result lands (the file, constant, rule or decision);
- the options, as a finite list or a stated family;
- the **status quo**, the option that runs now and keeps running if
  nothing is learned.

**Exit:** with no pending decision there is no ask. A question that is
merely interesting is not one.

### A2. Fix every input from a source

**Output: the input table.** It has one row per thing the decision
depends on, each with its value and its source (a decision, a note's
result, a code constant with its file):
- the objective, which is the binding one (for the scheduler, note 46);
- the model, which is the one the code where the decision lands runs
  (for the scheduler, the game's memory law, recall curve and update
  rules, sourced from that code). A model taken from an earlier note
  qualifies only when it is that same model. A different model is a
  separate row with its own source saying why the decision is applied
  there;
- the operating point, meaning the parameter values at which the game
  will run the decision (course size, daily budget, model constants);
- every constraint.

The constraints are found by a recorded search. List the components
where the decision lands (A1's files and rules). Search `decisions.md`
and `docs/principles.md` for each component, and for each requirement
the decision could violate (player choice, honesty, no punishment for
absence). Enter every hit as a constraint row with its source, and record
the search terms in the note.

**Exit:** a row with no source is itself a pending decision. It covers an
objective still being argued, a premise such as "a game needs a sense of
progression", and a parameter "to be declared". Settle it first, by
"How to settle an open question" in `CLAUDE.md` or by constructing an ask
for it from A1. Return only when it has a source. No ask is built on an
input that is still open, or on a note still being written.

### A3. Build the domain from the operating point

**Output: the domain.** It has two parts:
- **Start states:** the state or states the game actually starts from.
  The states the ask may quantify over are those reachable from them
  under A2's model at the operating point.
- **Instances:** the named instances the project will build, each with
  its source. They must include the simplest instance (one node, one unit,
  the least budget that runs it) and at least one instance at the
  operating point.

Every "for every", supremum or infimum in the ask ranges over this domain
and nothing larger. A quantity that is not fixed by A2, such as a
horizon, a delay or a hazard, is not removed by taking a supremum over it.
It needs an A2 row like any other input.

**Exit:** if the operating-point instance cannot be named from a source,
that is an A2 exit.

### A4. Evaluate every option before asking anything

**Output: Claude's derivation, one part per option.** On the simplest
instance and at the operating point, work out what existing results and
a short argument give for each option. Record:
- the option's objective value or bounds;
- whether that value is finite;
- whether the options differ;
- the **free guarantee**, meaning what every option attains by these
  derivations alone (for example "gain loss at most N nodes").

The derivation reads the words of the input rows, not only their
conclusions. Where a comparison turns on what a term is (an act, a
binding, a step, a method), quote what each constraint row that uses the
term says it is, and derive from that text first. A comparison the rows'
own text decides takes the second exit below. Writing "nothing says
whether" needs that quotation and the reason it does not decide.

This section is the note's "what is settled here". There are three exits:
- **The objective is infinite, or ties, for every option at the operating
  point.** Then the objective does not rank this decision where the game
  runs. The pending decision becomes the objective itself for that
  regime. That is Claude's research note (as note 46 was), restarted at
  A1, and no ask is sent from here.
- **The derivation separates the options.** Decide, and record the
  derivation as Claude's research note. No ask.
- **Some options remain unseparated.** Go on to A5.

### A5. Name the unknowns and derive their cuts

**Output: the unknown table.**
- **One unknown per unseparated comparison.** It is the single quantity
  whose value would separate the options. It is defined on A3's domain
  from A2's inputs, and it is the quantity the decision itself uses.
- **A proxy only when that quantity cannot be computed.** The proxy's cut
  must then be derived so that meeting it implies the real comparison.
- **One quantity each.** "Exists, is finite and is attained" is three
  unknowns, ordered by which options depend on them.
- **The cut.** It is the value at which the choice between the options
  flips. It is derived from A4's comparison: the status quo's guarantee,
  the free guarantee, or a factor whose source is an A2 row. The
  derivation goes in the table.
- **Finite on the domain.** A4 has already evaluated the unknown on the
  simplest instance and at the operating point. Because A3's instances
  are named, a supremum over instances is a maximum over finitely many,
  and over states it ranges only over reachable ones.

**Exit:** a cut that cannot be derived means the comparison is not
defined yet. "1% because two policies within 1% are equal" is not a
derivation. Go back to A2 for the missing input.

### A6. Derive the outcome table

**Output: the outcome table.** Each unknown's range splits into three
cells: on the first side of its cut, on the other side, and **not
determined**. The last cell covers a bound that straddles the cut and a
partial answer. Each cell maps to the option that A4's comparison then
selects. "Not determined" maps to the status quo and is labelled
*no-decision*. With several unknowns, the rows follow A5's order.

**Exit:** if A4's derivations make it likely that every answer lands in a
no-decision row, do not send the ask.

### A7. Write the questions from the table

**Output: the questions**, one per unknown. Each states:
- the unknown's definition (A5);
- its domain (A3);
- its inputs (A2);
- its cut;
- the answer form: a value, a two-sided bound with its error, or a proof
  of which side of the cut it lies on.

Partial answers are welcome and land in the "not determined" row.
Fallbacks are smaller instances from A3, each with the row it would
decide. Nothing else enters a question. Every symbol cites the input
table or a definition in the note, so there is nothing left for the
researcher to choose.

### A8. Commit, which sends it; then it is frozen

Commit the note at the next free number, with its row in the theory
index. After that, only the status banner above the first section may
change. A correction is a dated "Addendum" section at the end, or a new
note. An ask is withdrawn only when its A1 decision is taken some other
way. The banner then maps each unknown to what settled it, so it never
points at an answer still expected.

### A9. Apply the answer, and repair the method

When the answer arrives, locate it in the outcome table and take that
row's action. Every parameter it needs is already in the input table, so
nothing is invented. A value taken from an example in the answer is not a
derivation.

If the answer shows the ask was ill-posed, the cause is either a step
that was not followed or a step that let the failure through. An
ill-posed ask is one that is infinite, degenerate or unmapped. Grade the
ask in [the question-quality
review](reviews/research-question-quality.md) and amend the step in this
file, both in the commit that applies the answer. Do not add a check to
catch the symptom.

## The note's sections

The note is the construction's artefacts in order:

| Section | Step |
|---|---|
| Opening lines: date, "Procedure only", a link to this file | — |
| `Decision record` | A1 |
| `Inputs` (table: input, value, source; then the search terms) | A2 |
| `Domain` | A3 |
| `What Claude derived` | A4 |
| `Unknowns and cuts` (table: unknown, definition, cut, derivation of the cut) | A5 |
| `Outcomes` (table) | A6 |
| `Questions`, each headed `**Q<n>.** (U<k>)` | A7 |

## What the construction guarantees

The old item numbers are kept because asks 48 and 49 cite them.

| Property (old item) | Holds by | Why |
|---|---|---|
| The answer sets a decision (Q1) | A1, A6 | The ask starts from a pending decision, and every outcome is a row with an action |
| Constraints with sources (Q2) | A2 | They are rows of the input table, found by a recorded search over the components the decision lands in |
| No unfounded premise (Q3) | A2, A7 | An input without a source stops the construction, and a question can only cite inputs |
| Terms defined (Q4) | A5, A7 | Every symbol in a question cites the input table or the unknown's definition |
| One objective, ours (Q5) | A2 | The objective is an input with a source. If it is still open, the construction stops |
| Every parameter owned (Q6) | A2, A5 | Parameters are inputs, and thresholds are cuts derived from A4's comparison |
| Proxies guarded (Q7) | A5 | The unknown is the quantity the decision uses. A proxy needs a cut that implies the real comparison |
| Answer form (Q8) | A7 | It is fixed by the unknown and its cut |
| No latitude clauses (Q9) | A7 | Nothing in a question is left to choose. Every element comes from an artefact |
| Compliant answers agree (Q10) | A6 | Any value or bound falls in exactly one cell, and the cell fixes the action |
| Consistent with earlier asks (Q11) | A2 | The objective, model and notation are inputs cited from their governing sources |
| Frozen once sent (Q12) | A8 | Commit is send. After it, only the banner and addenda change |
| Finite on the domain (Q13) | A3, A4 | A4 evaluates every option on the simplest instance and at the operating point before any unknown exists, and A3's domain is finite in instances |
| Settle first (Q14) | A4 | Claude's derivation comes before the unknowns, and the unknowns are what it leaves |
| Ranks at the operating point (Q15) | A3, A4 | The operating-point instance is required, and a tie or infinity there stops the ask |
| Worst cases over what can happen (Q16) | A3 | Quantifiers range over reachable states of named instances only |
| Beats the free guarantee (Q17) | A4, A5, A6 | The free guarantee is computed, cuts are set against it, and its row is labelled no-decision |
| Every outcome mapped (Q18) | A5, A6 | There is one quantity per unknown, and each has a "not determined" cell |
| Nothing conditional on a note in flight (Q19) | A2, A8 | An open input stops the construction, and a withdrawal maps unknowns, not hoped-for answers |
| Not certified by its own author (Q20) | the whole order | The questions are derived from artefacts others can redo, instead of a draft being graded by the person who wrote it |

## How the construction meets the history

Each row is a past failure and the step that rules it out. The grading is
in the review, under [After problems 45, 48 and
49](reviews/research-question-quality.md#after-problems-45-48-and-49) and
earlier sections.

| Past failure | Step that rules it out |
|---|---|
| 45 asked for δ while note 46 was still deciding whether the objective is discounted | A2: the objective's row had no source, so 46 comes first |
| 48 Q2 asked for the regret of a payoff infinite for every policy | A4: evaluating the options on one learned root shows the payoff is infinite. That is exit one |
| 48 Q1 quantified over every state, including budgets that maintain nothing | A3: only states reachable at the operating point |
| 48's negative row left only "gain loss at most N", true of every policy | A4 computes that free guarantee, and A6 labels its row no-decision |
| The 1% threshold of 48 Q2 and 49 Q3 | A5: a cut needs a derivation, and "the one free number" is not one |
| Below the minimum daily review time every policy has infinite deficit, and a real course runs there (49 §2) | A4 at the operating point (200 nodes, 15 minutes): exit one, so the objective for that regime comes first |
| 49 Q3 took the worst case over every course, start and delay, and every policy lost 100% | A3: named instances, reachable starts, and the delay as an A2 input with a source |
| 49 Q2(b) asked "exists, finite and attained" as one part, and its partial answer had no row | A5 makes three unknowns, and A6 gives each a "not determined" cell |
| 102's derivation said nothing settles whether a same-result reordering is the same step, while its own input rows (note 69 §4 rules 1 and 2) define a binding as a binding of carriers to ports, compared by equality, and an off-method production-correct act as wrong; the answer found the question settled only by "an authoritative equality clause" and returned not determined | A4: quote each input row's definition of the terms a comparison turns on, and derive from it first |
| 49 posed its model as note 41's (variable difficulty, rational curve) while the game runs fixed difficulty on its own curve, so much of the research went to a model the decision is not applied in and an addendum had to move the table | A2: the model row is the model of the code where the decision lands, sourced from that code |
| 24 Q2 posed a width cap on the premise that "a game needs a sense of progression" | A2: a premise without a source |
| 41's objective had no term for player choice, so the optimum offered one lesson | A2: the recorded search finds the player-choice decision |
| 42's cost ratio was "to be declared", and the application took the example 9 : 1 | A2 or A5: the ratio has no source, so the ask stops until it has one |
| 11's proxies were met with unbounded waits | A5: the unknown is the decision's own quantity, or a proxy whose cut implies it |

## What `procedure/check_ask.py` does, and what it cannot do

The script checks that a note carries the construction's trail:
- the sections above are present, in order;
- every input row has a source;
- every unknown has a cut and a derivation of the cut;
- every question names one unknown;
- every unknown has outcome rows, including a not-determined row, and at
  least one row is labelled no-decision;
- a committed ask has changed only in its banner and in appended addenda.

It cannot tell whether a derivation is right, whether the search for
constraints was complete, or whether a source supports its row. Nothing
stops the script, or this file, from being edited to pass a note. Its
value is as a record: it shows that a step was skipped, not that a step
was done well. A change that relaxes this file or the script needs a
`decisions.md` entry saying why, in the same commit.
