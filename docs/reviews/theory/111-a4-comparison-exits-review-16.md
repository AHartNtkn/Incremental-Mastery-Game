# Theory review 16 of note 111: A4's comparison of options and its exits (round 8, reader B)

- **Reviewer:** thread "Review note 111 round 8 (reviewer B)", reader B of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 16: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 15).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `6d87bb7c`: round 8's defect
  commit `99b2931e` (method (a) of note 103 R2, patches to round 7's cases) and its side commit
  `6d87bb7c`.
- **Checked against:**
  - `docs/research-asks.md` A4 to A8 and their 2026-11-30 banners; `procedure/ask.py` (A4 to A6,
    `render`, `next`), `procedure/tests/test_ask.py`; every draft under `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2, 9, 11 to 14;
  - notes 103 (R2, R3), 105 (adopted: §3 items 1 and 2, R3, R4 with its rule, mechanism and
    residual, R5 (c), R6, R7, R8 brief 5, §7), 107 (R1), 104 (adopted: §§5, 6), 46 (§7), 68 (§5),
    96 (the range of d) and the decision 2026-11-30 "Research asks meet note 105's usability rules
    (R1-R5, R7, R8)";
  - reviews 13 (`af51ed8a`) and 14 (`1e5b13c6`) in full, finding by finding, and every table of
    reviews 5 to 14.
- **Method.** [`111-a4-comparison-exits-review-16-check.py`](111-a4-comparison-exits-review-16-check.py)
  (same directory; reads git objects only; about 4 minutes) implements round 8's cases 1 to 7 on
  finite tables: readings are pairs (region, value of a measured input); exclusions are per region;
  an answer is a set of regions and has an act when case 2 or 3 applies on it (with "holds
  against" for partly feasible options); every bipartition of the regions is a split; the passing
  splits' outcomes are compared reading by reading and classed; case 4's "matters" runs the cases
  on every set of regions at each input value. It reruns every table of reviews 5 to 14, searches
  three spaces (S, A, B, D on one coordinate, values 0 to 2, three regions, S feasible or excluded:
  1,062,882 positions; S, A, B on one coordinate, two regions, every per-region feasibility
  pattern: 46,656; 60,000 random tables of four or five options on two coordinates, three regions,
  per-region exclusions), and tests that splitting a region into two with the same table never
  changes the case. No infinite family is modelled; the family and continuous-quantity points I
  worked by hand.

## Question

Does round 8 resolve reviews 13 and 14? Re-run every table of reviews 5 to 14. Are there overlaps,
gaps, or positions where the same knowledge gives a different act? Are §3's amendments complete
and consistent with note 105's text? Does the rule imply an `ask.py` change that needs a rule-14
tool review? Read fresh, do both notes hold?

## Verdict

**Fail.** Five blocking findings, none with a live instance (no stored A4 has an open fact or
reaches case 5; every stored A4 lists `"unseparated": []`). Five editorial items. Round 8 resolves
what reviews 13 and 14 asked in their own terms: passing asks are compared as options are (Q1 and
review 13's B1 example build the dominating ask), case 4 measures review 10's correlated input,
every bipartition is a split, family records are kept per set of regions, exclusions are per region
with "holds against", and §3 now names R4's rule paragraph, R6, R7 and the adoption decision. Every
table of reviews 5 to 14 that the note names reruns to the case it states (26 of 26), and
duplicating a region never changes the case (0 of 20,000). The new blocking findings are in what
round 8 added: regions cannot carry a quantity that enters a value continuously, nor case 4's
per-value run with a family (B1); "has an act" counts only cases 2 and 3, so case 7, and case 6 on
traded-off asks, hold positions that follow-up asks decide, including the note's own example of
case 7's second branch (B2); a region where nothing is feasible blocks every landing (B3); note
109's body does not cover the traded-off asks now sent to it (B4); and §3's tool list leaves
`ask.py`'s A5, A6 and `render` binding an ask to "A4's unseparated pair" and its not-determined row
to S, which case 5 replaces (B5).

## Blocking findings

**B1. The artefact cannot be stated for a quantity that enters an option's value continuously, and
it lacks what case 4 reads when a family is present. Round 8 makes regions sets on which "each
option's values" are "the same at every value", and runs case 4 "at each value" of an input. No
live instance.**

- **What round 8 says** (check item 4). "A4's artefact states the open facts' values as finitely
  many **regions**: sets of values on each of which its table (each option's values, its
  exclusions, each family's records) is the same at every value." Terms: a fact is "an underived
  proposition, or a quantity between bounds A4 computed"; a measured input is "an interval an input
  row gives, as note 96's range of d". Mechanism: the family records are stated "on every nonempty
  set of regions", and the tool "runs the cases at each value of each measurable input for case 4".
- **A quantity.** Let the open fact be q in [0, 2] (A4 computed the bounds), X's value q and Y's
  value 1. This is the ask R4 names first, a quantity with a cut (q < 1 against q ≥ 1). X's value
  differs at every q, so every region is one value: the regions are not finitely many, and the
  artefact cannot be written. Read instead as an expression ("X = q" in one region), the table is
  "the same at every value" across [0, 2] while X and Y swap inside it, so the region does not fix
  what the cases read, and the cut is a line inside a region, which the text says "A4's derivation
  does not draw". Either reading leaves the canonical cut unbuildable.
- **Case 4 with a family.** Case 4 compares, for every set of regions, the cases at one input
  value against the cases over the input's range. A family's U, closedness and records are stated
  per set of regions over the input's whole range, not at an input value, so the tool has nothing
  to run case 4 on when a family is present; and "at each value" of an interval input is not a
  finite run.
- **For a pass:** state regions by what the cases read (each pair's comparison at each point, each
  exclusion, each family's records), with values as stated functions or bounds within a region;
  and either record a family at each input value case 4 needs (in a finite form, such as per
  interval of the input on which its records are the same) or state case 4's test on what the
  artefact holds.

**B2. "Has an act" counts only cases 2 and 3, so a cell whose own cases give an ask (case 5) does
not pass. Case 7 then holds positions that a two-cell ask followed by a follow-up decides, and case
6 sends traded-off asks to note 109 where a follow-up plan beats both. CLAUDE.md rule 2 has
follow-ups, and the rule already sequences acts through case 3's restart and case 5's not-determined
row. No live instance.**

- **What the texts say** (check item 4).
  - Note 111: "An answer **has an act** when cases 2 or 3, run on the readings it leaves alone …,
    apply there"; case 7: "What is missing is a question with more than two cells (in the second
    branch, the passing splits' common refinement), a measurement, or an option feasible where none
    is; an unknown has two cells whatever proposition draws them (note 105 R4), so one unknown
    carries none of these"; second branch: "so which to send turns on the facts"; case 5 with S
    out: "leads to a follow-up ask on the same fact (CLAUDE.md rule 2 …)"; case 3: "the
    construction restarts at A1 with it as S" (review 13 E2's table: case 3 lands one of {X, Y},
    and the restart asks Z against W).
  - CLAUDE.md rule 2: "send the rest as asks, apply each answer by its outcome table, and send
    follow-ups until the decision is taken". Note 105 R4 limits one ask to one unknown, not a
    decision to one ask.
  - Why, "An ask's rows are the acts its answers leave": "the act after a correct answer must be
    the act the rule gives when those readings are known from the start". With the readings of a
    cell known from the start, the rule gives case 5 on that cell, an ask.
- **Review 6's B2 table** (S = 0, 0, 0 feasible; A = 3, 2, 1; B = 1, 3, 2; D = 2, 1, 3). No split
  passes: case 7. Asking f0 against {f1, f2} lands A at f0; with {f1, f2} known from the start the
  rule gives case 5 (B at f1, D at f2). The plan lands the best option at every reading, and holding
  S (dominated by all three) is beaten everywhere.
- **The note's own case-7 example** (review 13's "asks traded off", which "On the cases" sends to
  case 7's second branch). Each region has an act by case 2: D at f0, B at f1, A at f2. The plan
  that asks one region and then the other two lands (1, 2), (2, 2), (1, 1); the two passing asks
  give (1, 2), (1, 2), (1, 1) and (1, 1), (2, 2), (1, 1). The plan is at least as good as each at
  every reading and ahead of each at one, so "which to send turns on the facts" is false there:
  which plan to follow does not.
- **Counts** (check item 1). Exhaustive one-coordinate space: all 36,042 positions of case 7's
  first branch, and 48 of the 102 in its second branch, have an act at every region, so asking
  region by region reaches every region's act; in each of the 48 that plan is at least as good as
  every passing ask. In the other 54 of the second branch, a cell of the passing splits' common
  refinement has no act, so case 7's parenthetical ("the passing splits' common refinement") names
  a question that does not decide them either. Random space: 4,363 of 4,394 (first branch), 74 of
  87 (second branch), and 7 of 75 case-6 positions on traded-off asks have an act at every region,
  with the region plan at least as good as every passing ask (so note 109's premise, "no ask is
  best under every criterion", is false for those 7).
- **Why it matters.** Case 7 holds S, and with S out keeps an option every region's act beats, on
  the ground that one unknown cannot carry what is missing; the governing text already carries it
  as follow-ups. Every plan that asks down to the regions gives the same act at each reading (each
  region's act), so no choice among plans is left.
- **For a pass:** let a cell whose own cases give case 5 count, its outcome being the acts its
  follow-ups land (recursively), and compare such plans as options; or derive why a follow-up on a
  cell is not available where one on the not-determined row is. Rerun review 6's B2, review 13's
  "asks traded off" and these counts.

**B3. A region where no option is feasible blocks every landing, so S, failing a row at every
reading, runs where one option meets every row wherever any option can and is best there. Cases 2
and 3 take options "feasible over all readings", and case 7's first branch takes a region with "no
feasible option (case 1 there)". No live instance.**

- **Table** (check item 1, worked examples). Regions f0, f1; S excluded at both; X feasible at f0
  only, better than S at both; nothing is feasible at f1. No option is feasible over all readings,
  so cases 2 and 3 do not apply; the cell {f1} is case 1, which is not an act, so no split passes;
  no region is a case-6 position: case 7, and S runs. The same table without f1 is case 2, X.
- **Against the rule's own bound.** "What runs" bounds every landing: "not an option that fails a
  constraint row while a feasible option could run there … where no option is feasible, the setting
  is stated with the row it fails". X meets that bound at every reading; S breaks it at f0. Note
  109 §2 item 2: "Keeping an excluded S breaks a sourced constraint that every candidate meets."
- **Counts.** In the two-region space with every per-region feasibility pattern, 8,748 positions
  are case 7 with a region at case 1, and in 8,100 of them one option is the act at every region
  that has a feasible option (many are degenerate ties; the table above is not). Random space: 3 of
  31.
- **For a pass:** run cases 2 and 3 on the readings where some option is feasible and state the
  rest with case 1's route (as "What runs" does for a forced landing), or derive why a region where
  nothing can run should hold the decision elsewhere.

**B4. Round 8 sends traded-off asks to note 109, but note 109 changes only its status line and
question paragraph. Its title, §1, §2 and §3 are about an S that is out and candidates that
replace it, and derive nothing for choosing an ask, least of all with S in. No live instance.**

- **What the texts say.** Note 111 case 6: "For traded-off asks … holding is dominated by each of
  them where S is in … so the position is note 109's". Note 109's title: "The act while a status
  quo that is dominated or fails a constraint has no single replacement"; its question now ends
  "Which act should replace S there (for traded-off asks: which ask should be sent)?"; §2 item 1
  ("Keeping a dominated S is never better than landing a member of C(S)"), item 3 ("Which candidate
  is a choice the objective does not make", for traded-off candidates and an unbounded part) and
  §3's route ("narrows the decision until note 111 lands one (its case 2 or 3) or a fact can be
  asked (its case 5)") speak of candidates for S; §4: "Decided by derivation: §2's five items and
  §3's route".
- **The gap.** With S in, S is neither dominated nor excluded, so note 109's premise does not hold;
  nothing in §2 derives that holding is beaten by each ask or that no ask is best (the reasons sit
  in note 111's case 6 only), and §3's route for candidates (exclude or separate them) has no
  counterpart for asks. B2 shows the route the position may in fact have (a follow-up).
- **For a pass:** extend note 109's title, §1, §2 and §3 to traded-off asks (what is derived,
  where the question goes), or keep them out of its scope with their own route.

**B5. §3 lists `ask.py`'s A4 parser and the removal of its A5 count exit, but not the A5, A6 and
`render` code that case 5 replaces: the unknown is still bound to "A4's unseparated pair", A6's
rows are still the author's choice within that pair, and the not-determined row is still rendered
as S. Adopted as written, the tool would contradict case 5 (two live versions), and the change is
a kernel change §3 does not license. No live instance.**

- **What the texts say** (check item 4).
  - Note 111 case 5: "go on to A5 with one unknown, the split's proposition (or a quantity's cut),
    whose cells are the split's; each cell's action is that cell's act"; "When S is out, the
    not-determined row lands nothing and leads to a follow-up ask"; rule 12 (CLAUDE.md): a value the
    procedure determines "is computed by the one function that implements its rule … and never
    typed by hand".
  - `procedure/ask.py` line 460: "A5: U1 compares A4's unseparated pair {un[0]}"; line 504: "A6:
    each cell selects one of U1's compared options"; line 590: the not-determined row is
    "{cell(sq)} (no-decision)", always S; lines 492 to 493: a cut not derived from the status quo,
    the free guarantee or an input is A5's exit to A2, while case 5's cut is where the regions
    split (`research-asks.md` A5, "The cut": "the status quo's guarantee, the free guarantee, or a
    factor whose source is an A2 row"). `procedure/tests/test_ask.py` line 253 tests the A5 count
    exit §3 removes.
  - Note 111 §3: "`procedure/ask.py`'s A4 parser takes §2's artefact and computes the case, and its
    A5 exit taken from the count of unseparated comparisons is removed". Nothing on A5's pair, A6's
    rows, the not-determined row, the cut's source or the tests; no file to license and bless
    (CLAUDE.md rule 13) and no rule-14 review named, as note 105 §7 named for its own tool change
    ("Kernel files, licensed by the decision that adopts this note and blessed (rule 13)").
- **Answer to the brief's question.** Yes: the rule implies a kernel change to `ask.py`
  (A4 parser, A5, A6, `render`, `next`'s A5 message at lines 628 to 629) and to `test_ask.py`, which
  needs a `decisions.md` entry naming them on its **Licenses:** line, `pipeline.py bless`, and
  workflow-correction's steps with a review by a different thread (rule 14).
- **For a pass:** list those pieces in §3 with what each becomes (U1's proposition or cut generated
  from the built split, A6's rows computed as the cells' acts, the not-determined row computed from
  whether S is in, the cut's source as the split), and name the kernel files the adopting decision
  licenses and the rule-14 review.

## Earlier findings (reviews 13 and 14), one by one

| Finding | Status in round 8 | Live? |
|---|---|---|
| r13 B1, r14 B1: disagreeing passing splits held | Resolved in what they asked: outcomes compared reading by reading; Q1 and r13's B1 example build the dominating ask (A, then B; D, then S); traded-off asks go to case 6, unseparated to case 7's second branch. That branch's reason is B2 here | no |
| r13 B2, r14 B4 (families): records on a cell | Resolved for cases 2 and 3: U, closedness, exclusion and records per set of regions; T1 and T2 no longer share an artefact, and r14's X_n tables differ in their pair kind on the cell. Case 4's per-value run is not covered (B1) | no |
| r13 B3, r14 B4 (splits): which splits | Resolved: every bipartition of the regions, conjunctions under R4; r13's two examples and r14's are case 5 as stated. Regions open B1 | no |
| r13 B4, r14 B2: correlated input | Resolved: review 10's table is case 4 (B at x0, A at x1 by case 2), N1 case 4. "Through these cases" is self-referring (E2) | no |
| r13 B5, r14 B3: R4 amendment | Resolved for R4's rule paragraph, R6, R7, the adoption decision, the research-asks banners and CLAUDE.md rule 11; fragments remain (E3); the tool side is B5 | no |
| r13 B6: feasibility on a fact | Resolved: exclusions per region and "holds against"; the example is case 5 (A where P, S otherwise). Opens B3 | no |
| r13 E1, r14 E1: R3 | Recorded in `99b2931e`'s body; round 8 keeps two commits, and the defect commit's editorial changes are on rewritten lines | — |
| r13 E2: case 3's restart | Resolved ("the restart runs the cases with the landed member as S"); the table's restart is case 5, Z then W | — |
| r13 E3, r14 E5: note 109's scope sentences | Resolved; the body is B4 | — |
| r13 E4, r14 E4: "On the cases" | Resolved (T2, 2b, note 106's drafts); `real-box-certificates-6` is missing (E5) | — |
| r13 E5, r14 E2, r14 E3: case 5 and 7 text | Resolved: conditions stated as conditions, "several facts" gone, "a measurement left in range" added, the same-act branch stated. Case 7's claim is B2 | — |
| r14 E6: case 7's route in "When S is out" | Resolved | — |

## Checked (holds)

- **Tables of reviews 5 to 14 under round 8** (check item 0). As the note states: r5 2a case 5
  (D, B); r7 T2 case 6; r8 2b case 5 (D, B); r9 N1 case 4, case 7 without measuring, case 5 at each
  m; N2 case 5 (A, B) with S dominated and case 6 with S excluded; r10 U1, U2 case 5 (S, B); r10's
  correlated table case 4; note 105 review 20's S, D, E case 3 and restart case 6; r11 V1, X1 case
  6; r11 W1 case 5 (S, then {B, D}); r11 B2 case 5; r12 W1, W2, W3 case 5; r13 B1 case 5 (D, S);
  r13 "asks traded off" case 7, second branch; r13 B3 (both) and B6 case 5; r14 Q1 case 5 (A, B);
  r14 B4 case 5 (D, B). Not named: r5 2b, r7 T1, r8 2a case 5; r6 B1's restart and r12 B1's S-in
  table case 6; r6 B2 case 7 (B2 here); r6 B3 case 1; r13 E2 case 3, restart case 5.
- **Disjointness and coverage.** Cases are taken in order, and every searched position gets one
  case. Classes of passing asks that are not tied and not dominated are traded off or unseparated,
  so case 6's first branch and case 7's second branch split them exactly.
- **The principle in case 5.** Every cell's act is what cases 2 and 3 give on its readings by
  construction. Case 5 with one act on both cells, which case 5 now states, occurs (663 random
  positions, where the cells' acts come from case 3 with S excluded on part of the readings and
  other undominated options remain over all of them); the landing is at least as good as S at every
  reading there.
- **Region grain.** Splitting a region into two with the same table changes no case (0 of
  20,000), as the text's "two regions can have the same table" needs.
- **§3 against note 105.** R4's rule paragraph from "Where A4 leaves more than one comparison
  unseparated" to "Meanwhile the status quo runs." exists as quoted; R6's sentence is in R6 (review
  14 called it §7's); R7's entry, the mechanism trigger, the residual sentence, A5's bullet and
  banner, research-asks A4's banner, the adoption decision's R4 sentence and CLAUDE.md rule 11's
  bullet all exist as quoted. The replacements agree with case 5. What is missing is E3 and B5.
- **Stored drafts.** No stored A4 lists an unseparated pair or an open fact (note 102: case 3, then
  A2's exit; `pick-set-or-ordered`, `pick-fixed-ports`, `regime-l-terminal-value`: case 2;
  `pick-star-ports`: case 6 with S out, note 109; `pick-reading`: form refusal;
  `lesson-refusal-cap`: case 3 tied, superseded; `carrier-per-act`: case 6 tied;
  `real-box-certificates-3`, `-4`: case 2 by their evaluations; `-5`, `-6`: A2's exit). §3's "No
  stored draft is in either position today" holds.
- **Note 103.** Round 7 was (b), round 8 is (a) (R2); defect and side fixes are separate commits
  (R3).

## Editorial (no change to an act on a stored case)

- **E1. The side commit names a commit that does not exist.** `6d87bb7c`'s body cites "0950a072"
  four times as the defect commit ("separate from 0950a072", "Carried in 0950a072", "recorded in
  0950a072's body"); `git cat-file` finds no such object. The defect commit is `99b2931e`. M14's
  count of children per defect fix reads these records.
- **E2. Case 4's "matters" refers to itself and counts a change of case alone.** "Give, through
  these cases, a different case or act from the same regions' readings over the input's range": for
  the full set of regions, the run over the range is the one being computed, and if "these cases"
  includes case 4 every ranging input matters (check item 3: an input that moves nothing matters
  under that reading, not under cases 1 to 3 and 5 to 7). Say which cases. A change of case with
  the same act (case 3 over the range, case 2 at a value, both landing X) also counts, and then
  measuring changes no act.
- **E3. Fragments §3 leaves live in note 105 and the docs.** R4's mechanism keeps "(read beside R4
  it holds, since at most one comparison reaches A5)", which §3's new A5 bullet makes stale; R4's
  residual keeps its lead clause "The count of unseparated comparisons is the author's A4 list"
  (§3 replaces only the sentence after its colon); R8 brief 5 keeps "records that it waits on note
  111 … until note 111 lands a replacement or note 109 settles one", which no longer has a referent
  once note 111 is adopted; `research-asks.md` A8 still has readers check "the not-determined
  row's option", which case 5 with S out does not have; CLAUDE.md rule 11's A4 bullet lists only
  the old two stopping exits.
- **E4. Case 5's same-act branch.** "X is decided as case 2 records it" when the acts come from
  case 3 on the cells (and may be a tied class, "the same option" then reading as the same class);
  and the mechanism saves the draft "at every case except the third exit", which this branch is,
  though the construction stops there without an ask (note 105 R7: a draft is saved at every exit).
- **E5. "On the cases"** omits `real-box-certificates-6` (stopped at A2's exit, committed in
  `4437033` before round 8's defect commit).

## Handed on

None. B1 to B5 change no act on a stored draft, and note 104's adopted interim stands.
