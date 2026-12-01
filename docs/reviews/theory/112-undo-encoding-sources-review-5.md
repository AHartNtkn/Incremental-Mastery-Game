# Theory review 5 of note 112: sources on undo and the practice item's encoding (round 3, reader A)

- **Reviewer:** thread "Review notes 112 r3 and 110 r13 (reviewer A)", reader A of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 5: reader A of a round takes the
  first number of the pair.
- **Not read:** reader B's review of this round (review 6). I did not look for it before recording
  this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `1dedc12f` (round
  3, method (a): "no range declared; the tie stands"), the latest commit touching the note on main
  (checked with `git log`), and its index row.
- **Checked against:**
  - reviews [3](112-undo-encoding-sources-review-3.md) and [4](112-undo-encoding-sources-review-4.md),
    read in full, finding by finding (table at the end);
  - note 110 at `79a0d516`: 4d (the criterion, "minimax regret, with the objective's order as note 75
    §2 states it", and "Each such shortfall is (0, b), below (one node, ·) in the lexicographic order,
    so these set no option's largest regret"), 4e item 2, and my review 25 of it;
  - note 46 R3 and §5; note 75 §2; note 68 §5 (the precedent); note 42 Q2 step 1; note 105 as adopted
    (R2, R3; R8 brief 5); note 103 R2, R3; note 107 R1; note 113 R2; theory 69 §4 items 1 to 3;
  - CLAUDE.md rules 1, 2 and 9.
- **Sources.** Not re-read here. I tried the eScholarship copy of the CogSci report; it did not load.
  The quotes in rows I did not re-read are checked only against reviews 3 and 4, which read them.
- **Method.** Reading and derivation. §3's counts (179, 27, 12, 15, 152, 167) were reproduced by
  reviews 2 and 4 and nothing they read has changed since (`git log` on `content/grade4/` and
  `interfaces/src/engine/compile.ts`), so the check was not rerun.

## Question

Does round 3 resolve reviews 3 and 4? With range (iv) withdrawn, is §4's account of what the sources
support right, and is §5's claim, that even a per-state range would not separate the options, derived
under the criterion note 110 4d uses?

## Verdict

**Fail.** One blocking finding (B1) and one editorial (E1).

**What holds.**
- **§2's classing is now even (review 3 B1, review 4 B2).** Corbett and Anderson are read by the test
  that put Kumar out: the freedom varied and used is the correction of errors, 68 §5's quantity.
  Waalkens et al. vary which strategies count as right, which U3 and every accepted-cap option hold
  fixed (69 §4 items 1 and 2). Neither row says "Yes".
- **§4 states the level its sources give (review 3 B2, review 4 B1).** (iv-avg) is an average over
  learners who chose whether to use the freedom. The note says that it bounds no state of 110 4d,
  that a null average is consistent with L+ or Li for the player who undoes, and why 68 §5's
  Kortemeyer precedent does not carry over (a measure taken on the try itself). No range is declared.
  That is the reading reviews 3 and 4 asked for.
- **The completion and order extensions are stated as unsourced (review 3 B3),** in 68 §5's words.
- **The editorial items are done:** the Waalkens quote reads "students' learning outcomes"; Corbett and
  Anderson's speed is not used; the forfeit enters through the lesson's verdict; the CogSci report and
  Mathan and Koedinger have rows; the status line and index row say what each study bears on.
- **Its conclusion for 110 is right:** no range is sourced, so 110 4e item 2 stays open and 110's tie
  stands.

## Blocking finding

### B1. §5's "even a per-state range would not separate" ranks by domination, not by the minimax regret 110 4d uses

**Where.** §5, the first bullet ("That is still not a separation … The two legs trade off at equal
gain, and which is larger turns on the slip rate on those items and the cost of a failed verdict") and
the second ("Runs are not nested"); §5's closing paragraph ("So a per-state range would settle the
lesson leg and leave the test leg to be evaluated"); "What would change it" ("The test leg (§5) would
still need its slip rate on the 12 items and the cost of a failed verdict evaluated before the options
could separate"); the status line ("§5 records that even a per-state range would not separate the
options, since the test leg trades off") and the index row ("even a per-state range would leave the
test leg's trade-off").

**The defect.**
- **The criterion.** 112 serves 110 4e item 2, and 110 4d fixes the comparison as minimax regret,
  "lexicographic in (g, h)" (note 75 §2). An option's value is its largest regret over the declared
  range. Separation means one option's largest regret is below every other's. It does not need that
  option to be at least as good at every law.
- **Under §5's own per-state range.** "At each state, being allowed to withdraw kept commits does not
  raise the chance that the practice item encodes." Then:
  - L+, Li and the method laws that favour M are out of the range. L− and Lc stay in it, since under
    them the permission lowers the chance. So at L−, with the player who undoes, U3 holds the node and
    each accepted-cap option M does not: **M's largest regret is one node.**
  - U3's gain is at least M's at every state, so U3's gain regret is 0. Its regret arises only where
    the gains are equal: the test leg, on the 12 items where a shorter method fits, gives M a bias
    term b (as §5 says), and any lesson-leg term from runs that are not nested is also at equal gain.
    **U3's largest regret is at most (0, b).**
  - 110 4d: "Each such shortfall is (0, b), below (one node, ·) in the lexicographic order, so these
    set no option's largest regret." So U3 ranks first. Under R2 the same holds: M's shortfall at L−
    has the leading term node/(1 − β), U3's is a constant term.
  - Which leg is larger, the slip rate on the 12 items and the cost of a failed verdict, decide U3's
    largest regret b, and b cannot reach one node. They are not needed to separate.
- **So** §5 shows that U3 does not dominate under a per-state range, which is true, and concludes that
  the options do not separate, which does not follow under the criterion that governs. "Runs are not
  nested" bears only on the bias at equal gain, which sets no largest regret, so it is no reason
  either. This repeats the step of review 4 B3 ("no option dominates and 'The derivation separates
  the options' is not derived") without checking it against 110 4d. Review 3 found the step from a
  per-state range to separation valid; that review was right on the separation, though U3's regret is
  at most (0, b), not 0 as review 3 put it.
- **Conflict with 110.** Note 110 4e item 2 (`e877fd3d`, one commit earlier): "A range that held at
  each state of 4d would settle the comparison under either reading of item 1". The two notes now say
  opposite things about what would settle 110, and 112 is the one that governs "note 110 4e (the
  declared range it needs)".

**Live instance.** None in what the game does, and no stored output changes. It changes what the note
says 110's restart needs: "What would change it" adds the 12 items' slip rate and the cost of a failed
verdict as a second requirement after a per-state source. Under 110 4d's criterion, a per-state source
alone would land U3 by the second exit.

**For a pass.** Restate §5 under 110 4d's criterion: a per-state range would separate the options, U3
ahead (its largest regret at most (0, b), each accepted-cap option's one node at L−), under R1 and
R2. Keep the test leg as U3's cost, a term in b. Drop the test-leg requirement from "What would change
it", and restate the status line and index row. If a reason is found why minimax regret is not the
criterion here, it has to be stated against 110 4d and note 46 R3, and 110 4e item 2 changed to match.

## Editorial finding

- **E1. The CogSci row has no citation and its quotes are secondhand from a reachable source.** Every
  other row gives authors, title, venue and a locator. This one reads "Corbett and Anderson's CogSci
  report of the same four conditions (as review 4 of this note reads it)", "Not read here". Review 4
  gives the record (Corbett, A. T., & Anderson, J. R., "The effect of feedback control on learning to
  program with the Lisp tutor", *Proceedings of the Annual Conference of the Cognitive Science
  Society*, pp. 796–803; eScholarship) and read the full text. Note 105 R2 asks for rows in the
  source's own text. Give the citation, and either read it or mark both quotes as review 4's reading,
  as the Star and Rittle-Johnson row marks its secondhand quote. The Corbett and Anderson (2001) row's
  "only … to go back and fix errors" rests on the same report and needs the same mark.

## Earlier rounds' findings

| Finding | Status at `1dedc12f` |
|---|---|
| Review 3 B1, review 4 B2 (neither source varies §1's quantity) | Resolved: rows reclassed by §1's test; "What the table shows" restated. |
| Review 3 B2, review 4 B1 (population average applied per state) | Resolved: §4 states (iv-avg) at the level its sources give; no range declared. |
| Review 3 B3 (completion and order unstated extensions) | Resolved: stated as extensions with no source, in 68 §5's words. |
| Review 4 B3 (test leg at equal gain) | The test leg is now in §5 as a bias term in M's favour, which is right. The conclusion drawn from it, no separation, is B1 here. |
| Review 3 E1, review 4 E1 (Waalkens quote) | Resolved. |
| Review 3 E2 (forfeit as verdict) | Resolved: §5's third bullet. |
| Review 3 E3, review 4 E2 (Corbett and Anderson's speed) | Resolved: not used. |
| Review 3 E4 (status line and index row) | Resolved. |
| Review 4 E3 (CogSci report in the table) | Row added; its citation is E1 here. |
| Review 4 E4 (Mathan and Koedinger) | Resolved: row added. |

## Live instances

B1 has none in the game or in a stored output. It changes the route the note gives for 110's restart.
E1 is a citation.
