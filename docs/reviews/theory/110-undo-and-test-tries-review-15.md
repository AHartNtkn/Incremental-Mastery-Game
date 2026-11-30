# Theory review 15 of note 110: bounding every act at a commit site, undo and the test's cap (round 8, reader A)

- **Reviewer:** thread "Review note 110 round 8 (reviewer A)", reader A of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 15: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `67124fd7` (round
  8: defect commit `5156a68d`, note 103 R2 method (b); side commit `67124fd7`, R3), its index row,
  its measurement [m2](../../theory/110-measurements/m2-display-offers-at-cap.ts), and the side
  commit's edit of theory 69 §4 item 1.
- **Checked against:**
  - every finding of reviews [13](110-undo-and-test-tries-review-13.md) (reader A, `ae13bc85`) and
    [14](110-undo-and-test-tries-review-14.md) (reader B, `1f47ceae`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 46 R3; note 42 Q2 steps 1–3 and Q3; note 68 §1 items 1
    and 3, §4 and §5; note 15 §7.16 rule 5 and §7.9 item 4; theory 69 §1, §4 (items 1–5) and §5;
    note 105 as adopted; `docs/research-asks.md` A2 and A4 (its exits); CLAUDE.md rule 2 and "How to
    settle" step 2;
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)", 2026-11-24
    "Interfaces never perform a step that is a skill" (Consequences) and 2026-11-26 "Compiled items
    take their offers from the display; until then the gate report says so";
  - the code and data: `interfaces/src/engine/compile.ts` (`enabled`, `apply`, `productCarrier`,
    `display`, `budget`), `interfaces/src/engine/session.ts`, `game/src/core/blame.ts`,
    `game/src/core/review.ts`, `game/src/content/stub.ts` and `fallback.ts`, `procedure/durations.py`,
    `procedure/owners.json`, `procedure/construct.py` (`fits`), grade 4's `productions.py` (`SORTS`,
    `PORTS`) and `translation.json` (`conventions.laws`, `law_grammar`, `field_templates`).
- **Method.** Reading, plus
  [`110-undo-and-test-tries-review-15-check.ts`](110-undo-and-test-tries-review-15-check.ts) (run
  from the repository root as its header says; writes nothing): (1) m2 re-measured another way: each
  compiled item's script is run in a test `Session`, and at its end the item's own `display` is read,
  so that "passing", "kept = budget" and "its inputs are visible" are observed, not assumed; (2) on
  the two items whose answer-field product feeds a later step, whether the consumer's binding is
  legal under the declared port sorts (`construct.fits`, the predicate `law_grammar` names) with the
  right product, a wrong product of the same sort, and a wrong product of another sort.

## Question

Does round 8 resolve the findings of reviews 13 and 14? Are the author's claims true: 3c is derived
under 69 §4; m2 (169 of 172); F2 fails a success and is excluded by the 2026-11-23 decision; a lesson
takes F1 by 2.5; F1 is not a guard under 69 §1; 4a reduces to the undo option because 69 §4 items 1
and 3 close every channel, `alive` included; L8 is a gap of the pre-69 compiler; rule 9, (α) and (β)
are withdrawn and rule 8 restated? Does what stays open take a proper A4 exit? Read fresh, does the
note follow its governing texts?

## Verdict

**Fail.** Two blocking findings:

- **B1.** F2's exclusion is not derived from the 2026-11-23 decision's text. m2's witness act is a
  second act on a finished step's own binding. Under 69 §4 items 2 and 3 it is wrong, and it sets a
  wrong product on the carrier that holds the right one. What the player then demonstrates is a
  success followed by a wrong product, and the decision does not say which of the two a score reads.
  The note's answer ("the verdict F2 gives turns on the count alone") does not meet that. A test
  takes F1, and the lesson's F1 follows the test's, so both rest on this step.
- **B2.** 69 §4 does not close L8's dependents' channel. A binding is legal only when each carrier's
  value is of its port's declared sort. So a wrong product of another sort leaves the step that
  consumes it unoffered, while the right product opens it. Measured on both items where an
  answer-field product feeds a later step. 4a's "69 §4 itself closes every channel" equates 69 §1's
  guard test with 4a's own criterion, and they differ.

Three editorial findings, E1 to E3. By note 107 R1 they would fail the round on their own.

**What holds.**
- **m2, re-measured.** Of 179 compiled items, 172 end their script at kept = budget, all passing,
  observed in a `Session`. On 169 of the 172, a script step's template keeps its own binding legal
  (pick "ports" in "any" state, and drop on a chip or detent that a product does not use up, or no
  drop), and its inputs are all carriers on the item's `display` at the end. Of the (step, item)
  pairs with such a law, 0 have an input missing from the display. All 169 hold for skill steps
  alone. The three items not reached are `anchor-card.largest_left`, `anchor-card.put` (card-drop)
  and `anchor-pv.place_of` (place-drop). The count is a lower bound (E3).
- **The lesson's F1 via 2.5, given the test's.** A lesson keeps only right commits, each narrowing
  `alive` to the methods containing it. At kept = `budget`, the longest method's length, every alive
  method therefore has all its steps done. The state is one a test reaches by the same commits, 69 §4
  computes offers "in every session mode", and 2.5 binds the acts offered at a state both modes
  reach. So the lesson offers what the test offers there. No right act exists at that state, so F1
  fails no lesson on a right act. The step is sound. It inherits B1.
- **F1 is not a guard in 69 §1's sense.** Its offer set needs the count of kept commits and the
  budget, not which act is correct (E1 on 69 §4 item 1's other sentence).
- **The `alive` and step channels close under 69 §4.** Item 1: "No offer depends on the traces or on
  which method is alive". Item 3 leaves a wrong product on the display in a test. So the first and
  third of L8's channels are closed by 69's text, and review 13 B1 is answered.
- **The withdrawals are complete.** Rule 9, (α), (β) and the exclusion of (β) by rule 5 are
  withdrawn in 4a and in rule 9's line. No live text uses them, and 3b points to the withdrawal.
  Rule 8 on a compiled item is 69 §4 item 2 (a done step is not enabled).
- **What stays open takes a proper A4 exit.** With F2 out (subject to B1), 4a hands the undo option
  to 4d. There every option meets a law in the class that never holds the node, so maximin and
  minimax regret tie (A4's first exit), and the test leg is never reached by the objective. 4e names
  the missing input as a narrower sourced range for one learner quantity, which is research Claude
  does and not an ask (CLAUDE.md rule 9). This is note 68 §4's exit, which 68 §5 then filled. U0
  stays until then and `durations.py` refuses, as 2.1 requires.
- **Note 103.** Round 7 was method (a), round 8 is (b), and the round has a defect commit and a side
  commit (but see E1 for one change filed as side).
- **3e's source.** Note 42 Q2 step 2 ("On each scored item draw a fresh, independent channel mode")
  and step 3 ("Score two whole items") make each scored item one vote, so a test item gives one
  verdict. `session.ts` now cites 3e (review 14 E3).

## Measured

| Check | Result |
|---|---|
| (1) m2 re-measured in a `Session` | 179 compiled; script ends at kept = budget on **172** (passing 172), shorter than budget on 7. With a script step's own binding still legal at that passing end: **169** (skill steps alone: 169). Open-law (step, item) pairs with an input not on the display: **0**. |
| (2) consumer binding under the declared sorts | MCAS-2024-7c and NYSTP-2024-40, `ans.state` ← an `ans.state` product: legal with the right product, legal with a wrong one of the same sort (`49`, `8` in the last box), **not legal** with a wrong one of another sort in the answer-field's language (`"1/2"`, `"9/1"`). |

## Blocking findings

### B1. F2's exclusion does not follow from the 2026-11-23 decision's text

**Where.** 3c, *A test*, (iii): "F2 records those runs as failures because of an act after the
success. The decision 2026-11-23 …: lessons and reviews 'are scored on what the player actually
demonstrates', and here the player demonstrated a success within the budget. … Under 69 §4 the act
after the success is wrong (item 2), but the verdict F2 gives turns on the count alone, so the
reading holds. Excluded." 4a: "3c excludes F2 in a test by the 2026-11-23 decision". "What would
change it": "reading the 2026-11-23 decision as excluding a verdict that fails a success within the
budget for an act after it".

**The defect.**
- **What the act is.** m2's witness is a script step's own binding, still legal at the end. So the
  act F2 fails is a second act on a finished step's binding. Under 69 §4 item 2 it is wrong (no
  enabled step matches it). Under item 3 it "sets the product it expresses. The response sits on a
  product carrier bound to the act's operands, as a correct product would". The operands are the
  finished step's, so the carrier is the one that holds the right product (`compile.ts`
  `productCarrier`: `product:${sig}`). Item 3 also says that in a test "the item is graded at
  submit". 69 does not say whether the second product replaces the first or sits beside it.
- **What the decision's text says.** "Reviews, including overdue ones, and lessons are scored on
  what the player actually demonstrates. No softening to make the game feel nicer." Under F2 the
  player has demonstrated a success within the budget, and then a wrong product on the answer's
  carrier. The text does not say which of the two a score reads. Read on its words, failing a run
  whose final display shows a wrong answer is not "harsh". So the decision alone does not exclude
  F2.
- **The note's answer does not meet this.** "The verdict F2 gives turns on the count alone" replies
  to the point that the act is wrong. But at a passing state at kept = budget every act is wrong
  (item 2), so "the count" and "a wrong act" pick out the same runs there. Round 5's reading, which
  reviews 9 and 10 accepted, was of a right commit in a lesson. It does not carry over to a wrong
  product on a finished step's carrier in a test.
- **What the exclusion needs.** It needs the premise that a test's verdict is the H_b event at kept ≤
  `budget`, so that nothing after it counts. Note 15 §7.9 item 4 may give that premise. The note
  already uses it to exclude (iv): the cap moved is "another item, not a form of this one's cap".
  Read the same way, F2 scores another event (H_b and no act at kept = budget). But the note makes
  neither argument, and either must also say what a grade at submit reads after a second product on
  a finished step's carrier.
- **What rests on it.** A test takes F1 only by this exclusion. The lesson's F1 is the test's,
  carried by 2.5. 4a's reduction to the undo option starts from "F2 out", and rule 3 publishes the
  result.

**Against.** The decision 2026-11-23 (its text); theory 69 §4 items 2 and 3; note 15 §7.9 item 4; m2;
`compile.ts` `productCarrier`.

**For a pass.** Derive F2's exclusion from a text whose words decide it. One option is note 15 §7.9
item 4, read as the note reads it for (iv). The derivation must state what a test's verdict reads
after an act on a finished step's carrier under 69 §4 item 3. If the decision stays the source,
quote words that reach an act after the success, and meet the wrong product it leaves. If no text
decides it, F1 against F2 is open, and 3c, the lesson's form, 4a, rule 3 and "What would change it"
say so.

### B2. 69 §4 leaves L8's dependents' channel open through the ports' declared sorts

**Where.** 4a: "Under 69 §4 the offers reveal nothing. … the offers are a function of that display
and the laws. Theory 69 §1's test for a guard is the same condition read on the offers … So 69 §4
itself closes every channel through the offers. … **Every pair (F1, U) is then inside the class**".
L8's row: "Closed by compiling theory 69 §4". The status line: "69 §4 closes every channel through
which today's offers show a commit's correctness (L8)". "What would change it": "forbidding any
display before the verdict that depends on a commit's correctness, which 69 §4 meets".

**The defect.**
- **Legality reads values.** 69 §4 item 1: "A binding is legal when the template's pick and drop law
  and the ports' declared sorts allow it." Grade 4's `law_grammar`: "one visible carrier per input
  port of the step type, each holding a value of the port's declared sort (productions.py PORTS,
  construct.fits on the values)". So the offers are a function of the products' values. A right
  product and a wrong one differ in value.
- **A wrong value of another sort closes the dependents, and a right one opens them.** The
  answer-field's language allows, in each box, "a number of at most 7 digits, a fraction, a
  decimal, a word of the item's vocabulary or an equation". On MCAS-2024-7c and NYSTP-2024-40 an
  `ans.state` product feeds a later `ans.state`. With the right product, or a wrong one of the same
  sort, the later step's binding is legal. With a wrong one of another sort (`"1/2"` or `"9/1"` in a
  box), it is not (check 2). That is L8's second channel ("the steps that depend on a wrong commit
  stay closed … while a right commit opens them"), under 69 §4.
- **The step that claims to close it conflates two tests.** 69 §1 calls an offer set a guard "if
  computing it needs to know which act is correct". 4a's criterion is that nothing shown before the
  verdict "depends on whether a commit was right". Computing offers from the display and the laws
  meets the first. It does not meet the second, because the display holds the value and legality
  reads the value's sort. So "Every pair (F1, U) is then inside the class" is not shown. Under U1 or
  U2 a player whose next step does not open can undo the slip, which is the aided attempt 4a
  describes.
- **Not measured.** Other value-dependent shapes may do the same. A product's parts are carriers
  (`product:sig#k`), and their number depends on the value (a role list of another length, for
  example). The note does not check them.
- **An argument the note could make, and does not.** The player sees their own value. If the ports'
  sorts are published to the player as instrument conventions (§7.18 rule 6), the offers tell them
  only what the display and the published conventions already do, and that may not be a
  "corrective reveal" in note 42 Q2 step 1's sense. That needs a source that the sorts are
  published to the player, and a reading of Q2 step 1 that separates it from the reveal 4a forbids.

**Against.** Theory 69 §1 and §4 item 1; grade 4's `law_grammar` and `field_templates`
(answer-field); `construct.fits`; note 42 Q2 step 1 as 4a reads it; check 2.

**For a pass.** Either derive, from sources, that an offer change that depends only on the sort of a
displayed value under published conventions is not a corrective reveal, or record the sort channel
(and any shape channel) as surviving 69 §4, measured on all items. Then restate 4a's "every pair
inside the class", the L8 row, the status line and "What would change it" to match. If a channel
survives, 4a says what it does to the undo options' comparison in 4d.

## Editorial findings

- **E1. The side commit changes 69 §4 item 1's rule text, and 3c skips that item's other sentence.**
  `67124fd7` adds to item 1 "These are an item's offers before its stopping rule ends them: at kept =
  budget the cap's form F1 offers none". That reconciles two rules, so it is a defect fix. Under
  note 103 R3 it belongs in the defect commit. It also writes into an adopted resolution a claim that
  rests on a note still in review. CLAUDE.md "How to settle" step 2 points the earlier text at a
  *resolution*. Keep at most a pointer until 110 passes. In 3c, F1 is shown to meet item 1's guard
  clause. But F1's offers depend on `budget`, which `compile.ts` computes from the traces
  (`Math.max(...methods.map((m) => m.steps.length))`), and item 1 also says "No offer depends on the
  traces". Say how the budget enters: as a parameter of the published task protocol (note 44 item 1;
  68 §1 item 1, "the stopping rule is part of the task specification"), and not as the traces
  themselves.
- **E2. Rule 8's stub and fallback clause is idle, and the gate it cites does not run on those
  items.** Those items declare budget 1 (rule 4), and at kept = 1 rule 3 offers nothing. A lesson
  refuses a wrong commit, so kept stays 0 until the right one. So no second act at a done step can
  occur on them. The clause's reason ("an item that judges it right fails the gate", via 69 §4 item
  5's route search) uses a gate and a route search that need traces, and the stub items have none
  (`stub.ts`: "a placeholder, not a skill analysis"). Drop the clause, or name the case it covers
  and a source that applies to items with no trace.
- **E3. 3c's template count, and m2's scope.** 3c says "Eleven templates pick the ports in any state
  and drop on no place that must be empty (the option chips, the number board and the fields)".
  Grade 4's laws have twelve: option-drop, number-board and ten field templates. m2's own output
  lists twelve. m2 also counts only "ports" picks, so place-drop (pick "one" in "any" state, drop on
  the chart's place labels) is left out, although its binding stays legal too. Say that 169 is a
  lower bound. m2's header cites 69 §4 item 3 for committed products staying visible. Item 3 is
  about wrong products. A right product stays on the display by `display`, which check 1 confirms
  (0 missing).

## Handed on

- **Durations builder:** `durations.py` still says "priced at budget + 1 while theory 110 §4a leaves
  open" (lines 48 and 250) and "F2 is covered" (line 255). If 3c passes, the cap is F1 in every mode
  and kept ≤ `budget`, and the pricing follows.
- **Item compiler (69 §4):** B2's sort channel is a property of 69 §4 item 1 with grade 4's declared
  sorts. It belongs in the compiler's account as well as here.

## Earlier rounds' findings

| Finding | Status at `67124fd7` |
|---|---|
| Review 13 B1 (the `alive` channel; rule 9 incomplete) | Resolved: L8 lists it, 69 §4 item 1 closes it, rule 9 is withdrawn. B2 here is a different channel, which survives 69 §4. |
| Review 13 B2 (two offer rules at once) | Resolved: 3c and 4a derive under 69 §4, and today's offers are named where results carry over. The F2 exclusion made under it has B1. |
| Review 13 E1 ("six" after seven forms) | Resolved ("the same seven apply"). |
| Review 13 E2 (4d's U3 sentences predate rule 9) | Resolved: 4d labels the runs as today's offers and says what 69 §4 does to them. |
| Review 13 E3 (3b against rule 9 without a pointer) | Resolved in `67124fd7`. |
| Review 13 E4 (31,327 without its denominator) | Resolved: cites review 13's rerun, which counts both. |
| Review 13, handed on (durations' budget + 1) | Open: see Handed on. |
| Review 14 B1 (rule 9 and L8 not read against 69 §4) | Resolved: 69 §4 items 1–3 quoted, 3b points to the pick and drop law (69 §5), rule 9 withdrawn, and the pending measurement replaced by m2. |
| Review 14 B2 ((β)'s exclusion fails (α) too) | Resolved by withdrawal. Rule 8 now rests on 69 §4 item 2 for compiled items (E2 on its stub clause). |
| Review 14 E1 (3b stale) | Resolved in `67124fd7`. |
| Review 14 E2 ((β) lacks the dependents' half) | Moot: (β) is withdrawn. |
| Review 14 E3 (session's one-submission citation) | Resolved: 3e cites note 42 Q2 steps 2 and 3, and `session.ts` cites 3e. |
