# Theory review 6 of note 111: A4's comparison of options and its exits (round 3, reader B)

- **Reviewer:** thread "Review note 111 round 3 (reviewer B)", reader B of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 6: reader A of a round takes the first number of the pair, reader B the second.
- **Not read:** reader A's review of this round (review 5).
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) round 3 at
  `e2542f43` (method (b), §2 rederived from Exclusions on), and
  [note 109](../../theory/109-held-status-quo-resolution.md) at `8b179e36`, its own commit.
- **Checked against:**
  - `docs/research-asks.md` A1 to A6 and every draft under `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2, 9 and 11 to 14; decisions 2026-11-30 "Grade 4's ports pick is ordered,
    with (H) on unmixed signatures (note 104)", "A question a well-defined question can settle goes
    to the researchers" and "Two independent reviewers read each review round of a theory note";
  - notes 46 (§7), 75, 103 (R2, R3), 104 (adopted: §§3 to 6 and its status line), 105 (§3, R4,
    R7, R8) and 107 (R1);
  - `interfaces/src/render/ItemView.tsx` (what `pick-star-ports`' landing place runs);
  - reviews 3 and 4 of note 111, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-6-check.py`](111-a4-comparison-exits-review-6-check.py)
  (same directory; reads git objects only) prints every quote below and runs §2's cases on the
  small finite tables of B1 to B3. I reran §2 by hand on each stored draft with an A4 and on note
  102's A4.

## Question

Does round 3 resolve reviews 3 and 4? Does §2 give the right exit on the stored drafts and on the
inputs its rules reach? Does every position where the status quo is out and nothing lands get a
route that fits it, and does note 109's new item 5 give a rule for a status quo another decision
removes?

## Verdict

**Fail.** Three blocking findings, none with a live instance. Five editorial items. Every blocking
finding of reviews 3 and 4 is resolved in what it asked; review 4 B4's resolution (note 109 §2
item 5) is what B1 here is about.

## Blocking findings

**B1. Note 109 §2 item 5 puts no bound on the setting another decision places when it removes a
held S: "This note does not choose that setting: the decision that removes S does … Where no
source chooses it either, the decision states it as not derived, with its cost". Where the held
decision has undominated candidates, this lets a decision place a setting that a candidate
dominates. Through note 111's case 2 on the restart, that unsourced placement then picks between
traded-off candidates, which note 109 §2 item 3 says only a sourced criterion can do. No live
instance.**

- **What round 3 says** (check item 1).
  - Note 109 §2 item 5, quoted above, and "The held position then continues with the new S".
  - Note 109 §2 item 1: "Keeping a dominated S is never better than landing a member of C(S)".
  - Note 111's Why: "A4 never lands a dominated or excluded S. Keeping S while no setting is
    landed is not a choice of S but the absence of a landing". "What runs": "the held decision
    restarts at A1 with it as S".
- **The position** (check item 1). One reading, two coordinates. S = (0, 0); X = (2, 0) and
  Y = (0, 2) are undominated and traded off, and both dominate S. That is case 3, held, with S
  running and the position in note 109's scope (traded off).
  - Another decision's landing removes S. Item 5 lets it place Z = (1, 0), stated as not derived
    with its cost. X dominates Z.
  - The held decision restarts with Z as S. Z is dominated, and only X dominates it, so
    C(Z) = {X}: case 2 lands X.
  - So the choice of Z, which no source made, has chosen X over Y. Note 109 §2 item 3 says that
    choice "is not determined" without a sourced criterion, and two of Milnor's criteria disagree
    on such choices. Placing Y-side settings instead would land Y.
- **Why the removal does not excuse it.** Once S cannot run, a setting must be placed, so the
  Why's "absence of a landing" no longer applies: placing Z is a landing of an option every
  criterion of note 105 §3 item 2 ranks below X. Item 1's argument applies to Z as it does to S.
- **The live instance does not reach this.** On `pick-star-ports` no option is undominated (the
  (O_L) part has no maximum), so every placement is dominated and none decides a choice among
  undominated candidates through case 2; the restart is a different decision (the size bound).
  Note 104's adopted interim stands either way.
- **For a pass:** item 5 states what the placed setting may be where C(S) has undominated
  members, and what the restart does with a placement no source chose (for example, that case 2
  does not land on a restart whose S was placed unsourced, or that the placement is drawn from
  C(S) and is itself the choice note 109 §3 holds). Say which, with its reason, and say that
  where no option is undominated (the live instance) any placement is dominated.

**B2. With S out and more than two undominated classes pairwise unseparated, the routing
paragraph sends the position to note 109 as one "that nothing separates", and note 109 §3 says
it "is not an ask. Its answer turns on which criterion is used … Where no such source exists, the
held state is permanent". The classes are separated by the open fact (or measured input) on which
they flip, and with S in a class case 6 holds the same position as the open question of asking
over more than two classes. This is review 4 B3's defect, left at more than two classes. No live
instance.**

- **What round 3 says** (check item 2).
  - Case 6: "more than two undominated classes, pairwise unseparated; or S out with candidates
    that case 5 does not take. No ask is built … Claude's research note on the decision looks for
    sources that exclude or separate options …; that is also where the question of asking over
    more than two classes is held."
  - The routing: "only candidates that nothing separates (traded off, tied with no fact between
    them, more than two classes, or an unbounded part) go to note 109."
  - Note 109's opening: "where more than two classes remain with S in one, note 111 case 6's
    research note holds the question of asking over them". With S out, its §3 route applies.
- **The position** (check item 2). One coordinate, three readings of one open fact; S excluded;
  A = (3, 2, 1), B = (1, 3, 2), D = (2, 1, 3). Every pair is unseparated, so case 6. A correct
  answer about the fact puts each reading on one side, and at each reading one class is best.
  - With S in a class (S = A), case 6 holds it with the multi-class ask question open.
  - With S excluded, note 109 calls it a criterion question, not an ask, and allows a permanent
    hold.
  - The two positions differ only in S. What separates the candidates is the same fact.
- **The same holds over a measured input.** Three classes that flip over a measured input are
  case 6, not case 4 ("exactly two"), though a measurement narrows a range whatever the number of
  classes (note 107 R1). With S out they go to note 109 too.
- **The Why disagrees with the routing.** It says case 6 holds "a choice among candidates for
  replacing S that no fact separates". With S out, case 6 is reached only with more than two
  classes or with no candidates (B3): any candidates that no fact separates are traded off, tied
  or an unbounded part, which is case 3.
- **For a pass:** route S-out with more than two classes to case 6's research note (the
  multi-class ask question) and, over a measured input, to the measurement, as with S in a class;
  drop "more than two classes" from the routing's and note 109's lists, and correct the Why.

**B3. When every option fails a constraint row, §2 reaches case 6 with no undominated class and
C(S) empty, and nothing routes it. Case 6's research note looks for "sources that exclude or
separate options", which cannot help when none is feasible; the routing paragraph names no route
for an empty candidate set; and note 109 dropped "none at all" from its list in this round. No
live instance.**

- **What round 3 says** (check item 3).
  - "Exclusions. Each option is checked against every constraint row. An option that fails one is
    out … and is compared with nothing."
  - C(S) with S excluded is "every undominated class and every member of a remaining unbounded
    part": here, empty. Case 1 needs one class, case 2 needs C(S) to be one class, case 3 needs a
    part, a traded-off pair or a tied class, cases 4 and 5 need two classes. Case 6 is "Otherwise".
  - Round 2's note 109 §2 item 3 listed "or none at all beside an unbounded part"; round 3 has no
    such entry in note 109 or in note 111's routing.
- **The position** (check item 3). S, X and Y each fail a constraint row: no case but 6 applies.
  S runs, excluded, and the note says so (the first sentence of the routing paragraph holds). But
  what comes next is a source that relaxes a constraint or a new option at A1, neither of which
  case 6's search or note 109's criterion search looks for.
- **Why it is reachable.** Exclusion is now applied to every option against every row (review 3
  B1's fix), so a constraint row that every listed option fails is an input the rules reach
  (W1): for example, a constraint entered by a later decision that the drafted options predate.
- **For a pass:** give the case with no feasible option its own line (S runs, excluded, and the
  research note on the decision looks for options that meet the rows or a source that changes a
  row, restarting at A1), or show from research-asks.md that A1 or A2 stops it before A4.

## Earlier findings (reviews 3 and 4), one by one

| Finding | Status in round 3 | Live? |
|---|---|---|
| r3 B1: `regime-l-terminal-value` rerun without its constraint rows | Resolved. Exclusions apply to every option; O0 fails `discount` (no stated loss bound); the row's "provisional" clause is struck for regime L by note 46 §7 ("δ = 1/180 stays provisional only outside both regimes"), so one reading is left; case 1 decides O1, the line the regime-L decision landed. The residual and the mechanism now name the check. O1's own check is E4 | no act changes |
| r3 B2: whether part members that dominate S are in C(S) | Resolved: C(S) includes "each member of a remaining unbounded part that dominates it", and case 2 fires only when no such member exists. `pick-star-ports` now reads "C(S) is the part's members … case 3" | no |
| r3 E1, r4 E1: case 5's "lands a candidate at least as good as S" | Resolved: "lands, or narrows the decision to, a candidate class that dominates S or meets the constraint S fails" | — |
| r3 E2: note 109 §2 item 3 misses the measured-input position | Resolved: the routing sends it to case 4's measurement, and note 109's scope excludes it | — |
| r3 E3: side items in the defect commit | Partly. The note 111 commit again carries r4 E2 and E4 with the defect fixes; each now shares its line with a defect fix (the regime-l rewrite; the renumbering in the frontier line), so I count it as listed. E5 is on note 109's commit body | — |
| r4 B1: case 1 on a per-option value; gain-then-bias | Resolved. The old case is removed; "Infinite values" compares per coordinate and per component of an ordered row; opposite signs are ordered ("+∞ is ahead of anything below it"); the mechanism records values per coordinate. The two-option table of review 4 (both below g\*) is now decided on gain, case 1 | no |
| r4 B2: "some" cannot carry a two-ended drop | Resolved: records are parameter conditions, per end, and "some" is a form refusal. Review 1 B4(a)'s part is covered by A's "every P_n" and B's "every Q_n" | no |
| r4 B3: S-out stops all sent to note 109 | Resolved for two classes: a measured input goes to case 4, an open fact to case 5's ask and follow-ups. Left at more than two classes: B2 here | no |
| r4 B4: note 104's removal of the held S; its interim | Resolved in what it asked: "What runs" and note 109 §2 item 5 say the removing decision's setting runs and becomes S, and note 109 §1 names note 104 §5's interim. What item 5 allows where candidates are undominated is B1 here; the present tense on `pick-star-ports` is E1 | the interim is adopted; no act changes |
| r4 E2: regime-l's A6 claim | Resolved by the rerun (case 1, not A5) | — |
| r4 E3: note 109's list misses case 1's excluded S | Resolved by r4 B1's removal of that case | — |
| r4 E4: an infinite U of one tied class | Resolved: "an infinite U of more than one class is a frontier" | — |

## Checked (holds)

- **The stored drafts under round 3** (by hand from the stored A1 to A4):
  - note 102: A2's exit under note 105 R1 and R3; on its own A4, options 3 and 4 out, C(S) =
    {option 2}, case 2 lands it, and the restart pair stops at A2's exit;
  - `pick-set-or-ordered`: one undominated option, case 1;
  - `pick-fixed-ports`: (H) dominates every other ordered option, case 1;
  - `pick-star-ports`: (O_L) is an unbounded part whose records drop (H_D) and, through the
    nesting, every finite option; S is dominated; C(S) is the part's members, so case 2 does not
    fire and case 3 does; the position is in note 109's scope;
  - `pick-reading`: form refusal (S's `evidence` value is not stored), no case;
  - `lesson-refusal-cap`: S excluded by finiteness, the finite bounds one tied class: case 2
    narrowed; superseded by the landing after note 68 §5;
  - `regime-l-terminal-value`: case 1, O1 (r3 B1 above);
  - `carrier-per-act`: one tied class, S feasible in it: case 3;
  - `pick-mixed-signatures`, `carry-learning-cost`, `pick-star-size-bound`,
    `puzzle-set-standard`: no A4;
  - review 20's S = (1, 0), D = (2, 1), E = (0, 3): case 2 lands D, the restart is case 3.
- **Case order with S out and two classes.** C(S) is one class (case 2) or both (cases 4 and 5),
  so case 5's "or S is out and C(S) is exactly those two classes" is always met when reached.
- **Case 2 never lands past a candidate** (the Why): a part member that dominates S is in C(S).
  An unbounded part whose members do not dominate S may remain; then case 2 lands the one
  candidate and the restart is case 3, as review 20's D and E pattern is.
- **Method.** Round 3 is method (b), alternating with round 2's (a) (note 103 R2), as the status
  line says.

## Editorial (no change to an act on a stored case)

- **E1. `pick-star-ports`: "so that clause runs".** Note 111 says it in the present tense. Note
  104's adopted status says "Until the translate stage carries out §6's fix, (S) still runs", and
  `ItemView.tsx` still matches a set at grade 4's ports (`ordered` is true only where a law drops
  among operands). By note 111's own "landing is a commit that changes what they hold", S has not
  been removed yet. Note 109 §1 has it right ("once the translate stage carries out note 104
  §6"); match it.
- **E2. "a determined one that narrows to a tied class whose members a fact separates".** Tied
  members are "equal at every reading", so no fact separates them and the clause is empty. A
  determined answer that narrows to a tied class with S out goes, by case 5, to the first exit for
  the choice within it, which the routing's "tied with no fact between them" already sends to
  note 109. Drop the clause.
- **E3. The Why's account of case 6** ("a choice among candidates for replacing S that no fact
  separates") names positions that are case 3. Fold into B2's fix.
- **E4. `regime-l-terminal-value`: "O1 is the only option: case 1 decides O1".** The rule now
  requires each option checked against every constraint row and the artefact to list the rows
  each was checked against. The rerun shows O0 against `discount` but not O1 against the other
  seven rows (`continuation`, `gain certificate`, `planner shape`, `player choice`,
  `no learner data`, `no pressure`, `day log`). Say that O1 meets them (it is the basket rule's
  continuation the rows describe), so the rerun shows what the residual now asks readers to check.
- **E5. Note 109's commit body: "Separate commit for note 109 (note 103 R3)".** R3 separates
  defect fixes from side or citation fixes, not one note from another, and note 109's commit holds
  defect fixes (review 4 B3, B4) with editorial ones (review 3 E2, review 4 E3). No count is lost,
  since the body lists them; cite R3 only for what it governs.

## Handed on

None. Note 104's adopted interim is not changed by B1 (no option is undominated on
`pick-star-ports`).
