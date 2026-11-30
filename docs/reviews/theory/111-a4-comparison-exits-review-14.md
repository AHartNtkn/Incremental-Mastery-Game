# Theory review 14 of note 111: A4's comparison of options and its exits (round 7, reader B)

- **Reviewer:** thread "Review note 111 round 7 (reviewer B)", reader B of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 14: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 13).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `564781a7`, round 7's one commit
  (method (b) of note 103 R2: cases 4 to 7 rederived from "an ask's rows are the acts its answers
  leave"; editorial items carried in the same commit).
- **Checked against:**
  - `docs/research-asks.md` A4 to A6 and its 2026-11-30 banners; every draft under
    `docs/ask-drafts/` (each A4 lists `"unseparated": []`, including note 106's three
    `real-box-certificates` drafts, added since round 6);
  - CLAUDE.md rules 1, 2, 9, 11 to 14;
  - notes 46 (§7), 68 (§5), 75, 103 (R2, R3), 104 (adopted: status line, §§5, 6), 105 (adopted:
    §3 items 1 and 2, R4 with its rule, mechanism and residual, R5, R7, R8 brief 5, §7) and 107
    (R1);
  - reviews 11 and 12 of note 111 in full, finding by finding, and every table of reviews 5 to 12.
- **Method.** [`111-a4-comparison-exits-review-14-check.py`](111-a4-comparison-exits-review-14-check.py)
  (same directory; reads git objects only; about 6 minutes) implements round 7's cases 1 to 7 on
  finite tables whose readings are pairs (value of the open facts, measured input): an answer's
  act is case 2 or 3 on the readings it leaves; case 5 enumerates every two-cell split of the fact
  values and compares the passing splits' acts reading by reading; case 6 runs each single value.
  It reruns every table of reviews 5 to 12 and searches three exhaustive spaces, each with S
  feasible and S excluded: S, A, B, D on one coordinate, values 0 to 2, three fact values
  (1,062,882 positions); S, A, B, D on two coordinates, values 0 to 1, two fact values (131,072);
  S, A, B on two coordinates, values 0 to 1, three fact values (524,288). No infinite family is
  modelled; N3, the frontier example of review 12 B5 and the stored drafts I worked by hand.

## Question

Does round 7 resolve reviews 11 and 12? Is the rederived case 5 the principle it states (the
same knowledge gives the same act, so case 6 and case 5 agree)? Is the rule consistent with note
105 R4, or does it amend R4 explicitly and completely? Are families covered? Read fresh, are there
overlaps, gaps or inconsistencies? Does carrying the editorial items in the defect commit comply
with note 103 R3?

## Verdict

**Fail.** Four blocking findings, none with a live instance (no stored A4 has an open fact that
reaches case 5). Six editorial items, the first of which is the R3 question. The principle holds
where it is applied: in every searched case-5 position, each cell's act is what the whole rule
gives on that cell's readings, and the two acts always differ, so a case-5 answer never lands a
choice that case 6 refuses on the same readings (r11 B1, r12 B1 resolved). Every table of reviews
9 to 12 that round 7 names reruns to the case it states. The four blocking findings are where the
principle stops short: when several splits pass and disagree, round 7 holds even where one ask
dominates the other and holding (B1); case 4's new test misses an input that moves with the fact,
which review 10 B1 required to be measured (B2); R4's rule sentence is not in §3's amendment
list (B3); and the split set the tool enumerates, and the family records it reads on a cell of
several values, are not fixed by the text (B4).

## Blocking findings

**B1. Several passing splits that disagree go to case 7, which keeps S, even where one split's
ask is at least as good as the other's at every reading and better at one. Holding is then
dominated by both asks, and choosing between the asks needs no convention. No live instance.**

- **What round 7 says** (check item 3). Case 5: "Where several splits pass, they give acts equal
  at every reading they share, and any one is built, stated as one of them; if two give acts that
  are not equal at a shared reading, case 7 holds the position instead." Case 7: "Where S is
  undominated and feasible, it runs, as A6 would have it." Why, case 5: "So the ask is at least as
  good as holding at every answer, and better at one". Why, "Dropping a dominated option": "A
  strictly dominated act is rejected by every criterion Milnor compares".
- **Table Q1** (S in; one coordinate; fact values f0 < f1 < f2; check item 2). S = 0, 1, 0;
  A = 2, 0, −1; K = 1, 1.5, −1; B = −1, 2, 2. All options undominated, S in. Two splits pass:
  - {f0} | {f1, f2}: case 2 lands A at f0, case 2 lands B on {f1, f2}; outcome 2, 2, 2;
  - {f0, f1} | {f2}: on {f0, f1} S is dominated by K alone among undominated options (A does not
    dominate S there), so case 3 lands K; case 2 lands B at f2; outcome 1, 1.5, 2.
  The acts differ at f0 and f1, so round 7 gives case 7 and S runs (0, 1, 0). The first ask
  dominates the second at every reading and dominates holding; at each reading it lands the
  option best there. Round 7 refuses an ask its own Why would send, and keeps an act both asks
  dominate.
- **Search** (check item 1). Disagreeing splits (case 7): 9,930 positions in the one-coordinate
  space, of which 9,828 have one split's outcome dominating another's at every reading and 102
  have outcomes traded off; in the S, A, B two-coordinate space, 2,856, of which 2,664 dominate
  and 192 are traded off. With two fact values there is one split, so none.
- **The traded-off remainder.** Where the passing asks' outcomes are traded off, holding is still
  dominated by each ask. That is the structure of case 6 with S out (candidates traded off, the
  held act dominated by each), not what case 7's reason describes ("what is missing is a question
  with more than two cells, several facts asked together, or a measurement"): two two-cell
  questions exist there, and one unknown carries either.
- **For a pass:** compare the passing splits' outcomes reading by reading as A4 compares options
  (drop dominated asks, merge equal ones); build the ask when one class remains; derive the route
  where asks are traded off (the case-6 reason, with holding named as dominated, or a stated
  argument for case 7), and keep case 7's "Then" sentence true. Rerun Q1 and W3 (review 12).

**B2. Case 4's test misses an input that moves with the fact, so a flip the project can measure
is asked instead. Review 10 B1 required such a pair to go to case 4, and round 6 did; round 7
does not. No live instance.**

- **What round 7 says.** Case 4: "A measured input still ranges and matters (two readings that
  differ only in it compare some two remaining options differently), and the project can measure
  it." Why: "the project's own data comes before an ask (CLAUDE.md rule 2 …; note 107 R1 measures
  t_p rather than asking)". Terms: a reading gives a value to each open fact and measured input;
  nothing requires the readings to be a product.
- **Review 10's correlated table** (check item 0). Readings (f0, x0), (f1, x1); S = (0, 0) at
  both; A = (0, 0), (0, 1); B = (0, 1), (0, 0). No two readings differ only in x, so x does not
  "matter" by case 4's test, and round 7 gives case 5 (ask the fact: B at f0, A at f1) even with x
  measurable. Measuring x fixes the reading and decides the pair from the project's own data.
  Review 10 B1: "with 'both' going to case 4 (measure first, then restart)"; round 6's case 4
  ("either the measured inputs separate it") took it.
- **Why it matters.** The ask carries to the researchers a question the project's data answers,
  against rule 2's order and note 107 R1, which the note itself cites as case 4's ground.
- **For a pass:** state "matters" so that a measurement that would narrow the readings and change
  a case or an act counts, whatever else moves with the input (for example: the readings at some
  value of the input, run through the cases, give a different case or act from the readings over
  its range). Rerun review 10's correlated table and review 11's B2 example.

**B3. Note 105 R4's rule paragraph still stops the construction where case 5 now asks, and §3
does not list it. §3 amends R4's mechanism trigger, its residual and A5's bullet, but R4's rule
reads "Where A4 leaves more than one comparison unseparated, the construction stops at A5's
exit", and note 105 §7 and R7 repeat it. Adopting note 111 as §3 writes it leaves that sentence
live against review 10's U2 (three pairwise-unseparated options, case 5). This is review 12 B4's
position, not fully reached. No live instance.**

- **What the texts say** (check item 3).
  - Note 105 R4, rule: "An ask has **one unknown**. … Where A4 leaves more than one comparison
    unseparated, the construction stops at A5's exit: rows of several unknowns can select
    different options and land on a beaten one …"
  - Note 105 §7 (on note 111): "It does limit an ask to one unknown (R4), so a draft that A4
    leaves with more than one unseparated comparison stops at A5's exit and waits on note 111."
  - Note 105 R7's list of exits: "A5's, for more than one unseparated comparison (R4)".
  - Note 111 §3 amends "its mechanism's trigger", "its residual sentence" and "A5's kept bullet",
    and says R7's list "gains cases 1, 2, 3, 4, 6 and 7"; it does not remove R7's A5 entry or
    amend R4's rule sentence or §7's.
  - `procedure/ask.py` lines 449 to 453 still take A5's exit from the count of unseparated
    comparisons; §3's "A4 parser takes §2's artefact" covers the parser, not that exit.
- **For a pass:** add R4's rule sentence, note 105 §7's sentence and R7's A5 entry to §3's
  amendment list, with their replacement text (CLAUDE.md, "Repo conventions": never two live
  versions; rule 14).

**B4. The text does not fix what the tool reads on a cell of several fact values: neither which
splits it enumerates, nor a family's comparisons on such a cell. Both change the case computed.
No live instance.**

- **Which splits.** "A **two-cell split** of the open facts' values is what one unknown can carry
  (note 105 R4): a quantity's two sides of a cut, or a proposition and its negation." For a fact
  that is a quantity, it can be read as cuts only (R4's quantity unknown) or as any set of values
  (an indicator whose P is "f is in this set"). The two readings give different cases (check item
  1): in the one-coordinate space, 77,700 positions are case 5 under "any set" and case 7 under
  "cuts", 21,816 are case 5 against 6, and 6,504 case 7 against 5; in the S, A, B space, 26,670,
  8,122 and 1,904. Example: S = A = 0, 0, 0; B = 0, 1, 0; D = 1, 0, 1: the split {f0, f2} | {f1}
  (D, then B) passes, and no cut passes.
- **Family records on a cell.** The mechanism records each family's comparisons with outside
  options "each stated at every value of the open facts where it differs (so that cases 2 and 3
  can be run on the readings an answer leaves)". A record lists which members dominate the option
  and which it dominates at each value, not ties or trade-offs. On a cell of two values, a member
  dominates the option when it is at least as good at both and ahead at one, which those records
  do not determine. Example (two coordinates; values f0, f1 in one cell): members X_n = (1, 1) at
  f0 against S = (1, 1) (tied), or X_n = (2, 0) against S = (1, 1) (traded off), have the same
  record at f0 (no domination either way) and the same at f1 (every member dominates S there),
  yet over the cell they dominate S in the first table and are traded off with it in the second.
  A family's U on the cell (and whether a frontier stays one there) is likewise not the union of
  its per-value U. With a fact of two values every cell is one value and the records suffice
  (review 12 B5's frontier example is case 5 from them: X_1 at f0, S at f1).
- **For a pass:** say which splits the tool enumerates (and why, from R4), and record a family's
  comparisons, U and closedness on each cell the enumeration forms (or a per-value form from which
  they follow, such as "at least as good" and "ahead" separately). Rerun the example above.

## Earlier findings (reviews 11 and 12), one by one

| Finding | Status in round 7 | Live? |
|---|---|---|
| r11 B1, r12 B1: case 5 lands a choice case 6 refuses on the same readings | Resolved. Each cell's act is cases 2 or 3 on its readings; in every case-5 position searched (704,054), each cell's act equals what the whole rule gives on that cell, and no case-5 answer lands at a reading set the rule would hold. V1, X1 and N2 with S excluded are case 6 | no |
| r11 B2: case 4 holds where the facts decide and the input cannot be measured | Resolved: an unmeasurable input keeps its range and cases 5 to 7 run; the B2 example is case 5. The new test of "matters" opens B2 here | no |
| r11 B3, r12 B3: several asks to case 7 not derived | Resolved where the asks agree (W1 of r11, W3 of r12: case 5, one built). Not where they disagree: B1 here | no |
| r12 B2: membership clause chosen | Resolved: no pair or membership enters; W1 and W2 of r12 are case 5 | no |
| r12 B4: R4 contradicted, amendment not listed | Mechanism, residual, A5 bullet, research-asks and CLAUDE.md rule 11 listed. R4's rule sentence, note 105 §7 and R7's A5 entry are not: B3 here | no |
| r12 B5: artefact lacks what the test reads for a family | Per-value records added. They do not determine a cell of several values: B4 here | no |
| r11 E1, r12 E1: case 7's gloss | Rewritten; the new gloss has its own gap (E2 here) | — |
| r11 E2, r12 E2: note 109's stale question paragraph | Rewritten; see E5 | — |
| r11 E3, r12 E3: "records contradict" | Resolved ("or two interleaving families were entered separately"), and §3's "more than two classes are case 7" is gone | — |
| r12 E4: case 3's "every criterion" | Resolved ("best among the candidates and S", "never better") | — |

## Checked (holds)

- **Tables of reviews 5 to 12 under round 7** (check item 0). Named by the note and as it states:
  r5 2a case 5 (D, then B); r9 N1 case 4 with m measurable, case 7 without, case 5 after measuring;
  N2 case 5 (S dominated) and case 6 (S excluded); r10 U1, U2 case 5; note 105 review 20's S, D, E
  case 3, restart case 6; r11 V1, X1 case 6; r11 W1 case 5 ({f0, f1} | {f2}); r11 B2 example case
  5; r12 W1, W2 case 5; r12 W3 case 5 ({f0} | {f1, f2}). Not named: r5 2b case 5; r6 B1 restart
  case 6; r6 B2 case 7 (three acts, no two-cell split); r6 B3 case 1; r7 T1 case 5; r8 2a case 5;
  r12 B1's S-in table case 6; and two that change from what reviews 7, 8 and 10 required: r7 T2
  (required 7) is case 6, since at f0 D and E both dominate S and are traded off; r8 2b (required
  7) is case 5, D at r1 by case 2 and B at r2 by case 3. Both changes follow the principle (each
  is what the rule gives with the answer known); only review 10's correlated table moves against
  a requirement that still holds (B2).
- **The principle in case 5** (check item 1). Across the three spaces, no case-5 split has the
  same act on both cells, and no cell's act differs from the whole rule on its readings. Case 5
  and case 6 agree: an answer lands only where the rule would land with that answer known; a
  finer value can still be a case-6 position inside a passing cell, as case 3 already lands over
  readings that a finer answer would hold (review 20's S, D, E), which is the rule's own reading of
  "the readings it leaves".
- **Disjointness.** Cases are taken in order and the first applies, so overlap is not possible;
  every searched position gets one case. C(S) is not empty after case 1.
- **Families.** N3 by hand: the union is one unbounded part, S dominated, its members candidates,
  no cell has an act, case 6 with S out, note 109. Review 12 B5's frontier example (S = 1, 1;
  X_t = (1 + t, 1 − t)) is case 5 from per-value records (two fact values). `pick-star-ports` has
  no open fact: case 6 on the whole table, S out on a part. A cell's act never lands past a part
  member that is a candidate (case 3's condition).
- **Stored drafts** (by hand; no open fact reaches case 5 in any): note 102: case 3, restart at
  A2's exit; `pick-set-or-ordered`, `pick-fixed-ports`: case 2; `pick-star-ports`: case 6 with S
  out, note 109, the interim under "What runs"; `pick-reading`: form refusal; `lesson-refusal-cap`:
  case 3 with a tied class, superseded by the case-2 landing; `regime-l-terminal-value`: case 2 on
  O1; `carrier-per-act`: case 6's tied branch. Note 106's `real-box-certificates-4` (live) and
  `-3` (its record): one option at least as good as every other at every point by their own
  evaluations ("at least every other option at every point and family"), case 2, as their stored
  exit says; `real-box-certificates` is round 2's record, not live. §3's "no stored draft is in
  either position today" holds.
- **Note 103 R2.** Round 6 was (a), round 7 is (b), as the status line says.

## Editorial (no change to an act on a stored case)

- **E1. R3: two side fixes are in the defect commit.** R3: "the author commits fixes to defects on
  the question and fixes to side or citation items as two separate commits." The commit body says
  the editorials are carried "on the rewritten lines … since no editorial falls on an unchanged
  line". Two lines changed only for editorial items: "Undominated classes" (r11 E3, r12 E3: "as …
  separately do" to "or … were entered separately"; no defect fix touches it) and case 3's tied
  clause (r12 E4; round 7 changes nothing else in case 3). The rest (case 7's gloss, note 109's
  question paragraph, the tables, the frontier definition, §3's "more than two classes") are on
  text the defect fix rewrote or removed, which is round 6's accepted practice. So the commit does
  not comply with R3 for those two items. It cannot be split after the fact; M14's count of
  children for round 7's defect fixes should leave those two lines out, and the next round keeps
  side fixes in their own commit.
- **E2. Case 7's "Then" sentence.** "Then each value of the facts either has an act, or is
  undecided only across a measured input the project cannot measure" is false in its second
  branch: 6,750 (one coordinate) and 1,512 (S, A, B) disagreeing positions have a case-6 value.
  "Several facts asked together" contradicts R4 ("Several facts about one setting are one
  indicator whose P conjoins them"), and a split over joint values already is such an indicator.
  "Cannot measure" omits "or a measurement leaves it in range", which case 4 sends here too.
- **E3. Case 5's "the two acts differ" argument.** "Every option undominated over all readings
  would be at most X at every reading" is false where X lands by case 3 on both cells: an option
  that is not a candidate (review 20's E against D) can be traded off with X. The conclusion
  holds (over all readings S is dominated by X, and every option dominating S is dominated by or
  tied with X), and the search finds no case-5 split with one act, so only the intermediate claim
  needs restating. "At every reading they share" reads as if a reading could be outside a split;
  every reading lies in one cell of each split.
- **E4. "On the cases" does not name r7 T2 and r8 2b**, whose case changes from what reviews 7, 8
  and 10 required (7 to 6, 7 to 5), with the reason; nor note 106's `real-box-certificates`
  drafts (case 2), which the stored-draft list should carry.
- **E5. Note 109's scope sentences.** "Where no two-cell question has an act on each cell, with S
  in or out, note 111 case 7's research note holds it" covers case 6 positions too, including the
  ones the paragraph before sends to note 109. The question paragraph's case-7 list ("more than
  two cells, several facts or an unmeasurable input") omits disagreeing splits and repeats
  "several facts" (E2).
- **E6. "When S is out and nothing is landed"** lists case 7's route as "a source, a measurement
  or a narrower question", while case 7's body also says it holds "the question of asking with
  more than two cells"; say it once, the same way.

## Handed on

None. B1 to B4 change no act on a stored draft, and note 104's adopted interim stands.
