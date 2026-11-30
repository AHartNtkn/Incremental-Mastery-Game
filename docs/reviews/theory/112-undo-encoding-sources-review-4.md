# Theory review 4 of note 112: sources on undo and the practice item's encoding (round 2, reader B)

- **Reviewer:** thread "Review notes 112 r2 and 110 r12 (reviewer B)", reader B of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 4: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 3). I did not look for it before recording this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `29bdcbc4` (round 2,
  note 103 R2 method (b); confirmed with `git log`), and its index row.
- **Checked against:**
  - every finding of reviews [1](112-undo-encoding-sources-review-1.md) (reader A, `a6c8a758`) and
    [2](112-undo-encoding-sources-review-2.md) (reader B, `0beedbf3`), read in full (table at the end);
  - `docs/workflow.md` (L3, Q1, V1, V2), in force since `2fb3b43b`;
  - note 110 at `29d82547` (4d, 4e, rule 3), the decision 2026-11-30 "Interim item bounds while note 110
    is open" (`d882a4af`, body as amended in `2350961c`);
  - note 68 §5 (the precedent: its table and the range (i)–(iii) read from it); note 46 R3; note 42 Q2
    steps 1–2; note 75 §2; theory 69 §4 items 1–3; notes 103 (R2, R3), 105 as adopted (§3 item 2, R3,
    R8 brief 5) and 107 (R1); note 113's M19 (each blocking finding states its live instance);
  - CLAUDE.md rules 1, 2 and 9.
- **Sources read here.**
  - Corbett and Anderson (2001): the abstract (sciweavers.org, record 46687); the quotes in §2 are in
    it. The full text was not reachable (pact.cs.cmu.edu and act-r.psy.cmu.edu return 404).
  - Corbett, A. T., & Anderson, J. R. *The effect of feedback control on learning to program with the
    Lisp tutor.* Proceedings of the Annual Conference of the Cognitive Science Society, pp. 796–803
    (eScholarship, journalpub.escholarship.org, article 30976). Full text read. It is the same four
    conditions in the same tutor (55 students), reported before the CHI paper, and it describes what
    students did with the freedom. Not in note 112.
  - Waalkens, Aleven and Taatgen (2013): the author copy (ai.rug.nl/~niels/publications/Waalkens2012.pdf),
    abstract and §§1–3 read.
- **Method.** Reading, and one run: review 2's check
  ([`112-undo-encoding-sources-review-2-check.ts`](112-undo-encoding-sources-review-2-check.ts)), rerun
  from the repository root, reproduces §3's counts (179 items; 27 with different step sets; a switch
  fits on 12; on 15 every switch stops unfinished; so 152 with one step set).

## Question

Do the sources support range (iv), and how wide is it, under note 105's sourcing rules and the 68 §5
precedent? Does review 2's B1 still hold? Read fresh, does §5's comparison follow?

## Verdict

**Fail.** Three blocking findings and four follow-ups.

> **Amended 2026-11-30, in the same thread, after `2fb3b43b`** (decision "Theory holds mathematics;
> workflow rules live in docs/workflow.md", committed before this review was recorded). Note 112 is
> classed mathematics and its review continues under `docs/workflow.md` V1 and V2. Each blocking finding
> below is shown on stored work and on work in flight, which V1 requires: the stored text of §§2, 4 and
> 5, and note 110's restart, which §5 says enters (iv) as an input and lands U3 as the rule. The rule
> cited as note 105 R3 is in force as `docs/research-asks.md` A5 ("If no source defines a term, or two
> readings of the sources give different values, the term is a pending input"), and R8 brief 5 is the
> test `research-asks.md` A8 item 5 applies. The editorial findings are V2 follow-ups.

- **B1.** The sources measure an average over learners who choose whether to use the freedom, and
  report that few used it. §5 applies (iv) at every (law, player) state, which is what 110 4d's
  minimax ranges over. A null average does not exclude L+ for the player who undoes, so read as its
  sources give it, (iv) leaves the tie. Two readings of the range give different values: R3's
  pending input, and R8 brief 5's "aggregated by a form its source does not give".
- **B2.** Neither source varies the quantity of §1. Corbett and Anderson vary who controls the
  correction of errors, and in the same design students "only deviate to go back and fix errors".
  That is the quantity §2 uses to set Kumar 2020 aside. Waalkens et al. vary which steps the tutor
  counts as right, with withdrawal the same in every arm. With those two out, (iv) rests on the
  absence of a study. 68 §5 (iii) rested on Kortemeyer, a measure of its own quantity, plus absence.
- **B3.** §5's "U3's regret is 0 at every law" leaves out the test leg. On 12 items an accepted-cap
  option recovers a slip that U3 keeps (110 4d; the interim decision states it as U3's cost). At laws
  of equal gain that is a bias term in M's favour, so U3 is not best on bias at every law. Lesson and
  test legs trade off, and "the derivation separates the options" does not follow, even granting (iv).

**Review 2's B1 is resolved in its text.** §3 now states the dependence on the kept record (completion,
method, order), reproduces the counts, and gives Lc and Li. What it asked for is there. Whether a
source bounds the completion part is B2.

**Range (iv), how wide.**
- On encoding, it is one-sided: it allows any fall from the permission (L−, Lc) and no rise.
- Read per (law, player), as §5 uses it, it is narrow. It removes every law under which any player's
  use of undo, a switch or an unfinished record raises encoding, which is the whole of 110's tie.
- Read as its sources measure it, the chance averaged over learners acting as they choose, it is wide.
  It bounds only the mean over a population in which, by both sources, almost no one uses the freedom.

## Blocking findings

### B1. The range is sourced as a population average and applied per player

**Where.** §4: "The studies of §2 measure the chance of learning under each permission, over randomly
assigned learners acting as they choose. So the range is stated … on the chance that the practice item
encodes the new unit". §5: "Under (iv), at every law in the range the chance that M's practice item
encodes is at most U3's", and "U3's regret is 0 at every law". §3: "A state of the comparison fixes the
law and the player".

**The defect.**
- 110 4d's comparison, which §3 restates, ranges over states that fix the law and the player. L+ and Li
  give the node to M only "with the player who undoes once". To separate the options, (iv) has to hold
  at each such state: for every player, M's chance is at most U3's.
- What the sources give is an average over a population that mostly does not use the freedom.
  - Corbett and Anderson (same design, CogSci report): "when students are given a structured editor
    to enter their code, they almost always conform to the top-down, left-to-right, depth-first
    constraint imposed by the tutor. They only deviate to go back and fix errors."
  - Waalkens et al.: "Students tended to use only the standard strategy and its minor variations."
    §2's own row says it "bounds the effect of permission as players use it, not of a forced switch".
  A mean difference of zero, measured where the freedom is rarely used, is consistent with a law that
  gives a large gain to the few who use it. That is L+ or Li for the player who undoes, which §5 needs
  to exclude.
- 68 §5 is no precedent for the step. Its "no gain" end, (iii), came from Kortemeyer's chance of
  success on each try, a measure taken on the try itself, conditional on its being made. (iv) has no
  measure conditional on an undo or a switch being made.
- `docs/research-asks.md` A5 (note 105 R3): "If … two readings of the sources give different
  values, the term is a pending input". Here the population reading leaves 110's tie, and the per-player reading
  removes it. R8 brief 5 also asks readers to check "that no learner range was entered as a set of
  values to compare over or aggregated by a form its source does not give". Applied per player, a
  range sourced as a mean takes a form its source does not give.

**Live instance** (V1). Shown on stored work: §4's statement of (iv) and §5's use of it. It changes no
behaviour of the game, since the session already runs U3 in every mode under the interim decision. It
would change work in flight: 110's draft `undo-lessons-tests`, rebuilt with (iv)
as an input row, would take A4's second exit and land U3 as the rule, which §5 says is 110's next round.

**For a pass.** State (iv) in the form its sources give: the chance averaged over learners acting as
they choose. Then rerun §5 on 110's states, or show from a source how a population bound restricts the
law at each player. Otherwise record the two readings and leave 110 4e item 2 open.

### B2. Neither source varies the withdrawal of a right commit

**Where.** §2's rows for Corbett and Anderson ("**Yes, the nearest.** It compares practice in which the
learner may go back and revise what they entered against practice in which they may not") and for
Waalkens et al. ("**Yes, for method and order.**"); §4's sources for (iv).

**The defect.**
- **§1 sets the quantity** as "the player's being allowed to withdraw right commits". §2 sets Kumar 2020
  aside because "Revising an error-flagged solution is more tries after an error, 68 §5's quantity".
- **Corbett and Anderson.** The abstract names the conditions by "student control of error
  correction". In the CogSci report of the same four conditions, the non-standard arms used "a true
  structured editor", and in error flagging students "were free go back and fix the error, ask for a
  comment … or to continue coding". What they did with the editor: "They only deviate to go back and fix
  errors." So the freedom that was varied, and used, was the correction of flagged errors. By §2's own
  test for Kumar, that is 68 §5's quantity, not §1's. §2 records the point ("the revisions were mostly
  of flagged errors"), but its last column still says "Yes, the nearest", and §4 still sources (iv) from
  it.
- **Waalkens et al.** The three versions "differed only in the amount of freedom given to students".
  The freedom is which strategies the tutor accepts: an alternative step is "flagged as 'wrong' in the
  strict standard strategy condition … but not in the multi-strategy condition" (Fig. 2). In the game,
  which methods count as right is 69 §4 item 2's alive methods, and it is the same under U3 and every
  accepted-cap option. The study does not vary whether a kept step can be withdrawn. It cannot separate
  U3 from M on method or order: under both, every taught method is accepted from the start, and only a
  switch after a kept step differs.
- **What is left.** With both rows at "No", (iv) rests on "no study found shows a gain from the
  permission" and on the direction-only rows. 68 §5 (iii) rested on Kortemeyer plus that absence. Its
  "What this rests on" names both: "one study … plus the absence of any study showing a gain after three
  tries". (iv)'s completion part (Lc against Li) has no row at all.

**Live instance** (V1). Shown on stored work: §2's two rows and §4's sources. In flight: which input
110's restart may enter as sourced. No change to the game.

**For a pass.** Reclass both rows by §1's test, as Kumar's was. Either find a study that varies the
withdrawal of right steps, or state (iv) as unsourced. Under note 46 R3 an unsourced range cannot enter
110's minimax as a declared range.

### B3. U3 is behind on the test leg at laws of equal gain

**Where.** §5, "Bias, where the gains are equal" and "Regret": "U3's regret is 0 at every law: it is
best on gain, and at equal gain best on bias … U3 is never behind". §1: "the test leg does not touch
this quantity".

**The defect.**
- §1 is right that a scored item cannot encode (note 42 Q2 step 1), so the test leg does not touch the
  gain. But §5's regret compares bias too, and 110 4d's test leg is a bias term: "There M can recover a
  slip that U3 keeps … Time and observation are terms of h". On 12 items a wrong commit, its undo and
  the shortest method pass within an accepted cap (review 20 of 110, checks 1 and 2). Under U3 the slip
  stays, and whether the run still passes turns on 69 §4 item 3's open question (110 3c). The interim
  decision states the same thing as U3's cost: "In a test, on the 12 items where a shorter method fits,
  U3 cannot recover a slip".
- So at a law where (iv) holds with equality, take a player who slips on one of those 12 items and
  undoes. Under the reading of 69 §4 item 3 in which the wrong product stays in the grade, U3 fails a
  scored item that M passes, and pays a failed verdict and what follows from it in
  time. M's bias there is higher. U3's bias regret at that law is positive.
- In lessons the undo costs M (an undo and a re-commit, and completion on 167 items). In tests it can
  save M a failed item. The legs trade off at equal gain, so no option dominates and "The derivation
  separates the options" is not derived. Which leg is larger turns on the slip rate on those items and
  the cost of a failed verdict, which §5 does not evaluate.
- "U3's runs are M's runs with no undo" does not hold either: a state fixes the player as a rule from
  offers to acts (§3), so where M offers an undo and U3 does not, the U3 player does something else.

**Live instance** (V1). Shown on stored work: §5's regret claim, against 12 stored compiled items. In
flight: the exit of 110's rebuilt draft (second exit claimed, a trade-off found). No change to the game.

**For a pass.** Put the test leg into §5's bias comparison and evaluate it, or show that it cannot
exceed the lesson leg at any law in the range. Restate "never behind" and the separation to match.

## Editorial findings (follow-ups under V2)

- **E1. Waalkens et al. is misquoted.** §2 and §4 give "the amount of freedom offered by the system did
  not affect learning outcomes". The abstract reads "did not affect students' learning outcomes, nor did
  if affect their intrinsic motivation". Quote it as written, or mark the omission.
- **E2. The bias bullet leans on time to finish a problem.** "Corbett and Anderson's constrained
  condition was the fastest" is about who controls error correction, not about undo. It adds nothing to
  the claim that an undo adds a commit to U and H (note 44 item 2), and by B2 it is not about §1's
  quantity.
- **E3. The new source should be in the table.** The CogSci report of the same design is where what
  students did with the freedom is stated (B1, B2). Its conclusion, "learning is a function of the
  product of a problem solving episode and not the process", is also direction-only evidence that
  encoding reads the kept record, which bears on Lc.
- **E4. Mathan and Koedinger (2005)**, named in review 2 E5 as not bearing (it concerns wrong steps,
  which a lesson refuses), is not mentioned. One line closes it.

## Earlier rounds' findings

| Finding | Status at `29bdcbc4` |
|---|---|
| Review 1 B1 (Kumar misreported) | Resolved: both tutors reported whole, the discounted score effect named, and the row read as 68 §5's quantity. |
| Review 1 B2 (Corbett and Anderson missed) | Added. Its disposal as "the nearest" source of §1's quantity is B2 here. |
| Review 1 B3 (Waalkens missed) | Added. Its disposal as a source "for method and order" is B2 here. |
| Review 1 E1 (69 §4 item 2) | Resolved in §3. |
| Review 1 E2 (unfinished switch) | Resolved: "a possibly unfinished record", and the run then fails. |
| Review 1 E3 ("whatever the law") | Resolved. |
| Review 1 E4 (hypothetical range) | Withdrawn with §3's rewrite; §4 now declares (iv). |
| Review 1 E5, review 2 E1 (Kumar wording, session lengths) | Resolved. |
| Review 1 E6, review 2 E2 (where each abstract was read) | Resolved for each row. |
| Review 2 B1 (kept record, not method alone) | Resolved in text: §3 and (iv) state completion, method and order, with the counts (rerun here). The completion part's source is B2. |
| Review 2 B2 (O'Hara and Payne, interface-cost studies) | Resolved: rows added, each with its setting and why it does not source a range. |
| Review 2 E3 | Resolved. |
| Review 2 E4 (Kruger et al.) | Resolved. |
| Review 2 E5 (leads) | Star and Rittle-Johnson, Rittle-Johnson and Star resolved; Mathan and Koedinger not mentioned (E4). |
