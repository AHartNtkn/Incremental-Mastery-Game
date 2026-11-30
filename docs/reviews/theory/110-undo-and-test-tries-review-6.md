# Theory review 6 of note 110: bounding every act at a commit site, undo and the test's cap (round 3, reader B)

- **Reviewer:** thread "Review note 110 round 3 (reviewer B)", reader B of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 6: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `433f2a3c`
  (round 3: defect fixes by patching in `e05591ac`, method (a) of note 103 R2; side and citation
  fixes in `433f2a3c`, note 103 R3) and its index row.
- **Checked against:**
  - [note 68](../../theory/68-lesson-refusal-bound-resolution.md) §§1–5 and the decisions
    2026-11-26 "A lesson item allows three tries at each commit site" and 2026-11-30 "Every lesson
    and guide is bounded at each commit site, over all methods";
  - note 44 items 1–4, its finiteness paragraph and Q3; note 46 R3; note 67 §4 (as amended); note
    103 R2 and R3;
  - the decision 2026-11-24 "Interfaces never perform a step that is a skill" (its Consequences);
    brainstorm 07 §5 and §8; G2 (`interfaces/src/engine/gates.ts`, `g2ModeBlind`);
  - the durations tool: `procedure/durations.py`, `docs/reviews/tools/durations-review-2.md`, and
    the decisions 2026-11-30 "Durations price each mode as the engine runs it, and refuse unbounded
    items (durations review 2)" and "Durations read the tries per site that theory 110 publishes";
  - the session as it runs at `433f2a3c`: `interfaces/src/engine/session.ts`, `guide.ts`,
    `compile.ts` (`enabled`, `apply`, `grade`, `budget`), `game/src/ui/ItemRunner.tsx`,
    `game/src/content/stub.ts`, `fallback.ts`, and `game/src/core/blame.ts` (what the memory model
    reads from a run's log);
  - CLAUDE.md rules 1, 2, 9 and 11, "How to settle an open question" and "Never leave two live
    versions"; `docs/decisions.md`; `docs/research-asks.md` A2, A4 (its three exits) and A6;
    `procedure/ask.py` (no draft for this note in `docs/ask-drafts/`, and none is planned);
  - the two cited studies at their indexed records (below);
  - every finding of reviews 1–4 of note 110.
- **Method.** [`110-undo-and-test-tries-review-6-check.ts`](110-undo-and-test-tries-review-6-check.ts)
  (same directory; run as its header says; writes nothing). It applies round 3's §3 (3a, 3c in
  every mode, 3d's budget 1, rule 5, 3f's lesson Done; no 3b) as a filter on what the running
  session offers, with Done as an act, and searches every reachable run state, with a cycle check,
  on a compiled two-method item (the 27 + 45 fixture of `compile.test.ts`), on a stub number item, a
  stub rectangle item and a fallback item, in lesson, test and guide mode. It counts the lesson
  states at which 3c removes an offered commit, reads `blame.ts`'s per-unit outcomes from a failed
  test with and without a commit past the cap, and adds U2 (u = 1 per site) to the search.

## Question

Does round 3 resolve the findings of reviews 1–4? Is §3 derived from the governing texts, and do
its bounds hold on every item the session runs, in every mode? Is §4's per-mode framing derived,
and does each exit follow `docs/research-asks.md`? Do the citations say what the note claims?

## Verdict

Not accepted. Two blocking findings:

- **B1.** 3c's form is not derived. 3a's claim that "no act at the bound" is the only finite form
  overlooks the form note 68 §1 item 2 uses: the act at the bound ends the item. 3c's account of
  what it removes is wrong for the no-undo case. A commit past the cap is a logged, marked act, and
  `blame.ts` reads it as an observation of its unit on a failed test (measured below). So 3c trades
  one commit's time against unit observations, and that trade is not evaluated.
- **B2.** 2.5 derives that the 2026-11-24 decision "does not bind undo or submit" from the phrase
  "offer the same moves" alone. The same sentence says lessons and tests differ "only in feedback
  after a move", and per-mode undo is a difference of another kind. The note does not read that
  clause. §4's per-mode framing rests on it.

What holds: every bound §3e states holds on every run of every item probed, in every mode, and the
search finds no cycle (table below). 3c changes no lesson of the compiled item (0 of 1,532 lesson
states). §4b's U2 cost for a test is attained exactly. U4's exclusion reads note 44 correctly.

| Item | Mode | Max reached | §3e bound |
|---|---|---|---|
| compiled q1 (s = 6, budget 4) | lesson | kept 4, refused 11, submissions 15 (14 commits) | budget 4; 2s + 1 = 13; acts + 1 |
| compiled q1 | test | 4 commits, 1 submission | budget 4 |
| compiled q1 (s_g = 4) | guide | kept 4, refused 9 | s_g = 4; 2s_g + 1 = 9 |
| stub number, stub rectangle, fallback (budget 1 by 3d) | lesson | kept 1, refused 3, submissions 4 | 1; 3; acts + 1 |
| the same | test | 1 commit, 1 submission | 1 |
| the same | guide | kept 1, refused 3 | 1; 3 |
| the same, at their declared budget `Infinity`, without 3c | test | a run past 30 acts | (L4 today: unbounded) |
| compiled q1, U2 with u = 1 | test | 10 commits, 6 undos | §4b: budget + s = 10, s = 6 |
| compiled q1, U2 with u = 1 | lesson | kept 4, refused 13, 6 undos, no cycle | (not claimed) |

## Blocking findings

### B1. 3c's form is a choice with an unevaluated trade, and its account of what it removes is wrong

**Where.** §3a: "A state with no act has nothing to repeat. So this is the only form under which 2.1
holds for the acts at the bound. It needs no choice." §3c, "What it removes": "Every verdict the
player could reach stays reachable without the act. A commit past the cap could only be followed
by a failing submit, or by an undo that returns kept to the cap. The act's mark would stay in the
log (2.7). Under an option with no undo, no such mark exists. Under one with undo, the same commit
can be made after an undo frees a slot, so no act becomes unmarkable".

**The defect.**
- **3a compares two forms, and a third exists.** 3a sets "no act at the bound" against "offer the
  act, then decline it". Note 68 §1 item 2 bounds refusals by a third form: "the only bounded
  continuation after N refusals is to end the item". The act at the bound is accepted, logged and
  marked, and the item ends. The session does exactly this for refusals today (`session.ts`, the
  `overSite` branch). For the test's cap the same form would be: the first commit past `budget` is
  logged and ends the test, failed, since `submit` already fails `kept > budget`. That run is
  finite, makes no move for the player (2.2), and depends only on counts. So "the only form" is
  false, and 3c's form is a choice between finite forms. Note 68 §1 item 3 asks only that the cap be
  "enforced at commit time", which either form does.
- **The forms differ in what the memory model observes.** "Under an option with no undo, no such
  mark exists" is false. Without 3c and with no undo, the commit past the cap is made, logged with
  its mark, and followed by a failing submit. `game/src/core/blame.ts` (`outcomeOf`) reads a failed
  gate as "failure on each unit that committed a wrong move, success on units whose commits were
  all right ... units with no commit are unobserved".
- **Measured** (check item 3). Take the compiled item in a test, the four-step columns method
  (length = budget 4), with one slip at `add.ones` corrected at once. Then kept = 4 with
  `write.two` still to do, and `write.two` is offered today.
  - Under 3c, `write.two` is not offered and the test fails. Its units are
    `{"add.ones":false,"add.decide_carry":true,"add.tens_carry":true}`, so `write.two` is
    unobserved.
  - Today, `write.two` is committed right (kept 5) and the test fails on the cap. Its units are the
    same plus `"write.two":true`.

  So 3c removes an observation of a unit that the game's memory model reads on every failed test
  where a slip used the last slot. That is a different kind of loss from a verdict, and "every
  verdict stays reachable" does not cover it.
- **With undo, the claim also fails.** Undo withdraws only the last kept commit (`session.ts`
  `undo` pops `history`). Under U2, if the last kept commit's site has used its u undos, no slot
  can be freed. Then an act that 3c forbids at the cap cannot be made later either, so it does
  become unmarkable. Review 4 E2 asked what the lost marks are under each undo option, and the
  answer given is wrong for U3 and for U2.
- **What the choice turns on.** Ending the test at the first commit past the cap adds at most one
  commit to H (note 44) and keeps one more unit observation per failed run. 3c saves that commit
  and loses the observation. Which is better depends on what an observation on a failed test is
  worth against one commit's time. No text the note cites settles that, so 3c is a decision with
  options (A1), not a consequence of 2.1.

**Against.** CLAUDE.md rules 1 and 2; note 68 §1 item 2; `docs/research-asks.md` A4 ("the
derivation separates the options" is the exit that decides, and it needs the options listed);
`blame.ts` as the game runs it.

**For a pass.** List the end-the-item form beside 3c's form for the test's cap, and evaluate both
under 2.1, note 44's H and what `blame.ts` observes. If the evaluation does not separate them,
take the exit A4 gives and keep the cap's form open with undo. Correct "What it removes" for each
undo option. 3c's lesson and guide claims are unaffected: there it removes nothing (measured, 0 of
1,532 lesson states).

### B2. 2.5 reads half of the decision's sentence, and §4's per-mode framing rests on the unread half

**Where.** §2.5 quotes the decision 2026-11-24 "Interfaces never perform a step that is a skill"
(Consequences): "lessons and tests offer the same moves and compute the same things, differing only
in feedback after a move". It then derives: "A move is what a skill module offers ... Submit and
undo are not offered moves ... So the decision binds which commits are offered at a state, in every
mode, and it does not bind undo or submit. Undo may differ by mode, as submission does." §4a: "Undo
is not an offered move (2.5), so each mode takes its own option." §4c: "U0 and U4 are excluded in
every mode. U1 is excluded in a lesson and a guide", with the lesson and the test left open
separately.

**The defect.**
- The derivation answers "offer the same moves". It does not answer "differing only in feedback
  after a move". In that sentence the participle modifies "lessons and tests". It restricts every
  difference between the modes, not only the moves offered.
- A per-mode undo option (say U3 in a lesson and U2 in a test) makes the modes differ in whether a
  kept commit can be withdrawn. That is not feedback after a move. On the clause's face, it is
  excluded.
- The note's one counter-text is brainstorm 07 §5's Submission row ("names the unmet requirement;
  retry | pass or fail; one submission"). It can be read two ways:
  - as showing that the decision's "only in feedback" does not reach glue acts, which supports
    the note;
  - as feedback after the submit act (the lesson names the requirement, and its retry is the
    feedback's consequence, as a refused commit's retry is), which leaves undo outside the
    exception.

  The note gives neither reading and says nothing about why its own reading is the right one.
- `docs/research-asks.md` A4: "Where a comparison turns on what a term is (an act ...), quote what
  each constraint row that uses the term says it is, and derive from that text first. ... Writing
  'nothing says whether' needs that quotation and the reason it does not decide." Here the row is
  quoted, but the derivation uses only part of it. CLAUDE.md "How to settle an open question" step
  2 applies if the decision and 07 §5 conflict: "settle it from the results themselves ... and
  record it where the conflict lives".
- **It decides the framing of §4.** If the clause binds undo, the modes take one option between
  them, and §4c becomes one comparison over both modes, as round 2 had it. That changes what
  research §4c sets: one declared range for both modes, or one per mode. It also changes what
  `cap.undo` means (note 67 §4 and `durations.py` read it per mode). 3c and 3f are not affected: 3c
  is a rule on offered commits and holds in every mode, and 3f's lesson-only Done follows 07 §5's
  Submission row directly.

**Against.** The decision 2026-11-24 (Consequences); `docs/research-asks.md` A4; CLAUDE.md rules 1
and 2 and "How to settle an open question" step 2.

**For a pass.** Read the "differing only in feedback after a move" clause in 2.5. Either derive
from the decision and 07 §5 that it does not reach undo, with the reason, or record the conflict
between the two texts and settle it from the results, as step 2 asks. If neither settles it, list
"undo per mode" and "one undo option for both modes" as an open input to §4 (A2's exit). Do not
assume either reading.

## Editorial

- **E1. 3f does not say whether a refused commit is "an act".** "Done is offered only when an act (a
  commit or an undo) has been made". A refused commit leaves the state as it was (only `refusedAt`
  changes), so by 3f's own reason (`grade` is a function of the state) a Done after it repeats the
  last verdict. If a refused commit counts, the measured maximum on the compiled lesson is 15
  submissions (14 commits, most of them refused). If it does not, the maximum is the accepted
  commits plus undos plus one. Both are finite, but the rule should say which.
- **E2. 3f and 3e count submissions only because ItemRunner ends a passing lesson and a guide.**
  `Session.submit` ends only a test (`if (this.mode === "test") this.submitted = v`). A lesson's
  passing submission and a guide's submission end the item only through `ItemRunner.tsx`'s
  `onDone`. At the session, which the note governs, 3f leaves Done offered after a pass. The guide's
  Done is in neither §1 nor §3. Say where each submission ends the item, and add the guide's Done to
  §1's inventory with its bound (ItemRunner enables it only once the walk is done).
- **E3. §4c's lesson tie is argued from too little.** "Over an undeclared class, some law values the
  switch and some does not, so minimax ties U2 and U3." That alone gives no tie: if one option's
  worst regret is bounded and the other's is not, minimax regret picks the first. The tie needs
  68 §4's argument. Every finite u meets a law that encodes only after more than u switches, and
  U3 meets a law that needs one, so the worst case is infinite for every option (A4's first exit).
  State it that way.
- **E4. O'Hara and Payne are not used, but are still cited with a claim.** §4b keeps the full
  reference and says "It measured no learning". Reviews 3 and 4 checked an abstract. That supports
  "its abstract reports no learning measure", not a claim about the whole paper. The indexed
  records I could reach (Crossref, Semantic Scholar, OpenAlex) confirm the bibliographic details
  and carry no abstract. Since the source decides nothing, drop the paragraph, or reduce it to one
  sentence saying why it does not apply.
- **E5. Kruger et al. are still read for more than the method shows.** The DOI and "that study"
  are fixed. But "U2 with u = 1 keeps one change per site, the case that study counts" is review 3
  E5's point, unanswered. Changes read from eraser marks record that an answer changed, not how
  many times. The OpenAlex abstract confirms only "Most answer changes are from incorrect to
  correct". The "about twice as often" ratio rests on review 3's reading of the APA Monitor report
  (51% against 25%), which I did not re-check. Also, "a slip on a method's longest route" should
  say what it means: a correction needs a freed slot when the slips on a route exceed `budget` less
  that route's length.
- **E6. Order and labels.** 3f comes before 3e. 3e's heading says "What 3a to 3d bound", but it
  lists 3f's submissions, and its last paragraph says "3a to 3f". The status line says U1 is
  excluded "in a lesson", and §4c says "in a lesson and a guide".
- **E7. Round 1's rule is still live outside the note, and still attributed to 110.** This is
  review 3 E4 and review 4 E5, not resolved:
  - note 67 §4 ("theory 110: every commit, accepted or refused, is a try at its site, and undo
    gives none back");
  - `procedure/durations.py`, docstring lines 51–52 and line 170;
  - the decision 2026-11-30 "Durations read the tries per site that theory 110 publishes".

  Under round 3, that rule is U1, which is one candidate for tests only. The governs line still
  lists `cap.tries_per_site`, which means something only if U1 is chosen for tests. Name these
  texts in §5 as following 110's outcome, or hand them on.

## Residual (not findings)

- **L4's test leg, today.** On a stub item in a test, any commit after a kept wrong one throws
  (`session.ts`: "a wrong commit is kept, and the item cannot grade ... on its actual inputs"),
  because stub items declare no `gradeAct`. So today's test loop on hand-written items is through
  right commits only. Under 3d's budget 1 and 3c, no second commit is offered, so the throw cannot
  be reached.
- **U4.** The quotes of note 44 item 1, item 2, the finiteness paragraph and Q3 ("the hard
  certificate is $\sum_i n_i H_i\le B$. Each summand bounds its corresponding execution") are
  exact. Reading 2.1 as a property of runs is the reading 68 §2 and §1 item 1 use. The exclusion
  follows, and no ask is needed.
- **Note 103.** Round 2 used method (b) and round 3 uses (a), so R2's alternation holds. The defect
  and side fixes are separate commits (R3), and the side commit holds only citations, a strike and
  a renumbered citation.

## Earlier rounds' findings

| Finding | Status at `433f2a3c` |
|---|---|
| Review 1 (A) B1–B3, E1, E3, E4; review 2 (B) B1–B3, E1, E3 | Resolved, as reviews 3 and 4 found. Nothing in round 3 reopens them. Review 2 B3's hand-written loop is now closed by 3c with 3d's budget 1, not by 3b (measured: every stub and fallback run ends by 1 kept commit and 3 refusals). |
| Review 1 (A) E2; review 2 (B) E1 (what declining removes) | Not resolved. The account is now wrong rather than partial (B1). |
| Review 2 (B) E2 (note 44 cited as item 4) | Resolved in `433f2a3c`. |
| Review 3 (A) B1 (rule 3 mode-specific against 2.5) | Resolved. 3c holds in every mode, and 0 of 1,532 compiled lesson states lose a commit. Its half on whether undo is a move covered by the decision: see B2. |
| Review 3 (A) B2 (U4 without A4's reading of note 44) | Resolved. Note 44 is quoted and U4 is excluded, so no ask is built. |
| Review 3 (A) B3 (O'Hara and Payne extended) | Resolved. The 1998 claim is dropped and the 1999 study is not used. Its leftover claim is E4. |
| Review 3 (A) E1 ("the commit is kept"; "adopted by note 25") | Moot (3b dropped). Resolved: 2.5 cites the decision. |
| Review 3 (A) E2 (note 44 item 4) | Resolved. |
| Review 3 (A) E3 (2.6 not adopted) | Resolved (struck; §4c says a later decision could rule out U3 in the guide). |
| Review 3 (A) E4 (`cap.tries_per_site`; stale texts) | Not resolved (E7). |
| Review 3 (A) E5 (Kruger: DOI, "those studies", eraser marks) | In part. The DOI and "that study" are fixed, and the eraser-mark count is not (E5). |
| Review 4 (B) B1 (2.5's quote; per-mode §4) | In part. The quote is now the decision's, and §4 runs per mode. The derivation reads only half the sentence (B2). |
| Review 4 (B) B2 (3b) | Resolved. 3b is dropped, and §4b's test argument no longer rests on it. |
| Review 4 (B) B3 (the lesson's Done) | Resolved by 3f (measured: finite, at most acts + 1). See E1 and E2. |
| Review 4 (B) B4 (U4) | Resolved. U4 is excluded with U0, and 2.1 is read as about runs for both. |
| Review 4 (B) E1 (note 44 item 4) | Resolved. |
| Review 4 (B) E2 (3c holds only without undo; the lost marks) | Not resolved (B1). |
| Review 4 (B) E3 (the use of a withdrawal: switching methods) | Resolved (§4b). |
| Review 4 (B) E4 (2.6) | Resolved. |
| Review 4 (B) E5 (round 1's rule live elsewhere) | Not resolved (E7). |
| Review 4 (B) E6 (U1 in a test) | Resolved (§4a: a candidate in the test's question). |
| Review 4 (B) E7 (one commit for a round) | Resolved. Round 3 is two commits (note 103 R3). |
| Reviews 2 and 4, handed on: the undo button; the lesson's Done | The undo button is still open for whichever §4 option is taken. The Done is now ruled by 3f, for the session owner. |

## Handed on

- **Session and game (pre-existing, not 110's).** A guided walk that its refusal bound ends is left
  with no act in `ItemRunner.tsx`. The session sets `submitted`, the widget and undo are disabled,
  and Done stays disabled because the walk is not done (`disabled={!!session.guide && !guideDone}`).
  So `onDone` never runs, and the walk's failed verdict is never handed on. The lesson has a branch
  for this case ("A lesson item the session has already ended ... Done hands its failed verdict
  on"). The guide has none.
- **Durations.** E7's three texts, as reviews 3 and 4 handed on.
