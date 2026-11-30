# Theory review 6 of note 105: what makes every answer to a research ask usable (round 3, reader B)

- **Reviewer:** thread "Review note 105 round 3 (reviewer B)", reader B of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 6: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (none was on main when I started).
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 3 at `45615ece`
  (07c2e77e, the defect fixes, and 05b9831d, the side fixes).
- **Checked against:** `docs/research-asks.md` A1 to A9 and its history table; `procedure/ask.py`
  (every parser branch, `render`, `send`, `grade`); `procedure/verify.py` and the git hooks;
  `docs/workflow-correction.md` W1 (with note 87 R1), W2, W6, W9, W10; CLAUDE.md rules 2, 11 to 14 and
  its table "Find what governs your task"; decisions 2026-11-26 "Research asks are constructed, not
  checked", 2026-11-30 "A question a well-defined question can settle goes to the researchers";
  note 102 as sent, its answer and its grading row; note 100 reviews 10 to 16; note 101 review 1;
  note 104 and its reviews 1 to 4; notes 82 and 85 and the coin decisions; note 69 §4; note 38;
  reviews 1 to 4 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-6-check.py`](105-usable-answers-review-6-check.py) (same
  directory; reads git objects only; needs the full history, not a shallow clone) reproduces items 1
  to 4 below. I ran each rule's mechanism, as specified, on the case it claims to refuse.

## Question

Do round 3's counts hold; does each rule's mechanism refuse what the note says it refuses; are the
rules consistent with §3 and the record; are reviews 1 to 4 resolved?

## Verdict

Not accepted (F1 to F3 on the question; S1 to S5 are minor).

## Findings on the question

**F1. R6's third and fifth cases still rest on opposite principles, and the sentence round 3 added
to separate them is false on note 102 itself. The fifth case keeps an act every remaining beater
dominates, which no criterion Milnor considers would choose.**

- The third exit: "The derivation selects X: it is the one act known better than what runs, so
  landing it chooses among nothing unranked." But the case is "several remain": at least one other
  option Y remains, unbeaten and unseparated from X. Landing X chooses X over Y, which nothing ranks.
  On 102 that is option 2 landed over option 1, which R6's "On the cases" itself says is
  "unseparated from both". By §3 item 2 as round 3 words it ("When current information leaves
  several acts undominated and ranks none of them … Choosing one then is a convention, which the
  project takes only from a source"), the third exit is a convention with no source, the same
  position as landing a beater in the fifth case.
- The fifth case's reason is A1: the status quo "keeps running if nothing is learned, so it stays
  until a source or the answer selects". The third exit replaces the status quo on the same kind of
  knowledge (A4's derivation that it is beaten), with nothing learned from an answer. So A1's
  definition does not make the status quo stay in one case and not in the other. R6 reads it as
  binding in the fifth case and overrides it in the third.
- §3 item 2 cites Milnor 1954 for "no rule for choosing under ignorance meets all the natural
  requirements at once". In that paper's table of axioms against criteria (Laplace, Wald, Hurwicz,
  Savage), the axioms every criterion meets include strong domination: an act that another beats in
  every state is never chosen. The fifth case keeps exactly such an act. Choosing either beater, or
  even choosing one at random, is better on every reading than what the fifth case lands. So
  Milnor supports the opposite of the fifth case: whatever convention picks among the beaters, it
  is not "keep the beaten act". Keeping it is itself a choice under ignorance, and the one
  dominated choice.
- Review 4 F1 named this asymmetry. Round 3 changed the wording, not the asymmetry.
- **For a pass:** give the third and fifth cases one rule derived from §3 item 2. Either a beater
  lands in both cases, by a stated rule with a source for which one (the third exit's "the only act
  known better than what runs" is such a rule if a source adopts it, and then the fifth case needs
  its own answer for two such acts). Or neither lands, and the third exit goes with the fifth. If
  the beaten status quo is kept anywhere, give a source that admits a dominated interim act, and
  restate §3 item 2 to match. Strike "chooses among nothing unranked".

**F2. R5 (d)'s new refusal, "a definition that contains the name of an A3 instance", does not
refuse 102's U1. 102's instance names are descriptions, and U1's definition contains none of them.
§5's "names an instance: refused" and §6's "U1's definition names `mul.fact` (refused)" and "R5 (d)
refuses U1 as written" do not hold for the test as specified.**

- 102's A3 instances, as sent, are named "mul.fact, two ports of one sort, commutative",
  "div.fact, two ports of one sort, not commutative", "frac.decide_same, one carrier at two ports",
  "pv.compose, a variadic port" and "grade 4's bank". U1's definition says "applied at A3's mul.fact
  instance". It contains "mul.fact", and it contains no instance name (check script, item 1). A
  test for an instance name passes it.
- The test also refuses things it should not. Note 104's drafts name an instance "a '*' port". A
  definition that mentions a '*' port in general, without restricting its domain, would be refused.
- So R5 (d) leaves D3 to the same place as round 2: whether the author writes `on` as narrowly as
  the definition reads. Rendering the domain from `on` (round 3's answer to review 4 F4) does help
  the reader, but that is R8's reader, not a refusal. This is the pattern of review 1 F3, review 2
  F3 and F5, review 3 F1: a refusal claimed on 102 that the mechanism does not make.
- **For a pass:** specify what the test matches so that it refuses 102's U1 as written. For example,
  A3 instances could get a short `id` with a fixed form, and a definition could be refused if it
  contains an id, "A3" or "instance". Then show that 102's definition is refused under that form.
  Or drop the refusal and put "a definition that names its instance in words" in R5's residual,
  with §5 and §6 restated as conditional.

**F3. R7's commit-gate refusal of draft deletions rests on no measured defect. The only deletion
under `docs/ask-drafts/` in the history is a recorded withdrawal: note 85 withdraws
`coin-incentive-strength.json` by name, and the decision that cites it is superseded. M2's account
of it leaves out both facts. The rule also gives no way to withdraw a draft.**

- M2: "`coin-incentive-strength.json` was committed at its A2 exit (c7724f14, note 82) and deleted
  by note 85's commit (6a8d88f1), while decision 2026-11-26 on coin incentives and notes 82 and 85
  still cite it." But:
  - Note 85 cites it like this: "The draft `docs/ask-drafts/coin-incentive-strength.json` is
    withdrawn: Rule S answers its question (β and the threshold spacing)."
  - The decision that cites it, "2026-11-26. Coin prices scale with bought production, and puzzles
    pay on a bounded log gap scale", carries a **Superseded** banner (check script, item 3).
  - Note 82's mention is the trail as it stood when note 82 wrote it. The draft is in history at
    c7724f14.
- So the record shows one deletion, made by a note that says why. That is not a defect shown on the
  stored work (W1 as note 87 R1 binds it). R7's "the deletion of `coin-incentive-strength` is
  refused" would have blocked note 85's commit, and R7 gives no route for a draft whose question a
  later note answers. The rule "not deleted while anything cites it" makes that worse: a withdrawal
  is always cited by the note that withdraws it.
- `ask.py send` has never removed a committed draft either (102's draft was never committed), so the
  exception the gate makes for `send` has no case on record.
- The gate refusal is a change to `procedure/verify.py`, a kernel file (§7). Review 4 F2 failed
  round 2's `decide.py` refusal for the same reason, and round 3 dropped it. This refusal stands on
  the case that remains, and that case is a withdrawal.
- What is measured is what R7's other two parts answer: A2 exits that keep only A1
  (`puzzle-set-standard`, `pick-star-size-bound`), and a cited draft not staged (`pick-reading` at
  `df70db8d`). Saving at every exit and staging the draft answer those.
- **For a pass:** correct M2's bullet with note 85's withdrawal and the superseding banner, and drop
  the coin draft from M3's class unless it can be shown defective. Then either drop the gate
  refusal from R7 and §7 (keep the save and the staging), or measure a deletion that lost a record.
  If the refusal is kept, give it a withdrawal route (for example, a deletion is allowed in the
  commit of a note that says the draft is withdrawn and why), and check that note 85's commit would
  pass.

## Earlier rounds' findings

- **Review 4 (round 2, reader B).**
  - F1 is not resolved. See F1 above.
  - F2 is resolved for `decide.py --derived`, which is dropped. The gate refusal that replaced it has
    the same W1 problem: see F3.
  - F3 is resolved. The table is migrated to links by rule 14 (§7). The third column counts. A
    document with no `## ` is one unit. One count is off: see S1.
  - F4 is resolved for the render (the domain comes from `on`) and for the residual. The new
    instance-name refusal does not do what §6 says: see F2.
  - F5 is resolved. §7 corrects both rows and keeps the grade C, with A4's 2026-11-30 sentence
    amended (but see S5).
  - S1 to S6 are resolved. M2 counts by kind (3 refused in 5 findings; 6 accepted findings of 4
    kinds, which I recount the same). The status line, index row and §7 agree on A1, A2, A4, A5, A6,
    A8 and A9. §4 has a script and its section rule. R6 defines a reading. The count says "other
    than this one". 104 r4 F1 and F3 are in M2 and M3.
- **Review 3 (round 2, reader A).** F1: see F2 above. F2 is resolved, apart from S1. F3 is resolved:
  an objective or constraint row without a quote is refused, and the render sends the enclosing
  list item. For 102's `offers` row that is note 69 §4 rule 1, including "A binding is legal when the
  template's pick and drop law and the ports' declared sorts allow it" (69 lines 100 to 105). F4 is
  resolved. F5: R7 is narrowed and the coin draft is counted, but the count misreads it (F3 above).
  S1 to S5 are resolved: S4 by R6's finite and infinite families, S5 by the fifth case's
  parenthesis (but see S4 here).
- **Reviews 1 and 2 (round 1).** They stay resolved as review 4 recorded. The three-option case of
  review 1 F4 and review 2 F4 now lands at the third exit, and F1 above questions that exit.

## Checked (holds)

- **§4's keyword search** reproduces on the commit's tree: 586 sections in 95 files, 348 in 83
  without "order", 172 in 55 for 104's terms. 104's terms miss both note 25 C3 and decision
  2026-11-24 "Rules for composed skill tests". I get the same figures when the split skips `#` lines
  inside code fences, so the script's heading rule does not move them (check script, item 4).
- **R1's first row** is 11 units: one decision, note 15 §7.18, the eight `## ` sections of the
  resolution of 38, and `procedure/README.md`'s "The checks" (step 5 has no heading of its own).
- **M2's tables** match the reviews they cite: 100 reviews 1, 2 and 10 to 16, 101 review 1, and 104
  reviews 1, 2 and 4. `ask.py`'s A2 branch exits without `save`. `puzzle-set-standard.json` and
  `pick-star-size-bound.json` store only A1.
- **R2 on D1′.** The quote check with normalised whitespace finds rule 1's text across its line
  breaks. Rule 1 is one list item, so expanding to the enclosing item sends the second sentence.
- **R4, R3 and R8** are unchanged from round 2, and review 4 found them sound.

## Minor (side)

- **S1.** R1's count for the row "Build a teaching interface or skill module" is not 32 by R1's own
  rule. It is 6 (note 66 whole; "the `interfaces` stage" is no heading) + 1 (56 §4) + 1
  (`compile.ts`, "a code file … is one unit") + 1 (15 §7.16) + 4 (08 §§2 to 5) + 11 (07) + 7 (25)
  + 1 (`interfaces/README.md`) = 32, plus the decisions. "On the cases" counts decision 2026-11-24
  "Rules for composed skill tests (theory/25)" among the units. "decisions 2026-11-24" also matches
  "Every problem carries an annotated solution", whose body names theory/25. So the row is 33 or 34,
  and 104's total is 44 or 45 (check script, item 2). Say which entries the migration expands
  "adopted in decisions 2026-11-24" to. The conclusion does not change.
- **S2.** R2's rule and its mechanism differ. The rule says only objective and constraint rows must
  quote, and that model, operating-point and parameter rows may be summaries sourced to code. The
  mechanism refuses every unquoted row whose source is not code. Note 104's drafts have model rows
  sourced to notes (69, 80 §3.1) and to `content/grade4/TRANSLATE.md`. 102's operating-point row is
  sourced to a data directory (`content/grade4/procedure/bank`), which can be neither quoted nor
  counted as code. Say that such rows quote or move their source to the computing script, and
  whether a data path counts.
- **S3.** M2 has 104 r4 F1 and F3 but not F2: two options, (H⁻_b) and (H), that give the same legal
  bindings at every grade 4 context, so the separation between them is not real. It belongs in M3's
  "a false evaluation or elimination". R5's "two options with one setting" compares text, so it
  does not refuse this.
- **S4.** R6's fifth bullet has a parenthesis, "(or all remaining options tie, with the status quo
  out: the first exit)", inside a case that says "the ask may go on". The second bullet already
  covers that case. Move the parenthesis or delete it.
- **S5.** §7 records the correction to 102's grading "under the grading file's 'Regrades'". The file
  has no such section yet, and `ask.py grade` writes that section with the header "Written by
  `ask.py grade`". A hand entry would sit under a header that says otherwise. Name where the dated
  correction goes, for example the per-note row, which is written by hand.

## Handed on

None. Every finding is on the note's text.
