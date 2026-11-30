# Theory review 5 of note 111: A4's comparison of options and its exits (round 3, reader A)

- **Reviewer:** thread "Review note 111 round 3 (reviewer A)", reader A of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 5: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 6).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) round 3 at
  `e2542f43` (method (b) of note 103 R2: §2 rederived from "Exclusions" on), and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `8b179e36`, its own commit.
- **Checked against:**
  - `docs/research-asks.md` A1, A4 to A6; every draft under `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2, 9 and 11 to 14; decisions 2026-11-30 "Grade 4's ports pick is ordered,
    with (H) on unmixed signatures (note 104)", "A question a well-defined question can settle goes
    to the researchers" and "Two independent reviewers read each review round of a theory note";
  - notes 46 (§7), 68 (§§4, 5), 75, 102 (its A4), 103 (R2, R3), 104 (§§3 to 6, adopted), 105
    (§3 items 1 and 2, R3 to R8) and 107 (R1);
  - reviews 3 and 4 of note 111, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-5-check.py`](111-a4-comparison-exits-review-5-check.py)
  (same directory; reads git objects only) prints every quote below and implements §2's
  comparison and cases 1 to 6 for finite option sets (no families), which it runs on the tables of
  B1 to B3. I reran §2 by hand on note 102's A4 and on each stored draft with an A4.

## Question

Are the findings of reviews 3 and 4 resolved as the governing texts require? Does round 3 give
the right case on the stored drafts and on the inputs its own rules reach, and does every
position with the status quo out and nothing landed get a route that exists and fits it?

## Verdict

**Fail.** Three blocking findings, none with a live act change (B1 bears on the live
`pick-star-ports` interim, whose act it does not change). Four editorial items. Every blocking
finding of reviews 3 and 4 is resolved in what it asked except review 4 B3, whose routing
paragraph is written but promises a route the case order does not reach (B2), and review 4 B4,
whose rule leaves the removing decision's choice unconstrained (B1).

## Blocking findings

**B1. Note 109 §2 item 5 lets the decision that removes S put any setting in its place, stated
"not derived, with its cost", even an option of the held decision that another of its options
dominates. Note 105 §3 item 2 says a dominated act is never chosen, and neither note 109 nor note
111's Why says why that landing is exempt. Reachable; on `pick-star-ports` no act changes,
because every option there is dominated.**

- **What round 3 says** (check item 1).
  - Note 109 §2 item 5: "This note does not choose that setting: the decision that removes S
    does, and states it. Where no source chooses it either, the decision states it as not
    derived, with its cost, as note 104 §5 does for (H)'s `*` clause."
  - Note 111, "What runs": "the setting that landing puts there is what runs, and the held
    decision restarts at A1 with it as S". Its Why: "'Never chosen' … is about choosing. A4 never
    lands a dominated or excluded S. Keeping S while no setting is landed is not a choice of S but
    the absence of a landing".
  - Note 105 §3 item 2: dominated acts are "never chosen: every criterion Milnor compares … satisfies
    strong domination".
- **Why the Why does not cover it.** Putting a setting in S's place is a landing by note 111's own
  definition ("a commit that changes what they hold"), and its setting is one of the held
  decision's options. So it is a choice in that decision's option space, not the absence of one.
- **The position** (check item 1). One coordinate, two readings that differ in an open fact. S =
  (0, 0), A = (3, 1), B = (1, 3), D = (2, 1). A and B dominate S and are unseparated; A dominates
  D. The held decision is case 5, an ask with S running. Another decision's landing now removes
  S. Item 5 lets that decision put D in, stated as not derived with its cost. But A is at least as
  good as D at every reading and ahead at one, so every criterion of note 105 §3 item 2 rejects D
  against A, and A could equally be put in. Item 1 of the same section argues exactly this for a
  held S ("never better than landing a member of C(S)"), yet item 5 sets no such condition.
- **On `pick-star-ports`.** (O_L) has no undominated member and dominates every finite option, so
  every option is dominated and no landing can meet "never chosen". The adopted interim ((H)'s
  clause, decision 2026-11-30 "Grade 4's ports pick is ordered …") therefore breaks no rule that
  any other landing would keep, and no act changes. But neither note derives this. Note 109 §1
  says only that the interim is "dominated by members of (O_L)".
- **For a pass:** item 5 states what may be put in S's place: not an option that another option
  of the held decision dominates while that option could run in its place (note 105 §3 item 2,
  item 1's argument), except where every option is dominated (an unbounded part with no
  undominated member), when any landing is dominated and the choice is stated as a convention with
  its cost. Note 109 §1 then says that `pick-star-ports` is that exception, and note 111's Why
  says that "never chosen" binds a landing that removes S.

**B2. The S-out routing paragraph sends a position whose candidates an open fact separates to
"case 5's ask and its follow-ups", and one a measured input separates to case 4. Cases 4 and 5
need exactly two undominated classes overall, and case 3 comes first. With a third undominated
class beside C(S), neither case builds the route the paragraph names, and note 109's scope
("nothing separating the candidates") excludes the position. No live instance.**

- **What round 3 says** (check item 2).
  - "What comes next depends on what separates the candidates: a measured input stays with case
    4's measurement; an open fact stays with case 5's ask and its follow-ups …; only candidates
    that nothing separates (traded off, tied with no fact between them, more than two classes, or
    an unbounded part) go to note 109."
  - Case 5: "Exactly two undominated classes, unseparated on an open fact, and either S is
    feasible and in one of them, or S is out and C(S) is exactly those two classes." Case 4 also
    needs "Exactly two undominated classes". Case 3 fires on "some pair of undominated classes is
    traded off, however many classes there are".
  - Note 109's scope: "an open fact to its case 5's ask and follow-ups, and only candidates that
    nothing separates come here".
- **Table 2a** (one coordinate, readings differ in an open fact; check item 2). S = (0, 0),
  A = (2, 1), B = (1, 2), D = (3, −1). A and B dominate S; D does not. The classes A, B and D are
  pairwise unseparated. The tool's case is 6 (held, no ask). C(S) = {A, B}, two classes separated
  by a fact, so the routing paragraph says "case 5's ask", which does not exist, and note 109 does
  not take the position. Here holding is right (at r1, D beats A, which an answer "r1" would
  land), but the paragraph's route is wrong, and case 6's research note "looks for sources that
  exclude or separate options", while the paragraph says the fact routes the position.
- **Table 2b** (two coordinates; check item 2). S = (0, 0) at both readings; A = (2, 2) at r1 and
  (1, 1) at r2; B the reverse; D = (3, −1) at both. A and B dominate S and are unseparated on the
  fact; D is traded off with each and does not dominate S. Case 3 fires (the first exit, no ask).
  The paragraph again names case 5's ask. An ask on the fact here would land A or B at every
  determined answer, each dominating S and traded off with D. That is exactly what case 2 does
  when C(S) is one class ("the other options stay options"), so case 5's restriction to two
  classes overall is stricter than case 2's own reasoning, and the position is held with S
  dominated where an ask would improve on it at every answer.
- **The measured-input variants** (A and B flipping on a measured input) have the same defect:
  case 4 does not fire, and the paragraph names its measurement.
- **For a pass:** route S-out stops by the case taken, not only by what separates the
  candidates: say which positions with C(S) separated by a fact or an input cases 3 and 6 hold,
  and where they go (note 109, or case 6's research note with its object stated). Or let cases 4
  and 5 key on C(S) when S is out, with a derivation, as for case 2, that an undominated class
  outside C(S) cannot beat the class an answer selects at that answer (2a shows it can, when it is
  unseparated with the candidates; 2b shows it cannot, when it is traded off with them).

**B3. When every option fails a constraint row, C(S) is empty and §2 takes case 6. Case 6's
research note looks for sources that "exclude or separate options", note 109 §3 looks for a source
that ranks the candidates and otherwise holds S "permanently", and neither looks for what the
position needs: an option that meets the constraints. No live instance.**

- **What round 3 says** (check item 3).
  - "**Exclusions.** Each option is checked against every constraint row. An option that fails
    one is out". C(S) with S excluded is "every undominated class and every member of a remaining
    unbounded part", here none.
  - Case 6: "Otherwise: … or S out with candidates that case 5 does not take." Its research note
    "looks for sources that exclude or separate options".
  - The S-out paragraph routes "candidates that nothing separates" to note 109. Note 109's list
    (traded off, tied, more than two, an unbounded part) no longer names the empty set (round 2's
    "none at all beside an unbounded part" is gone). Its §3: "Where no such source exists, the held
    state is permanent".
- **The position** (check item 3: S, A and B all excluded; the tool computes case 6 with no
  classes and C(S) empty). A source that excludes or separates options cannot help, since there is
  nothing to separate, and no criterion can rank an empty set. The decision lands only when an
  option that meets the constraints is added at A1 ("the options, as a finite list or a stated
  family"), or when a constraint row is shown not to bind (A2). As written, the procedure holds S
  for good while it searches for a source of the wrong kind.
- **Reachable.** A decision whose listed options all fail a sourced constraint arises from an
  ordinary A1 list (as `lesson-refusal-cap` would have, had its finite bounds not been listed).
- **For a pass:** name the empty-candidate position, and send it back to A1 for an option that
  meets the constraints (or to A2 if a constraint row is in question), with S running, out, and
  stated. Say in note 109 that it is not in note 109's scope.

## Earlier findings (reviews 3 and 4 of note 111), one by one

| Finding | Status in round 3 | Live? |
|---|---|---|
| r3 B1: `regime-l-terminal-value` rerun without its constraint rows | Resolved. O0 fails `discount` (no stated loss bound); the struck clause of note 46 §7 is cited, so one reading is left; case 1 decides O1, as the regime-L decision landed. Each option against every constraint row is in the residual and the mechanism. That the stored row still carries the struck clause is E2 | no act (note 75) |
| r3 B2: is a member of an unbounded part that dominates S a candidate? | Resolved: C(S) includes "each member of a remaining unbounded part that dominates it", and case 2 says "(so no member of an unbounded part is a candidate)". `pick-star-ports` reads "C(S) is the part's members … case 3" | no |
| r3 E1: case 6's "at least as good as S" | Resolved: "lands, or narrows the decision to, a candidate class that dominates S or meets the constraint S fails" | — |
| r3 E2: note 109 omits case 5's position | Resolved by narrowing note 109's scope; the measurement stays with note 111 (but see B2) | — |
| r3 E3: side items in the defect commit | Partly: method (b) rewrote §2, so r3 E1, r4 E1, E2, E4 are on rewritten lines and the body lists them. See E4 for note 109's commit | — |
| r4 B1: case 1 on a per-option value; gain then bias | Resolved: the infinite case is gone; infinite values are compared per coordinate and per component of an ordered row; +∞ against lower values is stated. Two options below g\* are ranked by gain (case 1 where one dominates) | no |
| r4 B2: "some" records | Resolved: records state members as conditions on the family's parameters, per end; "some" is a form refusal. Review 1 B4(a)'s two-ended family can be recorded per end and dropped whole | no |
| r4 B3: S-out stops all routed to note 109 | Rule written (the S-out paragraph). Its routes are not reached in positions with a third class (B2) | no |
| r4 B4: note 109 against note 104 §5's interim | Resolved in fact: "What runs" and note 109 §2 item 5 make the removing decision's setting the new S, and note 109 §1 names the adopted interim. What that setting may be is open (B1) | live, no act change |
| r4 E1 | Resolved as r3 E1 | — |
| r4 E2: regime-l's A6 claim | Moot: case 1 now decides O1 | — |
| r4 E3: note 109's list omits equal infinite values | Resolved: "tied with no fact between them (equal infinite values included)" | — |
| r4 E4: an infinite U that is one tied class | Resolved: "an infinite U of more than one class is a frontier". The first clause's wording is E1 | — |

## Checked (holds)

- **Each stored draft under round 3** (by hand):
  - note 102: options 3 and 4 excluded; S dominated by option 2 only; options 1 and 2
    unseparated, so two classes (not case 1) and C(S) = {option 2}: case 2 lands it. The restart
    turns on the two readings of "act": A2's exit;
  - `pick-set-or-ordered`: one undominated option: case 1;
  - `pick-fixed-ports`: (H) contains every other ordered menu, equal on `fidelity`: case 1;
  - `pick-star-ports`: (O_L) is an unbounded part with U empty; its records ("every L beyond its
    length") drop (H_D), and by the nesting every finite option; S is dominated; C(S) is the
    part's members, not one class: case 3. The interim, now landed by decision 2026-11-30, is the
    new S and is dominated by the part: still case 3;
  - `pick-reading`: S's `evidence` value is not stored, so the pair is underived: form refusal,
    no case;
  - `lesson-refusal-cap`: S excluded by finiteness; the finite bounds tie: one class with tied
    members, C(S) that class: case 2, narrowed (E1 on wording). Stale: three tries per site was
    landed at case 1 after note 68 §5;
  - `regime-l-terminal-value`: O0 out by `discount`; O1 the only option: case 1;
  - `carrier-per-act`: one class of tied members with S in it, S feasible: case 3;
  - review 20's S = (1, 0), D = (2, 1), E = (0, 3): C(S) = {D}: case 2 lands D; the restart has D
    and E traded off: case 3.
- **Pair kinds** are exhaustive: a pair is traded off at some reading, or comparable at every
  reading, and then equal everywhere (tie), one-sided (dominates) or two-sided (unseparated).
- **Case order.** Case 1 needs one class of one member and no part, so it never lands past a part
  member. Case 2 with S excluded and one member is reached only with a part, whose members are
  then candidates, so case 2's one-member branch fires only with S dominated (E3). Case 4 comes
  before case 5, so a flip in both a fact and an input is measured before it is asked (CLAUDE.md
  rule 9, note 107 R1).
- **Infinite values.** Under the per-coordinate comparison, A4's original first exit ("infinite …
  for every option") is the tied class of case 3, and note 46's objective ranks options below g\*
  by gain.
- **Note 109 §§2 and 3** follow from note 105 §3 items 1 and 2 and review 18's count, within
  the scope as now written; the adopted decision on note 104 states the interim, its cost and that
  it is undecided, as item 5 asks.
- **Method.** Round 3 is method (b), alternating with round 2's (a) (note 103 R2). Note 109 is in
  its own commit.

## Editorial (no change to an act on a stored case)

- **E1. "A U that is one tied class is a best member".** An infinite tied class read as one member
  meets case 1 ("one undominated class, with one member") and would decide "a finite bound" without
  naming one; read as a class of tied members it meets case 2 (narrowed), which is what the
  `lesson-refusal-cap` rerun uses. Write "enters as one undominated class of tied members".
- **E2. `regime-l-terminal-value`'s stored `discount` row still reads "delta = 1/180 is
  provisional"** (check item 4). The rerun is right to read note 46 §7 as struck for this regime,
  but the tool computes from the stored row, whose text has the two readings that §2 sends to A2's
  exit. Say that the stored row is stale. The rerun also names only O0's check; "each option
  against every constraint row" should show O1 meeting the other seven rows (`continuation`, `day
  log` and so on), as the residual asks readers to check.
- **E3. Case 2's "or meets the constraint S fails"** describes a branch that does not occur for a
  one-member class: with S excluded, every undominated class and part member is a candidate, so a
  one-member C(S) with no part is case 1. It is harmless; say that the one-member branch is
  reached with S dominated, or drop the clause.
- **E4. Note 103 R3.** Note 109's commit carries editorial items (r3 E2, r4 E3) with the
  defect fixes for r4 B3 and B4. They sit on the scope line those fixes rewrite, and the body lists
  them, so M14 can count them; no act turns on it.

## Handed on

- If B1's condition is adopted, note 104 §5's interim is unaffected (every option there is
  dominated), but the adopted decision's "undecided" interim should then cite the exception.
  Nothing for the grade 4 thread to do.
