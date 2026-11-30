# Theory review 4 of note 105: what makes every answer to a research ask usable (round 2, reader B)

- **Reviewer:** thread "Review note 105 round 2 (reviewer B)", reader B of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 4: reviews are numbered per note, and reader A
  of a round takes the first number of the pair and reader B the second (reviews 1 and 2 were
  round 1).
- **Not read:** reader A's review of this round. None was on main when I started or when I
  recorded this (`origin/main` at `b5c1445`, no `105-usable-answers-review-3*` file).
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 2, at `81e54e0`
  (unchanged at `b5c1445`).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9, its property table and "How the construction meets the
    history"; `procedure/ask.py` (every parser branch, `render`, `send`, `grade`);
    `procedure/check_ask.py`;
  - `docs/workflow-correction.md` W1 (with note 87 R1), W2, W5, W6, W9, W10 and its procedure;
  - CLAUDE.md rules 2, 11 to 14, its table "Find what governs your task" and its repo convention
    "Never leave two live versions";
  - decisions 2026-11-26 "Research asks are constructed, not checked", 2026-11-30 "A question a
    well-defined question can settle goes to the researchers", 2026-11-30 "Two independent
    reviewers read each review round of a theory note", 2026-11-30 "A course's puzzles are a
    maximal feasible set (note 95)";
  - the cases: note 102, its answer `102-pick-law-resolution.md` and its row "102 → 102 res." in
    `docs/reviews/research-question-quality.md`; note 100 §2 item 3 and reviews 1, 2, 10 to 16;
    note 101 review 1; note 104 and its reviews 1, 2 and 4; notes 95 and 96; note 38 §3; note 69
    §4;
  - reviews 1 and 2 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-4-check.py`](105-usable-answers-review-4-check.py) (same
  directory; run as its docstring says; reads git objects only) reproduces §1's trail counts, §4's
  keyword search, the documents CLAUDE.md's two rows name with their sections and links, and every
  ask draft's stored steps. For each rule I ran the measured defect through the mechanism as
  specified, against `ask.py` as it stands, with the author's choices as the record shows them.

## Question

Do §1's counts hold on main; would each rule's mechanism, as specified, refuse the defect it is
derived from; is each rule consistent with the results the note cites (§3) and with the record; and
are reviews 1 and 2's findings resolved?

## Verdict

Not accepted (F1 to F5 on the question; S1 to S6 are minor).

## Findings on the question

**F1. R6's fifth case maps "not determined" to a status quo that A4 has shown beaten. That
contradicts §3 item 2, the result the note derives its exits from, and the third exit does the
very thing the fifth case refuses to do.**

- §3 item 2: "The act on no information should be one not known to be worse than another
  available act." R6's fifth case ("several remain, the status quo is out, and more than one
  remaining option beats it") keeps the beaten status quo as that act, "with the cost stated". So
  the fifth case chooses the one kind of act §3 item 2 excludes.
- Its reason is: "Choosing among those options as a stand-in is the pending decision itself, which
  nothing ranks yet." The third exit is in the same position. It applies when "several remain", so
  X is unseparated from at least one other remaining option. It still lands X as a stand-in for
  the comparison the ask goes on to pose. In the fifth case, any remaining beater Y would also do:
  Y beats the status quo, and Y is not known to be worse than any remaining option. That is
  exactly §3 item 2's condition. The note gives no source for treating one beater differently from
  two.
- The case can be reached in ordinary use (W1): it needs only three or more options, which A1
  allows, with two of them beating the status quo on every reading. Note 96 §3 is a recorded case of
  the same shape with one beater (r = 2 beats r = 1 everywhere; r = 3 does not).
- **For a pass:** either derive the fifth case from §3 item 2 (for example, land a remaining
  beater, with a stated rule for which one, or stop the ask and restart at A1 with the choice among
  the beaters as the decision), or give a sourced reason why a beaten status quo is the right act
  on no information there and the third exit's landing is not, and amend §3 item 2 to match.

**F2. R7's rule and mechanism disagree about A2 exits, and the record has a decision of the kind
the mechanism declares impossible. Its `decide.py --derived` refusal starts a kernel change
against a defect the note itself says was not measured.**

- **Rule against mechanism.** The rule: "A decision taken by the construction (A4's second or third
  exit, or a restart at A1 forced by the first exit or by A2's) is made with `ask.py` … A decision
  entry that rests on such an exit cites the draft." The mechanism: `--derived` "refuses a draft
  that is … not stopped at the second or third exit … A draft at the first or A2 exit selects
  nothing, so no decision entry can rest on it."
- **The record.** Decision 2026-11-30 "A course's puzzles are a maximal feasible set (note 95)"
  rests on an A2 exit. Note 95's status says: "This settles the A2 exit of the ask draft
  `docs/ask-drafts/puzzle-set-standard.json`." It was settled by a research note, as A2's own text
  allows ("Settle it first, by 'How to settle an open question' in CLAUDE.md or by constructing an
  ask for it from A1"), and not with `ask.py`. Under R7's rule that entry must cite its draft.
  Under its mechanism it cannot. And "is made with `ask.py`" contradicts A2's first route, which R7
  does not say it amends.
- **W1.** M2 says: "None of these five is shown defective for the lack of a trail." Review 2 F3
  failed round 1 on this point: W1, as note 87 R1 binds it, starts a change "only on a defect shown
  on the stored work, on the work in flight, or on an input the tool's ordinary use produces".
  Round 2 states the missing measurement, but keeps the `decide.py` refusal, a kernel file under
  §7.
- **What is measured.** Two parts of R7 do have a measured defect.
  - The A2 exit discards the draft. `puzzle-set-standard.json` holds only A1, while note 95 cites it
    as "the A2 exit". A new case is on main now: `pick-star-size-bound.json` (note 104 round 3)
    stores only A1 (check script, item 5).
  - A note cited a draft that was not on main (`pick-reading.json` at `df70db8d`).
- **For a pass:** limit the change to what is measured (`ask.py` keeps the draft at every exit; a
  note that takes an exit commits its draft). Otherwise measure a decision made defective by the
  lack of `--derived`. Say how a decision that settles an A2 exit by research cites its draft, or
  take the A2 exit out of the rule's parenthesis. Either way, square "made with `ask.py`" with A2's
  first route.

**F3. R1's mechanism reads CLAUDE.md's table as if it were machine-readable. It is prose, and in
104's own row the document whose section 104 missed is named without a link. The note does not say
how `ask.py` resolves a reference, so its "refuses" for 104 rests on an unspecified parse.**

- R1's mechanism says "`ask.py` reads the table, lists the sections". In the two rows §4 and R1
  use:
  - **"Build a teaching interface or skill module"** has five links: notes 66 and 56, brainstorms
    08 and 07, `interfaces/README.md`. "note 15 §7.16 rules 4–6, 13" and "note 25 (adopted in
    decisions 2026-11-24)" are plain text. Note 25 C3 is the section 104 review 1 F1 names. R1's
    "On the cases" says note 25 "must be" disposed of, which holds only if the parser turns "note
    25" into `docs/theory/25-interface-composition-resolution.md`.
  - **"Turn sampled problems into game tasks"** names its decision as "problems are hands-on tasks".
    The heading is "2026-11-25: Skills come only from procedure P; problems are hands-on tasks".
    "note 15 §7.18" and "`procedure/README.md` step 5" are plain text. Only the resolution of 38 is
    a link, so 102's case (38 §3) does work.
  - Other rows use forms no rule resolves: "Notes 11–14", "decisions on income, completion, failed
    lessons", "the resolutions of 41 (value), 42 (pass rules) and 44", "`game/src/core/`" (a
    directory). The third column ("Open questions you must not settle by invention") names
    governing notes in the scheduler and economy rows (48, 49, 75, 88, 90). R1 does not say whether
    they count.
- `interfaces/README.md` is named by 104's row and has no `## ` section. Under "the document's `## `
  sections where it does not [name sections]", nothing in it is disposed of.
- §4's count "46 `## ` sections" is the whole of brainstorm 08 (8) and note 56 (6), plus 38 (8),
  66 (6), 07 (11) and 25 (7). The rows name only §§2–5 and §4 of the first two. By R1's own rule the
  count is 38 sections, plus `procedure/README.md` step 5, plus note 15's named sections. This does
  not change the conclusion that the list is short.
- **For a pass:** specify how each reference form in the table resolves to sections, and what the
  tool does with one it cannot resolve (refuse, or list it for a manual disposal). Or migrate the
  table to links, which is a change to CLAUDE.md by rule 14 and belongs in §7. Treat a named
  document with no `## ` heading as one unit. Say whether the third column counts.

**F4. R5 (d) compares the unknown's `on` with the component's scope. But `on` is a new field the
author writes beside the definition, and nothing ties the two. 102 shows the gap: its rendered
question already said "on the domain above" over every instance, while its definition said "at
A3's mul.fact instance". §6's "refused mechanically by R5 (d)" holds only if the author's `on`
matches their definition.**

- `ask.py render` writes every question as "Determine {definition}, on the domain above (instances
  {all A3 instances}; …)". 102's Q1 therefore read "on the domain above (instances mul.fact, …,
  grade 4's bank …)", while its definition was "applied at A3's mul.fact instance". The author
  saw a question stated over the bank and did not see that the unknown only covered one instance.
  That is D3.
- Under R5 the author writes `on`. An author who reads the unknown as answering for the bank, which
  is D3's error, writes `on: [grade 4's bank, …]`. (d) then passes, and the definition still
  measures mul.fact. The parser cannot read the definition's domain. R5's residual names a scope
  "stated narrower than the setting's effect" and does not name this.
- **For a pass:** render the question's domain from `on` and not from every A3 instance, so that a
  definition narrower than `on` sits in a question that a reader (R8 brief 4) can see. Add "an `on`
  wider than the definition ranges over" to R5's residual. Restate §6's R5 row as conditional on it.

**F5. §7 leaves live the two texts that state the reading D1 refutes: research-asks.md's
history row for 102, and 102's grading row with its "Amended at A4".**

- D1 (with note 100 §2 item 3) says the governing text was missing from the input table (note 15
  §7.10 rule 3, note 38 §3 "Use the declared port symmetries only", verified at line 67). It says
  that A2, not A4, let it through: "A2 records whatever search the author made".
- `research-asks.md`, "How the construction meets the history", says 102's "own input rows (note 69
  §4 rules 1 and 2) define a binding … compared by equality", and that A4 rules the failure out.
- `research-question-quality.md`, row "102 → 102 res.", says: "The input table already held the
  text that fixes the reading … Amended at A4". Rule 11 and A9 require the grade to amend "the step
  that let it through".
- §7 adds history rows "for §1's classes". It does not strike or correct these two. Once the note
  is adopted, there would be two live versions of what let 102 through (CLAUDE.md, repo
  conventions: "Never leave two live versions").
- **For a pass:** add to §7 the correction of both texts, each pointing to D1. Use `ask.py grade
  102 --reason` to record that the step was A2 (its `## Regrades` record). Say whether A4's
  2026-11-30 amendment stays as written, given that it was derived from the reading D1 now
  rejects.

## Round 1's findings

- **Review 1.**
  - F1 resolved: M2 is recounted by what the parsers refuse, and a reader sees 14 F1 in both rows.
  - F2 resolved: M3 no longer cites note 104 as a success. 104 r1 F1 and r2 F1 are in M2 and M3.
  - F3 resolved: §6 says, rule by rule, whether it refuses or prompts.
  - F4 resolved by R6 (pairwise classes, every exit computed, the "S beats every option" case is the
    second exit), apart from F1 above.
  - F5 partly resolved: the trigger is the `--derived` field, not wording, and A2 drafts are kept.
    See F2 above.
  - S1 resolved (§7). S2 resolved: R5 (c) splits options only. S3 resolved by R2.
- **Review 2.**
  - F1 resolved: D1 is restated against note 100 §2 item 3, and R2 checks quotes against the
    source.
  - F2 resolved. F6 resolved.
  - F3 partly resolved: recognition is by `--derived`, and the declared tie is residual. The W1
    point stands (F2 above).
  - F4 resolved: the third exit is landed, and there is a rule for several beaters. But see F1.
  - F5 resolved by R5 (d), apart from F4 above.
  - S1, S2 and S3 resolved: `check_ask.py` is in §7, and 104's status quo cases are in M3.

## Checked (holds)

- **§1 M2's trail at `95931b49`.**
  - 18 numbered notes from 68 on contain "A4", and 6 of them mention `ask.py` (68, 80, 81, 92, 99,
    104). These counts leave out note 105 itself, which is on that commit (see S5).
  - Three 2026-11-30 decisions cite an A4 exit and no draft: note 93 (C6), note 92 C1 and note 98.
    Two are by derivation and cite neither A4 nor a draft: note 94 with 92 C3, and note 96.
  - `ask.py`'s A2 branch calls `die` without `save`; its A4 branch saves. `puzzle-set-standard.json`
    holds A1 only. `pick-reading.json` is on main now and was added by `60ed8ee`.
- **§4's keyword search.** The file counts reproduce exactly: 96, 84 and 56. My split at `## ` and
  `### ` gives 595, 354 and 175 sections (see S3). 104's terms hit neither decision 2026-11-24
  "Rules for composed skill tests" nor note 25 C3.
- **M1 and the quotations.**
  - D1's quotations are exact: note 38 §3 line 67, note 15's "typed local template with ports,
    guard and symmetries", and note 69 §4 rule 1's second sentence.
  - 102's "differ on one act class only", U1 "at A3's mul.fact instance", and its instance list
    (with "grade 4's bank" as the operating point) are as R5 states them.
  - `docs/reviews/theory/` holds no review of note 102 (D6).
  - Note 14 F1 has both parts M2 gives it: the pair is not the ends, and two of five named readings
    are evaluated.
- **R6 on 102 and on note 96.** On 102 as built (S beaten by option 2 only, option 1 unseparated),
  the third exit follows. Note 96's adopted R2 (two reviewers) is the third exit's configuration,
  so the third exit agrees with the record.
- **R8.** It applies the 2026-11-30 two-reader decision at the one point A8 left without a reader.
  Its brief items map onto §1's classes that no parser refuses.
- **§7.** Every ask already sent is answered or withdrawn (theory index). The kernel list includes
  `check_ask.py`.

## Minor (side)

- **S1.** M2's sentence "four defects, in five findings (one defect, the status quo outside the
  options, three times)" does not add up. The five findings are 10 F1, 13 F1, 14 F1, 14 F2 and
  15 F3. Counted by kind, they hold three defects: status quo, unevaluated options, declared tie.
  State the count used. Also, M2's heading says "rounds 6 to 9", but its last row is reviews 1 and
  2 (round 1).
- **S2.** The status line says "Governs: … research-asks.md A1–A8". The index row says "A1, A4, A5,
  A6". §7 changes A1, A2, A4, A5, A6, A8 and A9. Make the three agree.
- **S3.** §4 does not say how sections are split. With the method stated, the figures reproduce.
- **S4.** R6's "beats the other on every reading of the inputs" does not define a "reading". R3
  sends two readings of the sources to A2's exit, so A4 should see only one. If "reading" means a
  sourced range of an input (as note 96's interval of d), say so.
- **S5.** "Of the 18 numbered notes from 68 on" at `95931b49`: that commit holds 19, counting note
  105. Say "other than this note".
- **S6.** New measurement after the counted commit: note 104 review 4 F1 (an A4 separation that
  rests on a premise with no A2 row) and F3 (the status quo is not A1's). Both are §1 classes the
  parsers do not refuse. They belong in M2 and M3 next round.

## Handed on

None. Every finding is on the note's text.
