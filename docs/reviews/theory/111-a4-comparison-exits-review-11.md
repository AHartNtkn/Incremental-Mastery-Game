# Theory review 11 of note 111: A4's comparison of options and its exits (round 6, reader A)

- **Reviewer:** thread "Review note 111 round 6 (reviewer A)", reader A of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 11: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 12).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `036178f2`: round 6's defect
  commit `7352dded` (method (a) of note 103 R2) followed by its side commit `036178f2` (R3).
- **Checked against:**
  - `docs/research-asks.md` A4 (its three exits as written) to A6; every draft under
    `docs/ask-drafts/` (none changed since round 5; each A4 lists `"unseparated": []`);
  - CLAUDE.md rules 1, 2 ("measure the inputs, derive what can be derived (A4), send the rest as
    asks, apply each answer by its outcome table"), 9 and 11 to 14;
  - notes 46 (§7), 68 (§5), 75, 103 (R2, R3), 104 (adopted: status line, §§5, 6), 105 (adopted:
    §3 items 1 and 2, R4, R7, R8 brief 5) and 107 (R1);
  - reviews 9 and 10 of note 111 in full, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-11-check.py`](111-a4-comparison-exits-review-11-check.py)
  (same directory; reads git objects only; about three minutes) prints every quote below,
  implements round 6's cases on finite tables whose readings are pairs (open fact f, measured
  input m), reports every case among 4 to 7 whose condition holds, reruns the tables of reviews 5
  to 10, and runs exhaustive (S, B, D; two coordinates, values 0 to 2, two readings of f, S
  feasible or excluded: 1,062,882 positions) and random searches. Its new test is the one case 5's
  Why claims ("at least as good as holding at every answer, as case 3's switch is"): for each
  value of the fact, compare the row the ask gives with what round 6 itself computes on the
  readings that answer leaves. No infinite family is modelled; I worked N3 and the stored drafts
  by hand.

## Question

Are reviews 9 and 10's findings resolved as the governing texts require? Are cases 4 to 7
disjoint and exhaustive? Is "several askable pairs go to case 7" derived? Read fresh, does each
position reach a route whose derivation holds there?

## Verdict

**Fail.** Three blocking findings, none with a live instance (every stored A4 lists no
unseparated pair). Three editorial items. Every finding of reviews 9 and 10 is resolved in what
it asked, and every earlier table reruns to the case those reviews required; cases 4 to 7 are now
disjoint and exhaustive by construction and by search. B1 is in the askable-pair test: it lands
a class past a traded-off candidate that the note's own case 6 and note 109 refuse to choose
against. Its S-dominated form was already in round 5's S-out test (reviews 9 and 10 checked case
5's restart only on tables with no third option); round 6 extends it to S in and S excluded. B2 is
new in case 4's split. B3 answers the brief's question: the several-pairs rule is not derived.

## Blocking findings

**B1. The askable-pair test lets case 5 land a class past a candidate it is traded off with. At an
answer where the selected class X dominates S (or meets the row S fails), another remaining
option D can also dominate S there while traded off with X; "nothing remaining is ahead of the
selected one" does not exclude it. Case 5 then lands X, while round 6 on the readings that answer
leaves (the same information, known before the ask) computes case 6 with S out and C(S) = {X, D}:
note 109's position, where "which candidate is a choice the objective does not make". The same
knowledge gives two acts, and case 5 makes the choice note 109 §2 item 3 and case 6 say no
criterion makes. No live instance.**

- **What round 6 says** (check items 2, 7).
  - Askable pair: "at each reading, nothing remaining (no other class, no part member) is ahead of
    the **selected** one there … What else is traded off with X or Y does not matter."
  - Case 5: "With S out, each determined answer lands the selected candidate … and nothing
    remaining is ahead of it at the readings the answer leaves; with S in, each keeps S or lands a
    class at least as good as S there … So the ask is at least as good as holding at every answer,
    as case 3's switch is".
  - Why: "What else is traded off with the pair does not enter, since no answer has to rank it
    against the pair."
  - Case 6 (S out): "two candidates in C(S) are traded off … no option is best under every
    criterion of note 105 §3 item 2 and the project has no sourced criterion". Note 109 §2 item 3:
    "Which candidate is a choice the objective does not make."
  - On the cases: "N2 is case 5 whether S is dominated or excluded (A and B are the one askable
    pair; D, traded off with both, does not enter)".
- **Table V1** (S in; two coordinates; readings f0, f1 of an open fact). S = (2, 2), (1, 1);
  B = (1, 1), (2, 2); D = (3, 0), (3, 1.5). S–B unseparated, S–D and B–D traded off; (S, B) is the
  one askable pair: case 5. Answer f1 lands B. Round 6 on f1 alone: S is dominated by B and by D,
  B and D are traded off: case 6 with S out, note 109, S held. Round 5 sent V1 to case 6.
- **Review 9's N2 with S excluded** (the note's own example). Answer r1 lands A; round 6 on r1
  alone: C(S) = {A, D}, traded off: case 6, note 109. With S dominated, N2 is consistent (r1 alone
  is case 3 on A).
- **Table X1** (S dominated; the form round 5 already had). S = (1, 1) at both readings;
  A = (3, 3), (2, 2); B = (2, 2), (3, 3); D = (4, 2), (0, 0). D is unseparated with S, so not a
  candidate; C(S) = {A, B}, askable: case 5. Answer f0 lands A; on f0 alone D dominates S and is
  traded off with A: case 6, note 109.
- **Search.** Positions whose case-5 row differs from round 6 on the answer's readings: random
  four-option tables (values 0 to 3), S excluded 11,200 of 30,938 case-5 positions, S dominated
  537 of 2,169, S in 2,140 of 24,182; exhaustive three-option tables, S in 5,888 of 129,986 (with
  S out and only two other options a third candidate cannot exist, so 0). Reviews 9 and 10's
  "restart is case 2 or 3 on the selected candidate" checks ran only on S, A, B tables.
- **Why it matters.** Either landing X at that answer is right, and then note 109's hold over
  the same table (and case 6's S-out branch) is wrong, or the hold is right and case 5 lands
  without a source what CLAUDE.md rule 1 and note 105 §3 item 2 require a source for. The note
  cannot keep both. The Why's "no answer has to rank it against the pair" is false at such an
  answer: landing X instead of D, both candidates there, is the ranking.
- **For a pass:** state the test case 5's own argument needs, per answer: at each value of the
  separating fact, the readings it leaves have S kept (S in and not out there) or exactly one
  candidate class there (case 2 or 3 on the selected class); or derive why an answer may land
  past a traded-off candidate that A4 would not land past with the answer known, and carry that
  into case 6 and note 109. Rerun V1, X1, N2 and the tables of reviews 5 to 10.

**B2. Case 4 holds an ask that the open facts already decide. Its condition ("either the measured
inputs separate it or the open facts do not") includes pairs that both variables separate; there
case 4 measures, and "if the project cannot measure it … the decision stays where it is". But
the fact separates the pair, so an ask on it selects a class at every answer whatever the
input's value (case 5's argument verbatim). CLAUDE.md rule 2 orders "measure the inputs …, send
the rest as asks": measuring first is derived, holding when measurement is impossible is not.
No live instance.**

- **What round 6 says** (check item 3). Case 4: "Exactly one askable pair, and either the
  measured inputs separate it or the open facts do not … If the project cannot measure it, or a
  measurement leaves the range across the flip, the decision stays where it is". Separation: "an
  answer giving its value then selects one of them".
- **Example** (one coordinate; readings over {f0, f1} × {m0, m1}; printed by the check). S ahead
  of A only at (f0, m0), A ahead only at (f1, m1), equal elsewhere. Both variables separate the
  pair: answer f0 keeps S, f1 lands A, at every value of m. In 100,000 random one-coordinate tables
  over the product readings, 3,102 are case 4 with both variables separating.
- **For a pass:** where the open facts separate the pair and the input cannot be measured (or a
  measurement leaves the flip in range), go on to case 5; or derive why a pair the facts
  separate must wait for a measurement. Keep the disjointness sentence true.

**B3. "Several askable pairs go to case 7" is not derived, and neither is case 7's "with none"
reason in general. The stated reason is "which pair to ask about is a choice among asks that can
land different options at the same answer, and no source makes it". Where the classes the pairs
select are equal at every answer's readings, the choice among them is one the objective is
indifferent to, which is the ground on which case 3 lands one tied member ("the landing is a best
act whichever member it is"). And where no askable pair exists, the fact can still give every
answer one act that round 6 itself computes on that answer's readings. No live instance.**

- **What round 6 says** (check items 4, 6). Case 7: "more than one askable pair; or no askable
  pair and none of case 6's positions … with several askable pairs, which pair to ask about is a
  choice among asks that can land different options at the same answer, and no source makes it;
  with none, one cut selects between two classes only, and an answer could land one that another
  option beats at that answer". Case 3: "every member is best under every criterion … so the
  landing is a best act whichever member it is".
- **Table W1** (S in; one coordinate; readings f0, f1, f2). S = 3, 3, 0; B = 2, 1, 5; D = 1, 2, 5.
  All three pairs unseparated; (S, B) and (S, D) are both askable: case 7. At f0 and f1 both asks
  keep S; at f2 one lands B and the other D, which are equal there (5 and 5). Round 6 on f2 alone:
  case 3 with the tied class {B, D}, landing one. So an ask on f keeps S or lands a best act at
  every answer, and the pair chosen changes nothing the objective ranks. Exhaustively (S, B, D),
  1,728 of the 10,240 several-pair positions are of this kind; in the other 8,512 the selected
  classes are traded off at some answer, where the reason holds (and B1's test would refuse).
- **The "with none" branch.** Review 5's table 2a (one coordinate; S = 0, 0; A = 2, 1; B = 1, 2;
  D = 3, −1), S dominated: case 7. Round 6 on r1 alone is case 2 landing D (D = 3 is the unique
  best), on r2 alone case 2 landing B. One cut on the fact, two classes, and no answer lands an
  option another beats there, so the stated reason does not hold; the test that refuses it is that
  D is outside C(S) over both readings, which is not the test the reason gives. Review 5 called
  holding right there on the reading that an answer "r1" would land A; it would not if the row
  were what A4 computes at r1. Exhaustively, 4,466 of 12,978 case-7 positions and 82,848 of
  413,119 case-6 positions have an act at every answer by that computation, with the acts
  differing between answers (for example, S in and traded off with D overall, D dominating S at
  f0: the ask lands D at f0 and keeps S at f1).
- **For a pass:** derive the several-pairs and no-pair routes from the per-answer test of B1's
  pass (each answer's row is the act A4 computes on the readings it leaves, ask when every row
  has one, case 7 or 6 only where some answer has none), or state the source that makes an ask
  depend on a pair rather than on what the answer leaves, and say why case 3's tied argument does
  not carry to W1. Rerun W1, 2a and the tables of reviews 5 to 10.

## Earlier findings (reviews 9 and 10), one by one

| Finding | Status in round 6 | Live? |
|---|---|---|
| r9 B1, r10 B1: cases 4 and 5 overlap on "both" | Resolved as a partition: case 5 needs the facts to separate and the inputs not to; case 4 takes the rest, so the two are complements given one askable pair. N1 is case 4, and after measuring m it is case 5 at each value. The split has a new gap where both variables separate (B2) | no |
| r9 B2: S excluded and S dominated routed differently | Resolved in what it asked: one test for S out, N2 is case 5 in both variants. The common test is too loose: N2 excluded lands past D, which A4 at the answer would not (B1) | no |
| r10 B2: S in held to "exactly two classes" | Resolved: S in uses the same askable-pair test; U1 and U2 are case 5 and their rows agree with A4 on each answer. V1 shows the S-in form of B1 | no |
| r9 B3: interleaving families drop everything | Resolved: interleaving families are one family (N3 by hand: the union 2, 3, 4, … has U empty, one unbounded part, S dominated, C(S) its members, case 6), and a table with a feasible option and nothing remaining is a form refusal. Merging applies transitively: three families on one coordinate interleave pairwise | no |
| r10 B3: tied candidate class kept S | Resolved: case 3 lands one tied member, recorded as one of the class; the restart is case 6's tied branch with S in. The derivation (every member best under every criterion) holds, and note 109 §2 item 5's "restart switches nothing" still holds | no |
| r9 E1: case 7's second branch | Rewritten as the residual of the askable-pair test. Its "that is" gloss is narrower than the residual (E1 here) | — |
| r9 E2, r10 E2: note 109 §2 item 3 | Resolved: each branch has its own reason; the part's route is §3's narrowing via `pick-star-size-bound` | — |
| r9 E3: note 109 §2 item 5's routes | Resolved: "the held case's own route", each case named | — |
| r10 E1: "undominated feasible option" | Resolved in "What runs" | — |

## Checked (holds)

- **Earlier tables under round 6** (check item 0): r5 2a case 7, 2b case 5; r6 B1 case 6, all
  excluded case 1; r6 B2 case 7; r7 T1 case 5, T2 case 7; r8 2a case 5, 2b case 7; review 20's S,
  D, E case 3, restart case 6 with D running; r9 N1 case 4, then case 5 after measuring; N2 case 5
  (both variants; B1 for the excluded one); r10 U1 and U2 case 5, as the note says. Each is what
  reviews 5 to 10 required. Rows against A4 on each answer agree for 2b, T1, 2a (r8), N2
  dominated, U1 and U2.
- **Disjointness and exhaustiveness.** Cases 4 and 5 need exactly one askable pair and split it by
  a condition and its negation; case 6 needs none; case 7 takes several, or none outside case 6.
  The check finds exactly one case for every position (1,062,882 exhaustive; 60,000 random with up
  to five options and product readings).
- **Stored drafts** (by hand, round 6's changes are to cases 3 to 7): note 102: options 3 and 4
  out, C(S) = {option 2}, case 3 lands it, the restart stops at A2's exit; `pick-set-or-ordered`
  and `pick-fixed-ports`: case 2; `pick-star-ports`: case 6 with S out on a part, note 109, the
  interim feasible under "What runs"; `pick-reading`: form refusal; `lesson-refusal-cap`: case 3
  with a tied class lands one finite bound, superseded by the case-2 landing after note 68 §5;
  `regime-l-terminal-value`: O0 fails `discount`, case 2 decides O1; `carrier-per-act`: case 6's
  tied branch with S in. None has an askable pair, so B1 to B3 reach none, and §3's "no stored
  draft is in either position today" holds.
- **Note 103.** Round 5 was method (b), round 6 is (a), as the status line says (R2). The defect
  commit carries the defect fixes and names r9 E1 as carried on rewritten lines; the side commit
  carries r9 E2, E3 and r10 E1, E2, each listed (R3).

## Editorial (no change to an act on a stored case)

- **E1. Case 7's gloss.** "That is, more than two undominated classes (S in) or candidate classes
  (S out), none traded off and no unbounded part" omits the S-out position with two candidate
  classes and an outside option ahead of the selected one (r5 2a, r7 T2, r8 2b, all case 7 by the
  check). Case 7 takes the residual, so no act changes; drop "that is" or add that position.
- **E2. Note 109's question paragraph is stale.** "A tied candidate class (its case 3's narrowing,
  or case 6's tied branch)": case 3 now lands a member, so only case 6's tied branch restarts on a
  refinement. "More than two classes or an outside class that could beat a candidate to its case
  7's research note" omits several askable pairs.
- **E3. Two side sentences in note 111.** §3: "so more than two undominated classes are case 7";
  round 6 sends U2 (three classes, S in) to case 5 and three classes with a traded-off pair to
  case 6. And "its records contradict each other, as two interleaving families entered separately
  do": separately entered interleaving families' records can each be true; what fails is entering
  them as two families. Say "its records contradict each other, or interleaving families were
  entered separately".

## Handed on

None. B1 to B3 change no act on a stored draft, and note 104's adopted interim stands ((H)'s
clause is feasible and placed under "What runs"' all-dominated clause).
