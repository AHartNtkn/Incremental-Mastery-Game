# Theory review 13 of note 105: what makes every answer to a research ask usable (round 7, reader A)

- **Reviewer:** thread "Review note 105 round 7 (reviewer A)", reader A of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 13: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 7 at `c6bfcd3a`
  (method (a) of note 103 R2: R6 patched; the round changed R6, §6's R6 row and closing paragraph,
  §7's `research-asks.md` item and the status line). Main is unchanged for the note since then.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 and its property table; `procedure/ask.py` (A1, A4 to A6);
    every draft in `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2, 11 to 14 and its table "Find what governs your task"; decisions 2026-11-26
    "Research asks are constructed, not checked", 2026-11-30 "A question a well-defined question
    can settle goes to the researchers", 2026-11-30 "A course's puzzles are a maximal feasible set
    (note 95)";
  - notes 46 (R3), 68 (§§4, 5), 95, 103 (R2, R3);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 (§§3 to 5) and its reviews;
  - reviews 1 to 12 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-13-check.py`](105-usable-answers-review-13-check.py)
  (same directory; reads git objects only) reproduces every quote below, prints each stored
  draft's A4 verdict with whether its comparison is "better at some contexts, equal at the rest",
  and checks on 20,000 random tables that a weakly dominated act is never the only optimum under
  Laplace, maximin, Hurwicz or minimax regret.

## Question

Does round 7's R6, cut to two undominated classes that include the status quo, do what it says on
the stored cases? Are the findings of reviews 1 to 12 resolved?

## Verdict

Not accepted. B1 is blocking and has live instances: note 104 §§3 to 5, which are in review now,
and four stored drafts. B2 is blocking with no live instance. E1 to E5 are editorial. Every
blocking finding of reviews 11 and 12 is resolved.

## Blocking findings

**B1. R6 now refuses weak dominance, and it never says how "better" is read across the many
contexts of the operating point. Every stored comparison of note 104 is better at some contexts
and equal at the rest. Read per context, R6 turns three of note 104's decisions into refusals, and
the claim "only 102 reaches a refused case" is false. Live instances: note 104 §§3 to 5 and the
drafts `pick-set-or-ordered`, `pick-fixed-ports`, `pick-reading` and `pick-star-ports`.**

- R6 defines "beats" as "strictly better on every reading", and a reading as "a value of each
  input within its sourced range". It refuses "two undominated options where one is at least as
  good on every reading and better on one", because "maximin can tie such a pair, so dropping it
  needs a source the note does not have". Its "Why" says "of the stored drafts and sent asks, only
  102 reaches a refused case" (check item 1). R6 never uses the word "context".
- The operating point of note 104 is the bank: 5,329 steps, 1,086 contexts with a `*` port. Each
  comparison note 104 makes there is better at some contexts and equal at the rest (item 2):
  - §4 step 5: "Each narrower option is strictly below it at the contexts §1 gives … and above it
    nowhere". (H⁻) is below (H) at 4 contexts only.
  - §5: "(H) is below (H*) at 44 types, 1,040 of the 1,086 bank contexts". Equal at the other 46.
  - §3: (S) fails rule 7(a) at 1,577 of 5,329 steps; it decodes the rest like the ordered pick.
  - Note 102's A4 is the same shape: "both accept the same acts wherever S commits, and option 2
    also commits the 147 repeated-input steps S refuses".
- Read per context, none of these pairs is "strictly better on every reading" at a single reading.
  So none is a "beat". Each is the weak case R6 refuses, and §4's five nested options also make more
  than two undominated classes. Then:
  - §4's second exit, "Decision (when this note passes review) … (H)", becomes a refusal to a
    research note. So does `pick-fixed-ports` (stored verdict `separated`).
  - §3's "the pick is ordered" and `pick-set-or-ordered` (`separated`) become refusals too, unless
    rule 7(a) is read as a constraint that excludes (S) (E1).
  - §5 hands its case to this note ("It is handed on to the research-asks construction (review 5
    S5), which is being amended by note 105"). Per context, no `*` option is strictly beaten
    anywhere, so R6 does not give the first exit §5 needs. It gives "more than two undominated
    classes": a research note, then A4 again. `pick-star-ports` and `pick-reading` (stored
    `infinite_or_tie`) change the same way.
- Read as an aggregate over contexts (one value per option at the operating point), each pair is
  a strict beat and nothing changes. R6 says neither. The author chooses, and the choice decides
  four stored exits and three decisions in review.
- The refusal is also not needed. A weakly dominated act is never the only optimum under any
  criterion §3 item 2 cites. Over 20,000 random tables, none has Y strictly preferred to X under
  Laplace, maximin, Hurwicz or minimax regret (item 3). Maximin's tie leaves X optimal, so
  choosing X needs no convention. Reviews 11 (E1) and 12 ("Checked (holds): Weak dominance") both
  recorded this. They asked only for the reason to be restated, not for the case to be refused.
- **For a pass:** both of these.
  - Say how a comparison at the operating point is taken across its contexts: per context or
    aggregated, and with what source.
  - Then either drop a weakly dominated option (round 6's rule, with the reason reviews 11 E1 and
    12 S1 gave: the dominator is optimal whenever the dominated option is, under every criterion
    §3 item 2 names), or keep the refusal and state its effect on note 104 §§3 to 5 and the four
    drafts in "On the cases", §7 and the "Why". The first matches what note 104 runs.

**B2. R6's mechanism cannot compute the weak-dominance refusal it states. No live instance.**

- A4's artefact gives "each pair's class at the operating point and, for 'beats', the winner". The
  classes are beats, tie and unseparated (item 4). A weakly dominated pair is neither a beat nor a
  tie, so it is recorded as unseparated.
- With two such classes, the status quo in one, the tool computes the third exit, "Go on to A5",
  and builds the ask that R6's fourth case refuses. The note's backstop, "A6 already refuses the
  unknown", fires only if the author makes both cells select the same option. An author who
  recorded the pair as unseparated writes one cell for each, and the parser accepts that.
- No stored draft has exactly two classes in this shape.
- **For a pass:** give A4's artefact a class for "at least as good on every reading and better on
  one", with the winner, and have the tool compute from it (drop or refuse, as B1 settles). Or name
  the weak case in R6's residual and in R8's brief 5.

## Earlier rounds' findings

- **Review 12 (round 6, reader B).**
  - F1 is resolved. A beaten status quo now takes A2's exit, as option (a) asked, and it is shown on
    102 in R6 and in §6. Nothing is sent conditional on a note in flight, so Q19 and the A2 parser
    stand.
  - F2 is resolved. R6 no longer touches note 46 R3 ranges, "reproduces" is gone, and the note 68
    case reads "unchanged". The three-tries decision is outside R6's change. What stays open
    under note 46 R3 is E2 here.
  - F3 is resolved. The "ask on one pair" route is struck. Narrowing is by research note only.
  - S1 is resolved for strict dominance (Milnor now covers "beats" only). The weak case became B1.
    S2 and S4 are moot: the regret option set and note N are gone. **S3 is not resolved** (E3
    below).
- **Review 11 (round 6, reader A).**
  - B1 is resolved, as review 12 F3.
  - E1 is resolved for the strict case, as review 12 S1. E2 and E4 are moot, for the same reason
    as review 12 S2 and F2. E3 survives in part (E2 below). **E5 is not resolved** (E4 below).
- **Reviews 9 and 10.** F1 of each (which minimax note 46 R3 means) no longer bears on R6: R6 says
  it leaves learner ranges "as today". What R6's residual should say about that is E2. F2 and F3
  of each stay resolved: no note N, no ask with more than two classes, and the comparison is taken
  at the operating point (Q15).
- **Reviews 1 to 8** stay resolved, as reviews 11 and 12 recorded. Round 7 touched only R6, §6's
  R6 row and closing paragraph, §7's `research-asks.md` item and the status line.

## Checked (holds)

- **Strict "beats".** Strictly better on every reading is transitive and cannot cycle, so on a
  finite option set some option is undominated. The first exit's "no option is undominated" can
  then arise only in an infinite family, which is the case note 104 §5 names.
- **102's route.** Whatever B1 settles, 102 is refused before any ask: per context S is weakly
  dominated by option 2, so S is dropped (round 6's rule) or refused (round 7's). Either way the
  status quo is out of the two classes left. Under R1 and R3, 102 stops at A2 even earlier.
- **The stored drafts without a context comparison.** `carrier-per-act` and `lesson-refusal-cap`
  tie at the operating point (first exit), and `regime-l-terminal-value` is infinite for both
  options (first exit). Round 7 changes none of them.
- **Method (a) after round 6's (b).** Note 103 R2's alternation holds. The round has one commit,
  with no side fixes in it, so R3's split is not needed.

## Editorial (no change to what the procedure does on a stored case)

- **E1. An option excluded by a constraint has no class.** 102's "Options 3 and 4 are excluded",
  `lesson-refusal-cap`'s "excluded by the finiteness constraint" and `pick-fixed-ports`'s (S)
  "Fails rule 7(a)" are not objective comparisons (item 5). Say that an option excluded by a
  sourced constraint is dropped before A4 classifies the pairs. Otherwise it counts as undominated.
- **E2. A learner range is still a "reading" by R6's own definition.** It is "an interval an input
  row gives", like note 68's encoding class. The next sentence says such a range enters "as note 46
  R3 and the note applying it state". Say that it is not a reading, and add to R6's residual and
  R8's brief 5: a learner range entered as readings, and the form of its minimax. Reviews 9 and
  10 F1 showed that the form decides the class.
- **E3 (review 12 S3, open).** Withdrawing `puzzle-set-standard` leaves the decision on note 95,
  whose **Governs:** line names `docs/ask-drafts/puzzle-set-standard.json`, and note 95's status
  line, pointing at no file (item 7). Say that the withdrawing commit points both at the commit
  that holds the draft.
- **E4 (review 11 E5, open).** A5's "'Exists, is finite and is attained' is three unknowns" and
  A6's "With several unknowns, the rows follow A5's order" have no use when an ask has "one unknown
  for the pair" (item 8). §7 amends A5 and A6 without naming them. Strike them, or say what a pair
  that needs several quantities does.
- **E5. What the research note on a beaten status quo produces.** R6 sends it to "Claude's
  research note or … a decision that lands an undominated option". §3 item 2 says choosing among
  undominated acts needs a sourced convention, so the note may find none. Say what runs then (the
  beaten status quo, with its cost stated), so the A2 exit has an end state.

## Handed on

None. Every finding is on the note's text.
