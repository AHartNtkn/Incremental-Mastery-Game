# Writing a research ask

Binding (`decisions.md`, 2026-11-25 "Open problems meet the question
standard", extended 2026-11-26 "Research asks follow the ask standard").
This is the one place the standard lives. `CLAUDE.md` routes every
research ask here, and `procedure/check_ask.py` enforces what a program can
check.

A **research ask** is a note in `docs/theory/` named
`NN-open-problem-<slug>.md` that poses questions for the outside
researchers. It is written straight into the docs and committed, which
counts as sending it (decision 2026-11-24, "Research questions go straight
into the docs"). Claude's own research notes (39, 40, 46, 47, 50–53) are not
asks; but when an ask rests on one of them, that note's claims are premises
and are checked here like any other (Q14).

Where each item came from is in the evidence column of
[the item table](#where-each-item-came-from). The grading of the first 19
asks is [the question-quality review](reviews/research-question-quality.md);
the grading of notes 45, 48 and 49 is its section
[After problems 45, 48 and 49](reviews/research-question-quality.md#after-problems-45-48-and-49).

## Before you write

1. **Is it a research question at all?** Follow "How to settle an open
   question" in `CLAUDE.md`. Search the governing documents first. An ask
   is for what existing results and Claude's own derivation cannot settle.
2. **Is everything upstream settled?** If the scope of the ask depends on
   another question still open or being written (the form of an objective,
   a model, a domain), settle that first, or ask that instead (Q19).
3. **Procedure only** (decision 2026-11-24): no subject content, no learner
   data or experiments, and an answer Claude can apply alone.
4. **Draft outside `docs/theory/`** (in the scratchpad), because the
   committed note is frozen (Q12). Run the pre-send review (Q20) and
   `procedure/check_ask.py` on the draft, then commit it at the next free
   number with its row in the theory index.

## The standard

An ask that fails any item is not ready to commit. Q1–Q13 keep the numbers
asks 48 and 49 cite. Q6, Q10 and Q12 were sharpened on 2026-11-26 and
Q14–Q20 added, from notes 45, 48 and 49.

### What the ask decides

**Q1. Decision first.** Name the decision the answer will set and where it
will land (a rule in note 15 §7, a check, a decision, a constant in code).
For each kind of outcome (positive, negative, partial) say what the project
will then do. If no outcome would change a decision, do not ask.

**Q17. A guarantee that beats the free one.** For every bound, certificate
or guarantee the ask requests, state the value that every policy (or every
design) attains for nothing, such as "gain loss at most N nodes", and the
threshold an answer must beat for its row to change something, with the
threshold's source (Q6). A row whose action is "keep what we have and log
the trivial bound" decides nothing, and must be labelled a no-decision
outcome in the table. If every outcome a competent researcher could
plausibly reach is a no-decision outcome, do not ask.

**Q18. Every outcome mapped, conjuncts asked separately.** When a question
is a conjunction ("exists, is finite, and is attained"), give each
conjunct its own part, and give every combination of results that can
occur a row in the decision table, including "settled for some parts and
open for others". Ask only for the conjuncts some row depends on, in the
order the rows need them. A part whose positive answer leads only to
"a further ask follows" changes nothing yet: ask for what that further
ask needs, or leave it out.

### What the ask rests on

**Q14. Settle first, then ask the residue.** Before writing the questions,
derive in the note everything that existing results and a short argument
settle, in a section "What is settled here", with the derivation. The
questions ask only for what remains. A premise taken from a note of
Claude's own research is checked here before the ask uses it, against Q13,
Q15 and Q16, as if it were part of the ask.

**Q2. Constraints with sources.** List every hard constraint the answer
must respect, each with its source (decision, note, vision document). Read
`decisions.md` for every decision that touches the decision being asked
about, including product requirements such as player choice, honesty and
not punishing absence, and include each as a constraint or an objective
term.

**Q3. No unfounded premises.** Every premise is either supported by a
cited decision or result, or labelled a hypothesis. A question may not be
posed conditionally on a hypothesis; ask whether the hypothesis holds, or
ask unconditionally. A premise supported only by another open question,
or by a note being written at the same time, is a hypothesis.

**Q4. Terms defined.** Every term is defined in the note or by a link to
one definition. No undefined "cost", "value of choice", "fair",
"meaningful", "natural".

**Q11. Consistent with earlier asks.** Use the current binding objective,
memory model and notation, or say what changed and cite the decision that
changed it.

### What the answer optimizes, and over what

**Q5. One objective, ours.** State the objective (a scalar, or a
lexicographic order) and where it comes from. If goals conflict and a
front is wanted, also state the rule that will pick a point on it. The
researcher does not choose the objective.

**Q6. Every parameter owned.** Each parameter the answer may depend on is
either (a) fixed in the ask, with its value and source, or (b) part of
what the ask asks the researcher to derive. "Declared convention" is
allowed only with the value and the reason for it written in the ask. The
application must never have to invent a number. A tolerance or threshold
("1%", "a factor of ten", "within one node") is a parameter: it needs a
source like any other, and calling it "the one free number" does not
supply one.

**Q7. Proxies guarded.** When a measurable quantity stands for a property,
state the property and exclude degenerate attainment (for example, a
per-instance bound as well as a frequency). Before sending, try to meet
the metric with a useless construction; if you can, fix the metric.

**Q13. Defined on the domain.** Every quantity the ask requests (a value,
a ratio, a regret, a bound) must be finite and well defined on the whole
stated domain. Check it on the simplest instance in the domain (one node,
no budget, one start state) before sending, including the tails of every
integral and sum. If it is not, restrict the domain or change the
quantity, and say which.

**Q15. Checked at the operating point.** Name the operating point: the
parameter values at which the game will actually run what the answer
decides (course size, daily budget, model constants), each with its
source. Include at least one benchmark at the operating point. Check there,
not only at the simplest instance, that (a) every requested quantity is
finite (Q13), and (b) the objective separates the options the decision
chooses between: it does not tie them all, and it does not make them all
infinite. If it fails there, the ask is about the wrong quantity, however
well it behaves on small instances.

**Q16. Worst cases over what can happen.** A supremum, infimum or "for
every" ranges over the states reachable from the stated start under the
model, and over a named, bounded class of instances the project will
build. It does not range over every state or instance the notation allows.
Taking a supremum over a parameter so as not to choose it (a horizon, a
start state, a course) is itself a choice and must pass this test. Before
sending, try to drive each extreme with a pathological instance (an
unreachable state, a course of unbounded size, a parameter at its limit).
If that makes every policy attain the same value, the quantity decides
nothing; restrict the domain.

### What the answer looks like

**Q8. Answer form.** Say what object the answer is (rule, formula,
algorithm, bound, counterexample), what inputs it may read, and what it
must report when it is not exact. Partial results are listed as fallbacks
with what each one would still decide.

**Q9. No latitude clauses.** Delete "an objective you state", "whichever
is cleanest", "if you think another is more realistic". If the
formalization itself may be wrong, ask that as its own question with a
criterion for "wrong".

**Q10. Latitude check, recorded.** Before committing, write two different
answers that would both comply. If they would lead to different decisions,
tighten the ask until they cannot. Record the check in a short "Latitude
check" section at the end of the note. The latitude check tests whether
compliant answers agree; it cannot excuse a failure of another item.

### Writing, sending and revising

**Q19. One ask per decision; withdraw and re-pose cleanly.**
- Do not write an ask whose scope is conditional on another note being
  settled at the same time ("if note 46 concludes …, Q1 is moot"). Settle
  the upstream question first (Q3, Q14).
- If a committed ask must be withdrawn before the researchers have it,
  banner it once with a table that maps each of its questions to the
  question that replaces it or to the result that made it moot. Point at
  questions, not at expected answers, so the banner does not need
  repairing when the answers arrive.
- When an answer shows an ask was ill-posed, re-pose it as a new note
  that opens with what the answer settled, what was wrong with the old
  ask, and which standard item it failed. Grade the old ask in the review
  record in the same commit.

**Q12. Frozen once committed.** Committing the ask sends it. After that
only the status banner above its first section may change. A correction is
a dated section headed "Addendum" at the end that says which earlier
answers it invalidates, or a new note.

**Q20. Independent pre-send review.** The author's own checks certify the
author's reading (note 48 passed Q1–Q12 and its own latitude check, and
asked for an infinite quantity). Before committing, a reviewer that did
not write the draft (a fresh agent, given only this standard, the draft
and its governing documents, and not the author's reasoning) tries to:
- write a compliant answer that is useless to the project (Q7, Q9, Q10,
  Q17);
- find a requested quantity that is infinite, undefined or tied for every
  policy, on the simplest instance, at the operating point and at the
  extremes of the domain (Q13, Q15, Q16);
- find a premise with no source, or a parameter with no value (Q3, Q6,
  Q14);
- find an outcome with no row (Q18).

Record each finding and how the draft changed in a "Pre-send review"
section. A finding that is not fixed is a reason not to send.

The procedure-only rule (2026-11-24: no subject content, no learner data
or experiments, answers Claude can apply alone) applies on top of these.

## The note's layout

`procedure/check_ask.py` checks for these sections (each a `##` heading
that starts with the name, optionally numbered), in any order after the
opening paragraph:

| Section | Items it carries |
|---|---|
| Opening lines: date, "Procedure only", a link to this file, what the ask re-poses or depends on | Q11, Q19 |
| `Decision this sets`: a table with every question in at least two rows, no-decision rows labelled | Q1, Q17, Q18 |
| `What is settled here` | Q14 |
| `Hard constraints` | Q2, Q3, Q5 |
| `Definitions` (benchmarks here, one at the operating point) | Q4, Q6, Q15 |
| `Questions`, each headed `**Q<n>.`, with its fallbacks | Q8, Q9, Q18 |
| `What the answer must be` | Q8 |
| `Domain and operating point`: for each requested quantity, why it is finite, on the simplest instance, at the operating point and at the domain's extremes, and whether the objective separates the options at the operating point | Q7, Q13, Q15, Q16 |
| `Latitude check` | Q10 |
| `Pre-send review` | Q20 |
| `Standard checklist`: one line per item Q1–Q20, saying how the ask meets it | all |

The script also rejects latitude phrases in the asking sections, a
"declared convention" with no source in its paragraph, a relative link that
does not resolve, and any change to a committed ask below its banner other
than appended addenda (Q12). It checks the shape of the ask, not its
substance: passing it is necessary, not sufficient (`CLAUDE.md`, rule 3).
The substance is the pre-send review's job.

## Applying an answer

When a resolution's rule depends on a parameter, the application cites
where the parameter's value comes from. A value taken from an example in
the answer is not a derivation. If no source fixes it, it is an open
question under "How to settle an open question", not a default. Before
calling an application done, check the applied rule against every decision
it touches.

## Keeping the standard

When a resolution arrives, grade its ask against this standard in the
review record ([the question-quality review](reviews/research-question-quality.md))
in the commit that applies it. If the ask met every item and still failed,
the standard is missing an item: add it here, with its evidence, in the
same commit, and add a check to `procedure/check_ask.py` when a program
can see the failure. Q13 was added this way after problem 48, and Q14–Q20
after problems 45, 48 and 49.

## Where each item came from

| Item | Failure it prevents | Evidence |
|---|---|---|
| Q1 | An answer that sets nothing | Review, pattern 1; asks 16, 19, 21 |
| Q2 | An optimum that violates a requirement stated elsewhere | Review, pattern 3: 11 (quitting optimal), 41 (menu of one) |
| Q3 | Answering a conditional nobody supports | Review, pattern 4: 24 Q2's width cap, 21 T2; 45 was conditional on note 46 |
| Q4 | A researcher guessing a term | Review, judging step 1 |
| Q5 | The researcher choosing what we optimize | Review, pattern 6: 38 T3 and T5, 11 Q3 |
| Q6 | Numbers filled by examples or coding | Review, pattern 1: 42's 9 : 1, 41's δ = 1/180, 44's empty box; the 1% of 48 Q2 and 49 Q3, "the one free number" |
| Q7 | Meeting a proxy uselessly | Review, pattern 2: note 11's corner with unbounded waits |
| Q8 | An answer we cannot apply | Review, pattern 9 (what worked: 36, 38, 41–44) |
| Q9 | Handing over the objective | Review, pattern 6 |
| Q10 | Compliant answers that decide differently | Review, verdict |
| Q11 | Answers that change with the framing | Review, pattern 7: three objectives across asks |
| Q12 | An ask with two meanings | Review, pattern 8: 11's Q4–Q5, 16's addendum |
| Q13 | Asking for an infinite quantity | 48 Q2: the quit payoff diverges for every policy; 48 Q1: the relative value is infinite for a learned singleton at a budget below 2 minutes |
| Q14 | Paying researchers for a few lines of derivation | 49 §2 derived the hold budget and the infinite deficit below it from the model; 48 had asked for terminal values without it. 46 §3 proposed the hazard-aware objective that 48 Q2 used, without checking that it is finite |
| Q15 | An objective that ranks nothing where the game runs | 49 §2: below the hold budget every policy has infinite deficit, and a 200-node course at 15 minutes is below it; 48 was posed without looking there |
| Q16 | A worst case attained by instances that never occur | 48 §§1–2: counterexamples at very large ages (the numerical check uses 10⁷ days) and at budgets that can maintain nothing; 49 Q3: worst loss over every course, start and delay is 100% for every delay-blind policy, witnessed by a stability of 2⁻⁴⁰⁹⁶ unreachable from empty, so the decision fell back to choosing among ties |
| Q17 | A decision table whose likely row decides nothing | 48's negative row left the planner with "gain loss at most N nodes", true of every policy; 49 added sourced thresholds (×10 from note 46 §4, one node from the unit value), the form that works |
| Q18 | A partial answer no row maps | 49 Q2(b) asked "exists, finite and attained" as one part; the answer settled the first two, attainment stayed open after about 1,350 lines, and the positive row's action was only "a further ask follows" |
| Q19 | Asks that depend on notes in flight, and pointers that rot | 45 was written conditional on note 46 and withdrawn into 46 and 48 three minutes later. Its banner and the δ references pointed at 48 Q1(d), a hoped-for formula, and had to be repointed when 48's answer showed no such formula exists. The withdrawal also edited 48's decision table after 48 was committed, a Q12 breach that `check_ask.py` now catches |
| Q20 | Self-certification | 48 passed Q1–Q12 and its own latitude check and still asked for an infinite payoff |
