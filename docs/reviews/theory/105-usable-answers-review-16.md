# Theory review 16 of note 105: what makes every answer to a research ask usable (round 8, reader B)

- **Reviewer:** thread "Review note 105 round 8 (reviewer B)", reader B of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 16: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 8 at `ca73635f`
  (method (b) of note 103 R2: R6 rederived whole). The round changed R6, R8 brief 5, §6's R6 row,
  §7's `puzzle-set-standard` and `research-asks.md` items and the status line.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A4's output and three exits as they stand, A5, A6);
    `procedure/ask.py` (A6's refusal of a cut whose sides select one option); every draft under
    `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 1, 2 and 11 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked", 2026-11-30 "A question a well-defined
    question can settle goes to the researchers" and 2026-11-30 "A course's puzzles are a maximal
    feasible set (note 95)";
  - notes 46 (R3), 68 (§§4, 5), 95 (status line, §4) and 103 (R2);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 (§§3 to 5) with its drafts and reviews;
  - reviews 1 to 14 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-16-check.py`](105-usable-answers-review-16-check.py)
  (same directory; reads git objects only) prints every quote below, each stored draft's objective
  and operating-point rows with its A4 verdict, and the kind of the row that holds rule 7(a). It
  runs R6's closure on `pick-star-ports` with (O_L) entered as one option, shows a two-option table
  where the per-context class and a summed objective disagree, and checks over 21,076 finite
  option sets that weak dominance always leaves an undominated option (0 exceptions). I ran
  round 8's R6 on note 102 and on each stored draft with an A4.

## Question

Does round 8's R6 do what it says on the stored cases, and are the findings of reviews 13 and 14,
and through them reviews 1 to 12, resolved?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**. It reopens reviews 5 F2 and 6 F1.
- **B2** is blocking, with **no live instance**.
- **B3** is blocking, with **live instances**: `pick-star-ports` (note 104 §5) and `pick-reading`.
- **E1 to E5** are editorial. None changes an act on a stored case.

Every blocking finding of reviews 13 and 14 is resolved in the text.

## Blocking findings

**B1. Case 4 ends by running the dominated status quo. That is the one choice §3 item 2 and R6's
own "Why" exclude, and reviews 5 F2 and 6 F1 failed it before. No live instance.**

- **What case 4 says** (check item 1): "If that research note finds no sourced way to choose what
  runs among the undominated options, the dominated status quo keeps running, and the note states
  its cost."
- **What the note says elsewhere.**
  - §3 item 2: "An act that another beats on every reading is never chosen".
  - R6's "Why": "Dropping a dominated option needs no convention."
  - Review 6 F1: "Keeping it is itself a choice under ignorance, and the one dominated choice".
    For a pass, it asked either for the beaten status quo never to be kept, or for "a source that
    admits a dominated interim act" and a restated §3 item 2.
  - Round 8 adopted review 13 E5's suggested wording ("the beaten status quo, with its cost
    stated") but gave neither the source nor the restatement.
- **The commonest form of case 4 needs no convention.** In 102's shape the status quo is dominated
  by exactly one undominated option. Option 2 dominates S, and option 1 does not.
  - Replacing S with option 2 is at least as good on every reading, so by R6's own "Why" it borrows
    no convention.
  - Restarting with option 2 as the status quo gives exactly two undominated classes with the
    status quo in one. That is the third exit: the ask that rule 2 and the 2026-11-30 decision send
    to the researchers when the remaining choice turns on a fact.
  - Case 4 instead refuses that ask and can end on S. S refuses the 147 repeated-input steps that
    option 2 commits.
- **Live instance: none.** 102's decision now runs through note 104, whose `pick-set-or-ordered`
  drops S by the second exit, so the fallback is not reached on a stored case.
- **For a pass:** do one of these.
  - Make the end state an undominated act. Where exactly one undominated class dominates the status
    quo, it replaces the status quo, and the construction restarts with it. Where several do,
    state what runs and why without keeping the dominated act.
  - Or give a source that admits a dominated interim act, and restate §3 item 2 and the "Why" to
    match.

**B2. R6 makes each context of the operating point a reading. Where the objective row aggregates
over the operating point, that changes what A4 compares, and R6 gives no source for the change. No
live instance.**

- **What A4 compares.** A4 records "the option's objective value or bounds" at the operating point:
  one value per option (check item 2). Round 8 replaces this with a vector over contexts. "A
  reading is one context of the operating point … together with a value of each input". Its
  reason is a description, not a source: "Reading 'better' across contexts is what the stored
  comparisons do".
- **Where that matches the objective.** Note 104's drafts score with the `menus` row ("pick among
  feasible menus by information minus search price"), which is stated per menu, that is, per
  context. There, per-context dominance is what the objective says. Review 13 B1 asked how
  contexts are read "and with what source", and for these drafts the answer holds.
- **Where it does not.** Two stored drafts score with "gain (long-run average of value-weighted
  recall …)", an aggregate over the course: `lesson-refusal-cap` and `regime-l-terminal-value`.
  - Two options that trade off across contexts but are ranked by the sourced aggregate are
    "unseparated" under R6. Check item 2 shows (3, 3, 0) against (2, 2, 1), summed 6 against 5.
  - With the status quo in one of two classes, R6 then reaches the third exit. That builds an ask
    on a value the inputs already fix, which R3 ("A4 must try the derivation first") and A4's
    second exit forbid.
  - Treating contexts as Milnor's states also borrows a criterion for combining them. That is the
    convention §3 item 2 says is taken only from a source.
  - Both stored gain drafts tie or are infinite on every option, so neither exit changes today.
- **For a pass:** a context is a reading only where the objective row is stated per context. Where
  the row aggregates over the operating point, the option's value is that aggregate, as R6 already
  says for a learner range. Name this in R8 brief 5.
- **A related point to settle in the same sentence.** "The operating-point instance" is singular.
  `regime-l-terminal-value` has three (L1, L2, L3), and `lesson-refusal-cap` is evaluated "on both
  instances". Say whether each operating-point instance's contexts are readings.

**B3. The tool cannot compute the first exit for an infinite family with no best member, which is
the case R6 names. Live instances: `pick-star-ports` (note 104 §5) and `pick-reading`, both
through (O_L).**

- **What the note says.**
  - Families: "An infinite family is compared by a stated argument over its parameter."
  - Mechanism: the tool "for an infinite family, takes the stated argument as one entry; A4's
    artefact gives each pair's kind (dominates, with the winner; ties; unseparated)", and it
    "computes … the exit". The first exit then fires when "no option is undominated … as in an
    infinite family with no best member, note 104 §5's `*` ports".
- **Why the tool cannot compute it.** None of the three kinds says "every member is dominated by a
  later member". The family entry can record only how (O_L) stands against another option.
  `pick-star-ports` records (O_L) as "Above (H_D), and rising strictly with L … no L attains a
  maximum".
- **What the tool then does.** Entered as one option that dominates (H_D), (O_L) is the one
  undominated class, and the tool decides it by the second exit (check item 3). But (O_L) is not
  one setting, and note 104 §5 and the stored verdict (`infinite_or_tie`) need the first exit.
  `pick-reading` carries the same (O_L).
- Review 14 B2 asked for the families sentence to be restored. It is restored, and that part is
  resolved. This is the mechanism behind the sentence.
- **For a pass:** give a family entry its own kinds and state what the tool computes from each:
  - a best member m: the family enters as m;
  - every member dominated by a later one: no undominated member, so the first exit;
  - members unseparated from one another: refused, narrowed by a research note.
  Put the argument's correctness in R8 brief 5, where it already is.

## Earlier rounds' findings

- **Review 14 (round 7, reader B).**
  - B1 is resolved. Weak dominance drops, with the correct reason. 102's S is dominated, and the
    note 104 drafts keep their exits: `pick-set-or-ordered` and `pick-fixed-ports` take the second,
    `pick-star-ports` and `pick-reading` the first (B3 aside).
  - B2 is resolved in the text; its mechanism is B3 here.
  - E1 is resolved ("taking the first case that applies"). E2 is resolved: the scoping sentence is
    gone. E3 is resolved: a learner range is not a reading, and it is named in the residual and in
    brief 5. E5 is resolved: both sentences are struck (see E4 here). E6 is resolved: a refusal is
    an exit that saves.
  - E4 is resolved for the **Governs:** line and note 95's status line. Note 95 §4 is missed (E5
    here).
- **Review 13 (round 7, reader A).**
  - B1 is resolved for the weak drop. The "with what source" part holds for per-context objectives
    and is B2 here for aggregate ones.
  - B2 is resolved: A4 records "dominates, with the winner", and the tool closes it.
  - E1 is resolved, though one cited example is mislabelled (E1 here). E2 and E4 are resolved.
  - E3: as review 14 E4 above.
  - E5 was answered with the wording it suggested, and that wording reopens reviews 5 F2 and 6 F1
    (B1 here).
- **Reviews 5 F2 and 6 F1** are reopened by case 4's end state (B1).
- **Reviews 1 to 12 otherwise** stay resolved as reviews 13 and 14 recorded.
  - Round 8 touched none of R1 to R5, R7 or §§1 to 4.
  - Review 8 F2 (a tie among some undominated options) holds: case 3 sends a tied class to the
    first exit.
  - Reviews 7 F1, 8 F1 and 9 and 10 F1 stay moot: case 4 borrows no minimax.

## Checked (holds)

- **Weak dominance as R6 now uses it** is irreflexive and transitive. On a finite option set it
  always leaves an undominated option (check item 7: 21,076 sets, 0 exceptions). The first exit's
  "no option is undominated" can therefore arise only in an infinite family, as the note says.
  Ties compose with dominance, so merging tied options before the closure is safe.
- **The reason for the drop.** "Never the only best act under any of them" is right, and so is
  "no answer can select it": `ask.py` refuses a cut whose two sides select the same option.
- **102.** Options 3 and 4 are excluded; S is dominated by option 2; options 1 and 2 are
  unseparated. That is case 4, so no ask is built and D4 cannot occur (B1 is only about the end
  state).
- **The stored drafts.**
  - `pick-set-or-ordered`: second exit.
  - `pick-fixed-ports`: second exit, deciding (H). Each narrower option is "below … and higher at
    no context".
  - `pick-star-ports` and `pick-reading`: first exit in the text (B3 for the tool).
  - `lesson-refusal-cap`: its status quo is excluded by the finiteness constraint, and the finite
    options tie, so the first exit.
  - `carrier-per-act`: a tie, so the first exit.
  - `regime-l-terminal-value`: the first exit, as stored.
- **104 r4 F2** ((H⁻_b) and (H) tie) and **note 100 round 9's declared (H⁻)** read as before.

## Editorial (no change to an act on a stored case)

- **E1. Rule 7(a) is not a constraint row in the drafts R6 cites for it.** The Exclusions bullet
  names "`pick-fixed-ports`'s (S) under rule 7(a)" as "an input row of kind constraint". In
  `pick-fixed-ports`, `pick-set-or-ordered`, `pick-star-ports` and `pick-reading`, rule 7(a) is
  the `fidelity` row, of kind **objective** (check item 4). "On the cases" calls the same (S)
  "dominated" in `pick-set-or-ordered`. (S) is out either way. Either drop the example, or say
  that 7(a) is a constraint and that the drafts' row kind changes in §7's migration.
- **E2. The "Why" misdescribes review 14's check.** It says reviews 13 and 14 checked "20,000 and
  21,384 random tables". Review 14's check was exhaustive, "over all payoff tables with 2 or 3
  states, values 0 to 2 and a third act" (check item 5).
- **E3. Case 4's gloss misses an excluded status quo.** A status quo dropped by a constraint is
  neither "dominated" nor in a class. "Otherwise" catches it, but the gloss and the "Why" name only
  "the status quo dominated". `lesson-refusal-cap` has such a status quo and takes the first exit
  before case 4. Add "excluded" to the gloss.
- **E4. §7's reason for striking A5's and A6's several-unknown sentences is not general.** It says
  a pair that needs several quantities "is split by R5 (c) into components, whose mixed settings
  give more than two undominated classes". A pair with one component, whose comparison turns on
  two quantities, has no mixed settings. R4's indicator carries it as one unknown, with P the
  conjunction. The strike stands. Give that as the reason, or both.
- **E5. Note 95 §4 still says the draft is kept.** It reads: "The draft is kept with its A1, so
  that an objective which later gains a source can restart it at A2" (check item 6). §7 withdraws
  the draft because "there is nothing left to construct", and repoints only the **Governs:** line
  and note 95's status line. Name §4's sentence in the same repointing. Also say why the restart
  §4 reserved is no longer needed: decision 2026-11-30 makes the choice among maximal sets a
  chosen content input.

## Handed on

None. Every finding is on the note's text.
