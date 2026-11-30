# Theory review 12 of note 105: what makes every answer to a research ask usable (round 6, reader B)

- **Reviewer:** thread "Review note 105 round 6 (reviewer B)", reader B of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 12: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 6 at `f5f4eb55`
  (the round's patch `849a2b10`, method (b): R6 rederived whole).
- **Checked against:** `docs/research-asks.md` A1 to A9 and its property table (Q15, Q19);
  `docs/workflow-correction.md` W1, W9, W10; CLAUDE.md rules 2, 3, 11 to 14 and its table "Find
  what governs your task"; decisions 2026-11-26 "Research asks are constructed, not checked",
  2026-11-30 "A question a well-defined question can settle goes to the researchers", 2026-11-26
  "A lesson item allows three tries at each commit site", 2026-11-30 "A course's puzzles are a
  maximal feasible set (note 95)"; note 46 §2 (R3); note 68 §§4, 5; note 95; note 103 (method
  (b)); `procedure/ask.py` (A1, A2, A4, A6 parsers and `send`); every draft under
  `docs/ask-drafts/`; the cases: note 102, its resolution and its row in
  `research-question-quality.md`, note 100 reviews 10 to 16, note 101 review 1, note 104 and its
  reviews; reviews 1 to 10 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-12-check.py`](105-usable-answers-review-12-check.py)
  (same directory; reads git objects only) prints every quote below and each stored draft's A4
  verdict. I ran R6 as written on 102 (§6's rebuild), on note 68 §5 and its stored draft
  `lesson-refusal-cap`, on each stored draft with an A4, and on a three-class case.

## Question

Does round 6's R6 do what it says on the cases it cites, consistently with the construction it
leaves in place? Are reviews 9 and 10, and through them reviews 1 to 8, resolved?

## Verdict

Not accepted. F1 and F2 are **blocking** (they change what the procedure does on a stored case)
and each has a live instance. F3 is **blocking** with no live instance. S1 to S4 are
**editorial**: none changes an act on a measured case.

## Blocking findings

**F1. R6's not-determined row is an act that waits on a note still being written. The
construction it leaves standing refuses that: A2's exit, Q19, and `ask.py`'s A2 parser. On 102
as §6 rebuilds it, the two texts give different acts. Live instance: note 102 (§6).**

- R6, third exit, status quo dominated: the row "maps to a choice between the two classes that an
  input row sources, if one does. If none does, Claude first opens a research note on that choice
  … The row then reads 'no act chosen until note N's rule is adopted …', and A9's action for it is
  to apply note N's rule when N is adopted" (check script, item 1). So R6 itself treats the choice
  rule as an input row, and when that row has no source it sends the ask anyway, with its outcome
  table conditional on N.
- A2's exit, which §7 does not amend on this point: "a row with no source is itself a pending
  decision … Settle it first … Return only when it has a source. No ask is built on an input that
  is still open, or on a note still being written." Q19: "Nothing conditional on a note in
  flight". `ask.py`'s A2 parser refuses any input whose source is a note the index marks in flight,
  citing Q19 (item 1). N is opened by `note.py new` just before sending, so it is in flight at
  send by construction.
- On 102 (§6): A2 and Q19 say stop, write N, then build the ask with N's rule as the row's
  action. R6 says open N and send now. A reader applying R8 brief 1 to 5 together with Q19 fails
  every such ask; the tool would accept it at A6 and refuse the same dependency at A2. Round 5's
  reason for sending in this position (the 2026-11-30 decision sends a decision a well-defined
  question can clear up) was dropped in round 6, and no other reason is given for setting Q19
  aside.
- **For a pass:** either (a) take A2's exit here: the choice rule is an input, N is settled
  first, and the row then maps to the class N's rule selects (this also removes the dominated
  status quo from every row, which reviews 4 to 6 asked for), and show it on 102; or (b) keep
  sending, give the reason the row is not Q19's case, and list the amendment of A2's exit, Q19 and
  the A2 parser in §7.

**F2. R6's note 68 case is not a reproduction. The source it names for the minimax form is the
decision the run produced, and with that decision taken there is no pending decision to run.
Applied to note 68 as stored, R6 takes A2's exit. Live instance: decision 2026-11-26 "A lesson
item allows three tries at each commit site" (`Item.refusedPerSite = 2`) and its draft
`lesson-refusal-cap`.**

- R6's new bullet: a range row "names … the form of the minimax … and the option set the regret is
  taken against, each with a source. A row without them is A2's exit: the forms choose differently
  (note 68 §5's range gives one try under maximin and three under minimax regret)". On the cases:
  "its encoding range is aggregated by minimax regret …, the form its decision names (2026-11-26
  'A lesson item allows three tries …'); … the second exit gives the decision taken, with no ask"
  (item 2).
- That decision's Why is note 68 §5's derivation itself ("separates the options under minimax
  regret in bias"). Before it, the texts the run had were note 46 R3 ("a minimax over a declared
  range", no form) and note 68 §4 item 1 ("Maximin and minimax regret then tie"), which treats both
  forms as live. The stored draft's row says only "the minimax over this class", sourced to note 46
  §2 (item 2). So at the time of the run no source named the form, and R6's parser refuses that row
  (A2's exit). Run afterwards, with the decision as the row's source, A1 has no pending decision
  (A1's exit). Neither gives "second exit, no ask".
- By the note's own parenthetical the form decides this case (maximin gives one try). So under R6
  the three-tries decision rests on a choice R6 says must be sourced and was not. §7 lists the
  drafts it migrates and does not name `lesson-refusal-cap` or the decision (item 2: "§7 names
  lesson-refusal-cap: False"). CLAUDE.md rule 3 makes this a question of whether that decision was
  produced by the governing procedure, which the adopting commit should answer rather than leave.
- **For a pass:** state what R6 gives on note 68 as stored (A2's exit on the form), drop
  "reproduces", and say in §7 what happens to the three-tries decision. For example, a research
  note that sources the form for that range (which would also be the general answer to which
  minimax note 46 R3 means), with the decision kept or retaken by it; or a sourced reason why
  decisions taken before adoption are not reopened. Either is enough. Showing t = 3 under every
  form a source admits would also do, but the note's parenthetical says maximin does not give it.

**F3. R6's fourth case names a narrowing route the construction cannot build: "an ask on one pair
whose answer drops an option". No live instance.**

- R6, case 4: "No ask is built … the decision is narrowed first: by Claude's research note, or by
  an ask on one pair whose answer drops an option, after which A4 is run again" (item 3).
- With undominated classes {X, Y, Z}, an ask on (X, Y) has nowhere to go in R6: A4's exits stop at
  case 4 before A5. Restarting at A1 with options {X, Y} is refused by A1 when the status quo is Z
  ("the status quo must be one of the options", item 3). Where it is allowed, a cell that selects
  X lands X over Z, which nothing ranks: the convention §3 item 2 and R6's "Why" exclude. A cell
  that "drops" an option is not an A6 row ("each side of the cut selects one of its compared
  options"), and R6 gives the not-determined row for such an ask no rule.
- No stored draft reaches case 4 (item 5: every A4 is `separated` or `infinite_or_tie`; under
  R6's weak dominance `pick-fixed-ports` decides (H), and `pick-star-ports` and `pick-reading`
  take the first exit). The rule is for future drafts, and note 104's have six and eleven options.
- **For a pass:** either strike the sub-ask route (narrowing only by Claude's research note), or
  define it: its options, where the status quo goes, that its cells drop an option and the act is
  to rerun A4, and its not-determined row.

## Earlier rounds' findings

- **Review 10 (round 5, reader B).**
  - F1: the form and the option set are now named or A2's exit is taken, as asked. The note 68
    case built on it is F2 here.
  - F2: resolved in substance. The row names N, the parser checks N's Governs line, and A9
    applies N's rule. Its conflict with A2 and Q19 is F1 here (a new finding: review 10's own
    suggested fix had the same dependency).
  - F3: resolved. One undominated pair per ask, and more than two stops. The route out is F3
    here.
  - S1 resolved (weak dominance drops; but S1 here). S2 resolved (withdrawn by this note, owner
    named; but S3 here). S3 resolved (N is numbered by `note.py new` and named in A6's artefact).
    S4 resolved ("maps to the status quo option").
- **Review 9 (round 5, reader A).**
  - F1: resolved as review 10 F1, except "say that the classes are recomputed when A1's options
    change". That holds already: `ask.py set` drops every later step when a step is set again, so
    A4 is redone. A sourced regret option set that differs from A1's after a change is S2 here.
  - F2: resolved, as review 10 F3.
  - F3: resolved. "The comparison that decides is the one at the operating point"; every option
    tying there merges into one class and takes the first exit; infinity there is the first exit.
    Q15 holds.
  - S1 resolved (N's Governs line names the draft's slug, so one note per decision; but S4 here).
    S2 resolved. S3 resolved ("every option's objective value is infinite").
- **Reviews 1 to 8** stay resolved as reviews 9 and 10 recorded. I checked that round 6 changed
  only R6, §6's R6 row and its closing paragraph, §7's `puzzle-set-standard` and `research-asks.md`
  items, and the status line (`849a2b10`), so none of their resolutions is touched.

## Checked (holds)

- **Weak dominance.** If X is at least as good as Y on every reading, then under Laplace, Wald,
  Hurwicz and Savage X is at least as good as Y, so dropping Y never removes the only optimal act.
  An unknown on such a pair would have both cells select X, which `ask.py`'s A6 parser refuses
  ("both sides … select"). The closure is transitive for weak dominance.
- **The operating point.** Ties and infinity are taken at the operating point, the simplest
  instance is evaluated and does not decide: A4's text and Q15 are kept.
- **102 under R6.** S is dominated by option 2, options 3 and 4 excluded, options 1 and 2
  unseparated: two classes, status quo dominated, as §6 says. The row then turns on F1.
- **104 r4 F2.** (H⁻_b) and (H) tie and merge into one class.
- **The stored drafts.** No draft with an A4 changes exit under R6 (item 5); the three A1-only
  drafts are the ones §7 names.
- **Ties in the third exit.** A cell selecting a tied class is followed by the first exit for the
  choice within it; the not-determined row maps to the status quo option, not its class.

## Editorial

- **S1. The "Why" cites §3 item 2 for weak dominance.** §3 item 2 and Milnor's axiom are about
  strong domination ("an act that another beats on every reading is never chosen"). Wald's
  criterion can rank a weakly dominated act equal to its dominator. The drop is justified by the
  argument above (never strictly preferred) and by the value-of-information sentence R6 gives;
  say that, rather than "every criterion … rejects".
- **S2. The regret's option set.** A row may source an option set other than A1's options. If it
  differs (R5 (c) adds mixed settings; the first exit restarts A1), say whether the regret is then
  taken over the sourced set or over A1's, and that the classes are recomputed. "Each with a
  source" for maximin, which has no option set, should read "the option set, for a regret form".
- **S3. Withdrawing `puzzle-set-standard` leaves two references to a missing file.** Decision
  2026-11-30 (note 95) lists `docs/ask-drafts/puzzle-set-standard.json` on its **Governs:** line,
  and note 95's status line cites it (item 4). Say that the withdrawing commit points both at the
  commit that holds the draft, as note 85 did for `coin-incentive-strength`.
- **S4. N's Governs line names a slug that `send` deletes.** `ask.py send` unlinks the draft
  (item 4), so after sending, N's Governs line points at no file, and the link A9 needs (from N's
  adoption back to the sent ask) is through a dead slug. Say that `send` writes the ask's note
  number into N's Governs line (N is in flight, so it may change), or that the parser checks the
  ask's number after send.

## Handed on

None. Every finding is on the note's text.
