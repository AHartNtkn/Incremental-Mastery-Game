# Theory review 18 of note 105: what makes every answer to a research ask usable (round 9, reader B)

- **Reviewer:** thread "Review note 105 round 9 (reviewer B)", reader B of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 18: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 9 at `744c0b85`.
  - `3c0338f5` is the defect fix (method (a) of note 103 R2, the named text patched). It changes
    R6's families, readings, pairs, cases 1, 4 and 5, the "Why", the mechanism, "On the cases",
    §6's R6 row and the status line.
  - `744c0b85` is the side commit (note 103 R3). It drops the rule 7(a) example, corrects the
    "Why"'s account of review 14's check, rewrites §7's reason for striking A5's and A6's
    several-unknown sentences, and repoints note 95 §4.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A3's operating-point instances, A4's output and exits, A5,
    A6); `procedure/ask.py`; every draft under `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1 (which inputs a review may fail on), W2, W6, W9, W10, W11;
  - CLAUDE.md rules 1, 2 and 11 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked" and 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - notes 46 (R3), 68 (§5), 95 (§4), 103 (R2, R3) and 107 (R1: a round passes only when both
    readers report nothing);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 (§§3 to 5) with its drafts and reviews;
  - reviews 1 to 16 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-18-check.py`](105-usable-answers-review-18-check.py)
  (same directory; reads git objects only) prints every quote below and does four computations:
  - It runs R6's closure on `pick-fixed-ports` and `pick-star-ports` from their stated per-row
    comparisons, once with the several-rows clause as written and once as Pareto over rows.
  - It counts, over 12,200 tables, how Milnor's four criteria treat a status quo that two
    unseparated options both dominate.
  - It shows a family whose members are mutually unseparated.
  - It lists the stored drafts with several operating-point instances.

  I ran round 9's R6 on note 102 and on each stored draft with an A4.

## Question

Does round 9's R6 do what it says on the stored cases and on the inputs its own rules reach? Are
the findings of reviews 15 and 16, and through them reviews 1 to 14, resolved?

## Verdict

Not accepted.
- **B1** is blocking, with **live instances**: `pick-fixed-ports` and `pick-star-ports` (note 104
  §§4 and 5). The fix is one sentence.
- **B2** is blocking, with **no live instance**. It is the part of reviews 15 B3 and 16 B1 that
  round 9 left open.
- **B3** is blocking, with **no live instance**. It is the part of review 16 B2 that round 9 did
  not answer.
- **B4** is blocking, with **no live instance**. It is the part of review 16 B3 that round 9 did
  not answer.
- **E1 to E6** are editorial. None changes an act on a stored case.

The findings with no live instance are on inputs R6 itself quantifies over, so W1 counts them:
"An input the tool's own rules reach from a state ordinary use produces counts as ordinary use
… a parameter in the domain a governing note quantifies over".

## Blocking findings

**B1. The several-rows clause requires a strict gain on every objective row. Note 104's drafts tie
on `fidelity`, so the clause leaves every ordered option undominated. That changes the exits of
two stored drafts. Live instances: `pick-fixed-ports` and `pick-star-ports`.**

- **What R6 says** (check item 1).
  - "Pairs": one option dominates another when it is "at least as good on every reading and better
    on at least one".
  - Then: "With several objective rows, one option dominates another only if it does on every
    row".
  - Read literally, "it does" means "dominates", so the option needs a strict gain on every row.
    The round's commit message says "several objective rows by Pareto", and "On the cases"
    applies Pareto. The rule text, which the tool implements, says something stricter.
- **The drafts.** `pick-fixed-ports` and `pick-star-ports` each have two objective rows, `fidelity`
  and `menus`.
  - On `fidelity`, every ordered option is equal. Both drafts' free guarantee says "Every ordered
    option decodes every stored step and every sampled Θ step".
  - On `menus`, the options are nested. Each narrower option is "strictly below it at the contexts
    its evaluation lists and above it nowhere".
  - So no ordered option dominates another on `fidelity`. No pair ties either, because they differ
    on `menus`. Every pair is "unseparated".
- **What the closure then gives** (check item 1).
  - `pick-fixed-ports`: (H2-1), (H2), (H3), (H-) and (H) are five undominated classes. That is
    case 5, refused. The stored verdict, note 104 §4 and "On the cases" all have the second exit,
    deciding (H).
  - `pick-star-ports`: no member of (O_L) dominates another, so the family is not "unbounded".
    Every ordered option is undominated, which is case 5 again. The stored verdict
    (`infinite_or_tie`), note 104 §5 and "On the cases" all have the first exit.
  - Under Pareto over rows, both drafts get the exit the note states: (H) alone, and (O_L)
    unbounded.
- This is review 7 S3's warning again ("decides whether an infinite family stays undominated"),
  reached through the rows instead of the readings.
- **For a pass:** with several objective rows, one option dominates another when it is at least as
  good on every row, each in the form its row states, and better on at least one. Two options tie
  when they are equal on every row. Rerun "On the cases" under that wording.

**B2. Case 5 still keeps a dominated or excluded status quo running when several options dominate
it, or when an excluded one is dominated by none. That end state is the one reviews 15 B3 and 16
B1 asked to remove. For an excluded status quo, the tool also cannot compute the dominance that
cases 4 and 5 test. No live instance.**

- **What case 5 says** (check item 2): "Until one is, the rule does not claim an act for it: the
  decision stays where it is, the research note says that this keeps running an act that is
  dominated, and when the case occurs it is measured and this rule widened (W1, W11)."
- **Why this is not a pass under reviews 15 B3 and 16 B1.**
  - Review 16 B1 asked: "Where several do, state what runs and why without keeping the dominated
    act". The alternative was a source that admits a dominated interim act, with §3 item 2
    restated.
  - Round 9 keeps the dominated act. It gives no such source, and §3 item 2 still reads "An act
    that another beats on every reading is never chosen".
  - "The rule does not claim an act" does not remove the act. The decision staying where it is
    means the dominated status quo runs, with no end beyond "this rule widened". Review 10 F2 named
    the same gap: a row with "no route to an act".
- **The reason given is not one W1 gives.**
  - W1 moves a failure to the residual only when the input is one "ordinary use cannot produce".
  - Three options with the status quo dominated by two mutually unseparated options are an
    ordinary A1 to A4 outcome, in the domain R6 itself names. W1 counts them as ordinary use.
- **What the case's own premise gives** (check item 2).
  - Over 12,200 tables where X1 and X2 both dominate S and are unseparated, each of Laplace,
    maximin, Hurwicz (½) and minimax regret ranks both X1 and X2 at least as high as S in every
    table. None of the four makes S its unique optimum.
  - So landing either dominator is better than keeping S under every criterion the note cites. The
    only open choice is which dominator to land, and keeping S is not an answer to it.
- **An excluded status quo.**
  - "Exclusions first" drops an option that fails a constraint "before any comparison". The
    mechanism "lists every remaining pair" (check item 3).
  - Case 4 ("excluded by a constraint, and exactly one undominated class … dominates the status
    quo") and case 5 ("excluded by a constraint and none dominates it") test a dominance against
    an option that A4's artefact never compares. The tool can only ever see "none dominates it".
  - So an excluded status quo with two or more undominated classes always goes to case 5, and
    keeps running an act that fails a sourced constraint. That is review 15 B3's second paragraph.
  - The shape is `lesson-refusal-cap`'s. Its status quo, "no bound", is excluded by finiteness,
    and it reaches the first exit only because its remaining options tie.
- **For a pass:** do both.
  - Give case 5 an end state that does not keep a dominated or excluded act. Alternatively, give a
    source that admits one as an interim act, and restate §3 item 2 and the "Why" to match. In
    either case state where the construction goes next. ("The rule is widened" is not a route.)
  - Say what an excluded status quo is compared against. Either A4 classifies each remaining
    option against it, and the tool computes cases 4 and 5 from that, or the cases say what
    replaces an excluded status quo without that comparison.

**B3. R6 still does not say how several operating-point instances enter. That was half of review
16 B2's "for a pass". No live instance.**

- **What round 9 changed.** "Readings" now says how contexts enter: separately for a per-context
  objective, and through the aggregate for an aggregated one. Review 16 B2 also asked: "'The
  operating-point instance' is singular … Say whether each operating-point instance's contexts are
  readings."
- **What A3 allows.** A3 requires "at least one instance at the operating point", so there can be
  several.
  - `regime-l-terminal-value` has three: L1, L2 and L3 (check item 4).
  - Its objective, gain, aggregates within a course. Nothing in R6 says whether L1 to L3 are
    readings or are aggregated, and the row states no aggregate across them.
- **Why it changes an act.** Suppose X has the higher gain on L1 and the lower on L2.
  - As readings, X and Y are unseparated, and with the status quo in one class that is the third
    exit, an ask.
  - Under an aggregate across instances, A4 decides, with no ask.
  - The two stored drafts with several instances (`regime-l-terminal-value`, infinite, and
    `lesson-refusal-cap`, tied) reach the first exit either way.
- **For a pass:** say whether each operating-point instance is a reading. If instances are
  aggregated instead, say from which input row the aggregate comes, or that its absence is A2's
  exit.

**B4. An infinite family has one recorded kind, "unbounded". A family with a best member, or one
whose members are mutually unseparated, still enters the tool as a single entry, and the tool
counts it as one class. That is the rest of review 16 B3. No live instance.**

- **What the note says** (check item 5).
  - Mechanism: the tool "for an infinite family, takes the stated argument as one entry … and
    marks an infinite family unbounded when its argument shows no best member".
  - Review 16 B3 asked for three kinds: "a best member m: the family enters as m"; "every member
    dominated by a later one … the first exit"; and "members unseparated from one another:
    refused".
  - Round 9 added the second only.
- **What the tool then does.**
  - A family F_t = (t, 10 − t) has every member undominated, and none tied (check item 5). As one
    entry it is one class.
  - With the status quo unseparated from it, that gives two classes with the status quo in one,
    which is the third exit. The ask's "F" side selects no single setting, so the cut cannot map
    to an act (A6). As the only class, F would be decided by the second exit, again with no one
    setting.
  - A family with a best member m is decided as "the family", not as m.
  - The only stored infinite family, (O_L), is unbounded (under B1's Pareto reading), so neither
    case occurs today. Both are families R5 (b) admits ("A family names its parameter and range").
- **For a pass:** add the two kinds, as review 16 B3 gave them, with what the tool computes from
  each.

## Earlier rounds' findings

- **Review 15 (round 8, reader A).**
  - B1 is resolved for contexts: the objective is compared "in the form its row states". Its
    several-rows half is answered by a clause that, as written, is B1 here.
  - B2 is resolved. An unbounded family that no outside option dominates goes to the first exit
    before the second exit is tried. The toy X = (10, 0), O_L = (0, L) now takes the first exit.
  - B3 is resolved where exactly one option dominates the status quo (case 4). The several-dominator
    and excluded cases are B2 here.
  - E1 is resolved (the rule 7(a) example is gone). E2 is resolved. E3 is resolved: §7 now gives
    the conjoined indicator (R4) and R6 case 5. E4 is resolved: round 9 is two commits, defect fix
    and side, as note 103 R3 asks.
- **Review 16 (round 8, reader B).**
  - B1 is resolved for a single dominator. That is the 102 shape, and it now runs to the third exit
    as the review asked. The several-dominator half is B2 here.
  - B2 is resolved for aggregate objectives. Its operating-point-instances half is B3 here, and its
    "Name this in R8 brief 5" is E2 here.
  - B3 is resolved for the unbounded kind (under Pareto rows; see B1). The other two kinds are B4
    here.
  - E1, E2, E4 and E5 are resolved. E3 is resolved in the gloss, and its mechanism is B2 here.
- **Reviews 5 F2, 6 F1 and 10 F2** (keeping a dominated status quo; no route to an act) are closed
  for case 4, and stay open through case 5 (B2).
- **Review 7 S3** (strict against weak dominance decides whether a family stays undominated) is
  reopened through the rows (B1).
- **Review 12 F1** (no ask waits on a note in flight) holds. Case 4 lands a decision and restarts,
  and case 5 narrows by a research note before restarting. Neither sends a conditional ask.
- **Reviews 1 to 14 otherwise** stay resolved, as reviews 15 and 16 recorded. Round 9 touched
  none of R1 to R5, R7, R8 or §§1 to 4.

## Checked (holds)

- **102 under round 9.** Options 3 and 4 fail the `conventions` and `offers` constraint rows. S is
  dominated by option 2 alone, and options 1 and 2 are unseparated, which is case 4. Option 2 is
  landed, and the restart has options 1 and 2 with option 2 running: the third exit, whose
  not-determined row is undominated. D4 cannot occur. §6's row and "Mechanically" say the same.
- **Case 4 borrows no criterion at the switch.** The option landed is at least as good as S on
  every reading under every criterion, and the later not-determined row defaults to what runs, as
  A6 already does for an undominated status quo.
- **The stored drafts under Pareto rows.**
  - `pick-set-or-ordered`: the second exit.
  - `pick-fixed-ports`: the second exit, deciding (H).
  - `pick-star-ports`: the first exit, (O_L) unbounded.
  - `pick-reading`: the first exit, by ties (see E1).
  - `carrier-per-act` and `regime-l-terminal-value`: the first exit.
  - `lesson-refusal-cap`: status quo excluded, the rest tied, the first exit.
- **Method.** Note 103 R2's alternation holds: round 8 used (b) and round 9 uses (a). R3's two
  commits hold.

## Editorial (no change to an act on a stored case)

- **E1. `pick-reading`'s first exit is not through an unbounded (O_L).** "On the cases" says "At
  `*` ports, (O_L) is unbounded, so `pick-reading` and `pick-star-ports` take the first exit".
  `pick-reading` has no `menus` row. Its objective rows are `fidelity`, equal across ordered
  options, and `evidence` ("rule 11 ranks builds by their least e"), an aggregate that is 0.5 for
  every ordered option. Under round 9's own "Readings", its ordered options, (O_L) among them, all
  tie, and the first exit comes from the tied class. Name the reason per draft.
- **E2. Neither R8 brief 5 nor R6's residual names the form of the objective.** Review 16 B2 asked
  for it in brief 5. Brief 5 and the residual still name only learner ranges. Add a check that
  contexts were entered as each objective row states them (per context or aggregated), and that
  several rows were combined by the clause B1 fixes or by a sourced order.
- **E3. "The only option that is"** (case 4). A dominated option between S and the landed option
  also dominates S. Say "the only undominated option that is".
- **E4. Case 4 needs a class "with one member".** An undominated class of tied members that alone
  dominates S falls to case 5, and S keeps running. Case 3 lands a tied class and sends the choice
  within it to the first exit. Do the same in case 4. This is reachable, but with no stored
  instance and the same remedy as case 3 it changes nothing today.
- **E5. The first exit's gloss "so the objective has no attained best".** With X = (10, 10) and an
  unbounded O_L = (L, 0), maximin attains its best at X. Since no criterion is sourced, the exit
  is right. The gloss should say "no option is best under every criterion", not that the
  objective has no attained best.
- **E6. Case 4's record.**
  - The mechanism saves the draft at "the exit or the refusal". Case 4 is named neither, and R7
    lists only "exits".
  - Case 4 lands a decision, as A4's second exit does ("Decide, and record the derivation as
    Claude's research note"). Say that case 4 saves its draft (R7) and records its derivation the
    same way, where 102's bullet says its dominance claim "is reviewed".

## Handed on

None. Every finding is on the note's text.
