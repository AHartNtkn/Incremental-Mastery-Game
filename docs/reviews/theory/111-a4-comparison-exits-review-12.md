# Theory review 12 of note 111: A4's comparison of options and its exits (round 6, reader B)

- **Reviewer:** thread "Review note 111 round 6 (reviewer B)", reader B of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 12: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 11).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `036178f2`: round 6's defect
  commit `7352dded` (method (a) of note 103 R2, patched) followed by its side commit `036178f2`
  (R3).
- **Checked against:**
  - `docs/research-asks.md` A4 to A6 as they stood at `036178f2`; every draft under
    `docs/ask-drafts/` with an A4 (none changed since round 5);
  - CLAUDE.md rules 1, 2, 9 and 11 to 14;
  - notes 46 (§7), 68 (§5), 75, 103 (R2, R3), 104 (adopted: status line, §§5, 6), 105 (adopted:
    §3 items 1 and 2, R4 with its mechanism and residual, R7, R8 brief 5) and 107 (R1);
  - reviews 9 and 10 of note 111, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-12-check.py`](111-a4-comparison-exits-review-12-check.py)
  (same directory; reads git objects only; about 8 minutes) prints every quote below, implements
  round 6's cases on finite tables (readings over an open fact f and a measured input x; askable
  pairs and the separation test as round 6 states them; no infinite family), reruns every earlier
  table, and searches two exhaustive spaces, each with S feasible and with S excluded: S, A, B, D
  on one coordinate with values 0 to 2 over three ordered readings of a fact (1,062,882
  positions), and S, A, B, D on two coordinates with values 0 to 1 over two readings (131,072). On
  each it reports the case, case 7's residual against its gloss, case 5 against the cases run on
  each answer's readings, asks round 6 does not build, and what several askable pairs' asks land.
  I reran §2 by hand on note 102's A4 and the stored drafts, and worked N3 and the family clauses
  by hand.

## Question

Do round 6's fixes resolve reviews 9 and 10 (B1: the 4/5 overlap; both B2s: S in and S out by
one test; r9 B3: interleaving families; r10 B3: the tied switch)? Are cases 4 to 7 disjoint and
exhaustive, and is each case's condition derived, in particular "more than one askable pair" going
to case 7? Read fresh, does each position reach a route whose derivation holds there?

## Verdict

**Fail.** Five blocking findings, none with a live instance (no stored A4 lists an unseparated
pair, a frontier or a tied candidate class with S out). Four editorial items. Every earlier table
reruns to the case its review required, and cases 4 to 7 are disjoint and exhaustive as stated.
Reviews 9 and 10's findings are resolved in what they asked, but the route chosen for both B2s
opens B1 here, and the askable pair's membership clause and its several-pairs branch are chosen
rather than derived (B2, B3).

## Blocking findings

**B1. Case 5 lands, at an answer, a choice that case 6 refuses on the same readings. Dropping "C(S)
is exactly two classes" lets a third candidate, traded off with the selected class at a reading,
stay beside an askable pair. An answer then lands the selected class, while the same table with
that answer known in advance has two traded-off candidates: case 6 with S out, note 109, no
landing. Review 9's own N2 with S excluded is such a table. No live instance.**

- **What round 6 says** (check item 2).
  - Askable pair: "What else is traded off with X or Y does not matter."
  - Case 5: "With S out, each determined answer lands the selected candidate, which dominates S or
    meets the constraint S fails, and nothing remaining is ahead of it at the readings the answer
    leaves; with S in, each keeps S or lands a class at least as good as S there".
  - Why: "What else is traded off with the pair does not enter, since no answer has to rank it
    against the pair."
  - Case 6, S out: "two candidates in C(S) are traded off"; its reason: "no option is best under
    every criterion of note 105 §3 item 2 and the project has no sourced criterion". Note 109 §2
    item 3: "Which candidate is a choice the objective does not make."
  - On the cases: "N2 is case 5 whether S is dominated or excluded (… D, traded off with both,
    does not enter)".
- **N2 with S excluded** (A = (3, 3), (1, 1); B = (1, 1), (3, 3); D = (4, 0) at both readings).
  Round 6: case 5, ask A against B. With f = f0 known, C(S) is every class, so A and D (traded
  off at f0) are both candidates: case 6, S out, note 109. With f = f1 known, B and D likewise.
  So the ask's answer f0 lands A, while knowing f0 from the start holds S and sends the choice
  between A and D to note 109. With S dominated (the variant review 9 compared), D does not
  dominate S, and each known reading is case 3 landing the selected class, so that variant is
  consistent.
- **Search** (check item 2). On the two-coordinate space, 744 of 31,826 case-5 positions have an
  answer whose readings, run through the cases, give case 6 instead of landing the selected class
  or keeping S: 384 with S excluded, 120 with S dominated (a third option that also dominates S),
  240 with S in. Example with S in: S = (0, 0), (0, 1); B = (0, 1), (0, 0); D = (1, 0), (1, 0);
  A below S. The ask S against B lands B at f0. At f0 alone, B and D both dominate S and are traded
  off: case 6. On the one-coordinate space, no case-5 position fails (no trade-off is possible).
- **Why it matters.** An answer only tells which readings hold. The act after a correct answer
  should be the act the rule gives when those readings are known. Otherwise the rule makes, through
  an ask, the choice between traded-off candidates that case 6 and note 109 say the objective does
  not make. Round 5's "C(S) is exactly two classes" barred these positions. Round 6 removes the
  bar on the argument that what is traded off "does not enter", but at the answer it does enter.
- **For a pass:** derive the ask's admissibility from the cases run on each answer's readings
  (each answer's restart lands the selected class, at case 2 or 3, or keeps S), or derive why case
  6 with S out should land a class where an ask would have. Then rerun N2 (both variants), U1, U2
  and this table.

**B2. The askable pair's membership clause is chosen. With S in, the pair must include S's class.
With S out, both classes must be in C(S). An ask between two other classes can pass case 5's own
test (at each reading the selected class is at least as good as S, and nothing remaining is ahead
of it), and every answer's readings are then case 2 or 3 on the selected class. Round 6 still
sends such positions to case 7, or to case 6, and neither case's reason holds. This is review 10's
B2 at the position its fix did not reach. No live instance.**

- **What round 6 says** (check item 3). "An **askable pair** is two classes X and Y, unseparated
  over the readings, such that (S in) S's class is one of them, or (S out) both are classes of
  C(S)". Case 7's reason with no askable pair: "one cut selects between two classes only, and an
  answer could land one that another option beats at that answer."
- **Table W1** (S in; one coordinate; readings f0, f1 of an open fact). S = 1, 1; B = 2, 0;
  D = 0, 2. All three pairs are unseparated. (S, B) is not askable (D is ahead of S at f1), and
  neither is (S, D). Round 6 gives case 7. An ask on f between B and D lands B at f0 and D at f1,
  and not determined keeps S (A6). With f0 known the table is case 2 on B, and with f1 known case
  2 on D. No answer lands an option another beats, so case 7's reason does not hold.
- **Table W2** (S dominated). S = 1, 1; X = 3, 1; Y = 0, 3; Z = 1, 2. C(S) = {X, Z}, and Y does
  not dominate S. Round 6 gives case 7 (no askable pair: at f1, Y is ahead of Z). An ask between
  X and Y lands X at f0 and Y at f1, which dominate S there; each known reading is case 2.
- **Search** (check item 3). Counted: positions with exactly one such pair that has a cut on
  the ordered fact and passes item 2's check at each answer, where round 6 finds no askable pair.
  On the one-coordinate space, 10,248 go to case 7 (7,992 with S in, 2,256 with S dominated). On
  the two-coordinate space, 1,248 go to case 7 or 6 (1,056 with S in, 192 with S dominated). Of
  those 1,248, 984 go to case 6 because of a traded-off pair elsewhere, where "what else is traded
  off does not matter" should apply. Positions round 6 sends to case 7 for several askable pairs
  are B3's.
- **For a pass:** state the membership clause from the test the Why gives (at each reading the
  selected class improves on S or equals it, or S is excluded; nothing remaining ahead of it), or
  derive why S's class must be in the pair (S in) or both classes in C(S) (S dominated), and say
  it in the Why. Rerun W1, W2, U1 and U2.

**B3. "More than one askable pair" going to case 7 is not derived. Where two askable pairs' asks
are each admissible, at every reading their selected classes have nothing ahead of each other,
so they are equal there or traded off. In every such position searched, they are equal at every
reading. The asks then tie: each is at least as good as holding at every answer and better at one,
and they land equal options at each answer. That is case 3's tied argument, which round 6 uses to
land one tied member rather than hold. Case 7 instead builds no ask and keeps S. Its stated reason
("asks that can land different options at the same answer, and no source makes it") is true only
of options equal at that answer. No live instance.**

- **What round 6 says** (check item 4).
  - Case 7: "with several askable pairs, which pair to ask about is a choice among asks that can
    land different options at the same answer, and no source makes it".
  - Case 3 (Why): "With tied members, keeping S is worse than landing any member under every
    criterion …, and the members are equal under every criterion, so landing one is a best act".
  - Case 5: "So the ask is at least as good as holding at every answer, as case 3's switch is".
- **Table W3** (S in; one coordinate; readings f0 < f1 < f2 of one fact). S = 1, 1, 1; B = 2, 0,
  1; D = 2, 1, 0. All three pairs are unseparated, and (S, B) and (S, D) are both askable. Round
  6 gives case 7. Both asks have the same cut, f0 against f1 or f2: each lands its class at f0
  (B = D = 2 there) and keeps S otherwise. With f0 known, B and D are one tied class that
  dominates S: case 3, which lands one member. The two asks are the same question, and their f0
  rows land options the note itself treats as interchangeable.
- **Search** (check item 4). Positions with several askable pairs, each separated by the fact and
  each passing item 2's check of every answer: 23,790 on the one-coordinate space and 1,668 on
  the two-coordinate space. In all of them the asks' outcomes are equal at every reading, and in
  none do they differ. (The 3,120 two-coordinate positions whose asks differ somewhere all fail
  B1's check.) Sketch of why: at a reading where the asks select different classes, nothing is
  ahead of either, so they are equal or traded off. If traded off, both improve on S there, so
  that reading run alone is case 6, which is B1's failure.
- **For a pass:** derive "several askable pairs, case 7" from a governing text, or route tied asks
  as case 3 routes tied members (any one is sent, stated as one of them), keeping case 7 for asks
  that land traded-off options at some answer, if any survive B1's check. Rerun W3.

**B4. Note 111 contradicts adopted note 105 R4 and does not list the amendment. R4's mechanism
takes A5's exit "when A4's artefact lists more than one unseparated comparison", and its residual
treats "a third option unseparated from both members of a listed pair" as a defect that should
have produced the exit. Round 6 sends exactly that position, review 10's U2 (S, B, D pairwise
unseparated), to case 5 and on to A5 with one unknown. Note 111 §3 says only that "A5's exit for
a draft with several unknowns (note 105 R4) is reached only through case 7". It does not amend
R4's trigger (a count of unseparated comparisons), its residual, or A5's kept bullet ("since at
most one comparison reaches A5"). It also still says "more than two undominated classes are case
7", which U2 now contradicts. Adopting note 111 as §3 writes it leaves two live rules that give
different exits on U2. No live instance.**

- **What the texts say** (check item 5).
  - Note 105 R4 (adopted) mechanism: "When A4's artefact lists more than one unseparated
    comparison, `ask.py` takes A5's exit on entering A5, from that count".
  - Its residual: "a comparison left off it (a third option unseparated from both members of a
    listed pair) gives one unknown and no exit, which R8's readers find as D5".
  - Note 111 On the cases: "Review 10's U1 and U2 (S in) are case 5". §3: "A5's exit for a draft
    with several unknowns (note 105 R4) is reached only through case 7", and "so more than two
    undominated classes are case 7".
  - CLAUDE.md rule 11, as amended after the reviewed head: "name the one unknown for the one
    unseparated comparison (more than one stops the ask, note 105 R4)".
- **Search.** Of round 6's case-5 positions, 404,226 of 503,226 (one coordinate) and 19,862 of
  31,826 (two coordinates) list more than one unseparated comparison, so R4's mechanism exits on
  them.
- **For a pass:** have §3 list the amendment of note 105 R4's trigger (to the count note 111
  computes: askable pairs or the case), of its residual sentence, and of A5's kept-bullet reading.
  Those amendments need the decision that adopts note 111 to name them (CLAUDE.md rule 14, "Never
  leave two live versions"). Drop or correct "more than two undominated classes are case 7".

**B5. The artefact does not carry what the askable-pair test reads when a family is present. The
test reads, at each reading, whether any remaining class or part member is ahead of the selected
class. For a family, A4 records only U, closedness, and domination conditions in both directions
against outside options, not per-reading comparisons. So the tool cannot compute askable pairs
where a frontier U or a remaining unbounded part sits beside a pair. The mechanism still "counts
classes (a frontier as more than two …)", which round 5's cases used and round 6's no longer do.
A frontier can hold an askable pair. No live instance (`pick-star-ports` has no class, so no pair).**

- **What round 6 says.** Mechanism: the artefact lists "each infinite family's argument, U,
  whether it is closed, and its records against outside options in both directions, as
  conditions on its parameters"; "The tool … counts classes (a frontier as more than two unless
  two of its members are traded off), … finds the askable pairs and which variables separate each,
  and computes the case." Families: an infinite U of more than one class "is a **frontier**, which
  counts as more than two classes".
- **Example** (by hand; S in; one coordinate; readings f0, f1). S = 1, 1; a closed family X_t =
  (1 + t, 1 − t) for t in (0, 1]. Every X_t is undominated, so U is a frontier, and every pair
  (including S with each X_t) is unseparated. (S, X_1) is askable: at f0 X_1 = 2 is the most any
  member reaches, and at f1 S = 1 is ahead of every member. No (S, X_t) with t < 1 is askable,
  since X_1 is ahead of X_t at f0. So there is exactly one askable pair and the position is case 5.
  Round 5 sent it to case 7 by the count. Round 6 does not say how the tool finds this pair from
  the recorded U and domination conditions.
- **For a pass:** add to the artefact what the test reads for a family (per-reading conditions:
  which members are ahead of a given class at a reading), or derive a route for a frontier or part
  beside a pair. Then strike or restate "counts as more than two classes".

## Earlier findings (reviews 9 and 10 of note 111), one by one

| Finding | Status in round 6 | Live? |
|---|---|---|
| r9 B1, r10 B1: cases 4 and 5 overlap | Resolved. Case 5 is "facts separate and inputs do not", and case 4 its complement within one askable pair. N1 is case 4, and after measuring x each restart is case 5. Review 10's correlated table is case 4 (the input separates). The disjointness sentence is true | no |
| r9 B2: excluded S against dominated S | Resolved in what it asked: both variants of N2 are case 5 by one test. But with S excluded, a known answer of N2 is case 6, so the routing is inconsistent: B1 here | no |
| r10 B2: S in held to "exactly two classes" | Resolved for U1 and U2 (case 5; U1's restarts are case 2 at f0 and case 3 landing B at f1; U2's are case 2 and case 2). The S-in membership clause is still narrower than the test: B2 here | no |
| r9 B3: interleaving families empty the table | Resolved. Interleaving families are one family. N3 (F_n = 2n, G_n = 2n + 1) is one unbounded part whose members are all candidates: case 6 with S out, note 109. A table with a feasible option and nothing remaining is refused. Its stated reason is E3 here | no |
| r10 B3: S kept over a tied candidate class | Resolved. Case 3 lands one member, stated as one of the class, and the restart is case 6's tied branch with S in. The routing paragraph drops the tied line, and note 109 §2 item 5 names a tied class's route. Note 109's question paragraph is stale: E2 here | no |
| r9 E1: case 7's second branch | Carried by the rewrite, but the new gloss is narrower than the residual: E1 here | — |
| r9 E2, r10 E2: note 109 §2 item 3 | Resolved. Each branch has its own reason, and the unbounded part has its route (§3's narrowing, `pick-star-size-bound`) | — |
| r9 E3: note 109 §2 item 5's list of routes | Resolved: "the held case's own route", with cases 4 to 7 named | — |
| r10 E1: "an undominated feasible option" | Resolved | — |

## Checked (holds)

- **Earlier tables under round 6** (check item 0). Each matches its review: r5 2a case 7; r5 2b
  case 5; r6 B1's placement restart case 6 with S in; r6 B2 case 7; r6 B3 case 1; r7 T1 case 5;
  T2 case 7; r8 2a case 5; 2b case 7; r9 N1 case 4 (S out and S in), then case 5 after measuring;
  N2 case 5 with S dominated and with S excluded (but see B1); N3 case 6 (by hand); r10 U1 and U2
  case 5; r10 B1's correlated table case 4; note 105 review 20's S, D, E case 3 landing D.
- **Disjointness and exhaustiveness.** By the conditions, cases 4 and 5 are complements within
  "exactly one askable pair" (F and not I; I or not F), case 6 needs none, and case 7 takes
  several or none outside case 6. The search computes one case on every position. C(S) is never
  empty after case 1 (review 10's argument stands, and B3's union removes the empty table).
- **Case 5 where no third candidate is traded off.** On the one-coordinate space, every one of
  503,226 case-5 positions restarts, at each side of the cut, at case 2 or 3 on the selected class,
  or keeps S undominated.
- **Separation.** "Separates" reads as intended. Readings that agree on every variable are one
  reading, so measuring an input to a point always leaves the fact separating, and N1's restart
  is case 5. A pair that both variables separate goes to case 4, so the project's data is used
  before an ask (CLAUDE.md rule 9, note 107 R1).
- **Stored drafts under round 6** (by hand; no draft changed since round 5):
  - note 102: options 3 and 4 out, C(S) = {option 2}, case 3 lands it, and the restart stops at
    A2's exit;
  - `pick-set-or-ordered` and `pick-fixed-ports`: case 2;
  - `pick-star-ports`: no class, C(S) is the part's members, no askable pair (pairs are of
    classes), so case 6 with S out and note 109; the interim falls under "What runs"' all-dominated
    clause and is feasible;
  - `pick-reading`: form refusal;
  - `lesson-refusal-cap`: case 3 with a tied class now lands one finite bound, superseded by the
    case-2 landing after note 68 §5;
  - `regime-l-terminal-value`: case 2 decides O1;
  - `carrier-per-act`: one tied class with S in it, no pair, so case 6's tied branch.

  No stored A4 lists an unseparated pair, so §3's "no stored draft is in either position today"
  holds.
- **Note 103.** Round 5 was (b) and round 6 is (a), as the status line says (R2). The defect and
  side commits are separate, and each body lists what it carries (R3).

## Editorial (no change to an act on a stored case)

- **E1. Case 7's gloss** reads "that is, more than two undominated classes (S in) or candidate
  classes (S out), none traded off and no unbounded part". With no askable pair, case 7 also takes
  two candidate classes with an outside class or part member ahead of the selected one at some
  reading (r7 T2 and r8 2b, which reviews 7 and 8 required to be case 7), and positions with a
  remaining part none of whose members is a candidate. The search finds 4,860 and 96 such
  positions. "Otherwise" still catches them, so the gloss is narrower than the residual. Drop "that
  is" or list the branch.
- **E2. Note 109's question paragraph** says "A tied candidate class (its case 3's narrowing, or
  case 6's tied branch) restarts on a refinement of the objective". Round 6's case 3 lands a
  member instead of narrowing, and case 6's tied branch now has S in, so neither is a position
  with S out and nothing landed. Note 111's Why bullet on an open fact likewise still says "lands
  or narrows to a candidate".
- **E3. "Its records contradict each other"** (Undominated classes). Two interleaving families
  entered separately have true records. The empty table comes from the entry form (the families
  not merged), not from a contradiction. Say so.
- **E4. Case 3's tied clause** says "every member is best under every criterion" and the Why
  says "keeping S is worse than landing any member under every criterion". Other undominated
  classes that are not candidates (review 20's E) can be traded off with the members, and a weakly
  dominated S can tie a member under maximin (note 109 §2 item 1 says only "never better"). Say
  "best among the candidates and S" and "never better".

## Handed on

None. B1 to B5 change no act on a stored draft, and note 104's adopted interim stands.
