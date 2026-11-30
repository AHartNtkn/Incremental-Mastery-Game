# Theory review 19 of note 111: A4's comparison of options and its exits (round 10, reader A)

- **Reviewer:** thread "Review note 111 round 10 (reviewer A)", reader A of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 19: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 20).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `0d04d129`: round 10's defect commit
  `f19d1c86` (method (a) of note 103 R2: round 9's plan principle kept and scoped) and its side
  commit `0d04d129` (note 103 R3).
- **Checked against:**
  - notes 103 (R2, R3), 107 (R1), 105 (adopted: §3 item 2, R4 to R7, R8 brief 5), 104 (adopted:
    §5), and the decision adopting note 105 ("Research asks meet note 105's usability rules (R1-R5,
    R7, R8)");
  - `docs/research-asks.md` A4 to A8; `procedure/ask.py` (A4 to A6, `render`), `procedure/tests/test_ask.py`;
  - CLAUDE.md rules 2, 9, 12 and 14, and "How to settle an open question";
  - every stored draft under `docs/ask-drafts/` at `0d04d129`, and note 102's sent ask;
  - reviews 17 (`68aba606`) and 18 (`e11c30ee`) in full, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-19-check.py`](111-a4-comparison-exits-review-19-check.py)
  (same directory; reads git objects only for the drafts and quotes; a few minutes) implements
  round 10 from its text alone on finite tables inside the scope (one or two regions, fixed
  exclusions, no measured input): leaves, the two plans, cases 1, 2, 3, 5 and 6 in the order the
  note lists them. It searches every table of S and two options on one or two coordinates (values 0
  to 2, one or two regions, every feasibility pattern), every table of S and three options on two
  coordinates (values 0 to 1, two regions), and 300,000 random tables of three to five options on
  one to three coordinates; it works the examples below and prints the stored drafts and quotes.
  No infinite family is modelled; the stored drafts I worked by hand.

## Questions from the brief, answered

- **Is the scope lawful?** The deferral is an exit with an act (S runs, the draft is saved), a
  reason (the failing condition) and a route (a research note derived on the first instance, as
  CLAUDE.md "How to settle an open question" step 3 does). That meets note 105 R7's requirement
  that a stopped draft stays in the tree with the note stating its exit, provided the note that
  holds it is named (E3). But the scope is not applied consistently with the cases (B1), and it is
  drawn by the number of regions rather than by whether more than two regions change anything, so
  it catches positions the in-scope rule would decide (B2).
- **Does every stored A4 and every ask built so far fall inside the scope?** No. Note 102's ask
  does (two regions on its author's A4), but the note states the wrong case for it (E1).
  `real-box-certificates-3` and `-4` value their options on open facts per family, which gives more
  than two regions or a measured input that ranges (B2). The rest are one region with fixed
  exclusions, and inside the scope; but `undo-lessons-tests`, as stored since `59ac1301`, is not
  the case the note states (B3).
- **Is the in-scope rule correct and complete?** Complete: in every searched table some case
  applies (no position falls through). Not correct in two places: case 5's second not-determined
  answer with S out holds a dominated S where the rule's own leaf is an act (B4), and case 6's
  unordered branch holds S where both plans beat holding, against the note's own Why (B5).
- **Is "every held leaf is of the objective kind" derived?** Yes, on one region: S in and two
  undominated classes cannot be unseparated on one reading, so they are traded off (the Why);
  the tied and unbounded-part kinds and the S-out kinds hold by the leaf's definition; the search
  finds no held one-region leaf outside them. Over two regions the note correctly does not class
  the held leaf over both, but routes it by case 5 or case 6, where B4 and B5 apply.

## Verdict

**Fail.** Five blocking findings (one live: B3, the stored draft `undo-lessons-tests`) and three
editorial items. Round 10 resolves what reviews 17 and 18 found inside the scope: holding and
landing S are no longer tied plans, the held kinds cover every one-region leaf, failing acts are
never compared, the not-determined row is bounded, and there is one ask with two leaf rows. Its
scope, the device that disposes of the rest, is where the new findings lie.

## Blocking findings

**B1. The scope gate, the case order and the Mechanism give three different orders, and the
literal case order makes case 7's region branch unreachable. No live instance (every stored A4
that is inside the scope has one region).**

- **What round 10 says.** Scope: "The cases below govern a position when, after any measurable
  input is measured (case 4), (a) … (b) … (c) …"; "A position outside it is case 7". Cases: "Cases 1
  to 7 are taken in order; the first whose condition holds applies." Plans: "With one region, the
  one plan is its leaf. With two regions, there are two". Mechanism: "The tool computes the regions
  and checks the scope; outside it, it takes case 7's exit. Inside it, it computes each region's
  leaf …". Why: "every measurable input that ranges is measured, as rule 2 says".
- **Literal order.** With three or more regions no ask is defined, so "the ask, if there is one" is
  none: a held leaf over all readings meets case 6's condition and an act meets case 2's or 3's,
  before case 7 is reached. Review 15's case-7 example (S = 0, 0, 1; B = 0, 1, 0; D = 1, 0, 0),
  which "On the cases" lists as case 7, computes to case 6 (check item 2), the first exit, whose
  reason ("the objective does not rank") is false there: each region's leaf is an act (D, B, S).
  Every three-region review table that holds over all readings goes the same way.
- **Gate first.** The Mechanism checks the scope before anything is measured, so a measurable input
  that ranges fails condition (a) and takes case 7, not case 4; the scope paragraph measures first.
  On review 9's N1 with m measurable, which the note states as case 4, the Mechanism gives case 7.
- **Case 4 after cases 2 and 3.** Taken in order, a position with a measurable input that ranges
  lands an act at case 2 or 3 without measuring it, which the Why ("every measurable input that
  ranges is measured") and the scope's "after any measurable input is measured" say does not happen.
- **For a pass:** state one order in the cases, the scope paragraph and the Mechanism alike (for
  example: case 4's measurement; then the scope, case 7 outside it; then cases 1, 2, 3, 5 and 6),
  and rerun review 15's case-7 example and N1.

**B2. The scope counts regions, not regions that change an act, so it sends decided positions to
case 7; and "Every stored A4 is inside it (one region, no measured input that ranges …)" is false
for `real-box-certificates-3` and `-4`. No live act changes (note 106 has since stopped at A2's
exit with `-8`).**

- **The drafts** (check item 3). `real-box-certificates-3` values O1′ as "the families where s1
  holds, between 0 and 29" and O2 as "the families where s2 holds", and `-4` values O13 and O13R on
  s1, s3, s2 and r(f) per family. Note 106 §10 says whether they hold is open: "Whether s₁, s₃ or r
  holds for any family. That is the first build step's measurement". Families are contexts of one
  row, so the pair O1′ against O2 at a reading is equal, one ahead, or traded off according to
  which families have s1 without s2 and s2 without s1: at least four cells, so more than two
  regions. Read instead as a measured input, it is one that ranges. Either way the stored A4 is
  not "one region, no measured input that ranges".
- **What the rule then does.** As open facts, the position is outside the scope: case 7 saves the
  draft and O0, which every certifying option dominates, runs while a research note is written.
  Yet O12 (in `-4`, O13R) is "at least every other option at every point and family": the leaf of
  every region and of all readings lands it, and no plan can be ahead of landing it at any reading.
  As a measured input, case 4 measures s1 to s3 on 29 families before landing an option that is
  best whatever they are. "On the cases" states case 2 for both, which is the act the stored exits
  take and the act no rule of the note now gives.
- **The general shape.** Condition (b) counts the common refinement of every stated comparison,
  including comparisons between options that are dominated on every region, and condition (a)
  counts an unmeasurable input whose range creates no breakpoint. Any draft whose open facts move
  only such comparisons goes to case 7 although each region and the whole agree on one act.
- **For a pass:** draw the scope so that a position whose leaf over all readings is an act that
  no region's leaf is ahead of (or whose regions all give one leaf) is decided by case 2 or 3
  whatever the region count, or count only regions that change a leaf; or restate the claim and
  state case 7 (or case 4) for these two drafts. Rerun both.

**B3. `undo-lessons-tests` is stated as case 2 deciding U3, "as their stored exits ('the
derivation decides') say"; the stored draft says otherwise, and round 10 computes case 3. Live.**

- **The draft** (check item 3). `59ac1301` (authored 22:08:17) rebuilt it with `ask.py` 47 seconds before
  `f19d1c86` (authored 22:09:04). Its exit is A4's first exit ("the objective does not rank this decision
  where the game runs"); S = U0, which is infinite and fails `deadline`; U1, U2 and U8 fail
  `deadline` and `test cap and undo`; U3 and every accepted-cap option (U5, U6 for every u, U7, U9
  for every n, and the primed forms) have "largest regret one node", tying under minimax regret,
  the form the draft applies to this learner range.
- **Under round 10.** The range is an aggregate, not readings ("Terms"), so there is one region.
  S is excluded, the finite families are closed with a tied U, and the feasible options form one
  undominated class of tied members. C(S) is that class, so the leaf is "one member, stated as one
  of the class", and the case is 3 (its first kind needs one member): one member is landed and the
  restart, with S in a tied class, is case 6's tied branch. That is neither the note's case 2 for
  U3 nor the stored first exit, which keeps the excluded U0 running. Review 18 E4 found the same
  for the round-10 draft of note 110 and handed it on; the commit body's "undo drafts: case 2, as
  stored" answers the version that `59ac1301` replaced.
- **Which member.** Now that a stored draft reaches case 3 with a tied class, what lands differs
  by member (no undo, against undo under an accepted cap, bounded or not). The note says the member
  is "stated as one of the class" but not who chooses it: a value the procedure determines is
  computed by one function and a chosen input is written (CLAUDE.md rule 12).
- **For a pass:** restate `undo-lessons-tests` as case 3 then case 6, say what the stored first
  exit leaves running, and say who picks the landed member of a tied class (a stated order in the
  tool, or the author's chosen input, with readers told whether to check it). Restate §3's
  "reviews 17 and 18 of this note checked those stored since" over the rebuilt draft.

**B4. Case 5's second not-determined answer with S out stops at case 6's route even where the
leaf over both regions is an act, so a dominated S is held where the rule, with nothing more
known, lands its one candidate. No live instance.**

- **What round 10 says.** Case 5: "When S is out, it lands nothing and S runs; the ask may be sent
  once more, … and a second not-determined answer stops the construction at case 6's route over
  both regions, … (an answer that leaves both regions open twice is treated as a fact no ask
  separates, which is the position over both regions)"; "Each row is exactly what the rule gives
  with that answer known in advance". Note 105 §3 item 2: "The act on no information is the best
  act on current information."
- **Example** (check item 2; one coordinate, all feasible). S = 0, 1; A = 0, 2; B = 1, 0. A
  dominates S; A and B are unseparated, and neither B nor S dominates the other. Over both regions
  C(S) = {A}, so the leaf is A (case 3's kind). The regions' leaves are B and A, so the ask (B, A)
  beats landing A: case 5. After two not-determined answers, nothing more is known; "the position
  over both regions" is the leaf over both, A, which dominates S. The note instead takes case 6's
  route (restart on the objective, S runs), whose reason ("the objective does not rank") is false:
  A is the one candidate.
- **Counts** (check item 1). With S and two options on one or two coordinates, 27,936 of the
  953,624 case-5 positions have S dominated and an act as the leaf over both regions (with S and
  three options on values 0 to 1, 12,792 of 273,198); each holds a dominated S after the second
  not-determined answer. With S excluded or the leaf over both held, case 6's route is the leaf's
  own, and the rule is consistent.
- **For a pass:** derive the terminal row from the position over both regions: where its leaf is an
  act, land it (case 3, recorded as such); case 6's route only where it holds. Say whether the
  first not-determined row, too, may land that act while the ask is re-sent.

**B5. Case 6's unordered branch holds S where both plans beat holding, against the note's Why,
and states no cost; the note's one example of the branch is a case-3 table. No live instance.**

- **What round 10 says.** Case 6: "or the ask and the leaf over all readings are traded off or
  unseparated … Restart at A1 with the objective for that choice as the decision; S runs"; "Where
  the ask and landing now are not ordered, landing now lands an option that is the one candidate
  over both regions but, with a region known, is traded off with another candidate there … (review
  17 B4's table)". Why: "holding is one plan (a held leaf over all readings), so S is held only
  where the ask does not beat holding". "On the cases": review 17's B4 table "is case 3: landing B
  now is at least as good as the ask". Note 109: "the restart on that choice is case 6's, not this
  note's, with S in or out".
- **The branch has S out, and holding is dominated by both plans.** With S in, the leaf over both
  is S or holding, and the ask is at least as good as holding everywhere, so the two plans are
  ordered. So in this branch S is dominated (the leaf over both is a candidate X, which dominates
  S), landing X dominates holding, and the ask, which is ahead of X somewhere and at least S
  everywhere, dominates holding too. The rule takes the one plan both alternatives beat; "S is held
  only where the ask does not beat holding" is false there.
- **Example** (check item 2; two coordinates, all feasible). S = (0, 1), (0, 1); A = (3, 2),
  (3, 0); B = (3, 1), (2, 1); C = (1, 0), (1, 3). B alone dominates S over both regions: the leaf
  lands B. At f0, A dominates every option: A. At f1, B and C both dominate S and are traded off:
  holding. The ask (A, S) is ahead of landing B at f0 and behind it at f1: case 6, S runs, though
  (B, B) and (A, S) each dominate (S, S).
- **Counts** (check item 1). None among tables of S and two options, or S and three options on
  values 0 to 1; 346 of 300,000 random tables with four or five options. Review 17's B4 table,
  which the note cites for this branch, computes to case 3, as the note's own "On the cases" says.
- **What is missing.** Holding may be the right act (choosing between the two plans weighs the
  regions, which no source does, as note 109 §3 argues for its candidates), but then it is the
  held state of a dominated S, and note 109 §3 asks the note that holds it to state its cost; note
  109 excludes this branch, and case 6 states no cost.
- **For a pass:** say in case 6 and the Why that this branch holds a dominated S, with its cost
  (what each plan attains over holding) and its route, or derive a landing; replace the citation
  with an instance of the branch; and strike note 109's "with S in or out".

## Earlier findings (reviews 17 and 18), one by one

| Finding | Status in round 10 | Live? |
|---|---|---|
| r17 B1, r18 B1: holding and landing S tie; case 3 keeps or lands an excluded S; tied classes cycle | Resolved: plans are the leaf and the one ask; case 3 needs S out; case 2 decides S only as the leaf's act; a tied class with S out lands one member and the restart is case 6. `carrier-per-act` is case 6 (S in a tied class). Who picks the member is B3 | no |
| r17 B1 rows (zero-step landing at the root only) | Resolved: rows are the regions' leaves | no |
| r17 B2, r18 B2: held kinds not exhaustive; input kinds | Resolved inside the scope (one-region held leaves are objective, derived and searched); the gaps (varying exclusions, unmeasurable inputs, more than two regions) are case 7, subject to B1's order | no |
| r17 B3: not-determined re-asks without bound | Resolved as a bound (one re-send); the terminal row is B4 | no |
| r17 B4: knowing more lowers the act | Answered for asks by comparing plans (review 17's B4 table is case 3: landing dominates the ask) and for measurements by measuring every measurable input; the unordered branch that remains is B5 | no |
| r17 B5, r18 B4: first asks with follow-up rows; R5 (c) and (d) | Resolved: one ask, two leaf rows, a held row read as S's setting; case 5 never builds an ask whose two rows hold (checked: such an ask cannot beat the leaf over both), so A6's exits stand | no |
| r18 B3: failing acts compared two ways | Resolved: exclusions are fixed inside the scope; only a held S can fail, and it is behind every landed act | no |
| r17 E1, r18 E3: review 16's B3 table | Moved outside the scope (an exclusion that varies) | — |
| r17 E2: equal fewest-step plans | Resolved: one ask | — |
| r17 E3: note 109's citations | Resolved in `0d04d129` (case 6 has "no answer can be relied on to"; item 5's "case 3 needs S out" holds again) | — |
| r17 E4: "two that fail are equal" | Resolved: no two failing acts are compared | — |
| r18 E1: trivial asks | Resolved: the ask's cells are the two regions | — |
| r18 E2: two loops | Resolved: one re-send; a measurement that leaves the input in range is case 7 | — |
| r18 E4: `undo-lessons-tests` | Not resolved: answered against the replaced draft (B3) | yes |
| r18 E5: fragments | Resolved: A8's tail, `ask.py`'s docstring, R5's mechanism sentence and A5's "single quantity" sentence are in §3 | — |

## Checked (holds)

- **Coverage inside the scope** (check item 1): every searched table takes one of cases 1, 2, 3, 5
  and 6; none falls through. With S in and the leaf over both an act, the act is S or dominates S,
  and the ask never beats it (case 2 every time).
- **Case 5's worth:** in every case-5 table the ask is at least as good as the leaf over both
  everywhere and ahead somewhere (by the condition); no case-5 ask has two held rows.
- **The stored drafts inside the scope**, by hand, as the note states: `pick-set-or-ordered` and
  `pick-fixed-ports` case 2; `pick-star-ports` case 6 with S out on an unbounded part (note 109);
  `pick-reading` refused (but see E2); `lesson-refusal-cap` case 3 with a tied class under note 68
  §4's range; `regime-l-terminal-value` case 2, O1; `carrier-per-act` case 6, tied; `undo-guide`
  case 2, U3 (U0 and U4 excluded, U3 above U1 and every U2). Exceptions: B2 and B3.
- **Note 109** at `0d04d129`: its question and scope sentences follow cases 6 and 7; §2 item 3's
  citation is case 6's sentence; item 5's "the restart switches nothing (note 111 case 3 needs S
  out)" holds. Its carve-out sentence is B5.
- **Note 103.** Round 9 was (b), round 10 is (a) (R2). The defect commit carries the defect fixes
  (note 109's question and scope sentences follow from them); the side commit carries one citation
  item (R3).

## Editorial (no change to an act on a stored case)

- **E1. Note 102 is case 5, not case 3, on its author's A4.** There the two readings of "act" are
  two regions: option 2 dominates S over both, and option 1 is ahead of option 2, hence of S, at
  the reading where it is selected. The leaf over both lands option 2, the regions' leaves are
  option 1 and option 2, and the ask is ahead of landing option 2 at one region and equal at the
  other: case 5, the ask 102 sent. A2's exit still comes first.
- **E2. An open fact the project can compute.** "Terms" counts as a reading "a fact the inputs fix
  that A4's recorded derivation leaves open", with no clause excluding one the project can derive
  or compute. `pick-reading`'s S least e (dominated at 0.5 or below, traded off above) is such a
  fact; as written it gives two regions and case 5, an ask about a value the project computes
  (CLAUDE.md rule 2: "derive what can be derived (A4), send the rest as asks"). Say that an open
  fact is one A4 cannot derive or the project cannot compute, so the refusal "On the cases" states
  follows; the same clause settles which reading B2's s1 takes.
- **E3. Case 7's home.** Case 7 says "the note that holds it says so" and "Claude's research note
  extends this rule", without naming the note that holds the draft when it is saved (note 105 R7:
  committed "with the note that states the exit"). Say that the research note is opened (`note.py
  new`) in the commit that saves the draft and holds it, and that §3 lists such drafts.

## Handed on

- **B3** to the note 110 thread: under note 111 as written, the rebuilt `undo-lessons-tests` is
  case 3 (one member of the tied class landed), then case 6's tied branch, not the stored first exit
  with the excluded U0 running. Note 111 is not adopted, so nothing is binding yet.
