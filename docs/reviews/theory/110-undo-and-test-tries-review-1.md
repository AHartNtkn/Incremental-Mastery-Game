# Theory review 1 of note 110: tries per commit site in every mode (round 1, reader A)

- **Reviewer:** thread "Review note 110 round 1 (reviewer A)", reader A of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 1: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `8ca44f12`
  (the whole note, new text) and its index row.
- **Checked against:**
  - [note 68](../../theory/68-lesson-refusal-bound-resolution.md) §§1–5 and the decisions
    2026-11-26 "A lesson item allows three tries at each commit site" and 2026-11-30 "Every lesson
    and guide is bounded at each commit site, over all methods";
  - note 44 item 4 and its finiteness paragraph; note 46 R3; note 67 §4 (as amended) and the
    decision 2026-11-30 "Durations price each mode as the engine runs it, and refuse unbounded
    items (durations review 2)"; `docs/reviews/tools/durations-review-2.md` (D2);
  - the session's code at `8ca44f12`: `interfaces/src/engine/session.ts`, `guide.ts`,
    `compile.ts` (`apply`, `enabled`, `budget`, `site`), `interfaces/scripts/compile_items.ts`,
    the hand-written items `game/src/content/stub.ts` and `fallback.ts`, and
    `game/src/ui/ItemRunner.tsx`;
  - CLAUDE.md rules 1, 2, 8 and 12; `docs/research-asks.md` A4 (evaluate every option first).
- **Method.** [`110-undo-and-test-tries-review-1-check.py`](110-undo-and-test-tries-review-1-check.py)
  (same directory; reads git objects only) reproduces every quote below and runs an exhaustive
  model of §5's rule on chain items of 1 to 3 sites in lesson and test mode, under the text's
  reading of rule 3 and a charitable one.

## Question

Does note 110's rule bound every run in every mode, with the bounds §4 states? Is the rule derived
from the governing texts and sources, or a convention presented as a reading?

## Verdict

Not accepted.
- **B1** is blocking, with **live instances**: the rule as written leaves test runs unbounded on
  compiled items, and leaves every mode unbounded on the game's hand-written items.
- **B2** is blocking: counting a withdrawn accepted commit as a try is an extension of 68 §5's
  sources, presented as "not a new choice", and under 68 §5's own minimax it loses to an option
  the note does not evaluate.
- **B3** is blocking: the value for tests (three tries, two undos per site) is taken from a range
  about encoding after feedback, which a test does not give, and 68 §5 says tests are not
  changed there. No derivation for tests is given.
- **E1 to E4** are editorial.

Verified: on lesson and guide runs of compiled items, §5's rule gives exactly §4's bounds (tries
3s, undos 2s, refusals 2s + 1) in the model (check item 2, lesson rows, s = 1 to 3; one method,
so the multi-method count over all methods is not exercised). The test cap at commit (rule 4) is
sound for compiled items: it gives no feedback, and with undos bounded it keeps commits at most
budget + 2s ≤ 3s, since budget is the longest method's length (`compile.ts:513`) and s counts the
sites of every method.

## Blocking findings

**B1. §3's premise that an accepted commit closes its site is false in a test and for the
hand-written items, so rule 5 does not bound those runs.**

- **What the note says.** §2: "A site holds at most one accepted commit, and after it no further
  act happens there." §3: "Its last try was accepted. No further try may happen at that site. The
  only act that would lead to another is an undo of that commit." Rule 3: "An undo is declined when
  the commit it would withdraw was the third try at its site." §4: tries at most 3s, undos at most
  2s, in every mode; §5 rule 5 publishes `cap.tries_per_site = 3`.
- **Compiled items in a test.** A wrong commit is kept but does not enter `done`
  (`compile.ts:405`), and `enabled` offers every step not in `done` (`compile.ts:384`). So the
  site stays offered after an accepted wrong commit, as durations review 2 D2 measured ("the step
  stays enabled"). Without any undo a test can make a fourth, fifth … commit at one site, up to
  `budget`.
  - Under rule 3's text ("the third try"), the undo of a fourth try is allowed. Commit four times
    at site X (kept 4 ≤ budget), undo the fourth, commit, undo, and so on: unbounded. The model
    finds this on every chain item with budget ≥ 2 (check item 2, "test … try =3 … False":
    unbounded). Grade 4's compiled items have budget = the longest method's length, so this is
    nearly every item; MCAS-2024-25 (budget 11, the D2 probe) is one.
  - Under the charitable reading (declined from the third try on), runs are bounded and the
    totals 3s and 2s hold, but one site takes up to budget + 2 tries (model: 4 at s = 2, 5 at
    s = 3). `cap.tries_per_site = 3` is then false for tests.
- **Hand-written items, every mode.** `stub.ts:118`, `stub.ts:139` and `fallback.ts:43` declare
  `budget: Infinity` and one site per item (`site: (_s, m) => m.kind`), and the answer move
  accepts any integer at any time (`stub.ts:54`). In a test, rule 4 never fires (kept never equals
  Infinity), and nothing in rule 5 declines a fourth commit at the one site: this is D2's own loop
  (500 wrong commits kept) with no undo needed. In a lesson, a right answer entered again and
  again is accepted each time, a try each time, and no rule declines it. These are the items the
  game plays today, and the decision "Every lesson and guide is bounded at each commit site, over
  all methods" made their one-site declaration the session's bound.
- **Against.** Note 44 item 4 (every charged execution finite); §1.1 of the note itself ("Some
  bound must exist in every mode"); §4's "Every run is finite"; note 67 §4's test price (budget
  commits plus `cap.undo.test`), which holds only if `cap.undo.test` is a bound.
- **For a pass.** Derive the rule from what the session actually offers in each mode, not from
  the lesson's one-accepted-commit-per-site shape. One construction that closes both instances:
  in every mode, a commit at a site that has no tries left is declined (it is not a try, and the
  reason names the bound, so it gives no feedback on correctness); the model then gives 3s, 2s
  and 3 per site in a test too (check item 2, "True" rows). Whatever is chosen, its bounds have to
  hold for items whose site is not a trace step, or the note has to say such items cannot run in
  that mode.

**B2. Counting a withdrawn accepted commit as a try is an extension the sources do not make,
and under 68 §5's minimax it is dominated in a lesson by an option the note does not evaluate.**

- **What the note says.** §1.3: "The studies count responses to a question, whatever happened to
  the earlier response." §2: every commit is a try, undo does not give it back; "This is 68 §5's
  own unit, applied to the act that 68 did not consider. It is not a new choice."
- **What the sources say.** 68 §5 says only that in each study "a try is one response to one
  question". None of the three studies has a way to withdraw a response; in a lesson an accepted
  commit is a right one, and in those designs a right response ends the question. "Whatever
  happened to the earlier response" is not in 68 or in the studies. Treating a withdrawn right
  response as a try extends the range past what was studied, as 68 §5 does for the guided walk,
  where it says so ("This extends the range beyond what the sources studied, and it is stated as
  such"). Note 110 states the opposite ("It is not a new choice").
- **It changes lesson outcomes, against 68's derivation.** A lesson at one site: right, undo,
  wrong, wrong. Under note 110 the second refusal is the third try and ends the item, failed,
  after two refusals with reasons. Under 68 as written (refusals counted) a fourth response is
  allowed and can pass (check item 3). 68 §5's declared range is about tries after "a refusal with
  its reason" ((i), (ii)), and its t ≤ 2 case is exactly this: "Some law in the range encodes the
  unit only at a third try", so the item "ends one try short and fails the lesson", at a regret of
  at least a lesson attempt. The option the note does not evaluate (count refusals per site as 68
  does, and bound undos separately, e.g. at most two per site) is finite too, and its regret is a
  bounded number of commits. By 68 §5's own comparison that option beats the note's in lesson
  mode, unless the range is read as counting the withdrawn right commit as a try with feedback,
  which is the unsourced step.
- **Against.** CLAUDE.md rules 1 and 2 (no invention; an unsettled question is researched);
  note 46 R3 (a sourced convention or a minimax over a declared range); research-asks.md A4's
  practice of evaluating every option before deciding.
- **For a pass.** List the options for counting undone commits (at least: every commit is a try;
  refusals only, with a separate undo bound; no undo of an accepted lesson commit), evaluate each
  under 68 §5's declared range and note 44's U and H, and either show one is best or state the
  extension as an extension with its source, as 68 §5 does for the guide.

**B3. The test's values (three tries and two undos per site) are not derived.**

- **What the note says.** §1.3 applies 68 §5's value to tests; §1.1 says a test is charged too;
  "What would change it" names a source showing "a different try count fits a test (no feedback)"
  as an open end.
- **Why it is not derived.** 68 §5's range is about the encoding a practice item gains from tries
  after a refusal with its reason. A test gives no feedback (§1.5), so (i)–(iii) say nothing
  about it, and 68 §5 ends: "Scored tests (§4 item 3) are not changed here." In a test, the only
  models the texts give are note 44 (each allowed act raises U and H) and note 42 (whose
  certificate does not depend on such counts, 68 §1.4); 68 §2 found that under those alone the
  smallest bound is weakly best. On that reasoning a test's undo bound would be the smallest that
  keeps whatever undo in a test is for, and nothing in the note says what that is or why it is
  two per site. "What would change it" admits the value has no source for tests rather than giving
  the derivation.
- **Against.** CLAUDE.md rules 1 and 2; note 46 R3; 68 §5's last line.
- **For a pass.** Derive the test's bound from the texts that govern tests (note 44, note 42, the
  decision on marks from the log, and whatever purpose a test's undo serves), with the options
  evaluated (no undo in a test; undo within the kept cap only; per-site tries), or state the value
  as a sourced convention with its source.

## Editorial findings

- **E1. The guided walk has one more site than §4 counts.** After the script ends, `guide.ts:45`
  still judges a commit, refuses it ("The guide is finished.") and the session counts it at
  `guide:<script.length>` (`session.ts:167`), a site outside the s_g directed steps. The game's
  runner disables the widget then (`ItemRunner.tsx`, `guideDone`), so ordinary use cannot reach
  it, but §4 states the bound for the session. Say that the session declines commits once the
  walk is done, or count that site.
- **E2. §3's claim about the cap commit is stated for verdicts only.** "Declining that commit …
  removes no outcome that could be reached at submit" is true of the verdict, but by §1.6 an
  over-cap commit then undone leaves a mark in the log. Declining removes that mark from the
  reachable logs. Say the claim is about verdicts, and why the lost marks do not matter.
- **E3. The status line and index row omit `cap.tries_per_site`**, which rule 5 also publishes.
- **E4. Rule 3's "the third try" should say "the third or a later try"** if §3's argument is to
  carry (see B1); as written it reads as the third only.

## Earlier rounds' findings

None: this is round 1.
