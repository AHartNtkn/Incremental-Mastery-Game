# Theory review 6 of note 112: sources on undo and the practice item's encoding (round 3, reader B)

- **Reviewer:** thread "Review notes 112 r3 and 110 r13 (reviewer B)", reader B of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 6: reader B of a round takes the
  second number of the pair.
- **Not read:** reader A's review of this round (review 5). I did not look for it before recording this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `1dedc12f` (round 3,
  note 103 R2 method (a); confirmed with `git log`), and its index row.
- **Checked against:**
  - every finding of reviews [3](112-undo-encoding-sources-review-3.md) (reader A) and
    [4](112-undo-encoding-sources-review-4.md) (reader B), read in full (table at the end);
  - note 110 at `1dedc12f` (4d, the lexicographic order and "The test leg"; 4e item 2 as amended in
    round 13); note 75 §2; note 46 R3; note 42 Q2 steps 1–2; note 68 §5; theory 69 §4 items 1–3;
    note 103 (R2, R3); CLAUDE.md rules 1, 2 and 9; `UNDERSTANDING.md`.
- **Method.** Reading. No source was re-fetched: round 3 adds no new source, and its quotes are those
  review 4 checked (the Waalkens quote is restored to the author copy's wording).

## Question

Does round 3 resolve reviews 3 and 4? Read fresh, does the note follow its governing texts, and is
what it says about note 110's comparison right?

## Verdict

**Fail.** One blocking finding and two editorial ones.

- **B1.** §5, the status line, the index row and "What would change it" say that a per-state range
  would still not separate the options, because the test leg's bias term favours an accepted-cap
  option at equal gain. Under the order note 110 4d uses (note 75 §2, lexicographic in (g, h)), a
  per-state range that leaves any law where M's gain is lower (Lc, which §3 keeps in the class)
  gives U3 a largest regret of (0, b) and every M a largest regret of (one node, ·). U3 separates.
  Note 110 4e item 2, amended in the same round, says exactly this ("A range that held at each state
  of 4d would settle the comparison under either reading of item 1"). The two notes now contradict
  each other on what would reopen 110.

Review 4 B2 and B1 and review 3's blocking findings are resolved (table at the end). B1 here grows
from review 4 B3, which I need to correct: review 4 was right that "U3's regret is 0" and "never
behind" were false once the test leg is counted, but its "so U3 does not separate" did not apply the
lexicographic order. The bias term moves U3's largest regret from (0, 0) to (0, b), not to a node.

## Blocking findings

### B1. A per-state range separates the options under 110 4d's order

**Where.** §5: "Then at every law M's gain is at most U3's. That is still not a separation: The test
leg trades off … The two legs trade off at equal gain"; "So a per-state range would settle the lesson
leg and leave the test leg to be evaluated." The status line ("§5 records that even a per-state range
would not separate the options, since the test leg trades off"), the index row ("even a per-state
range would leave the test leg's trade-off") and "What would change it" ("The test leg (§5) would
still need its slip rate on the 12 items and the cost of a failed verdict evaluated before the options
could separate").

**The defect.**
- 110 4d's criterion is minimax regret in "the objective's order as note 75 §2 states it:
  'lexicographic in (g, h)'", and it states the consequence: "Each such shortfall is (0, b), below
  (one node, ·) in the lexicographic order, so these set no option's largest regret." Its test leg:
  "the test leg changes no option's gain at any law and cannot touch a gain regret."
- Take §5's supposed range: at each state, being allowed to withdraw kept commits does not raise the
  chance that the practice item encodes. Then at every law in it U3's gain is at least each M's, so
  U3's largest gain regret is 0. Its largest regret is (0, b), where b is the test leg's bias term
  (and is 0 if U3 is ahead in bias everywhere).
- The range does not remove Lc. §3 keeps Lc in note 42's class ("Lc encodes only on a kept record
  that completes a method. With the player who undoes once, U3 holds the node and M does not (167
  items)"), and a range that says permission "does not raise" encoding is met by a law where it
  lowers it. So each M's largest regret is at least (one node, ·).
- (0, b) is below (one node, ·). U3 has the smaller largest regret, under R1 and under R2 alike, since
  under R2 M's shortfall at Lc has the leading term (g_U3 − g_M)/(1 − β) and U3's at equal gain has
  none. The test leg's trade-off decides only where the gain levels tie, and with Lc in the range they
  do not.
- The trade-off §5 describes would decide only under a narrower range that also excluded every law
  where M's gain is lower (equal gains everywhere). §5 does not suppose that range, and no source of
  §2 points to it (the studies that point at all point toward a loss).

**Live instance.** None in the game. It changes what the project would look for: §5 and "What would
change it" say that a source measuring learning conditional on a withdrawal would not be enough,
while 110 4e item 2 says it would. One of the two must be withdrawn; by 4d's order it is §5's.

**For a pass.** Restate §5 under 110 4d's lexicographic order: a per-state range that keeps a law
where M's gain is lower separates the options in U3's favour under either reading; the test leg's
trade-off decides only under a range that makes every gain equal. Bring the status line, the index row
and "What would change it" into line with that and with 110 4e item 2.

## Editorial findings

- **E1. Corbett and Anderson and Kumar are classed differently for the same reason.** Kumar's row:
  "**No.** Revising an error-flagged solution is more tries after an error, 68 §5's quantity". Corbett
  and Anderson's row: "**In direction only.** The variable is who controls the correction of errors,
  which by the test applied to Kumar 2020 is 68 §5's quantity." The round entry says of both studies
  "Neither varies §1's quantity". Either class both "No", or say what direction for §1's quantity the
  Corbett and Anderson row gives that Kumar's does not (its "whatever editing of right entries the
  editor allowed rode along with it, unmeasured" is a reason it bears on nothing).
- **E2. §1 still reads "the test leg does not touch this quantity" next to §5's test leg.** Both are
  right (the test leg touches no gain, and is a bias term), but §1's sentence, read alone, is the one
  review 4 B3 started from. Say "does not touch the gain" there, which is what note 42 Q2 step 1 gives.

## Earlier rounds' findings

| Finding | Status at `1dedc12f` |
|---|---|
| Review 3 B1, review 4 B2 (Corbett and Anderson, Waalkens et al. vary other quantities) | Resolved: both reclassed by §1's test; E1 here is about the class label only. |
| Review 3 B2, review 4 B1 (range (iv) is an average applied per state) | Resolved: §4 states (iv-avg) as the sources give it, finds it bounds no state of 110 4d, and declares no range. |
| Review 3 B3 (completion and order were extensions) | Resolved: §4, "The quantity". |
| Review 4 B3 (the test leg at equal gain) | Partly: §5 now counts the test leg, and "never behind" and the nested-runs claim are withdrawn. Its separation conclusion, which review 4 drew without the lexicographic order, is B1 here. |
| Review 3 E1, review 4 E1 (Waalkens quote) | Resolved. |
| Review 3 E3, review 4 E2 (study time in the bias argument) | Resolved: dropped, with the confound named. |
| Review 4 E3 (the CogSci report) | Resolved: its own row, marked "Not read here" and attributed to review 4. |
| Review 4 E4 (Mathan and Koedinger) | Resolved: a row, "No". |
| Review 3 E2 (a forfeit mixed into bias) | Resolved: §5's third bullet enters it through the lesson's verdict. |
| Review 3 E4 ("bear" in the status line and index row) | Resolved: both say what each study varies. |
