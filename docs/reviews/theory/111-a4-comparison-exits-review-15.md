# Theory review 15 of note 111: A4's comparison of options and its exits (round 8, reader A)

- **Reviewer:** thread "Review note 111 round 8 (reviewer A)", reader A of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 15: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 16).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `6d87bb7c`: round 8's defect commit
  `99b2931e` (method (a) of note 103 R2) and its side commit `6d87bb7c` (note 103 R3).
- **Checked against:**
  - `docs/research-asks.md` A4 to A6 and their 2026-11-30 banners; every draft under
    `docs/ask-drafts/` at `6d87bb7c`; `procedure/ask.py` (its docstring, A4, A5 and A6 branches) and
    `procedure/tests/test_ask.py`; `procedure/kernel.json`, `procedure/owners.json`;
  - CLAUDE.md rules 1, 2, 9, 11 to 14 and "Repo conventions"; `docs/workflow-correction.md`'s
    procedure (steps 1 to 8);
  - notes 103 (R2, R3), 104 (adopted: §5), 105 (adopted: §3 items 1 and 2, R4 rule, mechanism and
    residual, R5 (c), R6, R7, R8 brief 5, §7), 107 (R1), and the decision adopting note 105
    ("Research asks meet note 105's usability rules (R1-R5, R7, R8)");
  - reviews 13 and 14 of note 111 in full, finding by finding, and the tables of reviews 5 to 14.
- **Method.** [`111-a4-comparison-exits-review-15-check.py`](111-a4-comparison-exits-review-15-check.py)
  (same directory; reads git objects only; about a minute) implements round 8's cases on finite
  tables: readings (region, measured input); exclusions per region; cases 2 and 3 over the
  options feasible on all the readings in question, with "holds against" for the rest; every
  bipartition of the regions as a split; passing splits' outcomes compared reading by reading,
  dominated ones dropped, equal ones merged; case 4's "matters" on every set of regions at each
  input value. It reruns every table of reviews 5 to 14, searches an exhaustive space (S, B, D;
  one coordinate, values 0 to 2; three regions; S feasible or excluded: 39,366 positions) and a
  random one (200,000 positions: three or four options, two coordinates, values 0 to 2, three
  regions, half with exclusions per region), and prints every quote below. No infinite family is
  modelled; B3's family example and the stored drafts I worked by hand.

## Question

Do round 8's changes resolve reviews 13 and 14? Rerun every table of reviews 5 to 14. Are there
overlaps, gaps, or positions where the same knowledge gives a different act? Are §3's amendments
complete and consistent with note 105's text, and does a change to `ask.py` follow that needs a
rule-14 tool review? Read fresh, does the rule hold?

## Verdict

**Fail.** Four blocking findings, none with a live instance (no stored A4 has an open fact or a
measured input that ranges). Six editorial items. What round 8 set out to do holds where it
applies: every table of reviews 5 to 14 reruns to the case the note states; a case-5 cell's act is
always what the whole rule gives on that cell (0 exceptions in 239,366 positions); case 6's claim
that each traded-off ask beats holding with S in, and case 7's first-branch "then", hold
everywhere searched (0 exceptions); stating a region as two regions with the same table never
changes the case (0 of 1,458). Reviews 13 and 14's findings are resolved in what they asked,
except their §3 item (B4 here, partly) and the family records, which now cover every set of
regions but not the reading sets case 4 reads (B3). The new findings: case 6 and case 7 hold
where an ask whose one cell lands and whose other cell keeps S beats holding at every reading
(B1); "regions" as defined cannot hold a quantity on which an option's value depends (B2); and
§3 leaves `ask.py`'s A5 and A6, note 105 R4's mechanism and R5 (c) contradicting case 5 (B4).

## Blocking findings

**B1. Cases 6 and 7 hold where a two-cell ask beats holding at every reading. A split passes only
when both cells land an act (case 2 or 3). But a cell where S is in and the cases give no act
has an act the rule itself gives with that answer known: S keeps running (case 6 or 7 there).
An ask whose one cell lands X and whose other cell keeps S therefore has, at every answer, the
act the rule gives with that answer known (the principle the note builds case 5 from), and it is
at least as good as holding at every reading and ahead at one. Holding is then dominated, which
the rule's own comparison of asks refuses ("one ask dominated by another is never chosen"). In
the exhaustive space this is every case-7 position (510 of 510) and 936 of the 1,341 case-6
positions, all with S in on the held cell; in the random space, at least 59,169 of 108,893 case-6
positions and 5,144 of 10,438 case-7 positions with S in on the held cell. No live instance.**

- **What round 8 says** (check item 4).
  - "An answer **has an act** when cases 2 or 3, run on the readings it leaves alone … apply
    there"; "A split **passes** when each cell has an act."
  - Why: "So the act after a correct answer must be the act the rule gives when those readings
    are known from the start … The same principle compares asks: an ask's value at a reading is
    its outcome there, so passing splits are compared as options are, and one ask dominated by
    another is never chosen (note 105 §3 item 2)".
  - Why, case 6: "An answer that ruled that value out would help, but no answer can be relied on
    to, so the open part is the objective's."
  - Case 7: "an unknown has two cells whatever proposition draws them (note 105 R4), so one
    unknown carries none of these."
- **Example** (check item 1; S in; two coordinates; regions f0, f1). S = (1, 0), (1, 0);
  E = (0, 1), (2, 2). Over both readings S and E are traded off (at f0): no case 2 or 3. The one
  split {f0} | {f1} does not pass: f0 alone is a case-6 position (S in, a traded-off pair). Round
  8 gives case 6: restart at A1 on the objective, S runs. With f1 known the rule lands E (case 2,
  E dominates S there); with f0 known it gives case 6, S runs. The ask "f1: land E; otherwise S
  keeps running" has exactly those rows, and its outcome, E at f1 and S at f0, is at least as good
  as holding everywhere and ahead at f1. Every criterion of note 105 §3 item 2 ranks it at least
  as high as holding, and Laplace strictly higher. Review 7's T2 is the same shape with S out at
  f0: f1 alone lands B (case 2), f0 is the traded-off pair D, E.
- **Case 7, from the exhaustive space.** S = 0, 0, 1; B = 0, 1, 0; D = 1, 0, 0 (one coordinate):
  each region has its own act (D, B, S), so no two-cell split passes and round 8 gives case 7,
  "what is missing is a question with more than two cells". The ask "f0: land D; otherwise S
  keeps running" beats holding, and after its answer the rule's own restart can ask f1 against f2
  (B against S, a passing split there). CLAUDE.md rule 2's "send follow-ups until the decision is
  taken" carries the three-cell question as two one-unknown asks.
- **The held cell maps as A6 already maps.** With S in on the held cell, that cell selects S,
  which is feasible and undominated there: A6's "Each of the first two maps to one of the
  compared options" and its "not determined" row both hold. A6's own exit ("if A4's derivations
  make it likely that every answer lands in a no-decision row, do not send the ask") already
  contemplates answers that land nothing new.
- **Case 7's second branch** (related, check item 1): in 5 of the 95 random positions it holds,
  some region is itself a case-6 position, and the passing splits' common refinement has no act
  on it, so "What is missing is a question with more than two cells (in the second branch, the
  passing splits' common refinement)" is false there. The Why's "Where no split passes, a region
  the objective cannot rank makes the position case 6, so case 7 never holds one" covers only the
  first branch. Example: S = (1, 1), (1, 2), (0, 0); A = (2, 2), (2, 1), (2, 2); B = (0, 0),
  (1, 2), (0, 2); D = (2, 1), (1, 2), (0, 0), D failing a row at f2: at f1, S, B and D tie and A
  is traded off with them.
- **Why it matters.** The rule holds a dominated act, by the comparison it now applies to asks,
  on most positions that reach case 6 or 7, and states for them reasons ("no ask can remove it";
  "one unknown carries none of these") that a two-cell ask with a held cell, and its follow-ups,
  contradict.
- **For a pass:** either admit a cell whose act is the rule's own with that answer known where it
  lands nothing (S in on it: it keeps S; S out: as case 5's not-determined row with S out), and
  compare such asks with the others and with holding; or derive, from a source, why a cell must
  land. Then restate cases 6 and 7 and their Why on what remains, and rerun the examples above
  and review 7's T2.

**B2. "Regions" cannot represent a quantity on which an option's value depends, the form of most
asks (A5's "the single quantity whose value would separate the options"). A region is a set of
values "on each of which its table (each option's values, its exclusions, each family's
records) is the same at every value", and there must be finitely many. Where an option's value
varies with the quantity, no region has two values, so no finite statement exists and the tool
refuses. Read the other way (a value stated as a function of the quantity counts as "the same"),
the author's grain decides the case: one region gives case 7, two give case 5. No live instance.**

- **What round 8 says** (check item 4): "A4's artefact states the open facts' values as finitely
  many **regions**: sets of values on each of which its table (each option's values, its
  exclusions, each family's records) is the same at every value. … the author states the
  regions, and an answer, a cell and a split are read at that grain (a proposition that divides a
  region draws a line A4's derivation does not draw, and the author who wants it states the region
  as two)." `research-asks.md` A5: "It is the single quantity whose value would separate the
  options."
- **Example** (check item 2). S = 1.5; A = q, for the open quantity q in [0, 3] (one coordinate).
  Literally, every value of q is its own region, so no finite artefact exists. As one region
  [0, 3]: no split; S and A are unseparated across q, a fact, not a measured input; case 7, whose
  first-branch "then" ("undecided only across a measured input") is false there. As two regions
  q < 1.5 and q ≥ 1.5: case 5, S then A, the ask at the cut 1.5. The question's aim, "the exit is
  computed from the author's comparisons rather than declared", fails: the grain is declared and
  decides between holding and asking.
- **What holds.** Where the values are constant on each region, refining a region into two with
  the same table never changes the case (check item 2: 0 of 1,458).
- **For a pass:** define regions by what the cases read (each pair's kind at each reading, the
  exclusions, the family records), or have the tool derive the region boundaries from stated value
  functions (CLAUDE.md rule 12), so that every point where a comparison changes is a boundary and
  a coarser statement is refused; and say how a quantity's cut (note 105 R4's `at_cut`) is a
  split of those regions. Rerun the example.

**B3. Case 4 runs the cases on reading sets the artefact does not carry. "Matters" compares the
cases on a set of regions with the input at one value against the same regions over its range,
but the mechanism records families only "on every nonempty set of regions", and states no finite
set of input values to run ("runs the cases at each value of each measurable input"), while a
measured input is "within its sourced range (an interval an input row gives, as note 96's range
of d)". Two tables with the same artefact give case 4 and case 6. No live instance.**

- **What round 8 says** (check item 4): case 4, "It **matters** when, at some value of it, the
  readings of some set of regions (one region, or several) with the input at that value give,
  through these cases, a different case or act from the same regions' readings over the input's
  range"; mechanism, "on every nonempty set of regions (each one a set of readings cases 2 and 3
  may be run on: a region, a cell, all of them), its U, whether it is closed, its exclusion
  condition, and its records against each outside option".
- **Example** (by hand; no open fact, so one region; measured input m in {m0, m1}, measurable;
  two coordinates). S = (0, 0) at both; X = (3, 3) at m0, (0, 3) at m1.
  - T1: F_n = (4, 1 − 1/n) at m0, (3, 0) at m1. T2: F_n = (2, 2 − 1/n) at m0, (3, 0) at m1.
  - Over the range both record the same: F_{n+1} dominates F_n (ahead at m0, equal at m1), so U is
    empty and the family is an unbounded part; every member is traded off with X (at m1) and
    dominates S; X dominates S. Over the range: S out, a part member a candidate: a case-6
    position.
  - At m0, T1: X and every member traded off, the part unbounded: case 6 again; at m1 the members
    tie and are traded off with X: case 6. "Matters" fails; round 8 gives case 6.
  - At m0, T2: X dominates every member and S: case 2, X. "Matters" holds; round 8 gives case 4.
  - The tool reads one artefact and must return case 6 for T1 and case 4 for T2.
- **Also** (editorial within this finding): read literally, "through these cases" runs case 4
  inside its own test on the full set of regions over the range; the check runs cases 1 to 3 and
  5 to 7 there, which is the only reading that terminates.
- **For a pass:** state the measured input's values as regions as the facts' are (or say which
  finite set of values the tool runs), and record a family on each set the test reads (a set of
  regions at one input value), or state a per-reading form from which those records follow.

**B4. §3's amendment is still incomplete, and the parts it leaves contradict case 5. Round 8
adds R4's rule paragraph, R6's sentence and R7's A5 entry (r13 B5, r14 B3 resolved for those),
but not: note 105 R4's mechanism clause that A5's first bullet "holds, since at most one
comparison reaches A5"; R5 (c)'s and A5's "the two options it compares"; and `ask.py`'s A5 and
A6 branches, which require the unknown to compare A4's first unseparated pair and let the author
choose each cell's option from that pair, with "not determined" always mapped to S. A change to
`ask.py`'s A5 and A6 and to `test_ask.py` follows, which is a rule-14 tool change; §3 names
neither it nor the tool review. No live instance (no stored draft reaches A5).**

- **What the texts say** (check item 4).
  - Note 105 R4 mechanism, after the clause §3 replaces: "and A5's first bullet 'One unknown per
    unseparated comparison' is kept (read beside R4 it holds, since at most one comparison
    reaches A5)". Under case 5, review 10's U2 (three pairwise-unseparated options) reaches A5.
  - `research-asks.md` A5 (R5 (c), (d)): "The unknown names the components it decides, and the
    two options it compares differ on exactly those."
  - `ask.py` A5: `need(sorted(u.get("comparison", [])) == sorted(un[0]), f"A5: U1 compares A4's
    unseparated pair {un[0]}")`; A6: `"A6: each cell selects one of U1's compared options"`; the
    docstring: "the 'not determined' row is built here, mapped to A1's status quo".
  - Note 111 case 5: "each cell's action is that cell's act"; "When S is out, the not-determined
    row lands nothing and leads to a follow-up ask on the same fact". A case-5 split's two acts
    need not be a listed unseparated pair: in review 13's B6 example the acts are A (out over all
    readings, so in no pair) and S; on a case-3 cell the act can be traded off with the other
    cell's act over all readings (review 20's D against E).
  - §3's replacement for A5's bullet, "one unknown, the open fact whose two-cell split case 5
    found", contradicts case 5's "one unknown, the split's proposition", which may conjoin several
    facts (R4: "Several facts about one setting are one indicator whose P conjoins them").
  - `procedure/ask.py` and `procedure/tests/test_ask.py` are in `procedure/kernel.json`; CLAUDE.md
    rules 13 and 14 require a decision whose **Licenses:** line names them, a blessing, and a review
    by a different thread (`docs/workflow-correction.md` steps 5 and 7). `test_ask.py` holds the
    test "more than one unseparated comparison: A5's exit, saved", which case 5 removes.
- **For a pass:** list in §3 the R4 mechanism clause, R5 (c)'s and A5's "two options it
  compares" (as the split's two acts), `ask.py`'s A5 (the unknown's proposition and pair taken
  from case 5's split, constructed, CLAUDE.md rule 12) and A6 (cells' actions computed from case
  5; the not-determined row by S's status), and `test_ask.py`; say that the change is made under
  rule 14 with its tool review; and make the A5 bullet's replacement say "the split's proposition".

## Earlier findings (reviews 13 and 14), one by one

| Finding | Status in round 8 | Live? |
|---|---|---|
| r13 B1, r14 B1: disagreeing passing splits held | Resolved: outcomes compared as options; r14 Q1 case 5 (A, then B), r13 B1 example case 5 (D, then S), r13's traded-off example case 7's second branch (unseparated, as the note says); case 6's "holding is dominated by each" with S in holds (0 exceptions). B1 here is on positions where no split passes | no |
| r13 B2, r14 B4 (families on a cell) | Resolved for sets of regions (U, closedness, exclusion, records on every set). Case 4's sets are not covered: B3 here | no |
| r13 B3, r14 B4 (which splits) | Resolved: every bipartition, conjunctions included; r13's S = 1, 0, 1 and P-and-Q examples and r14's S = A = 0, 0, 0 example are case 5. The region definition opens B2 here | no |
| r13 B4, r14 B2 (case 4 misses a correlated input) | Resolved: review 10's correlated table is case 4 (B at x0, A at x1). B3 here is on what the test reads | no |
| r13 B5, r14 B3 (§3 omits R4's rule, R6, R7) | Resolved for those three. B4 here: R4's mechanism clause, R5 (c), `ask.py` A5 and A6, `test_ask.py` | no |
| r13 B6 (feasibility on an open fact) | Resolved: exclusions per region and "holds against"; the example is case 5 (A where P holds, S elsewhere) | no |
| r13 E1, r14 E1 (R3 in round 7) | Recorded in `99b2931e`'s body. Round 8's side items are in their own commit; see E1 here | — |
| r13 E2 (case 3's restart) | Resolved: "the restart runs the cases with the landed member as S"; its example restarts to case 5 (Z, W) | — |
| r13 E3, r14 E5 (note 109's scope) | Resolved; see E5 here for its body | — |
| r13 E4, r14 E4 ("On the cases") | Resolved, except `real-box-certificates-6` (E2 here) | — |
| r13 E5, r14 E2, E3 (case 5 and 7 wording) | Resolved on the rewritten text | — |
| r14 E6 (case 7's route) | Resolved: one wording in case 7 and "When S is out" | — |

## Checked (holds)

- **Tables of reviews 5 to 14 under round 8** (check item 0). Each one the note names reruns as it
  says: r5 2a case 5 (D, B); r7 T2 case 6; r8 2b case 5 (D, B); r9 N1 case 4 (case 5 at each
  measured value) and case 7 unmeasurable; N2 case 5 (A, B) and, S excluded, case 6; r10 U1, U2
  case 5 (S, B); r10's correlated table case 4; note 105 review 20's S, D, E case 3, restart
  case 6; r11 V1, X1 case 6; r11 W1 case 5 (S, then {B, D}); r11 B2 example case 5; r12 W1, W2,
  W3 case 5; r13 B1 example and r14 Q1 case 5; r13's traded-off asks case 7 (second branch); r13
  B3's examples and r14 B4's case 5; r13 B6 case 5 (A, S). Not named: r5 2b case 5 (A, B); r6 B2
  case 7 (three acts); r6 B1 and its restart case 6; r6 B3 case 1; r7 T1 and r8 2a case 5 (A, B);
  r12 B1's S-in table case 6; r13 E2's restart case 5 (Z, W).
- **The principle in case 5** (check item 1): each built cell's act is the whole rule's on that
  cell, and with S in each built ask is at least as good as holding (0 exceptions in both spaces).
  Both acts the same option occurs only with exclusions (922 random positions), and case 5 lands
  it as its text says.
- **Case 6's ask branch and case 7's first branch** (check item 1): with S in, every passing ask
  in a traded-off position dominates holding; every case-7 position with no passing split and no
  measured input has an act or case 1 on each region (0 exceptions).
- **Disjointness.** "Taken in order; the first whose condition holds applies" makes cases 1 to 7 a
  partition by construction; the check computes one case on every position. Case 7's two branches
  and case 6's two branches are complementary on their conditions.
- **Region refinement** (check item 2): stating a region as two regions with the same table
  changes no case (0 of 1,458; B1's and r5's tables too).
- **Case 4's "act" for case 5**: reading case 5's "act" as its per-region landings or not changes
  no case in 20,000 random positions with a measured input (check item 3).
- **Stored drafts** (by hand): as round 8 states for note 102, `pick-set-or-ordered`,
  `pick-fixed-ports`, `pick-star-ports` (case 6, S out on a part, note 109), `pick-reading` (form
  refusal), `lesson-refusal-cap`, `regime-l-terminal-value` (case 2, O1) and `carrier-per-act`
  (case 6's tied branch); `real-box-certificates-3` and `-4` record "at least every other option
  at every point and family" with no unseparated pair (case 2 where ahead somewhere);
  `real-box-certificates-5` and `-6` stop at A2. §3's "none lists an unseparated pair" holds.
- **§3 against note 105's text**: the quoted spans of R4's rule paragraph ("Where A4 leaves more
  than one comparison unseparated, the construction stops at A5's exit" to "Meanwhile the status
  quo runs."), R6's sentence, R7's entry, R4's mechanism trigger and residual, `research-asks.md`
  A4's and A5's banners, CLAUDE.md rule 11's bullet and the adopting decision's R4 sentence are
  each present verbatim at `6d87bb7c`.
- **Note 103 R2, R3.** Round 7 was (b), round 8 is (a), as the status line says. The defect commit
  carries only defect fixes and lines they rewrote; the side commit carries r13 E2, r13 E4, r14 E4
  and r14 E6 alone.

## Editorial (no change to an act on a stored case)

- **E1. The side commit cites a commit that does not exist.** `6d87bb7c`'s body says "separate
  from 0950a072" and "Carried in 0950a072"; the defect commit on `main` is `99b2931e`, and
  `0950a072` is not an object in the repository. M14's count of R3 pairs reads these bodies.
- **E2. "On the cases"** names `real-box-certificates-5` as stopping at A2 but not
  `real-box-certificates-6`, which `6d87bb7c` has and which also stops at A2.
- **E3. Note 105 R8 brief 5's last sentences** ("records that it waits on note 111. Meanwhile the
  status quo runs … until note 111 lands a replacement or note 109 settles one") are not in §3.
  After adoption a D4 or D5 failure means A4's table is wrong and is corrected, so "waits on note
  111" points nowhere; say what replaces it.
- **E4. The mechanism's family records** are required on every nonempty set of regions, 2^k − 1
  sets for k regions (for each outside option, both directions), while "The tool lists the sets
  it needs" suggests fewer; every one is a cell of some split or the whole, so say "every
  nonempty set" there too.
- **E5. Note 109's body does not yet cover traded-off asks.** Its title, §2's first bullet ("It
  gives no act when S is out"), item 1 and §4 ("Decided by derivation: §2's five items") speak of
  S out and options; its scope now includes traded-off asks with S in, where the beaten act is not
  sending. Say in §2 that for asks the candidates are the passing asks and holding is beaten by
  each (note 111 case 6), so item 3's argument applies to them.
- **E6. Case 4's recursion** (see B3): "through these cases" should say which cases run inside the
  test (with the input held unmeasurable there).

## Handed on

None. B1 to B4 change no act on a stored draft, and note 104's adopted interim stands.
