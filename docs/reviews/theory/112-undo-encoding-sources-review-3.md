# Theory review 3 of note 112: sources on undo and the practice item's encoding (round 2, reader A)

- **Reviewer:** thread "Review notes 112 r2 and 110 r12 (reviewer A)", reader A of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 3: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 4). I did not look for it before recording
  this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `29bdcbc4`
  (round 2, method (b), "a sourced range (iv); U3 separates"), the latest commit touching the note
  on main (checked with `git log`), and its index row.
- **Checked against:**
  - reviews [1](112-undo-encoding-sources-review-1.md) (`a6c8a758`) and
    [2](112-undo-encoding-sources-review-2.md) (`0beedbf3`), read in full, finding by finding
    (table at the end);
  - note 68 §§1, 4, 5 (the precedent: a table of studies, a range read from it, and its stated
    extension to the guided walk); note 46 R3; note 42 Q2 step 1 (the declared class); note 75 §2;
    note 105 as adopted (R2, R5, R7; R8 brief 5: "no learner range was entered as a set of values to
    compare over or aggregated by a form its source does not give"); note 103 R2, R3; note 107 R1;
    theory 69 §4 item 2; note 44 item 2;
  - note 110 at `29d82547` (4d, 4e), which this note serves;
  - CLAUDE.md rules 1, 2 and 9.
- **Sources read here.**
  - Corbett and Anderson (2001): the abstract at sciweavers.org (record 46687). Both quotes in the
    note's row are there verbatim. The full text was not reached here either (search found no
    reachable copy), so the design details remain review 1's reading.
  - Waalkens, Aleven and Taatgen (2013): the author copy (ai.rug.nl/~niels/publications/
    Waalkens2012.pdf), abstract, §§1–5 and Table 6 read. The Star and Rittle-Johnson quote is
    verbatim in §1.
- **Method.** Reading and derivation against the texts above. Review 2's counts (27/12/15/152, 167)
  were reproduced by reviews 1 and 2 and the note; not rerun here, since no file they read has changed
  since `0beedbf3` (`git log` on `content/grade4/` and `interfaces/src/engine/compile.ts`).

## Question

Do the two added studies support range (iv), and how wide is the range they support, under note
105's sourcing rules and the 68 §5 precedent? Does review 2's B1 still hold? Read fresh, does the
note follow its governing texts?

## Verdict

**Fail.** Three blocking findings, four editorial.

- **B1.** §2's test for "bears on §1" is applied unevenly. By its own abstract, Corbett and Anderson
  vary "control over error feedback and correction", which is Kumar's setting, and §2 marks Kumar
  "No" because revising after an error is 68 §5's quantity. Waalkens et al. vary which valid step
  sequences the tutor accepts, which U3 and the accepted-cap options do not vary. Neither "Yes"
  row measures the permission to withdraw a right commit.
- **B2.** The range is read at the population level (§4: "over randomly assigned learners acting
  as they choose"). §5 applies it at each state of §3, which fixes one player. Those are different
  claims, and the sources support only the first. A state whose player undoes is not bounded by a
  null average in which, as Waalkens et al. report, students "tended to use only the standard
  strategy". The note's own Waalkens row says this.
- **B3.** (iv) covers "any change it makes to the kept record (completion, method, order)". No
  source's permission changed whether the record could complete. In 112's setting, though, any undo
  under an accepted cap forfeits completion on 167 items. 68 §5 stated its one extension beyond its
  sources ("This extends the range beyond what the sources studied, and it is stated as such").
  (iv) extends without saying so, and the extension is what excludes Li, the law that gives M the
  node.

**What holds.**
- **Review 2's B1 still holds as a requirement, and the note now meets it in statement.** §3
  restates the quantity over the kept record (completion, method, order) and gives the counts. The
  argument is right: Lc and Li read neither the undo nor the method, sit in note 42 Q2 step 1's
  class, and each gives one side the node. So a range on undo or method alone would tie again. What
  the round has not done is source the completion part (B3).
- **The quotes are the sources' own text**, except one word (E1).
- **§1's quantity is right.** In a lesson every accepted commit is right (68 §1; the decision on
  three tries), and a scored item cannot encode (note 42 Q2 step 1).
- **§5's step from (iv) to separation is valid if (iv) holds at each state.** Under that reading,
  U3's gain is at least M's at every state, the bias comparison at equal gain follows from note 44
  item 2, and U3's regret is 0 under R1 and R2 alike. B2 is about whether (iv) holds at each state.
  It is not about this step.

## Blocking findings

### B1. Neither "Yes" row measures §1's quantity; §2's classing is uneven

**Where.** §2's table (the Corbett and Anderson, Waalkens et al. and Kumar rows, last column);
"What the table shows"; §4's first two sources.

**The defect.**
- **The test §2 applies.** §1: "Tries after a refusal are 68 §5's quantity, not this one". Kumar's
  row is marked **No** because "Revising an error-flagged solution is more tries after an error, 68
  §5's quantity (§1), not withdrawing a right commit."
- **Corbett and Anderson, by their abstract** (sciweavers.org, record 46687, read here): "Three
  versions offer the student different levels of control over error feedback and correction: (a)
  immediate feedback and immediate error correction; (b) immediate error flagging and student
  control of error correction; (c) feedback on demand and student control of error correction."
  The manipulated variable, in the authors' words, is control over the correction of errors. Arm
  (b) is error flagging with the student revising, which is Kumar's setting. The note's own row
  says "the revisions were mostly of flagged errors". By the test that put Kumar out, the contrast
  is 68 §5's quantity. Whatever freedom to edit right entries the structure editor gave in (b) and
  (c) rode along with it, and the row records no measure of how often it was used. The row calls
  the study "the nearest". It is the nearest only by sharing a tutor with a refusal arm, and its
  arm (a) is the game's lesson as it already runs (refusal with immediate correction).
- **Waalkens et al., by their text** (read here, §3): in the two standard conditions "all equations
  had to be solved with a standard strategy", and a valid deviation drew a message that "the
  standard strategy should be followed". The freedom varied is which valid step sequences count as
  right. In the game, U3 and every accepted-cap option accept every stored method from the first
  commit (69 §4 items 1 and 2). They differ only in whether a started method can be abandoned. So
  the study varies something the compared options hold fixed. It does not measure withdrawal,
  completion, or a switch after a kept step.
- **So** §2's "Two studies vary the learner's freedom to go back over or vary what the practice
  record holds" is true of neither in §1's sense. "No study found shows a gain from being allowed to
  withdraw or revise a right step" stays true, but it is the same absence-of-evidence that round 1
  had. §4 lists the two studies as sources of (iv).

**What the 68 §5 precedent asks.** 68 §5's rows measure its own quantity (tries per question). Its
(iii) rests on one direct study (Kortemeyer, with per-try success measured) "plus the absence of any
study showing a gain after three tries". A range of the form "no gain" can rest partly on absence,
by that precedent, but not on studies of another quantity presented as direct.

**For a pass.** Class each row by §1's test consistently: Corbett and Anderson with Kumar (68 §5's
quantity, or "in direction only" for whatever right-entry editing the arms allowed), and Waalkens et
al. as bearing on which methods are accepted, which U3 and M do not vary. Then state what (iv) rests
on. Either it rests on absence plus indirect studies, stated as an extension of the kind 68 §5 made,
with that standard argued. Or a direct source is found, which §2's search did not find. Restate
"What the table shows" and §4's source list to match.

### B2. A population-level null is applied as a bound at each fixed-player state

**Where.** §4: "The studies of §2 measure the chance of learning under each permission, over
randomly assigned learners acting as they choose. So the range is stated … on the chance that the
practice item encodes the new unit". §3: "A state of the comparison fixes the law and the player,
the player as a rule from what is offered to what they do." §5: "Under (iv), at every law in the
range the chance that M's practice item encodes is at most U3's."

**The defect.**
- **What the sources measure.** Each compares groups of learners randomly assigned to a permission,
  each learner using it or not. The result is an average over that mix. Waalkens et al., quoted in
  the note: "Students tended to use only the standard strategy and its minor variations". The
  note's own row draws the consequence: "it bounds the effect of permission as players use it, not
  of a forced switch."
- **What §5 needs.** §3 defines a state as a law and one player. The regret that separates U3 needs
  M's encoding to be at most U3's at every state, including a state whose player undoes. Take Li
  (encodes only on a kept record that does not complete a method) with a player who undoes once. M
  holds the node and U3 does not. A population in which few learners undo, or in which undoing
  learners gain and others lose, gives a null average with that state inside it. So the sources do
  not exclude the state. Only (iv) read per state excludes it, and the note does not say which
  reading it declares, or how a population result supports the per-state one.
- **The 68 §5 precedent does not settle it.** There, a further try is offered to every learner who
  is refused, so the condition the studies averaged over is the condition each refused learner is
  in. Here the condition (taking an undo) is the player's choice, and the averaging dilutes it.
- **Note 105 R8 brief 5** asks readers to check "that no learner range was entered as … aggregated
  by a form its source does not give". Moving a population average into a per-state constraint is
  that kind of step.

**For a pass.** Say at which level (iv) is declared. If per state, give a source, or an argument from
the sources, for the bound at a player who undoes, which §2's studies do not measure. If per
population, restate §3's states as populations of players, give the source for that form of the
comparison, and rerun §3's laws and §5 on it. (Lc and Li then become statements about a population's
mix, and whether the tie returns must be derived again.)

### B3. The completion part of (iv) is an unstated extension, and it is the part that excludes Li

**Where.** §4: "Being allowed to withdraw kept commits does not raise the chance … through any change
it makes to the kept record (completion, method, order)"; "Every law in the range is otherwise free";
§5's "Under (iv)".

**The defect.**
- In both studies the permission left completion unchanged. Corbett and Anderson's students finished
  the tutor problems in every arm ("These students completed the tutor problems fastest"). Waalkens
  et al.'s alternatives were complete solution paths. Under an accepted cap, §3 measures that "any
  undo of a right commit leaves the kept record short of a complete method at the cap" on 167 of 179
  items. That change to the record is a consequence of the game's cap, and no study had it.
- (iv) still bounds it, and the bound is what removes Li ("encodes only on a kept record that does
  not complete one"), the law under which M holds the node on those 167 items. Without the
  completion part, Li stays in the range and §3's tie returns at one node.
- 68 §5 met the same situation for the guided walk and wrote: "This extends the range beyond what
  the sources studied, and it is stated as such." Note 112 extends (iv) to completion and to order
  (no study varied step order within one accepted method either) without saying so. "What (iv) does
  not rest on" lists what is left out. It does not list this.

**For a pass.** State in §4 which parts of (iv) the sources study and which are extended (completion
and order at least), with the reason the extension is declared, as 68 §5 did, and put it in "What
would change it". If the extension cannot be argued, §5's separation holds only for the parts that
are sourced, and the tie must be rerun on Li.

## Editorial findings

- **E1. A quote altered inside quotation marks.** The Waalkens row and §4 quote "did not affect
  learning outcomes". The source reads "the amount of freedom offered by the system did not affect
  students' learning outcomes". Restore "students'" or quote it with an ellipsis (note 105 R2: rows
  are the source's own text).
- **E2. §5's bias bullet mixes a pass-rule effect into bias.** "on the 167 items of §3 it also
  forfeits completion". In a lesson a forfeited item fails the practice item, and note 42's pass rule
  reschedules the lesson. That is the lesson's outcome, not only attempt time at equal gain. U3 is
  ahead either way, so the result stands, but say where the forfeit enters (the lesson's verdict
  and its rescheduling) rather than listing it among the bias terms.
- **E3. §5 cites study time in the bias argument.** "Corbett and Anderson's constrained condition was
  the fastest." The bias comparison is fixed by note 44 item 2's counts on the game's own runs, and
  the study's speed is confounded with feedback timing (the note's own row). Drop the sentence or
  mark it as not used.
- **E4. The status line and index row say the two studies "bear".** After B1, say what each bears on
  in §1's terms.

## Earlier rounds' findings

| Finding | Status at `29bdcbc4` |
|---|---|
| Review 1 B1 (Kumar misreported) | Resolved: both tutors reported whole, the discounted score effect and its reason given, the row classed as 68 §5's quantity. |
| Review 1 B2 (Corbett and Anderson missed) | Resolved as a row. Its classing as "Yes, the nearest" is B1 here. |
| Review 1 B3 (Waalkens et al. missed) | Resolved as a row. What it varies, against U3 and M, is B1 here. |
| Review 1 E1 (cite 69 §4 item 2) | Resolved in §3. |
| Review 1 E2 (an unfinished switch) | Resolved: 15 items, and the run then fails. |
| Review 1 E3 (free acts; the largest regret) | Resolved in §3's parenthesis. |
| Review 1 E4 (hypothetical range) | Overtaken: §3 is restated and a range is now declared in §4. |
| Review 1 E5 (Kumar "revises wrong answers") | Resolved: "revising an error-flagged solution". |
| Review 1 E6 (where Große and Renkl was read) | Resolved: the row names where the abstract was read. |
| Review 2 B1 (encoding depends on the kept record) | Resolved in statement: §3 restates the quantity and gives the counts. The range's coverage of completion is B3 here. |
| Review 2 B2 (O'Hara and Payne; interface-cost studies) | Resolved: rows added, each with its setting and bearing. |
| Review 2 E1 (Kumar's for-loop effect; posttest timing) | Resolved: the score effect, its discounting and the session lengths are in the row. |
| Review 2 E2 (Große and Renkl unverified) | Resolved: where read is named. |
| Review 2 E3 ("ties whatever the law") | Resolved with review 1 E3. |
| Review 2 E4 (answer changing) | Resolved: the Kruger et al. row. |
| Review 2 E5 (further leads) | Resolved: Star and Rittle-Johnson (secondhand), Rittle-Johnson and Star 2009 disposed in the Große and Renkl row. |

## Live instances

No finding here changes a stored output or what the game does. The game runs U3 under the interim
decision 2026-11-30 "Interim item bounds while note 110 is open", which does not rest on this note.
What the findings change is whether note 110's restart can take U3 as decided rather than as a
placement.
