# Theory review 3 of note 111: A4's comparison of options and its exits (round 2, reader A)

- **Reviewer:** thread "Review note 111 round 2 (reviewer A)", reader A of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 3: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 4).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) round 2 and
  [note 109](../../theory/109-held-status-quo-resolution.md), both at `2dde6f69` (method (a) of
  note 103 R2, patched for reviews 1 and 2), with the commit body's account of the side items.
- **Checked against:**
  - `docs/research-asks.md` A2 to A6 and `procedure/ask.py`; every draft under `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2 and 11 to 14; decisions 2026-11-26 "Research asks are constructed, not
    checked", "A lesson item allows three tries at each commit site" and the regime-L decision that
    adopted note 75; 2026-11-30 "A question a well-defined question can settle goes to the
    researchers" and "Two independent reviewers read each review round of a theory note";
  - notes 46 (§7, R3), 68 (§§4, 5), 75, 95, 102 (its A4), 103 (R2, R3), 104 (§§3 to 5), 105
    (§3, R3, R4, R7, R8) and 107 (R1);
  - reviews 1 and 2 of note 111, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-3-check.py`](111-a4-comparison-exits-review-3-check.py)
  (same directory; reads git objects only) prints every quote below, implements §2's cases 1 to 7
  on finite tables (an unbounded part as a truncated chain that is never thinned from inside), and
  reruns each stored draft with an A4 from tables entered from its stored text. I also read each
  stored A1 to A4 by hand, and note 102's A4.

## Question

Does round 2 resolve every finding of reviews 1 and 2? Does §2 give the right exit on each stored
draft and on the inputs its own rules reach? Does every stop with the status quo out and nothing
landed say so and point to note 109, and does note 109's narrowed scope match?

## Verdict

**Not accepted.**
- **B1** is blocking, with a **live instance**: `regime-l-terminal-value`. The rerun classes it
  without checking its constraint rows. O0 fails the draft's own `discount` row, so §2 decides O1
  (case 2), or, if the row's last clause is read as an allowance, the row has two readings and the
  draft stops at A2's exit. Neither is the stated "case 6, stopped by A6's exit". **No act
  changes**: O1's line is what the regime-L decision landed after note 75.
- **B2** is blocking, with **no live instance**. §2 does not say whether a member of an unbounded
  part that dominates S is a candidate. Read as "On the cases" reads it for `pick-star-ports`,
  case 3 lands an option that members of the part are traded off with, a choice among
  undominated candidates.
- **E1 to E3** are editorial. None changes an act on a stored case.

Every blocking finding of reviews 1 and 2 is resolved in rule. Review 1 B2's and review 2 B3's
rerun of `regime-l-terminal-value` was done, but its result is B1 here. Every editorial finding of
reviews 1 and 2 is resolved. See "Earlier rounds' findings".

B2 has no stored instance, but it is reached from a table of the kind §2 quantifies over (a family
beside an outside option), so W1 counts it: "An input the tool's own rules reach from a state
ordinary use produces counts as ordinary use".

## Blocking findings

**B1. `regime-l-terminal-value` is rerun without its constraint rows. O0 fails the draft's
`discount` row, so §2 excludes O0 and case 2 decides O1. If the row's last clause is read as
allowing δ = 1/180, the row has two readings that give different exclusions, which §2 sends to
A2's exit. "Case 6, stopped there by A6's exit" is neither. Live instance; no act changes.**

- **What round 2 says** (check item 1). "Case 1 therefore does not fire: the pair is unseparated
  on open facts with S = O0 in a class, case 6, and the stored derivation's 'every answer would
  land in a no-decision row' is A6's exit, which stops it there."
- **What §2 says about constraints.** "An option that fails a sourced constraint (an input row of
  kind constraint) is out, with the row named, and is compared with nothing." Also: "Two readings
  of what a source says are not readings but A2's exit (R3)."
- **The draft's row.** `discount`, kind `constraint`: "a discounted planner is acceptable only as
  an approximation of the bias criterion with a stated bound on its loss against it; delta =
  1/180 is provisional" (note 46 §7).
  - O0 is "discounted daily integrals at delta = 1/180". O1 is "undiscounted", so the row does not
    apply to it.
  - O0's stored value states no loss bound against the bias criterion. It says the bias is "minus
    infinity unless the planner is gain-optimal". The stored derivation never reads the row
    (check item 1).
  - So O0 fails the row. With O0 out, O1 is the only option left. Case 1 does not fire (O1 is
    finite at the reading where it is gain-optimal). Case 2 decides O1 (check item 1: "case 2
    (decide O1)").
- **The other reading.** "delta = 1/180 is provisional" can be read as a licence to run O0 until
  a bound exists. Under that reading O0 meets the row, and the pair is case 6, as round 2 says.
  The two readings give different exclusions, so by §2's own term rule the draft stops at A2's
  exit before A4. Note 46 §7 has since struck that clause for this regime ("δ = 1/180 stays
  provisional only outside both regimes"), which leaves only the first reading.
- **What happened.** The regime-L decision that adopted note 75 gives the reason in the first
  reading's terms: "the discounted scoring guarantees nothing against it and has no stated loss
  bound (note 46 §7)". It landed the undiscounted improvement step, which is O1's line. So under
  the first reading, §2 computes what was in fact landed. Round 2 instead computes a stop with S =
  O0 running.
- **Even inside case 6, the A6 exit is not argued.** A6's exit needs derivations that "make it
  likely that every answer lands in a no-decision row". The stored sentence gives a different
  reason: "The difference is at most the shared free guarantee (0.20 nodes on L2). Both options
  attain that bound by the certificate alone, so no cut beats it". That is a bound on how much
  the gains differ, not a reason the answer would be undetermined. Under §2 the draft's sourced
  order (gain, then bias) makes any strict gain difference an "ahead", so a determined answer
  selects a class whatever the size of the difference.
- **Why this is blocking.** Review 1 B2 and review 2 B3 asked for this draft to be rerun under
  the result. The rerun gives an exit that §2's own exclusion rule does not give. §2's residual
  lists what readers check: pair kinds, family arguments and records, row forms, and learner
  ranges. It does not list whether each option was checked against every constraint row, and
  that is the step this rerun skipped.
- **For a pass:** rerun the draft with its constraint rows. State O0's exclusion by `discount`
  and case 2, or the two readings and A2's exit. Add "each option against every constraint row"
  to the residual, so that readers check exclusions as they check pair kinds.

**B2. §2 does not say whether a member of an unbounded part that dominates S is a candidate.
`pick-star-ports`'s "C(S) is empty" treats such members as not candidates. Under that reading,
case 3 lands an outside option that is traded off with members of the part that also dominate S.
The case's own Why says this never happens: "it is the only candidate". No live instance.**

- **What round 2 says** (check item 2).
  - "**The candidates** C(S): if S is dominated, the undominated classes that dominate it".
  - "Members of an unbounded part are dropped only as the family records say …, never for being
    dominated within the part." Kept members are not dropped, but nothing says they are
    undominated classes.
  - The family records "also decide whether S is out and which classes are in C(S)". That
    suggests members of the part that dominate S are in C(S).
  - On `pick-star-ports`: "No undominated option is left and C(S) is empty: case 4". Yet every
    (O_L) is an ordered option, and S is dominated by every ordered option. So this sentence
    treats the part's members as not candidates.
  - Case 3: "S is out and C(S) is one class. With one member, that member is landed … it is the
    only candidate, so no choice among candidates is made".
- **The table** (check item 2). Two objective rows and one reading. S = (0, 0), X = (0, 1), and a
  family F_n = (1 − 1/n, 0), rising without a maximum.
  - U is empty, so the family is an unbounded part. No outside option dominates any F_n, so none
    is dropped.
  - Every F_n dominates S, X dominates S, and X is traded off with every F_n.
  - If the part's members are not candidates (the `pick-star-ports` reading), C(S) = {X}. Case 3
    comes before case 4, so X is landed. But every F_n is also at least as good as S everywhere
    and better on one, and the F_n are traded off with X. Landing X picks among undominated
    candidates, which the Why reserves for case 7 and note 109 ("a choice among undominated
    options"). Case 4 ("An unbounded part remains; or some pair … is traded off") is the exit the
    rule's own reasons give.
  - If the part's members are candidates (the records sentence), C(S) has more than one class,
    case 3 does not fire, and case 4 does. Then `pick-star-ports`'s "C(S) is empty" is wrong in
    its words, though its case (4) is the same.
- **On the stored drafts.** `pick-star-ports` gives case 4 under both readings (check item 2), so
  no act changes. No stored draft has an undominated outside option beside an unbounded part that
  dominates S. A family with an outside option traded off with it is the shape
  `pick-star-size-bound`'s A1 lists (length and repetition bounds as separate options), so it can
  be reached.
- **For a pass:** say that each member of an unbounded part that dominates S is in C(S), so case 3
  fires only when no such member exists. Then reword `pick-star-ports` ("C(S) is the part's
  members; case 4"), or give the other reading and a reason case 3 may land past members of the
  part that dominate S.

## Earlier rounds' findings (note 111 reviews 1 and 2)

- **Review 1 (round 1, reader A).**
  - **B1 is resolved.** One test now covers every stop: "Whenever a case stops with S out and no
    setting landed … the note that stops the construction or holds the ask says that S runs and
    why it is out". Case 1 says "an excluded S is not a remaining option". Case 5 now has an end
    state: "the decision stays where it is and is evaluated again when a measurement or a source
    narrows the range". Note 109's **Governs:** line uses the same test. See E2 for note 109's §2
    list.
  - **B2 is resolved in rule, and its rerun is B1 here.** Case 1 now holds "At every reading" and
    gives its reason. A4's artefact now lists "each option's value or finiteness at the operating
    point, at each reading where it differs". My table (check item 1) confirms that case 1 does
    not fire on the draft.
  - **B3 is resolved.** `lesson-refusal-cap`'s status quo is called stale, and three tries per
    site are said to have been landed at the second exit after note 68 §5's range. The draft is
    out of note 109's instances and is cited as §3's narrowing route. On its stored A4, case 3
    narrows to the tied finite bounds (check item 4).
  - **B4 is resolved.** (a) Parts are dropped "member by member, so a part that two options
    dominate piece by piece is dropped whole". On review 1's chains P_n and Q_n, A and B drop the
    whole part, and case 6 is left with S = A. (b) Records now run in both directions ("which
    members dominate the option"), so a part that dominates S is seen. What C(S) then holds is B2
    here.
  - **B5 is resolved.** `pick-reading` claims no case. The mechanism says "A pair whose kind A4
    has not derived is a form refusal". With S's least e below or above 0.5, the case would be 3
    or 4 (check item 4). Note 109 §1 lists the draft as not determined.
  - **E1 is resolved.** The part is "the members outside U that no element of U dominates", and
    members are "never [dropped] for being dominated within the part".
  - **E2 is resolved.** A tied class "is narrowed to the class … nothing is landed, and S runs".
  - **E3 is resolved.** `pick-reading`'s two readings of rule 7(b) "give the same comparison … so
    they are not A2's exit".
  - **E4 is resolved.** Note 109's case list is replaced by the single test. Case 7's research note
    is "also where the question of asking over more than two classes is held", and note 109 points
    to it.
  - **E5 is resolved.** Note 109 §3 states the permanent hold's cost: it "keeps the one act that no
    criterion of note 105 §3 item 2 prefers to any candidate".
- **Review 2 (round 1, reader B).**
  - **B1 is resolved.** Case 6 also takes "S is out and C(S) is exactly those two classes", and
    its not-determined row "lands nothing: S runs, out, as case 7 would leave it". The Why gives
    the reason (rule 2). Note 109 §2 item 3 is narrowed to candidates "that no fact separates".
    See E1 for two wordings this left behind.
  - **B2 is resolved.** Both directions are recorded: "An outside option that some member of the
    family dominates is dropped". `pick-star-ports` computed from the records gives case 4 (check
    item 2). C(S)'s membership is B2 here.
  - **B3 is resolved in rule:** the quantifier, its reason and the rerun are all there. The
    rerun's result is B1 here.
  - **B4 is resolved,** by the single test (as review 1 B1).
  - **E1 is resolved,** as review 1 B3. **E2 is resolved,** as review 1 E2.
  - **E3 is resolved.** Case 4 now reads "some pair of undominated classes is traded off, however
    many classes there are", and case 7 reads "pairwise unseparated". With more than two classes,
    an undominated pair is either traded off or unseparated, so cases 4 and 7 partition them.
  - **E4 is resolved.** An input the project cannot measure leaves the decision where it is until
    a measurement or a source narrows the range.

## Checked (holds)

- **The stored drafts under round 2** (check item 4, and by hand from each stored A1 to A4):
  - `pick-set-or-ordered`: case 2 (the ordered pick), as note 104 §3 decides.
  - `pick-fixed-ports`: case 2, (H), as note 104 §4 decides.
  - `pick-star-ports`: case 4 under both readings of B2, with S running dominated (note 109), as
    note 104 §5 does.
  - `pick-reading`: form refusal (the S-ordered pair is not derived). It would be case 3 or 4
    depending on S's least e.
  - `lesson-refusal-cap`: on its stored A4, S is excluded and the finite bounds tie (the k-family
    is closed, with one tied U), giving case 3 with a tied class. What runs is three tries per
    site, landed at case 2 after note 68 §5.
  - `carrier-per-act`: one tied class with S in it, giving case 4.
  - `regime-l-terminal-value`: B1.
  - `pick-mixed-signatures`, `carry-learning-cost`, `pick-star-size-bound` and
    `puzzle-set-standard`: A1 only.
- **102** (text unchanged since round 1). Options 3 and 4 are excluded, S is dominated by option
  2 alone ("both accept the same acts wherever S commits"), C(S) is option 2, and case 3 lands it.
  The restart pair turns on the two readings of "act": A2's exit.
- **Cases 4 and 7 are exhaustive for more than two classes.** Two undominated classes neither
  dominate each other nor tie, so each pair is traded off or unseparated.
- **Case 6 with a dominated S** is reached only when both classes dominate S. When only one does,
  case 3 lands it first, and the restart (with it as S) is case 6 with S in a class. That is
  review 20's D and E pattern, and it holds.
- **Case 1's reason.** With X = (−∞, 5) and Y = (−∞, 3) at two readings, X dominates and case 2
  decides it. "At every reading" keeps that.
- **Method.** Note 111's status line states method (a), which alternates correctly with round 1's
  method (b) (note 103 R2).

## Editorial (no change to an act on a stored case)

- **E1. Case 6 with S out: two wordings miss a tied class and an excluded S.**
  - Case 6 says "each determined answer lands a candidate at least as good as S on every
    reading", and the Why says "every determined answer lands an option better than S". A
    determined answer that selects a class with tied members lands nothing: it "is followed by the
    first exit for the choice within it", and S keeps running, out. And an excluded S "is compared
    with nothing", so a candidate need not be at least as good as S on every reading. It meets
    the constraint S fails. Case 3 already says "or S breaks a constraint it meets". The ask is
    still at least as good as holding at every answer, so the conclusion stands.
  - Note 109 says that in case 6 its question arises "only [in] its not-determined row". The
    tied-class answer is a second such position. The single test in note 111 covers it, so only
    the gloss is wrong.
- **E2. Note 109 §2 item 3 does not list case 5's position.** Note 109 governs every stop with S
  out (its **Governs:** line), and that includes case 5. Case 5 can stop with S out when two
  candidates flip over a measured input that cannot be measured to a separating value. Item 3
  lists what is left as "candidates that are traded off, tied, more than two, or none at all
  beside an unbounded part", and §3 sends all of it to the first exit as a choice of criterion. For
  case 5's position the route is note 111's own: measure, or wait for a source that narrows the
  range. Say that in §2 item 3, or list case 5 there with that route.
- **E3. The commit body says the side items "sit on the same lines as these fixes, so they could
  not go in a separate commit (note 103 R3)". That is not true of two of them** (check item 3):
  - case 4's line changed only by review 2 E3's words ("two undominated classes are traded off" →
    "some pair of undominated classes is traded off, however many classes there are");
  - note 109 §3's paragraph changed only by review 1 E5's sentence (the stated cost).
  Each could have been its own commit. The body lists all the side items, so M14 can still count
  them, and no act turns on it. The next round should split them where the lines allow it.

## Handed on

None. Every finding is on the text of note 111 or note 109.
