# Theory review 13 of note 111: A4's comparison of options and its exits (round 7, reader A)

- **Reviewer:** thread "Review note 111 round 7 (reviewer A)", reader A of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 13: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 14).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `564781a7`, round 7's one commit
  (method (b) of note 103 R2, with the editorial items carried in it).
- **Checked against:**
  - `docs/research-asks.md` A4 to A6 as they stand; every draft under `docs/ask-drafts/` at
    `564781a7` (three `real-box-certificates` drafts with an A4 are new since round 6;
    `puzzle-set-standard` is gone);
  - CLAUDE.md rules 1, 2 ("measure the inputs, derive what can be derived (A4), send the rest as
    asks"), 9 and 11 to 14;
  - notes 46 (§7), 68 (§5), 75, 103 (R2, R3), 104 (adopted: status line, §§5, 6), 105 (adopted:
    §3 items 1 and 2, R4 rule, mechanism and residual, R6, R7, R8 brief 5) and 107 (R1);
  - reviews 11 and 12 of note 111 in full, finding by finding, and the tables of reviews 5 to 12.
- **Method.** [`111-a4-comparison-exits-review-13-check.py`](111-a4-comparison-exits-review-13-check.py)
  (same directory; reads git objects only; about a minute) implements round 7's cases on finite
  tables (readings are pairs (f, m): f the open facts' value, m a measured input; an answer has an
  act when case 2 or 3 holds on the readings it leaves; a split passes when both cells have one;
  several passing splits must give equal values at every reading, else case 7), reruns every table
  of reviews 5 to 12, searches exhaustive and random spaces, and prints every quote below. No
  infinite family is modelled; B2's family example and the stored drafts I worked by hand.

## Question

Do round 7's rederived cases 4 to 7 resolve reviews 11 and 12? Does the same knowledge give the
same act in case 5 and case 6? Is the rule consistent with note 105 R4, or does it amend it
explicitly and completely? Are families covered? Read fresh, are there overlaps, gaps or
inconsistencies?

## Verdict

**Fail.** Six blocking findings, none with a live instance (no stored A4 has an open fact, and
none lists an unseparated pair). Five editorial items. The principle holds where it is applied:
every case-5 cell's act is what cases 2 and 3 give on that cell's readings, so an answer never
lands what the same knowledge held from the start would not (the case-5/case-6 consistency the
brief asked for holds by construction, and no search finds a case-5 position whose two acts
coincide). Reviews 11 and 12's B1 to B3 are resolved in what they asked. The new rule opens B1
(several passing splits), B3 (what a two-cell split is) and B4 (a measured input that moves with
the fact), leaves B2 (families) and B5 (R4) partly done, and does not reach B6.

## Blocking findings

**B1. Several passing splits that disagree go to case 7, but the rule's own principle ranks them,
and case 7's stated reason is false there. When two splits pass and their acts differ at some
reading, each is an ask whose rows are acts the cases give; comparing the two asks reading by
reading, one is at least as good everywhere and ahead somewhere in 76 of 76 such positions on the
exhaustive one-coordinate space and 1,151 of 1,424 in the random two-coordinate one. An ask
dominated that way is never chosen (note 105 §3 item 2), so holding both is not derived. And case
7 says that there "each value of the facts either has an act, or is undecided only across a
measured input": in 60 of the 76 and 440 of the 1,424, some value of the fact is a case-6
position (a tie or a trade-off at one reading, no measured input), which no finer question or
measurement removes. No live instance.**

- **What round 7 says** (check item 5).
  - Case 5: "Where several splits pass, they give acts equal at every reading they share, and any
    one is built, stated as one of them; if two give acts that are not equal at a shared reading,
    case 7 holds the position instead."
  - Case 7: "Otherwise: no split passes and no value of the open facts is a case-6 position, or
    passing splits give acts that are not equal at a shared reading. Then each value of the facts
    either has an act, or is undecided only across a measured input the project cannot measure;
    what is missing is a question with more than two cells, several facts asked together, or a
    measurement".
  - Why: "**Case 7** holds what one unknown cannot carry: every value of the facts is decided, or
    would be by a measurement".
- **Example** (S in; one coordinate; fact values f0 < f1 < f2). S = 0, 1, 1; B = 1, 1, 0;
  D = 2, 0, 0. Cut f0 | f1, f2 passes (D by case 2 at f0; S by case 2 on {f1, f2}); cut f0, f1 |
  f2 passes (B by case 2 on {f0, f1}; S at f2). At f0 they land D = 2 and B = 1: case 7. The first
  ask's values are 2, 1, 1 and the second's 1, 1, 1: the first dominates. At f1 alone, S and B tie
  (1 and 1) and D = 0: one class of tied members with S in, case 6's tied branch, so case 7's "each
  value has an act" is false.
- **Search** (check items 1, 2). Exhaustive S, B, D (one coordinate, values 0 to 2, three fact
  values, S feasible or excluded; 39,366 positions): 76 go to case 7 by disagreeing splits, all
  with one dominating ask, 60 with a case-6 value. Random 300,000 (three or four options, two
  coordinates): 1,424; 1,151 with one dominating ask and 273 with the asks traded off; 440 with a
  case-6 value. Example of traded-off asks: S = (0, 1), (1, 1), (0, 1); A = (0, 0), (1, 2),
  (1, 1); B = (1, 1), (2, 2), (0, 0); D = (1, 2), (0, 0), (0, 0); the asks give (1, 2), (1, 2),
  (1, 1) and (1, 1), (2, 2), (1, 1).
- **Why it matters.** The rule computes an act or a hold, and here it holds where its own
  argument (dropping a dominated option needs no convention) picks an ask, and gives case 7's
  route (a finer question, a measurement) to positions where none applies.
- **For a pass:** compare passing asks by their acts reading by reading, as options are compared;
  build an undominated one (as now when their acts are equal); derive the route where the
  undominated asks are traded off; and state case 7's condition and reason so that they hold on
  every position sent there (or send a position with a case-6 value to case 6). Rerun this
  example and the counts.

**B2. The artefact still cannot carry what cases 2 and 3 read on a cell when a family is present.
Round 7 adds the family's records against outside options "at every value of the open facts
where it differs", but not the family's own U and closedness on the readings an answer leaves.
Those differ from the U recorded over all readings, and two tables with the same recorded
artefact can give different cases. A cell of several values also needs "at least as good" over
the cell, which per-value domination records do not give. Review 12 B5 is only partly
resolved. No live instance (no stored family has an open fact).**

- **What round 7 says.** Mechanism: "each infinite family's argument, U, whether it is closed,
  and its records against outside options in both directions, as conditions on its parameters,
  each stated at every value of the open facts where it differs (so that cases 2 and 3 can be run
  on the readings an answer leaves)".
- **Example** (by hand; S in; one coordinate; fact values f0, f1; family members n = 1, 2, …).
  S = −0.5, 0.5; B = −1, 1.
  - T1: F_n = 1/n, −1/n. At f0, F_1 = 1 is the one best option: case 2 lands F_1. At f1, B is:
    case 2. The split passes: case 5.
  - T2: F_n = 1 − 1/n, −1 + 1/n. At f0 the members rise without a best one: an unbounded part,
    S dominated, part members candidates, a case-6 position. No split passes: case 6.
  - Both record the same: over all readings every pair of members is unseparated, so U is all
    members, closed, a frontier; S and B are unseparated with every member; at f0 every member
    dominates S and B; at f1 S and B dominate every member. The tool reads one artefact and must
    return case 5 for T1 and case 6 for T2.
- **For a pass:** add to the artefact each family's U and closedness on the readings of each value
  and each cell the cases read (or the per-reading comparisons from which they follow), and state
  outside records as "at least as good" / "ahead" per value so that a cell's domination is
  computed from them.

**B3. What counts as a two-cell split is not defined, and case 7 contradicts note 105 R4 on
several facts. Round 7 defines it as "a quantity's two sides of a cut, or a proposition and its
negation". Adopted R4 makes "several facts about one setting … one indicator whose P conjoins
them", and its P is any proposition, so a conjunction across facts, or "the quantity lies in
[a, b]", is one unknown. Case 7 says the opposite ("several facts asked together … none of which
one unknown carries (note 105 R4)"), and note 111's own §3 restates R4's conjunction. Whether the
tool enumerates contiguous cuts only or every bipartition a proposition can name changes the case
in 3,322 of 39,366 exhaustive positions. No live instance.**

- **What the texts say** (check item 5). Note 111: "A **two-cell split** of the open facts' values
  is what one unknown can carry (note 105 R4): a quantity's two sides of a cut, or a proposition
  and its negation"; case 7 as quoted in B1; §3: "a comparison that turns on several facts about
  one setting is one indicator whose proposition conjoins them". Note 105 R4: "An ask has **one
  unknown**. Several facts about one setting are one indicator whose P conjoins them".
- **Examples** (check item 3). One quantity, values f0 < f1 < f2, S = 1, 0, 1, B = 0, 2, 0: no
  cut passes (case 7), but "f = f1" against its negation has S and B as acts (case 5). Two
  propositions P and Q, S = 1 at every reading, B = 2 where P and Q both hold and 0 elsewhere: a
  split on P alone or Q alone has no act on the cell where it holds; "P and Q" against its
  negation lands B or keeps S (case 5 under R4, case 7 under case 7's text).
- **Counts.** Contiguous cuts against every bipartition: 2,588 positions go from case 7 to 5, 582
  from 6 to 5, and 152 from 5 to 7 (more splits pass and disagree, B1).
- **For a pass:** define the set of splits the tool enumerates from R4 (a cut of one quantity, or
  any proposition over the facts' values, conjunctions included), derive which, and make case 7's
  text and §3 agree with it and with R4.

**B4. Case 4 no longer measures an input that moves with the fact, so an ask is built on a pair the
project's own data would separate. Its new trigger reads "two readings that differ only in it
compare some two remaining options differently". Where the readings are {(f0, m0), (f1, m1)}, no
two differ only in m, so case 4 does not fire and case 5 asks about f, though measuring m fixes
it. Review 10 B1 found this position and required it to go to measuring first; round 6 sent it to
case 4, and round 7 reverses that without saying so. No live instance.**

- **What round 7 says** (check item 5). Case 4: "A measured input still ranges and matters (two
  readings that differ only in it compare some two remaining options differently), and the
  project can measure it. It is measured … the project's own data comes before an ask (CLAUDE.md
  rule 2 …; note 107 R1 measures t_p rather than asking)".
- **Table** (review 10 B1; check item 4). S = (0, 0) at both readings; A = (0, 0), (0, 1);
  B = (0, 1), (0, 0), over (f0, m0) and (f1, m1). Round 7: case 5, B at f0 and A at f1. Review 12
  recorded it as case 4 under round 6.
- **For a pass:** state "matters" so that a measured input whose value would narrow the readings
  to a set on which the comparison changes triggers case 4 (for example: some value of the input
  leaves readings on which two remaining options compare differently than over all readings), and
  rerun this table and N1.

**B5. The amendment of note 105 R4 is listed but incomplete, so two live rules remain on review
10's U2. §3 amends R4's mechanism trigger, its residual sentence and A5's kept bullet, but not
R4's own rule paragraph, which still stops the construction wherever more than one comparison is
unseparated, nor R6's and R7's restatements. U2 (S, B and D pairwise unseparated) is case 5 under
note 111 and A5's exit under R4's rule paragraph, R6 and R7. Review 12 B4 is resolved for the
pieces it named. No live instance.**

- **What the texts say** (check item 5).
  - Note 105 R4, rule: "Where A4 leaves more than one comparison unseparated, the construction
    stops at A5's exit: rows of several unknowns can select different options and land on a
    beaten one … and how A4 leaves at most two options for one unknown is note 111's."
  - R6: "It does limit an ask to one unknown (R4), so a draft that A4 leaves with more than one
    unseparated comparison stops at A5's exit and waits on note 111."
  - R7's list of exits: "A5's, for more than one unseparated comparison (R4)".
  - Note 111 §3 amends "its mechanism's trigger", "its residual sentence" and "A5's kept bullet",
    and says only that R7's list "gains cases 1, 2, 3, 4, 6 and 7".
- **For a pass:** list the amendment of R4's rule paragraph (the stop and "at most two options"),
  R6's sentence and R7's A5 entry, so that the adopting decision names them (CLAUDE.md, "never
  leave two live versions").

**B6. An option whose meeting a constraint row is itself an open fact has no place in the rule.
Exclusions are decided once ("Each option is checked against every constraint row. An option that
fails one is out"), while the readings carry open facts only into objective values. A fact such as
"O has a stated loss bound" (the kind `regime-l-terminal-value`'s `discount` row reads) decides
feasibility. No live instance.**

- **Example.** S feasible; A dominates S on every objective row at every reading, and A meets a
  constraint row exactly when proposition P holds. By round 7's own principle the ask on P has
  rows "P: land A (case 2)" and "not P: keep S (case 2, A out)". Round 7 cannot represent it: if
  the author enters A as out, case 2 keeps S and the ask is lost; if as feasible, case 2 lands A,
  which may fail the row, against "What runs"' bound ("not an option that fails a constraint row
  while a feasible option could run there").
- **For a pass:** let exclusions be stated per value of the open facts (as family records now
  are), run case 1 and the exclusions on each answer's readings, and add the per-value exclusions
  to the artefact and to R8 brief 5's residual.

## Earlier findings (reviews 11 and 12), one by one

| Finding | Status in round 7 | Live? |
|---|---|---|
| r11 B1, r12 B1: case 5 landed past a candidate that A4 with the answer known holds | Resolved by construction: each cell's act is case 2 or 3 on its readings. V1, X1 and N2 with S excluded are case 6; N2 with S dominated is case 5 (A, B); r12's S-in example is case 6 | no |
| r11 B2: case 4 held an ask the facts decide | Resolved: an unmeasurable input leaves its range in the readings, and r11's example is case 5 (S at f0, A at f1). The new trigger opens B4 | no |
| r11 B3, r12 B3: several askable pairs to case 7 | Resolved in what they asked: r11 W1 is case 5 (S, then {B, D}); r12 W3 is case 5 ({B, D}, then S). The disagreeing branch is B1 | no |
| r12 B2: membership clause chosen | Resolved: no membership clause; r12 W1 and W2 are case 5 (B, D; X, Y) | no |
| r12 B4: R4 amendment not listed | Partly: the trigger, residual and A5 bullet are listed; R4's rule paragraph, R6 and R7 are not (B5) | no |
| r12 B5: family per-reading records | Partly: outside records per value, measurability, and "counts as more than two classes" struck; U and closedness per cell missing (B2) | no |
| r11 E1, r12 E1: case 7's gloss | Rewritten; the new text makes the false claim of B1 | — |
| r11 E2, r12 E2: note 109's stale question paragraph | Rewritten; its last sentence is E3 here. Note 111's "lands or narrows" is gone | — |
| r11 E3: §3's "more than two classes are case 7"; records wording | Resolved (§3 cites U2 as case 5; "or two interleaving families were entered separately") | — |
| r12 E3: "records contradict" | Resolved as r11 E3 | — |
| r12 E4: case 3's tied clause | Resolved: "best among the candidates and S", "keeping S is never better" | — |

## Checked (holds)

- **Tables of reviews 5 to 12 under round 7** (check item 0). Where note 111 states a case, the
  check agrees: r5 2a case 5 (D, B); r9 N1 case 4, case 7 if m cannot be measured, case 5 at each
  measured value; N2 case 5 (S dominated) and case 6 (S excluded); U1 and U2 case 5 (S, B); r11 V1
  and X1 case 6; r11 W1 case 5 (cut f0, f1 | f2); r11's B2 example case 5; r12 W1, W2 and W3
  case 5; note 105 review 20's S, D, E case 3, restart case 6. Not stated in the note: r5 2b case
  5 (A, B); r6 B2 case 7 (three cells needed); r6 B1 case 6 (S out, X and Y traded off), restart
  case 6, all excluded case 1; r7 T1 case 5; r7 T2 case 6 (at f0, D and E are traded-off
  candidates); r8 2a case 5; r8 2b case 5 (D at f0, B at f1); r10's correlated table case 5 (B4);
  r12's S-in example case 6. Each follows the principle except the correlated table.
- **Case-5/case-6 consistency.** Each case-5 row is the act cases 2 and 3 give on that cell, and a
  position goes to case 6 only when no split passes; so the same knowledge never gives two acts.
  "The two acts differ" holds on every case-5 position searched (0 exceptions). Case 7's branch
  without passing splits never has a case-6 value (0), as its text says.
- **Disjointness.** "Taken in order; the first whose condition holds applies" makes cases 1 to 7 a
  partition by construction; the check computes one case on every position.
- **Case 5's worth.** With S in, each cell's act is S or dominates S on that cell; with S out, the
  not-determined row asks again. "At least as good as holding at every answer, and better at one"
  holds.
- **Stored drafts** (by hand): note 102: options 3 and 4 out, case 3 lands option 2, restart at
  A2's exit; `pick-set-or-ordered`, `pick-fixed-ports`: case 2; `pick-star-ports`: case 6 with S
  out on a part, note 109; `pick-reading`: form refusal (S has no `evidence` value);
  `lesson-refusal-cap`: case 3 with a tied class, superseded by the case-2 landing; `regime-l-
  terminal-value`: case 2 decides O1; `carrier-per-act`: case 6's tied branch. The three
  `real-box-certificates` drafts list no unseparated pair; the two with an exit record that "the
  derivation decides" (O12, O13R "at least every other option at every point"), which is case 2 if
  that option is ahead somewhere. §3's "none lists an unseparated pair" holds.
- **Note 103 R2.** Round 6 was (a) and round 7 is (b), as the status line says.

## Editorial (no change to an act on a stored case)

- **E1. Note 103 R3 is not met.** R3: "the author commits fixes to defects on the question and
  fixes to side or citation items as two separate commits", with no exception. Round 7's one
  commit carries two editorial-only changes on lines no defect fix touched: the "Undominated
  classes" sentence (r11 E3, r12 E3) and case 3's tied clause (r12 E4). Its body's ground, "no
  editorial falls on an unchanged line", is false for those two, and R3 would not exempt it if
  true. The commit cannot now be split; round 8's commit should record that round 7 mixed the two
  kinds, so M14's counts of children per defect fix can treat round 7 accordingly.
- **E2. Case 3's restart claim.** "The restart has the landed member as S, in one tied class,
  which is case 6's tied branch with S in" fails where other undominated classes remain. S = 1, 1;
  X = Y = 2, 2; Z = 3, 0; W = 0, 3: case 3 lands one of {X, Y}; the restart is case 5 (Z at f0, W
  at f1). Say "the restart runs the cases with it as S" or name the tied branch as one outcome.
- **E3. Note 109's question paragraph** ends "where no two-cell question has an act on each cell,
  with S in or out, note 111 case 7's research note holds it". Positions with no passing split and
  a case-6 value go to case 6, including the S-out positions note 109 itself takes. Its "several
  facts" follows B3.
- **E4. "On the cases"** lists `puzzle-set-standard`, which `564781a7` no longer has, and omits
  the three `real-box-certificates` drafts that have an A4; and it does not record the earlier
  tables whose case changed under round 7 (r7 T2 from 7 to 6, r8 2b from 7 to 5, the correlated
  table from 4 to 5).
- **E5. Case 5's several-splits sentence** reads first as a claim ("they give acts equal at every
  reading they share") and then as a condition ("if two give acts that are not equal"). Every
  reading lies in a cell of each split, so "they share" adds nothing. State it as a condition.

## Handed on

None. B1 to B6 change no act on a stored draft, and note 104's adopted interim stands.
