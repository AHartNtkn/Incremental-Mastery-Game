# Theory review 2 of note 112: sources on undo and the practice item's encoding (round 1, reader B)

- **Reviewer:** thread "Review note 112 round 1 (reviewer B)", reader B of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 2: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 1).
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `41310184`.
- **Checked against:**
  - note 110 as it stands at `41310184` (status, 4a, 4c, 4d, 4e, rule 3), and reviews 3, 4 and 20
    of note 110 (their source records and check 1);
  - note 68 §§1, 4, 5 (the precedent: a table of studies, a range read from it); note 46 R3; note
    42 Q2 step 1 (the declared class); note 75 §2; theory 69 §4 items 1 to 3; notes 103 (R2, R3),
    105 (R2) and 107 (R1); CLAUDE.md rules 1, 2 and 9 and "How to settle an open question".
- **Sources read here.**
  - Kumar (2020): full text, the NSF public-access copy (par.nsf.gov, record 10155952), read in
    full.
  - Otto (1992): the publisher's record and abstract (doi:10.1007/BF02946572). Volume 7(3),
    226–236 confirmed.
  - Große and Renkl (2006): Crossref and OpenAlex give the record (16(2), 122–138) but no abstract;
    the publisher's page and two mirrors were not reachable. **The two quotes in the note's row are
    not verified here.**
  - Own search (2026-11-30): undo and error-recovery cost in problem solving; interface style and
    later learning; learner control of backtracking in step-based tutors; answer changing;
    error detection and correction in tutors; practising more than one solution method. Records
    read are listed under B2 and E5.
- **Method.** [`112-undo-encoding-sources-review-2-check.ts`](112-undo-encoding-sources-review-2-check.ts)
  (same directory; reads the stored content, writes nothing) compiles every grade 4 item as review
  20 of note 110 did and counts where a method switch under an accepted cap can finish. The rest
  is derivation from note 110's text and theory 69 §4, worked by hand.

## Question

Do the sources say what §2 claims? Did the search miss studies that bear on the quantity of §1, and
does any source a range? Does §3's structural claim hold against note 110 as it stands, and does §4
name the missing input correctly?

## Verdict

**Fail.** Two blocking findings and five editorial items. The three rows agree with their sources
where they could be read, apart from E1. No study found here sources a range, so §2's conclusion
stands. §3's structural claim holds, but in a wider form than §3 and §4 state it (B1).

## Blocking findings

**B1. §3 and §4 name the second missing quantity as dependence on "which taught method the kept
record follows". Measured, method switching exists on 27 of 179 items and can finish on 12. On
every item, though, an undo of a right commit under an accepted cap changes the kept record: on
167 items it leaves the record unable to complete any method. So a law that depends only on
whether the kept record is complete, and on no undo and no method, reproduces 110 4d's tie. A
range on undos plus a range on method would still not separate the options. The missing input is
how encoding depends on the kept record, in all the ways an accepted cap lets it differ from U3's.**

- **What the note says.** §3: "a player who starts one taught method can switch to another under
  an accepted cap, and under U3 must finish the first. A law that encodes when the kept record
  follows method B and not method A depends on no undo at all". §3 then asks for a bound on "which
  taught method the kept record follows, or on the record beyond its refusals". §4 drops the second
  half: "The missing input of 110 4e is two learner quantities, not one: the dependence of encoding
  on undos in the record, and on the method the kept record follows."
- **The switch, checked.** Theory 69 §4 item 2: "An act is correct exactly when its binding and
  response equal an enabled step of a method still alive. … An act that is production-correct but
  on no alive method is wrong too". Item 3: in a lesson "The act is refused". So under U3, after a
  kept step that B lacks, no step of B alone can be kept, and §3's "must finish the first" holds
  (or the player submits short). Under an accepted cap the player can undo and follow B.
- **Where it can finish** (check). The budget is the longest method's length (review 20 of 110,
  check 1). A switch after one undone commit finishes B only if 1 + len(B) ≤ budget.
  - Items whose methods have different step sets: **27** of 179.
  - Of those, a switch can finish B on **12**. On the other **15**, every switch stops at the budget
    with B unfinished.
  - On the other **152** items there is one step set, so no switch exists.
- **What else an undo does to the kept record.** Note 110 rule 3: the budget "counts accepted
  commits, kept or later undone". Under it, each undo lowers the most commits the run can keep by
  one. On the 152 single-method items and the 15 above, the budget equals the length of every
  method a player can follow from there. So **any** undo of a right commit leaves the kept record
  short of a complete method at the cap, whatever the player does next (by 110 4d, "kept ≤
  accepted ≤ `budget`"). Under U3 the same player can complete the method they started. On items
  with more than one enabled step, the undone record can also hold the steps in another order.
- **The laws that follow.** Take the range §3 considers, under which encoding "never rises because a
  record holds an undo, over the same record with the undone commits removed". Two laws inside it:
  - Lc encodes only on a kept record that completes a method. It reads no undo and no method. With
    the coupled player who undoes once, U3 holds the node and the accepted-cap option M does not.
  - Li encodes only on a kept record that does not complete one. M holds the node and U3 does not.

  Both are inside note 42 Q2 step 1's class ("dependence on the first practice record") and leave
  68 §5's range alone, since that range constrains only refused tries. Each gives one option a
  regret of one node, so 110 4d's first level ties again, on 167 items, without method switching
  and without any dependence on undos.
- **So** a range on undos and a range on method, the two quantities §4 names, would leave Lc and Li
  and the tie. §3's own fallback, "or on the record beyond its refusals", is the right scope.
  Without it the note sends 110 4e looking for a source on method dependence that could not end
  the tie.
- **For a pass:** in §3 and §4, state the second quantity as how encoding depends on the kept
  record (whether it completes a method, which method it follows, the order of its steps), and give
  the counts (27, 12, 15, 152, or the author's own measurement). Say that under an accepted cap any
  undo of a right commit forfeits completion on 167 items. That bears on 110 4e as well as on a
  range. Rerun §3's argument with a completeness law as well as a method law.

**B2. §2's table leaves out the studies nearest the quantity, which the project already holds in
note 110's review record: O'Hara and Payne (1999) put an implementation cost on the undo operator
alone, and O'Hara and Payne (1998) is cited for a later-learning result from operator cost. The
interface-cost studies that measure later knowledge are missing too. They do not source a range,
but they change what §2 says the nearest evidence shows, and §2 must dispose of them.**

- **What the note says.** "Searches covered undo and backtracking in tutors and learning software,
  revision opportunities in practice, answer changing, and practice with more than one solution
  method." "No study found compares practice with and without permission to withdraw a right
  step". "The nearest evidence points two ways", and it lists Kumar and Große and Renkl.
- **What is missing.**
  - **O'Hara, K. P., & Payne, S. J. (1999).** Planning and the user interface: the effects of
    lockout time and error recovery cost. *IJHCS* 50(1), 41–59. doi:10.1006/ijhc.1998.0234. The
    abstract (library record, as reviews 3 and 4 of 110 read it): Experiment 1 "imposes an
    implementation cost only on the undo operator"; the manipulations "result in more planning and
    shorter solution lengths when the operator implementation cost is high". This is the only
    study found that varies undo itself. It compares costly against cheap undo, not with against
    without, and the abstract reports no later-learning measure.
  - **O'Hara, K. P., & Payne, S. J. (1998).** The effects of operator implementation cost on
    planfulness of problem solving and learning. *Cognitive Psychology* 35(1), 34–70.
    doi:10.1006/cogp.1997.0676. Its title names learning; round 2 of 110 cited Exp. 3 for later
    performance after high-cost practice. No abstract was reachable here or in review 3 or 4, so
    the claim is unverified. The cost is on every move, not on undo.
  - **van Nimwegen, C., van Oostendorp, H., & Tabachneck-Schijf, H.** The role of interface style in
    planning during problem solving (Utrecht University; full text read, publication details not
    in the copy). An interface that withholds legality information ("internalization") gave more
    rule knowledge after the trials (M = 1.95 against 1.0). No undo in either arm.
  - **Golightly, D. (1996).** Harnessing the interface for domain learning. CHI 96 Doctoral
    Consortium. An indirect-manipulation 8-puzzle gave better transfer, with no statistics. No undo.
- **Why it matters.** These studies say that making acts cheaper to reverse or easier to make
  lowers planning (1999), and in the interface studies, later knowledge. That is evidence in the
  direction of L− (encoding lower on a record with undos), which §2's "points two ways" paragraph
  does not mention. It also covers the reading behind any range §3 imagines. Review 3 of 110 (B3)
  already found why none sources one here: their undo recovers from a move the task never refuses,
  while in a lesson an undo withdraws only a right commit, and the 1999 abstract has no learning
  measure. That reason belongs in §2's table, as 68 §5's table records each source's setting.
- **For a pass:** add the two O'Hara and Payne rows (marked abstract-only or unverified) and the
  interface-cost rows, each with its setting and why it does not source a range, and restate the
  "nearest evidence" paragraph to include them.

## Editorial findings

- **E1. Kumar's row leaves out what the for-loop analysis found, and why the posttest cannot show a
  gain.**
  - For the for-loop tutor, the paper reports a "Significant between-subjects effect of treatment
    on score [F(1,2165) = 5.33, p = 0.02]" (0.75 against 0.77, favouring 5 revisions) and a
    significant interaction (F(1,2165) = 5.09, p = 0.02). The authors write "We discounted this
    result because of ceiling effect". The note's "No such differences were found between
    treatments" is the sentence about concepts and problems per session; the row should say that
    a score effect was found and discounted.
  - The posttest is given right after practice ("administered all three stages back-to-back
    online"), only on "the concepts mastered during practice", and sits at ceiling (0.99 and 1.00).
    So "no posttest difference" is not a measure of later performance, and "More revision
    opportunities raised no measured learning" says less than it seems. Say so in the row.
  - "It revises wrong answers": the paper allows the student "to revise the solution of each
    problem" with error flagging. It does not restrict revisions to flagged answers. Say "revises
    an error-flagged solution". The arms also had different session lengths (30 and 32 minutes).
- **E2. Große and Renkl's quotes are unverified.** No abstract was reachable here (Crossref,
  OpenAlex, the publisher, two mirrors). If the author read it, name where, so a reader can check
  it.
- **E3. "With free acts every pair of options ties at one node, whatever the law."** At a law that
  is constant on every reachable record, every regret is zero. Say that each option's largest
  regret is one node.
- **E4. Answer changing is listed as searched, but no row reports it.** Kruger, Wirtz and Miller
  (2005), doi:10.1037/0022-3514.88.5.725, is in 110's review record (review 4). Its setting is
  multiple-choice exams, a scored item, which by §1 cannot encode the unit. One line saying so
  closes the search term.
- **E5. The "further search" line could name the leads found.**
  - Star, J. R., & Rittle-Johnson, B. (2008). Flexibility in problem solving: the case of equation
    solving. *Learning and Instruction* 18(6), 565–579. doi:10.1016/j.learninstruc.2007.09.018.
    It is cited elsewhere for practice that re-solves a problem by another method. Not reached
    here, so it is a lead, not a source. It is the nearest to B1's second quantity.
  - Rittle-Johnson, B., & Star, J. R. (2009). *J. Educ. Psychol.* 101(3), 529–544.
    doi:10.1037/a0014224. Full text read. It compares methods in studied examples, with a
    retention test, so it has Große and Renkl's setting (the worked example, not the practice
    record).
  - Mathan and Koedinger (2005), on learning from detecting and correcting one's own errors in a
    tutor, concerns wrong steps. A lesson refuses those (§1), so it does not bear.

## Handed on

- B1's counts bear on 110 4e directly: under an accepted cap, any undo in a lesson forfeits the
  item on 167 of 179 items. 110's next round may want them whether or not 112 reaches a range.
