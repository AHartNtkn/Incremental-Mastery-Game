# Theory review 5 of note 105: what makes every answer to a research ask usable (round 3, reader A)

- **Reviewer:** thread "Review note 105 round 3 (reviewer A)", reader A of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 5: reviews are numbered per note, and reader A
  of a round takes the first number of the pair.
- **Not read:** reader B's review of this round. None was on main when I started. Review 6 landed
  in the merge just before this review was committed, and I did not read it.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 3 at `45615ece`
  (the round's patch `07c2e77e` and its side commit `05b9831d`, with
  `105-measurements/keyword_sections.py`).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 and its history table; `procedure/ask.py` (every parser
    branch and exit, `render`, `send`, `grade`); `procedure/check_ask.py`; `procedure/verify.py`
    and `procedure/githooks/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10 and its eight-step procedure;
  - CLAUDE.md rules 2, 11 to 14, its table "Find what governs your task" and its convention "Never
    leave two live versions"; decisions 2026-11-26 "Research asks are constructed, not checked" and
    2026-11-30 "A question a well-defined question can settle goes to the researchers";
    note 103 (how an author answers findings);
  - the cases: note 102 (its rendered domain, unknown and input table), its answer and its row in
    `docs/reviews/research-question-quality.md`; note 100 §2 item 3 and reviews 1, 2, 10 to 16;
    note 101 review 1; note 104 and its reviews 1 to 5; note 69 §4; note 38; the stored drafts in
    `docs/ask-drafts/`; decision 2026-11-26 on coin incentives and notes 82 and 85;
  - Milnor (1954) as §3 item 2 uses it;
  - reviews 1 to 4 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-5-check.py`](105-usable-answers-review-5-check.py) (same
  directory; reads git objects only, needs full history) reproduces every figure below. I ran
  the note's own `keyword_sections.py`, and an independent re-split of sections that skips fenced
  code. For each rule I ran note 102's stored artefacts, and the drafts on main, through the
  mechanism as the note specifies it, with each author's choices as the record shows them.

## Question

Do the counts hold? Does each rule's mechanism mechanically refuse what the note says it refuses
(W2, W6)? Are the residuals complete (W9), and does §7 migrate what the rules change (W10)? Are
the findings of reviews 1 to 4 resolved?

## Verdict

Not accepted (F1 to F3 on the question; S1 to S7 are minor).

## Findings on the question

**F1. R5 (d)'s new refusal ("a definition that contains the name of an A3 instance") does not
fire on note 102's U1. §5 and §6 say it does. This is the third round in which §6 claims a
mechanical refusal for D3 that the mechanism as specified does not give.**

- 102's A3 instances are named "mul.fact, two ports of one sort, commutative", "div.fact, two ports
  of one sort, not commutative", "frac.decide_same, one carrier at two ports", "pv.compose, a
  variadic port" and "grade 4's bank" (its Domain table; check script item 2).
- U1's definition says "applied at A3's mul.fact instance". It contains no instance name. A test
  of whether the definition contains an instance name returns nothing (check script).
- So §5's "U1's definition says 'applied at A3's mul.fact instance', which names an instance:
  refused" and §6's "U1's definition names `mul.fact` (refused)" are false of the mechanism. The
  definition refers to the instance by a shortened description. That is the case R5's residual
  now gives to readers: "a definition that restricts its domain by description without naming an
  instance".
- 102's sent question put U1 on every instance ("on the domain above (instances mul.fact, …,
  grade 4's bank …)"). So the author's natural `on` is every instance. Then (d)'s scope test
  passes, the name test passes, and the definition still says "applied at A3's mul.fact
  instance". That is D3 as sent, and it reaches readers only. §6's closing "R5 (d) refuses U1 as
  written, or forces it to be posed over the bank" does not hold.
- The string test also misfires the other way. The drafts on main name instances by phrases that
  a definition uses as ordinary terms: "a '*' port" and "grade 4's bank" in `pick-fixed-ports`,
  `pick-set-or-ordered` and `pick-star-ports`, and "L1", "L2", "L3" in `regime-l-terminal-value`
  (check script). A definition "the least size bound at a '*' port" is refused, although it may
  range over exactly its `on`.
- What R5 (d) does give mechanically is the rendered domain: the question now reads over `on`.
  That part answers review 3 F1 and review 4 F4.
- **For a pass:** either make the instance reference constructible (for example, instances get ids,
  and a definition may say an instance only through `on`, which `render` substitutes), with the
  test that implements it and what it does on 102's text and on the stored drafts. Or drop the
  name test, keep the rendered domain, and restate §5's "On the cases", §6's R5 row and §6's
  closing paragraph: R5 (d) refuses D3 only when the author writes the narrow scope in `on`;
  otherwise readers find it (R8 brief 4).

**F2. R6's fourth and fifth cases still treat the same position in opposite ways. In both, current
information leaves more than one undominated act and the status quo is beaten. The note's reasons
do not separate them. The fifth case's reason also contradicts §3 item 2 and the source it
cites.**

- The third exit (fourth bullet) requires "several remain". With the status quo out and beaten
  only by X, at least one other remaining option Y is neither beaten by X nor beats it. (If X and
  Y tied on every reading, Y would beat the status quo too.) So X and Y are both undominated and
  unranked. The note's reason, "landing it chooses among nothing unranked", is false: landing X
  chooses X over Y. In note 102 itself, the third exit lands option 2 over option 1, which A4 left
  unseparated from it.
- The fifth bullet keeps the beaten status quo because "landing one is a choice under ignorance,
  which only a source may make". By the fourth bullet's own facts, landing X is the same kind of
  choice: among {X, Y} rather than among {X₁, X₂}. The only difference is how many of the
  undominated acts also beat the status quo. The note gives no source that makes that number
  decide whether to land.
- §3 item 2 now reads: "The act on no information is the best act on current information. When
  current information leaves several acts undominated and ranks none of them, the theory gives no
  unique act". The status quo in the fifth case is dominated, so it is not among the acts item 2
  leaves open. Milnor's impossibility is among criteria that all exclude a dominated act. His
  "strong domination" condition (an act better in every state is preferred) is met by all four
  criteria he compares (Laplace, Wald, Hurwicz, Savage); the conflict is among his other
  conditions. (This is from Milnor 1954 directly. The note says its own items 2 and 3 are "textbook
  statements".) So Milnor gives no support for keeping a strictly dominated act, and every
  criterion he examines rejects it.
- A1's "keeps running if nothing is learned" does not decide the matter either. The third exit
  changes what runs without anything being learned. So the note applies A1's description in one
  case and overrides it in the other.
- Review 4 F1 is therefore not resolved: its point was that the two cases are the same position,
  and the new text gives them different exits on reasons that hold for both.
- **For a pass:** one rule for "the status quo is out and several options remain undominated",
  applied whether one or several of them beat the status quo, and derived from §3 item 2 as it now
  reads. For example: land a dominating act only by a sourced selection rule, and otherwise stop
  and restart at A1 with the choice among the undominated acts as the decision. Or keep the status
  quo labelled in both cases, with a sourced reason why a dominated act may run, and amend §3
  item 2. State what each gives on 102.

**F3. §7 does not migrate the stored drafts that R7's rule is not met by on adoption (W10). One
cited draft is missing, and two drafts cited as A2 exits hold only A1. "The stored drafts stay as
records" covers none of them.**

- R7's rule: a draft that reaches an exit "is committed with the note that states the exit and is
  not deleted while anything cites it".
- `coin-incentive-strength.json`: added in `c7724f14` (note 82, "ask draft kept at its A2 exit")
  and deleted in `6a8d88f1` (note 85, which writes that it "is withdrawn: Rule S answers its
  question"). It is still cited by decision 2026-11-26 on coin incentives ("stops at A2 until that
  objective has a source") and by note 82 (check script item 6). It can be restored from
  `c7724f14`.
- `puzzle-set-standard.json` (cited by note 95 as "the A2 exit of the ask draft") and
  `pick-star-size-bound.json` (note 104: "A2 refused by the tool") hold only A1. R7's "On the cases"
  says they "keep their A2 inputs". That is what R7 would have done; it is not what is stored. The
  second can be rerun through the new `ask.py` (W10 "rerun"). The first may not be rerunnable.
- W10: "the stored outputs are adopted or rerun … what is not migrated yet is listed with its
  owner. A rule that existing work does not yet meet is a status line, not a rule." §7's only
  draft item is "the stored drafts stay as records", plus the round-2 pick drafts. M2 measures all
  three defects, and §7 then leaves them out.
- R7's gate also turns note 85's act, withdrawing an answered draft, into a refused commit. The
  rule does not say how a draft that is withdrawn but still cited is recorded. Under R7 it stays,
  so it needs a status of some kind (for example a `withdrawn` field). Otherwise it reads as live
  work.
- **For a pass:** in §7, restore `coin-incentive-strength.json` from `c7724f14` (or list it with an
  owner), rerun `pick-star-size-bound` through A2 under the new save, and list
  `puzzle-set-standard` as not migrated with its reason. Say how R7 records a draft that is
  withdrawn but still cited.

## Earlier rounds' findings

- **Review 3 (round 2, reader A).**
  - F1 is resolved in part. The domain is rendered from `on`, and the residual names a definition
    narrower than its `on`. But the new name test does not refuse 102 (F1 here).
  - F2 is resolved. The table is migrated to links in §7 under rule 14. The resolution rule is
    stated (a named section, else `## ` sections, else one unit; a decision is one unit; a
    directory or code file is one unit), and §4 is recounted (S1 on the count).
  - F3 is resolved. Objective and constraint rows must quote, a summary needs a code or script
    source, and `render` sends the enclosing item. On 102 this sends note 69 §4 rule 1 whole, with
    "A binding is legal when the template's pick and drop law and the ports' declared sorts allow
    it" (lines 100–105).
  - F4 is resolved in §7: both rows are corrected to D1 with A2 named, and the A4 sentence is
    amended (S3 on how the regrade is recorded).
  - F5 is resolved: `coin-incentive-strength` and note 95's citation are in M2, and the
    `decide.py` half is dropped. But see F3 on migrating them.
  - S1 to S4 are resolved. S5 is resolved only in part (S5 here).
- **Review 4 (round 2, reader B).**
  - F1 is not resolved (F2 here).
  - F2 is resolved. The rule is narrowed to keeping and staging drafts, it states A2's research
    route, and `decide.py` is out under W1.
  - F3 is resolved: links, the third column, a document with no `## ` heading counted as one unit.
  - F4 is resolved in part, as review 3 F1 (F1 here).
  - F5 is resolved (S3 here on the regrade's record).
  - S1 to S6 are resolved. M2 counts by kind and the trail excludes this note. The status line
    matches the index row. "Reading" is defined. 104 r4 F1 and F3 are in M2 and M3, and they say
    what review 4 of note 104 says (lines 64 and 116).
- **Reviews 1 and 2 (round 1)** were resolved as reviews 3 and 4 record, apart from the points
  carried into the findings above.

## Checked (holds)

- **§4's keyword counts.** `keyword_sections.py` gives 586 sections in 95 files (348 in 83 without
  "order") and 172 in 55 for 104, at `05b9831d` and `45615ece`. An independent split that skips
  fenced code gives the same figures. 104's terms miss decision 2026-11-24 "Rules for composed
  skill tests (theory/25)" and note 25 C3, as stated.
- **R1's first-row count.** It is 11: the decision, note 15 §7.18, note 38's 8 `## ` sections,
  and `procedure/README.md` step 5. Note 38 §3 is among the 11.
- **M2.** The kinds add up: three refused kinds raised in five findings (10 F1, 13 F1, 14 F1,
  14 F2, 15 F3), and six accepted findings of four kinds. The coin draft's history is as stated
  (`c7724f14`, `6a8d88f1`). `puzzle-set-standard` and `pick-star-size-bound` hold A1 only. The A2
  branch exits without `save`.
- **R2 on D1′.** The `offers` row is a constraint row in 102, so it is refused without a quote. The
  enclosing list item is rule 1 whole.
- **R6** classifies 102 correctly as the third exit given its A4 (S beaten by option 2 only). The
  computed exits are well defined under the transitive closure. A finite family enters as its
  members.
- **R7's gate is buildable.** `verify.py --commit` compares against HEAD, so it can see a deletion.
- **R4, R8** are unchanged from round 2, and review 3 checked them.
- **§7 on 102's rows.** The texts it corrects are as quoted (`research-asks.md` history row;
  the grading row's "The input table already held the text … Amended at A4").

## Minor (side)

- **S1. R1's count for the second row depends on two choices R1 does not fix.** By R1's rule,
  every reference in the second column becomes a link, and a code file is one unit. Then
  `interfaces/src/engine/compile.ts`, named inside note 56's entry, is a unit, and the row counts
  33 (104: 44). "Decisions 2026-11-24" expands to one entry or two: "Every problem carries an
  annotated solution" also cites note 25 (C6b). Also, the row names brainstorm 08 "§§2–5 as amended
  by its banner". The banner is at line 18, inside §0, so R1's units leave out the amending text
  the row names. Text before a document's first `## ` heading is never a unit.
- **S2. A7 still says the question states "its domain (A3)", and its fallbacks are "smaller
  instances from A3".** R5 (d) renders the domain from `on`. Neither the status line nor §7 lists
  A7, though the side commit says they name every step R1–R8 change. A fallback outside `on` would
  ask about an instance the unknown is not defined on.
- **S3. The regrade's record.** `research-question-quality.md` has no "Regrades" section. `ask.py
  grade` creates one, headed "Written by `ask.py grade`", only when a grade moves. §7 records the
  correction there by hand, under a tool's attribution. Say where the dated correction goes, and
  that A9's amendment for 102 is now R1's change to A2.
- **S4. R7's scope and gate.** The rule names "A2's, or any of A4's" exits. The mechanism says
  "every exit". `ask.py` also has A3's and A5's exits to A2, which do not save, and A6's exit, which
  does. Say which. Also say how the gate recognises a deletion "by `ask.py send`": for example, the
  same commit adds `docs/theory/NN-open-problem-<slug>.md`.
- **S5. R6's parenthesis** "(or all remaining options tie, with the status quo out: the first
  exit)" sits in a bullet whose action is "the ask may go on", and the second bullet already
  sends a tie to the first exit. It does not say which status quo the restarted A1 carries (review
  3 S5).
- **S6. R2 on computed rows sourced from data.** 102's operating-point row cites
  `content/grade4/procedure/bank`, a data directory, and `lesson-refusal-cap`'s cites
  `content/grade4/procedure/durations.json`. Neither is a code or script path, and neither can be
  quoted as prose. Say whether a pipeline-written data file counts, or that the row must cite the
  script that computed the figure.
- **S7.** R1 does not say that A1 must name at least one row. An empty list gives no units, and
  then there is nothing to refuse. M2's note 104 heading still reads "reviews 1 and 2 on main at
  `4d05da2f`", but its table now holds review 4's F1 and F3.

## Handed on

None. Every finding is on the note's text.
