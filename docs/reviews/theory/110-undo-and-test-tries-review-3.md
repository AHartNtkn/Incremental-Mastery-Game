# Theory review 3 of note 110: undo and the test's cap (round 2, reader A)

- **Reviewer:** thread "Review note 110 round 2 (reviewer A)", reader A of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 3: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `3c4dfca0`
  (round 2, re-derived whole by note 103 R2 method (b)), and its index row. The note is unchanged
  on main at `153552dc`.
- **Checked against:**
  - round 1's [review 1](110-undo-and-test-tries-review-1.md) and
    [review 2](110-undo-and-test-tries-review-2.md);
  - note 68 (§§1 to 5); decisions 2026-11-26 "A lesson item allows three tries at each commit
    site" and 2026-11-30 "Every lesson and guide is bounded at each commit site, over all methods";
  - note 44 items 1 to 4 and the finiteness paragraph after item 4; note 46 R3; note 67 §4 (as
    amended); `docs/reviews/tools/durations-review-2.md`; `procedure/durations.py`; decisions
    2026-11-30 "Durations price each mode as the engine runs it, and refuse unbounded items
    (durations review 2)" and "Durations read the tries per site that theory 110 publishes";
  - note 103 (R2, R3); brainstorm 07 §§5 and 8 with the decisions of 2026-11-24 that adopt
    parts of it ("Interfaces never perform a step that is a skill", "Every problem carries an
    annotated solution"); note 79 §2.2; note 15 §7.16 rule 8;
  - `docs/research-asks.md` A1 to A6; the decision 2026-11-30 "A question a well-defined question
    can settle goes to the researchers"; CLAUDE.md rules 1, 2, 9, 11 and 12 and the repo
    convention on superseded text;
  - the code §3 is about: `interfaces/src/engine/session.ts`, `guide.ts`, `compile.ts`
    (`enabled`, `apply`, `alive`, `budget`, `site`), `gates.ts` (G2), and the hand-written items
    `game/src/content/stub.ts` and `fallback.ts`;
  - the cited papers' published records: O'Hara and Payne (1999), *IJHCS* 50(1), 41–59
    (doi:10.1006/ijhc.1998.0234), the library record's abstract; O'Hara and Payne (1998),
    *Cognitive Psychology* 35(1), 34–70 (doi:10.1006/cogp.1997.0676), whose indexed record has
    no abstract; Kruger, Wirtz and Miller (2005), *JPSP* 88(5), 725–735
    (doi:10.1037/0022-3514.88.5.725), its PubMed abstract and the APA Monitor's report of it
    (April 2005).
- **Method.** I read the note against each source and rederived §3's bounds from the code by
  hand, for compiled items and for the stub and fallback items. Nothing was run on the session,
  because §3 is not implemented yet. Nothing was written to the repository except this file.

## Question

Does round 2 resolve round 1's findings? Is §3 derived, and do its bounds hold on every item the
session runs? Does §4 follow the construction (A1 to A4) and take an exit the procedure allows?
Do the cited sources say what they are cited for?

## Verdict

Not accepted. There are three blocking findings.

- **B1.** Rule 3 makes what is offered depend on the mode. That is against 2.5, which §4c uses to
  tie a lesson and a test to one undo option. One of the two uses of 2.5 is wrong. In effect the
  fix costs nothing, because rule 3 can be stated for every mode.
- **B2.** §4c sends U4 to the researchers without the step A4 requires first, reading the input
  rows' own words. Note 44 items 1 and 2 bear on U4 directly and are not quoted. The planned ask
  also rests on an input that is still open, against A2's exit.
- **B3.** §4b's lesson argument extends O'Hara and Payne (1999) from undoing an error in a puzzle
  with no refusals to undoing a right commit in a lesson that refuses errors. The note states a
  different extension and not this one. Its claim about O'Hara and Payne (1998) Exp. 3 cannot be
  checked from the record the note cites.

There are five editorial findings, E1 to E5.

**What holds.** §3's bounds hold on compiled items and on the stub and fallback items (see
"Checked"). Round 1's blocking findings are all answered (see "Earlier rounds' findings").

## Blocking findings

### B1. Rule 3 makes the offers depend on the mode, against 2.5, which §4 then applies strictly

**What the note says.**
- 2.5: "Lessons and tests offer the same moves ... 'never differ in which moves are offered'".
- §3c and rule 3: "In a test at kept = budget, no commit is offered".
- §4a: "Each must be the same in a lesson and a test (2.5)".
- §4c: "Because of 2.5, a lesson and a test take one option between them."

**The defect.** Rule 3 is a bound on which commits are offered, and it applies in one mode only.
The decision that adopts brainstorm 07 §5 (2026-11-24 "Interfaces never perform a step that is a
skill", Consequences) says lessons and tests "offer the same moves and compute the same things,
differing only in feedback after a move". `session.ts` states the same at its head ("What is
offered and what a move computes never depend on the mode (G2)"), and G2 (`gates.ts`,
`g2ModeBlind`) compares lesson and test offers.

The note uses 2.5 in two ways. It lets 2.5 pass a mode-specific offer bound in §3. It uses 2.5 in
§4 to rule out a mode-specific undo option, such as U3 in a lesson and U2 in a test. That second
use is what leaves U2 against U3 unseparated (§4c). Either 2.5 forbids both, and rule 3 breaks it,
or 2.5 allows both, and §4c's premise falls, so a per-mode option has to be evaluated.

The repo's own texts read it the second way today. Note 67 §4 (as amended) and the durations
decision of 2026-11-30 ask for "an undo bound per mode (`cap.undo`)", and `durations.py` refuses
an item unless `cap.undo` has a whole number each for lesson, guide and test. The note neither
answers this nor says that its reading supersedes it.

**The repair is free in effect.** Stated for every mode, rule 3 changes nothing in a lesson.
- On a compiled item, a lesson keeps only right commits. Each one narrows `alive` to the methods
  that contain it (`compile.ts` `apply`), so every kept commit is a step of every alive method.
  `budget` is the longest method's length (`compile.ts` `budget`). So at kept = budget, every
  alive method has that length and has all its steps done, and `enabled` offers nothing.
- On a stub or fallback item with budget 1 (3d), the one site is closed by 3b at kept = 1.
- `submit` already applies the cap in every mode (`kept > budget`).

**Against.** The decision of 2026-11-24 above; G2; CLAUDE.md rule 1. A4 also applies: "Where a
comparison turns on what a term is (an act ...), quote what each constraint row that uses the term
says it is, and derive from that text first". §4c's comparison turns on whether an undo is one of
the "moves offered", and the note does not quote the decision's text.

**For a pass.** State rule 3 for every mode, and show that this changes no lesson, as above.
Quote the decision's text where §4 rests on it, and derive from it whether an undo is one of the
moves it covers. Then either supersede note 67 §4's per-mode `cap.undo` (hand that on to the
durations builder) or evaluate the per-mode options.

### B2. U4's exit skips A4's reading of note 44, and the planned ask rests on an open input

**What the note says.** §4a, U4: "the time of an undo, with the act that re-makes what it
withdrew, is declared outside the time note 44's U and H cover. Note 44's last sentence of item 4
lets the model declare what it covers." §4b: "Whether note 44's guarantee survives such a
declaration is a question about the time model". §4c: the question "is well defined and
procedural, so it goes to the researchers through `procedure/ask.py`".

**The defect, first part.** A4 requires that "the derivation reads the words of the input rows,
not only their conclusions", and "Writing 'nothing says whether' needs that quotation and the
reason it does not decide." Note 44 is the input row for U and H, and its words bear on U4:
- **Item 1:** "Expand the published task protocol into its possible executions."
- **Item 2:** "Use one count per kind of commit ... Include other timed interface actions only
  through declared features." By its text, an undo, which is not a commit, can be left out by
  declaring no feature for it. The commit that re-makes the withdrawn step is a commit, and item
  2 counts it. U4 leaves that commit out too.
- **The finiteness paragraph** (after item 4, not in it): "Unrestricted pauses, retries within an
  item, or unbounded reading times cannot support a hard wall-clock guarantee. An item cap alone
  does not bound those times. One must declare what time the model covers, including any bounds
  on those actions." It names "retries within an item" among what breaks the hard guarantee, and
  an undo followed by the same commit is such a retry. Note 44's Q3 then uses H for the real-minute
  day budget.

On that text, U4 either cannot leave out the re-commit (item 2), or it can do so only by giving up
the hard day limit that H exists for (finiteness paragraph; Q3). The note quotes none of it. Note
68 §2 read the same paragraph as excluding unbounded refusals, not as letting them be declared
outside, and the note does not say why undo differs. The question might still go to the
researchers. But A4 has to derive from these words first and say why they do not decide, and the
result may be A4's second exit (U4 excluded, no ask).

**The defect, second part.** A2's exit: "No ask is built on an input that is still open, or on a
note still being written." A6: each cell of the outcome table "maps to the option that A4's
comparison then selects". Under the planned ask, the cell "U4 not admissible" maps to U2 or U3,
and that choice waits on the learner range §4c leaves open. Note 110 is also still in review. The
note gives no order: §4d lands §3 now, and the ask is simply "planned".

**Against.** `docs/research-asks.md` A2, A4 and A6; the decision 2026-11-30 "A question a
well-defined question can settle goes to the researchers" ("derive what can be derived (A4), send
the rest as asks"); CLAUDE.md rule 11.

**For a pass.** Run A4 on U4 against note 44 items 1 and 2, the finiteness paragraph and Q3,
quoted, and take the exit they give. If an ask remains, say in §4c and §4d that it is built only
after the U2 against U3 range is sourced and the note has passed review. The alternative is to
define the ask's decision so that every cell maps to an option already determined.

### B3. §4b's lesson evidence is extended past its setting without saying so

**What the note says.** §4b, in a lesson: O'Hara and Payne (1999) "put an implementation cost on
the undo operator alone (Exp. 1, slide-jump puzzle). That cost gave 'more planning and shorter
solution lengths'". O'Hara and Payne (1998) "found that practice under a high cost per move
improved later performance on the low-cost interface in the same domain (Exp. 3)". "Within that
range, cheap undo does not add learning. So in a lesson, U3 ≥ U2 on learning ... This extends the
range from a costly undo to no undo, and it is stated as such."

**What the sources say.**
- **1999.** The library record's abstract confirms Exp. 1 as cited. It is a slide-jump puzzle,
  with a cost on the undo operator alone, and the high-cost condition gave more planning and
  shorter solutions. In that puzzle a move is never refused, so undo is how a player recovers from
  a move that turned out badly. The abstract reports planning and solution length during the
  task. It reports no learning or transfer measure.
- **1998.** The record at the cited DOI has no abstract, so "improved later performance on the
  low-cost interface (Exp. 3)" cannot be checked there. The note quotes no text for it. Per its own
  wording, the manipulation is "a high cost per move", which is not a cost on undo.

**The defect.** In a lesson, a wrong commit is refused and never stands (2.4; 3b), so an undo can
withdraw only a right commit. That is the note's own premise in §4b. The 1999 undo was error
recovery in a task that refuses nothing. So applying it to a lesson extends it from "undo of a
move that went wrong" to "undo of a move that was right, in a task whose errors are already
refused with a reason". That is a larger extension than the one the note states (costly undo to
no undo), and the note does not state it. The step "cheap undo does not add learning" also
rests on the 1998 transfer result, which is a cost on every move and is not quoted. The 1999
paper, which is about undo, reports no learning.

This is the same class of defect both round-1 readers blocked on (review 1 B2, review 2 B1): a
source's range applied outside what was studied and not stated as an extension, as 68 §5 states
its guide extension. §4c then leaves U2 against U3 open, but §4b's "U3 is best in a lesson" is
one side of the comparison that §4c's commissioned research is to price. So it is an input, not a
side claim.

**Against.** Note 46 R3 (a learner quantity enters only "as a declared convention with a stated
source, or a minimax over a declared range"); CLAUDE.md rules 1 and 2.

**For a pass.** Quote the 1998 Exp. 3 finding with its page, or drop it. State the extension from
error recovery in an unrefused task to the withdrawal of a right commit in a refusing lesson as
an extension, as 68 §5 does. Otherwise, take the lesson side from 68 §5's declared range alone,
which counts tries after a refusal with its reason and says nothing about withdrawing a right
commit. Say which of these §4c's research is to price. Note too the use that review 2 B1 named
for undo in a lesson: switching methods after a right commit has narrowed `alive`. The note
answers it with "No text gives the withdrawal of a right commit a use" but does not mention it.

## Editorial findings

- **E1. "The commit is kept" is not brainstorm 07 §5's text.** §3b ("That is what 'the commit is
  kept' (brainstorm 07 §5) says") and "What would change it" quote it as 07 §5. 07 §5's table says
  "accepted, consequences follow" and "accepted". The phrase is note 67 §4's ("Every commit is
  kept") and the session's. 2.5 also cites the adoption as "adopted by note 25". The adopting text
  is the decision of 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences),
  and note 25 is the researchers' answer to note 23. Cite that decision, and quote 07 §5's own
  words.
- **E2. Review 2's E2 is not resolved.** 2.1 still cites "note 44 item 4" for "One must declare
  what time the model covers", and §4a cites it as "Note 44's last sentence of item 4". The
  sentence is in the unnumbered finiteness paragraph after item 4, and it is not that paragraph's
  last sentence. Cite it as note 68 §1 does ("note 44 items 3–4, its finiteness paragraph").
- **E3. 2.6 is listed as a settled text, but no decision adopts it.** "Stepping backward is free"
  is a line of brainstorm 07 §8 that the decision of 2026-11-24 "Every problem carries an
  annotated solution" does not carry into its Details. If 2.6 binds, then U2's bound of u undos a
  directed step, and U3, which reads "stepping backward" as viewing without withdrawing, both need
  an argument against it. Today `guide.ts` implements stepping back as undo (`back`). If 2.6 does
  not bind, §2 should say it is a brainstorm line and not a settled text.
- **E4. Round 1's rule still has live text outside the note, and the note still governs
  `cap.tries_per_site`.** The status line and the index row list `cap.tries_per_site`, and §5 says
  it "is not published until §4 is settled". But round 2 keeps nothing of round 1's rule, and no
  option in §4 defines tries per site, so the field has no meaning under round 2. Outside the note,
  three texts still state round 1's rule as theory 110's:
  - note 67 §4 ("theory 110: every commit, accepted or refused, is a try at its site, and undo
    gives none back");
  - `procedure/durations.py` (docstring and line 170);
  - the decision 2026-11-30 "Durations read the tries per site that theory 110 publishes", which
    says "If 110 changes in review, this entry and the code follow it".

  Drop the field from the governs line, or define it. Hand the three texts on to the durations
  builder, so that the repo does not hold two live versions of 110's rule (CLAUDE.md, repo
  conventions).
- **E5. Kruger et al. are cited with no DOI, and as "those studies".** §4b gives no identifier
  (doi:10.1037/0022-3514.88.5.725). It then says u = 1 keeps "the case those studies count",
  but one study is cited. The APA Monitor's report gives the finding the note uses: eraser marks
  on the multiple-choice midterms of 1,561 students, with changes 51% wrong to right, 25% right to
  wrong and 23% wrong to wrong. So "about twice as often" holds. But eraser marks record that an
  answer changed, not how many times, so "one change per site, the case those studies count" says
  more than the method shows. Say "a multiple-choice exam, changes read from eraser marks", and
  cite it.

## Checked (holds)

- **The loops (§1).** L2 is right: `compile.ts` `apply` writes a wrong response to `wrong` and
  leaves `done` and `alive` alone, so in a test the step stays enabled. (Round 1's review 2 B3 said
  a wrong commit "also writes `done`". That was a slip in that review, not in the note.) L3 is
  right: the cap is checked only in `submit`. L4 is right: the stub and fallback items have
  `budget: Infinity`, `site: m.kind` and moves that stay accepted. L1 and L5 match review 1 and
  durations review 2 D2.
- **3b on compiled items.** In a lesson, `enabled` drops a step once it is in `done`, so rule 2
  changes nothing there. In a test, rule 2 closes the site of a kept wrong commit, and with undo
  set aside a test's commits are at most min(s, budget). The steps that read a wrong product never
  become enabled. The note says so and puts it on the compiler's open gap (theory 69 §4; note 79
  §2.2's grading on actual inputs). The decision 2026-11-26 on marks from the log quotes note 79
  §2.2 for that case.
- **3b and 3d on the stub and fallback items.** Each item has one site (`m.kind`) and a script of
  one move (`stub.ts` `scriptFor`, `fallback.ts` `script`), so budget 1 is that script's length,
  and rule 2 closes the item's one site after its one standing commit in every mode. Their answer
  moves have no listed offers (`offers: () => []`) and are accepted by `accepts`. So "offers no
  commit" has to be built in the session's acceptance and in the widget, not only in `offers()`.
  The note's rule is stated on the session ("The session builds this from `item.site`"), which
  covers that.
- **3e's counts, with undo set aside.** Standing commits are at most s, by rule 2. Lesson refusals
  are at most 2s + 1 (`REFUSED_PER_SITE = 2`, the third refusal at a site ends the item). A test
  has at most min(s, budget) commits. A guided walk has at most s_g accepted moves (each one
  advances `guide.step`) and 2s_g + 1 refused, and rule 5 removes the `guide:<script.length>` site
  that review 1 E1 found.
- **3a.** A bound shown as a state with no act leaves nothing to repeat, makes no move for the
  player (rule 8), and depends only on counts, so a right commit and a wrong one look the same at
  the bound. The test's dependents waiting on a wrong product do show a difference. That is the
  compiler gap the note names, not the bound.
- **3c.** At kept = budget a further commit can only fail at submit (`kept > budget`), so not
  offering it removes no verdict, and the note now says that the marks it removes are marks of
  acts past the cap (review 1 E2).
- **U1 dominated by U2 (§4a).** On 68 §5's range, U2 never spends a site's tries on a withdrawn
  right commit, and U1 can end the item one sourced try short (review 1 B2's case). The comparison
  is the one round 1 asked for.
- **Leaving U2 against U3 on a learner quantity as Claude's research, not an ask.** This follows
  CLAUDE.md rule 9 and note 68 §4's handling, subject to B1 (whether the two modes must share an
  option) and B3 (what the lesson side rests on).
- **4d.** `durations.py` refuses every item while `cap.undo` is unpublished (line 176), which keeps
  2.1 (note 67 §4, "the stage refuses every item").
- **Note 103 R2 and R3.** The round re-derives the note whole (method (b)) in one commit, as
  R2 allows. There is no separate side-fix commit, because a whole re-derivation has none.

## Earlier rounds' findings

| Finding | Status |
|---|---|
| Review 1 B1 (bounds leak in tests and on hand-written items) | Resolved by 3b and 3d (see Checked). |
| Review 1 B2 (a withdrawn right commit counted as a try) | Resolved. Round 1's rule is dropped, the options are listed, and U1 is shown dominated. |
| Review 1 B3 (the test's values not derived) | Resolved. No value for tests is published, and the test side is left open in §4. |
| Review 1 E1 (the finished guide's extra site) | Resolved by rule 5. |
| Review 1 E2 (3c claimed for verdicts only) | Resolved in 3c. |
| Review 1 E3 (status line omits `cap.tries_per_site`) | Superseded. The field is now listed but given no meaning (E4). |
| Review 1 E4 ("the third try") | Moot. Rule 3 of round 1 is gone. |
| Review 2 B1 ("whatever happened to the earlier response" not in the studies) | Resolved. The claim is gone, and A1 to A4 are run (subject to B2 and B3 here). |
| Review 2 B2 (declined acts unbounded) | Resolved by 3a. |
| Review 2 B3 (an accepted fourth try never declined) | Resolved by 3b, which is built from `item.site`. |
| Review 2 E1 (what declining removes) | Resolved in 3c. |
| Review 2 E2 (note 44 item 4 against its finiteness paragraph) | Not resolved (E2). |
| Review 2 E3 (status line; name the reader of `refused_per_site`) | Partly resolved. See E4. The reader is not named. |
| Review 2, handed on (ItemRunner's undo button and widget) | Still open for the session and game owners. Rules 1 and 5 need the widget to show a bound without sending an act. The note could say so in 3a. |

## Handed on

- **Durations builder.** Once the note settles B1 and E4, update note 67 §4, `procedure/durations.py`
  and the decision "Durations read the tries per site that theory 110 publishes", which still state
  round 1's rule. Also settle whether `cap.undo` stays per mode.
