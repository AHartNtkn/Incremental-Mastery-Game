# Theory review 22 of note 110: bounding every act at a commit site, undo and the test's cap (round 11, reader B)

- **Reviewer:** thread "Review note 110 round 11 (reviewer B)", reader B of round 11 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 22: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 21). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `8fa3f2f3` (round
  11: defect commit `59ac1301`, note 103 R2 method (b); side commit `8fa3f2f3`, the pointer in note
  68 §4 item 1), its index row, the drafts
  [`undo-lessons-tests.json`](../../ask-drafts/undo-lessons-tests.json) and
  [`undo-guide.json`](../../ask-drafts/undo-guide.json), and
  [m3](../../theory/110-measurements/m3-sort-channel.ts) with its output.
- **Checked against:**
  - every finding of reviews [19](110-undo-and-test-tries-review-19.md) (reader A, `d1d15ac1`) and
    [20](110-undo-and-test-tries-review-20.md) (reader B, `2f4e101d`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 25 C4 (c); note 42 Q2 steps 1–3 and Q3; note 44 (items
    1–2 and the finiteness paragraph); note 46 R3 and §5; note 68 §1, §4 and §5; note 75 §2; note 15
    §7.9 item 4; theory 69 §1 and §4; note 105 as adopted (§3 item 2, R5, R7, R8 brief 5);
    `docs/research-asks.md` A1–A4 and its exits; `procedure/ask.py`;
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)", 2026-11-24
    "Interfaces never perform a step that is a skill" (Consequences), 2026-11-24 "Skill tests use
    declarative dragging by default", 2026-11-26 "A lesson item allows three tries at each commit
    site", 2026-11-26 "The session log marks each act on its actual inputs after a wrong commit in a
    test", and 2026-11-30 "Durations price each mode as the engine runs it, and refuse unbounded items";
  - CLAUDE.md "How to settle an open question" (step 2) and Repo conventions ("Never leave two live
    versions");
  - the code: `interfaces/src/engine/session.ts` (`kept`, `undo`, `submit`), `procedure/durations.py`
    (`cap.undo`, `cap.kept_at_commit`), `interfaces/src/engine/compile.ts` (`budget`, `grade`).
- **Method.** Reading, plus two runs.
  1. **ask.py replay.** In a detached worktree of `8fa3f2f3`, each draft's stored A1–A4 artefacts
     were stored again under a fresh slug with `ask.py new` and `ask.py set` in order. Every step
     was accepted, the rebuilt steps equal the stored ones, and the exits are the stored ones:
     `undo-lessons-tests` at A4's first exit ("the objective does not rank this decision"),
     `undo-guide` at A4 "the derivation decides". `ask.py next` on the committed drafts reports the
     same. The worktree and its fresh drafts were removed, not committed.
  2. **m3 rerun.** `m3-sort-channel.ts`, run from the root as its header says, reproduces
     `m3-output.txt` byte for byte (183 pairs on 31 items; whole numbers as parsed close 0; parts
     133 on 29).

## Question

Does round 11 resolve every finding of reviews 19 and 20? Is "accepted commits, kept or later
undone" derived from the texts? Is the regret tie correct at the gain level, with bias read only at
equal gain? Is editing adopted note 68 §4 item 1 with a pointer lawful, and if not, what route does
"How to settle" require? Read fresh, does the note follow its governing texts?

## Verdict

**Fail.** One blocking finding:

- **B1.** Rule 3 (and 3c) fixes "what the budget counts" at "accepted commits, kept or later
  undone" in every mode. In lessons and tests that is a component of the undo decision that 4d leaves
  open, and 3c's "So" picks it over "accepted commits and undos", which the same clause allows and
  which 4d calls tied. With undo unchanged until 4e's input exists, landing rule 3 runs U5, not U0.
  So 4d, 4e and §5 say "U0 runs" while the rule lands a member of the tied class, chosen without a
  derivation.

Four editorial findings, E1 to E4. By note 107 R1 they would fail the round on their own.

**Answers to the four questions.**
1. **ask.py.** Both drafts reproduce, and the exits are the tool's (method 1).
2. **"Accepted commits" is derived against the kept count, not against the primed count.** In a
   test, the deadline excludes a budget an undo gives back: note 15 §7.9 item 4's H_b "by the
   deadline", the 2026-11-24 decision's "moves undone" among the moves, note 25 C4 (c)'s nonnegative
   costs and 68 §1 item 3's "undo does not reopen it". In a lesson, counting refused commits would
   leave the script unfinishable after one refusal on the 172 items whose script is as long as the
   budget, so the second and third tries the three-tries decision allows could not complete the
   item. That is derived. The step from "an undo does not give the cap back" to "accepted commits"
   rather than "accepted commits and undos" is not; both meet the clause. See B1.
3. **The regret tie at gain is correct, with bias only at equal gain.** At L+ U3 loses the node and
   at L− each accepted-cap option does, so each option's largest gain regret is one node. Note 75
   §2's order reads h only at equal g, so the bias terms at L± are not defined, and the second level
   is not reached. Adopted note 68 §4 item 1 reads regret the same way ("the time cost that separates
   them is never reached"). At the equal-gain laws (nothing encoded, everything encoded) U3 is
   cheaper, but a zero gain regret is below a one-node one, so no option's largest regret moves. The
   test leg does not move it either: in the class a scored item cannot encode, and with s ≤ 0.10 and
   a fresh channel draw per item, a node encoded is eventually held under every option, so the
   test leg changes no option's gain at any law. The tie rests on regret being the criterion; under
   Wald's maximin with 75 §2's order, 4d's own argument would separate U3. "What would change it"
   says so. Note 105 §3 item 2 (adopted) makes the criterion a convention taken only from a source;
   the three-tries decision ("separates the options under minimax regret in bias") is the source the
   note names, on the same class and objective, and I accept it as that source.
4. **The 68 pointer is lawful.** "How to settle" step 2: "settle it from the results themselves …
   and record it where the conflict lives …, editing the earlier text to point at the resolution."
   4d settles the conflict from the order of note 75 §2, and 68 §4 item 1 now points at it. The
   pointer is neutral ("reads the maximin half of this sentence against note 75 §2") and says that
   110 is in review, so it does not strike adopted text on a note not yet adopted. That is the same
   pattern as the theory 69 §4 item 1 pointer reviews 17–20 found lawful. It is the side commit's
   single item (note 103 R3). What it does not yet do is make sure the half is struck when 110 is
   adopted (E3).

**What holds.**
- The test's cap form (3c, F1 in every mode, F2 and (iv) excluded by note 15 §7.9 item 4) is
  unchanged and still follows its sources.
- The lesson's exclusion of refused commits from the budget, and 2.5's carrying of the count to both
  modes (a test refuses nothing, and a refusal is feedback after a move).
- U1, U2 and U8 fail the deadline in a test for every u and n, and by 2.5 in a lesson.
- The guide's U3: in the class no law makes encoding depend on a walk's own record in any of the
  three walks, now including the corrective walk, so every finite option has the same gain at every
  law and U3's attempts are least.
- Round 10's paired bias terms across L+ and L− are withdrawn, and the draft takes A4's first exit.
- 68 §4's maximin half does not hold under 75 §2: at the common worst law every option's gain is
  equal and the order reads attempt time. 68's "its bias is the most negative attainable" is the
  centring on one gain that 75 §2 rejects ("The −∞ of A4 comes from centring both policies on g\*").
- m3: whole numbers in the form the fields parse them into close no pair, so 31 is an upper bound and
  no lower bound is claimed.
- Round 10's label is recorded against R2's alternation, and round 11 is (b).

## Measured

| Check | Result |
|---|---|
| `ask.py` replay of `undo-lessons-tests` (fresh slug) | A1–A4 accepted; steps equal to the stored draft; A4 first exit ("the objective does not rank") |
| `ask.py` replay of `undo-guide` (fresh slug) | A1–A4 accepted; steps equal to the stored draft; A4 exit "the derivation decides" |
| m3 rerun | identical to `m3-output.txt` |

## Blocking findings

### B1. Rule 3 lands part of the undecided undo decision, and with it U5, while the note says U0 runs

**Where.**
- 3c: "The undo clause ('undo does not reopen it') is met only by an undo that does not give the cap
  back. So the budget counts **accepted commits, kept or later undone** …"
- §5 rule 3: "The budget counts accepted commits, kept or later undone … In every mode, when that
  count reaches the budget no commit is offered."
- 4d: "Whether the undos themselves also count (the primed options) changes nothing below", and
  "**So the objective does not rank U3 against the accepted-cap options** … U0 runs meanwhile".
- 4e: "Until then U0 runs, and `durations.py` refuses every item" and "`session.ts`'s 'the cap
  counts these; undo is free' changes when the rules land, and `durations.py` then counts accepted
  commits."
- §5 rule 7 and the paragraph after §5: "In lessons and tests undo is not settled"; "`cap.undo` for
  lessons and tests is not published until 4e's input exists."
- The draft's A1: "what the budget counts" is a component of the lessons-and-tests decision, with
  three values, and the status quo U0 sets it to "kept commits".

**The defect.**
- **The count is a component of the open decision.** The draft makes "what the budget counts" one of
  the decision's components (note 105 R5 (a): an option is one setting of every component). U0 sets
  it to kept commits, U5–U9 to accepted commits, U5′–U9′ to accepted commits and undos. 4d derives
  that the kept value fails the deadline and that every option left (U3, the accepted-cap options
  and their primed forms) ties. Rule 3 then fixes the component, in every mode, before the decision
  is taken.
- **3c's "So" picks one of two values the clause allows.** "Undo does not reopen it" is met by
  counting accepted commits and by counting accepted commits and undos. Nothing in 3c or 4d excludes
  the second; 4d says the choice "changes nothing below", which is a tie, not a derivation. Under
  U3 the two are the same set of runs, so for the guide the choice is idle. In lessons and tests,
  where undo stays offered, it is the choice between U5 and U5′.
- **What runs once the rules land is not U0.** The session today offers unbounded undo in lessons
  and tests, and rule 7 leaves it so until 4e's input exists. Rule 3 changes what the cap counts in
  every mode. Together they are U5 (unbounded undo, accepted cap): finite, at most `budget` undos a
  run, and a member of the class 4d finds tied. 4e itself says that when the rules land
  `durations.py` "then counts accepted commits". So the note lands U5 by its rule while 4d, 4e, the
  status line and "What would change it" say the status quo runs and the objective does not rank
  the options. A choice the note says the objective does not make is made, and not stated.
- **What rests on it.** Rule 3's meaning in lessons and tests, `cap.kept_at_commit` ("meaning that
  bound"), 4e's "Until then U0 runs", the first exit's statement that no option is landed, and what
  `durations.py` prices once 110 is adopted (it would still refuse every item, since `cap.undo` for
  lessons and tests stays unpublished, while the session runs a bounded U5).

**Against.** Note 105 R5 (a) and §3 item 2 (choosing among undominated options is a convention taken
only from a source); `docs/research-asks.md` A4's first exit (no option is landed; the status quo
holds); CLAUDE.md rule 1; the note's 3c, 4d, 4e, §5 rules 3 and 7; the draft's A1 and A4.

**For a pass.** Do one of these, and make 3c, 4d, 4e, rule 3, the status line, the index row and
"What would change it" agree:
- Scope rule 3's count to where undo is settled: with no undo the budget counts kept commits, which
  are the accepted commits; in lessons and tests the count lands with the undo decision, and U0 runs
  there meanwhile, as 4e says.
- Or derive that landing the count now is lawful: U0 fails a sourced constraint (the deadline) that
  every remaining option meets, so a member of the tied class may replace it. Then name the member
  that runs (U5 with the session's undo, or U3 by also removing undo), say which value of the count
  it takes and from what source (accepted, or accepted and undos), and record that the first exit's
  "no option landed" does not hold. Note 109, in review, is where this situation is being researched;
  until it is adopted the note cannot rest on it, so the choice needs its own source or must be
  stated as not derived.

## Editorial findings

- **E1. Two sentences in 4a still state round 10's result.**
  - 4a, first paragraph: "a form with an undo option (4c; 4d excludes all but U3)". 4d no longer
    excludes all but U3; it excludes U0, U1, U2 and U8 and ties U3 with the accepted-cap options.
  - 4a, *If that reading fails*: "So the channel acts under U1 and U2, and under U3 as far as 69
    leaves re-entry open." U1 and U2 are excluded; the options with undo still live are the
    accepted-cap ones (U5–U7, U9 and primed). Name them, since the sentence is about which live
    options the channel reaches.
- **E2. The guide's A1 omits the per-item undo bound, the form its landing place takes.** Review 19
  E1 and review 20 E1 found this in the lessons-and-tests draft, and round 11 added U8 and U9 there.
  `undo-guide.json` still lists U0–U4 only, with no "at most n undos in the item". `cap.undo.guide`
  is a whole number per item (`durations.py`; the 2026-11-30 durations decision), and R5 (b) has A1
  list "the values the landing place can take". The result does not change: any n ≥ 1 allows an
  undo, so its regret is positive as U2's is. Add the value, or state the guide's argument over every
  option that allows at least one undo.
- **E3. Adoption does not yet carry the strike of 68 §4's maximin half.** The pointer is lawful while
  110 is in review (answer 4). When 110 is adopted, 68 §4 item 1's "Maximin and minimax regret then
  tie every finite N" will be two live versions beside 4d unless its maximin half is struck or
  bannered then (Repo conventions: "Never leave two live versions"). The Governs line names the two
  undo decisions so that "the adopting commit points them at the rule", but not 68 §4 item 1. Add it,
  with what the adopting commit does there.
- **E4. "Less than one node" mixes units in the test leg.** 4d: "The test leg moves time and
  observation by less than one node." What the argument shows is that the test leg changes no
  option's gain at any law (an encoded node is eventually held under every option, since slips do
  not recur on every attempt), so it cannot touch a gain regret; time and observation are bias-level
  terms, not measured in nodes. Say that, in 4d and in the draft's A4.

## Handed on

- **Durations builder:** `procedure/durations.py` lines 47–49 still say a test is "priced at budget +
  1 while theory 110 §4a leaves open whether the first commit past budget is kept and ends the item".
  Since round 8, 3c settles that (F1: no commit past the budget), and §4a no longer holds the
  question. The docstring's pointer is stale; the price changes when 110 is adopted, with whatever B1's
  fix lands for the count.
- **Session owner:** `session.ts`'s "Kept moves (the cap counts these; undo is free)" is unchanged
  until 110 is adopted; under B1 it should change only as the adopted rule says.

## Earlier rounds' findings

| Finding | Status at `8fa3f2f3` |
|---|---|
| Review 19 B1 ("commits made" with refused commits) | Resolved: accepted commits, kept or later undone; a lesson's refused commits are excluded by the three-tries decision, and the setting is one for both modes. The choice of the unprimed value over the primed one, and landing it now, is B1 here. |
| Review 19 E1 (per-item undo family) | Resolved in `undo-lessons-tests` (U8, U9, primed, with `family_arguments`); "none" with any count is U3. Open in `undo-guide` (E2 here). |
| Review 19 E2 (m3's lower bound an artefact) | Resolved: probed as parsed, 0 close; "at most 31 items" everywhere I read (status line, L8, 4a, "What would change it", index row). |
| Review 19 E3 (decisions presupposing undo) | Resolved: 4d names both, and the Governs line lists them. |
| Review 19 E4 (the corrective walk) | Resolved: 4d's guide leg and `undo-guide` A4 cover it, and say `Card.tsx` does not run it. |
| Review 19, handed on (durations; `session.ts`) | Open: see Handed on. |
| Review 20 B1 (68 §4; bias at unequal gain) | Resolved: 68 §4 item 1 is an A2 row; regret is named with its source; the paired bias terms are withdrawn; the draft ties at the first exit; 68 §4's maximin half is recorded against 75 §2 with a pointer in 68 (E3 on adoption). |
| Review 20 B2 (the test leg on 12 items) | Resolved: the 12 items are stated, and the test leg is shown not to set any option's largest regret (E4 on its wording). |
| Review 20 B3 (round 10's method label) | Resolved: round 10 is recorded as labelled (a) against R2's alternation, for M14 to leave out or count as labelled; round 11 is (b). |
| Review 20 E1 (per-run undo value) | Resolved in `undo-lessons-tests` (U8, U9); see E2 for the guide. |
| Review 20 E2 (the durations paragraph) | Resolved: read as the engine's status quo, not the deadline. |
| Review 20 E3 ("moves undone"; note 25 C4 (c)) | Resolved: both cited in 4d and the draft. |
| Review 20 E4 (two meanings of undo; the 2026-11-26 decision) | Resolved: cancelling a drag is not undo (4c, rule 7, the draft's A1), the `undo with previews` row is gone, and the Governs line names the decision. |
| Review 20 E5 (idle undo clauses) | Resolved: rule 7 says the terms read zero where `cap.undo` is 0. |
| Review 20, handed on (durations; session) | Open: see Handed on. |
