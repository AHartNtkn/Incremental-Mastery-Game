# Theory review 9 of note 105: what makes every answer to a research ask usable (round 5, reader A)

- **Reviewer:** thread "Review note 105 round 5 (reviewer A)", reader A of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 9: reviews are numbered per note, and reader A of a round takes the first number
  of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 5 at `304809e1`
  (the round's patch `e5b46794` and its side commit `304809e1`).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9, its property table (Q15, Q18) and `procedure/ask.py` (A4's
    verdicts, A5's one unknown per unseparated pair); the drafts in `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 1, 2, 9, 11 to 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked" and 2026-11-30 "A question a
    well-defined question can settle goes to the researchers";
  - note 46 R3; note 68 §5 with the decision 2026-11-26 "A lesson item allows three tries at each
    commit site"; the decision 2026-11-25 on quitting in regime H (minimax relative regret);
    note 103 (how an author answers findings);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 and its reviews; note 81 and note 95;
  - reviews 1 to 8 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-9-check.py`](105-usable-answers-review-9-check.py) (same
  directory; reads git objects only) reproduces every quote below and runs the three small decision
  tables of F1 and F2. I reran review 7's check script at `304809e1` for R1's counts and the drafts.

## Question

Does each rule do what it claims, on the cases and on the decisions it cites? Do the counts hold?
Does §7 migrate what the rules change (W10)? Are the findings of reviews 1 to 8 resolved?

## Verdict

Not accepted. F1, F2 and F3 are blocking: each changes what the procedure would do. S1 to S3 are
editorial.

## Blocking findings (they change what the procedure does)

**F1. R6 says a learner quantity enters "as note 46 R3 says", but note 46 R3 says "a minimax"
without saying of what. The project's two applications use two different ones, and the one R6
names for note 68 depends on which other options are listed.**

- R6: "the quantity enters as note 46 R3 says ('a declared convention with a stated source, or a
  minimax over a declared range'): the option's value is computed that way". Note 46 R3 has no
  more than that ("or a minimax over a declared range (the question standard, Q6)"). The decision
  on three tries uses "minimax regret in bias". The quitting decision uses "minimax relative
  regret". R6 names regret only when describing note 68 (check script item 1).
- The forms choose differently. Take a table with two points of a declared range, X = (10, 2) and
  Y = (7, 3), where larger is better. The worst-case value picks Y. Minimax regret picks X (1
  against 3). Minimax relative regret picks Y (0.33 against 0.30) (item 2). Under R6, then, the
  author's choice of form decides whether X beats Y, Y beats X, or neither. That decides the exit.
  §3 item 2 says choosing among undominated acts is "a convention, which the project takes only
  from a source". Here the source names no form. R6's own first bullet says that two readings of
  what a source says are "A2's exit", but R6 states the computation as if there were only one.
- Regret also depends on which options are listed. Add Z = (0, 8), which neither X nor Y dominates.
  Then minimax regret gives X 6 and Y 5, so the class of the pair X, Y flips (item 3). R6 calls the
  result "the option's value" and classifies "every pair". It does not say which option set the
  regret is taken over. R5 (c) adds mixed settings as options, and the first exit restarts A1 with
  fewer options, so the set does change during a construction.
- **For a pass:** state where the form comes from. One answer consistent with note 68 and the
  quitting decision: the input row that declares the range must also source the form (regret,
  relative regret, or the worst case). Without that source, the quantity takes A2's exit. If the
  form is a regret, state the option set it is taken over (A1's listed options, as note 68 does).
  Say that the classes are recomputed when A1's options change.

**F2. With three or more undominated classes, R6 does not say what act a combination of answers
selects. Its not-determined rule then sends the decision to a status quo that an answer has
beaten, which is 102's D4.**

- R6's third exit: "one unknown per unseparated pair of classes; each cell selects a class". With k
  classes there are k(k − 1)/2 unknowns. A cell decides only its own pair. A6 says no more than
  "With several unknowns, the rows follow A5's order" (item 4). The not-determined rule depends only
  on whether the status quo was undominated *in A4*. The tool "computes … the not-determined row"
  from A4 alone.
- Take undominated classes S (the status quo), 1 and 2, and the unknowns S–1, S–2 and 1–2. Suppose
  the answers are S above 1, 2 above S, and 1–2 not determined. R6 maps the not-determined cell to
  S, because S was undominated in A4. But an answer has beaten S, and the answers already fix the
  act: 2 beats S, and S beats 1. Of the 27 combinations, 9 have a not-determined cell that maps to S
  while another answer beats S (item 5). §1 counts this as D4 ("the not-determined row on a beaten
  option"), and the note claims to remove it.
- No stored draft has three undominated options today. Every A4 on main ends `separated` or
  `infinite_or_tie`. But R6 is the rule for every future ask, and note 104's drafts list six and
  eleven options.
- **For a pass:** define the act on a combination of answers, so that the tool can compute it.
  For example, rerun R6's closure with each determined cell added as a "beats" between its pair,
  then apply R6's exits and its not-determined rule to the classes that remain. Or restrict A5 so
  that every cell fixes the act alone. Say that A6's table is over combinations.

**F3. R6 drops "at the operating point" from A4's exits, and §7 rewrites A4's exits "as R6 states
them". Property Q15 then no longer holds.**

- A4's first exit today: "The objective is infinite, or ties, for every option at the operating
  point." The property table, Q15 "Ranks at the operating point": "a tie or infinity there stops
  the ask". R6 defines a tie as "equal on every reading" and names its first exit "every option
  infinite". Neither, nor anything else in R6, says where (item 6). §7: "A4's three exits rewritten
  as R6 states them".
- Suppose two options tie at the operating point but differ on the simplest instance. Today that
  is the first exit: the objective does not rank them where the game runs. Under R6 as written they
  are not a tie, so one beats the other (the second exit decides it) or they are unseparated (an
  ask). Both rank the options by an instance where the game does not run. Q15 exists to stop
  exactly that.
- **For a pass:** say on which instances R6's classes are taken, and keep "a tie or infinity at
  the operating point is the first exit". Alternatively, drop Q15 and give the reason, with its row
  in §7.

## Earlier rounds' findings

- **Review 8 (round 4, reader B).**
  - F1 is resolved. A dominated status quo no longer stops before an ask. The ask is sent, and its
    no-answer row states that no act is chosen, with the cost. The A2 label is gone. Note 46 R3 is
    held to learner quantities. The missing rule is opened as research, and the decision of
    2026-11-30 is cited for sending. (S1 below is a small gap in how the refusal is tied to the
    note.)
  - F2 is resolved. Ties are merged into classes. One tied class takes the first exit, and a cell
    that selects a tied class is followed by the first exit for the choice within it. 104 r4 F2 is
    run this way in "On the cases". The case with three or more classes is F2 here, which is a
    different gap.
  - F3 is resolved. `carry-learning-cost` is in M2, in M3's last row, in R7's "On the cases" and in
    §7, with its owner.
  - S1 is resolved (§7 keeps the exit names: first, no ranking; second, decide; third, go on to
    A5). S2 is partly resolved: the claim about the index row is gone and `puzzle-set-standard` is
    rerun, but it has no named owner (S2 below). S3 is resolved (brief 4 checks the definition's
    domain). S4 is resolved (a form refusal is not an exit and does not save).
- **Review 7 (round 4, reader A).**
  - F1 is resolved in its main part. Case 4's general minimax regret is gone, R6 run on note 68 §5
    gives the decision the project took with no ask, and the source is held to learner quantities.
    The one part not done is "name the criterion the decisions actually use". That is F1 here.
  - F2 is resolved, as review 8 F3.
  - S1 is resolved (the first exit covers "no undominated class", for an infinite family in which
    each member is beaten by a larger one). S2 is resolved (the names stay). S3 is resolved
    ("beats" is strictly better on every reading, which is Milnor's strong domination). S4 is
    resolved (R7's residual names a removal by hand, and the brief checks for it).
- **Reviews 1 to 6** stay resolved, as reviews 7 and 8 recorded.

## Checked (holds)

- **R1's counts.** Review 7's script at `304809e1` gives row 1 as 11, row 2 as 34, and 104's total
  as 45.
- **The drafts.** The drafts holding only A1 are `carry-learning-cost`, `pick-star-size-bound` and
  `puzzle-set-standard`. These are the three that M2, M3, R7 and §7 name. Note 81 says its draft
  "exits at A2".
- **Note 68 under R6.** With bias as minimax regret over §5's declared range, t = 3 has the least
  value, t ≤ 2 and t ≥ 4 are strictly worse, and the unbounded status quo is excluded as infinite.
  So the second exit holds, as R6 says, provided the form is regret over the listed bounds (F1).
- **102 under R6.** S is beaten by option 2 and options 1 and 2 are unseparated. That is the third
  exit with a dominated status quo, and no row sources a choice. The not-determined row reads "no
  act chosen", which is what §6 says.
- **Dominance and ties need no convention.** Every criterion Milnor compares satisfies strong
  domination, so dropping options beaten on every reading is sourced by §3 item 2 alone. "Closed
  under transitivity" adds nothing to strict domination on every reading, and does no harm.
- **The side commit** changes one sentence of §7 (the exit names), which is a side item under
  note 103 R3.

## Editorial (no change to what the procedure does)

- **S1. The refusal is satisfied by any note.** R6 refuses `send` "until the research note it names
  exists". Once one note on "the missing rule" exists, every later ask with a dominated status quo
  passes, even while that note stays open. Say whether the note is one general note or one per
  decision, and that the "no act chosen" row cites it.
- **S2. `puzzle-set-standard` has no owner.** §7 gives its owner as "the coordinator assigns it
  with the adoption". W10 asks for the owner. A promise of an assignment is not one. §7 also
  withdraws the draft "in the same commit with that reason (R7)", but R7 allows removal only "by a
  note that withdraws it and says why". Name the note that will say it (note 95's banner, or the
  adopting commit's note).
- **S3. "Every option infinite" in the first exit** reads as "every option is an infinite family"
  beside "an infinite family" in the next sentence. A4's wording, "the objective is infinite …
  for every option", avoids that.

## Handed on

None. Every finding is on the note's text.
