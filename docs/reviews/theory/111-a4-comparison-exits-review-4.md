# Theory review 4 of note 111: A4's comparison of options and its exits (round 2, reader B)

- **Reviewer:** thread "Review note 111 round 2 (reviewer B)", reader B of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 4: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 3).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) round 2 at
  `2dde6f69` (method (a), patched for reviews 1 and 2), and
  [note 109](../../theory/109-held-status-quo-resolution.md) as narrowed in the same commit.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A2's exit, A3's instances, A4's three exits, A5, A6) and
    `procedure/ask.py`; every draft under `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2 and 9 to 14; decisions 2026-11-26 "Research asks are constructed, not
    checked", "Review findings are measured defects, and behaviour-preserving changes need no
    review round" (W1) and "A lesson item allows three tries at each commit site", and 2026-11-30
    "A question a well-defined question can settle goes to the researchers" and "Two independent
    reviewers read each review round of a theory note";
  - notes 46 (the objective: gain, then bias), 68 (§§4, 5), 75, 95, 102, 103 (R2, R3), 104
    (round 9: §§3 to 6), 105 (§3, R3 to R8), 107 (R1);
  - `interfaces/src/render/ItemView.tsx` (what `pick-star-ports`' landing place runs);
  - reviews 1 and 2 of note 111, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-4-check.py`](111-a4-comparison-exits-review-4-check.py)
  (same directory; reads git objects only) prints every quote below and runs the two small tables
  of B1 and B2. I ran §2's cases by hand on note 102's A4 and on each stored draft with an A4.

## Question

Does round 2 give the right exit on the stored drafts and on the inputs its own rules reach? Does
every position where the status quo is out and nothing lands say so and get a route that fits it?
Are the findings of reviews 1 and 2 resolved?

## Verdict

**Fail.** Four blocking findings, one with a live instance (B4: `pick-star-ports`, through note
104 §5, which is in flight). Four editorial items. Every finding of reviews 1 and 2 is resolved in
what it asked, except review 1 B4(a), whose rule is fixed but whose record cannot carry it (B2).

## Blocking findings

**B1. Case 1 tests "every remaining option's value is infinite", but the note's own rerun reads
"value" as one component of an objective row stated as an order. Under note 46's objective (gain,
then bias relative to g\*), two options that are both below g\* at every reading have bias minus
infinity everywhere, so case 1 fires and sends the decision to the first exit, even where gain,
the row's first component, ranks them and case 2 would decide. No live instance.**

- **What round 2 says** (check item 1).
  - Case 1: "At every reading, every remaining option's value is infinite at the operating point
    … Restart at A1 with the objective for that regime as the decision."
  - The mechanism records "each option's value or finiteness at the operating point, at each
    reading where it differs": one value per option, not one per coordinate or per component of
    an ordered row.
  - Coordinates and orders: "Where an input row sources an order …, rows are compared in that
    order, a tie on a row passing to the next".
  - The rerun of `regime-l-terminal-value`: "at a reading where O0 is gain-optimal and O1 is not,
    O0's value is finite and O1's is not". Gain is finite for both at every reading (it lies in
    [19.80, 20]), so "value" here is the bias. The stored A4 marks both options `finite: false`
    on the same ground. The stored objective row is "gain …, then bias relative to the optimal
    gain g\*".
- **The position** (check item 1). Two options X and Y, g\* = 20, gains derived at 19.90 and 19.95
  for X and 19.85 and 19.88 for Y across two readings. Neither is gain-optimal at any reading, so
  both biases are minus infinity at both readings.
  - Case 1 on the bias, as the rerun reads it: every value is infinite at every reading, so the
    first exit is taken.
  - The comparison by the row's order: X is ahead on gain at both readings, so X dominates Y.
    That is one undominated class with one member: case 2 decides X.
  - Case 1 comes first, so the note's text gives the first exit where its own comparison decides.
    The first exit's reason ("the objective does not rank this decision where the game runs") is
    false here: gain ranks it.
- **Why it is reachable.** Note 46's objective is the binding one for every scheduler decision,
  and its bias is minus infinity for every policy below g\*. A decision between two policies
  neither of which reaches g\* is the shape `regime-l-terminal-value` would have at its "neither
  is gain-optimal" readings. Under W1 an input the rules reach counts.
- **Related.** "Two infinite values of the same sign are equal" says nothing on values of
  opposite sign. Case 1 would also fire on X = +∞ and Y = −∞ at every reading, where X dominates. And with S
  excluded and one remaining option, infinite at every reading, case 1 fires before cases 2 and 3,
  which would land the only option that meets the constraint.
- **For a pass:** state case 1 on the comparison, not on a per-option value. For example: case 1
  fires when, at every reading, infinite values on a coordinate (or a component of an ordered row)
  leave every pair equal on it and every later coordinate is equal too. Otherwise an infinite
  value is compared like any other, as the note already says. Record finiteness per coordinate (per
  component of an ordered row) in the mechanism, and recheck `regime-l-terminal-value` under it
  (its result, not case 1, should stand).

**B2. The rule now drops an unbounded part member by member, but A4's family records give only
four answers (none, some, every member past a stated parameter value, all). These cannot say
which members "some" covers. On review 1 B4(a)'s family, the tool cannot compute the drop that
the rule states. No live instance.**

- **What round 2 says** (check item 2).
  - "it is dropped when an option outside the part dominates it, member by member, so a part that
    two options dominate piece by piece is dropped whole."
  - "A4 records both directions: which members of the family the option dominates (none, some,
    every member past a stated parameter value, or all)". The tool "computes the closure, drops
    dominated options and dominated members of unbounded parts" from that artefact.
- **The position** (check item 2). Review 1 B4(a)'s family: P_n = (1 − 1/n, 0) and
  Q_n = (0, 1 − 1/n), with A = (1, 0) as S and B = (0, 1). The family's U is empty, so all of it is
  an unbounded part.
  - From the members, no member survives: A dominates every P_n and B every Q_n. The part is
    dropped whole, and A and B are left unseparated, so case 6 builds an ask. That is the rule's
    text.
  - From the records: A dominates "some" members, and B dominates "some". "Every member past a
    stated parameter value" does not fit a family with two ends. Two "some" answers do not show
    that the dropped sets cover the part. So the tool either keeps the part (case 4, the first
    exit) or has no case. The note says neither that "some" is an incomplete table that the tool
    refuses, nor how the tool would know.
- **Within one chain** the four answers suffice: an option that dominates members past some
  parameter of a rising chain dominates all of it. The gap needs two or more ends, as in a
  family with two parameters (a length limit and a repetition limit together, the kinds
  `pick-star-size-bound` lists).
- **For a pass:** make the record name the dominated members (for each end of the part, the
  parameter values past which the option dominates them), or say that the tool refuses a "some"
  record as an incomplete table, as it refuses an underived pair kind.

**B3. Round 2 sends every stop with S out and nothing landed to note 109, cases 5 and 6's
not-determined row included. Note 109's derivation and route were narrowed in the same commit to
candidates that no fact separates. In those two positions a fact does separate the candidates, so
note 109 routes them to a criterion search and a possibly permanent hold, where case 5 says
"measure" and CLAUDE.md rule 2 says "send follow-ups". No live instance.**

- **What round 2 says** (check item 3).
  - Note 111: "Whenever a case stops with S out and no setting landed (it can happen in every case
    but case 2 and case 3 with one member, including case 6's not-determined row), … what replaces
    it is note 109's question."
  - Case 5 with S out ends with "the decision stays where it is and is evaluated again when a
    measurement or a source narrows the range".
  - Note 109 governs "wherever note 111 stops with it out and no setting landed", and "this note
    covers only its not-determined row" for case 6.
  - Note 109 §2 item 3: "**Which candidate is a choice among undominated options that no fact
    separates.** Where a fact separates two candidates, note 111 case 6 asks it. What is left here
    are candidates that are traded off, tied, more than two, or none at all beside an unbounded
    part."
  - Note 109 §3: "It is not an ask. Its answer turns on which criterion is used … It is the first
    exit's question … Where no such source exists, the held state is permanent."
  - CLAUDE.md rule 2: "apply each answer by its outcome table, and send follow-ups until the
    decision is taken".
- **Case 6's not-determined row with S out.** The two candidates are still separated by the open
  fact; a partial answer narrows it but does not decide it. By rule 2 the next step is a follow-up
  ask on the same fact. Note 109 takes the position into its scope and then says it is "not an
  ask", that its answer "turns on which criterion is used", and that without a source the hold is
  permanent. None of that is true here: the answer turns on the fact, and a later answer can land
  a candidate.
- **Case 5 with S out.** The two candidates are separated by a measured input. Case 5's route is
  the measurement. Note 109's route is a search for a criterion, and its §2 item 3 list (traded
  off, tied, more than two, none) leaves this position out.
- **What changes.** In both positions S runs whichever note governs, so the act today is the same.
  What differs is what the procedure does next: a follow-up ask or a measurement, against a
  criterion search that may declare the hold permanent. That is what review 2 B1 found on
  case 7, now moved to note 109.
- **For a pass:** have note 111's single test route S-out stops by what separates the candidates:
  a measured input stays with case 5's measurement, an open fact stays with case 6's ask and its
  follow-ups (S running, stated), and only candidates that nothing separates go to note 109. Or
  widen note 109 §§2 and 3 to say that in those two positions its route is the measurement or the
  follow-up, and the hold is not permanent while one is pending.

**B4. Note 109's one stored instance, `pick-star-ports`, is held with "S runs" and, failing a
source, "S keeps running". S stops being runnable once note 104 §§3 and 4 land, because the set
pick is replaced by an ordered group. Note 104 §5 then lands (H)'s `*` clause as an interim that
"is not derived", is dominated, and has no source. That is the act note 109 §3 says only a source
can supply. Note 109 has no rule for a held S that a sibling landing removes, and the two notes
disagree on what will run. Live instance: `pick-star-ports` (note 104 round 9, in flight).**

- **What notes 109 and 111 say** (check item 4).
  - Note 109 §1: "`pick-star-ports`: S is dominated, … and no option is undominated (note 111 case
    4). S runs." §4: "On the stored instance, note 104 (for `pick-star-ports`) is where that source
    is sought."
  - Note 109 §3: "What can supply the source: … Nothing else can (CLAUDE.md rule 1). Where no such
    source exists, the held state is permanent: S keeps running".
  - Note 111, "On the cases": "case 4, the first exit, as note 104 §5 does; S runs, dominated (note
    109)". The Why: "A4 never lands a dominated or excluded S. Keeping S while no setting is landed
    is not a choice of S but the absence of a landing".
- **What note 104 does** (check item 4).
  - §5: "**The interim: what the published law runs at `*` ports meanwhile.** §§3–4 cannot run
    without some `*` clause, and no derivation here chooses one. The interim is (H)'s clause …
    It is not derived, and it is not the status quo of this section's record, which is (S)".
  - "Its cost is stated. Under the menus rule it is the lowest ordered option, below (H\*) at
    1,040 bank contexts in 44 types." So the interim is dominated.
  - §6, handed on: "2. Publish (H) as the `ports` law … with its `*` clause marked as §5's
    undecided interim"; "3. Make `ItemView.tsx`'s pick an ordered group".
  - The draft's own A1 decides "Under an ordered pick, which lists … are legal at a '*' port", and
    its S is "the renderer's set pick" (`sameSet` in `ItemView.tsx`).
- **The conflict.**
  - Once `pick-set-or-ordered` (case 2: ordered) and `pick-fixed-ports` (case 2: (H)) land, the
    set pick is gone. The held S of `pick-star-ports` cannot keep running, so note 109 §3's
    permanent hold is not available for its own stored instance.
  - Something must run at `*` ports. Note 104 lands a dominated, unsourced option. Note 109 §3 and
    CLAUDE.md rule 1 say nothing but a source can choose among replacements, and note 111's Why
    says no answer can select a dominated option.
  - Either note 109 needs a rule for this position (S held, then made unrunnable by another
    decision's landing, with no undominated option to land), or note 104 §5's interim breaks
    note 109. As written, the two notes give different acts for the same landing place once note
    104 passes.
- **Why it is live.** Note 104 is in review now (round 9), and its decisions take effect when it
  passes. Its §6 hands the publication of the interim to the grade 4 thread.
- **For a pass:** note 109 states what runs when a held S is removed by another decision's
  landing and no undominated replacement exists (an unbounded part, as here). It says whether an
  unsourced interim may then be landed, which one, and with what statement, and its §1 says so for
  `pick-star-ports`. If its answer refuses note 104 §5's interim, that is handed on to note 104.

## Earlier findings (reviews 1 and 2 of note 111), one by one

| Finding | Status in round 2 | Live? |
|---|---|---|
| r1 B1: cases 5 and 1 end with S out, unnamed; case 5 has no end state | Resolved. One test names every S-out stop; case 1 says an excluded S is not a remaining option; case 5 ends with "evaluated again when a measurement or a source narrows the range". The routing it adds is B3 | no |
| r1 B2: case 1's quantifier; no value in A4's record; `regime-l-terminal-value` not rerun | Resolved: "at every reading", with its reason; the mechanism records each option's value or finiteness; the draft is rerun (case 6). What "value" means on an ordered row is B1; the rerun's A6 claim is E2 | no act (note 75) |
| r1 B3: `lesson-refusal-cap`'s S does not run | Resolved: stale S, three tries per site landed at case 2 after note 68 §5; out of note 109's instances, cited as §3's narrowing route | no |
| r1 B4: family records cannot drop a part dominated piece by piece (a), or show a part dominating S (b) | (b) resolved: both directions are recorded. (a) resolved in the rule ("member by member"), open in the record (B2) | no |
| r1 B5: `pick-reading`'s S against the ordered class not derived on `evidence` | Resolved: the pair is not derived, the tool refuses the stored A4, no case is claimed, and note 109 §1 says whether it is an instance is not determined | not determined |
| r1 E1: the unbounded part's definition includes U; "drops every dominated option" | Resolved: "the members outside U that no element of U dominates"; members are not dropped for domination within the part | — |
| r1 E2: a tied class "landed" | Resolved: "the decision is narrowed to the class … nothing is landed, and S runs" | — |
| r1 E3: `pick-reading`'s two readings of 7(b) | Resolved: "give the same comparison … so they are not A2's exit" | — |
| r1 E4: note 109's unreachable case-4 branch; where asking over more than two classes is held | Resolved: note 109 no longer lists case branches; case 7's research note holds that question | — |
| r1 E5: note 109's "not a choice of S" | Resolved: §3 states the cost of a permanent hold | — |
| r2 B1: case 7 holds, unasked, an S dominated by two candidates unseparated on a fact | Resolved: case 6 takes "S is out and C(S) is exactly those two classes"; its not-determined row leaves S running and says so. Its claim about each determined answer is E1; where note 109 then routes the not-determined row is B3 | no |
| r2 B2: no record of a part member dominating an outside option; tool lands (H_D) on `pick-star-ports` | Resolved. From the records in both directions, (O_L)'s members dominate (H_D) ("below (O_L) for every L beyond its length"), (H_D) is dropped, and case 4 follows, as the note says | was live; resolved |
| r2 B3: case 1's quantifier; `regime-l-terminal-value` not rerun | Resolved as r1 B2 (B1 and E2 here) | no act |
| r2 B4: cases 1 and 5 can stop with S out, unnamed | Resolved by the single test | no |
| r2 E1: `lesson-refusal-cap` runs three tries | Resolved as r1 B3 | — |
| r2 E2: a tied class "landed" | Resolved as r1 E2 | — |
| r2 E3: "two" classes traded off in case 4 | Resolved: "some pair of undominated classes is traded off, however many classes there are" | — |
| r2 E4: case 5 when the input cannot be measured | Resolved: the decision stays and is evaluated again when a measurement or a source narrows the range | — |

## Checked (holds)

- **Each stored draft's exit under round 2** (by hand from the stored A1 to A4):
  - note 102: A2's exit under note 105 R1 and R3. On its own A4, options 3 and 4 are out, S is
    dominated by option 2 alone, and C(S) = {option 2}, so case 3 lands it. The restart pair turns
    on the two readings of "act": A2's exit again;
  - `pick-set-or-ordered`: S fails 7(a) and, by the model row, counts no binding alternatives, so
    its menu is not above an ordered pick's. One undominated option: case 2;
  - `pick-fixed-ports`: (H) contains every other ordered option's menu, equal on `fidelity`:
    case 2;
  - `pick-star-ports`: (O_L) has U empty and is an unbounded part. Its members dominate (H_D)
    (record "all"), and through the nesting every finite ordered option. The finite options
    dominate S. No undominated class is left, and C(S) is empty: case 4. S runs today, dominated
    (but see B4 on what runs once note 104 lands);
  - `pick-reading`: S's `evidence` value is not stored, so the pair is not derived and the tool
    refuses the A4. No case, as the note says;
  - `lesson-refusal-cap`: S is excluded by finiteness, and every finite bound ties (the `N = k`
    families tie member by member), so one tied class is left: case 3, narrowed. The draft is stale
    (three tries per site were landed at case 2 after note 68 §5). E4 is on the wording;
  - `regime-l-terminal-value`: case 1 does not fire (at a reading where one planner is
    gain-optimal its bias is finite). The pair is unseparated on open facts with S = O0 in a
    class: case 6, to A5. Whether A6's exit stops it is E2. No act turns on it (note 75);
  - `carrier-per-act`: one class of two tied members with S in it, S feasible: case 4;
  - `pick-mixed-signatures`, `carry-learning-cost`, `pick-star-size-bound`,
    `puzzle-set-standard`: no A4;
  - review 20's S = (1, 0), D = (2, 1), E = (0, 3): C(S) = {D}, case 3 lands D, and the restart is
    case 4 (D and E traded off) with D running.
- **Case 6 with S out** (dominated case): every determined answer that selects a one-member class
  lands an option that is at least as good as S on every reading. The not-determined row is the
  state case 7 would leave, so the ask is at least as good as holding at every answer.
- **Case order.** A position with S out and C(S) two classes unseparated on a measured input meets
  case 5 before case 6, and with "both" (a fact and an input) it meets case 5 first, which
  measures before asking. That is consistent with note 107 R1 and CLAUDE.md rule 9.
- **Note 109 §2** items 1, 2 and 4 follow from note 105 §3 item 2 and review 18's count. §3's cost
  sentence states the limit rule 1 sets.
- **Method and commit.** Round 2 is method (a), alternating with round 1's (b) (note 103 R2). The
  commit puts side items in the same commit as the defect fixes, which R3 asks to keep apart. It
  lists them in the body so that M14 can count them, as review 20 E4 allowed for round 1.

## Editorial (no change to an act on a stored case)

- **E1. Case 6 and the Why say each determined answer "lands a candidate at least as good as S on
  every reading".** That is false in two positions the case takes. With S excluded, S is compared
  with nothing; the candidate meets the constraint S fails. With a selected class of tied members,
  nothing lands: the first exit takes the choice within it, and S runs, out. Note 109's "in case
  6, only its not-determined row" misses the second position too. Say "lands, or narrows to, a
  candidate class that dominates S or meets the constraint S fails", and widen note 109's
  parenthesis.
- **E2. `regime-l-terminal-value`: "the stored derivation's 'every answer would land in a
  no-decision row' is A6's exit, which stops it there".** The stored reason is about the gain
  difference only: "Only the long-run gain each planner induces through its extras … no cut beats
  it". Case 6's unknown is the comparison over the open facts, which planner is gain-optimal among
  them. The stored derivation gives no argument that an answer on that would land in a no-decision
  row. Say that it reaches A5, and that whether A6's exit stops it is not derived. No act turns on
  it.
- **E3. Note 109 §2 item 3's list of what is left** (traded off, tied, more than two, none beside
  an unbounded part) leaves out case 1's excluded S with every remaining option infinite. That
  position is reached through the single test. It is "tied" only if the infinite values are equal.
  Name it, or say it falls under "tied" (and fold in B1's fix).
- **E4. Families: "U as one tied class is a best member; a finite U enters as its members; an
  infinite U is a frontier, which counts as more than two classes".** An infinite U that is one
  tied class (`lesson-refusal-cap`'s `N = k` family, every k tied) meets both the first and the
  third clauses. The rerun uses the first. Write "an infinite U of more than one class".

## Handed on

- If note 109's answer to B4 refuses an unsourced interim, note 104 §5 and its §6 step 2 (the
  grade 4 translate stage) need the same change. This is for the author of notes 109 and 111 to
  carry; no stage acts on it until then.
