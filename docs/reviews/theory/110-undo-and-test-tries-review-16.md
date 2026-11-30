# Theory review 16 of note 110: bounding every act at a commit site, undo and the test's cap (round 8, reader B)

- **Reviewer:** thread "Review note 110 round 8 (reviewer B)", reader B of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 16: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 15). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `67124fd7`
  (round 8: defect commit `5156a68d`, note 103 R2 method (b); side commit `67124fd7`, R3), its
  index row, its measurement [m2](../../theory/110-measurements/m2-display-offers-at-cap.ts), and
  the side commit's edit of theory 69 §4 item 1.
- **Checked against:**
  - every finding of reviews [13](110-undo-and-test-tries-review-13.md) (reader A, `ae13bc85`) and
    [14](110-undo-and-test-tries-review-14.md) (reader B, `1f47ceae`), one by one (table below);
  - note 103 R2 and R3; note 107 R1 and §3; note 46 R3; note 42 Q2 steps 1–3 and Q3; note 68 §1
    item 3, §4 and §5; note 15 §7.16 rule 5 and §7.9 item 4; theory 69 §1, §2, §4 and §5 and the
    decision 2026-11-26 "Compiled items take their offers from the display; until then the gate
    report says so"; note 105 as adopted (decision 2026-11-30 "Research asks meet note 105's
    usability rules (R1-R5, R7, R8)"), R5 (c) and **R7**; `docs/research-asks.md` A2 and A4;
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)" and 2026-11-24
    "Interfaces never perform a step that is a skill" (Consequences);
  - the code: `interfaces/src/engine/compile.ts` (`enabled`, `apply`, `display`, `budget`, `grade`),
    `interfaces/src/engine/session.ts`, `game/src/ui/ItemRunner.tsx`, `game/src/content/stub.ts` and
    `fallback.ts`, `game/src/core/blame.ts`, `game/src/core/review.ts`, `procedure/durations.py`,
    `procedure/owners.json`; grade 4's stored laws (`translation.json` `conventions.laws` and
    `conventions.law_grammar`).
- **Method.** Reading, plus
  [`110-undo-and-test-tries-review-16-check.ts`](110-undo-and-test-tries-review-16-check.ts) (run from
  the repository root as its header says; writes nothing): m2 re-measured by another route. Each
  compiled item's script is run in a real test `Session` to its end; the state is kept only if
  kept = budget and `item.grade` passes; then, for each script step whose template's law picks
  `ports` in state `any` and has no drop or drops among persistent targets (`vocabulary`, `board`),
  every input carrier (`spec.operands`) is looked up on `item.display` at that state.

## Question

Does round 8 resolve every finding of reviews 13 and 14? Are the author's claims true: 3c is derived
under theory 69 §4; at a passing state at kept = budget an act is legal on 169 of 172 items (m2), so
F2 fails a success, is excluded by the 2026-11-23 decision, and a test takes F1; a lesson takes F1
by 2.5; F1 is not a guard under 69 §1; 4a reduces to the undo option and 69 §4 items 1 and 3 close
every channel, `alive` included; L8 is recorded as a gap of the pre-69 compiler; rule 9, (α) and
(β) are withdrawn; rule 8 stands on 69 §4 item 2 and on rule 5 read on the gates' routes? Does what
stays open take a proper A4 exit? Read fresh, does the note follow its governing texts?

## Verdict

**Fail.** One blocking finding:

- **B1.** The note takes research-ask construction exits by name (A4's first exit for undo in
  lessons and tests, an A2 stop for the test leg, A4's second exit for 2.5's framing, U4 and the
  guide) with no `ask.py` draft committed. Note 105 R7, adopted: "a note that takes a construction
  exit without a committed draft fails".

Seven editorial findings, E1 to E7. By note 107 R1 they would fail the round on their own.

**What holds.**
- **m2, re-measured.** Through a real test session and the item's own `display`: 179 compiled, 7
  with a script shorter than the budget, **172** passing at kept = budget after the script, and on
  **169** of them a script step's own binding is still legal there (every input carrier on the
  display, at least one input, 0 open-template steps with an input off the display). The 3 misses
  are `card-drop` and `place-drop` items (pick `one`). This is m2's count exactly, by another route.
- **3c is derived under 69 §4.** 69 §4 items 1–3 are quoted, the offers at kept = budget are read
  from the stored laws, and today's offers are kept apart, each carried result saying so (review 13
  B2, review 14 B1).
- **The test's F1.** With acts offered on passing states at kept = budget, (ii), (iv), (v)–(vii) are
  excluded as before, and F2 fails runs whose state passed within the budget. The exclusion's
  conclusion holds (E4 on its bridge from the decision's text).
- **The lesson's F1 by 2.5.** A lesson keeps only right acts, each narrowing `alive`, and `budget` is
  the longest method's length, so a lesson state at kept = budget has every alive method complete and
  passes. A test reaches the same item state with the same commits, 69 §4's offers do not read the
  mode, and the test's form is derived without the lesson, so 2.5 forces the lesson to offer nothing
  there. No other assignment satisfies both 2.5 and the test's F1. Sound.
- **69 §4 closes the `alive` channel.** Item 1 says "No offer depends on the traces or on which
  method is alive", item 3 keeps a wrong product in a test, and `ItemRunner.tsx` enables a test's
  Done whatever the state (`disabled` only for a guide not done). So review 13 B1's third channel is
  closed by the decided rule (E2 on how 4a words the condition).
- **L8** lists the three channels with their measured counts and says they close by compiling 69 §4.
- **Rule 9, (α) and (β)** are withdrawn in 3b, 4a and §5, so reviews 13 B1/B2 and 14 B1/B2, which
  were about them, have no object left.
- **Note 103.** Round 7 was (a), round 8 is (b), and the side items are in a separate commit (E5 on
  one of them).

## Measured

| Check | Result |
|---|---|
| Open templates in the stored laws (pick `ports`, state `any`; no drop, or among `vocabulary`/`board`) | **12 of 17**: option-drop, number-board and ten fields |
| Script run in a test `Session` | 179 compiled; script shorter than budget 7; passing at kept = budget 172 |
| A script step's own binding legal at that state (inputs on `display`) | **169 of 172**, all with at least one input carrier; 0 open-template steps with an input off the display; misses: `anchor-card.largest_left`, `anchor-card.put` (card-drop), `anchor-pv.place_of` (place-drop) |

## Blocking findings

### B1. Construction exits are taken by hand, with no committed draft (note 105 R7)

**Where.** 4d, *Together*: "Maximin and minimax regret tie every option … This is A4's first exit
(infinite or tie), as in 68 §4." 4d, *Test*: "So the test leg stops at two inputs (A2)". 2.5,
*Undo*: "A4's second exit: the row's text decides the framing." 4c, U4: "A4's second exit excludes
it with U0. No ask is built." 4d, the guide: "**The guide takes U3** (A4's second exit)." 4e:
"The learner quantities are research Claude does (CLAUDE.md rule 9), not asks."

**The defect.**
- **The rule.** Note 105 R7, in force by the decision 2026-11-30 "Research asks meet note 105's
  usability rules (R1-R5, R7, R8)": "When the construction stops at an exit (A1's …; A2's, A3's and
  A5's exits to A2; A4's; …), its draft, with every step it reached and the step that stopped it, is
  committed with the note that states the exit." Its residual: "A note that runs the steps by hand
  and never uses `ask.py` … The theory reviewers' brief names the first …: a note that takes a
  construction exit without a committed draft fails."
- **The note runs the steps by hand.** The pending decision (undo in lessons and tests, options U0
  to U4, status quo U0) is an A1 decision, and the note states A2, A4 and A4-exit outcomes for it.
  `docs/ask-drafts/` holds no draft for it, and no commit of note 110 added one. Note 68 §4, which
  110 cites as its pattern ("as in 68 §4"), ran the same kind of decision through `ask.py`
  (`lesson-refusal-cap.json`, A1–A4). Theory review 4 of note 106 (B3) failed a round on the same
  residual.
- **Why it is not form only.** `ask.py`'s A1 and A2 (R1, R2) make the author name CLAUDE.md's
  governing rows and dispose of every unit they list, and quote each constraint row. That is where
  a missed governing text would surface for the undo decision, and where the tie's inputs (the
  declared class, 68 §5's range) would be quoted rows rather than prose. The A4 tie exit also has a
  stated consequence (research-asks A4; note 107 §3: "on a tie it makes the objective for that
  regime the research question, restarting at A1"); a saved draft is the record that this restart
  is pending, which 4e now carries only in prose.

**Against.** Note 105 R7 and its residual; the 2026-11-30 decision adopting it; note 68 §4 and
`docs/ask-drafts/lesson-refusal-cap.json`; `docs/research-asks.md` A4 (its first exit); note 107
§3; theory review 4 of note 106, B3.

**For a pass.** Build the undo decision with `procedure/ask.py` through the step where 110 stops
(A1–A4, the tie exit recorded by the tool, and the test leg's pending inputs at A2 if the tool takes
that exit), commit the saved draft with the note, and cite it in 4d and 4e. Where an exit named in
2.5, 4c or the guide's leg is a separate decision, either give it its draft or say why it is not a
construction exit (for example, a derivation from a decided text that runs no ask construction).

## Editorial

- **E1. "Eleven templates" is twelve.** 3c: "Eleven templates pick the ports in any state and drop
  on no place that must be empty (the option chips, the number board and the fields)." The stored
  laws give twelve (option-drop, number-board and ten fields), and m2's own output lists twelve
  templates.
- **E2. 4a's condition, read literally, fails under 69 §4 too.** 4a: "a pair is inside the class
  only if nothing the test shows before the verdict depends on whether a commit was right." Under
  69 §4 item 3 the display shows the product a wrong act expresses, which differs from the right
  one, and item 1's legality reads the product's sort ("each holding a value of the port's declared
  sort", `law_grammar`), so later offers can differ by what was typed. What the argument needs, and
  what 69 §1 states ("computed from the public display and the instrument conventions alone"), is
  that, given the acts the player made, nothing shown depends on the checker's verdict. Word the
  condition that way, so that 69 §4 meets it as stated.
- **E3. F1's "not a guard" quotes half of 69 §1's test.** 3c quotes "a guard if computing it needs
  to know which act is correct". The sentence before it is "An offer set is legitimate if it can be
  computed from the public display and the instrument conventions alone", and 69 §2 item 1 calls the
  traces "the checker's private knowledge". F1 reads `budget`, which `compile.ts` computes from the
  traces (`Math.max(...methods.map((m) => m.steps.length))`). The note cites 68 §1 item 1 ("the
  stopping rule is part of the task specification"); say also that the specification is published
  (note 44 item 1, "the published task protocol"), so `budget` is public and F1 passes both halves.
  The game's runner does not show the budget today (`ItemRunner.tsx`; only `interfaces/src/main.tsx`
  shows "kept of budget"): handed on.
- **E4. F2's exclusion rests on a reading the note can derive.** The 2026-11-23 decision says
  lessons and reviews "are scored on what the player actually demonstrates", "not harsh". It does
  not say by itself whether a wrong act after a success within the budget is part of what is
  demonstrated; the note supplies that as a reading ("What would change it"). The texts already fix
  it: a test is "graded at submit" on its state (69 §4 item 3), `grade` is a function of the state
  (3e), and on the 7 items whose script is shorter than the budget a test can reach a passing state
  below the cap, act wrongly after it, and still pass. F2 would score the same demonstration (a
  success, then a wrong act) as a pass below the cap and a fail at it, by the count alone. Add that,
  and the exclusion no longer turns on a reading.
- **E5. The side commit changes an adopted rule's text on a note in review.** `67124fd7` adds to
  theory 69 §4 item 1: "(These are an item's offers before its stopping rule ends them: at kept =
  budget the cap's form F1 offers none, note 110 3c, in review.)" 69 is a resolution adopted by the
  2026-11-26 decision, and the clause narrows its rule's scope and states F1 as fact. That is not a
  citation fix (note 103 R3 classes it as side), and if 110 fails, 69 carries a rule that nothing
  adopted. Word it as a pointer ("note 110, in review, derives that …") or carry it into 69 with
  110's adoption.
- **E6. Rule 8's stub clause is idle and cites a text it says does not apply.** For the stub and
  fallback items, rule 4 sets budget 1 and rule 3 offers nothing at kept = 1, so a second act at a
  done step cannot be made there (3c says so). The clause's source is "note 15 §7.16 rule 5 read on
  the routes the gates check (69 §4 item 5 …)", while the same sentence says 69 does not govern those
  items; they store no trace, and no gate runs on them (no gate or conformance call in `game/src`).
  Say the clause is implied by rules 3 and 4 there, or drop it, or give a source that governs those
  items.
- **E7. (iv)'s exclusion still cites a run on today's offers only.** 3c's (iv): "172 of 179 compiled
  items reach `budget` + 1 kept commits on a passing state … (m1 item 2, today's offers)". The rest
  of 3c derives under 69 §4 (review 13 B2 asked that each carried result say whether it holds
  there). The exclusion needs one such run, and under 69 §4 it exists wherever the first step's
  template is open (the wrong product stays, the binding stays legal); say so.

## Handed on

- **Durations builder:** `procedure/durations.py` lines 48 and 250 still price a test at
  `budget + 1` "while theory 110 §4a leaves open … F1 … or F2". Round 8 derives F1 (kept ≤ budget).
  Nothing to change until 110 is adopted; then the price follows.
- **Game runner:** if E3's reading is taken, the budget is part of the published task, and the
  game's `ItemRunner.tsx` does not show it.

## Earlier rounds' findings

| Finding | Status at `67124fd7` |
|---|---|
| Review 13 B1 (L8 misses `alive`; rule 9 leaves it) | Resolved: L8 lists the `alive` channel with its count, and 69 §4 item 1 closes it; rule 9 is withdrawn. |
| Review 13 B2 (two offer rules at once) | Resolved: 3c, 4a and rule 8 derive under 69 §4, and today's offers are named where a count uses them (E7 on one). |
| Review 13 E1 ("six" after seven forms) | Resolved: "Of the seven". |
| Review 13 E2 (4d's U3 sentences predate rule 9) | Resolved: 4d says the runs use L8's reveal and what holds under 69 §4. |
| Review 13 E3 (3b without a pointer) | Resolved: 3b points to 69 §4's laws and to rule 9's withdrawal. |
| Review 13 E4 (31,327 cites a check without its denominator) | Resolved: cites review 13's rerun. |
| Review 13, handed on (durations; compiler) | Durations: open, see Handed on. Compiler: unchanged, the gate report says it. |
| Review 14 B1 (rule 9 and L8 not reconciled with 69 §4) | Resolved: 69 §4 items 1–3 quoted, L8 closed by 69, rule 9 withdrawn; 4a's pending measurement is gone, since m2 answers it. |
| Review 14 B2 ((β)'s exclusion fails (α) too) | Resolved by withdrawal; the routes reading survives only in rule 8 (E6). |
| Review 14 E1 (3b stale) | Resolved. |
| Review 14 E2 ((β) states only the step's half) | Moot: (β) withdrawn. |
| Review 14 E3 (one-submission source) | Resolved: 3e cites note 42 Q2 steps 2 and 3. |
| Review 14, handed on (session owner) | Resolved with E3; rule 9's landing is moot. |
