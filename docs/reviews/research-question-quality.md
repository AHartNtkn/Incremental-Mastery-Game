# Review: are the research questions well-posed enough to be useful?

2026-11-25. Asked by Anthony: have the research questions been defined
precisely enough that (a) their answers settle what the project actually
needs decided, and (b) the researchers cannot read them in a way that
complies and is still not useful?

Scope: every open problem in `docs/theory/` (02, 04, 06, 11, 16, 19, 21,
23, 24, 27, 29, 30, 33, 36, 38, 41, 42, 43, 44) with its resolution, the
summaries 09 and 14, `docs/decisions.md`, note 15 §7, the audit
(`docs/audit-research-vs-workflow.md`) and the code that applies notes
41–44. Notes 39 and 40 are Claude's own research, not asks, and are not
graded. Long proofs were read for what they claim and what they assume,
not checked line by line. No subject content is reported here.

Notes 38 and 41–44 were being applied by other threads while this was
written. They are reviewed below but were not edited.

## Verdict

**Mathematically, yes. As decision instruments, about half the time.**

The models are rigorous. Terms that appear in formulas are defined, and in
19 asks there is almost no case of a researcher having to guess what a
symbol meant. The researchers answered what was written, and when what was
written was not well defined they said so (12, 13, 26, 38, 42, 44 each
contain a passage of the form "as stated, this does not determine…").

The weakness is upstream of the mathematics. In 13 of the 19 asks, the
quantity that would actually decide something (a cost ratio, a time box, a
discount, a play law, a menu size, the objective itself) was left as a
parameter "to be declared", left to the researcher's choice, or replaced
by a proxy that can be met by useless designs. The answers are then
correct and conditional: "given X, compute Y". Nobody was assigned to fix
X, so X was later filled by an illustrative value from the answer, by a
convention chosen while coding, or not at all. Sense (b) also failed in a
few clear cases: three asks invited the researchers to pick the objective,
and two asks had optimal answers that violate a project requirement the
ask never stated.

| Grade | Meaning | Notes |
|---|---|---|
| A | Well-posed, and the answer set a decision | 02, 04, 06, 33, 36, 43 |
| B | Well-posed, but a deciding parameter or objective was left open | 23, 27, 30, 38, 41, 42, 44 |
| C | Under-determined: compliant answers diverge, or the metric can be gamed | 11, 24, 29, 49, 102 |
| D | Mis-aimed: an unfounded premise, or constraints fixed after the ask made most of the answer unusable | 16, 19, 21 |

## How each pair was judged

For each ask and its answer:

1. **Terms.** Is every term defined in the note or by a link to one
   definition?
2. **Objective.** Is there one explicit objective, chosen by us, that the
   answer optimizes or bounds?
3. **Answer form.** Does the ask say what kind of object the answer is
   (rule, formula, algorithm, bound, counterexample), what it may read,
   and what it reports when inexact?
4. **Latitude.** Could a competent researcher give two different compliant
   answers that would lead us to different decisions?
5. **Aim.** Did the response answer what we needed, or something adjacent?
6. **Premises.** Were assumptions built in that no decision or result
   supports?
7. **Application.** Was the answer later applied consistently with itself
   and with the other decisions?

## Per-note verdicts

### Scheduler and memory

| Note | Grade | Finding |
|---|---|---|
| 02 → 03 | A | A precise conjecture (index-coverage policy near-optimal) with a full model, named instances and a toy for numerical checks. Refuted cleanly; the refutation changed the engine. Hidden choice: the learning objective (discounted, value-weighted area under recall) was assumed, not derived, and was never fixed by a decision (pattern 7). |
| 04 → 05 | A | Asks for the best achievable guarantee, posed so either outcome decides how the engine is built, and says so. One latitude clause ("whichever makes the cleanest theorem; say which") concerned only the input encoding and was harmless. The hardness answer led directly to the receding-horizon planner. |
| 06 → 08 | A | Restrictions R1–R4 stated, the realistic features named, and "What the answers would decide" covers both outcomes. Q1 allows "conditions from R1–R4 or your own", which is latitude, but in a question whose value is a characterization. It switched the objective to long-run average without a decision; note 41 later went back to discounting (pattern 7). |
| 41 → 41 res. | B | Model, costs and memory law are fixed and the answer form is stated. Two gaps. The objective omits any value of player choice, so the optimal answer to Q3 is "offer the single best lesson" (§5: any nonempty subset of the maximizers loses nothing), which hollows out the decision that the player picks among ready lessons (pattern 3). And "either objective is acceptable if the answer says which" left the discount open; the application set δ = 1/180 per day as a convention (pattern 6). |
| 42 → 42 res. | B | Precise, with the three candidate targets named and honesty stated. But the constant that decides the target, the ratio of a false pass's cost to a false fail's, was to be "stated as declared ratios", and none was declared. The answer says so ("the qualitative costs in the question establish neither a numerical ratio nor a tolerable test error") and uses 9 : 1 as an example. The application adopted that example as p* = 0.9 (pattern 1). |
| 44 → 44 res. | B | Well-posed, with a declared class of time models and a fairness objective. The answer shows that content fixes how many actions a task takes but not how long a person takes, so τ needs a declared box of minutes per action. The application ships `procedure/durations.py` with "no default numbers", so standard durations still have no values (pattern 1). |
| 49 → 49 res. | C | Q1 and Q2(a) were well-posed and set decisions: the prefix continuation meets ×10 on all three high-budget courses, and every gain gap is below one node. Three parts were not well-posed. Q3's worst case over every course, start and delay made every delay-blind policy lose 100%, so the decision fell back to choosing among ties. Q2(b) bundled existence, finiteness and attainment. And C2 took note 41's model (variable difficulty, rational curve) where the game runs fixed difficulty on its own curve, so much of the research went to difficulty dynamics that the decision does not use. A dated addendum had to apply the table at the game's model and drop attainment, which separates no option (pattern 8). Amended at A2: the model row is the model of the code where the decision lands. |

### Economy

| Note | Grade | Finding |
|---|---|---|
| 11 → 12, 13, 14 | C | Each metric is defined, but they are proxies (long-run frequencies, a test on the arrival wallet, nominal income shares) for properties never stated ("waits feel bad", "money matters"). Note 12 Theorem 1 meets the "ideal corner" with waits that grow without bound and rates that collapse between stages; note 14 calls the corner "attainable on paper and not informative" (pattern 2). The five-coordinate Pareto front had no rule for choosing a point on it, and the player's discretionary spending was unspecified, so 12 found the front "not defined as written" and 13 found the multi-currency region "does not exist as stated". The chosen monetary objective (log growth) made Q3 and Q5(a) degenerate: bounded income lets a player skip the course, and under the study-funded harvest "earn one harvest and quit" is optimal for every rate rule (pattern 3). Q4 and Q5 were added after the ask was sent (pattern 8). The useful results were the obstructions (the 38% burst bound) and the refund construction, both reached by the researchers looking past the literal question. |

### Skill structure, gates and the DAG

| Note | Grade | Finding |
|---|---|---|
| 16 → 17, 18 | D | Careful definitions and a clear model, but posed for a regime the project later abandoned: learner data, gate edges as a primitive relation, a graph revised from data. The theory index marks 17 "mostly unused". Q2 was phrased "Show that there is a unique minimal breakdown", which presumes the outcome (it was refuted with two skills). An addendum changed definitions after sending (pattern 8). The invitation "if the model is the wrong formalization, a better one is a result" is latitude (pattern 6). Of lasting use: Q7(d) (named concepts cannot recover the units), Q8 and Q9. |
| 19 → 20 | D | R2, R5 and R6 are content-only and well-posed. R1, R4(b, c) and R7 need learner data, which was forbidden the next day, so their answers can only evaluate a released DAG. R4 framed the base as "the one free input" and the answer chose it by expected cost over a population, which needs the data later forbidden; the question had to be asked again as 43 (pattern 5). |
| 21 → 22 | D | Valuable as a log of where the procedure needed judgment, and T1's format result reshaped the procedure. But it carried subject examples and empirical sub-questions, so the researchers asked for learner records, which led to the procedure-only rule of 2026-11-24. T2 was posed inside the gate model on the premise that a game needs a priced DAG on day one; its part (c) was later withdrawn (patterns 4, 5). |
| 24 → 26 | C | Terse: the setting is a pointer to §7.9, and Q4 prices tool unlocks with "the costs of §7.9 items 2 and 4", which have no values. Q1 asks for a gate prior from traces alone (the answer: none exists; forecast 1/2). Q2 is the known case: it poses a width cap conditional on "a game needs some unlock structure for reasons outside learning (a sense of progression)", a premise no decision or result supports, and the answer to the conditional became §7.10 item 2 (pattern 4). |
| 27 → 28 | B | G3 and G5–G9 are well-posed and G6–G7 were built. G1, G2 and G4 rest on the gate costs d and f that nobody can supply; the answer prices "every ordered pair", which led within a day to the total-order problem of 29 H2 and then to abandoning priced gates for containment (pattern 1). |
| 29 → 31 | C | H1 and H3–H5 are well-posed. H2 asks the researcher to "state a default play law" and characterize the optimal DAG under it in terms of "the value of choice", which is undefined. The answer's closed form (short lessons first, then open the rest) is a consequence of the law the researchers picked (pattern 6). |
| 30 → 32 | B | J1(a) and J2 are crisp and the answers are rules. J1(b) asks for options "priced in the same units as §7.11 items 1–2", the undeclared gate costs again (pattern 1). |
| 33 → 34, 35 | A | States its constraints first (fixed DAG, containment edges), names exactly three choices that containment leaves open, and asks for a rule per choice. Answered and applied. |
| 36 → 37 | A | A measured failure (state counts per construction move), candidate methods to evaluate, and a "What the answer must be" section. Answered and applied as gate G7's partial certificates. |
| 43 → 43 res. | A | Enumerates candidate criteria, states the forbidden input (population fractions), and asks for minimax over a declared interval instead. The answer picks candidate (a), proves it minimal by inclusion and is applied in `check.py`. Q2's costs are declared but unset; the decision does not need them because (a) was chosen on other grounds. |

### Interfaces and tasks

| Note | Grade | Finding |
|---|---|---|
| 23 → 25 | B | Well-defined objects (interfaces as labelled transition systems, holes, call trees). C2 and C6 say "fix a prior", "a cost in minutes per commit", "a cost of waiting", but supply none, so their rules are parametric; C2–C7 were adopted as build rules and not built (pattern 1). |
| 38 → 38 res. | B | The best-structured ask: settled versus open items with sources, acceptance criteria C1–C5 for the rule, and "What the answer must be". Two gaps. T3(a) asks for a rule "optimal for an objective you state" and T5(a) for "the objective you can best defend", so the selection order in the answer (fewest auxiliary families, most drags, highest minimum evidence, fewest medium commits, fewest sentences, cheapest certificate) is the researchers' own, which they call "declared design conventions" (pattern 6). And C4 needs "a declared response model" that the ask does not declare. T1(a) and T4(b) asked for decidable criteria from inputs that cannot carry the information; the answer proves this and asks for declarations instead, which is a useful negative result. |
| 102 → 102 res. | C | Built by the A1–A9 construction, with sourced inputs and one indicator. The answer returned not determined: production equality does not decide step identity, U1 is 0 under literal equality of port assignments and 1 under a declared symmetry quotient, and its phrase "another method" added a claim the indicator's two values do not exhaust. Three of the derivation's eliminations were not established: S's dominance (a set decoder at arity two can decode {a} to the repeated pair), evidence-first's exclusion by timing alone, and one local indicator choosing a whole law. ~~The input table already held the text that fixes the reading (note 69 §4 rule 1 binds carriers to ports, rule 2 compares by equality and marks off-method production-correct acts wrong), but A4 said nothing settles it without quoting that text, so the researchers worked from an excerpt and could not take it as authoritative.~~ The no-decision row applies: the set pick stays while note 100 derives the reading from rules 1 and 2. ~~Amended at A4: quote the input rows' definitions of the terms a comparison turns on, and derive from them first.~~ **Corrected 2026-11-30 ([note 105](../theory/105-usable-answers-resolution.md) D1):** the input table did not hold the text that fixes the reading. Note 15 §7.10 rule 3 and note 38 §3 ("Use the declared port symmetries only") make equality of bindings turn on a symmetry declaration grade 4 had not made, and neither was an input row; with them U1 has two readings, which is A2's exit, not a question. The step that let 102 through was A2. The grade stays C. A2 is amended by note 105 R1 (every governing unit of the task-table rows A1 names is cited or disposed of) and R2 (rows quote their sources), in the commit that implements note 105; A4's quoting sentence stays, amended by R3. |

## Failure patterns

Ordered by how much they cost.

### 1. The deciding quantity is "declared", and nobody declares it

The procedure-only rule forbids learner data, and the asks correctly turn
learner quantities into "declared conventions". But no ask says who
declares them, from what, or what value to use. The answers are then
parametric in exactly the number that decides the outcome:

- gate costs d and f (24, 27, 29, 30; answered in 26, 28, 31, 32 as
  "price once the costs are specified");
- the false-pass to false-fail cost ratio (42; the application took the
  researchers' 9 : 1 illustration);
- the minutes-per-action box (44; shipped with no numbers);
- priors, per-commit costs and waiting costs (23 C2, C6);
- the discount δ (41; set to 1/180 while coding);
- ε, N and the response model for evidence (38 T3).

A value copied from an answer's example is not a derivation, and a value
picked while writing code is not a decision. Each such value is an open
question by the project's own rule ("unsettled means research").

### 2. Proxy metrics that compliant designs can meet uselessly

Note 11 measured long-run frequencies and wallet tests in place of the
properties it cared about. The researchers met the targets with unbounded
waits and collapsing rates, exactly as asked. An ask that scores a proxy
must state the property and exclude the degenerate attainments, or the
best answer to the letter will be the least useful one.

### 3. The objective omits a requirement the project holds elsewhere

An optimizer drops anything that is not in its objective or constraints.
41 Q3's objective had no term for player choice, so the optimum offers one
lesson; the decision "the player picks which ready topic to build"
(2026-11-24) appears nowhere in the ask. Note 11's log-growth objective had
no term preventing quitting, so quitting was optimal. Before sending, every
decision in `decisions.md` that touches the decision being asked about has
to appear in the ask as a constraint or a term.

### 4. Questions conditional on an unfounded premise

24 Q2 ("a game needs some unlock structure… a sense of progression") and
21 T2 ("a game needs a DAG on day one", priced by gate priors) asked for the
best design under a premise. The researchers answered the conditional, as
they should, and the answer to 24 Q2 entered note 15 §7.10 item 2 as a
rule. A premise that is a hypothesis must either be supported by a
decision or result, or be the question.

### 5. Constraints fixed after the ask

16, 19 and 21 assumed learner data and a revisable graph. The decisions of
2026-11-24 and 2026-11-25 (procedure only; DAG fixed from content) came
after them, so much of 17, 18 and 20 can only evaluate a released DAG, and
20 R4 had to be re-asked as 43. 33, 36, 38 and 41–44 fixed this by stating
the hard constraints up front with their sources.

### 6. Latitude clauses that hand the objective to the researcher

"An objective you state" (38 T3), "the objective you can best defend"
(38 T5), "another monetary objective if you think a different one is more
realistic" (11 Q3), "state a default play law" (29 H2), "either is
acceptable if the answer says which" (41), "conditions from R1–R4 or your
own" (06 Q1), "if the model is the wrong formalization, a better one is a
result" (16, 19, 23, 38). Some of these are harmless (06, 04's encoding
choice), but each one lets the researcher fix something we then treat as
derived. When the researcher's choice becomes a rule in note 15 or the
code, it is a convention with no owner.

### 7. Inconsistent framing across asks

The learning objective is discounted in 02, 04, 16 and 41, long-run
average in 06, and the scheduler simulations report a 180-day undiscounted
average. No decision says which one the project optimizes. 06 argued that
the average is the natural objective; 41 went back to discounting and the
application picked δ = 1/180 to match the evaluation length. The same
answer can change between these (08 shows FSRS indexability failing under
the average where 05 found it under discounting).

### 8. Changes after sending

11 gained Q4 and Q5, and 16 gained an addendum changing two definitions,
after the researchers had the ask. Both were marked, but an ask that
changes while being answered has no single meaning, and a researcher
midway through can answer either version.

### 9. What worked

The asks that worked share four features: they state hard constraints
with sources (33, 38, 43), say what the answer must be and what it may
read (36, 38, 41–44), name what each outcome decides including the
negative ones (04, 06, 11's §4), and enumerate candidates for the
researcher to evaluate rather than asking for a free design (43 Q1, 36 Q1).
The most recent asks are clearly better than the early ones. What they
still lack is pattern 1: the declared parameters have no owner.

## Inconsistent application found

1. **Lesson offers (41 §5, applied).** The game offers "the best lesson
   scores, one per lesson left" (`game/src/core/game.ts`, `planner.ts`).
   On a day with one lesson the player is offered one node, so the decision
   that the player chooses among ready lessons has no effect on such days.
   The resolution's own §5 shows why: the objective has no term for
   choice. The minimum menu size is an open question; it should be posed
   (or researched) with the value of choice in the objective, not set by
   the slot count.
2. **Pass target (42 Q1, applied).** p* = 0.9 is recorded as a "declared
   cost ratio 9 : 1", but the ratio was the researchers' example and their
   text says the question did not establish one. It is a convention with
   no derivation and should be marked so where it is used.
3. **Discount (41, applied).** δ = 1/180 is labelled a declared convention
   in `decisions.md` and `game/README.md`, which is honest, but it settles
   pattern 7 by default. The learning objective needs one decision.
4. **Durations (44, applied).** The tool has no cost box, so no task has a
   standard duration yet; the harvest and day budget run on what they ran
   on before.
5. **Width cap (§7.10 item 2).** Still live text, though it answers the
   unfounded premise of 24 Q2 (the audit withdrew the corresponding gap on
   that ground). Bannered in the same commit as this review.

**Follow-up (2026-11-25, later):** item 1 is settled by
[note 47](../theory/47-lesson-menu-size.md) (offer ℓ + 1) and built; item 3
and pattern 7 by [note 46](../theory/46-the-learning-objective.md) (gain
first, then bias). Problem 48 rules out a universal safe discount and shows
why its proposed quit percentage is undefined. [Resolution of 48](../theory/48-bias-terminal-value-resolution.md)

**Note 48, graded against this standard (2026-11-25, after its
resolution).** Q1 fired a row of its decision table (the negative row:
keep δ = 1/180 provisional, log the certified bounds), so the ask did set
a decision. It still fails as an instrument in two ways. First, the
negative row leaves the multi-node planner on an underived δ with only
the trivial gain-loss bound of N nodes, so pattern 1 survives there.
Second, Q2 was ill-posed: it asked for a relative regret of an objective
that is infinite. Under the stated forgetting curve a learned unit that
is never reviewed again has a divergent recall integral, so every policy
has infinite value and the percentage is undefined in every hazard range.
The latitude check tested whether two compliant answers could differ; it
did not test whether any answer could exist. That gap is added to the
standard as Q13.

The four conflicts the audit found in note 15 are settled in §7.17 and
§7.16 rule 13; they are not repeated here.

## After problems 45, 48 and 49

2026-11-26. Graded against the standard as it stood (Q1–Q13). Each failure
below that Q1–Q13 did not catch is ruled out by a step of the
construction in [`docs/research-asks.md`](../research-asks.md).

| Note | Finding | Item |
|---|---|---|
| 45 | Asked for the value of δ "given that the objective is discounted", while note 46, written the same hour, was deciding whether it is. "If note 46 concludes … Q1 is moot" poses the ask conditionally on an open question. Withdrawn three minutes after it was committed. Its banner and the δ references elsewhere pointed at 48 Q1(d), a formula the project hoped for, and had to be repointed when 48's answer showed none exists. The withdrawal also edited 48's decision table after 48 was committed. | Q3, Q19, Q12 |
| 48 | Q2 asked for the regret of a payoff that is infinite for every policy. Q1's all-state domain also made the relative value infinite (a learned singleton at a budget that maintains nothing), and its counterexamples live at very large ages. The hazard-aware objective came from Claude's own note 46 §3, unchecked. Below the hold budget every policy has infinite deficit; a few lines settle this, and 49 §2 did, but 48 asked without it. The negative row's action left the planner with "gain loss at most N nodes", true of every policy. The 1% threshold was admitted in the latitude check as "the one free number". | Q13, Q14, Q15, Q16, Q17, Q6 |
| 49 | The best-posed ask so far: it settles what it can first (§2), finds the regime split, sources its thresholds (×10 from note 46 §4, one node from the unit value), includes operating-point benchmarks (L2) and a finiteness table. Two failures remain. Q3 takes the worst case over every course, start state and delay "so that no horizon has to be chosen"; the answer shows every delay-blind policy then has loss 100%, witnessed by an unreachable stability of 2⁻⁴⁰⁹⁶ and courses of unbounded size, so the decision fell back to choosing among ties. Q2(b) asked "exists, finite and attained" as one part; existence and finiteness were settled, attainment stayed open after about 1,350 lines, and no row maps that combination. It also kept 48's unsourced 1%. | Q16, Q18, Q6 |

The construction's table "How the construction meets the history" maps each failure to its step.

## The standard for future open problems

**Moved 2026-11-26 to [`docs/research-asks.md`](../research-asks.md),**
where it became a construction (steps A1–A9). Q1–Q20 are kept there as
the properties the construction guarantees. This heading stays so that links from asks 48 and 49
resolve. Follow that file, not earlier copies of this section.
