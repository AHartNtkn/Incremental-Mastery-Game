# Theory review 14 of note 105: what makes every answer to a research ask usable (round 7, reader B)

- **Reviewer:** thread "Review note 105 round 7 (reviewer B)", reader B of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 14: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 7 at `c6bfcd3a`
  (method (a) of note 103 R2: R6 cut to the cases with live instances). Only R6, §6's R6 row and
  closing paragraph, §7's `research-asks.md` item and the status line changed from round 6.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A4's three exits as they stand), its property table;
    `procedure/ask.py`; every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9 to W11;
  - CLAUDE.md rules 2, 11 to 14 and its table "Find what governs your task"; decisions 2026-11-26
    "Research asks are constructed, not checked" and 2026-11-30 "A question a well-defined
    question can settle goes to the researchers";
  - notes 46 (R3), 68 (§§4, 5), 95 and 103 (R2);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 (round 5, §§3 to 5) and its reviews;
  - reviews 1 to 12 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-14-check.py`](105-usable-answers-review-14-check.py)
  (same directory; reads git objects only) prints every quote below and each stored draft's A4
  record. It also checks by brute force, over all payoff tables with 2 or 3 states, values 0 to 2
  and a third act, that a weakly dominated act is never optimal under Laplace, Wald, Hurwicz or
  Savage unless its dominator is too (21,384 criterion tables, 0 counterexamples, 1,726 Wald ties).
  I ran round 7's R6 on note 102 and on each stored draft with an A4.

## Question

Does round 7's R6 do what it says on the stored cases, and are reviews 11 and 12, and through them
reviews 1 to 10, resolved?

## Verdict

Not accepted. B1 is **blocking with live instances**: note 102 (§6), and the drafts
`pick-fixed-ports` and `pick-star-ports` behind note 104 §§4 and 5. B2 is **blocking with live
instances** (`pick-reading`, `pick-star-ports`); it reopens review 3 S4. E1 to E6 are
**editorial**: none changes an act on a stored case. Reviews 11 and 12's blocking findings are all
resolved.

## Blocking findings

**B1. Round 7 refuses weak dominance on a false premise. Its own cases and two stored drafts are
weak dominance, so "only 102 reaches a refused case" does not hold. Live instances: note 102 §6;
`pick-fixed-ports` (note 104 §4); `pick-star-ports` (note 104 §5).**

- **What R6 now says** (check item 1):
  - "beats" is "strictly better on every reading";
  - weak dominance is refused: "maximin can tie such a pair, so dropping it needs a source the note
    does not have. Claude's research note settles the pair";
  - "of the stored drafts and sent asks, only 102 reaches a refused case".
- **The premise is false.** Suppose X is at least as good as Y on every reading and better on one.
  Then under each criterion Milnor compares, X scores at least as well as Y. So whenever Y is
  optimal, X is optimal too (check item 4: 0 counterexamples in 21,384 tables). Maximin can tie the
  pair (1,726 such tables), but a tie is not a reason to keep Y: choosing X is optimal under every
  criterion, so dropping Y borrows no convention. Reviews 11 (E1) and 12 (S1, "Checked: weak
  dominance") made this point. Their request was to correct the *reason* for the drop, not to
  refuse the drop.
- **The cases R6 cites are weak.**
  - Note 102's A4: "The status quo (S) is dominated by option 2: both accept the same acts wherever
    S commits, and option 2 also commits the 147 repeated-input steps S refuses" (item 2). That is
    equal where S commits and better at four types: weak dominance, not "strictly better".
    - If "beats" is strict as defined, S is not beaten. The three classes {S}, {1}, {2} hit the
      "more than two" bullet or the weak bullet, not "the status quo is beaten", which is what
      "On the cases" and §6 say.
  - `pick-fixed-ports` (note 104 §4, A4's second exit, decides (H)): each narrower option "is
    strictly below it at the contexts §1 gives (… for (H⁻) 4) and above it nowhere", and every
    option ties at the simplest instance (item 2).
    - Under round 7, (H) beats no ordered option. So (H₂¹), (H₂), (H₃), (H⁻) and (H) are five
      undominated classes, and R6 refuses the draft to a research note.
    - `research-asks.md` A4 today ("The derivation separates the options. Decide", item 3) and
      round 6 (review 12, "under R6's weak dominance `pick-fixed-ports` decides (H)") both decide it.
  - `pick-star-ports` (note 104 §5, the first exit): (H) is below (H*) at "1,040 of the 1,086 bank
    contexts with a populated '*' port", so it is equal at the rest.
    - Under strict "beats", no member of the nested family beats another. The first exit's "no
      option is undominated" never fires, and the draft lands in "more than two undominated
      classes" instead.
    - Review 7 S3 warned that the strict/weak choice "decides whether an infinite family stays
      undominated". Round 7 chose strict and did not carry that consequence.
- **Why it matters.** Round 7 changes the exit of two stored drafts that an in-flight note rests
  on, against its own scoping claim. It does so on a reason that is false. §7 tells those drafts'
  author only that "A1's components, A4's pairs" change, not that their exits do. And the tool
  cannot compute the weak refusal at all. A4's artefact records only beats, ties and unseparated,
  so a weakly dominated pair arrives as "unseparated". With the status quo in it, it would go to
  the third exit, and R6 leaves the refusal to A6 and the author.
- **For a pass:** do one of these.
  - Restore the drop for weak dominance, with the correct reason (the dominator is optimal under
    every criterion whenever the dominated act is; §3 item 2 for the strict case only). Then
    either define "beats" as weak dominance or give A4 a "weakly beats" class that the tool closes
    and drops. Recheck §6 and "On the cases" for 102 under it (S is then beaten, as they say).
  - Or keep the refusal. Then give a reason that survives item 4, state the new exits of
    `pick-fixed-ports` and `pick-star-ports` in "On the cases" and §7, and strike "only 102
    reaches a refused case".

**B2. R5 (b) sends families to R6, and round 7's R6 no longer says how a family is evaluated.
This reopens review 3 S4. Live instances: `pick-reading` ((H*r), r = 2 to 76; (O_L)) and
`pick-star-ports` ((H*r); (O_L) for each L).**

- R5 (b): "A family names its parameter and range; A4 evaluates it over the range (R6)". Round 6's
  R6 said "A finite family enters as its members; an infinite family is compared by a stated
  argument over its parameter". Round 7 deletes that sentence, and its R6 does not contain the
  word "family" (item 5).
- R6's mechanism is "The tool lists every pair". For (O_L) there is no finite list of pairs, and
  nothing says whether (H*r) is 75 options or one. Review 3 S4 asked exactly this ("whether a family
  is one option or many", note 100 r15 F2 and r16 F2's class). Reviews 5 and 6 recorded it resolved
  by the sentence round 7 removed.
- **For a pass:** restore the sentence, or an equivalent, in R6.

## Earlier rounds' findings

- **Review 12 (round 6, reader B).**
  - F1 is resolved. A beaten status quo now takes A2's exit: what runs is settled first, and the
    construction restarts at A1. No row waits on a note in flight, so Q19 and the A2 parser are
    consistent with R6. (On 102, the bullet reached is B1's question.)
  - F2 is resolved. R6 no longer claims to reproduce note 68. It leaves note 46 R3 ranges as they
    are, and on `lesson-refusal-cap` as stored, A4 ties every finite option, as today.
  - F3 is resolved. The narrowing ask is struck, and only Claude's research note narrows.
  - S1: the overclaim is gone, but it was replaced by the opposite error (B1). S2 and S4 are moot:
    the regret option set and note N were removed. S3 is open (E4).
- **Review 11 (round 6, reader A).**
  - B1 is resolved, as review 12 F3.
  - E1: see S1 above and B1. E2 is moot. E4 is resolved ("unchanged").
  - E3: the parser half is moot. The residual half is open (E3 here).
  - E5 is open (E5 here).
- **Review 3 S4** is reopened as B2. **Reviews 1 to 10** otherwise stay resolved as reviews 11
  and 12 recorded. Round 7 touched none of R1 to R5, R7, R8 or §§1 to 4.

## Checked (holds)

- **The beaten-status-quo route.** Settling the act on current information first, then restarting
  with it as the status quo, makes the not-determined row land on an undominated act. That is what
  reviews 4 to 6 asked for, and it gives A6 nothing conditional.
- **The third exit.** With exactly two undominated classes and the status quo in one, each side of
  the cut selects a class and the not-determined row is the status quo option. That needs no
  convention.
- **Strict domination** is closed under transitivity and acyclic on a finite option set, so R6's
  closure and its "drop every beaten option" are well defined there.
- **Ties.** 104 r4 F2's (H⁻_b) and (H) merge into one class. Note 100 round 9's declared (H⁻) is not
  reachable.
- **Stored A4 verdicts** (item 6). `carrier-per-act`, `lesson-refusal-cap` and
  `regime-l-terminal-value` keep the first exit under round 7. `pick-set-or-ordered` keeps the
  second, read with E1. `pick-reading` turns on B2. `pick-fixed-ports` and `pick-star-ports` are
  B1's cases.

## Editorial (no change to an act on a stored case)

- **E1. Case 4's first bullet overlaps the second exit.** "The status quo is beaten" is not
  restricted to two or more undominated classes. `pick-set-or-ordered` has a beaten (S) and one
  undominated option. Literally, both "decide it" and "refused, A2's exit" apply. Say that case 4
  applies only when cases 1 to 3 do not.
- **E2. "Each built case has a measured instance."** No stored draft or sent ask reaches the third
  exit under round 7 (item 6). The built ask route is kept without an instance, while weak
  dominance, which has two (B1), is refused. Reword the scoping sentence to the reason actually
  used.
- **E3. A learner range is set apart from "readings" only in words.** "A reading is a value of each
  input within its sourced range". The learner-range carve-out has no field, so a learner range
  entered as a plain interval would be compared by dominance across learner laws. That could leave
  a pair unseparated on a learner quantity, which rule 9 bars from an ask. Add it to R6's residual
  and to R8 brief 5 (review 11 E3's remaining half).
- **E4. `puzzle-set-standard`'s references** (review 12 S3, open). Decision 2026-11-30 (note 95)
  lists `docs/ask-drafts/puzzle-set-standard.json` on its **Governs:** line. Note 95's status cites
  "the A2 exit of the ask draft" (item 6). Say that the withdrawing commit points both at the commit
  that holds the draft.
- **E5. A5's "three unknowns" and A6's "With several unknowns"** (review 11 E5, open). One unknown
  per ask leaves these sentences with no use. §7 should name them.
- **E6. Are R6's refusals exits that save?** R7 saves "at every exit" and says a refusal "is not an
  exit and does not save". R6 calls its out-of-scope cases "refused" and names one of them "A2's
  exit". Say that R6's refusals are exits under R7, so a research note that settles one cites a
  committed draft (R7's residual makes a note without one fail).

## Handed on

None. Every finding is on the note's text.
