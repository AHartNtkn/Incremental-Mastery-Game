# Theory review 3 of note 105: what makes every answer to a research ask usable (round 2, reader A)

- **Reviewer:** thread "Review note 105 round 2 (reviewer A)", reader A of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 3: reviews are numbered per note, and reader A
  takes the first number of the round.
- **Not read:** reader B's review of this round. None was on main when I started or when I wrote
  this.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 2 at `c8e95326`.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9, its history and property tables; `procedure/ask.py` (every
    parser branch, `render`, `send`, `grade`); `procedure/check_ask.py`;
  - `docs/workflow-correction.md` W1, W2, W5, W6, W9, W10 and its procedure;
  - CLAUDE.md rules 2, 11, 12, 13, 14 and its table "Find what governs your task"; decisions
    2026-11-26 "Research asks are constructed, not checked", 2026-11-26 "Review findings are
    measured defects, and behaviour-preserving changes need no review round", 2026-11-30 "A question
    a well-defined question can settle goes to the researchers";
  - the measured cases: [note 102](../../theory/102-open-problem-pick-law-objective.md), its
    [answer](../../theory/102-pick-law-resolution.md) and its row in
    `docs/reviews/research-question-quality.md`; note 100 §2 item 3 and its reviews 1, 2, 10 and 12
    to 16; note 101 review 1; note 104 and its reviews 1, 2 and 4; note 69 §4; note 38 §3;
  - reviews 1 and 2 of note 105 (round 1), finding by finding.
- **Method:** [`105-usable-answers-review-3-check.py`](105-usable-answers-review-3-check.py) (same
  directory; reads git objects only) reproduces every figure below, and the round-1 check script
  reproduces M2's trail at `95931b49` and `c8e95326`. For each rule I ran note 102's stored
  artefacts, and note 100's and 104's as reviewed, through the mechanism the rule specifies, with
  each author's choices as the record shows them.

## Question

Do §1's measurements hold on main? Would each rule's mechanism actually refuse the measured defect
it claims to reach, as W2 and W6 require, and are the residuals complete (W9)? Are the findings of
reviews 1 and 2 resolved?

## Verdict

Not accepted (F1 to F5 on the question; S1 to S5 are minor).

## Findings on the question

**F1. R5 (d) does not refuse D3 mechanically. It compares the component's scope with `on`, a field
the author writes, and nothing ties `on` to the unknown's definition. Note 102's own artefacts give
an `on` that passes. So §6's "Refused mechanically by R5 (d)" is the pattern of round-1 review 1 F3
and review 2 F5 again.**

- R5 (d): the parser refuses "an unknown whose `on` (its A3 instances) does not include the scope of
  what it decides". §5 says "U1 is on `mul.fact`; (d) refuses (D3)". §6 says "Refused mechanically by
  R5 (d)".
- Where does "U1 is on `mul.fact`" come from? It comes from the free text of U1's definition:
  "applied at A3's mul.fact instance". The rest of 102's ask puts U1 on every instance. Its Q1 asks
  for the unknown "on the domain above (instances mul.fact, …, grade 4's bank; states reachable from
  the start states)", and A5 defines every unknown "on A3's domain". An author transcribing 102 into
  R5's form can write `on` as A3's instances, which is what the sent question says. Then (d) passes,
  and the definition still says "applied at mul.fact".
- So (d) refuses D3 only when the author enters the narrow scope in `on`. Seeing that narrow scope
  was the judgment the author did not make. R5's residual names the split into components and a
  scope stated too narrow. It does not name an `on` wider than the definition the unknown actually
  states.
- **For a pass:** construct the question's domain from `on`. `render` would then write "on the
  domain above" as the instances in `on`, so the researcher sees the scope the parser checked.
  Name "a definition narrower than its `on`" in R5's residual, for R8's readers (item 4). Restate
  §6's row and its closing paragraph to say what (d) refuses given which author choice, as R1 to R3
  now do.

**F2. R1's mechanism cannot be built as specified against the table on main. Two of the three
entries in the row 102 lands in do not resolve to a document or a section, and §7 does not migrate
the table. §4's "46 `## ` sections" does not follow R1's own counting rule.**

- R1: "`ask.py` reads the table, lists the sections". It disposes "the named sections where a row
  names them, the document's `## ` sections where it does not". The parser also refuses "a row name
  that is not in the table".
- The row "Turn sampled problems into game tasks" reads: `Decision "problems are hands-on tasks";
  note 15 §7.18 (rules from the [resolution of problem 38](…), which holds the exact tests);
  `procedure/README.md` step 5`. Each entry fails differently:
  - `decisions.md` has no heading "problems are hands-on tasks". The decision is "2026-11-25: Skills
    come only from procedure P; problems are hands-on tasks", and a decision has no `## ` sections.
  - "note 15 §7.18" is not a link, and §7.18 is a `###` heading.
  - `procedure/README.md` has no heading for step 5. It is an item inside "## The checks".
  - Only note 38 is a link with `## ` sections.
- Other rows use forms that resolve less well still: "notes 11–14", "decisions on income,
  completion, failed lessons", "decisions of 2026-11-25", "§§2–5 as amended by its banner", a
  directory (`game/src/core/`) and code files (`compile.ts`, `pipeline.py`). The note does not say
  how any of these becomes a disposal list. Under W2 the listing is R1's guide, and its refusal
  checks against that listing.
- §7 changes CLAUDE.md only for R8 ("rule 11 gets R8's step"). It does not make the table
  machine-readable or change it by rule 14's procedure. R1's residual brings in CLAUDE.md's
  procedure only "when one is found" missing.
- §4: "The documents those two rows name have 46 `## ` sections". 46 is the whole-document count of
  notes 38, 66, 56, brainstorms 08 and 07, and note 25 (8 + 6 + 6 + 8 + 11 + 7). R1's rule counts
  the named sections where a row names them: 56 §4 and brainstorm 08 §§2–5. By that rule the count
  is 38, with `procedure/README.md` step 5 as one. The conclusion ("a short list") holds either way.
- **For a pass:** state how each form of table entry resolves to documents and sections. Or put a
  machine-readable form of the table in §7 as a CLAUDE.md change under rule 14, with what it lists
  for 102's and 104's rows. Recount §4 by R1's rule.

**F3. R2 accepts D1′ in both of the forms the rule allows. A verbatim quote cut short passes, and an
unquoted row passes as "summary", which is the excerpt the researchers said they could not take as
authoritative. §6's "quoted in full or marked a summary" is not what the mechanism gives, and the note
gives no reason, under W6, not to refuse an unquoted constraint or objective row.**

- D1′ is the `offers` row: it stops before note 69 §4 rule 1's second sentence, "A binding is legal
  when the template's pick and drop law and the ports' declared sorts allow it."
- Under R2 the author may quote "every legal binding of visible carriers to the type's input ports".
  That text is verbatim in note 69 (check script), so the parser accepts it. The second sentence is
  still left out. The residual names this case ("a quote cut short"), so §5 is consistent, but §6
  says the row "is quoted in full or marked a summary", and the mechanism forces neither.
- The other branch, "a row with no quote renders its value as 'summary'", sends D1′ unchanged with a
  label. The grading row records the researchers' reaction to exactly that row: they "worked from an
  excerpt and could not take it as authoritative". M3 classes D1′ as refused by nothing. R2 leaves
  it refused by nothing, and W6 asks for a refusal where one is possible.
- A row of kind `objective` or `constraint` has a governing text by definition (A2: "Search
  `decisions.md` … for each requirement"). The rows with computed values (operating point,
  parameter: "5,329 ports-law trace steps") are the ones a quote cannot give. The note does not
  draw that line.
- **For a pass:** either refuse an objective or constraint row without a quote, keeping "summary"
  for computed rows with their script as source, or argue why a summary of a governing text may be
  sent. Restate §6's R2 row to say what the mechanism refuses.

**F4. The live text still says the opposite of D1. The grading row of 102 and the history row of
`research-asks.md` say 102's input table held the text that fixes the reading. The grade's
`--amends A4` names a step that §1 now says was not the root. §7 corrects neither.**

- M1, D1: "Neither text [note 15 §7.10 rule 3, note 38 §3] was an input row … D1 is the root. With
  the symmetry texts in the table, U1 is not a fact the inputs fix … That is A2's exit". That is
  review 2 F1's correction, and it holds against note 100 §2 item 3 (lines 66–69).
- `docs/reviews/research-question-quality.md`, row "102 → 102 res.": "The input table already held
  the text that fixes the reading (note 69 §4 rule 1 binds carriers to ports, rule 2 compares by
  equality …) … Amended at A4". `research-asks.md`, "How the construction meets the history": its
  input rows "define a binding as a binding of carriers to ports, compared by equality", with the
  ruling step A4.
- The A4 amendment those rows justify ("A comparison the rows' own text decides takes the second
  exit") is the path review 2 F1 showed turns 102 into a wrongly taken decision when the table
  misses the symmetry clause. R1 is the repair, but the old account stays live beside it. CLAUDE.md:
  "When a new rule supersedes old text, strike or banner the old text … Never leave two live
  versions". A9: "amend the step" that let the failure through, which by D1 is A2.
- §7 adds "rows in 'How the construction meets the history' for §1's classes". It does not correct
  the 102 row, the grading row's account, or which step the grade amends.
- **For a pass:** list in §7 the correction of both rows to D1, with the regrade or a dated note on
  the grading row naming A2 as the step (by `ask.py grade` if the step changes). Say whether the A4
  sentence "A comparison the rows' own text decides takes the second exit" stands once R1 holds, or
  how it changes.

**F5. R7's rule and its mechanism disagree on A2 and first-exit drafts, and the one measured defect
of R7's class on main is missing from M2. That is a decision, and two notes, citing a draft that no
commit holds. Round-1 review 1 F5 named it.**

- R7's rule: a decision taken by "A4's second or third exit, or a restart at A1 forced by the first
  exit or by A2's" is made with `ask.py`, and "a decision entry that rests on such an exit cites the
  draft". Its mechanism: `--derived` "refuses a draft … not stopped at the second or third exit … A
  draft at the first or A2 exit selects nothing, so no decision entry can rest on it."
- So the citations the rule requires for A2 and first-exit restarts have no mechanism. Those are the
  cases on the record:
  - decision 2026-11-26 on coin incentives: "The ask that would derive them
    (`docs/ask-drafts/coin-incentive-strength.json`) stops at A2";
  - note 95's status, "This settles the A2 exit of the ask draft", over `puzzle-set-standard.json`,
    which holds only A1.
- `coin-incentive-strength.json` is cited by `decisions.md` and notes 82 and 85, and it is in no
  commit (check script). That is a defect shown on stored work: the trail the entry cites does not
  exist. M2 instead says "None of these five is shown defective for the lack of a trail", and it
  counts only 2026-11-30 entries. Review 1 F5 listed this draft, and round 2 dropped it.
- R7's refusal then rests on no measured defect it would refuse (W1; review 2 F3's "W1 asks for the
  defect measured before the change"). Keeping the draft at A2 exits (the `ask.py` half) does answer
  a measured case. The `decide.py` half reaches neither case.
- **For a pass:** count `coin-incentive-strength.json` and note 95's citation in M2. Then give A2 and
  first-exit restarts a recorded citation that `decide.py` checks is committed (for example
  `--derived` accepting them as "rests on a pending input", selecting nothing), or narrow R7's rule
  to the second and third exits and put those citations in its residual.

## Round 1's findings

- **Review 1:** F1 is resolved: M2 is now per finding, by what each parser does. F2 is resolved: M3's
  claim is dropped, and 104 r1 F1 and r2 F1 are counted. F3 is resolved for R1 to R4, which §5 and
  §6 now state as prompts, except at R5 (d) (F1) and R2's §6 row (F3). F4 is resolved by R6: every
  pair is classified, S beating every option gives the second exit, and the partial-decision exit
  is stated and accepted by R7's `--derived`. F5 is resolved in part: `--derived` keys the
  recognition and A2 drafts are kept, but `coin-incentive-strength` is dropped (F5 here). S1, S2
  and S3 are resolved.
- **Review 2:** F1 is resolved in the note (D1 against note 100 §2 item 3, R2's quote against the
  source, the class measured), but not in the live texts (F4 here). F2 and F6 are resolved. F3 is
  resolved for recognition and the declared tie (no path from a first-exit draft), but not for W1
  (F5 here). F4 is resolved: X is landed, several beaters keep S labelled, and the pairs are
  recorded. F5 is resolved in the rule by (d), but not in its mechanism (F1 here). S1, S2 and S3 are
  resolved.

## Checked (holds)

- **M1.** Every quotation of the answer is exact (lines 4, 18, 31, 122, 453 of
  `102-pick-law-resolution.md`), as are the grading row and note 69 §4 rule 1's second sentence.
  102's recorded terms hold no "symmetr" or "equal", and note 38 §3 holds "Use the declared port
  symmetries only".
- **M2.** Note 100 reviews 10 F1, 13 F1, 14 F1, 14 F2, 15 F2, 15 F3, 16 F2, 12 F2, 1 F1 and 2 F1 say
  what the table says, and the refuse/accept column matches `ask.py`'s A1 and A4 parsers. The trail
  reproduces: 18 notes from 68 on cite A4 and 6 mention `ask.py`, excluding note 105 itself (19
  and 7 with it at `95931b49`). The five 2026-11-30 decisions taken by derivation are as stated.
  The A2 branch exits without `save`. `pick-reading.json` is on main now.
- **M3.** The classes and the "refused" column agree with `ask.py`, including the in-flight refusal
  (`unsettled_note`) for 104 r2 F1.
- **§4.** The keyword counts reproduce to within a few sections (S2). 104's terms miss both decision
  2026-11-24 "Rules for composed skill tests (theory/25)" and note 25 C3, and the two rows do name
  note 38 and note 25.
- **R4** constructs exhaustive cells. Its residual (P carries a claim, and an action may not follow
  from P) is the one review 1 F3 asked for. §7 now lists `check_ask.py`.
- **R6's** computed exits are well-defined under the transitive closure: S beating all gives the
  second exit, and 102 gives the third. Review 1 F4's and review 2 F4's three-option case gives the
  third exit, as the note says. A declared tie has no path.
- **R8's** mechanism (records bound to the draft's hash, voided by any later `set`, `send` refusing
  without two passes) refuses D6. It is a judgment check under note 56 §3, as stated.

## Minor (side)

- **S1.** M2's count wording. "Refuse four defects, in five findings (one defect … three times)"
  gives three defects by its own arithmetic: the status quo outside the options, named options left
  unevaluated (13 F1 and 14 F1, one round-8 defect), and a declared tie. "Accepted five findings"
  is next to six listed, because 14 F1 is on both sides. The heading "Note 100, rounds 6 to 9"
  covers reviews 1 F1 and 2 F1 (rounds 1 and 2).
- **S2.** §4's figures have no script, and the note does not define "section". At `95931b49`,
  splitting at every heading level, I get 595 sections in 96 files, 354 in 84 without "order", and
  175 in 56 for 104 (case-insensitive); case-sensitive gives 587/95, 350/84 and 174/56. The note's
  592/96, 353/84 and 174/56 are close. Commit a script.
- **S3.** The theory index row still reads "A1, A4, A5, A6 … decisions taken by A4's exits". The
  status line now says A1–A8, R1 amends A2, R8 amends A8, and R7 touches `decide.py`.
- **S4.** R5 (b) admits a family with a parameter and a range. R6 "lists every pair" of options and
  ends at "one option remains: decide it". The note does not say whether a family is one option or
  many in R6's pairs, or how the second exit picks a member when the one remaining option is a
  family. That is note 100 r15 F2's and r16 F2's case.
- **S5.** R6 takes the first exit when "all remaining options tie", including when S is out, beaten
  by tied options. The restart then keeps a status quo known to be beaten, which §3 item 2 says the
  no-information act should not be. Say whether the third exit's landing applies there, or give this
  as residual.

## Handed on

None. Every finding is on the note's text. For the next round: note 104 review 4 landed four seconds
before this round's commit, so the note could not have counted it. It records a second exit taken
through `ask.py` (`pick-fixed-ports`, `pick-set-or-ordered`: verdict `separated`) on a premise with
no A2 row (F1), a strict separation that does not hold (F2), and a status quo entered without the
landing that R6's third exit requires (F3). These are new instances of M3's classes.
