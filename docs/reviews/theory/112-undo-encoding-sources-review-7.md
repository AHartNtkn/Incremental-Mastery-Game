# Theory review 7 of note 112: sources on undo and the practice item's encoding (round 4, reader A)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer A)", reader A of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 7: reader A of a round takes the
  first number of the pair.
- **Not read:** reader B's review of this round (review 8). I did not look for it before recording
  this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `8aa98735`: the
  round 4 defect commit `17c3d7d4` (note 103 R2 method (b), §5 re-derived, after round 3's (a)) and
  the citation commit `8aa98735` (review 5 E1, its own commit under note 103 R3), confirmed with
  `git log` as the latest commits touching the note; and its index row.
- **Checked against:**
  - reviews [5](112-undo-encoding-sources-review-5.md) and [6](112-undo-encoding-sources-review-6.md),
    read in full, finding by finding (table at the end);
  - note 110 at `8aa98735`: 4d (the criterion, the lesson leg, the equal-gain bullet, "The test
    leg"), 4e item 2 as amended in round 14, and my review 27 of it;
  - note 75 §2; note 46 R3, §5; note 42 Q2 steps 1 and 2; note 68 §5; theory 69 §4 items 1 to 3;
    note 103 R2, R3; note 105 R2; CLAUDE.md rules 1, 2 and 9.
- **Sources.** Not re-fetched: round 4 adds no source, and the CogSci row's quotes are now marked as
  review 4's reading, which is what review 5 E1 asked for.
- **Method.** Reading and derivation, plus one run, recorded with this review:
  `interfaces/node_modules/.bin/tsx docs/reviews/theory/112-undo-encoding-sources-review-7-check.ts`
  (built on review 2's check; writes nothing). It groups by family the items of §3 on which a switch
  of method after one undone commit finishes within the budget. Output: 179 compiled items in 137
  families; the 12 items lie in 9 families, each of which has 2 or 3 items; **no family has every
  item among the 12**.

## Question

Does round 4 resolve reviews 5 and 6? Is §5 now derived under the criterion 110 4d uses, and does it
agree with 110 4e item 2?

## Verdict

**Fail.** No blocking finding; two editorial findings (E1, E2). A round passes only when both
readers report nothing (decision 2026-11-30, note 96), so it does not pass on my reading, but nothing
here changes §5's conclusion.

**What holds.**
- **Review 5 B1 and review 6 B1 are resolved.** §5 now states the criterion (minimax regret,
  "lexicographic in (g, h)", note 75 §2), states what separation means under it, and derives it: under
  a per-state range of the stated form ("does not raise"), L− and Lc stay in the range, so each M's
  largest regret is at least (one node, ·); U3's gain is at least each M's at every law in it, so its
  largest regret is at most (0, b); 110 4d ranks (0, b) below (one node, ·). Under R2 the leading term
  node/(1 − β) decides. The test leg is placed as a term in b, and the narrower range under which it
  would decide (every gain equal) is named and found unsupported. The status line, the index row and
  "What would change it" follow, and now agree with 110 4e item 2.
- **"Runs are not nested" is dropped as a reason**, as review 5 asked. The forfeit is placed in the
  gain comparison through the lesson's verdict, consistent with §3's Lc case.
- **Review 6 E1 and E2 are resolved:** Corbett and Anderson (2001) is classed "No" for the reason
  Kumar is; §1 says the test leg "does not touch the gain" and "enters 110 4d only as a bias term".
- **Review 5 E1 is resolved** in `8aa98735`: the CogSci report has its own citation (authors, title,
  venue, pages, where held), and both its quotes and the 2001 row's "only … to go back and fix
  errors" are marked as review 4's reading.
- **Method (b) after (a)** alternates as note 103 R2 requires; the citation fix is its own commit
  (R3).

## Editorial findings

- **E1. §5's account of b names only the test leg; §3's lesson switch is a second term, and why it
  stays in b is not said.** §5: "Its regret can arise only where gains are equal. There the test leg
  … a bias term b in M's favour." §3 gives a lesson case in M's favour: on 12 items a switch after one
  undone commit finishes the other method within the budget, while under U3 the player "finishes the
  first method or submits short". So for a player whose rule does not finish the first method, U3's
  lesson fails where M's passes, through the verdict, at any encoding law, including those the range
  keeps. §5 itself says a lesson's verdict "is part of the gain comparison". If that failure recurred
  on every attempt, it would be a gain term, U3's largest regret would be a node too, and the
  separation would not follow. It does not recur on the stored instance: no family has every item
  among the 12 (0 of 137, check above), so a retake on another item of the family meets no such case,
  and the difference is a delay, a term of b. Say so in §5 (the lesson switch is a term of b, with that
  reason), and state what it rests on: that a retaken lesson draws another item of the family, from
  whichever text governs the draw, or as a condition. 110 4e item 2 has the same sentence (review 27
  E3 there).
- **E2. The CogSci row's citation has no year.** Every other row gives one; the conference year
  locates the proceedings volume. Add it from the record review 4 read, or mark it unknown.

## Earlier rounds' findings

| Finding | Status at `8aa98735` |
|---|---|
| Review 5 B1, review 6 B1 (§5 ranks by domination, not 110 4d's minimax regret) | Resolved: §5 re-derived under the lexicographic order; status, index row and "What would change it" agree with 110 4e item 2. E1 here on one term of b. |
| Review 5 E1 (CogSci citation; secondhand quotes) | Resolved in `8aa98735`; E2 here on the year. |
| Review 6 E1 (Corbett and Anderson classed unlike Kumar) | Resolved: both "No". |
| Review 6 E2 (§1 "does not touch this quantity") | Resolved: "does not touch the gain"; a bias term. |

## Live instances

None. E1 is a missing step in the separation's reason, whose conclusion holds on the stored
instance; E2 is a citation.
